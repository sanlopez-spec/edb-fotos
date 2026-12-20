import sys
from PIL import Image
import numpy as np
# mide la silueta (pixeles no blancos / no transparentes) y devuelve ancho/alto
for arg in sys.argv[1:]:
    label, path, alto_cm = arg.split("=")
    im = Image.open(path)
    if im.mode == "RGBA":
        a = np.array(im)[:, :, 3] > 20
    else:
        g = np.array(im.convert("L"))
        a = g < 245
    ys, xs = np.where(a)
    w = xs.max() - xs.min() + 1; h = ys.max() - ys.min() + 1
    alto = float(alto_cm) if alto_cm not in ("", "?") else None
    extra = f" -> ancho ~{w / h * alto:.1f} cm si mide {alto} cm de alto" if alto else ""
    print(f"{label}: {im.size} {im.mode} silueta {w}x{h} px, ancho/alto {w / h:.3f}{extra}")
