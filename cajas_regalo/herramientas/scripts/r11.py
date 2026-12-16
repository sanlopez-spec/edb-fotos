import json, sys
sys.path.insert(0,'scripts')
from lados import lados, maletin, caja3, manijas, W, m, _it
MAL={'caja':'work/base_frente_limpia.png','caja_ancho_cm':50,'diseno':[13.29,36.95,5.24,24.04]}
C3={'caja':'work/base_ilustrada_limpia.png','caja_ancho_cm':30,'diseno':[0.3,29.7,0,34]}
MAN={'caja':'work/base_logo_limpia.png','caja_ancho_cm':22,'caja_top_px':170,'diseno':[0.3,21.7,0,32]}
def fila(elems,xc,dy,gap=0.25,k=1.0):
    """Productos parados delante de la caja (tapan la parte de abajo), de izquierda a derecha, centrados en xc."""
    es=[(e,{}) if isinstance(e,str) else e for e in elems]
    ws=[W(i)*o.get('k',k) for i,o in es]
    tot=sum(ws)+gap*(len(es)-1); x=xc-tot/2; out=[]
    for (i,o),w in zip(es,ws):
        d={'id':i,'alto':m[i]['alto'],'x_cm':round(x+w/2,2),'dy_cm':o.get('dy',dy),'k':o.get('k',k)}
        if o.get('vidrio'): d['vidrio']=True; d['vidrio_min']=o.get('vmin',0.22)
        if o.get('z'): d['z']=o['z']
        out.append(d); x+=w+gap
    return out
def spec(base,items,tapar=False,**kw):
    s=dict(base); s['items']=items; s.update(kw)
    if tapar: s.pop('diseno',None); s['tapar']=True
    return s
# ids
ZUL,FLOR,ANITA,LBM='198877735','361306118','361306287','36786246'
BGOLD,BIPA,BRED,GLL='201162614','205258412','201162615','361305804'
DARWIN,JAAA,JIPA,TEMPLE,GAAA,MINGA='198877742','361305812','213569699','361306140','361305806','388491173'
SOPH,PLEDGE='388491760','388491964'
JWCP,HMUST,SV,TERI='388491099','35689638','58651581','361305585'
TRB,TRD,TRQ='388491156','388491163','388491165'
GDB,GDR,IJW,IJIPA,DELT='388491061','388491074','388490988','388490985','361305934'
BERL,RADLER,BAV='388490983','361305774','58651402'
SEASALT,JALAP='35689752','58651445'
MINGAA,NOREC,WALLACE,ATLAS,MANIPA,CUASI='52852240','52861570','202160493','52861565','197539447','92292507'
STELLA,NOIRE,PGOLD='206647165','361306141','361306144'
VEDETT,SAISON,CHOUFFE,DUVEL,CHIMAY,MONKS,PIRAAT='388491281','388491275','388491153','388491014','388490991','388491175','388491188'
KSMOK,WARST,REEPER,PRETZ='361305755','361305634','361305910','198877758'
PINTA,CALAV='361305692','209260515'
DISA,FRANG,AMARO='37148127','37148128','361305708'
BAIL,AMAR,TAMBO='37148099','37148098','90292879'
HAV,STERE,HERR='58651412','58651414','361306179'
S1888,PERD,ROSE,PERA5='197031206','361306262','197073697','197073695'
G={'vidrio':True}
S={}
S['lc_todos_los_dias']=spec(MAN,manijas([ZUL],[FLOR]))
S['lc_dos_clasicos']=spec(MAN,manijas([ANITA],[LBM]))
S['lc_malbec_cabernet']=spec(MAN,manijas([LBM],[SOPH]))
_bf=fila([VEDETT,CHOUFFE,DUVEL,SAISON,CHIMAY,MONKS,PIRAAT],25.0,1.5,gap=0.12,k=1.02)
_l=_bf[0]['x_cm']-W(VEDETT)*1.02/2; _r=_bf[-1]['x_cm']+W(PIRAAT)*1.02/2
S['belgas']=spec(MAL,[dict(_it(PRETZ,_l+5.0-W(PRETZ)/2,{'dy':1.0,'z':-1})),dict(_it(HMUST,_r-1.8+W(HMUST)/2,{'dy':1.0,'z':-1}))]+_bf,tapar=True)
_c=json.load(open('work/specs4/cervezas.json'))
_c['items']=_c['items']+[dict(_it(PRETZ,18.9,{'dy':1.4})),dict(_it(SV,29.2,{'dy':2.3}))]
S['cervezas']=spec({k:v for k,v in _c.items() if k!='items'},_c['items'],tapar=True)
#S['artesanales']=spec(MAL,lados([BRED,BGOLD],[BIPA,(PRETZ,{'gap':-1.8,'z':-1})],9.4,40.6)+fila([DARWIN,JAAA,TEMPLE,JIPA],25.0,1.7,k=1.02),tapar=True)
S['ambar_ipa_pinta']=spec(MAN,manijas([(PINTA,G),JAAA],[(PINTA,G),JIPA]))
S['tres_artesanales']=spec(C3,[dict(_it(PRETZ,3.6,{'dy':0.9}),k=1.0)]+fila([MINGA,JWCP,DARWIN],18.6,1.8,k=1.02),tapar=True)
#S['roja_compartir']=spec(MAN,manijas([BRED],[])+fila([(PINTA,{'vidrio':True,'vmin':0.28}),(PINTA,{'vidrio':True,'vmin':0.28})],15.2,1.7,gap=0.6,k=1.02),tapar=True)
S['trapenses']=spec(C3,[dict(_it(HMUST,0.6,{'dy':0.9}),k=1.0)]+fila([TRB,TRD,TRQ],18.8,1.8,gap=0.6,k=1.02),tapar=True)
S['belgas_fuertes']=spec(C3,[dict(_it(SEASALT,-0.6,{'dy':0.9}),k=1.0)]+fila([GDB,DELT,GDR],18.8,1.8,gap=0.6,k=1.02),tapar=True)
S['holanda']=spec(C3,[dict(_it(SV,28.5,{'dy':0.9}),k=1.0)]+fila([IJW,TRB,IJIPA],11.2,1.8,gap=0.6,k=1.02),tapar=True)
S['para_el_calor']=spec(C3,[dict(_it(JALAP,1.2,{'dy':0.9}),k=1.0)]+fila([BAV,RADLER,BERL],18.6,1.8,k=1.02),tapar=True)
S['jabalina']=spec(C3,[dict(_it(HMUST,28.4,{'dy':0.9}),k=1.0)]+fila([JAAA,JIPA,JWCP],11.4,1.8,k=1.02),tapar=True)
S['maltosas']=spec(C3,[dict(_it(PRETZ,2.6,{'dy':0.9}),k=1.0)]+fila([MINGAA,NOREC,WALLACE],18.6,1.8,k=1.02),tapar=True)
S['ipa_escuelas']=spec(C3,[dict(_it(JALAP,28.6,{'dy':0.9}),k=1.0)]+fila([ATLAS,MANIPA,CUASI],11.4,1.8,k=1.02),tapar=True)
S['stella']=spec(C3,[dict(_it(SEASALT,1.4,{'dy':0.9}),k=1.0)]+fila([PGOLD,STELLA,NOIRE],18.6,1.8,k=1.02),tapar=True)
S['alemania']=spec(C3,[dict(_it(PRETZ,28.6,{'dy':0.9}),k=1.0)]+fila([WARST,REEPER,KSMOK],12.4,1.8,k=1.02),tapar=True)
S['sobremesa_italiana']=spec(C3,caja3([FRANG],[AMARO])+fila([DISA],7.5,1.6,k=1.02),tapar=True)
S['cremas']=spec(C3,caja3([BAIL,AMAR],[TAMBO]))
S['ron']=spec(MAN,manijas([HAV],[STERE]))
S['tequila']=spec(MAN,manijas([HERR],[(CALAV,G),(CALAV,dict(G,gap=0.5))]))
S['sidras']=spec(C3,caja3([S1888],[])+fila([PERA5,ROSE],13.0,1.7,gap=0.6,k=1.02),tapar=True)
for n,sp in S.items():
    for it in sp['items']:
        if it.get('vidrio') and it['id'] in (PINTA,CALAV): it['vidrio_min']=0.3
    json.dump(sp,open(f'work/specs5/{n}.json','w'),indent=1)
print(list(S))
