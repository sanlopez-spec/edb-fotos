"""Descripciones de las 28 EDB Box: idea, productos incluidos (tamaño y origen, según la ficha de cada producto en la tienda) y medidas de la caja."""
import csv, json, re, html

# id: (nombre singular, nombre plural, tamaño, origen) — tamaño y origen salen de la ficha del producto en la tienda.
P = {
    '198877735': ('La Zulema Malbec', None, '750 ml', 'Agrelo, Luján de Cuyo, Mendoza'),
    '361306118': ('La Flor Malbec', None, '750 ml', 'Alto Agrelo y Valle de Uco, Mendoza'),
    '36786246': ('Luigi Bosca Malbec', None, '750 ml', 'Mendoza'),
    '388491760': ('Finca Sophenia Estate Reserva Cabernet Sauvignon', None, '750 ml', 'Gualtallary, Valle de Uco, Mendoza'),
    '36786300': ('Rutini Malbec', None, '750 ml', 'Valle de Uco, Mendoza'),
    '36786167': ('Angélica Zapata Malbec', None, '750 ml', 'Valle de Uco, Mendoza'),
    '36786303': ('Salentein Numina Malbec', None, '750 ml', 'Valle de Uco, Mendoza'),
    '361306099': ('Piattelli Reserva Malbec', None, '750 ml', 'Cafayate, Salta'),
    '36786209': ('DV Catena Cabernet-Malbec', None, '750 ml', 'Agrelo y Lunlunta, Mendoza'),
    '83685929': ('Trapiche Medalla Malbec', None, '750 ml', 'Mendoza'),
    '361306166': ('Salentein Numina Gran Corte', None, '750 ml', 'Valle de Uco, Mendoza'),
    '83685802': ('DV Catena Malbec Adrianna', None, '750 ml', 'Gualtallary, Valle de Uco, Mendoza'),
    '197031623': ('Luca Malbec', None, '750 ml', 'Valle de Uco, Mendoza'),
    '197031873': ("DV Catena L'Esploratore Malbec de La Rioja", None, '750 ml', 'Valles del Famatina, La Rioja'),
    '197031870': ("DV Catena L'Esploratore Malbec de Cafayate", None, '750 ml', 'Cafayate, Salta'),
    '36786210': ('DV Catena Malbec-Malbec', None, '750 ml', 'Lunlunta y Agrelo, Mendoza'),
    '36786160': ('Alma Negra Tinto', None, '750 ml', 'Rivadavia, Mendoza'),
    '36786166': ('Angélica Zapata Cabernet Sauvignon', None, '750 ml', 'Valle de Uco, Mendoza'),
    '37148473': ('Angélica Zapata Cabernet Franc', None, '750 ml', 'Mendoza'),
    '361305618': ('Angélica Zapata Merlot', None, '750 ml', 'Agrelo y Gualtallary, Mendoza'),
    '106338049': ('Nicolás Catena Zapata', None, '750 ml', 'Valle de Uco, Mendoza'),
    '52861485': ('Catena Zapata Malbec Argentino', None, '750 ml', 'Valle de Uco, Mendoza'),
    '361305597': ('Catena Zapata Birth of Cabernet', None, '750 ml', 'Agrelo y Valle de Uco, Mendoza'),
    '37148325': ('Angélica Zapata Chardonnay', None, '750 ml', 'Gualtallary, Valle de Uco, Mendoza'),
    '37148405': ('Salentein Extra Brut', None, '750 ml', 'Valle de Uco, Mendoza'),
    '102802730': ('Cruzat Premier Extra Brut', None, '750 ml', 'Perdriel, Luján de Cuyo, Mendoza'),
    '102802734': ('Cruzat Premier Rosé', None, '750 ml', 'Luján de Cuyo, Mendoza'),
    '361305605': ('DV Catena Espumante Nature', None, '750 ml', 'Tupungato, Valle de Uco, Mendoza'),
    '37148360': ('Baron B Brut Rosé', None, '750 ml', 'Valle de Uco, Mendoza'),
    '114440659': ('Cruzat Cuvée Nature', None, '750 ml', 'Tupungato, Valle de Uco, Mendoza'),
    '83685898': ('Alyda van Salentein Brut Nature', None, '750 ml', 'San Pablo, Valle de Uco, Mendoza'),
    '37148356': ('Alma Negra Espumante Blanc de Blancs', None, '750 ml', 'Agrelo y Tupungato, Mendoza'),
    '37148403': ('Rutini Extra Brut', None, '750 ml', 'Valle de Uco, Mendoza'),
    '361306244': ('Espumante Codorníu Zero, sin alcohol', None, None, 'Cataluña, España'),
    '97647763': ('Chocolate La Goulue Tableta N°2, 55% cacao con pimienta roja', None, None, 'Argentina, con chocolate belga'),
    '83685859': ('Chocolate La Goulue Barra rellena de Cabernet Sauvignon', None, None, 'Argentina, con chocolate belga'),
    '83685863': ('Chocolate La Goulue Barra rellena de Torrontés', None, None, 'Argentina, con chocolate belga'),
    '83685865': ('Chocolate La Goulue Barra rellena de Malbec Rosé', None, None, 'Argentina, con chocolate belga'),
    '95233606': ('Chocolate La Goulue Tableta N°4 con almendras', None, None, 'Argentina, con chocolate belga'),
    '97647765': ('Chocolate La Goulue Tableta N°3, 55% cacao con sal marina', None, None, 'Argentina, con chocolate belga'),
    '197073798': ('Chocolate La Goulue Barra rellena de dulce de leche', None, None, 'Argentina, con chocolate belga'),
    '199428027': ('Aceto balsámico Millán', None, '250 ml', None),
    '197073956': ('Aceite de oliva DV Catena Blend de la Familia', None, '500 ml', 'Rivadavia, Mendoza'),
    '34993557': ('Johnnie Walker Black Label 12 años', None, '750 ml', 'Escocia'),
    '37148068': ('Jameson', None, '750 ml', 'Irlanda'),
    '83685993': ('The Glenlivet 12 años', None, None, 'Speyside, Escocia'),
    '37148149': ('Aperol', None, '750 ml', 'Padua, Italia'),
    '37148150': ('Campari', None, '750 ml', 'Italia'),
    '37148155': ('Cynar', None, '750 ml', 'Italia'),
    '361305900': ('Vermouth Juana Rosso', None, None, 'Argentina'),
    '37148470': ('Vermut Lunfa', None, None, 'Argentina'),
    '197073793': ('Desconfiado Vermouth', None, '750 ml', 'Mendoza'),
    '58651581': ('Papas Boutique Chips Salt & Vinegar', None, '65 g', None),
    '35689638': ('Papas Boutique Chips Honey Mustard', None, '65 g', None),
    '35689752': ('Papas Boutique Chips Natural Sea Salt', None, '65 g', None),
    '388490988': ("Brouwerij 't IJ IJwit", None, '300 ml', 'Ámsterdam, Países Bajos'),
    '388491156': ('La Trappe Blond', None, '330 ml', 'Berkel-Enschot, Países Bajos'),
    '388490985': ("Brouwerij 't IJ IPA", None, '300 ml', 'Ámsterdam, Países Bajos'),
    '388491163': ('La Trappe Dubbel', None, '330 ml', 'Berkel-Enschot, Países Bajos'),
    '388491165': ('La Trappe Quadrupel', None, '330 ml', 'Berkel-Enschot, Países Bajos'),
    '388491061': ('Gulden Draak Blonde', None, '330 ml', 'Ertvelde, Bélgica'),
    '361305934': ('Delirium Tremens', None, '330 ml', 'Melle, Bélgica'),
    '388491074': ('Gulden Draak Red', None, '330 ml', 'Ertvelde, Bélgica'),
    '202160478': ('Pretzel Malteado Premium', None, '300 g', None),
    '361306134': ('Asahi Super Dry', None, '330 ml', 'Japón'),
    '361306133': ('Peroni Nastro Azzurro', None, '330 ml', 'Italia'),
    '361305683': ('Trooper Lager (Iron Maiden), lata', None, '500 ml', 'Stockport, Inglaterra'),
    '388490991': ('Chimay Tripel', None, '330 ml', 'Chimay, Bélgica'),
    '361305765': ('Kaiserdom IPA, lata', None, '440 ml', 'Bamberg, Alemania'),
    '361305937': ('Delirium Argentum Amber IPA', None, '330 ml', 'Melle, Bélgica'),
    '361305922': ('Aecht Schlenkerla Rauchbier Märzen', None, '500 ml', 'Bamberg, Alemania'),
    '198877758': ('Pretzel Malteado Premium', None, '150 g', None),
    '361305667': ('Estrella Galicia 0,0 Tostada, lata', None, '330 ml', 'A Coruña, España'),
    '388490995': ('Corona Cero', None, '330 ml', 'Zárate, Buenos Aires'),
    '211470034': ('Clausthaler sin alcohol, lata', None, '500 ml', 'Alemania'),
    '361305654': ('Sidra sin alcohol Cider', None, '500 ml', None),
    '361306139': ('Peroni Nastro Azzurro 0,0', None, '330 ml', 'Italia'),
    '361305688': ('Copa flauta Rona Gala', 'Copas flauta Rona Gala', '175 ml', 'Eslovaquia'),
    '197073699': ('Vaso de whisky Mareado', 'Vasos de whisky Mareado', None, None),
    '361306057': ('Vaso de whisky The Glenlivet', 'Vasos de whisky The Glenlivet', None, None),
}

# Cada box: productos en el orden en que se muestran (los extras al final) e idea para la descripción.
B = {
    'Malbec de todos los días': (['198877735', '361306118'],
        'Dos Malbec de Pulenta Estate para el día a día: La Zulema, de su finca en Agrelo, y La Flor, la línea más joven y frutada de la bodega.'),
    'Malbec y Cabernet': (['36786246', '388491760'],
        'Las dos cepas tintas clásicas: el Malbec de Luigi Bosca, de la familia Arizu, y el Cabernet Sauvignon de un solo viñedo de Finca Sophenia, en Gualtallary.'),
    'Dúo Malbec': (['36786300', '36786167'],
        'Dos Malbec clásicos del Valle de Uco: Rutini, de Altamira, Gualtallary y La Consulta, y Angélica Zapata, del viñedo Angélica Sur de Catena Zapata.'),
    'Malbec tres terruños': (['36786246', '36786303', '361306099', '97647763', '83685859'],
        'El Malbec en tres terruños: Luján de Cuyo (Luigi Bosca), Valle de Uco (Numina) y Cafayate, en Salta (Piattelli), con dos chocolates La Goulue para tintos.'),
    'El Malbec y sus cortes': (['83685929', '36786209', '361306166'],
        'El Malbec de tres maneras: solo (Trapiche Medalla), mano a mano con el Cabernet Sauvignon (DV Catena Cabernet-Malbec) y como base de un gran corte de cinco uvas (Salentein Numina Gran Corte).'),
    'Malbec de altura': (['83685802', '197031623'],
        'Un viñedo o tres parajes: DV Catena Adrianna, de un solo viñedo en Gualtallary, y Luca Malbec, de Altamira, La Consulta y Gualtallary.'),
    'Malbec en tres regiones': (['36786210', '197031870', '197031873', '97647763', '83685859'],
        "Una línea, tres regiones: DV Catena Malbec-Malbec, de Mendoza, y los L'Esploratore de Cafayate (Salta) y del Famatina (La Rioja), con dos chocolates La Goulue."),
    'Los tres Catena': (['36786167', '197031623', '36786160'],
        'La familia Catena en tres vinos: Angélica Zapata, la línea dedicada a la madre de Nicolás Catena; Luca, el proyecto de su hija Laura, y Alma Negra, la bodega de su hijo Ernesto.'),
    'Burdeos en los Andes': (['36786166', '37148473', '361305618', '36786167', '83685859', '97647763'],
        'Las cuatro uvas de Burdeos en la línea Angélica Zapata: Cabernet Sauvignon, Cabernet Franc, Merlot y Malbec, con dos chocolates La Goulue.'),
    'Íconos de Catena Zapata': (['106338049', '52861485', '361305597'],
        'Tres íconos de Catena Zapata: Nicolás Catena Zapata, el vino ícono de la bodega; Malbec Argentino, homenaje a la historia del Malbec, y Birth of Cabernet.'),
    'Brindis para dos': (['37148405', '361305688'],
        'Para brindar de a dos: Salentein Extra Brut, del Valle de Uco, y dos copas flauta.'),
    'Dúo Cruzat': (['102802730', '102802734'],
        'Dos espumantes de Cruzat, la bodega de Luján de Cuyo dedicada solo al método tradicional: Premier Extra Brut y Premier Rosé.'),
    'Blanco y rosado de alta gama': (['361305605', '37148360'],
        'Dos espumantes de alta gama: DV Catena Nature, con 30 meses sobre lías, y Baron B Brut Rosé, de Pinot Noir, Chardonnay y Malbec.'),
    'Burbujas y chocolate': (['83685898', '114440659', '37148356', '97647765', '95233606', '83685863', '83685865'],
        'Tres casas de burbujas: Alyda van Salentein Brut Nature, Cruzat Cuvée Nature y Alma Negra Blanc de Blancs, con cuatro chocolates La Goulue.'),
    'Rutini': (['37148403', '36786300'],
        'Rutini en dos estilos, los dos del Valle de Uco: el Extra Brut de Chardonnay y Pinot Noir, y el Malbec.'),
    'Angélica Zapata a la mesa': (['37148325', '36786167', '197073956', '199428027'],
        'Para la mesa: Angélica Zapata Chardonnay para la entrada y Malbec para el plato principal, con aceite de oliva DV Catena y aceto balsámico Millán.'),
    'Para todos los gustos': (['361305900', '114440659', '36786160', '34993557', '83685859', '97647763'],
        'De la previa a la sobremesa: Vermouth Juana Rosso, Cruzat Cuvée Nature, Alma Negra Tinto y Johnnie Walker Black Label, con dos chocolates La Goulue.'),
    'Holanda en tres estilos': (['388490988', '388491156', '388490985', '58651581'],
        "Tres estilos de los Países Bajos: IJwit e IPA de Brouwerij 't IJ, de Ámsterdam, y La Trappe Blond, trapense de la abadía de Koningshoeven, con papas."),
    'Tres trapenses': (['388491156', '388491163', '388491165', '35689638'],
        'Las trapenses de la abadía de Koningshoeven, en los Países Bajos: La Trappe Blond, Dubbel y Quadrupel, con papas.'),
    'Belgas fuertes': (['388491061', '361305934', '388491074', '35689752'],
        'Tres belgas fuertes: Gulden Draak Blonde y Red, de Van Steenberge, y Delirium Tremens al medio, con papas.'),
    'Ocho estilos de cerveza': (['361306134', '361306133', '361305683', '388490991', '361305765', '361305937', '361305934', '361305922', '202160478'],
        'Ocho estilos para catar, de la lager más liviana a la ahumada: Asahi, Peroni, Trooper, Chimay Tripel, Kaiserdom IPA, Delirium Argentum, Delirium Tremens y Schlenkerla Märzen, con pretzels.'),
    'Whisky irlandés': (['37148068', '197073699'],
        'Jameson, el whiskey irlandés de triple destilación, con dos vasos de whisky para servirlo.'),
    'Whisky': (['34993557', '197073699'],
        'Johnnie Walker Black Label 12 años con dos vasos de whisky.'),
    'Single malt escocés': (['83685993', '361306057'],
        'The Glenlivet 12 años, single malt de Speyside, con dos vasos The Glenlivet.'),
    'Aperitivo italiano': (['37148149', '37148150', '37148155'],
        'Tres aperitivos italianos para la previa: Aperol, Campari y Cynar.'),
    'La hora del vermut': (['37148470', '361305900', '197073793'],
        'Tres vermuts rosso argentinos para la hora del vermut: Lunfa, Juana Rosso y Desconfiado, de Bodega Séptima.'),
    'Cervezas sin alcohol': (['361305667', '388490995', '211470034', '198877758'],
        'Tres cervezas sin alcohol: Estrella Galicia 0,0 Tostada, Corona Cero y Clausthaler, con pretzels.'),
    'Brindis sin alcohol': (['361306244', '361305654', '361306139', '211470034', '197073798', '198877758'],
        'Para brindar sin alcohol: Codorníu Zero, sidra sin alcohol, Peroni 0,0 y Clausthaler, con un chocolate La Goulue de dulce de leche y pretzels.'),
}
CAJAS = {'Caja con manijas': ('Caja EDB con manijas', '12 x 22 x 32 cm'),
         'Caja de 3 divisiones': ('Caja EDB con 3 divisiones', '10 x 30 x 34 cm'),
         'Maletín': ('Caja EDB Maletín', '11 x 30 x 50 cm')}

filas = list(csv.DictReader(open('/home/claude/zip_boxes/fotos/Contenido de las boxes.csv', encoding='utf-8-sig'), delimiter=';'))
arch = {r[0]: r[2] for r in csv.reader(open('/home/claude/edb-fotos/cajas_regalo/carga/png/archivos.csv', encoding='utf-8'), delimiter=';')}
COMMIT = '48b7fd5f748f871e8894e7f78a0cac5b061b8a64'
out = []
for r in filas:
    if not r['Estado'].startswith('Lista'):
        continue
    nombre = r['Box']
    cant = {m.group(1): int(m.group(2)) for m in re.finditer(r'(\d+) x(\d+)', r['IDs Tiendanube (id x cantidad)'])}
    orden, idea = B[nombre]
    caja_id = [i for i in cant if i in ('361305649', '361305650', '361305653')]
    assert len(caja_id) == 1, nombre
    assert sorted(orden) == sorted(i for i in cant if i not in caja_id), (nombre, orden, cant)
    lineas = []
    for i in orden:
        sing, plur, tam, ori = P[i]
        q = cant[i]
        txt = f'{q} {plur if q > 1 and plur else sing}'
        if tam:
            txt += f', {tam}'
        txt += '.'
        if ori:
            txt += f' {ori}.'
        lineas.append(txt)
    caja_nombre, medidas = CAJAS[r['Caja']]
    desc = (f'<p>{html.escape(idea, quote=False)}</p>'
            f'<p><strong>PRODUCTOS INCLUIDOS</strong><br>' + '<br>'.join(html.escape(l, quote=False) for l in lineas) + '</p>'
            f'<p><strong>LA CAJA</strong><br>{caja_nombre}. Medidas: {medidas}.</p>')
    out.append({'n': r['N°'], 'nombre': 'Box ' + nombre, 'caja': caja_nombre, 'componentes': cant,
                'foto': f'https://raw.githubusercontent.com/sanlopez-spec/edb-fotos/{COMMIT}/cajas_regalo/carga/png/{arch[nombre]}',
                'alt': 'Box ' + nombre + ', ' + caja_nombre, 'descripcion': desc, 'precio_csv': r['Precio con la caja']})
json.dump(out, open('/home/claude/tema/boxes_carga.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out))
print(out[0]['nombre']); print(out[0]['descripcion'])
print(out[21]['nombre']); print(out[21]['descripcion'])
