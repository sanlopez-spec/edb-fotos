"""Quinta vuelta de boxes con cristaleria (20/12, 11 h): specs y render de las dos que cambian. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t5.py <scripts del repo> [nombre ...]

Santiago, 20/12 11:17: "los dos chocolates es para la box maletin de el gran enemigo y el yacochuya, NO PARA LA DE CERVEZA".
- Alemana: sin tabletas. La cerveza, el vaso y los pretzels, juntos de un lado de la caja x2.
- Asado para 4: suma las 2 tabletas La Goulue N2, afuera y en las puntas, como los chocolates de las boxes publicadas.
"""
import sys, json, os
scripts_repo = sys.argv[1]; solo = set(sys.argv[2:])
sys.path.insert(0, scripts_repo)
from lados import manijas, W, m
from fuera4 import render

MAL = {'caja': 'work/base_frente_limpia.png', 'caja_ancho_cm': 50, 'diseno': [13.29, 36.95, 5.24, 24.04]}
MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
G = {'vidrio': True}
V = {'vidrio': True, 'vidrio_min': 0.3}
def spec(base, items, tapar=False, **kw):
    s = dict(base); s['items'] = items; s.update(kw)
    if tapar: s.pop('diseno', None); s['tapar'] = True
    return s
def uno(i, x_izq, dy=1.5, k=1.02, **kw):
    w = W(i) * k; d = {'id': i, 'alto': m[i]['alto'], 'x_cm': round(x_izq + w / 2, 2), 'dy_cm': dy, 'k': k}; d.update(kw); return d, x_izq + w
def vid(items, vmin=0.3):
    for it in items:
        if it.get('vidrio'): it['vidrio_min'] = vmin
    return items
def al_medio(i, x0, x1): return {'id': i, 'alto': m[i]['alto'], 'x_cm': round((x0 + x1) / 2, 2)}

SCHLENK, CONICO, PRETZEL, CHOC = '361305921', '389012181', '198877758', '97647763'
ENEMIGO, YACO, COPAS = '361305595', '361306251', '211470057'

S = {}
S['t5-alemana'] = spec(MAN, vid(manijas([], [SCHLENK, (CONICO, G), PRETZEL])))

def base_asado(sep=0.45):
    return [al_medio(ENEMIGO, 1.0, 12.3), al_medio(YACO, 37.7, 49.0),
            dict(V, id=COPAS, alto=m[COPAS]['alto'], x_cm=round(-sep - W(COPAS) / 2, 2), unidades=2),
            dict(V, id=COPAS, alto=m[COPAS]['alto'], x_cm=round(50 + sep + W(COPAS) / 2, 2), unidades=2)]
# Las dos tabletas afuera, en las puntas, despues de las copas: como van los chocolates en las boxes publicadas, y sin tapar el dibujo.
# Se probaron tambien delante de la caja (las dos juntas al medio, y una al lado de cada botella): tapaban el dibujo del Maletin.
xi = -0.45 - W(COPAS) - 0.3 - W(CHOC) / 2; xd = 50.45 + W(COPAS) + 0.3 + W(CHOC) / 2
S['t5-asado'] = spec(MAL, base_asado() + [{'id': CHOC, 'alto': m[CHOC]['alto'], 'x_cm': round(xi, 2)}, {'id': CHOC, 'alto': m[CHOC]['alto'], 'x_cm': round(xd, 2)}])

os.makedirs('work/specs_t5', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t5/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(k, [(it['id'], it['x_cm'], it.get('dy_cm')) for it in s['items']])
    render(json.load(open(f'work/specs_t5/{k}.json')), f'out/{k}.jpg')
