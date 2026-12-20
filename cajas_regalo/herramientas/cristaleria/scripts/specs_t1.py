"""Tanda 1 de boxes con cristaleria (19/12): specs y render. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t1.py <scripts del repo> [nombre ...]
"""
import sys, json, os
scripts_repo = sys.argv[1]; solo = set(sys.argv[2:])
sys.path.insert(0, scripts_repo)
med = json.load(open('work/medidas.json'))
med['389012187']['alto'] = 18.7; med['389012187']['ancho_cm'] = round(18.7 * med['389012187']['aspect'], 2)   # copa Craft Beer: 17 cm de vidrio + la espuma
med['388491451']['alto'] = 12.6; med['388491451']['ancho_cm'] = round(12.6 * med['388491451']['aspect'], 2)   # vaso La Fuerza: 11,5 cm de vidrio + la naranja
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
from lados import manijas, caja3, lados, W, m, _it
from fuera4 import render

MAL = {'caja': 'work/base_frente_limpia.png', 'caja_ancho_cm': 50, 'diseno': [13.29, 36.95, 5.24, 24.04]}
C3 = {'caja': 'work/base_ilustrada_limpia.png', 'caja_ancho_cm': 30, 'diseno': [0.3, 29.7, 0, 34]}
MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
G = {'vidrio': True}
def spec(base, items, tapar=False, **kw):
    s = dict(base); s['items'] = items; s.update(kw)
    if tapar: s.pop('diseno', None); s['tapar'] = True
    return s
def fila(elems, xc, dy, gap=0.25, k=1.0):
    ws = [W(i) * k for i in elems]; tot = sum(ws) + gap * (len(elems) - 1); x = xc - tot / 2; out = []
    for i, w in zip(elems, ws):
        out.append({'id': i, 'alto': m[i]['alto'], 'x_cm': round(x + w / 2, 2), 'dy_cm': dy, 'k': k}); x += w + gap
    return out
def con_dos(base, lado, botella, vaso, vidrio=True, paso=0.654, vmin=0.3):
    """Botella a la izquierda y los dos vasos a la derecha, el segundo un poco adelante: el armado de la box Scotch."""
    items = lado([botella], [(vaso, G if vidrio else {})])
    v2 = {**items[-1], 'x_cm': round(items[-1]['x_cm'] + paso * W(vaso), 2), 'dy_cm': 1.6, 'k': 1.02}
    items.append(v2)
    for it in items:
        if it.get('vidrio'): it['vidrio_min'] = vmin
    return spec(base, items)

FERNET, FERCH, JD, VJD = '37148159', '198877842', '36887759', '197073424'
DVCM, COPAS, PRIMUS, BALLET = '36786209', '211470057', '197031785', '389012191'
DUVEL, CHOUFFE, CHIMAY, CRAFT = '388491014', '388491153', '388490991', '389012187'
LAFUERZA, VLF, FIREBALL, CHUP = '197073515', '388491451', '58651551', '197541226'

S = {}
S['t1-fernet'] = con_dos(MAN, manijas, FERNET, FERCH)
S['t1-tennessee'] = con_dos(MAN, manijas, JD, VJD, paso=0.9)          # menos superpuestos: los logos no se pisan
S['t1-vermut'] = con_dos(MAN, manijas, LAFUERZA, VLF, vidrio=False, paso=0.9)
# caja Vinos: la botella a la izquierda y las copas a la derecha, fuera de la caja
v = caja3([DVCM], [(COPAS, G)]); v[-1]['vidrio_min'] = 0.3; v[-1]['unidades'] = 2      # la foto de la Rona Solo muestra el par
S['t1-vino'] = spec(C3, v)
S['t1-malbec'] = con_dos(C3, caja3, PRIMUS, BALLET, paso=0.72)
# Maletin: las tres cervezas paradas delante, como en Belgica en nueve estilos, y las copas a la derecha, fuera de la caja
r = fila([DUVEL, CHOUFFE, CHIMAY], 25, 1.5, gap=0.3, k=1.02)
x1 = 50.45 + W(CRAFT) / 2
r += [{'id': CRAFT, 'alto': m[CRAFT]['alto'], 'x_cm': round(x1, 2), 'vidrio': True, 'vidrio_min': 0.3},
      {'id': CRAFT, 'alto': m[CRAFT]['alto'], 'x_cm': round(x1 + 0.72 * W(CRAFT), 2), 'vidrio': True, 'vidrio_min': 0.3, 'dy_cm': 1.6, 'k': 1.02}]
S['t1-rubias'] = spec(MAL, r, tapar=True)
# Fireball: la botella a la izquierda y los cuatro chupitos en fila a la derecha, sin pisarse
f = manijas([FIREBALL], [(CHUP, G), (CHUP, dict(G, gap=0.35)), (CHUP, dict(G, gap=0.35)), (CHUP, dict(G, gap=0.35))])
for it in f:
    if it.get('vidrio'): it['vidrio_min'] = 0.38
S['t1-fireball'] = spec(MAN, f)

os.makedirs('work/specs10', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs10/{k}.json', 'w'), ensure_ascii=False, indent=1)
    render(json.load(open(f'work/specs10/{k}.json')), f'out/{k}.jpg')
