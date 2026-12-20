import sys
from rembg import remove, new_session
from PIL import Image
# rembg_uno.py <modelo> <src> <dst> [x0,y0,x1,y1] [escala]
model, src, dst = sys.argv[1:4]
im = Image.open(src).convert("RGB")
if len(sys.argv) > 4 and sys.argv[4] != "-":
    im = im.crop(tuple(map(int, sys.argv[4].split(","))))
if len(sys.argv) > 5:
    e = float(sys.argv[5]); im = im.resize((int(im.width * e), int(im.height * e)), Image.LANCZOS)
out = remove(im, session=new_session(model), post_process_mask=True)
out.save(dst); print("ok", dst, out.size)
