"""Hoja de contacto: python3 -I hoja.py <salida.jpg> <lado_miniatura> <columnas> <img1> [<img2> ...]
Cada miniatura lleva el nombre del archivo debajo. Fondo gris para ver los bordes blancos."""
import os, sys
from PIL import Image, ImageDraw

out, T, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
fs = sys.argv[4:]
rows = (len(fs) + cols - 1) // cols
sh = Image.new("RGB", (cols * T, rows * (T + 18)), (150, 150, 150))
dr = ImageDraw.Draw(sh)
for i, p in enumerate(fs):
    im = Image.open(p).convert("RGB")
    im.thumbnail((T - 6, T - 6), Image.LANCZOS)
    x, y = (i % cols) * T, (i // cols) * (T + 18)
    sh.paste(im, (x + 3 + (T - 6 - im.size[0]) // 2, y + 3 + (T - 6 - im.size[1]) // 2))
    dr.text((x + 4, y + T + 2), os.path.basename(p)[:44], fill=(0, 0, 0))
sh.save(out, quality=88)
print(out, sh.size)
