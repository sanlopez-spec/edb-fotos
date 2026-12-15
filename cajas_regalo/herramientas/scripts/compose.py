import cv2, numpy as np, json, sys, os
W=1280
def load_rgba(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    return im.astype(np.float32)/255.0   # BGRA float

def over(dst,src,x,y,alpha_mul=1.0):
    """src BGRA float sobre dst BGR float en (x,y) arriba-izq; recorta bordes"""
    h,w=src.shape[:2]; H,Wd=dst.shape[:2]
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,Wd),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    s=src[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:4]*alpha_mul
    dst[y0:y1,x0:x1]=dst[y0:y1,x0:x1]*(1-a)+s[...,:3]*a

def shadow_layer(shape,mask,x,y,blur,opacity,dx=0,dy=0,clip=None):
    """devuelve un multiplicador de sombra (H,W,1)"""
    H,Wd=shape[:2]; m=np.zeros((H,Wd),np.float32)
    h,w=mask.shape
    x0,y0=max(x+dx,0),max(y+dy,0); x1,y1=min(x+dx+w,Wd),min(y+dy+h,H)
    if x1>x0 and y1>y0: m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],mask[y0-(y+dy):y1-(y+dy),x0-(x+dx):x1-(x+dx)])
    if blur>0: m=cv2.GaussianBlur(m,(0,0),blur)
    if clip is not None: m=m*clip
    return (1-opacity*m)[...,None]

def ellipse_shadow(shape,cx,cy,rx,ry,blur,opacity):
    m=np.zeros(shape[:2],np.float32)
    cv2.ellipse(m,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,1.0,-1,cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),blur)
    return (1-opacity*m)[...,None]

def resize_rgba(im,scale=None,size=None):
    if size is None: size=(max(1,int(round(im.shape[1]*scale))),max(1,int(round(im.shape[0]*scale))))
    interp=cv2.INTER_AREA if size[0]<im.shape[1] else cv2.INTER_CUBIC
    # premultiplicar para evitar halos
    pm=im.copy(); pm[...,:3]*=pm[...,3:4]
    r=cv2.resize(pm,size,interpolation=interp)
    a=np.clip(r[...,3:4],1e-4,1); r[...,:3]=np.where(r[...,3:4]>1e-4,r[...,:3]/a,0)
    return np.clip(r,0,1)

def tint(im,mult=(0.96,0.98,1.0),bright=0.97):
    out=im.copy(); out[...,:3]=np.clip(out[...,:3]*np.array(mult,np.float32)*bright,0,1); return out   # BGR

def save(canvas,path):
    cv2.imwrite(path,np.clip(canvas*255+0.5,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
