import sys, json
from rembg import remove, new_session
from PIL import Image
# rembg_lote.py <modelo> <json {salida: [src, caja|null, escala]}>
ses = new_session(sys.argv[1])
for dst, (src, box, esc) in json.loads(sys.argv[2]).items():
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(tuple(box))
    if esc != 1: im = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
    im.save(dst.replace("_rembg.png", "_rgb.png"))
    remove(im, session=ses, post_process_mask=True).save(dst); print("ok", dst, im.size)
