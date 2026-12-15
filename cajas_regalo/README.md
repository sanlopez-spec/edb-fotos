# Cajas de regalo EDB (proyecto "Cajas de regalos")

Fotos de las cajas armadas como productos para la categoría Regalos. Fondo blanco, 1280x1280.

## Reglas de armado (Santiago, 15/12/2026)
- **Margen:** Baron B, Chandon, Rutini, Trumpeter y Portillo le dejan poco margen. Van en una o dos boxes nada más (hoy: Box Rutini y Spritz). Las demás se arman con Cruzat, Salentein (Numina, Primus, espumantes), Catena Zapata, Laura Catena (Luca) y Ernesto Catena (Alma Negra), siempre que el stock alcance.
- Los productos NO tapan el diseño de la caja (dibujo, logo ni textos). `fuera4.py` lo controla solo: `px_sobre_diseno` tiene que dar 0.
  - Maletín: las botellas van a los costados, sobre las franjas lisas, y los productos chicos en grupo arriba de la caja, en las puntas.
  - Caja con manijas y caja de 3 divisiones: el diseño ocupa toda la cara, así que los productos van al lado de la caja.
- Nada suelto arriba de la caja: un producto chico solo va abajo, al lado del vino.
- Stock: cada producto con al menos 5 unidades. Lo que va de a 2 (copas, tónicas, vasos), al menos 8.
- Capacidad:
  - caja de 3 divisiones: hasta 3 botellas + chocolates;
  - caja con manijas: hasta 2 botellas, o botella + copa o vasos. El copón Bulldog no entra en la caja con manijas.

## fotos/ (lineup del 15/12, 17 h, con criterio de sommelier)
Cada box tiene una idea y los acompañamientos van junto al vino con el que maridan.

Maletín:
- box-rutini.jpg: **Brindis y asado.** Rutini Extra Brut para recibir; Cabernet-Malbec y Malbec para la mesa. Picada (Pretzel, Chips Sea Salt) y chocolate Cab. Sauv. Es una de las dos boxes de marcas de bajo margen.
- box-mesa-catena-zapata.jpg: **Una cena de la familia Catena.**
  - Angélica Zapata Chardonnay de entrada.
  - D.V. Catena Cab-Malbec para el principal.
  - Angélica Zapata Malbec para el final.
  - Aceite DV Catena y aceto Millán para la ensalada; chocolate Cab. Sauv. de postre.
- box-valle-de-uco-de-altura.jpg: **Tres íconos del Valle de Uco.**
  - Cruzat Finca La Dama (Vista Flores), Luca Malbec (Laura Catena) y Salentein Primus Cab. Sauv. (Tunuyán).
  - Destapador Schön para los corchos de guarda y aceite de la familia Zuccardi.
  - Chocolate Cab. Sauv. para el Primus.
- box-burbujas-cruzat.jpg: **Del aperitivo al postre, en método tradicional.** Cruzat Premier Extra Brut con papas con sal; Premier Rosé para la comida; Ice dulce con pochoclo caramel y chocolate Dulce de Leche.
- box-malbec-tres-terrunos.jpg: **La misma uva en tres suelos.**
  - D.V. Catena Malbec-Malbec (Luján de Cuyo), Salentein Numina (Valle de Uco) y D.V. Catena L'Esploratore (Cafayate).
  - Picada con papas Jalapeño, que acompañan el picante del Malbec salteño, y chocolate Cab. Sauv.
- box-gin-tonic.jpg: **Gin tonic completo.** Bulldog, 2 copones Bulldog, 2 Britvic Tónica y 2 Britvic Ginger Ale. Falta la latita de botánicos (no hay foto).

Caja de 3 divisiones:
- box-malbec-tres-terrunos-caja-3-divisiones.jpg: la misma cata de terruños, con chocolates Cab. Sauv. y Dulce de Leche.
- box-trio-numina-caja-3-divisiones.jpg: **Las partes y el todo.** Numina Malbec y Cabernet Franc por separado, y el Gran Corte que los une. Tableta N°2 de pimienta roja junto al Cabernet Franc; chocolate Cab. Sauv. junto al Gran Corte.
- box-mesa-catena-zapata-caja-3-divisiones.jpg: **Blanco, corte y Malbec de los Catena.** Angélica Zapata Chardonnay con chocolate Dulce de Leche; D.V. Catena Cab-Malbec con chocolate Cab. Sauv.; Angélica Zapata Malbec.
- box-salentein-de-seco-a-dulce-caja-3-divisiones.jpg: **De seco a dulce.** Salentein Brut Nature, Extra Brut y Doux, con Dulce de Leche y Tableta N°2 para el postre con el Doux.
- box-alma-negra-tres-colores-caja-3-divisiones.jpg: **Ernesto Catena en tres colores.** Alma Negra Blanc de Blancs, Orange y Tinto; chocolate Cab. Sauv. para el Tinto y Dulce de Leche de postre.
- box-trio-luca-caja-3-divisiones.jpg: **Laura Catena, de lo liviano a lo intenso.** Luca Chardonnay, Pinot Noir y Malbec; Dulce de Leche para la cremosidad del Chardonnay y Tableta N°2 para el Malbec.
- box-negroni-caja-3-divisiones.jpg: **El Negroni clásico en partes iguales.** Gordon's, Campari y Punt e Mes.
- box-gin-bulldog-caja-3-divisiones.jpg: **Gin tonic en dos versiones.** Bulldog, copón Bulldog, Britvic Tónica y Britvic Ginger Ale.

Caja con manijas:
- box-whisky.jpg: Johnnie Walker Black Label y 2 Vasos Whisky Mareado.
- box-spritz.jpg: **El Spritz listo para armar.** Aperol y Chandon Extra Brut. Es una de las dos boxes de marcas de bajo margen.
- box-malbec-en-familia-catena-caja-manijas.jpg: **De la abuela a la nieta.** Angélica Zapata Malbec (la línea dedicada a la madre de Nicolás Catena) y Luca Malbec (de su hija Laura).
- box-duo-cruzat-caja-manijas.jpg: **Blanco y rosado de método tradicional.** Cruzat Premier Extra Brut y Premier Rosé.

Pendiente:
- Fernet: falta una foto de los vasos reales.

## herramientas/
- bases/: las tres cajas limpias.
- disenos.json: dónde está el diseño de cada cara, en cm.
- medidas.json: alto y ancho de cada producto, en cm.
- scripts/fuera4.py y specs/*.json: arman cada foto. Cada producto lleva su id de Tiendanube, su alto en cm y su posición `x_cm`. Con `sobre_caja: true` va arriba de la caja.
- scripts/limpiar_caja2.py: limpia la caja.
- scripts/products.py y scripts/limpiar_base.py: recortan los productos y les sacan el reflejo de la base.
