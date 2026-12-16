"""Limpiezas de recortes en work/prod/<id>.png (ronda 11e).
rowfill: rellena huecos de alfa dentro de la silueta, fila por fila (botellas y latas son convexas por fila).
light_base: saca pixeles claros (sombra o reflejo del piso) en la franja de abajo, deja el componente mayor y recorta.
"""
import cv2, numpy as np, sys, shutil, os

def _load(pid):
    p = f'work/prod/{pid}.png'
    if not os.path.exists(f'work/r11/{pid}_orig.png'): shutil.copy(p, f'work/r11/{pid}_orig.png')
    return p, cv2.imread(p, cv2.IMREAD_UNCHANGED)

def rowfill(pid, thr=200):
    p, im = _load(pid); a = im[..., 3]
    for y in range(a.shape[0]):
        xs = np.where(a[y] > thr)[0]
        if len(xs) > 1: a[y, xs.min():xs.max() + 1] = np.maximum(a[y, xs.min():xs.max() + 1], 255 * (a[y, xs.min():xs.max() + 1] > 0) + 0)
    # dentro de [min,max] con alfa > 0 pero bajo: a 255
    for y in range(a.shape[0]):
        xs = np.where(a[y] > thr)[0]
        if len(xs) > 1: a[y, xs.min():xs.max() + 1] = 255
    im[..., 3] = a; cv2.imwrite(p, im)

def light_base(pid, frac=0.07, thr=175):
    p, im = _load(pid); h = im.shape[0]; y0 = int(h * (1 - frac))
    band = im[y0:]; light = band[..., :3].min(axis=2) > thr
    band[..., 3][light] = 0
    a = (im[..., 3] > 20).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(a, 8)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); im[..., 3][lab != k] = 0
    ys, xs = np.where(im[..., 3] > 20)
    im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; cv2.imwrite(p, im)

if __name__ == '__main__':
    fn = {'rowfill': rowfill, 'light_base': light_base}[sys.argv[1]]
    for pid in sys.argv[2:]: fn(pid)

def base_clip(pid, frac=0.08, ref=0.85, pad=2):
    """Saca lo que sobresale del ancho del cuerpo en la franja de abajo (sombra o reflejo del piso al costado)."""
    p, im = _load(pid); a = im[..., 3]; h = a.shape[0]
    xs = np.where(a[int(h * ref)] > 128)[0]; l, r = xs.min() - pad, xs.max() + pad
    y0 = int(h * (1 - frac)); a[y0:, :max(0, l)] = 0; a[y0:, r + 1:] = 0
    im[..., 3] = a; ys, xs2 = np.where(a > 20); im = im[ys.min():ys.max() + 1, xs2.min():xs2.max() + 1]
    cv2.imwrite(p, im)
