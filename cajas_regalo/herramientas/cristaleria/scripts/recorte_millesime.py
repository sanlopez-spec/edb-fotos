"""Cruzat Millesime (102802726): la foto trae la botella delante de su estuche negro. Recorta la botella sola.
El borde izquierdo da contra el fondo blanco. El derecho, del hombro para abajo, da contra el estuche: se toma
el ultimo tramo bien negro de cada fila (la botella) antes del gris del estuche, y se suaviza.
Uso (desde la carpeta de trabajo): python3 -I recorte_millesime.py <foto> <alto en cm>
"""
import sys, cv2, numpy as np, json
from scipy.signal import medfilt
from scipy.ndimage import gaussian_filter1d
src, alto = sys.argv[1], float(sys.argv[2])
im = cv2.imread(src); mn = im.min(2).astype(np.int32); H, Wd = mn.shape
fg = (mn < 246)
ys = np.where(fg.any(1))[0]; y0, y1 = ys.min(), ys.max()
L = np.full(H, -1.0); R = np.full(H, -1.0); tipo = [''] * H
for y in range(y0, y1 + 1):
    xw = np.where(fg[y])[0]
    if len(xw) == 0: continue
    L[y] = xw[0]
    cortes = np.where(np.diff(xw) > 3)[0]; fin = xw[cortes[0]] if len(cortes) else xw[-1]
    if fin < 575: R[y] = fin; tipo[y] = 'blanco'                    # queda blanco entre la botella y el estuche
    else:
        seg = mn[y, 570:634] <= 4; x = None
        for i in range(len(seg) - 1, 1, -1):
            if seg[i] and seg[i - 1] and seg[i - 2]: x = 570 + i + 1; break
        if x is not None: R[y] = x; tipo[y] = 'estuche'
idx = np.arange(y0, y1 + 1)
# la faja plateada del cuello tiene partes casi blancas que cortan la fila: donde el ancho cae de golpe, va el de las filas vecinas
anc = np.where((L > 0) & (R > 0), R - L, np.nan)[idx]; okw = ~np.isnan(anc)
ancm = medfilt(np.interp(np.arange(len(idx)), np.where(okw)[0], anc[okw]), 41)
for i, y in enumerate(idx):
    if tipo[y] == 'blanco' and R[y] - L[y] < 0.75 * ancm[i]: R[y] = L[y] + ancm[i]
def serie(v, k, sigma):
    ok = np.where(v[idx] > 0)[0]; f = medfilt(np.interp(np.arange(len(idx)), ok, v[idx][ok]), k)
    return gaussian_filter1d(f, sigma, mode='nearest') if sigma else f
Ls = serie(L, 5, 0); Rraw = serie(R, 5, 0); Rsm = serie(R, 31, 7.0)
est = np.array([tipo[y] != 'blanco' for y in idx]); est = cv2.dilate(est.astype(np.uint8)[:, None], np.ones((25, 1), np.uint8))[:, 0].astype(bool)
Rs = np.where(est, Rsm, Rraw)
m = np.zeros((H, Wd), np.uint8)
for i, y in enumerate(idx):
    a, b = int(round(Ls[i])), int(round(Rs[i]))
    if b > a: m[y, a:b + 1] = 1
yb = y1 - 45; sub = m[yb:]; sub[mn[yb:] > 200] = 0                # la base: afuera el reflejo claro del piso
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
al = cv2.GaussianBlur((cv2.erode(m, np.ones((3, 3), np.uint8)) * 255).astype(np.uint8), (0, 0), 1.0)
yy, xx = np.where(al > 0); box = np.s_[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
cv2.imwrite('work/prod/102802726.png', np.dstack([im, al])[box])
r = cv2.imread('work/prod/102802726.png', cv2.IMREAD_UNCHANGED)
med = json.load(open('work/medidas.json'))
med['102802726'] = {'alto': alto, 'aspect': round(r.shape[1] / r.shape[0], 4), 'ancho_cm': round(alto * r.shape[1] / r.shape[0], 2)}
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1); print('recorte', r.shape, med['102802726'])
