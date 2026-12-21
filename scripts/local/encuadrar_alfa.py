"""Encuadra una foto con transparencia: fondo blanco, 1280x1280, producto a ~85% de alto (mismo criterio que procesar_local.py).
Uso: python3 -I encuadrar_alfa.py <original_rgba.png> <rgb_sobre_blanco_o_-> <salida.jpg>
Si se da un RGB (p. ej. la version sin añada), se usa ese RGB con el alfa del original."""
import sys
import numpy as np, cv2
from PIL import Image

LADO, ALTO, ANCHO = 1280, 1088, 1152
orig, rgb_path, salida = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(orig).convert("RGBA")
al = np.array(im)[..., 3]
if rgb_path != "-":
    rgb = np.array(Image.open(rgb_path).convert("RGB"))
else:
    bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3]); rgb = np.array(bg)
# fondo: blanco donde no hay producto
a = rgb.copy()
a[al <= 8] = 255
ys, xs = np.where(al > 8)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
crop = a[y0:y1 + 1, x0:x1 + 1]
ch, cw = crop.shape[:2]
s = min(ALTO / ch, ANCHO / cw)
interp = cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA
crop = cv2.resize(crop, (max(1, round(cw * s)), max(1, round(ch * s))), interpolation=interp)
out = np.full((LADO, LADO, 3), 255, np.uint8)
oy, ox = (LADO - crop.shape[0]) // 2, (LADO - crop.shape[1]) // 2
out[oy:oy + crop.shape[0], ox:ox + crop.shape[1]] = crop
Image.fromarray(out).save(salida, quality=92)
g = out.min(axis=2); m = g < 250
yy, xx = np.where(m)
fuera = np.ones_like(m); fuera[max(0, yy.min() - 2):yy.max() + 3, max(0, xx.min() - 2):xx.max() + 3] = False
print(salida, "escala", round(s, 3), "producto", f"{cw}x{ch}", "bbox", (int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())),
      "blancos_ok", bool((g[fuera] >= 253).all()),
      "nitidez", round(float(cv2.Laplacian(cv2.cvtColor(out[yy.min():yy.max()+1, xx.min():xx.max()+1], cv2.COLOR_RGB2GRAY), cv2.CV_64F).var()), 1))
