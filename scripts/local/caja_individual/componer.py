"""Recorta la caja enderezada sobre blanco puro, empareja la luz y arma el lienzo de 1280x1280 (producto a ~85% de alto).

Uso: python3 -I componer.py <rect_dir> <salida.jpg> [ganancia_global]
"""
import json, sys
import numpy as np, cv2
from PIL import Image

rd, salida = sys.argv[1], sys.argv[2]
GAN = float(sys.argv[3]) if len(sys.argv) > 3 else 1.12
g = json.load(open(f"{rd}/geo.json"))
ML, MT, WR, HR = g["ML"], g["MT"], g["WR"], g["HR"]
rect = cv2.imread(f"{rd}/rect.png").astype(np.float32)
Hh, Ww = rect.shape[:2]
u = np.arange(Ww, dtype=np.float32) - ML
v = np.arange(Hh, dtype=np.float32) - MT

INS = 3.0            # se recorta 3 px hacia adentro en los costados (sin bordes de pared)
VCUT = HR - 13.0     # base: recta, a la altura donde terminan las solapas laterales
TB = 40              # franja de arriba (manijas y esquinas) que se recorta por color

aL = np.clip(u - INS + 0.5, 0, 1)
aR = np.clip((WR - INS) - u + 0.5, 0, 1)
aB = np.clip(VCUT - v + 0.5, 0, 1)
a_side = aL * aR
alpha = aB[:, None] * a_side[None, :]

# --- franja superior: manijas negras, labio del borde y esquinas de las solapas, contra la pared
band = slice(0, MT + TB)
C = rect[band]
dark_rows = np.where((C[:, int(ML + 0.3 * WR):int(ML + 0.8 * WR)].max(axis=2) < 100).any(axis=1))[0]
top_obj = int(dark_rows.min()) if len(dark_rows) else MT
r0, r1 = 2, max(8, min(top_obj - 6, 30))
B = np.median(rect[r0:r1], axis=0)                       # color de la pared por columna
B = cv2.GaussianBlur(B[None], (0, 0), sigmaX=6)[0]
Bimg = np.repeat(B[None], C.shape[0], axis=0)


def alfa_color(Cimg, Bimg):
    dist = np.sqrt(((Cimg - Bimg) ** 2).sum(axis=2))
    return np.clip((dist - 12.0) / (55.0 - 12.0), 0, 1)


ac = alfa_color(C, Bimg)
# segunda pasada: fondo estimado también cerca del objeto (inpaint de la pared), por si hay sombra junto a la caja
obj = (ac > 0.08).astype(np.uint8)
obj = cv2.dilate(obj, np.ones((7, 7), np.uint8))
B2 = cv2.inpaint(np.clip(C, 0, 255).astype(np.uint8), obj, 9, cv2.INPAINT_TELEA).astype(np.float32)
B2 = cv2.GaussianBlur(B2, (0, 0), 3)
ac = alfa_color(C, B2)
# huecos rellenos (cartón muy parecido a la pared en el labio) y solo lo que toca la caja
solid = (ac > 0.5).astype(np.uint8)
ff = solid.copy()
h_, w_ = ff.shape
m = np.zeros((h_ + 2, w_ + 2), np.uint8)
cv2.floodFill(ff, m, (0, 0), 2)
holes = (ff == 0)
ac[holes] = 1.0
n, lab, st, _ = cv2.connectedComponentsWithStats((ac > 0.02).astype(np.uint8), 8)
keep = np.zeros(n, bool)
for i in range(1, n):
    y0, hgt = st[i, cv2.CC_STAT_TOP], st[i, cv2.CC_STAT_HEIGHT]
    if y0 + hgt >= MT + TB - 2:      # toca la caja (llega al fondo de la franja)
        keep[i] = True
ac[~keep[lab]] = 0.0
ac *= a_side[None, :]
alpha[band] = ac

# color del objeto sin la mezcla con la pared (des-premultiplicado) en la franja
F = rect.copy()
Fb = (C - (1 - ac[..., None]) * B2) / np.maximum(ac[..., None], 1e-3)
F[band] = np.where(ac[..., None] > 0.02, np.clip(Fb, 0, 255), C)

# --- luz pareja: campo de iluminación del cartón (sin tinta), ajustado por canal
yy0, yy1 = MT, MT + int(VCUT)
xx0, xx1 = int(ML + INS), int(ML + WR - INS)
box = F[yy0:yy1, xx0:xx1]
Y = box.mean(axis=2)
rowmed = np.median(Y, axis=1, keepdims=True)
kraft = Y > 0.78 * rowmed
step = 6
vs, us = np.mgrid[0:box.shape[0]:step, 0:box.shape[1]:step]
km = kraft[::step, ::step]
vn, un = vs[km] / HR, us[km] / WR


def design(vn, un):
    return np.stack([np.ones_like(vn), vn, vn ** 2, vn ** 3, un, un * vn, un ** 2, un ** 2 * vn], axis=1)


A = design(vn, un)
field = np.zeros(box.shape, np.float32)
VV, UU = np.mgrid[0:box.shape[0], 0:box.shape[1]]
Afull = design(VV.ravel() / HR, UU.ravel() / WR)
coef = []
for c in range(3):
    yv = box[::step, ::step, c][km]
    w = np.ones_like(yv)
    for _ in range(3):  # ajuste robusto (fibras y manchas no mandan)
        cf, *_ = np.linalg.lstsq(A * w[:, None], yv * w, rcond=None)
        res = yv - A @ cf
        s = 1.4826 * np.median(np.abs(res)) + 1e-6
        w = 1.0 / np.maximum(1.0, np.abs(res) / (2.5 * s))
    coef.append(cf)
    field[..., c] = (Afull @ cf).reshape(box.shape[:2])
ref = field[int(0.04 * HR):int(0.08 * HR), int(0.35 * WR):int(0.65 * WR)].reshape(-1, 3).mean(axis=0)
T = ref * GAN
falloff = 1.0 - 0.04 * (np.arange(box.shape[0]) / HR)
G = (T[None, None, :] / np.maximum(field, 1)) * falloff[:, None, None]
Gimg = np.ones_like(F)
Gimg[yy0:yy1, xx0:xx1] = G
Gimg[:yy0, xx0:xx1] = G[0:1]                 # manijas y labio: la ganancia de la primera fila
Gimg[yy1:, xx0:xx1] = G[-1:]
Fc = np.clip(F * Gimg, 0, 255)

out = alpha[..., None] * Fc + (1 - alpha[..., None]) * 255.0
out[alpha <= 0.0] = 255.0

# --- encuadre EDB: 1280x1280, producto a 1088 de alto como máximo (1152 de ancho), centrado
ys, xs = np.where(alpha > 0.02)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
crop = out[y0:y1 + 1, x0:x1 + 1]
ch, cw = crop.shape[:2]
s = min(1088 / ch, 1152 / cw)
small = cv2.resize(crop, (round(cw * s), round(ch * s)), interpolation=cv2.INTER_AREA)
blur = cv2.GaussianBlur(small, (0, 0), 1.0)
small = np.clip(small + 0.35 * (small - blur), 0, 255)
L = 1280
canvas = np.full((L, L, 3), 255.0, np.float32)
oy, ox = (L - small.shape[0]) // 2, (L - small.shape[1]) // 2
canvas[oy:oy + small.shape[0], ox:ox + small.shape[1]] = small
res8 = np.clip(np.round(canvas), 0, 255).astype(np.uint8)
Image.fromarray(cv2.cvtColor(res8, cv2.COLOR_BGR2RGB)).save(salida, quality=95, subsampling=0)
np.save(salida + ".alpha.npy", alpha)
print(json.dumps(dict(escala=round(float(s), 3), producto_px=[int(cw), int(ch)], final_px=[int(small.shape[1]), int(small.shape[0])],
                      offset=[int(ox), int(oy)], manijas_desde_fila=top_obj, ref_kraft_bgr=[round(float(x)) for x in ref],
                      objetivo_bgr=[round(float(x)) for x in T])))
