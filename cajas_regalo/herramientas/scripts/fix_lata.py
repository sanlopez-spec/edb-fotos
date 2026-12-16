import cv2, numpy as np, sys
def fix_can(pid, light=195, banda_inf=0.045, banda_sup=0.22):
    img=cv2.imread(f'work/prod/{pid}.png',cv2.IMREAD_UNCHANGED)
    a=img[...,3].astype(np.uint8).copy(); mn=img[...,:3].min(2); h,w=a.shape
    ys=np.where(a.max(1)>128)[0]; y0,y1=ys.min(),ys.max(); H=y1-y0
    xs0=[];xs1=[]
    for y in range(int(y0+0.55*H),int(y0+0.85*H)):
        r=np.where(a[y]>128)[0]
        if len(r): xs0.append(r.min()); xs1.append(r.max())
    bx0,bx1=int(np.median(xs0)),int(np.median(xs1))
    yb=int(y0+0.88*H); a[yb:,:max(bx0-1,0)]=0; a[yb:,bx1+2:]=0
    yr=int(y1-banda_inf*H); sub=a[yr:]; sub[mn[yr:]>light]=0
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    # mordidas arriba: cáscara convexa solo en la franja superior
    yt=int(y0+banda_sup*H)
    m=(a[:yt]>128).astype(np.uint8)
    cnts,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if cnts:
        hull=cv2.convexHull(np.vstack(cnts)); hm=np.zeros_like(a[:yt])
        cv2.fillConvexPoly(hm,hull,255,lineType=cv2.LINE_AA)
        hm=cv2.erode(hm,np.ones((3,3),np.uint8),1)
        a[:yt]=np.maximum(a[:yt],hm)
    a=cv2.GaussianBlur(a,(3,3),0)
    img[...,3]=a; cv2.imwrite(f'work/prod/{pid}.png',img)
if __name__=='__main__':
    for p in sys.argv[1:]: fix_can(p)
