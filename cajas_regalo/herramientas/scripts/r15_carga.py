"""PNG de las dos boxes nuevas y boxes_carga.json con 30 boxes (28 + Spritz y Belgica en nueve estilos)."""
import cv2, json, sys
sys.path.insert(0, 'scripts')
from fuera4 import render
REPO = '/home/claude/sanlopez-spec/edb-fotos/tema_carrito_regalos/boxes_carga.json'
PNG = {'spritz': 'box-spritz.png', 'belgica_nueve': 'box-belgica-en-nueve-estilos.png'}
for k, f in PNG.items():
    rep = render(json.load(open(f'work/specs9/{k}.json')), f'entrega/{f}', verbose=False)
    im = cv2.imread(f'entrega/{f}'); print(f, im.shape, rep, 'esquinas', im[0, 0].tolist(), im[-1, -1].tolist())
d = json.load(open(REPO))
# 1) Holanda: las dos 't IJ son de 330 ml (la etiqueta dice INH 330 ML); la ficha de la tienda dice 300
h = next(b for b in d if b['n'] == '19'); antes = h['descripcion']
h['descripcion'] = antes.replace("IJwit, 300 ml", "IJwit, 330 ml").replace("IPA, 300 ml", "IPA, 330 ml")
assert h['descripcion'] != antes and '300 ml' not in h['descripcion']
# 2) Belgica en nueve estilos (va en el lugar 23) y Spritz (27)
caja_m = '<p><strong>LA CAJA</strong><br>Caja EDB Maletín. Medidas: 11 x 30 x 50 cm.</p>'
caja_x2 = '<p><strong>LA CAJA</strong><br>Caja EDB con manijas. Medidas: 12 x 22 x 32 cm.</p>'
belgica = {
 'n': '23', 'nombre': 'Box Bélgica en nueve estilos', 'caja': 'Caja EDB Maletín',
 'componentes': {'388491281': 1, '361305937': 1, '388491153': 1, '388491014': 1, '388491275': 1, '388490991': 1, '388491070': 1, '388491175': 1, '388491188': 1, '361305653': 1},
 'foto': 'PENDIENTE: box-belgica-en-nueve-estilos.png', 'alt': 'Box Bélgica en nueve estilos, Caja EDB Maletín',
 'descripcion': '<p>Nueve cervezas para recorrer Bélgica: Vedett, blanca de trigo; Delirium Argentum, IPA ámbar; La Chouffe, rubia de las Ardenas; Duvel, rubia fuerte; Saison Dupont, bien lupulada; Chimay Tripel, trapense; Gulden Draak Classic, tripel oscura; Monk\'s Café, roja agria de Flandes; y Piraat, rubia de 10,5%.</p>'
   '<p><strong>PRODUCTOS INCLUIDOS</strong><br>1 Vedett Extra White, 330 ml. Breendonk, Bélgica.<br>1 Delirium Argentum Amber IPA, 330 ml. Melle, Bélgica.<br>1 La Chouffe, 330 ml. Achouffe, Bélgica.<br>1 Duvel, 330 ml. Breendonk, Bélgica.<br>1 Saison Dupont Dry Hop, lata, 330 ml. Tourpes, Bélgica.<br>1 Chimay Tripel, 330 ml. Chimay, Bélgica.<br>1 Gulden Draak Classic, 330 ml. Ertvelde, Bélgica.<br>1 Monk\'s Café Flemish Sour Ale, 330 ml. Ertvelde, Bélgica.<br>1 Piraat, 330 ml. Ertvelde, Bélgica.</p>' + caja_m,
 'precio_csv': '$93.300'}
spritz = {
 'n': '27', 'nombre': 'Box Spritz', 'caja': 'Caja EDB con manijas', 'componentes': {'37148149': 1, '389012212': 1, '361305649': 1},
 'foto': 'PENDIENTE: box-spritz.png', 'alt': 'Box Spritz, Caja EDB con manijas',
 'descripcion': '<p>Para el Aperol Spritz: Aperol y Freixenet Italian Selection, un espumante italiano extra dry. Van 3 partes de espumante, 2 de Aperol y 1 de soda, con mucho hielo y una rodaja de naranja.</p>'
   '<p><strong>PRODUCTOS INCLUIDOS</strong><br>1 Aperol, 750 ml. Padua, Italia.<br>1 Freixenet Italian Selection Sparkling, 750 ml. Italia.</p>' + caja_x2,
 'precio_csv': '$41.500'}
d = sorted(d + [belgica, spritz], key=lambda b: int(b['n']))
# precios del conector, 18/12 18:24
P = {'388491281': 7400, '361305937': 11000, '388491153': 8800, '388491014': 8800, '388491275': 9400, '388490991': 12500, '388491070': 10500, '388491175': 11500, '388491188': 9900, '361305653': 3500, '37148149': 15000, '389012212': 24000, '361305649': 2500}
S = {'388491281': 21, '361305937': 8, '388491153': 20, '388491014': 16, '388491275': 24, '388490991': 19, '388491070': 12, '388491175': 22, '388491188': 6, '361305653': 30, '37148149': 40, '389012212': 17}
for b in (belgica, spritz):
    tot = sum(P[i] * q for i, q in b['componentes'].items()); lim = min((S[i] // q, i) for i, q in b['componentes'].items() if i in S)
    print(b['nombre'], tot, b['precio_csv'], 'productos', len(b['componentes']), 'armables', lim)
    assert b['precio_csv'] == '$' + f'{tot:,}'.replace(',', '.') and len(b['componentes']) <= 10
json.dump(d, open('entrega/boxes_carga.json', 'w'), ensure_ascii=False, indent=1); print(len(d), 'boxes')
