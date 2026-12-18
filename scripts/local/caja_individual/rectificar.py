"""Endereza la foto de la EDB Box Individual: bordes de la caja, homografía y corrección fila por fila.

Uso: python3 -I rectificar.py <original.jpg> <salida_dir>
Deja en salida_dir: rect.png (caja enderezada con márgenes), geo.json (medidas) y diag.png.
"""
import json, sys
import numpy as np, cv2

src, out_dir = sys.argv[1], sys.argv[2]
a = cv2.imread(src)
hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
S = cv2.GaussianBlur(hsv[..., 1].astype(np.float32), (0, 0), 0.8)
V = cv2.GaussianBlur(hsv[..., 2].astype(np.float32), (0, 0), 0.8)
Hh, Ww = S.shape


def first_cross(p, idx, thr):
    """Primer cruce ascendente de thr (con 3 muestras seguidas arriba), con subpíxel."""
    for k in range(1, len(p) - 3):
        if p[k - 1] < thr <= p[k] and p[k + 1] >= thr and p[k + 2] >= thr:
            t = (thr - p[k - 1]) / (p[k] - p[k - 1])
            return idx[k - 1] + t * (idx[k] - idx[k - 1])
    return None


def robust_poly(x, y, deg, tol=2.0, it=4):
    x, y = np.asarray(x, float), np.asarray(y, float)
    keep = np.ones(len(x), bool)
    for _ in range(it):
        c = np.polyfit(x[keep], y[keep], deg)
        r = y - np.polyval(c, x)
        nk = np.abs(r) <= max(tol, 2.5 * np.std(r[keep]))
        if (nk == keep).all():
            break
        keep = nk
    return c, r, keep


# 1. Bordes izquierdo y derecho (saturación: pared gris vs. cartón kraft)
left, right = [], []
for y in range(90, 1535, 2):
    xe = 123 + (y - 57) * (217 - 123) / 1495
    xs = np.arange(int(xe - 45), int(xe + 45))
    v = first_cross(S[y, xs], xs, 40)
    if v is not None:
        left.append((y, v))
    xe = 781 - (y - 57) * (781 - 707) / 1495
    xs = np.arange(int(xe + 45), int(xe - 45), -1)
    v = first_cross(S[y, xs], xs, 40)
    if v is not None:
        right.append((y, v))
left, right = np.array(left), np.array(right)
cL, rL, kL = robust_poly(left[:, 0], left[:, 1], 2)
cR, rR, kR = robust_poly(right[:, 0], right[:, 1], 2)
if len(sys.argv) > 4:  # bordes refinados con referencia de color local (bordes.py)
    bj = json.load(open(sys.argv[4]))
    cL, cR = np.array(bj["cL"]), np.array(bj["cR"])
    left, right = np.array(bj["L_pts"]), np.array(bj["R_pts"])
    rL, rR = left[:, 1] - np.polyval(cL, left[:, 0]), right[:, 1] - np.polyval(cR, right[:, 0])
    kL, kR = np.abs(rL) < 1.5, np.abs(rR) < 1.5
lin_L = np.polyfit(left[kL, 0], left[kL, 1], 1)
lin_R = np.polyfit(right[kR, 0], right[kR, 1], 1)

# 2. Borde superior del panel principal (sin las columnas de las manijas)
top = []
for x in range(185, 726, 2):
    ys = np.arange(25, 110)
    if (V[30:52, x] < 120).any():  # columna con manija encima
        continue
    p = np.where(V[ys, x] >= 120, S[ys, x], 0)
    v = first_cross(p, ys, 40)
    if v is not None:
        top.append((x, v))
top = np.array(top)
cT, rT, kT = robust_poly(top[:, 0], top[:, 1], 1, tol=1.5)

# 3. Borde inferior: centro de la línea oscura donde la caja apoya
bot = []
for x in range(252, 690, 2):
    ys = np.arange(1538, 1572)
    col = V[ys, x]
    k = int(np.argmin(col))
    if 1 <= k < len(ys) - 1 and col[k] < 100:
        d = col[k - 1] - 2 * col[k] + col[k + 1]
        off = 0.5 * (col[k - 1] - col[k + 1]) / d if d > 0 else 0
        bot.append((x, ys[k] + off))
bot = np.array(bot)
cB, rB, kB = robust_poly(bot[:, 0], bot[:, 1], 1, tol=1.5)


def corner(c_side, c_line):
    y = np.polyval(c_line, np.polyval(c_side, 300.0))
    for _ in range(20):
        x = np.polyval(c_side, y)
        y = np.polyval(c_line, x)
    return np.array([np.polyval(c_side, y), y])


TL, TR = corner(cL, cT), corner(cR, cT)
BL, BR = corner(cL, cB), corner(cR, cB)
quad = np.array([TL, TR, BR, BL], np.float64)

# 4. Proporción real del frente (ancho/alto) a partir de la perspectiva
F = float(sys.argv[3]) if len(sys.argv) > 3 else 1200.0
K = np.array([[F, 0, Ww / 2], [0, F, Hh / 2], [0, 0, 1]])
unit = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], np.float64)
Hs = cv2.getPerspectiveTransform(unit.astype(np.float32), quad.astype(np.float32))
Ki = np.linalg.inv(K)
h1, h2 = Ki @ Hs[:, 0], Ki @ Hs[:, 1]
aspect = float(np.linalg.norm(h1) / np.linalg.norm(h2))
ortho = float(np.dot(h1, h2) / (np.linalg.norm(h1) * np.linalg.norm(h2)))

# 5. Mapa de remuestreo: homografía + corrección por fila (bordes curvos -> rectos)
HR = 2000
WR = int(round(aspect * HR))
ML, MR, MT, MB = 40, 40, 70, 30
dst = np.array([[0, 0], [WR, 0], [WR, HR], [0, HR]], np.float32)
H0 = cv2.getPerspectiveTransform(dst, quad.astype(np.float32))
uu, vv = np.meshgrid(np.arange(-ML, WR + MR, dtype=np.float64), np.arange(-MT, HR + MB, dtype=np.float64))


def apply(Hm, u, v):
    den = Hm[2, 0] * u + Hm[2, 1] * v + Hm[2, 2]
    return (Hm[0, 0] * u + Hm[0, 1] * v + Hm[0, 2]) / den, (Hm[1, 0] * u + Hm[1, 1] * v + Hm[1, 2]) / den


xs, ys = apply(H0, uu, vv)
vcol = np.arange(-MT, HR + MB, dtype=np.float64)
xl0, yl0 = apply(H0, np.zeros_like(vcol), vcol)
xr0, yr0 = apply(H0, np.full_like(vcol, WR), vcol)
dl = np.polyval(cL, yl0) - xl0
dr = np.polyval(cR, yr0) - xr0
# fuera del tramo medido, la corrección queda fija en el valor del extremo
dl[vcol < 0], dr[vcol < 0] = 0, 0
dl[vcol > HR], dr[vcol > HR] = 0, 0
xs = xs + dl[:, None] + (uu / WR) * (dr - dl)[:, None]
rect = cv2.remap(a, xs.astype(np.float32), ys.astype(np.float32), cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(f"{out_dir}/rect.png", rect)

# Diagnóstico sobre la original
d = a.copy()
for y in range(0, Hh, 4):
    for c, col in ((cL, (0, 0, 255)), (cR, (0, 0, 255))):
        x = int(round(np.polyval(c, y)))
        if 0 <= x < Ww:
            d[y, x] = col
for x in range(0, Ww):
    for c in (cT, cB):
        y = int(round(np.polyval(c, x)))
        if 0 <= y < Hh:
            d[y, x] = (255, 0, 0)
cv2.imwrite(f"{out_dir}/diag.png", d)

geo = dict(aspect=aspect, ortho_cos=ortho, F=F, WR=WR, HR=HR, ML=ML, MR=MR, MT=MT, MB=MB,
           quad=quad.tolist(), cL=cL.tolist(), cR=cR.tolist(), cT=cT.tolist(), cB=cB.tolist(),
           bow_left_px=float(np.max(np.abs(np.polyval(cL, left[:, 0]) - np.polyval(lin_L, left[:, 0])))),
           bow_right_px=float(np.max(np.abs(np.polyval(cR, right[:, 0]) - np.polyval(lin_R, right[:, 0])))),
           resid=dict(L=float(np.std(rL[kL])), R=float(np.std(rR[kR])), T=float(np.std(rT[kT])), B=float(np.std(rB[kB]))),
           outliers=dict(L=int((~kL).sum()), R=int((~kR).sum()), T=int((~kT).sum()), B=int((~kB).sum())),
           n=dict(L=len(left), R=len(right), T=len(top), B=len(bot)))
json.dump(geo, open(f"{out_dir}/geo.json", "w"), indent=1)
print(json.dumps({k: geo[k] for k in ("aspect", "ortho_cos", "WR", "HR", "quad", "bow_left_px", "bow_right_px", "resid", "outliers", "n")}, indent=1))
