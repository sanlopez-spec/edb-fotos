import sys
from PIL import Image
# ver_alpha.py <salida> <alto> img.png ... -> cada recorte sobre fondo celeste y sobre kraft
out, alto = sys.argv[1], int(sys.argv[2]); tiles = []
for p in sys.argv[3:]:
    im = Image.open(p).convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox(); im = im.crop(bb) if bb else im; e = alto / im.height
    im = im.resize((max(1, int(im.width * e)), alto), Image.LANCZOS)
    for bg in ((90, 150, 210), (196, 160, 110)):
        t = Image.new("RGBA", (im.width + 16, alto + 16), bg + (255,)); t.alpha_composite(im, (8, 8)); tiles.append(t.convert("RGB"))
W = sum(t.width for t in tiles) + 6 * (len(tiles) + 1); sheet = Image.new("RGB", (W, alto + 28), (255, 255, 255)); x = 6
for t in tiles: sheet.paste(t, (x, 6)); x += t.width + 6
sheet.save(out, quality=90); print(out, sheet.size)
