"""Ronda 12 (16/12, 14:18): cambios pedidos por Santiago y boxes nuevas."""
import json, sys
sys.path.insert(0, 'scripts')
from lados import maletin, caja3, manijas, W, m, _it
MAL = {'caja': 'work/base_frente_limpia.png', 'caja_ancho_cm': 50, 'diseno': [13.29, 36.95, 5.24, 24.04]}
C3 = {'caja': 'work/base_ilustrada_limpia.png', 'caja_ancho_cm': 30, 'diseno': [0.3, 29.7, 0, 34]}
MAN = {'caja': 'work/base_logo_limpia.png', 'caja_ancho_cm': 22, 'caja_top_px': 170, 'diseno': [0.3, 21.7, 0, 32]}
def fila(elems, xc, dy, gap=0.25, k=1.0):
    es = [(e, {}) if isinstance(e, str) else e for e in elems]
    ws = [W(i) * o.get('k', k) for i, o in es]
    tot = sum(ws) + gap * (len(es) - 1); x = xc - tot / 2; out = []
    for (i, o), w in zip(es, ws):
        d = {'id': i, 'alto': m[i]['alto'], 'x_cm': round(x + w / 2, 2), 'dy_cm': o.get('dy', dy), 'k': o.get('k', k)}
        if o.get('z'): d['z'] = o['z']
        out.append(d); x += w + gap
    return out
def spec(base, items, tapar=False):
    s = dict(base); s['items'] = items
    if tapar: s.pop('diseno', None); s['tapar'] = True
    return s
G = {'vidrio': True}
BAG = {'gap': -1.8, 'z': -1}
# vinos y espumantes
CUVEE, ALYDA, ALMABDB, DVMM, ICE = '114440659', '83685898', '37148356', '36786210', '197073642'
ALMANEGRA, MILLE, PMERLOT, NICOLA = '36786160', '102802726b', '361306165', '99834427'
NICOLAS, MARG, BIRTH = '106338049', '52861485', '361305597'
PCHARD, ORANGE, DVNAT = '197540663', '52861326', '361305605'
HERIT, VEUVE, PREMIER, SROSE, ANNA = '361305668', '197031198', '102802730', '197073391', '361306247'
NICANOR, LBM, ANIMALCH, SALROSADO, SEXB = '197031683', '36786246', '197031181', '37148466', '37148405'
# destilados, vermut y licores
VINC, LACOPA, CAMPARI, BULLDOG, JWB = '197541178', '361305479', '37148150', '37148183', '34993557'
MONKEY, CHIVX, GLEN12 = '97647794', '37148062', '83685993'
ABS, BORG, CUERVO, COINT, JAMESON, BAIL = '37148234', '37148105', '37148222', '37148125', '37148068', '37148099'
# chocolates, vasos, copas y snacks
CABS, DDL, N2, CHAMP = '83685859', '197073798', '97647763', '388491533'
# 12c: tabletas N°3 Sal Marina y N°4 Almendras, rellenos Torrontés y Malbec Rosé; vermut Juana Rosso
N3, N4, TORR, MROSE, JUANA = '97647765', '95233606', '83685863', '83685865', '361305900'
VASO, FLAUTA, COPAS = '197073699', '361305688', '211470057'
SEASALT, JALAP, PRETZ = '35689752', '58651445', '198877758'
EST00, CORONA0, DARWINNY = '361305667', '388490995', '361305697'
S = {}
# --- cambios en boxes existentes ---
# 12b: 3 botellas + chocolates van en la caja de 3 divisiones, no en el maletín (Santiago, 16/12 18:09)
# 12c: los espumantes son botellas gordas y no entran en la de 3: maletín con 2 tabletas y 2 rellenos (sin el Champagne)
S['burbujas_chocolate'] = spec(MAL, maletin([CUVEE, ALYDA, MROSE, N4], [ALMABDB, TORR, N3]))
S['cena'] = spec(MAL, maletin([DVMM, ALYDA], [ICE, (COPAS, G)]))
S['para_todos'] = spec(MAL, maletin([CUVEE, JUANA, CABS], [ALMANEGRA, JWB, N2]))
S['whisky_escoces'] = spec(MAL, maletin([MONKEY, CHIVX, N2], [GLEN12, (VASO, G), (VASO, G), DDL]))
# 12b: La Copa es un vermut para tomar solo; para Negroni, un rosso: Vincenzo (Catena Zapata, receta italiana)
# 12c: la botella del Vincenzo se ve rara: Juana Rosso
S['negroni'] = spec(MAL, maletin([CAMPARI, BULLDOG], [JUANA, (VASO, G), (VASO, G)]))
S['iconos'] = spec(C3, caja3([NICOLAS, MARG, N2], [BIRTH, CABS]))
S['alta_gama'] = spec(C3, caja3([PMERLOT, MILLE, TORR], [NICOLA, CABS]))
S['blancos_uco'] = spec(MAL, maletin([DVNAT, PCHARD, (SEASALT, BAG)], [ORANGE, (JALAP, BAG)]))
S['lc_dos_clasicos'] = spec(MAN, manijas([NICANOR], [LBM]))
# --- boxes nuevas ---
S['grandes_burbujas'] = spec(MAL, maletin([HERIT, MILLE, DDL], [VEUVE, (FLAUTA, G), (FLAUTA, G), N3]))
S['tres_brindis'] = spec(C3, caja3([PREMIER, SROSE], [ANNA]))
S['cervezas_0'] = spec(C3, [dict(_it(PRETZ, 2.8, {'dy': 0.9}), k=1.0)] + fila([EST00, CORONA0, DARWINNY], 18.4, 1.8, gap=0.4, k=1.02), tapar=True)
# 12b: salen los kits de cóctel de dos botellas (Espresso Martini, Margarita, Sobremesa irlandesa)
S['frescos_verano'] = spec(MAN, manijas([ANIMALCH], [SALROSADO]))
S['brindis_dos'] = spec(MAN, manijas([SEXB], [(FLAUTA, G), (FLAUTA, dict(G, gap=0.4))]))
for n, sp in S.items():
    for it in sp['items']:
        if it['id'] in (FLAUTA, COPAS): it['vidrio_min'] = 0.3
        if it['id'] == COPAS: it['unidades'] = 2  # la foto muestra el par de copas
    json.dump(sp, open(f'work/specs6/{n}.json', 'w'), indent=1)
print(len(S))
