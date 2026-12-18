"""Bordes de la caja con referencia de color local (proyección entre el color de adentro y el de afuera).

Uso: python3 -I bordes.py <original.jpg> <geo_inicial.json> <salida.json>
"""
import json, sys
import numpy as np, cv2

a = cv2.imread(sys.argv[1])
g0 = json.load(open(sys.argv[2]))
lab = cv2.cvtColor(a.astype(np.float32) / 255.0, cv2.COLOR_BGR2Lab)
lab = cv2.GaussianBlur(lab, (0, 0), 0.7)


def edge_at(row, x0, inside_sign):
    """Cruce t=0.5 entre el color de afuera (t=0) y el de adentro (t=1) cerca de x0."""
    xi = int(round(x0))
    ins = row[xi + inside_sign * 5: xi + inside_sign * 13: inside_sign]
    out = row[xi - inside_sign * 5: xi - inside_sign * 13: -inside_sign]
    if len(ins) < 6 or len(out) < 6:
        return None
    K, B = np.median(ins, axis=0), np.median(out, axis=0)
    d = K - B
    n2 = float(d @ d)
    if n2 < 64:  # contraste de color muy bajo
        return None
    js = np.arange(xi - 9, xi + 10)
    t = ((row[js] - B) @ d) / n2
    if inside_sign < 0:
        js, t = js[::-1], t[::-1]
    best = None
    for k in range(1, len(js)):
        if t[k - 1] < 0.5 <= t[k]:
            x = js[k - 1] + (0.5 - t[k - 1]) / (t[k] - t[k - 1]) * (js[k] - js[k - 1])
            if best is None or abs(x - x0) < abs(best - x0):
                best = x
    return best


def robust_poly(x, y, deg, tol=1.2, it=6):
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


res = {}
for side, key, sign in (("L", "cL", 1), ("R", "cR", -1)):
    pts = []
    c0 = np.array(g0[key])
    for y in range(66, 1546):
        x0 = float(np.polyval(c0, y))
        e = edge_at(lab[y], x0, sign)
        if e is not None and abs(e - x0) < 9:
            pts.append((y, e))
    pts = np.array(pts)
    out = {}
    for deg in (2, 3, 4):
        c, r, k = robust_poly(pts[:, 0], pts[:, 1], deg)
        out[deg] = (c, r, k)
        print(side, "deg", deg, "n", len(pts), "kept", int(k.sum()), "std %.2f" % np.std(r[k]))
    c, r, k = out[4]
    # residuos por tramos (para ver si la curva sigue al borde en todo el alto)
    for y0 in range(66, 1546, 185):
        m = (pts[:, 0] >= y0) & (pts[:, 0] < y0 + 185)
        if m.any():
            print("   %s y %4d-%4d  medio %+.2f  min %+.2f  max %+.2f  fuera %d" % (side, y0, y0 + 184, r[m].mean(), r[m].min(), r[m].max(), int((~k[m]).sum())))
    res[key] = c.tolist()
    res[side + "_pts"] = pts.tolist()
json.dump(res, open(sys.argv[3], "w"))
