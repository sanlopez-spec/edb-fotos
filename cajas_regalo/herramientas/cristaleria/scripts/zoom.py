import sys
from PIL import Image
# zoom.py <salida> <escala> src:x0,y0,x1,y1 ...  -> pega los recortes en fila
out, esc = sys.argv[1], float(sys.argv[2]); ims = []
for a in sys.argv[3:]:
    p, box = a.rsplit(":", 1); x0, y0, x1, y1 = map(int, box.split(","))
    im = Image.open(p).convert("RGB").crop((x0, y0, x1, y1))
    ims.append(im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS))
W = sum(i.width for i in ims) + 10 * (len(ims) + 1); H = max(i.height for i in ims) + 20
sheet = Image.new("RGB", (W, H), (120, 160, 200)); x = 10
for i in ims: sheet.paste(i, (x, 10)); x += i.width + 10
sheet.save(out, quality=92); print(out, sheet.size)
