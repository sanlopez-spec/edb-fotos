"""Ronda 14 (17/12, 12:07): segunda página de revisión.

Santiago: "armame otra página de revisión con más box de regalo, siento que algunas que hicimos al principio no las pusiste".
Vuelven las boxes de las rondas 1 a 6 que no llegaron a la primera página, adaptadas a las reglas de después,
y se suman dos whiskies con el formato de la box Whisky aprobada (botella + 2 Vasos Whisky Mareado).
Escribe los specs en work/specs8/.
"""
import json, os, sys
sys.path.insert(0, 'scripts')
from lados import maletin, caja3, manijas, _it, W
from r12 import MAL, C3, MAN, spec, G

# espumantes
CHEB, CHROSE = '37148368', '37148369'            # Chandon Extra Brut y Rosé
CRZEB, CRZROSE = '102802730', '102802734'        # Cruzat Premier Extra Brut y Rosé Extra Brut
# tintos y blancos
RUTMAL, AZMAL, AZCHARD = '36786300', '36786167', '37148325'
LB, NUMMAL, PIAT = '36786246', '36786303', '361306099'   # Luigi Bosca, Numina y Piattelli Reserva (Cafayate)
# gourmet, chocolates y vasos
ACEITE, ACETO = '197073956', '199428027'         # DV Catena Aceite de Oliva Blend de la Familia 500 ml, Millán Aceto Balsámico 250 ml
N2, CABS = '97647763', '83685859'
JAMESON, GLEN12, VASO = '37148068', '83685993', '197073699'
VGLEN = '361306057'                               # Vaso Whisky Glenlivet (stock 6 al 17/12)


def whisky(botella, vaso=VASO):
    """Mismo armado que la box Whisky aprobada: botella a la izquierda y los dos vasos a la derecha, el segundo un poco adelante."""
    items = manijas([botella], [(vaso, G)])
    x2 = items[-1]['x_cm'] + 0.654 * W(vaso)          # el mismo corrimiento que en la box Whisky (5,49 cm con el Mareado)
    items.append({**items[-1], 'x_cm': round(x2, 2), 'dy_cm': 1.6, 'k': 1.02})
    return spec(MAN, items)


S = {}
# --- las del principio ---
S['duo_chandon'] = spec(MAN, manijas([CHEB], [CHROSE]))                    # ronda 4, aprobada
S['duo_cruzat'] = spec(MAN, manijas([CRZEB], [CRZROSE]))                   # ronda 6
S['duo_malbec'] = spec(MAN, manijas([RUTMAL], [AZMAL]))                    # ronda 4, aprobada: Rutini y Angélica Zapata
# ronda 1, aprobada: Luján de Cuyo, Valle de Uco y Salta. El El Esteco tiene 1, va el Piattelli de la versión de 3 divisiones.
S['malbec_tres_terrunos'] = spec(C3, caja3([NUMMAL, LB, N2], [PIAT, CABS]))
# ronda 1 "Catena Zapata": mezclaba DV Catena con Angélica Zapata, que Santiago no quiere. Queda toda Angélica Zapata,
# blanco y tinto, con el aceite de la familia Catena y el aceto. Son 4 botellas: va en el maletín.
S['angelica_mesa'] = spec(MAL, maletin([AZCHARD, ACETO], [AZMAL, ACEITE]))
# tanda 2 (17/12, 16:32): Santiago la aprobó "en la caja de tres".
S['angelica_mesa'] = spec(C3, caja3([AZCHARD, ACETO], [AZMAL, ACEITE]))
# --- nuevas, con el formato de la box Whisky ---
S['whisky_irlandes'] = whisky(JAMESON)
S['single_malt'] = whisky(GLEN12)
# tanda 2 (17/12, 16:32): "con los vasos Glenlivet".
S['single_malt'] = whisky(GLEN12, VGLEN)

if __name__ == '__main__':
    os.makedirs('work/specs8', exist_ok=True)
    for k, s in S.items():
        json.dump(s, open(f'work/specs8/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(len(S), 'specs')
