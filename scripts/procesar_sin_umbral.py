import numpy as np, cv2, sys
from PIL import Image
def own(src, dst, margin=0.08):
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    # background level from border
    b=np.concatenate([im[:8].reshape(-1,3),im[-8:].reshape(-1,3),im[:,:8].reshape(-1,3),im[:,-8:].reshape(-1,3)])
    bg=np.median(b,axis=0)
    im=np.clip(im*(255.0/np.maximum(bg,1)),0,255)
    g=im.mean(2); ys,xs=np.where(g<247)
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    crop=im[y0:y1+1,x0:x1+1].astype(np.uint8)
    h,w=crop.shape[:2]; S=1280; inner=int(S*(1-2*margin)); sc=inner/max(h,w)
    crop=cv2.resize(crop,(max(1,int(w*sc)),max(1,int(h*sc))),interpolation=cv2.INTER_LANCZOS4 if sc>1 else cv2.INTER_AREA)
    out=np.full((S,S,3),255,np.uint8); oy=(S-crop.shape[0])//2; ox=(S-crop.shape[1])//2
    out[oy:oy+crop.shape[0],ox:ox+crop.shape[1]]=crop
    Image.fromarray(out).save(dst,quality=92)
if __name__=='__main__': own(sys.argv[1],sys.argv[2])
