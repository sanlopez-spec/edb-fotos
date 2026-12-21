"""Foto de producto del Vaso de Vermouth La Fuerza (4591-O, ID 388491451), 21/12/2026.
Santiago: "PONE EN LA TIENDA LA FOTO QUE PUSISTE EN LA BOX LA DEL VASO, QUE SEA UNO SOLO".
Sale del recorte que se usa en Vermut para dos (recortes/388491451b.png, con la base rehecha): un solo vaso,
centrado en 1280 x 1280, fondo blanco puro y al 85 % del alto, como el resto de las fotos de la tienda.
Se amplía 1,66 veces (la foto original que mandó Santiago es de 500 x 500) y se le da un poco de nitidez.
Uso: python3 -I foto_vaso_la_fuerza.py <recorte> <salida.jpg>"""
import sys, cv2, numpy as np
v = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED)
H = 1280; alto = int(round(0.85 * H)); esc = alto / v.shape[0]; w = int(round(v.shape[1] * esc))
r = cv2.resize(v, (w, alto), interpolation=cv2.INTER_LANCZOS4)
rgb = r[..., :3].astype(np.float32)
rgb = np.clip(rgb + 0.7 * (rgb - cv2.GaussianBlur(rgb, (0, 0), 1.6)), 0, 255)
lienzo = np.full((H, H, 3), 255, np.float32); x0 = (H - w) // 2; y0 = (H - alto) // 2
al = np.clip(r[..., 3:4].astype(np.float32) / 255, 0, 1)
lienzo[y0:y0 + alto, x0:x0 + w] = rgb * al + lienzo[y0:y0 + alto, x0:x0 + w] * (1 - al)
cv2.imwrite(sys.argv[2], np.clip(lienzo, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
