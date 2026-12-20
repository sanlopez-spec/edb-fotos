"""Segunda vuelta de boxes con cristaleria (19/12, tarde): specs y render. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t2.py <scripts del repo> [nombre ...]
"""
import sys, json, os
scripts_repo = sys.argv[1]; solo = set(sys.argv[2:])
sys.path.insert(0, scripts_repo)
from lados import manijas, caja3, maletin, lados, W, m, _it
from fuera4 import render

MAL = {'caja': 'work/base_frente_limpia.png', 'caja_ancho_cm': 50, 'diseno': [13.29, 36.95, 5.24, 24.04]}
C3 = {'caja': 'work/base_ilustrada_limpia.png', 'caja_ancho_cm': 30, 'diseno': [0.3, 29.7, 0, 34]}
MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
G = {'vidrio': True}
def spec(base, items, tapar=False, **kw):
    s = dict(base); s['items'] = items; s.update(kw)
    if tapar: s.pop('diseno', None); s['tapar'] = True
    return s
def uno(i, x_izq, dy=1.5, k=1.02, **kw):
    """Un producto parado delante de la caja, con su borde izquierdo en x_izq (cm desde el borde izquierdo de la caja)."""
    w = W(i) * k; d = {'id': i, 'alto': m[i]['alto'], 'x_cm': round(x_izq + w / 2, 2), 'dy_cm': dy, 'k': k}; d.update(kw); return d, x_izq + w
def fila_desde(elems, x, gap=0.3):
    """Fila delante de la caja, de izquierda a derecha. Cada elemento: (id, opciones). gap negativo = se superponen."""
    out = []
    for i, o in elems:
        o = dict(o); g = o.pop('gap', gap if out else 0); d, x = uno(i, x + g, **o); out.append(d)
    return out, x
def vid(items, vmin=0.3):
    for it in items:
        if it.get('vidrio'): it['vidrio_min'] = vmin
    return items
def con_dos(base, lado, botella, vaso, vidrio=True, paso=0.654, vmin=0.3):
    items = lado([botella], [(vaso, G if vidrio else {})])
    items.append({**items[-1], 'x_cm': round(items[-1]['x_cm'] + paso * W(vaso), 2), 'dy_cm': 1.6, 'k': 1.02})
    return spec(base, vid(items, vmin))

FERCH, BUHERO, LAFUERZA, VLF = '198877842', '90645807', '197073515', '388491451'
DVCM, COPAS, BALLET, MILLE, PENAS = '36786209', '211470057', '389012191', '102802726', '361305878'
DUVEL, CHOUFFE, CHIMAY, CRAFT = '388491014', '388491153', '388490991', '389012187'
FIREBALL, GINGER, PINTA = '58651551', '113602519', '361305692'
LFZERO, CODOR, BEEF0 = '388491465', '361306244', '388491479'
ENEMIGO, YACO = '361305595', '361306251'
SCHLENK, CONICO, PRETZEL = '361305921', '389012181', '198877758'
V = {'vidrio': True, 'vidrio_min': 0.3}

S = {}
# Cordoba: Buhero y un solo Ferchetto
S['t2-cordoba'] = spec(MAN, vid(manijas([BUHERO], [(FERCH, G)])))
# Vermut: la botella sale de la foto de Santiago
S['t2-vermut'] = con_dos(MAN, manijas, LAFUERZA, VLF, vidrio=False, paso=0.9)
# Ginger Balls: Fireball y las dos ginger a la izquierda, el vaso a la derecha
S['t2-ginger'] = spec(MAN, vid(manijas([FIREBALL, (GINGER, {'gap': 0.5}), (GINGER, {'gap': 0.3})], [(PINTA, G)])))
# Vino para dos: la botella y las copas delante de la caja; el logo queda libre arriba de las copas
v, _ = fila_desde([(DVCM, {}), (COPAS, dict(V, dy=1.8, gap=1.6))], 3.6)
S['t2-vino'] = spec(C3, v, tapar=True)
# Rubias belgas: las cervezas corridas a la izquierda y las copas a la derecha, todo delante del Maletin
r, x = fila_desde([(DUVEL, {}), (CHOUFFE, {}), (CHIMAY, {})], 3.2)
c, _ = fila_desde([(CRAFT, dict(V, dy=1.5, k=1.0)), (CRAFT, dict(V, dy=2.6, gap=-2.7))], x + 0.9)
S['t2-rubias'] = spec(MAL, r + c, tapar=True)
# Brindis: Cruzat Millesime y las dos Ballet sobre los margenes del Maletin, sin tapar el dibujo
b = maletin([MILLE], [(BALLET, G)])
b.append({**b[-1], 'x_cm': round(b[-1]['x_cm'] + 0.72 * W(BALLET), 2), 'dy_cm': 1.6, 'k': 1.02})
S['t2-brindis'] = spec(MAL, vid(b))
# Cena en familia: las dos botellas juntas y un par de copas a cada lado, todo delante del Maletin; el logo queda libre.
# (Se probo con las botellas en las puntas y las cuatro copas al medio: el dibujo de la caja se ve a traves de las copas y queda cargado.)
ca, _ = fila_desde([(COPAS, dict(V, dy=3.5)), (ENEMIGO, {'gap': 0.5}), (YACO, {'gap': 0.3}), (COPAS, dict(V, dy=3.5, gap=0.5))], -4.6)
S['t2-cena'] = spec(MAL, ca, tapar=True)
# Sin alcohol: dos botellas a la izquierda de la caja Vinos y una a la derecha, como Aperitivo italiano
S['t2-cero'] = spec(C3, caja3([CODOR, LFZERO], [BEEF0]))

# Alemana: la botella a la izquierda de la caja x2, el paquete de pretzels un poco detras de la botella, y el vaso a la derecha
S['t2-alemana'] = spec(MAN, vid(manijas([SCHLENK, (PRETZEL, {'z': -1, 'gap': -3.2})], [(CONICO, G)])))

os.makedirs('work/specs_t2', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t2/{k}.json', 'w'), ensure_ascii=False, indent=1)
    render(json.load(open(f'work/specs_t2/{k}.json')), f'out/{k}.jpg')
