"""Hojas de revisión al 50%: recorta cada foto al producto y las acomoda en filas.
Uso: python3 -I pack.py <prefijo_salida> <zoom> <ancho_hoja> <filas_por_hoja> <img1> [...]"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw

pref, zoom, W, FILAS = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
fs = sys.argv[5:]
piezas = []
for p in fs:
    im = Image.open(p).convert("RGB")
    a = np.asarray(im).min(axis=2)
    ys, xs = np.where(a < 250)
    c = im.crop((max(0, xs.min() - 6), max(0, ys.min() - 6), min(im.size[0], xs.max() + 7), min(im.size[1], ys.max() + 7)))
    c = c.resize((max(1, int(c.size[0] * zoom)), max(1, int(c.size[1] * zoom))), Image.LANCZOS)
    piezas.append((os.path.basename(p).split("_")[0], c))
hojas, fila, filas = [], [], []
ancho = 0
for nombre, c in piezas:
    if ancho + c.size[0] + 8 > W and fila:
        filas.append(fila); fila, ancho = [], 0
    fila.append((nombre, c)); ancho += c.size[0] + 8
if fila:
    filas.append(fila)
n = 0
for k in range(0, len(filas), FILAS):
    grupo = filas[k:k + FILAS]
    alto = sum(max(c.size[1] for _, c in f) + 16 for f in grupo)
    hoja = Image.new("RGB", (W, alto), (140, 140, 140))
    dr = ImageDraw.Draw(hoja)
    y = 0
    for f in grupo:
        h = max(c.size[1] for _, c in f)
        x = 0
        for nombre, c in f:
            hoja.paste(c, (x, y))
            dr.text((x + 2, y + h + 2), nombre, fill=(0, 0, 0))
            x += c.size[0] + 8
        y += h + 16
    n += 1
    hoja.save(f"{pref}{n}.jpg", quality=90)
    print(f"{pref}{n}.jpg", hoja.size, [nm for f in grupo for nm, _ in f])
