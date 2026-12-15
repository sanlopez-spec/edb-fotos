import cv2, numpy as np, json, sys
sys.path.insert(0,'scripts')
from compose import *
# Compositor v4: igual que v3 + zona de diseño que no se puede tapar (control automático)
# + productos parados ARRIBA de la caja ("sobre_caja").
def aspect(pid):
    im_=cv2.imread(f"work/prod/{pid}.png",cv2.IMREAD_UNCHANGED); return im_.shape[1]/im_.shape[0]
def glass_alpha(img,amin=0.18):
    out=img.copy(); lum=img[...,:3].min(2)
    t=np.clip((1.0-lum)/0.35,0,1); a=np.maximum(t,amin)
    out[...,3]=img[...,3]*a
    aa=np.clip(a,1e-3,1)[...,None]
    out[...,:3]=np.clip((img[...,:3]-(1-aa))/aa,0,1)
    return out

def render(spec,out_path,verbose=True):
    base=load_rgba(spec['caja'])
    acm=spec['caja_ancho_cm']; top_px=spec.get('caja_top_px',0)
    bw=base.shape[1]; ppcb=bw/acm
    box_h_cm=base.shape[0]/ppcb; face_h_cm=(base.shape[0]-top_px)/ppcb
    k=spec.get('cerca',1.06); items=spec['items']
    for it in items:
        it['_k']=(spec.get('cerca_arriba',0.98) if it.get('sobre_caja') else k)*it.get('k',1.0)
        it['_w']=it['alto']*aspect(it['id'])*it['_k']
    adel=spec.get('adelante_cm',0.7); hide=spec.get('oculto_cm',0.35)
    minx=min([0]+[it['x_cm']-it['_w']/2 for it in items]); maxx=max([acm]+[it['x_cm']+it['_w']/2 for it in items])
    tops=[box_h_cm]
    for it in items:
        if it.get('sobre_caja'): tops.append(face_h_cm+it['alto']*it['_k']-hide)
        else: tops.append(it['alto']*it['_k']-adel-it.get('dy_cm',0))
    maxh=max(tops); max_dy=max([0]+[it.get('dy_cm',0) for it in items])
    wcm=maxx-minx; hcm=maxh+adel+max_dy+1.2
    ppc=min(spec.get('ancho_max',1170)/wcm, spec.get('alto_max',1060)/hcm)
    b=resize_rgba(base,ppc/ppcb); bh,bwp=b.shape[:2]
    x0=int(round(W/2-((minx+maxx)/2)*ppc))
    y_floor=int(round(W/2+hcm*ppc/2-(1.0+max_dy)*ppc))
    face_top=y_floor-bh+int(round(top_px*ppc/ppcb))
    canvas=np.ones((W,W,3),np.float32)
    canvas*=ellipse_shadow(canvas.shape,x0+bwp/2,y_floor+4,bwp/2*1.02,10,10,0.42)
    canvas*=ellipse_shadow(canvas.shape,x0+bwp/2,y_floor+14,bwp/2*1.08,24,22,0.18)
    drawn=np.zeros(canvas.shape[:2],np.float32)
    def place(img,x,y):
        h,w=img.shape[:2]; H_,W_=drawn.shape
        xa,ya=max(x,0),max(y,0); xb,yb=min(x+w,W_),min(y+h,H_)
        drawn[ya:yb,xa:xb]=np.maximum(drawn[ya:yb,xa:xb],img[ya-y:yb-y,xa-x:xb-x,3])
    def prep(it):
        img=load_rgba(f"work/prod/{it['id']}.png")
        if it.get('vidrio'): img=glass_alpha(img,it.get('vidrio_min',0.18))
        img=resize_rgba(img,it['alto']*ppc*it['_k']/img.shape[0])
        return tint(img,(0.985,0.99,1.0),0.985)
    # 1) productos arriba de la caja (van antes: el canto de la caja tapa su base)
    for it in [i for i in items if i.get('sobre_caja')]:
        img=prep(it); h,w=img.shape[:2]
        x=int(round(x0+it['x_cm']*ppc-w/2)); y=int(round(face_top+hide*ppc-h))
        canvas*=ellipse_shadow(canvas.shape,x+w/2+4,face_top+2,w*0.5,4,4,0.35)
        over(canvas,img,x,y); place(img,x,y)
    # 2) caja
    over(canvas,b,x0,y_floor-bh)
    on_top=drawn.copy()
    # sombra de contacto suave en el canto de arriba, debajo de cada producto apoyado arriba
    if on_top.any():
        cols=(on_top[:face_top+1].max(0)>0.5).astype(np.float32)
        band=np.zeros(canvas.shape[:2],np.float32)
        hh=max(2,int(round(0.3*ppc))); band[face_top:face_top+hh,:]=cols[None,:]
        band=cv2.GaussianBlur(band,(0,0),3)
        canvas*=(1-0.20*band)[...,None]
    face_clip=np.zeros(canvas.shape[:2],np.float32); face_clip[face_top:y_floor,x0:x0+bwp]=1
    drawn=np.zeros_like(drawn)
    prods=[]
    for n,it in enumerate([i for i in items if not i.get('sobre_caja')]):
        img=prep(it); h,w=img.shape[:2]
        xc=x0+it['x_cm']*ppc; base_y=y_floor+adel*ppc+it.get('dy_cm',0)*ppc
        prods.append((it,img,int(round(xc-w/2)),int(round(base_y-h)),n))
    for it,img,x,y,n in sorted(prods,key=lambda t:(t[0].get('dy_cm',0),t[0].get('z',0),t[4])):
        m=img[...,3]; h,w=m.shape
        front=it.get('dy_cm',0)>0.3
        canvas*=shadow_layer(canvas.shape,m,x,y,22 if front else 16,0.13 if front else 0.20,dx=spec.get('sombra_dx',22),dy=-6,clip=face_clip*(1-drawn))
        if front and drawn.any(): canvas*=shadow_layer(canvas.shape,m,x,y,9,0.22,dx=14,dy=-4,clip=drawn)
        canvas*=ellipse_shadow(canvas.shape,x+w/2+6,y+h-2,w*0.52,7,5,0.55)
        canvas*=ellipse_shadow(canvas.shape,x+w/2+14,y+h+2,w*0.75,16,12,0.22)
        over(canvas,img,x,y); place(img,x,y)
    # control: ningún producto sobre el diseño de la caja
    rep={}
    if spec.get('diseno'):
        dx0,dx1,dy0,dy1=spec['diseno']; mg=spec.get('margen_diseno_cm',0.3)
        rx0=int(round(x0+(dx0-mg)*ppc)); rx1=int(round(x0+(dx1+mg)*ppc))
        ry0=int(round(face_top+(dy0-mg)*ppc)); ry1=int(round(face_top+(dy1+mg)*ppc))
        sub=drawn[max(ry0,0):ry1,max(rx0,0):rx1]
        rep['px_sobre_diseno']=int((sub>0.08).sum())
    rep['px_por_cm']=round(ppc,1); rep['ancho_total_cm']=round(wcm,1)
    save(canvas,out_path)
    if verbose: print(out_path,json.dumps(rep))
    return rep

if __name__=='__main__':
    spec=json.load(open(sys.argv[1])); render(spec,sys.argv[2])
