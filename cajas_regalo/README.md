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

## fotos/ (lineup del 15/12, 17 h)
Maletín:
- box-rutini.jpg: Rutini Cab-Malbec, Rutini Malbec, Rutini Extra Brut + Pretzel, Boutique Chips Sea Salt, chocolate La Goulue Cab. Sauv.
- box-catena-zapata.jpg: D.V. Catena Cab-Malbec, Angélica Zapata Malbec y Chardonnay + aceite DVC, aceto Millán, chocolate Cab. Sauv.
- box-alta-gama.jpg: Salentein Primus Cab. Sauv., Luca Malbec, Cruzat Finca La Dama + aceite Zuccardi Genovesa, destapador Schön para vinos de guarda, chocolate Cab. Sauv.
- box-burbujas-cruzat.jpg: Cruzat Premier Extra Brut, Cruzat Premier Rosé, Cruzat Cuvée Nature + Pochoclo Caramel, Boutique Chips Sea Salt, chocolate Dulce de Leche
- box-malbec-tres-terrunos.jpg: D.V. Catena Malbec-Malbec (Luján de Cuyo), Salentein Numina (Valle de Uco), D.V. Catena L'Esploratore (Cafayate) + Pretzel, Boutique Chips Jalapeño, chocolate Cab. Sauv.
- box-gin-tonic.jpg: Bulldog 750 + 2 copones Bulldog + 2 Britvic Tónica + 2 Britvic Ginger Ale (falta la latita de botánicos: no hay foto)

Caja de 3 divisiones:
- box-malbec-tres-terrunos-caja-3-divisiones.jpg: los mismos 3 Malbec + chocolates Cab. Sauv. y Dulce de Leche
- box-trio-numina-caja-3-divisiones.jpg: Numina Malbec, Numina Cabernet Franc, Numina Gran Corte + 2 chocolates
- box-trio-catena-zapata-caja-3-divisiones.jpg: D.V. Catena Cab-Malbec, Angélica Zapata Malbec y Chardonnay + 2 chocolates
- box-trio-burbujas-salentein-caja-3-divisiones.jpg: Salentein Extra Brut, Brut Rosé, Brut Nature + Tableta N°2 y barra Dulce de Leche
- box-trio-alma-negra-caja-3-divisiones.jpg: Alma Negra Tinto, Orange y Blanc de Blancs + 2 chocolates
- box-trio-luca-caja-3-divisiones.jpg: Luca Malbec, Pinot Noir y Chardonnay + Tableta N°2 y barra Dulce de Leche
- box-negroni-caja-3-divisiones.jpg: Gordon's, Campari, Punt e Mes
- box-gin-bulldog-caja-3-divisiones.jpg: Bulldog + copón Bulldog + Britvic Tónica + Britvic Ginger Ale

Caja con manijas:
- box-whisky.jpg: Johnnie Walker Black + 2 Vasos Whisky Mareado
- box-spritz.jpg: Aperol + Chandon Extra Brut
- box-duo-malbec-catena-caja-manijas.jpg: Angélica Zapata Malbec + Luca Malbec
- box-duo-cruzat-caja-manijas.jpg: Cruzat Premier Extra Brut + Cruzat Premier Rosé

Pendiente:
- Fernet: falta una foto de los vasos reales.

## herramientas/
- bases/: las tres cajas limpias.
- disenos.json: dónde está el diseño de cada cara, en cm.
- medidas.json: alto y ancho de cada producto, en cm.
- scripts/fuera4.py y specs/*.json: arman cada foto. Cada producto lleva su id de Tiendanube, su alto en cm y su posición `x_cm`. Con `sobre_caja: true` va arriba de la caja.
- scripts/limpiar_caja2.py: limpia la caja.
- scripts/products.py y scripts/limpiar_base.py: recortan los productos y les sacan el reflejo de la base.
