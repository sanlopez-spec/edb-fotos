"""Sexta vuelta de boxes con cristaleria (21/12/2026): specs y render de las cuatro que cambian. Correr desde la carpeta de trabajo.
Uso: python3 -I specs_t6.py <scripts del repo> [nombre ...]

Lo que pidio Santiago al revisar la quinta vuelta (21/12, 14:58):
- Vino para dos: "MEJORA LA POSICION DE LAS COPAS, AHORA PARECE QUE ESTAN FLOTANDO". Van las dos copas sueltas
  (recortes_t6.py), paradas en el piso como las Ballet de Brindis: la vacia pegada a la caja y la de vino un poco
  adelante.
- Asado para 4: "PONE LOS CHOCOLATES ALADO DE LOS VINOS". Cada tableta va parada al lado de su botella, del lado de
  afuera, sin tapar el dibujo del Maletin. Las copas, en las puntas, tambien sueltas (mismo arreglo que Vino para dos).
- Vermut para dos: "UNO DE LOS VASOS TIENE LA BASE CORTADA". Mismo armado, con el vaso de base rehecha (388491451b).
- Alemana: "LA CERVEZA CAMBIALA POR UNA Schlenkerla MARZEN". La Marzen (361305922) en lugar de la Helles, con el vaso y
  los pretzels, todo a la derecha de la caja.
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
VACIA, VINO = '211470057f', '211470057b'          # Rona Solo 450: la copa vacia y la de vino, sueltas
CHOC = '97647763'
FUERZA, VASO_F = '197073515', '388491451b'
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
# Vino para dos: El Enemigo a la izquierda de la caja (como estaba) y las dos copas a la derecha, paradas en el piso
S['t6-vino'] = spec(C3, [it(ENEMIGO_M, -0.45 - ancho(ENEMIGO_M) / 2)] + par_copas(30, +1))

# Asado para 4: botellas sobre los margenes lisos del Maletin; cada tableta al lado de su botella, del lado de afuera
we, wy, wc = ancho(GRAN_ENEMIGO), ancho(YACO), ancho(CHOC)
xe = 13.0 - we / 2                      # el Gran Enemigo termina a 13 cm: el dibujo empieza en 13,29
xy = 37.25 + wy / 2                     # el Yacochuya empieza a 37,25: el dibujo termina en 36,95
xci = xe - we / 2 - 0.3 - wc / 2        # tableta izquierda, pegada al Gran Enemigo
xcd = xy + wy / 2 + 0.3 + wc / 2        # tableta derecha, pegada al Yacochuya
S['t6-asado'] = spec(MAL, [it(GRAN_ENEMIGO, xe), it(YACO, xy), it(CHOC, xci), it(CHOC, xcd)]
                     + par_copas(xci - wc / 2 - 0.0, -1) + par_copas(xcd + wc / 2 + 0.0, +1))

# Vermut para dos: igual que antes, con el vaso de base rehecha
S['t6-vermut'] = spec(MAN, [it(FUERZA, -4.41), it(VASO_F, 25.89), it(VASO_F, 32.09, dy_cm=1.6, k=1.02)])

# Alemana: Marzen, vaso Conico y pretzels, juntos a la derecha de la caja x2
wm, wv, wp = ancho(MARZEN), ancho(CONICO), ancho(PRETZEL)
x = 22.45; items = []
for i, extra, gap in ((MARZEN, {}, 0), (CONICO, V, 0.3), (PRETZEL, {}, 0.3)):
    x += gap; items.append(it(i, x + ancho(i) / 2, **extra)); x += ancho(i)
S['t6-alemana'] = spec(MAN, items)

os.makedirs('work/specs_t6', exist_ok=True); os.makedirs('out', exist_ok=True)
for k, s in S.items():
    if solo and k not in solo: continue
    json.dump(s, open(f'work/specs_t6/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(k, [(i['id'], i['x_cm'], i.get('dy_cm')) for i in s['items']])
    render(json.load(open(f'work/specs_t6/{k}.json')), f'out/{k}.jpg')
