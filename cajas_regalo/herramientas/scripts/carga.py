"""Paquete para el chat que carga las boxes en la tienda (17/12).

Arma carga/ con un PNG por box (los re-renderiza fuera4 desde su spec), 'Contenido de las boxes.csv' y LEEME.txt,
y el ZIP 'Cajas de regalo EDB - PNG para cargar.zip'.
Datos de la tienda (nombre, precio, stock, SKU) al 17/12 en work/carga/tienda_171217.json.
"""
import csv, json, os, shutil, zipfile
os.chdir('/home/claude/cajas')
T = json.load(open('work/carga/tienda_171217.json'))
B = json.load(open('work/carga_boxes.json'))
CAJA = {'base_logo_limpia.png': ('Caja con manijas', '361305649'),
        'base_ilustrada_limpia.png': ('Caja de 3 divisiones', '361305650'),
        'base_frente_limpia.png': ('Maletín', '361305653')}
CAT = [('Vinos tintos', ['Malbec de todos los días', 'Malbec y Cabernet', 'Dúo Malbec', 'Malbec tres terruños', 'El Malbec y sus cortes',
                         'Malbec de altura', 'Malbec en tres regiones', 'Los tres Catena', 'Burdeos en los Andes', 'Íconos de Catena Zapata']),
       ('Blancos y rosados', ['Frescos para el verano']),
       ('Espumantes', ['Brindis para dos', 'Dúo Cruzat', 'Blanco y rosado de alta gama', 'Burbujas y chocolate']),
       ('Combinadas', ['Rutini', 'Angélica Zapata a la mesa', 'Para todos los gustos']),
       ('Cervezas importadas', ['Holanda en tres estilos', 'Tres trapenses', 'Belgas fuertes', 'Ocho estilos de cerveza', 'Bélgica en siete estilos']),
       ('Whisky', ['Whisky irlandés', 'Whisky', 'Single malt escocés']),
       ('Aperitivos', ['Spritz', 'Aperitivo italiano', 'La hora del vermut']),
       ('Sin alcohol', ['Cervezas sin alcohol', 'Brindis sin alcohol'])]
IDEA = {
 'Malbec de todos los días': 'Dos Malbec para todos los días, los dos de Pulenta Estate (Alto Agrelo).',
 'Malbec y Cabernet': 'Las dos cepas tintas clásicas: Luigi Bosca Malbec y Finca Sophenia Estate Reserva Cabernet Sauvignon (Gualtallary).',
 'Dúo Malbec': 'Dos Malbec clásicos de Mendoza: Rutini y Angélica Zapata.',
 'Malbec tres terruños': 'El Malbec en tres terruños: Luján de Cuyo (Luigi Bosca), Valle de Uco (Numina) y Cafayate, Salta (Piattelli), con dos chocolates La Goulue para tintos.',
 'El Malbec y sus cortes': 'El Malbec solo (Trapiche Medalla), con Cabernet (DV Catena Cabernet-Malbec) y en un gran corte (Numina Gran Corte).',
 'Malbec de altura': 'Un viñedo o tres parajes: DV Catena Adrianna (un solo viñedo, en Gualtallary) y Luca Malbec (Altamira, La Consulta y Gualtallary).',
 'Malbec en tres regiones': 'Una línea, tres regiones: DV Catena Malbec-Malbec (Mendoza) y L\'Esploratore de Cafayate (Salta) y de La Rioja, con dos chocolates La Goulue.',
 'Los tres Catena': 'La familia Catena: Angélica Zapata (la línea dedicada a la madre de Nicolás), Luca (de su hija Laura) y Alma Negra (de su hijo Ernesto).',
 'Burdeos en los Andes': 'Las cuatro uvas de Burdeos en la línea Angélica Zapata: Cabernet Sauvignon, Cabernet Franc, Merlot y Malbec, con dos chocolates La Goulue.',
 'Íconos de Catena Zapata': 'Tres íconos de Catena Zapata: Malbec Argentino, Nicolás Catena Zapata y Birth of Cabernet.',
 'Frescos para el verano': 'Un blanco y un rosado para el verano.',
 'Brindis para dos': 'Para brindar de a dos: Salentein Extra Brut y dos copas flauta.',
 'Dúo Cruzat': 'Cruzat Premier Extra Brut y Rosé Extra Brut, espumantes de método tradicional de Luján de Cuyo.',
 'Blanco y rosado de alta gama': 'Dos espumantes de alta gama: DV Catena Nature (Chardonnay y Pinot Noir de Tupungato) y Baron B Brut Rosé.',
 'Burbujas y chocolate': 'Tres casas de burbujas: Alyda van Salentein Brut Nature, Cruzat Cuvée Nature y Alma Negra Blanc de Blancs, con cuatro chocolates La Goulue.',
 'Rutini': 'Rutini Extra Brut y Rutini Malbec.',
 'Angélica Zapata a la mesa': 'Para la mesa: Angélica Zapata Chardonnay para la entrada y Malbec para el plato, con aceite de oliva DV Catena y aceto balsámico Millán.',
 'Para todos los gustos': 'De la previa a la sobremesa: Vermouth Juana Rosso, Cruzat Cuvée Nature, Alma Negra Tinto y Johnnie Walker Black Label, con dos chocolates La Goulue.',
 'Holanda en tres estilos': 'Tres estilos de Holanda: \'t IJ IJwit e IPA (Brouwerij \'t IJ, Ámsterdam) y La Trappe Blond, con papas.',
 'Tres trapenses': 'Las trapenses de la abadía de Koningshoeven (La Trappe, Holanda): Blond, Dubbel y Quadrupel, con papas.',
 'Belgas fuertes': 'Tres belgas fuertes: Gulden Draak Blonde y Red, y Delirium Tremens al medio, con papas.',
 'Ocho estilos de cerveza': 'Ocho estilos para catar: Asahi, Peroni, Trooper, Chimay Tripel, Kaiserdom IPA, Delirium Argentum, Delirium Tremens y Schlenkerla Märzen, con pretzels.',
 'Bélgica en siete estilos': 'Bélgica en siete estilos (pasa a nueve).',
 'Whisky irlandés': 'Jameson con dos vasos de whisky.',
 'Whisky': 'Johnnie Walker Black Label con dos vasos de whisky.',
 'Single malt escocés': 'The Glenlivet 12 años, single malt de Speyside, con dos vasos The Glenlivet.',
 'Spritz': 'Para el Aperol Spritz: Aperol y Freixenet.',
 'Aperitivo italiano': 'Tres aperitivos italianos: Aperol, Campari y Cynar.',
 'La hora del vermut': 'Tres vermuts: Lunfa, Juana Rosso y Desconfiado.',
 'Cervezas sin alcohol': 'Tres cervezas sin alcohol: Estrella Galicia 0,0, Corona Cero y Clausthaler, con pretzels.',
 'Brindis sin alcohol': 'Para brindar sin alcohol: Codorníu Zero, sidra sin alcohol, Peroni 0% y Clausthaler, con chocolate y pretzels.',
}
PEND = {
 'Frescos para el verano': 'Pendiente, sin foto en este ZIP: Santiago pidió el Carmela Benegas Rosé en lugar del Salentein Rosé y otro nombre. El Carmela ya tiene stock (18), pero no tiene foto. Los productos de esta fila son los nuevos.',
 'Bélgica en siete estilos': 'Pendiente, sin foto en este ZIP: Santiago pidió sacar los snacks y sumar la Delirium Argentum y la Gulden Draak Classic, y pasa a llamarse "Bélgica en nueve estilos". La Gulden Draak Classic no tiene foto. Los productos de esta fila son los nuevos.',
 'Spritz': 'Pendiente: va el Freixenet Italian, que todavía no está cargado en la tienda. La foto muestra el Freixenet Prosecco (99416327, stock 0), que no es el producto del kit.',
}
NOTA = {
 'Ocho estilos de cerveza': 'El pretzel es el de 300 g (3092-O).',
 'Cervezas sin alcohol': 'El pretzel del kit es el de 150 g (3091-O). La foto muestra el paquete de 300 g de la misma marca, porque la foto del de 150 g muestra palitos.',
 'Brindis sin alcohol': 'El pretzel del kit es el de 150 g (3091-O). La foto muestra el paquete de 300 g de la misma marca, porque la foto del de 150 g muestra palitos.',
 'Burbujas y chocolate': 'Los 4 chocolates tienen menos de 5 en stock; Santiago avisó que entra más.',
}
NUEVO = {  # composición pedida por Santiago para las dos pendientes
 'Frescos para el verano': [('197031181', 1), ('388491683', 1)],
 'Bélgica en siete estilos': [('388491281', 1), ('388491153', 1), ('388491014', 1), ('388491275', 1), ('388490991', 1),
                              ('388491175', 1), ('388491188', 1), ('361305937', 1), ('388491070', 1)],
}
pesos = lambda n: '$' + f'{n:,}'.replace(',', '.')
orden = [(c, n) for c, ns in CAT for n in ns]
assert sorted(n for _, n in orden) == sorted(B), set(B) ^ {n for _, n in orden}

if os.path.exists('carga'): shutil.rmtree('carga')
os.makedirs('carga')
rows = []
for k, (cat, n) in enumerate(orden, 1):
    b = B[n]
    caja, cid = CAJA[b['caja_png']]
    comp = list(b['items'].items())
    if n in NUEVO: comp = NUEVO[n]
    if n == 'Spritz': comp = [(i, q) for i, q in comp if i != '99416327']   # el Freixenet Italian no está en la tienda
    prods = ', '.join(f"{T[i][0]}" + (f" x{q}" if q > 1 else '') for i, q in comp) + (', Freixenet Italian (no está cargado)' if n == 'Spritz' else '')
    ids = ', '.join(f"{i} x{q}" for i, q in comp) + f", {cid} x1 (caja)"
    skus = ', '.join(f"{T[i][3]} x{q}" for i, q in comp) + f", {T[cid][3]} x1 (caja)"
    precio = sum(T[i][1] * q for i, q in comp)
    armables = min(T[i][2] // q for i, q in comp)
    bajos = [f"{T[i][0]} ({T[i][2]})" for i, q in comp if T[i][2] < (5 if q == 1 else 8)]   # mínimo 5, y 8 para lo que va de a 2
    png = '' if n in ('Frescos para el verano', 'Bélgica en siete estilos') else b['jpg'][:-4] + '.png'
    if png: shutil.copy('carga_png/' + png, 'carga/' + png)
    notas = [x for x in [NOTA.get(n), ('Stock bajo: ' + ', '.join(bajos) + '.') if bajos else None,
                         'La caja con manijas (4324-O) tiene stock 0 y está oculta: el kit queda sin stock hasta que se cargue.' if cid == '361305649' else None] if x]
    rows.append({'N°': k, 'Box': n, 'Categoría': cat, 'Archivo PNG': png or '(sin foto en este ZIP)', 'Caja': caja,
                 'Productos': prods, 'IDs Tiendanube (id x cantidad)': ids, 'SKUs Dux (SKU x cantidad)': skus,
                 'Productos distintos con la caja': len(comp) + 1 + (n == 'Spritz'),
                 'Precio de los productos': pesos(precio) + (' + el Freixenet' if n == 'Spritz' else ''),
                 'Precio con la caja': pesos(precio + T[cid][1]) + (' + el Freixenet' if n == 'Spritz' else ''),
                 'Armables hoy, sin contar la caja': '-' if n == 'Spritz' else armables,
                 'Estado': PEND.get(n, 'Lista para cargar'), 'Notas': ' '.join(notas), 'Idea para la descripción': IDEA[n]})
with open('carga/Contenido de las boxes.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=';'); w.writeheader(); w.writerows(rows)
json.dump(rows, open('work/carga/filas.json', 'w'), ensure_ascii=False, indent=1)
listas = sum(1 for r in rows if r['Estado'] == 'Lista para cargar')
open('carga/LEEME.txt', 'w', encoding='utf-8').write(open('work/carga/LEEME.txt', encoding='utf-8').read())
z = 'Cajas de regalo EDB - PNG para cargar.zip'
if os.path.exists(z): os.remove(z)
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for f in sorted(os.listdir('carga')): zf.write('carga/' + f, f)
print(z, round(os.path.getsize(z) / 1e6, 1), 'MB')
print(len(rows), 'boxes,', listas, 'listas,', len([f for f in os.listdir('carga') if f.endswith('.png')]), 'PNG')
