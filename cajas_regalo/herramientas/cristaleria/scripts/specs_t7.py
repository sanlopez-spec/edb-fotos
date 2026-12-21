"""Septima vuelta de boxes con cristaleria (21/12/2026, tarde): specs y render de las dos que cambian. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t7.py <scripts del repo> [nombre ...]

Lo que pidio Santiago al revisar la sexta vuelta (21/12, 15:40), con las otras ocho aprobadas:
- Vino para dos: "CORREJI LA COPA, QUEDO COMO MOVIDA EL CUERPO". La copa de vino es la rehecha en recortes_t7.py
  (211470057b2), en el mismo lugar.
- Vermut para dos: "CORREJI LA BASE DE LA BOTELLA ESTA COMO COMIDA". La botella es la de talon rehecho (197073515b),
  en el mismo lugar, con los mismos vasos.
"""
import sys, json, os
scripts_repo = sys.argv[1]; solo = set(sys.argv[2:])
sys.path.insert(0, scripts_repo)
from fuera4 import render

m = json.load(open('work/medidas.json'))
def ancho(i, k=1.06): return m[i]['ancho_cm'] * k

C3 = {'caja': 'work/base_ilustrada_limpia.png', 'caja_ancho_cm': 30, 'diseno': [0.3, 29.7, 0, 34]}
MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
MAL = {'caja': 'work/base_frente_limpia.png', 'caja_ancho_cm': 50, 'diseno': [13.29, 36.95, 5.24, 24.04]}
V = {'vidrio': True, 'vidrio_min': 0.3}

ENEMIGO_M, GRAN_ENEMIGO, YACO = '197031219', '361305595', '361306251'
VACIA, VINO = '211470057f', '211470057b2'          # Rona Solo 450: la copa vacia y la de vino, sueltas
CHOC = '97647763'
FUERZA, VASO_F = '197073515b', '388491451b'
MARZEN, CONICO, PRETZEL = '361305922', '389012181', '198877758'

def it(i, x, **kw):
    d = {'id': i, 'alto': m[i]['alto'], 'x_cm': round(x, 2)}; d.update(kw); return d

def par_copas(x_borde, lado):
    """Dos copas paradas en el piso al costado de la caja: la vacia pegada al borde y la de vino corrida 0,72 de su
    ancho hacia afuera y un poco adelante (como las Ballet de Brindis). lado = +1 a la derecha de la caja, -1 a la izquierda."""
    w = ancho(VACIA); x1 = x_borde + lado * (0.45 + w / 2); x2 = x1 + lado * 0.72 * w * 1.02
    return [it(VACIA, x1, **V), it(VINO, x2, dy_cm=1.6, k=1.02, **V)]

def spec(base, items):
    s = dict(base); s['items'] = items; return s

S = {}
# Vino para dos: El Enemigo a la izquierda de la caja y las dos copas a la derecha, paradas en el piso (como en t6)
S['t7-vino'] = spec(C3, [it(ENEMIGO_M, -0.45 - ancho(ENEMIGO_M) / 2)] + par_copas(30, +1))

# Vermut para dos: igual que en t6, con la botella de talon rehecho
S['t7-vermut'] = spec(MAN, [it(FUERZA, -4.41), it(VASO_F, 25.89), it(VASO_F, 32.09, dy_cm=1.6, k=1.02)])

os.makedirs('work/specs_t7', exist_ok=True); os.makedirs('out', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t7/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(k, [(i['id'], i['x_cm'], i.get('dy_cm')) for i in s['items']])
    render(json.load(open(f'work/specs_t7/{k}.json')), f'out/{k}.jpg')
