import cv2, numpy as np, sys, json
# Limpieza que conserva la textura real del kraft:
# detecta motas/abollones y líneas (rayas, pliegues, marcas de la onda del cartón)
# y las rellena con textura del cartón vecino. La impresión no se toca.

def print_mask(L, a, zonas, top_px, area_min=60):
    Lm=cv2.medianBlur(L,31).astype(np.int16)
    core=((L<115)&(a>200)).astype(np.uint8)
    rel=((L.astype(np.int16)<Lm-22)&(a>200)).astype(np.uint8)
    zona=np.zeros_like(core)
    for x0,y0,x1,y1 in zonas: zona[max(0,y0-top_px):max(0,y1-top_px),x0:x1]=1
    cand=core|(rel&zona)
    n,lab,st,cen=cv2.connectedComponentsWithStats(cand,8)
    keep=np.zeros_like(core)
    for i in range(1,n):
        cx,cy=cen[i]
        if st[i,4]>=area_min or zona[int(cy),int(cx)]: keep[lab==i]=1
    return keep

def edge_band(L, side, central, max_rows=25, tol=4.0):
    H=L.shape[0]; rows=L[:, central[0]:central[1]].mean(1)
    if side=='top': ref=np.median(rows[22:45]); idx=range(0,max_rows)
    else: ref=np.median(rows[H-45:H-22]); idx=range(H-1,H-1-max_rows,-1)
    last=None
    for i in idx:
        if abs(rows[i]-ref)>tol: last=i
    if last is None: return 0
    return (last+2) if side=='top' else (H-last+1)

def limpiar(path_in, path_out, top_px=0, margen=22, zonas=(), dbg=None):
    im=cv2.imread(path_in,cv2.IMREAD_UNCHANGED)
    bgr_all=im[...,:3].copy(); a_all=im[...,3]
    bgr=bgr_all[top_px:].copy(); a=a_all[top_px:]
    H,W=a.shape
    transp=(a<128).astype(np.uint8)
    if transp.any(): bgr=cv2.inpaint(bgr,transp,5,cv2.INPAINT_TELEA)
    L=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
    pm=print_mask(L,a,zonas,top_px)
    pm_d=cv2.dilate(pm,np.ones((9,9),np.uint8))
    filled=cv2.inpaint(bgr,cv2.dilate(pm,np.ones((7,7),np.uint8)),7,cv2.INPAINT_TELEA)
    smooth=cv2.GaussianBlur(cv2.medianBlur(filled,31).astype(np.float32),(0,0),5)
    D=filled.astype(np.float32)-smooth                     # detalle (sin impresión)
    Dl=cv2.cvtColor(np.clip(filled,0,255),cv2.COLOR_BGR2GRAY).astype(np.float32)-cv2.cvtColor(np.clip(smooth,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
    # zonas que no se analizan: impresión, márgenes, cantos
    central=(int(W*0.2),int(W*0.8))
    t=edge_band(L,'top',central); b=edge_band(L,'bottom',central)
    base_ok=(pm_d==0)&(transp==0)
    base_ok[:, :margen]=False; base_ok[:, W-margen:]=False
    banda=np.zeros((H,W),bool)
    if t: banda[:t]=True
    if b: banda[H-b:]=True
    valid=base_ok&(~banda)
    v=Dl[valid]; sig=float(np.median(np.abs(v-np.median(v)))*1.4826)
    # 1) motas, abollones, rayas marcadas
    T=max(6.0,3.2*sig)
    spot=((np.abs(Dl)>T)&base_ok).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(spot,8)
    spots=np.zeros_like(spot)
    for i in range(1,n):
        en_banda=banda[lab==i].mean()>0.5
        if st[i,4]>=4 and (not en_banda or st[i,2]<80): spots[lab==i]=1
    # 2) líneas largas tenues (pliegues, onda del cartón): promedio direccional
    lines=np.zeros_like(spot)
    for k,(kx,ky) in enumerate([(61,1),(1,61)]):
        Dd=cv2.blur(Dl,(kx,ky))
        Tl=max(2.0,1.25*sig)
        cand=((np.abs(Dd)>Tl)&valid).astype(np.uint8)
        n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
        for i in range(1,n):
            w,h=st[i,2],st[i,3]
            largo,ancho=(w,h) if k==0 else (h,w)
            x,y=st[i,0],st[i,1]
            cerca_borde=(k==1 and (x<35 or x+w>W-35)) or (k==0 and (y<30 or y+h>H-30))
            if largo>=70 and ancho<=10 and not cerca_borde: lines[lab==i]=1
    M=(spots|lines)
    M=cv2.dilate(M,np.ones((5,5),np.uint8))
    M=(M>0)&base_ok
    M=M.astype(np.uint8)
    # relleno con textura vecina sana
    src_ok=((M==0)&valid).astype(np.uint8)
    fillD=np.zeros_like(D); done=np.zeros((H,W),bool)
    offs=[(14,0),(-14,0),(0,14),(0,-14),(20,10),(-20,-10),(10,-20),(-10,20),(28,0),(-28,0),(0,28),(0,-28),(40,20),(-40,-20)]
    for dy,dx in offs:
        Ms=np.roll(np.roll(src_ok,-dy,0),-dx,1).astype(bool)
        Dsh=np.roll(np.roll(D,-dy,0),-dx,1)
        sel=(M>0)&(~done)&Ms
        fillD[sel]=Dsh[sel]; done|=sel
    rest=(M>0)&(~done)
    rng=np.random.default_rng(3)
    fillD[rest]=rng.normal(0,sig*0.8,(int(rest.sum()),3)).astype(np.float32)
    fill=smooth+fillD
    m=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.0)[...,None]
    out=bgr.astype(np.float32)*(1-m)+fill*m
    res=bgr_all.copy(); res[top_px:]=np.clip(out+0.5,0,255).astype(np.uint8)
    res[top_px:][transp>0]=bgr_all[top_px:][transp>0]
    cv2.imwrite(path_out,np.dstack([res,a_all]))
    if dbg:
        vis=cv2.cvtColor(L,cv2.COLOR_GRAY2BGR); vis[spots>0]=(255,0,255); vis[lines>0]=(0,200,255)
        cv2.imwrite(dbg,vis,[cv2.IMWRITE_JPEG_QUALITY,88])
    return {'sigma_grano':round(sig,2),'umbral':round(T,1),'px_motas':int(spots.sum()),'px_lineas':int(lines.sum()),'px_relleno':int(M.sum()),'bordes':[t,b]}

if __name__=='__main__':
    cfg=json.loads(sys.argv[1]); rep={}
    for k,v in cfg.items():
        rep[k]=limpiar(v['in'],v['out'],v.get('top',0),v.get('margen',22),[tuple(z) for z in v.get('zonas',[])],v.get('dbg'))
    print(json.dumps(rep))
