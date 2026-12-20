"""Cuarta vuelta de boxes con cristaleria (19/12, 23 h): specs y render de las dos que cambian. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t4.py <scripts del repo> [nombre ...]

- Ginger Balls: igual que en la tercera vuelta, ya con la Britvic Ginger Beer (la foto la mando Santiago).
- Alemana: "que queden los tres productos juntos de un lado" y se suman 2 tabletas La Goulue N2.
"""
import sys, json, os
scripts_repo = sys.argv[1]; solo = set(sys.argv[2:])
sys.path.insert(0, scripts_repo)
from lados import manijas, W, m
from fuera4 import render

MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
G = {'vidrio': True}
def spec(base, items, tapar=False, **kw):
    s = dict(base); s['items'] = items; s.update(kw)
    if tapar: s.pop('diseno', None); s['tapar'] = True
    return s
def uno(i, x_izq, dy=1.5, k=1.02, **kw):
    w = W(i) * k; d = {'id': i, 'alto': m[i]['alto'], 'x_cm': round(x_izq + w / 2, 2), 'dy_cm': dy, 'k': k}; d.update(kw); return d, x_izq + w
def fila_desde(elems, x, gap=0.3):
    out = []
    for i, o in elems:
        o = dict(o); g = o.pop('gap', gap if out else 0); d, x = uno(i, x + g, **o); out.append(d)
    return out, x
def vid(items, vmin=0.3):
    for it in items:
        if it.get('vidrio'): it['vidrio_min'] = vmin
    return items

FIREBALL, GBEER = '58651551', '199428017'
SCHLENK, CONICO, PRETZEL, CHOC = '361305921', '389012181', '198877758', '97647763'

S = {}
# Ginger Balls: el Fireball sobre el borde izquierdo de la caja x2 y las dos ginger beer sobre el derecho; el logo queda libre en el medio
f, _ = uno(FIREBALL, 4.5 - W(FIREBALL) * 1.02)
g, _ = fila_desde([(GBEER, {}), (GBEER, {})], 17.5)
S['t4-ginger'] = spec(MAN, [f] + g, tapar=True)
# Alemana: a la derecha de la caja, juntos, la cerveza, el vaso y los pretzels; a la izquierda, las dos tabletas, la segunda un poco adelante
a = vid(manijas([CHOC, (CHOC, {'gap': -2.4})], [SCHLENK, (CONICO, G), PRETZEL]))
a[1].update({'dy_cm': 1.3, 'k': 1.02})
S['t4-alemana'] = spec(MAN, a)

os.makedirs('work/specs_t4', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t4/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(k, [(it['id'], it['x_cm'], it.get('dy_cm'), it.get('z')) for it in s['items']])
    render(json.load(open(f'work/specs_t4/{k}.json')), f'out/{k}.jpg')
