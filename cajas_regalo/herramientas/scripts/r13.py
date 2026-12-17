"""Ronda 13 (17/12): cambios de Santiago después de revisar las 45 en la página de revisión.

Quedan 25 boxes. Acá se arman las que cambian; Bélgica y Frescos esperan fotos (Gulden Draak Classic y Carmela Rosé).
Escribe los specs en work/specs7/.
"""
import json, os, sys
sys.path.insert(0, 'scripts')
from lados import maletin, caja3, manijas, lados, _it
from r12 import MAL, C3, MAN, fila, spec, G

# vinos
DVCM, TRAP, NUMGC = '36786209', '83685929', '361306166'            # DV Catena Cabernet-Malbec, Trapiche Medalla Malbec, Numina Gran Corte
AZCS, AZCF, AZMER, AZMAL = '36786166', '37148473', '361305618', '36786167'
LUCA, ALMANEGRA = '197031623', '36786160'
NICOLAS, MARG, BIRTH = '106338049', '52861485', '361305597'
# espumantes
SEXB, DVNAT, BBROSE, FREIX = '37148405', '361305605', '37148360', '99416327'   # FREIX: foto del Freixenet Prosecco (el Italian no está cargado)
# aperitivos y vermut
APEROL, CAMPARI, CYNAR = '37148149', '37148150', '37148155'
JUANA, LUNFA, DESCONF = '361305900', '37148470', '197073793'
# cervezas
ASAHI, PERONI, TROOPER, KAIS = '361306134', '361306133', '361305683', '361305765'
ARG, CHIMAY, TREMENS, SCHL = '361305937', '388490991', '361305934', '361305922'
EST00, CORONA0, CLAUS = '361305667', '388490995', '211470034'
# chocolates, copas y snacks
CABS, N2 = '83685859', '97647763'
FLAUTA = '361305688'
PRETZ = '198877758'   # foto nueva: la del paquete de 300 g, que muestra pretzels (la de 150 g mostraba palitos)

S = {}
# Del varietal al gran corte pasa a "El Malbec y sus cortes": Malbec solo, Cabernet-Malbec y Gran Corte con base Malbec, sin chocolates
S['malbec_cortes'] = spec(C3, caja3([DVCM, TRAP], [NUMGC]))
# Burdeos en los Andes: al maletín y suma el Angélica Zapata Malbec (también nació en Burdeos)
S['d3_burdeos'] = spec(MAL, maletin([AZCS, AZCF, CABS], [AZMER, AZMAL, N2]))
S['d3_tres_catena'] = spec(C3, caja3([LUCA, AZMAL], [ALMANEGRA]))          # sin chocolates
S['iconos'] = spec(C3, caja3([NICOLAS, MARG], [BIRTH]))                   # sin chocolates
# Brindis para dos: la foto del Salentein Extra Brut estaba cortada abajo; va la foto entera
S['brindis_dos'] = spec(MAN, manijas([SEXB], [(FLAUTA, G), (FLAUTA, dict(G, gap=0.4))]))
# Blanco y rosado de alta gama: DV Catena Nature con la foto mejorada y Baron B Brut Rosé en lugar del Cruzat Finca Las Peñas
S['m_espumantes'] = spec(MAN, manijas([DVNAT], [BBROSE]))
# Ocho estilos: sale la Reeper B, entra la Chimay Tripel, salen las papas.
# 13b (17/12, 11:55): sin hueco en el medio. Las latas y la Chimay van delante del centro de la caja,
# y los Pretzel de 300 g a un costado, un poco detrás de la botella de afuera.
PRETZ300 = '202160478'
# 13c (17/12, 12:07: "puede estar más armoniosa, está rara en tamaños"): una sola fila delante de la caja, como Bélgica,
# todas a la misma altura de piso y escala. La bolsa va a la izquierda, un poco detrás de la Asahi y un poco más atrás
# (k 0.97), sin taparle el texto. La fila se centra para que todo el conjunto quede centrado en la caja; así las latas
# y la Chimay caen debajo del logo. La lata de Kaiserdom es de 440 ml: 14,7 cm de alto (antes figuraba con 15,7).
def _ocho(orden, ov=5.0, gap=0.15, dy=1.5, k=1.02, bag_dy=0.6, bag_k=0.97):
    from lados import W
    wb = W(PRETZ300) * bag_k
    row = fila(orden, 25 + (wb - ov) / 2, dy, gap=gap, k=k)
    left = row[0]['x_cm'] - W(orden[0]) * k / 2
    bag = dict(_it(PRETZ300, left + ov - wb / 2, {'dy': bag_dy, 'z': -1})); bag['k'] = bag_k
    return spec(MAL, [bag] + row, tapar=True)
S['cervezas'] = _ocho([ASAHI, PERONI, TROOPER, CHIMAY, KAIS, ARG, TREMENS, SCHL])
# Spritz: Freixenet en lugar del Chandon
S['spritz'] = spec(MAN, manijas([APEROL], [FREIX]))
# Aperitivo italiano y La hora del vermut: sin snacks, en la caja de 3. En el vermut, Juana en lugar del Primmo.
S['aperitivo_italiano'] = spec(C3, caja3([CAMPARI, APEROL], [CYNAR]))
S['vermut'] = spec(C3, caja3([JUANA, LUNFA], [DESCONF]))
# Cervezas sin alcohol: Clausthaler lata en lugar de la Darwin; la Corona Cero (porrón) al medio
S['cervezas_0'] = spec(C3, [dict(_it(PRETZ, 2.8, {'dy': 0.9}), k=1.0)] + fila([EST00, CORONA0, CLAUS], 18.4, 1.8, gap=0.4, k=1.02), tapar=True)

if __name__ == '__main__':
    os.makedirs('work/specs7', exist_ok=True)
    for k, s in S.items():
        for it in s['items']:
            if it['id'] == FLAUTA: it['vidrio_min'] = 0.3
        json.dump(s, open(f'work/specs7/{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(len(S), 'specs')
