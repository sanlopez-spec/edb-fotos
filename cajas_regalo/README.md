# Cajas de regalo EDB (proyecto "Cajas de regalos")

Fotos de las cajas armadas como productos para la categoría Regalos. Fondo blanco, 1280x1280.
`fotos/` tiene las boxes del lineup actual (31, ronda 15, 18/12) y la de Bélgica en siete estilos como registro. El detalle de cada ronda está más abajo.

## Reglas de armado (Santiago, 15/12/2026)
- **Margen:** Baron B, Chandon, Rutini, Trumpeter y Portillo le dejan poco margen. Van en una o dos boxes nada más (hoy: Box Rutini, Spritz y Grandes burbujas, que lleva el Baron B Heritage porque lo pidió Santiago). Las demás se arman con Cruzat, Salentein (Numina, Primus, espumantes), Catena Zapata, Laura Catena (Luca) y Ernesto Catena (Alma Negra), siempre que el stock alcance.
- Los productos NO tapan el diseño de la caja (dibujo, logo ni textos). `fuera4.py` lo controla solo: `px_sobre_diseno` tiene que dar 0.
  - Maletín: las botellas van a los costados, sobre las franjas lisas, y los productos chicos en grupo arriba de la caja, en las puntas.
  - Caja con manijas y caja de 3 divisiones: el diseño ocupa toda la cara, así que los productos van al lado de la caja.
- Nada suelto arriba de la caja: un producto chico solo va abajo, al lado del vino.
- Stock: cada producto con al menos 5 unidades. Lo que va de a 2 (copas, tónicas, vasos), al menos 8.
- Capacidad:
  - caja de 3 divisiones: hasta 3 botellas + chocolates;
  - caja con manijas: hasta 2 botellas, o botella + copa o vasos. El copón Bulldog no entra en la caja con manijas.
- **Maletín solo cuando hace falta** (16/12, 18:09): 3 botellas con chocolates van en la caja de 3 divisiones. El maletín es para 4 botellas, o para 3 con copas, vasos o bolsas de snacks.
- **Cócteles:** cada ingrediente tiene que ser el que corresponde al cóctel. En el Negroni va un vermut rosso para coctelería, no uno para tomar solo como el La Copa.
- **Licores:** nada de kits de cóctel de dos botellas sueltas (salieron Espresso Martini, Margarita y Sobremesa irlandesa). Las boxes de licores se arman con el criterio de las que ya vende EDB.

> **Ronda 10 (15/12, 21 h): todo abajo.** Santiago pidió:
> - que ningún producto quede arriba de la caja ("los chocolates colgados arriba de las cajas no quedan muy bien");
> - pensar las combinaciones como un sommelier de vinos, de cervezas y de espirituosas.
>
> Todos los productos van ahora parados en el piso, a los costados de la caja. Se arman con `herramientas/scripts/lados.py`, que acomoda los productos de adentro hacia afuera:
> - las bolsas van un poco detrás de la botella de afuera (`z: -1`) sin taparles el texto;
> - cada chocolate va al lado del vino o del destilado con el que marida.
>
> Cambios de contenido:
> - **Aperitivo italiano** pasó de la caja de 3 divisiones al maletín. Lleva papas con sal para el Aperol y el Campari, y la tableta N°2 para el Cynar, que es amaro: el aperitivo se acompaña con salado.
> - **De la previa a la sobremesa:** 2 chocolates. El Cab. Sauv. va con el Alma Negra y la N°2 con el Jameson. Se sacaron los 2 de Dulce de Leche, que no van con un Nature seco.
> - **Whisky escocés en tres estilos:** la N°2 (pimienta) va con el JW Double Black, que es ahumado y especiado, y el Dulce de Leche con el Monkey Shoulder, de vainilla y malta.
> - **Brindis sin alcohol:**
>   - el Dulce de Leche va con el Codorníu Zero, que la bodega sugiere con postres;
>   - el pretzel va con las cervezas 0,0, como sugiere la ficha de Clausthaler;
>   - salieron la tónica, el ginger ale y la N°2.
> - **Ocho estilos de cerveza:** las 8 en fila, en orden de cata: de la lager más liviana a la ahumada.

## fotos/ (lineup de la ronda 8, 15/12)
Reglas que pidió Santiago:
- En cada box, vinos de la misma gama de precio. Nunca dos gamas de una misma bodega: no va DV Catena con Angélica Zapata.
- Casi todas las boxes mezclan bodegas alrededor de una idea: una cepa, un paraje, un estilo o una comida. Una sola bodega va solo cuando la idea es la línea.
- Cada chocolate o snack va con el vino que acompaña: sal con burbujas, dulce con dulce, cacao y pimienta con tintos.
- El gin va solo en el maletín. Las otras cajas de gin las pasa Santiago aparte.

Los precios son los de la tienda al 15/12.

Maletín:
- box-tres-casas-de-burbujas.jpg ($26.000–30.000):
  - Alyda van Salentein Brut Nature (70% Pinot Noir, San Pablo).
  - Cruzat Cuvée Nature (60% Pinot Noir, Tupungato).
  - Alma Negra Blanc de Blancs (100% Chardonnay).
  - Arriba: Chips Sea Salt y Pretzel.
- box-grandes-blancos-de-uco.jpg ($42.500–45.000): tres maneras de hacer un gran blanco.
  - Primus Chardonnay, con barrica.
  - Alma Negra Orange, con hollejos.
  - Cruzat Finca La Dama, con burbuja (100% Chardonnay).
  - Arriba: Chips Sea Salt y Chips Jalapeño, que van con el naranjo.
- box-una-cena-tres-bodegas.jpg ($24.000–27.500):
  - Aperitivo: Alyda van Salentein, con Chips Sea Salt.
  - Principal: DV Catena Malbec-Malbec.
  - Postre: Cruzat Ice, con chocolate Dulce de Leche y Pochoclo Caramel.
- box-alta-gama-mas-alla-del-malbec.jpg ($75.000–85.000):
  - Cruzat Millésime.
  - Salentein Primus Merlot.
  - Nicola Catena Parcela Bonarda, de un viñedo de más de 80 años.
  - Arriba: destapador Schön y chocolate Cab. Sauv.
  - La foto del Millésime trae el estuche pegado. Se separó la botella espejando su borde izquierdo (`work/prod/102802726b.png`).
- box-iconos-de-catena-zapata.jpg ($97.500–110.000):
  - Malbec Argentino, Nicolás Catena Zapata y Birth of Cabernet.
  - Arriba: destapador Schön y chocolate Cab. Sauv.
- box-negroni.jpg: Gordon's, Campari y Punt e Mes. Arriba, 2 Vasos Whisky Mareado.
- box-gin-tonic.jpg: Bulldog, 2 copones Bulldog, 2 Britvic Tónica y 2 Britvic Ginger Ale. Sin cambios.

Caja de 3 divisiones (con 2 chocolates):
- box-del-varietal-al-gran-corte-caja-3-divisiones.jpg ($19.900–22.000):
  - Numina Cabernet Franc (una uva), con la Tableta N°2 al lado.
  - DV Catena Cabernet-Malbec (dos uvas).
  - Numina Gran Corte (cinco uvas), con el chocolate Cab. Sauv. al lado.
- box-los-tres-catena-caja-3-divisiones.jpg ($33.000–40.000):
  - Angélica Zapata Malbec, la línea dedicada a la madre de Nicolás.
  - Luca Malbec, de su hija Laura.
  - Alma Negra Tinto, de su hijo Ernesto.
- box-de-seco-a-dulce-caja-3-divisiones.jpg ($16.000–16.500):
  - Salentein Brut Nature.
  - Animal Extra Brut, orgánico, de Ernesto Catena.
  - Salentein Doux, con 2 chocolates Dulce de Leche al lado.
- box-malbec-en-tres-provincias-caja-3-divisiones.jpg ($27.500–28.000): de una sola bodega, a propósito.
  - L'Esploratore Cafayate (Salta) y L'Esploratore La Rioja.
  - DV Catena Malbec-Malbec (Mendoza).
- box-burdeos-en-los-andes-caja-3-divisiones.jpg ($36.500–37.000): una sola línea.
  - Angélica Zapata Cabernet Franc, Merlot y Cabernet Sauvignon.

Caja con manijas:
- box-chardonnay-de-gualtallary-caja-manijas.jpg ($35.000–36.500): Angélica Zapata (viñedo Adrianna, enólogo Alejandro Vigil) y Luca (G Lot, enólogo Luis Reginato).
- box-malbec-de-altura-caja-manijas.jpg ($40.000): DV Catena Adrianna, de un solo viñedo, y Luca Malbec, que mezcla Altamira, La Consulta y Gualtallary.
- box-blanco-y-rosado-de-alta-gama-caja-manijas.jpg ($40.000–42.500): DV Catena Espumante Nature y Cruzat Finca Las Peñas, el primer espumante de Malbec de Cruzat.
- box-rutini-caja-manijas.jpg: Rutini Extra Brut y Malbec. Es una de las dos boxes de marcas de bajo margen.
- box-spritz.jpg: Aperol y Chandon Extra Brut. Es la otra box de bajo margen. Sin cambios.
- box-whisky.jpg: Johnnie Walker Black y 2 Vasos Whisky Mareado. Sin cambios.

Pendiente: Fernet, porque falta una foto de los vasos reales.

### Ronda 9 (15/12, noche): cervezas, sin alcohol, aperitivos y whisky
Santiago pidió:
- un maletín de cervezas importadas (entran 6 u 8);
- una box sin alcohol;
- más aperitivos y whiskys;
- un maletín con whisky, aperitivo, vino, espumante y 2 a 4 chocolates.

Las cervezas Schöfferhofer, DAB y Clausthaler de botella no se usaron: sus fotos de la tienda tienen la heladera de fondo.

- box-ocho-estilos-de-cerveza.jpg (maletín, 8 cervezas):
  - Abajo a la izquierda, lagers: Asahi Super Dry (Japón) y Peroni Nastro Azzurro (Italia).
  - Arriba a la izquierda, latas: Trooper, la lager británica de Iron Maiden, y Reeper B. Weissbier (Hamburgo).
  - Arriba a la derecha, IPAs: Kaiserdom IPA (Bamberg) y Delirium Argentum, Amber IPA belga.
  - Abajo a la derecha: Delirium Tremens (Belgian Strong Blond) y Aecht Schlenkerla Märzen, la ahumada de Bamberg.
- box-brindis-sin-alcohol.jpg (maletín):
  - Codorníu Zero, espumante 0,0%.
  - Sidra sin alcohol.
  - Peroni 0,0 y Clausthaler lata (la sin alcohol pionera alemana, de 1979).
  - Arriba: Britvic Tónica y Britvic Ginger Ale para armar tragos, y chocolates Dulce de Leche y N°2.
  - En esta box no van las barras La Goulue de vino (Cab. Sauv., Malbec), porque llevan reducción de vino.
- box-de-la-previa-a-la-sobremesa.jpg (maletín):
  - Previa: Vermouth La Fuerza (a base de Malbec, Mendoza).
  - Brindis: Cruzat Cuvée Nature.
  - Mesa: Alma Negra Tinto.
  - Sobremesa: Jameson.
  - Arriba, 4 chocolates: Cab. Sauv., N°2 y 2 de Dulce de Leche.
- box-whisky-escoces-en-tres-estilos.jpg (maletín, $80.000–94.000):
  - Las tres categorías del whisky escocés: JW Double Black (blended Scotch), Monkey Shoulder (blended malt) y Glenlivet Founder's Reserve (single malt de Speyside).
  - Arriba: 2 Vasos Whisky Mareado y chocolates N°2 y Cab. Sauv.
  - La foto del Glenlivet trae el estuche pegado. La botella se separó espejando su borde derecho.
- box-la-hora-del-vermut.jpg (maletín, $16.500–17.500):
  - Tres vermuts argentinos de autor: Lunfa (Buenos Aires), Primmo (La Cumbre, Córdoba) y Desconfiado (Mendoza).
  - Arriba, papas, como en el bodegón: Chips Sea Salt y Chips Salt & Vinegar.
- box-aperitivo-italiano.jpg (ahora en maletín) ($12.000–14.200):
  - Aperol para el Spritz, Campari para el Negroni y Cynar con pomelo.
  - Chocolates N°2 y Cab. Sauv.
- box-bourbon-o-scotch-caja-manijas.jpg ($65.000): Buffalo Trace (Kentucky straight bourbon) contra Old Parr 12 años (blended Scotch).

## Ronda 11 (15/12, 23:30): low cost, cervezas, otras bebidas y cajas tapadas
Santiago pidió:
- boxes low cost con La Flor, La Zulema, The Pledge, Sophenia Estate (el Cabernet), Luigi Bosca Brut Nature, Luigi Bosca Malbec y Finca La Anita;
- más boxes de cervezas, artesanales y otras bebidas, pensando en todo lo que se vende;
- tapar alguna caja cada tanto, porque la foto de la caja se repite en todas.

En 6 de las 10 boxes nuevas hay productos parados delante de la caja (`"tapar": true` en el spec, sin control de diseño). El logo EDB queda siempre a la vista.

Suma de los productos a precio de tienda del 15/12 (sin la caja):
- box-malbec-de-todos-los-dias-caja-manijas.jpg ($22.500, low cost): La Zulema Malbec y La Flor Malbec, las dos de Pulenta Estate (Alto Agrelo). Las pidió juntas Santiago.
- box-dos-clasicos-de-lujan-de-cuyo-caja-manijas.jpg ($39.000, low cost): Finca La Anita Malbec (Agrelo, 1992) y Luigi Bosca Malbec (familia Arizu, desde 1901).
- box-siete-artesanales-argentinas.jpg (maletín, $47.200, tapada): de la más liviana a la más lupulada. Beagle Golden Ale y Red Ale (Ushuaia), adelante 4 latas: Darwin Galapa Hops APA, Jabalina AAA, Temple Wolf IPA y Jabalina American IPA, y a la derecha Beagle IPA y Pretzel.
- box-una-roja-para-compartir-caja-manijas.jpg ($13.900, tapada): Beagle Red Ale 1 L y 2 Vasos Pinta Liso adelante.
- box-alemania-en-tres-estilos-caja-3-divisiones.jpg ($21.500, tapada): Warsteiner (pilsener), Reeper B. (weissbier) y Kaiserdom Smoked (rauchbier de Bamberg), con Pretzel.
- box-sobremesa-italiana-caja-3-divisiones.jpg ($164.500, tapada): Disaronno (amaretto), Frangelico (avellana) y Vecchio Amaro del Capo (amaro de Calabria).
- box-cremas-de-tres-paises-caja-3-divisiones.jpg ($125.500): Baileys (Irlanda), Amarula (Sudáfrica) y Tambo, licor de dulce de leche (Argentina).
- box-ron-de-cuba-y-venezuela-caja-manijas.jpg ($94.500): Havana Club 7 Años y Santa Teresa Gran Reserva.
- box-tequila-y-calaveras-caja-manijas.jpg ($89.000, tapada): Tequila Herradura Reposado y 2 Chupitos Calavera adelante.
- box-sidras-para-el-brindis-caja-3-divisiones.jpg ($21.600, low cost, tapada): Sidra 1888 y, adelante, sidras 500 de pera y rosada (Patagonia).

Pendientes de foto (no hay foto en el repo ni en la tienda):
- Malbec y Cabernet (caja manijas): Luigi Bosca Malbec y Finca Sophenia Estate Cab. Sauv. Falta la foto del Sophenia.
- Burbujas y Malbec (caja manijas): Luigi Bosca Brut Nature y The Pledge Malbec. Faltan las dos fotos, y la publicación del Brut Nature no está vinculada a Dux (no tiene stock cargado).

Fotos descartadas:
- Guten Bier Light Lager 1 L: tiene marca de agua.
- Sidra Las Perdices de pera: la foto está borrosa.
- Limoncello Strega: la foto es la del Liquore Strega.
- Tía María Cream: la foto es la de la Tía María común.
- Juguetes Perdidos Red Session IPA: la foto parece un render.

Arreglos:
- Se rellenó el borde de la lata Reeper B y se rehízo box-ocho-estilos-de-cerveza.jpg.
- Las latas nuevas se recortan con `scripts/fix_lata.py`, que rellena las mordidas del borde de arriba y saca el reflejo claro de abajo.
- A La Flor se le borró la añada de la etiqueta.

## Ronda 11b (16/12)
Pedidos de Santiago:
- 16/12, 01:04: "las botellas de Beagle de 1 L no son buena opción para las box, 3 son demasiado pesadas", y las boxes de licores le parecieron "muy flojas, poco pensadas".
- 16/12, 11:25: cambiar la Wolf IPA y la Guten Bier por cervezas de Minga o Manush.

Salen de fotos/:
- box-siete-artesanales-argentinas.jpg y box-una-roja-para-compartir-caja-manijas.jpg (tenían Beagle de 1 L);
- box-sobremesa-italiana-caja-3-divisiones.jpg y box-cremas-de-tres-paises-caja-3-divisiones.jpg (se rehacen, mirando las boxes que EDB publica en Instagram).

Entran:
- box-tres-artesanales-argentinas-caja-3-divisiones.jpg ($20.600, tapada): Minga Brewmaster Festbier, Darwin Galapa Hops APA y Temple Wolf IPA, con Pretzel. La Wolf queda hasta tener una foto con fondo blanco de Manush IPA: las de la tienda tienen la heladera atrás.
- box-ambar-e-ipa-en-pinta-caja-manijas.jpg ($18.200, tapada): Jabalina AAA "Piernas de Ases" y Jabalina American IPA, con 2 Vasos Pinta Liso adelante.
- box-malbec-y-cabernet-caja-manijas.jpg ($38.000, low cost): Luigi Bosca Malbec y Finca Sophenia Estate Reserva Cabernet Sauvignon (Gualtallary).
- box-belgica-en-siete-estilos.jpg (maletín, $68.300, tapada): de izquierda a derecha, Vedett Extra White (blanca de trigo), Saison Dupont Dry Hop (lata), La Chouffe, Duvel, Chimay Tripel (trapense), Monk's Café Flemish Sour Ale y Piraat 10,5%.

Fotos nuevas que se usaron: `zip7/` (lote nuevo con fotos de productos de Dux), incluidas Minga Festbier, Sophenia Estate Cab. Sauv., The Pledge y las belgas. A La Chouffe y a la Piraat se les sacó el reflejo claro de la base.

Sigue pendiente "Burbujas y Malbec" (Luigi Bosca Brut Nature + The Pledge): falta la foto del Brut Nature.

## Ronda 11c (16/12, 11:36)
Pedidos de Santiago:
- "la Wolf te dije que no, no tenemos mucho stock de esa";
- los vasos van al costado de la caja, porque adelante no se notan;
- al maletín de cervezas importadas, sumarle pretzel y papas.

Cambios:
- **box-tres-artesanales-argentinas-caja-3-divisiones.jpg** ($23.100): sale la Wolf y entra la Jabalina West Coast Pilsener. Quedan Minga Brewmaster Festbier, Jabalina West Coast Pilsener y Darwin Galapa Hops APA, con Pretzel. Si llega una foto con fondo blanco de Manush, se puede sumar.
- **box-ambar-e-ipa-en-pinta-caja-manijas.jpg** y **box-tequila-y-calaveras-caja-manijas.jpg**: los vasos pinta y los chupitos pasan al costado de la caja.
- **box-ocho-estilos-de-cerveza.jpg** ($74.300): Pretzel y Chips Salt & Vinegar delante de la caja, entre las cervezas.
- **box-belgica-en-siete-estilos.jpg** ($77.300): Pretzel a la izquierda y Chips Honey Mustard a la derecha, un poco detrás de las botellas de las puntas. También es un maletín de importadas.
- Regla: los vasos, copas y chupitos van al costado de la caja, nunca delante.

## Ronda 11d (16/12, 11:43)
- **box-belgica-en-siete-estilos.jpg:** Santiago dijo "esta me gusta mucho", pero pidió que la lata, la única chica, quede en el medio. Orden nuevo: Vedett, La Chouffe, Duvel, Saison Dupont (lata, al centro), Chimay Tripel, Monk's Café y Piraat.
- **box-tres-trapenses-caja-3-divisiones.jpg** ($31.000): pidió una box del estilo de Tres artesanales (bolsa al costado y tres cervezas delante de la caja), con importadas que no se hayan usado. Lleva La Trappe Blond, Dubbel y Quadrupel (la abadía trapense de Koningshoeven, Holanda), con Chips Honey Mustard. Se probó la bolsa Teriyaki BBQ, pero la foto es borrosa.

## Ronda 11e (16/12, 11:48)
Santiago: "lindas lindas, hace mas convinaciones, 3 box mas importadas y 3 artesanales". Todas van en la caja de 3 divisiones, como Tres artesanales y Tres trapenses. Las bolsas van de un lado o del otro para que no se repitan las fotos.
- **box-belgas-fuertes-caja-3-divisiones.jpg** ($39.500): Gulden Draak Blonde y Gulden Draak Red (Van Steenberge, 8%), con Delirium Tremens (Huyghe, 8,5%) al medio. Lleva Chips Natural Sea Salt.
- **box-holanda-en-tres-estilos-caja-3-divisiones.jpg** ($29.100): Brouwerij 't IJ IJwit (witbier), La Trappe Blond (trapense) y Brouwerij 't IJ IPA. Lleva Chips Salt & Vinegar.
- **box-para-el-calor-caja-3-divisiones.jpg** ($19.400): Bavaria Premium, DAB Radler Lemon y Berliner Pilsner, las tres en lata de 500. Lleva Chips Jalapeño Lime.
- **box-jabalina-en-tres-estilos-caja-3-divisiones.jpg** ($21.100): Jabalina AAA Piernas de Ases, American IPA y West Coast Pilsner. Lleva Chips Honey Mustard.
- **Artesanales:** las que tienen stock (Darwin, Manush, Minga Amber y Máquina, Prinston) solo tienen en la tienda fotos de celular delante de la heladera. Las que tienen buena foto están sin stock o ya se usaron. Por eso hay una sola artesanal nueva. Faltan fotos con fondo blanco para armar las otras dos:
  - Maltosas: Minga Amber Lager, Darwin No Record Irish Red y Prinston Scottish William Wallace.
  - IPA en tres escuelas: Darwin Atlas English IPA, Manush IPA y Darwin Cuasi NEIPA.
- Recortes: `scripts/limpiar.py` agrega `rowfill`, que tapa huecos de alfa fila por fila (en la Gulden Draak Blonde había una raya vertical transparente), y `light_base`, que saca el reflejo del piso en las 't IJ. `scripts/hoja.py` arma la hoja del lineup.

## Ronda 11f (16/12, 12:03)
Santiago: "me gusta, pero por qué con artesanales solo hiciste 1, te pedí tres, y hacé una con industriales".
- **box-maltosas-argentinas-caja-3-divisiones.jpg** ($19.100): Minga Amber Lager, Darwin No Record (Irish Red) y Prinston William Wallace (Scottish), de la más liviana a la más maltosa. Lleva Pretzel.
- **box-ipa-en-tres-escuelas-caja-3-divisiones.jpg** ($22.400): Darwin Atlas (English IPA), Manush IPA (con lúpulos Nugget y Cascade) y Darwin Cuasi (New England IPA). Lleva Chips Jalapeño Lime.
- **box-stella-artois-en-tres-versiones-caja-3-divisiones.jpg** ($13.900): Stella Artois Pure Gold, Stella Artois y Stella Artois Noire, en lata de 473. Lleva Chips Natural Sea Salt. Las fotos de Corona (con lima en el pico) y de Heineken lata (el nombre queda cortado) no sirven.
- **Ojo:** las 6 latas artesanales salen de la foto de la tienda, que es de celular delante de la heladera. Se recortaron con rembg (`isnet-general-use`) y se ven más cálidas y un poco más blandas que el resto. Los recortes están en `herramientas/recortes_heladera/`. Si Santiago manda fotos con fondo blanco, se reemplazan y se vuelven a armar las dos boxes.

## Ronda 12 (16/12, 14:18)
Cambios que pidió Santiago y 8 boxes nuevas. Precio = suma de los productos en la tienda el 16/12, sin la caja.

Cambios:
- **box-burbujas-y-chocolate.jpg** ($98.100, antes Tres casas de burbujas): Alyda, Cruzat Cuvée Nature y Alma Negra Blanc de Blancs. Salen los snacks y entran, a las puntas, los chocolates rellenos La Goulue Champagne y Dulce de Leche.
- **box-una-cena-tres-bodegas.jpg** ($98.500): salen los snacks y el chocolate, y entra el par de Copas de Vino Rona Solo 450 ml, al costado.
- **box-para-todos-los-gustos.jpg** ($184.600, antes De la previa a la sobremesa): Vincenzo Rosso en lugar de La Fuerza (el Yzaguirre tiene 1 a 3) y Johnnie Walker Black Label en lugar de Jameson. La sidra no se sumó porque el maletín ya lleva 4 botellas.
- **box-whisky-escoces-en-tres-estilos.jpg** ($288.600): Chivas Regal Extra 13 (blend), Monkey Shoulder (blended malt) y Glenlivet 12 (single malt), los tres de Speyside. La N°2 y el Dulce de Leche van a las puntas.
- **box-negroni.jpg** ($102.000): Bulldog en lugar de Gordon's y Vermouth La Copa Rojo (González Byass) en lugar de Punt e Mes. El Carpano Antica tiene 4.
- **box-iconos-de-catena-zapata.jpg** ($323.800) y **box-alta-gama-mas-alla-del-malbec.jpg** ($248.300): sale el destapador Schön. Santiago pidió uno clásico, pero ninguno llega a 5 unidades (Schön Double Lever 0, Wing 2, Sin Fin 1, Automático 2).
- **box-grandes-blancos-de-uco.jpg** ($135.000): DV Catena Espumante Nature (Tupungato, stock 21) en lugar de Cruzat Finca La Dama (4).
- **box-dos-clasicos-de-lujan-de-cuyo-caja-manijas.jpg** ($42.000): Don Nicanor Malbec (Nieto Senetiner) en lugar de Finca La Anita.
- Nombres nuevos: Malbec en tres provincias pasa a **Malbec en tres regiones**, y De seco a dulce, a **Burbujas del aperitivo al postre**.
- Salen Sidras para el brindis, Tequila y calaveras y Ron de Cuba y Venezuela.

Nuevas:
- **box-grandes-burbujas.jpg** ($469.600): Cruzat Millésime, Baron B Heritage y Veuve Clicquot, con chocolates Dulce de Leche y Champagne y 2 Copas Flauta Rona Gala. La Copa Swan que pidió Santiago tiene 2.
- **box-tres-espumantes-para-el-brindis-caja-3-divisiones.jpg** ($65.500): Salentein Brut Rosé, Cruzat Premier Extra Brut y Anna de Codorníu Blanc de Blancs (cava).
- **box-cervezas-sin-alcohol-caja-3-divisiones.jpg** ($16.100, tapada): Estrella Galicia 0,0 Tostada (lata), Corona Cero (porrón, al medio) y Darwin Irreal Nueva York Pilsen (lata), con Pretzel.
- **box-espresso-martini-caja-manijas.jpg** ($56.000): Absolut Blue y Borghetti.
- **box-margarita-caja-manijas.jpg** ($135.500): José Cuervo Especial Silver y Cointreau.
- **box-sobremesa-irlandesa-caja-manijas.jpg** ($78.000): Jameson y Baileys.
- **box-frescos-para-el-verano-caja-manijas.jpg** ($29.500): Animal Chardonnay y Salentein Reserva Rosé. No se llama "blanco y rosado" para no confundirla con la de espumantes.
- **box-brindis-para-dos-caja-manijas.jpg** ($38.500): Salentein Extra Brut y 2 Copas Flauta Rona Gala.

Recortes (en `herramientas/recortes_r12/`):
- `scripts/espejo.py` separa una botella de su estuche: copia el borde limpio de la silueta del otro lado del eje. Se usó en Don Nicanor, Glenlivet 12 y Chivas Extra.
- `limpiar.py base_clip` saca la sombra del piso (Salentein Reserva Rosé).
- Las Copas Flauta, el par de Rona Solo y la Anna de Codorníu (botella blanca) se recortaron con rembg.
- El Heritage se recortó sin su estuche.

## Ronda 12b (16/12, 18:08)
Correcciones de Santiago:
- **box-negroni.jpg** ($101.500): sale el La Copa ("ese vermú se bebe solo") y entra el Vermouth Vincenzo Rosso, de Catena Zapata, hecho con la receta italiana de Vincenzo Catena. Su ficha lo sugiere para Negroni.
- Pasan del maletín a la caja de 3 divisiones, con dos chocolates cada una ("si solo vas a agregar 3 vinos y un chocolate usá la caja de tres"):
  - **box-iconos-de-catena-zapata-caja-3-divisiones.jpg** ($330.100): la N°2 va al lado del Malbec Argentino y el Cab. Sauv. al lado del Birth of Cabernet;
  - **box-alta-gama-mas-alla-del-malbec-caja-3-divisiones.jpg** ($254.600): el chocolate Champagne va al lado del Cruzat Millésime y el Cab. Sauv. al lado del Nicola Catena;
  - **box-burbujas-y-chocolate-caja-3-divisiones.jpg** ($98.100).
- Salen Espresso Martini, Margarita y Sobremesa irlandesa. Santiago no les vio sentido. Las boxes de licores se rehacen con su criterio.

## Ronda 12c (16/12, 18:20)
- **box-burbujas-y-chocolate.jpg** ($110.700) vuelve al maletín, porque los espumantes son botellas gordas y no entran en la caja de 3. Lleva 4 chocolates, 2 tabletas y 2 rellenos, sin el Champagne, como pidió Santiago. A la izquierda, N°4 Almendras y Malbec Rosé; a la derecha, Torrontés y N°3 Sal Marina. Va a entrar más stock de chocolate.
- **box-negroni.jpg** ($101.000) y **box-para-todos-los-gustos.jpg** ($184.100): la botella del Vincenzo se veía rara. Va el Vermouth Juana Rosso (stock 13), que su ficha sugiere para Negroni y Americano.
- El chocolate Champagne sale también de **Alta gama** (va el Torrontés) y de **Grandes burbujas** (va la N°3 Sal Marina).
- Recortes: las fotos de las tabletas N°3 y N°4 traen la caja y la barra en papel dorado; queda solo la caja, como en la N°2. Los rellenos Torrontés y Malbec Rosé salen de `sueltas/`.

## Ronda 13 (17/12): revisión de Santiago en la página de revisión
Santiago aprobó 25 boxes y rechazó 20. Las rechazadas salieron de `fotos/` y sus specs, de `herramientas/specs/`:
- Dos clásicos de Luján de Cuyo, Chardonnay de Gualtallary, Grandes blancos de Uco, Burbujas del aperitivo al postre, Tres espumantes para el brindis, Grandes burbujas, Una cena tres bodegas y Alta gama más allá del Malbec.
- Para el calor, Alemania en tres estilos, Ámbar e IPA en pinta, Maltosas argentinas, Jabalina en tres estilos, IPA en tres escuelas, Tres artesanales argentinas y Stella Artois en tres versiones.
- Bourbon o Scotch, Whisky escocés en tres estilos, Gin Tonic y Negroni.

Cambios que pidió en las aprobadas:
- **box-el-malbec-y-sus-cortes-caja-3-divisiones.jpg** ($63.500, antes Del varietal al gran corte): Trapiche Medalla Malbec en lugar del Numina Cabernet Franc, sin chocolates. Queda un Malbec solo, el DV Catena Cabernet-Malbec y el Numina Gran Corte (base Malbec con 4 uvas más).
- **box-burdeos-en-los-andes.jpg** ($162.100): pasa al maletín y suma el Angélica Zapata Malbec.
- **box-los-tres-catena-caja-3-divisiones.jpg** ($112.500) y **box-iconos-de-catena-zapata-caja-3-divisiones.jpg** ($317.500): sin chocolates.
- **box-brindis-para-dos-caja-manijas.jpg**: la foto del Salentein Extra Brut estaba cortada abajo. Va la de `zipv/`, con la botella entera.
- **box-blanco-y-rosado-de-alta-gama-caja-manijas.jpg** ($95.000): Baron B Brut Rosé en lugar del Cruzat Finca Las Peñas. La foto del DV Catena Nature tiene más nitidez y luz.
- **box-ocho-estilos-de-cerveza.jpg** ($76.800): sale la Reeper B, entra la Chimay Tripel y salen las papas. Quedan 8 cervezas y el Pretzel, que va detrás de la lata Kaiserdom.
- **box-spritz.jpg**: Freixenet en lugar del Chandon, con la foto del Freixenet Prosecco. El Freixenet que va todavía no está cargado en la tienda.
- **box-aperitivo-italiano-caja-3-divisiones.jpg** ($43.500) y **box-la-hora-del-vermut-caja-3-divisiones.jpg** ($72.000): pasan a la caja de 3, sin snacks. En el vermut, el Juana Rosso reemplaza al Primmo.
- **box-cervezas-sin-alcohol-caja-3-divisiones.jpg** ($17.100): Clausthaler lata en lugar de la Darwin.
- **Pretzel:** la foto del Pretzel Malteado de 150 g muestra palitos. En todas las boxes va la foto del paquete de 300 g de la misma marca, que muestra pretzels. Por eso se rehízo también **box-brindis-sin-alcohol.jpg**.
- **Pendientes, sin foto del producto:**
  - Bélgica en siete estilos: sacar los snacks y sumar la Delirium Argentum (la IPA de Delirium) y la Gulden Draak Classic;
  - Frescos para el verano: el Carmela Rosé en lugar del Salentein, y otro nombre. El Carmela tiene stock 0.

Recortes en `herramientas/recortes_r13/`. El Trapiche se recortó con rembg, porque la etiqueta blanca se mezclaba con el fondo.

**Ronda 13b (17/12, 11:55):** Santiago aprobó en el chat las otras 9 y pidió dos cambios:
- **box-ocho-estilos-de-cerveza.jpg** ($80.300): reordenada para que no quede un hueco en el medio. Trooper, Chimay Tripel y Kaiserdom IPA van al centro, delante de la caja. Los Pretzel de 300 g (202160478, stock 4) van a la izquierda, detrás de la Asahi. A los costados quedan Peroni y Asahi, y Delirium Argentum, Delirium Tremens y Schlenkerla.
- **box-spritz.jpg**: el recorte del Freixenet tenía la base comida, porque el vidrio claro se tomaba como fondo. Se recortó con rembg y se rellenaron las filas de la silueta.

**Ronda 13c (17/12, 12:07):** "puede estar más armoniosa la caja, está rara en tamaños".
- **box-ocho-estilos-de-cerveza.jpg** ($80.300): todas en una sola fila delante de la caja, a la misma altura de piso y escala, como Bélgica. De izquierda a derecha: Pretzel de 300 g (un poco detrás de la Asahi), Asahi, Peroni, Trooper, Chimay Tripel, Kaiserdom IPA, Delirium Argentum, Delirium Tremens y Schlenkerla. Las latas y la Chimay quedan debajo del logo.
- La lata de Kaiserdom IPA es de 440 ml: en `medidas.json` pasó de 15,7 a 14,7 cm de alto. Antes se veía más gorda que la Trooper.

## Tanda 2 (17/12): segunda página de revisión
Santiago: "armame otra página de revisión con más box de regalo, siento que algunas que hicimos al principio no las pusiste". Vuelven boxes de las rondas 1 a 6 que no estaban en la primera página, adaptadas a las reglas de después, y dos whiskies nuevos con el armado de la box Whisky. Specs en `herramientas/scripts/r14.py`. Precio = suma de los productos en la tienda al 17/12.
- **box-duo-chandon-caja-manijas.jpg** ($43.000): Chandon Extra Brut y Rosé (ronda 4, aprobada). Chandon es de bajo margen y no está en ninguna box.
- **box-duo-cruzat-caja-manijas.jpg** ($44.000): Cruzat Premier Extra Brut y Rosé Extra Brut (ronda 6).
- **box-duo-malbec-caja-manijas.jpg** ($77.000): Rutini Malbec y Angélica Zapata Malbec (ronda 4, aprobada).
- **box-malbec-tres-terrunos-caja-3-divisiones.jpg** ($66.600): Luigi Bosca, Numina y Piattelli Reserva (Cafayate), con la tableta N°2 y la barra Cab. Sauv. (ronda 1, aprobada). El El Esteco tiene 1 en stock.
- **box-angelica-zapata-a-la-mesa.jpg** ($112.000): Angélica Zapata Chardonnay y Malbec, con Aceite de Oliva DV Catena 500 ml y Aceto Balsámico Millán 250 ml. Era "Catena Zapata" (ronda 1), que mezclaba DV Catena con Angélica.
- **box-whisky-irlandes-caja-manijas.jpg** ($54.500, nueva): Jameson y 2 Vasos Whisky Mareado.
- **box-single-malt-escoces-caja-manijas.jpg** ($108.000, nueva): The Glenlivet 12 y 2 Vasos Whisky Mareado.
- **Resultado (17/12, 16:32):** Santiago aprobó 6 y rechazó el Dúo Chandon (su foto quedó en `tanda2/` como registro). Las 6 aprobadas pasaron a `fotos/`, y el lineup queda en 31. Dos llevan cambios:
  - **box-angelica-zapata-a-la-mesa-caja-3-divisiones.jpg** ("en la caja de tres"): mismo contenido, pasa de la caja maletín a la de 3 divisiones.
  - **box-single-malt-escoces-caja-manijas.jpg** ("con los vasos Glenlivet"): The Glenlivet 12 con 2 Vasos Whisky Glenlivet (361306057, $12.000, stock 6). Queda en $116.000. El recorte del vaso está en `herramientas/recortes_r14/`, con la silueta por envolvente convexa, y en `medidas.json` tiene 9,5 cm de alto.
- No volvieron (chocan con reglas posteriores): Burbujas y Trío Burbujas (Chandon con Baron B, la misma bodega), Trío Catena Zapata (DV Catena con Angélica), Trío Rutini (el Cabernet-Malbec cuesta la mitad), Alta Gama (precios muy distintos; su versión nueva no fue), Gin Bulldog, Negroni y Gin Tonic (esperan la caja de gin), Fernet (falta la foto del vaso real) y los tríos de una sola bodega de la ronda 7.

## carga/ (17/12): paquete para el chat que carga las boxes en la tienda
- Santiago aprobó por chat ("perfecto") la Ocho estilos de la ronda 13c y los cambios de Angélica Zapata a la mesa y Single malt escocés.
- `Cajas de regalo EDB - PNG para cargar.zip` (26,6 MB; no está en el repo, se rearma con `herramientas/scripts/carga.py`):
  - 29 PNG de 1280 x 1280, re-renderizados desde los specs y comparados con las fotos aprobadas. La de Bélgica sale de la foto aprobada, porque el recorte del pretzel cambió después.
  - `Contenido de las boxes.csv`: una fila por box (31). Tiene IDs de Tiendanube y SKUs de Dux con cantidad, la caja vacía, el precio con y sin caja (tienda al 17/12), cuántas se pueden armar hoy, estado, notas e idea para la descripción.
  - `LEEME.txt`: cómo se cargan (kits nativos de Tiendanube con la caja vacía), los pendientes y el stock bajo.
- Pendientes al 17/12: Spritz (falta el Freixenet Italian en la tienda), Frescos para el verano (falta la foto del Carmela Benegas Rosé, que ya tiene stock 18) y Bélgica en nueve estilos (falta la foto de la Gulden Draak Classic). Spritz y Bélgica se resolvieron en la ronda 15; queda solo Frescos para el verano.
- Los datos de la tienda que usa el CSV están en `herramientas/carga/tienda_171217.json`, y la box → spec en `herramientas/carga/carga_boxes.json`.

## Ronda 15 (18/12): Spritz y Bélgica en nueve estilos
Santiago aprobó las dos el 18/12 a las 20:29 ("ok para las nuevas boxs"). Con ellas hay 30 boxes listas para cargar.
- **box-spritz** ($41.500): Aperol y Freixenet Italian Selection (389012212, 5033-V, $24.000, stock 17), en la caja con manijas. Reemplaza a la foto con el Prosecco.
- **box-belgica-en-nueve-estilos** ($93.300): Vedett, Delirium Argentum, La Chouffe, Duvel, Saison Dupont, Chimay Tripel, Gulden Draak Classic (388491070), Monk's Café y Piraat, en una fila delante del maletín. Son 10 productos con la caja, el máximo de un kit. La Piraat tiene 6 en stock. La foto de siete estilos queda en `fotos/` solo como registro.
- Recortes en `herramientas/recortes_r15/`, por filas (`scripts/r15.py`): toma los extremos de cada fila contra el blanco. Sirve para las botellas blancas, que los otros recortes se comían.
- `scripts/r15_specs.py` arma los specs y `scripts/r15_carga.py`, los PNG y `tema_carrito_regalos/boxes_carga.json`.

## herramientas/
- bases/: las tres cajas limpias.
- disenos.json: dónde está el diseño de cada cara, en cm.
- medidas.json: alto y ancho de cada producto, en cm.
- scripts/fuera4.py y specs/*.json: arman cada foto. Cada producto lleva su id de Tiendanube, su alto en cm y su posición `x_cm`. Con `sobre_caja: true` va arriba de la caja. Con `dy_cm` va más adelante, y un spec con `"tapar": true` no controla el diseño.
- scripts/r11.py: arma los specs de la ronda 11. `fila()` pone productos parados delante de la caja.
- scripts/r12.py: arma los specs de la ronda 12. Con `unidades: 2` el par de copas Rona Solo cuenta como dos para el precio y el stock.
- scripts/r13.py y scripts/r14.py: arman los specs de la ronda 13 y de la tanda 2.
- scripts/hoja.py: arma la hoja del lineup (las 48) y la de la ronda, con las etiquetas NUEVA y CAMBIADA.
- scripts/limpiar_caja2.py: limpia la caja.
- scripts/products.py y scripts/limpiar_base.py: recortan los productos y les sacan el reflejo de la base.
