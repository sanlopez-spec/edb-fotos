"""Ronda 15 (18/12): las dos boxes que esperaban foto o producto.

- Spritz: el Freixenet Italian Selection (389012212, 5033-V) ya esta en la tienda. Reemplaza a la foto del Prosecco.
- Belgica en nueve estilos: entra la Gulden Draak Classic (388491070, 0079-C) y la Delirium Argentum; salen los snacks.

Recorte por filas: en cada fila se toman los extremos del producto contra el blanco puro y se rellena lo de adentro
(botellas y latas son convexas por fila). Sirve para botellas blancas, que el recorte comun y rembg se comen.
La base se corta aparte cuando la foto trae sombra o reflejo del piso.
"""
import cv2, json, numpy as np, os, sys
from scipy.ndimage import gaussian_filter1d, median_filter
sys.path.insert(0, 'scripts')

SRC = 'src/{}.jpg'
#   id: (umbral de blanco, erosion en px, base)
#   base: ('oscuro', y0, umbral)  -> desde y0 solo cuenta lo oscuro (saca sombras claras)
#         ('curva', y_centro, caida) -> corta por debajo de una curva suave (saca el reflejo)
CFG = {
    '388491281': (244, 1.6, None),
    '361305937': (247, 1.3, None),
    '388491153': (225, 1.6, ('oscuro', 1148, 70)),
    '388491014': (244, 1.6, None),
    '388491275': (247, 1.2, None),
    '388490991': (244, 1.6, None),
    '388491070': (253, 1.0, None),
    '388491175': (244, 1.6, None),
    '388491188': (238, 1.6, ('oscuro', 1104, 95)),
    '389012212': (253, 0.8, None),
    '37148149': (250, 1.2, ('curva', 1140.5, 6.0)),
}


# segundo umbral para bordes difusos: (umbral, diferencia maxima en px, retiro en px donde la botella es blanca)
AJUSTE = {'389012212': (232, 9, 5)}
# contorno mas suave para el vidrio tallado del Freixenet: (mediana, desvio) en filas
SUAVE = {'389012212': (9, 2.0)}
# fotos que vienen un poco blandas: (radio, fuerza) de la mascara de enfoque
NITIDEZ = {'389012212': (2.2, 0.85), '388491070': (1.6, 0.5)}


def recortar(pid):
    thr, ero, base = CFG[pid]
    im = cv2.imread(SRC.format(pid)); mn = im.min(2); mx = im.max(2); H, W = mn.shape
    fg = (mn < thr).astype(np.uint8)
    if base and base[0] == 'oscuro':
        fg[base[1]:] = (mx[base[1]:] < base[2]).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(fg, np.ones((5, 5), np.uint8)), 8)
    fg[lab != 1 + np.argmax(st[1:, 4])] = 0
    ys = np.where(fg.any(1))[0]; y0, y1 = ys.min(), ys.max()
    L = np.array([np.where(fg[y])[0].min() if fg[y].any() else np.nan for y in range(y0, y1 + 1)], float)
    R = np.array([np.where(fg[y])[0].max() if fg[y].any() else np.nan for y in range(y0, y1 + 1)], float)
    if pid in AJUSTE:                                   # borde real: medio camino entre el blanco y la botella
        t2, tope, sup = AJUSTE[pid]; f2 = (mn < t2) & (fg > 0)
        for i, y in enumerate(range(y0, y1 + 1)):
            xs = np.where(f2[y])[0]
            l2, r2 = (xs.min(), xs.max()) if len(xs) else (np.nan, np.nan)
            L[i] = l2 if len(xs) and l2 - L[i] <= tope else L[i] + sup
            R[i] = r2 if len(xs) and R[i] - r2 <= tope else R[i] - sup
        corte = [i for i, y in enumerate(range(y0, y1 + 1)) if f2[y].sum() >= 12]
        L[:corte[0]] = R[:corte[0]] = np.nan; L[corte[-1] + 1:] = R[corte[-1] + 1:] = np.nan
        L, R, y0 = L[corte[0]:corte[-1] + 1], R[corte[0]:corte[-1] + 1], y0 + corte[0]
    idx = np.arange(len(L)); ok = ~np.isnan(L); L = np.interp(idx, idx[ok], L[ok]); R = np.interp(idx, idx[ok], R[ok])
    med, sig = SUAVE.get(pid, (5, 0.9))
    L = gaussian_filter1d(median_filter(L, med, mode='nearest'), sig, mode='nearest')
    R = gaussian_filter1d(median_filter(R, med, mode='nearest'), sig, mode='nearest')
    S = 4; m = np.zeros((H * S, W * S), np.uint8)
    pts = [(l * S, (y0 + i) * S) for i, l in enumerate(L)] + [((r + 1) * S, (y0 + i) * S) for i, r in reversed(list(enumerate(R)))]
    cv2.fillPoly(m, [np.round(np.array(pts)).astype(np.int32)], 255)
    if base and base[0] == 'curva':
        cx = (L[-60] + R[-60]) / 2; hw = (R[-60] - L[-60]) / 2
        xs = np.arange(W * S) / S; lim = (base[1] - base[2] * np.clip(np.abs(xs - cx) / hw, 0, 1) ** 2.2) * S
        yy = np.arange(H * S)[:, None]; m[yy > lim[None, :]] = 0
    k = int(round(ero * S)); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
    a = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
    # color del borde: se extiende el color de adentro para que no quede un halo blanco sobre el carton
    inner = cv2.erode((a > 250).astype(np.uint8), np.ones((3, 3), np.uint8))
    col = im.astype(np.float32); w = inner.astype(np.float32)
    num = cv2.GaussianBlur(col * w[..., None], (0, 0), 1.6); den = cv2.GaussianBlur(w, (0, 0), 1.6)[..., None]
    borde = (a > 0) & (inner == 0) & (den[..., 0] > 1e-3)
    col[borde] = (num / np.maximum(den, 1e-6))[borde]
    if pid in NITIDEZ:
        r, k2 = NITIDEZ[pid]; col = np.clip(col + k2 * (col - cv2.GaussianBlur(col, (0, 0), r)), 0, 255)
    ys, xs = np.where(a > 0); box = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    rgba = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a])[box]
    cv2.imwrite(f'work/prod/{pid}.png', rgba)
    return rgba.shape[1], rgba.shape[0]


if __name__ == '__main__':
    med = json.load(open('work/medidas.json'))
    nuevos = {'388491070': 20.5, '389012212': 29.8}      # alto real en cm: como las otras Gulden Draak y el Freixenet Prosecco
    for pid in CFG:
        w, h = recortar(pid); alto = nuevos.get(pid, med.get(pid, {}).get('alto'))
        med[pid] = {'alto': alto, 'aspect': round(w / h, 4), 'ancho_cm': round(alto * w / h, 2)}
        print(pid, (w, h), med[pid])
    json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
