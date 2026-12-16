# Armado "todo abajo": los productos van parados en el piso, a los costados de la caja.
# izq y der se listan de adentro (pegado a la caja) hacia afuera.
# Cada elemento es un id o (id, opciones): gap (separación antes del producto; negativo = se superpone),
# z (-1 = va detrás del vecino), dy (fila de adelante), vidrio (vasos y copas).
import json
m=json.load(open('work/medidas.json'))
def W(i,k=1.06): return m[i]['ancho_cm']*k
def _it(i,x,o):
    d={'id':i,'alto':m[i]['alto'],'x_cm':round(x,2)}
    if o.get('z'): d['z']=o['z']
    if o.get('dy'): d['dy_cm']=o['dy']
    if o.get('vidrio'): d['vidrio']=True; d['vidrio_min']=0.22
    return d
def lados(izq,der,edge_l,edge_r,gap=0.3):
    out=[]; x=edge_l
    for e in izq:
        i,o=(e,{}) if isinstance(e,str) else e
        g=o.get('gap',gap if out and x!=edge_l else 0); x-=g; out.append(_it(i,x-W(i)/2,o)); x-=W(i)
    x=edge_r; first=True
    for e in der:
        i,o=(e,{}) if isinstance(e,str) else e
        g=o.get('gap',0 if first else gap); first=False; x+=g; out.append(_it(i,x+W(i)/2,o)); x+=W(i)
    return out
def maletin(izq,der): return lados(izq,der,12.85,37.4)
def caja3(izq,der): return lados(izq,der,-0.45,30.45)
def manijas(izq,der): return lados(izq,der,-0.45,22.45)
