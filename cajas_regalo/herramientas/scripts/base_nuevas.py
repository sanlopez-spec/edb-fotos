import cv2, numpy as np, json
P='fuentes/envio2/'
ref=cv2.imread('work/base_frente.png')[...,:3][...,::-1]
def pct(rgb,mask):
    hsv=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV)
    ok=mask&(hsv[...,2]>90)&(hsv[...,1]>40)
    return np.percentile(rgb[ok].astype(float),[50,90],axis=0)
pr=pct(ref,np.ones(ref.shape[:2],bool))
def match(rgb,mask):
    ps=pct(rgb,mask); out=np.zeros_like(rgb)
    for c in range(3):
        xs=np.log(np.minimum(ps[:,c],252)/255.0); ys=np.log(pr[:,c]/255.0); d=xs[1]-xs[0]
        gm=float(np.clip((ys[1]-ys[0])/d,0.8,1.3)) if abs(d)>1e-3 else 1.0
        lk=ys[0]-gm*xs[0]
        lut=np.clip(255*np.exp(lk)*(np.arange(256)/255.0)**gm,0,255).astype(np.uint8)
        out[...,c]=lut[rgb[...,c]]
    # ajuste fino de medias
    hs=cv2.cvtColor(out,cv2.COLOR_RGB2HSV); ok=mask&(hs[...,2]>90)
    hr=cv2.cvtColor(ref,cv2.COLOR_RGB2HSV); okr=hr[...,2]>90
    fix=ref[okr].astype(float).mean(0)/out[ok].astype(float).mean(0)
    return np.clip(out.astype(np.float32)*fix.astype(np.float32),0,255).astype(np.uint8)

def clean_edges(face,H,W):
    # motas oscuras chicas fuera de la zona impresa no se tocan acá (caja nueva, limpia)
    return face

# ---- caja ilustrada con 3 divisiones: cara de 30 x 34 cm ----
im=cv2.imread(P+'WhatsApp Image 2026-12-15 at 2.23.26 PM.jpeg')[...,::-1]
src=np.float32([[66,101],[919,102],[866,1028],[97,1015]])
W=860; H=int(round(W*34/30))
M=cv2.getPerspectiveTransform(src,np.float32([[0,0],[W-1,0],[W-1,H-1],[0,H-1]]))
face=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
face=match(face,np.ones((H,W),bool))
a=np.full((H,W),255,np.uint8); a[0,:]=a[-1,:]=a[:,0]=a[:,-1]=128
cv2.imwrite('work/base_ilustrada.png',np.dstack([face[...,::-1],a]))

# ---- caja con logo y manijas: cara de 22 x 32 cm + manijas arriba ----
im=cv2.imread(P+'WhatsApp Image 2026-12-15 at 2.23.27 PM (2).jpeg')[...,::-1]
al=cv2.imread('work/logo_03_rembg.png',cv2.IMREAD_UNCHANGED)[...,3]
n,lab,st,_=cv2.connectedComponentsWithStats((al>127).astype(np.uint8),8)
keep=(lab==1+np.argmax(st[1:,4]))
al=np.where(keep,al,0).astype(np.uint8)
src=np.float32([[183,158],[780,171],[742,989],[194,991]])
W2=600; H2=int(round(W2*32/22)); top=170
M=cv2.getPerspectiveTransform(src,np.float32([[0,top],[W2-1,top],[W2-1,top+H2-1],[0,top+H2-1]]))
rgb=cv2.warpPerspective(im,M,(W2,top+H2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
aw=cv2.warpPerspective(al,M,(W2,top+H2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
# la cara: alfa lleno dentro del rectángulo (las manijas quedan con el alfa del recorte)
aw[top:top+H2,:]=255; aw[top+H2-1,:]=128; aw[top:,0]=128; aw[top:,-1]=128
facemask=np.zeros(aw.shape,bool); facemask[top:,:]=True
rgb=match(rgb,facemask)
cv2.imwrite('work/base_logo.png',np.dstack([rgb[...,::-1],aw]))
json.dump({'ilustrada':{'w_px':W,'h_px':H,'ancho_cm':30,'top_px':0},'logo':{'w_px':W2,'h_px':H2,'ancho_cm':22,'top_px':top}},open('work/bases_nuevas.json','w'),indent=1)
print('ok')
