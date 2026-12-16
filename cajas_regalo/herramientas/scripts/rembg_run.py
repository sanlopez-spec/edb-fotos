import sys
from rembg import remove, new_session
from PIL import Image
model=sys.argv[1]; src=sys.argv[2]; dst=sys.argv[3]
s=new_session(model)
im=Image.open(src).convert('RGB')
out=remove(im,session=s,post_process_mask=True)
out.save(dst)
print('ok',dst,out.size)
