import cv2, numpy as np, sys
# Saca el reflejo/sombra clara que queda debajo de la base de una botella recortada.
def limpiar(p, band=0.06, light_min=150):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED); h,w=im.shape[:2]
    y0=int(h*(1-band)); sub=im[y0:]
    hsv=cv2.cvtColor(sub[...,:3],cv2.COLOR_BGR2HSV); V=hsv[...,2].astype(int); S=hsv[...,1].astype(int)
    a=sub[...,3].copy()
    a[sub[...,:3].min(2)>light_min]=0
    for x in range(w):
        dark=np.where((V[:,x]<55)&(a[:,x]>0))[0]
        if len(dark)==0: continue
        last=dark.max()
        col=(S[last+1:,x]<30)&(V[last+1:,x]>60)
        a[last+1:,x][col]=0
    sub[...,3]=a; im[y0:]=sub
    m=(im[...,3]>0).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8); big=1+np.argmax(st[1:,4]); m[lab!=big]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    af=cv2.GaussianBlur(m.astype(np.float32)*255,(3,3),0).astype(np.uint8)
    im[...,3]=np.minimum(im[...,3],af)
    ys,xs=np.where(im[...,3]>0); im=im[ys.min():ys.max()+1, xs.min():xs.max()+1]
    cv2.imwrite(p,im); return im.shape
if __name__=='__main__':
    for p in sys.argv[1:]: print(p,limpiar(p))
