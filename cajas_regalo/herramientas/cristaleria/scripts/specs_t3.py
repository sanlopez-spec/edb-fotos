"""Tercera vuelta de boxes con cristaleria (19/12, noche): specs y render. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t3.py <scripts del repo> [nombre ...]

Criterio que dejo Santiago en esta vuelta: las copas y los vasos van al costado de la caja, sobre blanco;
delante de la caja van solo botellas y paquetes, y siempre con el logo libre.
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
V = {'vidrio': True, 'vidrio_min': 0.3}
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
    """Botella a la izquierda y los dos vasos o copas a la derecha, el segundo un poco adelante."""
    items = lado([botella], [(vaso, G if vidrio else {})])
    items.append({**items[-1], 'x_cm': round(items[-1]['x_cm'] + paso * W(vaso), 2), 'dy_cm': 1.6, 'k': 1.02})
    return spec(base, vid(items, vmin))
def dos_al_costado(vaso, borde, paso=0.72):
    """Dos copas a la derecha de la caja, fuera de ella: la segunda corrida y un poco adelante."""
    x1 = borde + 0.45 + W(vaso) / 2
    return [dict(V, id=vaso, alto=m[vaso]['alto'], x_cm=round(x1, 2)),
            dict(V, id=vaso, alto=m[vaso]['alto'], x_cm=round(x1 + paso * W(vaso), 2), dy_cm=1.6, k=1.02)]

ENEMIGOM, COPAS, ALMA, BALLET = '197031219', '211470057', '37148356', '389012191'
DUVEL, CHOUFFE, CHIMAY, CRAFT, PRETZEL = '388491014', '388491153', '388490991', '389012187', '198877758'
FIREBALL, GINGER = '58651551', '113602519'      # OJO: 113602519 es la Ginger Ale. De la Ginger Beer (199428017) no hay foto.
LFZERO, CODOR, BEEF0V = '388491465', '361306244', '388491479v'
SCHLENK, CONICO = '361305921', '389012181'
ENEMIGO, YACO = '361305595', '361306251'

S = {}
# Vino para dos: el armado de la primera vuelta (botella a la izquierda de la caja Vinos, el par de copas a la derecha), con El Enemigo Malbec
v = caja3([ENEMIGOM], [(COPAS, G)]); v[-1]['vidrio_min'] = 0.3; v[-1]['unidades'] = 2      # la foto de la Rona Solo muestra el par
S['t3-vino'] = spec(C3, v)
# Brindis: caja Vinos, Alma Negra Blanc de Blancs a la izquierda y las dos Ballet a la derecha
S['t3-brindis'] = con_dos(C3, caja3, ALMA, BALLET, paso=0.72)
# Rubias belgas: pretzels y las tres cervezas delante del Maletin (la mas baja, debajo del logo); las dos copas a la derecha, fuera de la caja
D2 = {'dy': 2.0}                                   # un poco mas adelante: el logo queda con aire arriba de las tapas
r, x = fila_desde([(PRETZEL, D2), (DUVEL, D2), (CHOUFFE, D2), (CHIMAY, D2)], 1.2)
S['t3-rubias'] = spec(MAL, r + dos_al_costado(CRAFT, 50), tapar=True)
# Ginger Balls: sin vaso. El Fireball sobre el borde izquierdo de la caja x2 y las dos ginger sobre el derecho: el logo queda libre en el medio
#   (logo de la x2: de 5,1 a 16,9 cm de ancho y de 12,8 a 18,1 cm del piso)
f, _ = uno(FIREBALL, 4.5 - W(FIREBALL) * 1.02)
g, _ = fila_desde([(GINGER, {}), (GINGER, {})], 17.5)
S['t3-ginger'] = spec(MAN, [f] + g, tapar=True)
# Cero: las tres botellas delante de la caja Vinos. Las dos altas a la izquierda del logo y el Beefeater, mas bajo, debajo del logo
c, x = fila_desde([(LFZERO, {}), (CODOR, {})], 1.2)
b0, _ = uno(BEEF0V, x + 0.3, dy=2.0, k=1.0)
S['t3-cero'] = spec(C3, c + [b0], tapar=True)
# Alemana: los pretzels de un lado de la caja x2; la cerveza y el vaso, del otro
S['t3-alemana'] = spec(MAN, vid(manijas([PRETZEL], [SCHLENK, (CONICO, G)])))
# Asado para 4: cada botella sobre un margen liso del Maletin y su par de copas al costado, fuera de la caja
def al_medio(i, x0, x1): return {'id': i, 'alto': m[i]['alto'], 'x_cm': round((x0 + x1) / 2, 2)}
a = [al_medio(ENEMIGO, 1.0, 12.3), al_medio(YACO, 37.7, 49.0),
     dict(V, id=COPAS, alto=m[COPAS]['alto'], x_cm=round(-0.45 - W(COPAS) / 2, 2), unidades=2),
     dict(V, id=COPAS, alto=m[COPAS]['alto'], x_cm=round(50.45 + W(COPAS) / 2, 2), unidades=2)]
S['t3-asado'] = spec(MAL, a)

os.makedirs('work/specs_t3', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t3/{k}.json', 'w'), ensure_ascii=False, indent=1)
    render(json.load(open(f'work/specs_t3/{k}.json')), f'out/{k}.jpg')
