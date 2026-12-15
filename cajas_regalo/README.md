# Cajas de regalo EDB (proyecto "Cajas de regalos")

Fotos de las cajas armadas como productos para la categoría Regalos. Estilo: la caja EDB de frente, atrás, y los productos parados adelante (como Frappé). Fondo blanco, 1280x1280.

## fotos/ (borradores para aprobar, 15/12/2026)
- box-rutini.jpg: 3 Rutini + Pretzel Malteado 150 g + Boutique Chips Sea Salt + chocolate La Goulue Cab. Sauv. (caja Maletín)
- box-catena-zapata.jpg: D.V. Catena Cab-Malbec, Angélica Zapata Malbec y Chardonnay + aceite DVC 500 ml + aceto Millán 250 ml + chocolate La Goulue Cab. Sauv. (Maletín)
- box-alta-gama.jpg: Salentein Primus Cab. Sauv., El Enemigo Cab. Franc, Baron B + aceite Zuccardi Genovesa + destapador Schön para vinos de guarda + chocolate La Goulue (Maletín)
- box-burbujas.jpg: Chandon Extra Brut, Chandon Rosé, Baron B + pochoclo Caramel 150 g + Boutique Chips Sea Salt + chocolate La Goulue Torrontés (Maletín)
- box-malbec-tres-terrunos.jpg: Luigi Bosca, Salentein Numina, El Esteco Malbec + Pretzel + Boutique Chips Jalapeño + chocolate La Goulue (Maletín)
- box-gin-tonic.jpg: Gin Bosque Alta Montaña 500 ml + 2 copones lisos + 3 Britvic Tónica + 2 Britvic Ginger Ale (Maletín). Falta sumar la latita de botánicos (falta foto).
- box-whisky.jpg: Johnnie Walker Black + 2 vasos (caja con manijas)
- box-spritz.jpg: Aperol + Chandon Extra Brut (caja con manijas)
- box-malbec-tres-terrunos-caja-3-divisiones.jpg: 3 Malbec + chocolate (caja de 3 divisiones)

## herramientas/
- bases/: las tres cajas recortadas, con el color corregido y limpias (sin rayas, marcas de la onda del cartón ni puntitos; la impresión intacta).
- scripts/limpiar_caja2.py: limpieza de la cara de la caja conservando la textura del kraft.
- scripts/products.py: recorte de productos desde las fotos del repo (sel_files.json, sel_boutique.json).
- scripts/fuera3.py + specs/*.json: arma cada foto. Cada producto lleva id de Tiendanube, alto real en cm, x_cm (posición sobre el ancho de la caja) y dy_cm (fila de adelante).
