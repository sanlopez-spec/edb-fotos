# Cajas de regalo EDB (proyecto "Cajas de regalos")

Fotos de las cajas armadas como productos para la categoría Regalos. Fondo blanco, 1280x1280.

## Reglas de armado (Santiago, 15/12/2026)
- Los productos NO tapan el diseño de la caja (dibujo, logo ni textos). Van a los costados y, los chicos, arriba de la caja en las puntas. `fuera4.py` lo controla solo: `px_sobre_diseno` tiene que dar 0.
- En la caja con manijas y en la de 3 divisiones el diseño ocupa toda la cara: los productos van al lado de la caja, sin tocarla.
- Stock: cada producto con al menos 5 unidades. Lo que va de a 2 (copas, tónicas, vasos), al menos 8.
- Nada suelto arriba de la caja: un producto chico solo (por ejemplo, un chocolate) va abajo, al lado del vino. Arriba de la caja agranda la foto al pedo.
- Capacidad: caja de 3 divisiones, hasta 3 botellas + chocolates. Caja con manijas, hasta 2 botellas, o botella + copa/vasos.

## fotos/ (versión del 15/12, 16 h)
- box-rutini.jpg: Rutini Cabernet-Malbec, Rutini Malbec y Rutini Extra Brut, más Pretzel Malteado 150 g, Boutique Chips Sea Salt y chocolate La Goulue Cab. Sauv. (Maletín)
- box-catena-zapata.jpg: D.V. Catena Cab-Malbec, Angélica Zapata Malbec y Angélica Zapata Chardonnay, más aceite DVC 500 ml, aceto Millán 250 ml y chocolate La Goulue Cab. Sauv. (Maletín)
- box-alta-gama.jpg: Salentein Primus Cab. Sauv., El Enemigo Cab. Franc y Baron B Brut Nature, más aceite Zuccardi Genovesa 250 ml, destapador Schön para vinos de guarda y chocolate La Goulue Cab. Sauv. (Maletín)
- box-burbujas.jpg: Chandon Extra Brut, Chandon Rosé y Baron B Extra Brut, más Pochoclo Caramel 150 g, Boutique Chips Sea Salt y chocolate La Goulue Dulce de Leche (Maletín)
- box-malbec-tres-terrunos.jpg: Luigi Bosca (Luján de Cuyo), Salentein Numina (Valle de Uco) y Piattelli Reserva Malbec Salta (Cafayate), más Pretzel, Boutique Chips Jalapeño y chocolate La Goulue Cab. Sauv. (Maletín)
- box-gin-tonic.jpg: Bulldog Gin 750 ml, 2 copones Bulldog, 2 Britvic Tónica y 2 Britvic Ginger Ale (Maletín). Falta sumar la latita de botánicos: no hay foto.
- box-whisky.jpg: Johnnie Walker Black Label y 2 vasos de whisky Mareado (caja con manijas)
- box-spritz.jpg: Aperol y Chandon Extra Brut (caja con manijas)

## Cajas chicas (15/12, 16:30)
Aprobadas por Santiago el 15/12, 16:40: las 16 fotos de esta carpeta. El Fernet sigue pendiente.
Caja de 3 divisiones:
- box-malbec-tres-terrunos-caja-3-divisiones.jpg: Luigi Bosca, Salentein Numina y Piattelli Salta, más chocolates La Goulue Cab. Sauv. y Dulce de Leche
- box-trio-rutini-caja-3-divisiones.jpg: Rutini Cabernet-Malbec, Rutini Malbec y Rutini Extra Brut, más los dos chocolates
- box-trio-catena-zapata-caja-3-divisiones.jpg: D.V. Catena Cab-Malbec, Angélica Zapata Malbec y Angélica Zapata Chardonnay, más los dos chocolates
- box-trio-burbujas-caja-3-divisiones.jpg: Chandon Extra Brut, Chandon Rosé y Baron B Extra Brut, más La Goulue Tableta N°2 Pimienta Roja y barra Dulce de Leche (el Lindt no tiene stock real)
- box-negroni-caja-3-divisiones.jpg: Gordon's Gin, Campari 750 y Punt e Mes
- box-gin-bulldog-caja-3-divisiones.jpg: Bulldog Gin 750 ml, Copón de Gin Bulldog, Britvic Tónica y Britvic Ginger Ale. El copón no entra en la caja con manijas.

Caja con manijas:
- box-duo-malbec-caja-manijas.jpg: Rutini Malbec y Angélica Zapata Malbec
- box-duo-chandon-caja-manijas.jpg: Chandon Extra Brut y Chandon Rosé
- Fernet (Branca 750 + 2 vasos): PENDIENTE. La foto del Vaso Fernet no coincide con los vasos reales; falta la foto real.

## herramientas/
- bases/: las tres cajas recortadas, con el color corregido y limpias. Se borraron las rayas, las marcas de la onda del cartón y los puntitos; la impresión quedó intacta.
- disenos.json: dónde está el diseño en cada cara, en cm.
- medidas.json: alto y ancho de cada producto, en cm.
- scripts/fuera4.py y specs/*.json: arman cada foto.
  - Cada producto lleva el id de Tiendanube, su alto en cm y su posición `x_cm`.
  - `sobre_caja: true` lo pone parado arriba de la caja.
  - `dy_cm` lo pasa a una fila de adelante.
- scripts/limpiar_caja2.py: limpieza de la caja conservando la textura del kraft.
- scripts/products.py: recorte de los productos desde las fotos del repo.
