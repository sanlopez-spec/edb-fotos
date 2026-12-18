"""Ronda 15 (18/12): specs de Belgica en nueve estilos y Spritz. Correr despues de r15.py (recortes y medidas)."""
import json, sys
sys.path.insert(0, 'scripts')
from lados import manijas, W
from r12 import MAL, MAN, fila, spec
from fuera4 import render

VEDETT, ARGENTUM, CHOUFFE, DUVEL, SAISON = '388491281', '361305937', '388491153', '388491014', '388491275'
CHIMAY, GULDEN, MONKS, PIRAAT = '388490991', '388491070', '388491175', '388491188'
APEROL, FREIXIT = '37148149', '389012212'

S = {}
# Nueve cervezas en una fila delante del maletin, como la version de siete que a Santiago le gusto mucho.
# La lata queda en el medio; las dos botellas finas (Argentum y Monk's) van en espejo, segunda y octava.
# La Gulden Draak es blanca: va delante del carton, no en la punta contra el fondo blanco.
S['belgica_nueve'] = spec(MAL, fila([VEDETT, ARGENTUM, CHOUFFE, DUVEL, SAISON, CHIMAY, GULDEN, MONKS, PIRAAT], 25, 1.5, gap=0.3, k=1.02), tapar=True)
S['spritz'] = spec(MAN, manijas([APEROL], [FREIXIT]))
for k, s in S.items():
    json.dump(s, open(f'work/specs9/{k}.json', 'w'), ensure_ascii=False, indent=1)
    render(json.load(open(f'work/specs9/{k}.json')), f'out/{k}.jpg')
