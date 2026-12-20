import sys, os
from PIL import Image, ImageDraw, ImageFont

def main():
    out = sys.argv[1]
    cols = int(sys.argv[2])
    items = sys.argv[3:]  # "label=path"
    cell = 360
    pad = 10
    lab_h = 44
    rows = (len(items) + cols - 1) // cols
    W = cols * (cell + pad) + pad
    H = rows * (cell + lab_h + pad) + pad
    sheet = Image.new("RGB", (W, H), (200, 200, 200))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    except Exception:
        font = ImageFont.load_default()
    for i, it in enumerate(items):
        label, path = it.split("=", 1)
        r, c = divmod(i, cols)
        x = pad + c * (cell + pad)
        y = pad + r * (cell + lab_h + pad)
        try:
            im = Image.open(path).convert("RGB")
            w, h = im.size
            label2 = f"{label}  [{w}x{h}]"
            im.thumbnail((cell, cell))
            bg = Image.new("RGB", (cell, cell), (255, 255, 255))
            bg.paste(im, ((cell - im.width) // 2, (cell - im.height) // 2))
            sheet.paste(bg, (x, y))
        except Exception as e:
            label2 = f"{label}  ERROR {e}"
        d.rectangle([x, y + cell, x + cell, y + cell + lab_h], fill=(30, 30, 30))
        # wrap label
        words = label2.split(" ")
        lines, cur = [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=font) > cell - 8:
                lines.append(cur); cur = w_
            else:
                cur = t
        lines.append(cur)
        for k, ln in enumerate(lines[:2]):
            d.text((x + 4, y + cell + 3 + k * 19), ln, fill=(255, 255, 255), font=font)
    sheet.save(out, quality=88)
    print(out, sheet.size)

main()
