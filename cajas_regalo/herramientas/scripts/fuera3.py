import cv2, numpy as np, json, sys
sys.path.insert(0,'scripts')
from compose import *

def aspect(pid):
    im_=cv2.imread(f"work/prod/{pid}.png",cv2.IMREAD_UNCHANGED); return im_.shape[1]/im_.shape[0]

def glass_alpha(img,amin=0.18):
    out=img.copy(); lum=img[...,:3].min(2)
    t=np.clip((1.0-lum)/0.35,0,1); a=np.maximum(t,amin)
    out[...,3]=img[...,3]*a
    aa=np.clip(a,1e-3,1)[...,None]
    out[...,:3]=np.clip((img[...,:3]-(1-aa))/aa,0,1)
    return out

def render(spec,out_path):
    base=load_rgba(spec['caja'])
    acm=spec['caja_ancho_cm']; top_px=spec.get('caja_top_px',0)
    bw=base.shape[1]; ppcb=bw/acm
    box_h_cm=base.shape[0]/ppcb
    k=spec.get('cerca',1.06); gap=spec.get('gap',0.3)
    items=spec['items']
    for it in items:
        it['_k']=k*it.get('k',1.0); it['_w']=it['alto']*aspect(it['id'])*it['_k']
    xcur=spec.get('L0',-4.0)
    for it in [i for i in items if i.get('lado')=='izq']:
        it.setdefault('x_cm',xcur+it['_w']/2); xcur=it['x_cm']+it['_w']/2+gap
    xcur=spec.get('R0',acm+4.0)
    for it in [i for i in items if i.get('lado')=='der'][::-1]:
        it.setdefault('x_cm',xcur-it['_w']/2); xcur=it['x_cm']-it['_w']/2-gap
    adel=spec.get('adelante_cm',0.7)
    minx=min([0]+[it['x_cm']-it['_w']/2 for it in items]); maxx=max([acm]+[it['x_cm']+it['_w']/2 for it in items])
    maxh=max([box_h_cm]+[it['alto']*it['_k']-adel-it.get('dy_cm',0) for it in items])
    max_dy=max([0]+[it.get('dy_cm',0) for it in items])
    wcm=maxx-minx; hcm=maxh+adel+max_dy+1.2
    ppc=min(spec.get('ancho_max',1170)/wcm, spec.get('alto_max',1060)/hcm)
    b=resize_rgba(base,ppc/ppcb); bh,bwp=b.shape[:2]
    x0=int(round(W/2-((minx+maxx)/2)*ppc))
    y_floor=int(round(W/2+hcm*ppc/2-(1.0+max_dy)*ppc))
    canvas=np.ones((W,W,3),np.float32)
    canvas*=ellipse_shadow(canvas.shape,x0+bwp/2,y_floor+4,bwp/2*1.02,10,10,0.42)
    canvas*=ellipse_shadow(canvas.shape,x0+bwp/2,y_floor+14,bwp/2*1.08,24,22,0.18)
    over(canvas,b,x0,y_floor-bh)
    face_clip=np.zeros(canvas.shape[:2],np.float32)
    ftop=y_floor-bh+int(round(top_px*ppc/ppcb)); face_clip[ftop:y_floor,x0:x0+bwp]=1
    prods=[]
    for n,it in enumerate(items):
        img=load_rgba(f"work/prod/{it['id']}.png")
        if it.get('vidrio'): img=glass_alpha(img,it.get('vidrio_min',0.18))
        hpx=it['alto']*ppc*it['_k']; img=resize_rgba(img,hpx/img.shape[0])
        img=tint(img,(0.985,0.99,1.0),0.985)
        h,w=img.shape[:2]
        xc=x0+it['x_cm']*ppc; base_y=y_floor+adel*ppc+it.get('dy_cm',0)*ppc+it.get('dy',0)
        prods.append((it,img,int(round(xc-w/2)),int(round(base_y-h)),n))
    drawn=np.zeros(canvas.shape[:2],np.float32)
    for it,img,x,y,n in sorted(prods,key=lambda t:(t[0].get('dy_cm',0)+t[0].get('dy',0)/ppc,t[0].get('z',0),t[4])):
        m=img[...,3]; h,w=m.shape
        front=(it.get('dy_cm',0)+it.get('dy',0)/ppc)>0.3
        canvas*=shadow_layer(canvas.shape,m,x,y,22 if front else 16,0.13 if front else 0.20,dx=spec.get('sombra_dx',22),dy=-6,clip=face_clip*(1-drawn))
        if front and drawn.any():
            canvas*=shadow_layer(canvas.shape,m,x,y,9,0.22,dx=14,dy=-4,clip=drawn)
        canvas*=ellipse_shadow(canvas.shape,x+w/2+6,y+h-2,w*0.52,7,5,0.55)
        canvas*=ellipse_shadow(canvas.shape,x+w/2+14,y+h+2,w*0.75,16,12,0.22)
        over(canvas,img,x,y)
        H_,W_=drawn.shape
        xa,ya=max(x,0),max(y,0); xb,yb=min(x+w,W_),min(y+h,H_)
        drawn[ya:yb,xa:xb]=np.maximum(drawn[ya:yb,xa:xb],m[ya-y:yb-y,xa-x:xb-x])
    save(canvas,out_path); return out_path

if __name__=='__main__':
    spec=json.load(open(sys.argv[1])); print(render(spec,sys.argv[2]))
