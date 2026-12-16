"""Separa una botella de su estuche cuando el estuche queda pegado detrás de un costado.
Toma la silueta del lado limpio (contra fondo blanco) y la espeja sobre el eje de la botella.
uso: espejo(src, out, eje_x, lado='izq'|'der', x_min, x_max, y_min, y_max)"""
import cv2, numpy as np
def espejo(src, out, eje, lado, x0, x1, y0, y1, thr=238):
    im = cv2.imread(src); h, w = im.shape[:2]
    fg = (im.min(axis=2) < thr)
    a = np.zeros((h, w), np.uint8)
    for y in range(y0, y1):
        row = fg[y, x0:x1]; xs = np.where(row)[0]
        if len(xs) == 0: continue
        if lado == 'izq':
            xl = x0 + xs.min(); xr = int(round(2 * eje - xl))
        else:
            xr = x0 + xs.max(); xl = int(round(2 * eje - xr))
        if xr - xl < 6: continue
        a[y, max(0, xl):min(w, xr + 1)] = 255
    # bordes suaves: alfa del lado limpio por umbral, el espejado con un leve desenfoque
    a = cv2.GaussianBlur(a, (3, 3), 0)
    rgba = np.dstack([im, a])
    ys, xs = np.where(a > 10); rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(out, rgba); return rgba.shape
if __name__ == '__main__':
    Z = '/home/claude/edb-fotos/'
    print(espejo(Z + 'santi12/z197031683.jpg', 'work/prod/197031683.png', 472.5, 'izq', 300, 640, 125, 1200))
    print(espejo(Z + 'normalizado/2165-L.jpg', 'work/prod/83685993.png', 561, 'izq', 380, 700, 130, 1200))
    print(espejo(Z + 'zipv/37148062_v1.jpg', 'work/prod/37148062.png', 720, 'der', 600, 960, 120, 1200))
