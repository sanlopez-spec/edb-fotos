import cv2, numpy as np, json
P='fuentes/caja1/'
F_FRENTE=P+'WhatsApp Image 2026-12-15 at 1.38.20 PM.jpeg'
F_ABIERTA=P+'WhatsApp Image 2026-12-15 at 1.38.21 PM (1).jpeg'
F_CERRADA=P+'WhatsApp Image 2026-12-15 at 1.38.21 PM.jpeg'
TARGET=np.array([205,170,125],float)  # RGB kraft objetivo
meta={}

def largest_component(a):
    m=(a>127).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    if n<=1: return a
    i=1+np.argmax(st[1:,4])
    keep=(lab==i)
    # fill holes inside the kept component except intentional ones handled later
    out=a.copy(); out[~keep]=0
    return out

def kraft_gain(rgb, mask):
    sel=rgb[mask].astype(float)
    hsv=cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_RGB2HSV)[mask]
    ok=(hsv[:,2]>90)&(hsv[:,2]<245)&(hsv[:,1]>40)
    mean=sel[ok].mean(0)
    return TARGET/mean, mean

def apply_gain(rgb,g,shoulder=True,shadow_keep=0.0):
    g=g.astype(np.float32)
    if shadow_keep>0:
        L=rgb.astype(np.float32).mean(2,keepdims=True)
        w=np.clip((L-50)/130.0,0,1)          # 0 en sombras, 1 en luces
        w=(1-shadow_keep)+shadow_keep*w
        gg=1+(g-1)*w
        x=rgb.astype(np.float32)*gg
    else:
        x=rgb.astype(np.float32)*g
    if shoulder:  # compresión suave de altas luces para no quemar
        k=225.0
        hi=x>k
        x[hi]=k+(255-k)*(1-np.exp(-(x[hi]-k)/(255-k)))
    return np.clip(x,0,255).astype(np.uint8)

# ---------- 1) FRENTE: caja parada, tapa de frente -> rectificar ----------
im=cv2.imread(F_FRENTE)[...,::-1]
src=np.float32([[60,66],[1539,59],[1520,905],[85,910]])
W=1460; H=int(round(W/1.70))
dst=np.float32([[0,0],[W-1,0],[W-1,H-1],[0,H-1]])
M=cv2.getPerspectiveTransform(src,dst)
face=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# retoque: raspón claro en el borde inferior (daño del cartón, no del producto)
L=cv2.cvtColor(face,cv2.COLOR_RGB2GRAY).astype(np.int16)
med=cv2.medianBlur(face,31); Lm=cv2.cvtColor(med,cv2.COLOR_RGB2GRAY).astype(np.int16)
scr=np.zeros((H,W),np.uint8)
band=slice(H-40,H)
scr[band]=((L[band]-Lm[band])>14).astype(np.uint8)
scr=cv2.dilate(scr,np.ones((5,5),np.uint8))
face=cv2.inpaint(face,scr,6,cv2.INPAINT_TELEA)
L=cv2.cvtColor(face,cv2.COLOR_RGB2GRAY).astype(np.int16); med=cv2.medianBlur(face,31); Lm=cv2.cvtColor(med,cv2.COLOR_RGB2GRAY).astype(np.int16)
scr2=np.zeros((H,W),np.uint8); b2=slice(H-14,H)
scr2[b2]=((L[b2]-Lm[b2])>7).astype(np.uint8); scr2=cv2.dilate(scr2,np.ones((5,9),np.uint8))
face=cv2.inpaint(face,scr2,5,cv2.INPAINT_TELEA)
# borde superior: motas oscuras (marcos de cuadros detrás) y brillo blanco
L=cv2.cvtColor(face,cv2.COLOR_RGB2GRAY).astype(np.int16); med=cv2.medianBlur(face,31); Lm=cv2.cvtColor(med,cv2.COLOR_RGB2GRAY).astype(np.int16)
scr3=np.zeros((H,W),np.uint8); b3=slice(0,16)
scr3[b3]=(np.abs(L[b3]-Lm[b3])>16).astype(np.uint8); scr3=cv2.dilate(scr3,np.ones((5,7),np.uint8))
face=cv2.inpaint(face,scr3,5,cv2.INPAINT_TELEA)
# motas oscuras chicas fuera de la zona impresa
L=cv2.cvtColor(face,cv2.COLOR_RGB2GRAY).astype(np.int16); med=cv2.medianBlur(face,21); Lm=cv2.cvtColor(med,cv2.COLOR_RGB2GRAY).astype(np.int16)
dark=((Lm-L)>22).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(dark,8)
spk=np.zeros_like(dark)
px0,px1=int(W*0.255),int(W*0.75); py0,py1=int(H*0.14),int(H*0.82)
for i in range(1,n):
    x,y,w_,h_,a_=st[i]
    if a_<60 and not (px0<x<px1 and py0<y<py1): spk[lab==i]=1
spk=cv2.dilate(spk,np.ones((5,5),np.uint8))
face=cv2.inpaint(face,spk,4,cv2.INPAINT_TELEA)
# borde superior prolijo: espejar textura de las filas 8-15 y agregar un filo de luz parejo
face[0:8]=face[8:16][::-1]
hl=np.array([1.12,1.07,1.03],np.float32)[:,None,None]
face[0:3]=np.clip(face[0:3].astype(np.float32)*hl,0,255).astype(np.uint8)
mask=np.ones((H,W),bool)
g,mean=kraft_gain(face,mask); meta['frente_mean']=mean.tolist(); meta['frente_gain']=g.tolist()
face=apply_gain(face,g)
a=np.full((H,W),255,np.uint8)
# borde 1px suavizado
a[0,:]=a[-1,:]=a[:,0]=a[:,-1]=128
cv2.imwrite('work/base_frente.png',np.dstack([face[...,::-1],a]))
meta['frente_size']=[W,H]

# ---------- 2) CERRADA 3/4 ----------
im=cv2.imread(F_CERRADA)[...,::-1]
al=cv2.imread('work/cerrada34b_rembg.png',cv2.IMREAD_UNCHANGED)[...,3]
al=largest_component(al)
top=np.zeros(al.shape,np.uint8)
cv2.fillPoly(top,[np.array([[250,280],[1300,280],[1450,760],[150,780]],np.int32)],1)
# igualar el tono: tapa (luces) con curva por canal hacia la caja de frente; cara delantera (sombra) con ganancia cálida
ref=cv2.imread('work/base_frente.png')[...,:3][...,::-1]
def pct(rgb,mask):
    hsv=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV)
    ok=mask&(hsv[...,2]>90)&(hsv[...,1]>40)
    return np.percentile(rgb[ok].astype(float),[50,90],axis=0)
pr=pct(ref,np.ones(ref.shape[:2],bool)); ps=pct(im,(al>250)&(top>0))
curve=np.zeros_like(im)
for c in range(3):
    xs=np.log(np.minimum(ps[:,c],252)/255.0); ys=np.log(pr[:,c]/255.0)
    d=xs[1]-xs[0]
    gm=float(np.clip((ys[1]-ys[0])/d,0.8,1.3)) if abs(d)>1e-3 else 1.0
    lk=ys[0]-gm*xs[0]
    lut=np.clip(255*np.exp(lk)*(np.arange(256)/255.0)**gm,0,255).astype(np.uint8)
    curve[...,c]=lut[im[...,c]]
# ajuste fino de medias (el rojo venía saturado en la foto original)
hsvc=cv2.cvtColor(curve,cv2.COLOR_RGB2HSV)
okc=(al>250)&(top>0)&(hsvc[...,2]>90)
hsvr=cv2.cvtColor(ref,cv2.COLOR_RGB2HSV); okr=hsvr[...,2]>90
fix=ref[okr].astype(float).mean(0)/curve[okc].astype(float).mean(0)
curve=np.clip(curve.astype(np.float32)*fix.astype(np.float32),0,255).astype(np.uint8)
meta['cerrada_fix']=fix.tolist()
h2,w2=al.shape; yy2,xx2=np.mgrid[0:h2,0:w2]
frontface=(yy2>853+(821-853)*(xx2-32)/(1573-32)+12)&(al>250)
fm=im[frontface].astype(float).mean(0)
gdark=np.array([132,107,78],float)/fm
warm=np.clip(im.astype(np.float32)*gdark.astype(np.float32),0,255)
edge_y=853+(821-853)*(xx2-32)/(1573-32)
w=np.clip((edge_y+4-yy2)/8.0,0,1)[...,None].astype(np.float32)   # 1 = tapa, 0 = cara delantera
im2=np.clip(curve.astype(np.float32)*w+warm*(1-w),0,255).astype(np.uint8)
meta['cerrada_front_mean']=fm.tolist()
cv2.imwrite('work/base_cerrada.png',np.dstack([im2[...,::-1],al]))

# ---------- 3) ABIERTA ----------
im=cv2.imread(F_ABIERTA)[...,::-1]
al=cv2.imread('work/abierta1_rembg.png',cv2.IMREAD_UNCHANGED)[...,3].copy()
al=largest_component(al)
h,w=al.shape
# cara exterior de la pared delantera (sombra): sumar el trapecio completo
front=np.array([[82,1484],[1226,1446],[1150,1500],[160,1529]],np.int32)
cv2.fillPoly(al,[front],255)
# todo lo que esté por debajo del borde inferior de la pared delantera: afuera
yy,xx=np.mgrid[0:h,0:w]
def line_y(x,p,q): return p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])
below=yy>line_y(xx,(160,1529),(1150,1500))+1
al[below & (xx>100) & (xx<1200)]=0
# fuera de las aristas verticales delanteras (izq y der) por debajo del borde
left_edge=(yy>1484)&(xx< (82+(yy-1484)*(160-82)/(1529-1484)) )
right_edge=(yy>1446)&(xx> (1226+(yy-1446)*(1150-1226)/(1500-1446)) )
al[left_edge]=0; al[right_edge]=0
# hebras de viruta que sobresalen por fuera de la pared derecha
xr=1088+0.2417*(yy-875)
rng_y=(yy>882)&(yy<1440)
al[rng_y&(xx>xr+1)]=0
al[rng_y&(xx<=xr)&(xx>xr-70)]=255
xl=187-0.1798*(yy-900)
rng_l=(yy>906)&(yy<1476)
al[rng_l&(xx<xl-1)]=0
al[rng_l&(xx>=xl)&(xx<xl+70)]=255
# agujero de la manija: transparente donde se ve la pared gris
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV)
reg=np.zeros_like(al,bool); reg[165:255,455:755]=True
gray=(hsv[...,1]<70)&reg
gray=cv2.morphologyEx(gray.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)).astype(bool)
al[gray]=0
# suavizar borde
al=cv2.GaussianBlur(al,(3,3),0)
# corrección de color con el panel interior de la tapa
lid=np.zeros_like(al,bool)
cv2.fillPoly(lid.view(np.uint8),[np.array([[230,420],[1030,400],[1040,820],[240,840]],np.int32)],1)
g,mean=kraft_gain(im,lid.astype(bool)); meta['abierta_mean']=mean.tolist(); meta['abierta_gain']=g.tolist()
im2=apply_gain(im,g)
cv2.imwrite('work/base_abierta.png',np.dstack([im2[...,::-1],al]))
json.dump(meta,open('work/base_meta.json','w'),indent=1)
print(json.dumps(meta,indent=1))
