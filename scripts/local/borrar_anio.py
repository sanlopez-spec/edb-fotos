"""Borra añadas: dentro de cada recuadro marca los píxeles distintos al fondo (mediana del borde del recuadro)
y los reconstruye con cv2.inpaint (TELEA).
Uso: python3 -I borrar_anio.py <entrada.jpg> <salida.jpg> <umbral> x0,y0,x1,y1 [x0,y0,x1,y1 ...]"""
import sys
import numpy as np, cv2

src, dst, umbral = sys.argv[1], sys.argv[2], float(sys.argv[3])
im = cv2.imread(src)
mask = np.zeros(im.shape[:2], np.uint8)
for caja in sys.argv[4:]:
    x0, y0, x1, y1 = (int(v) for v in caja.split(","))
    reg = im[y0:y1, x0:x1].astype(np.int16)
    borde = np.concatenate([reg[0], reg[-1], reg[:, 0], reg[:, -1]])
    fondo = np.median(borde, axis=0)
    dist = np.abs(reg - fondo).max(axis=2)
    m = (dist > umbral).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2)
    mask[y0:y1, x0:x1] = np.maximum(mask[y0:y1, x0:x1], m)
out = cv2.inpaint(im, mask, 4, cv2.INPAINT_TELEA)
cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 93])
print(dst, int((mask > 0).sum()), "px reconstruidos")
