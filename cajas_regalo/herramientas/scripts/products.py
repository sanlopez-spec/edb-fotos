import cv2, numpy as np, sys, json
from collections import deque
def cutout(path, out, thr=246, base_thr=200, base_frac=0.06):
    im=cv2.imread(path)
    h,w=im.shape[:2]
    # fondo = píxeles casi blancos conectados al borde
    near=(im.min(2)>=thr).astype(np.uint8)
    ff=near.copy()
    mask=np.zeros((h+2,w+2),np.uint8)
    bg=np.zeros((h,w),np.uint8)
    # floodfill desde todos los bordes que sean casi blancos
    seeds=[(x,0) for x in range(0,w,7)]+[(x,h-1) for x in range(0,w,7)]+[(0,y) for y in range(0,h,7)]+[(w-1,y) for y in range(0,h,7)]
    num,lab=cv2.connectedComponents(near,connectivity=4)
    border_labels=set(lab[y,x] for x,y in seeds if near[y,x])
    for l in border_labels: bg[lab==l]=1
    fg=(1-bg).astype(np.uint8)
    # cerrar huecos chicos del producto y quitar motas
    n,l2,st,_=cv2.connectedComponentsWithStats(fg,8)
    keep=np.zeros_like(fg)
    big=[i for i in range(1,n) if st[i,4]>0.002*h*w]
    for i in big: keep[l2==i]=1
    # reflejo/óvalo claro bajo la base de la botella: afuera (solo por debajo del último píxel oscuro de cada columna)
    hb=int(h*base_frac)
    ys_=np.where(keep.any(1))[0]
    if len(ys_):
        yb=ys_.max(); y0b=max(0,yb-hb)
        sub=im[y0b:yb+1]; mn=sub.min(2)
        for x in range(w):
            dk=np.where(mn[:,x]<90)[0]
            if len(dk)==0: continue
            lim=dk.max()+1
            col=keep[y0b:yb+1,x]
            light=mn[lim:,x]>base_thr
            col[lim:][light]=0
        keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    # alfa: erosión 1px + suavizado
    a=cv2.erode(keep*255,np.ones((3,3),np.uint8),1)
    a=cv2.GaussianBlur(a,(3,3),0)
    ys,xs=np.where(a>0)
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.dstack([im,a])[y0:y1,x0:x1]
    cv2.imwrite(out,rgba)
    return (int(x1-x0),int(y1-y0))
if __name__=='__main__':
    spec=json.loads(sys.argv[1])
    res={}
    for pid,path in spec.items():
        if isinstance(path,list): res[pid]=cutout(path[0],f'work/prod/{pid}.png',**path[1])
        else: res[pid]=cutout(path,f'work/prod/{pid}.png')
    print(json.dumps(res))
