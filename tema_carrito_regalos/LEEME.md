# Carrito con regalos y carga de las EDB Box (17/12/2026, cajas actualizadas el 18/12)

## Carrito con regalos (tema de Tiendanube)
- Borrador del tema: "Carrito con regalos (borrador)", id 15140679. Vista previa del carrito: https://www.estaciondebebidas.com/comprar/?theme_installation_id=15140679
- El tema Ipanema no deja cambiar su código: el armado va como bloque de código.
  - `templates/pages/cart.json`, sección `regalos_edb` (custom + code): `regalos.css` y `regalos.js` minificados (`build.py` arma el bloque).
  - `templates/layout/header.json`, sección `regalos_drawer_edb`: `drawer.js`, el acceso "¿Es para regalo?" en el carrito lateral, que lleva a `/comprar/?regalo=1`.
- Qué hace: el cliente arma regalos con lo que tiene en el carrito; para cada uno elige caja EDB (se suma como producto con un POST `add_to_cart` al carrito, o con los botones de cantidad del tema) o bolsa sin costo. Los regalos viajan al pedido como campos `custom[Regalo N]`.
- Las cajas (18/12, pedido de Santiago): Individual 4003-O (361305647, 1 botella), x2 Botellas 4324-O (361305649, 2) y Vinos 2200-O (361305650, 3; sin espumantes). Maletín y Gin/Cervezas no se ofrecen. El bloque sugiere la combinación con menos cajas y, a igual cantidad, la más barata (4 botellas = 3+1, 5 = 3+2, 3 espumantes = 2+1). Las latas cuentan como botellas; los vasos o copas ocupan un lugar; chocolates y snacks no suman lugar. Precio y stock se leen de la página de cada caja; si una no está a la venta, se arma con las otras.
- Pruebas: `node test_carrito.js` y `node test_drawer.js` (jsdom).

## Carga de las 30 EDB Box
- `boxes_carga.json`: por box, nombre, componentes (id x cantidad), foto (URL fija al commit) y descripción en HTML. Desde el 18/12 son 30: se sumaron Bélgica en nueve estilos (23) y Spritz (27) con `cajas_regalo/herramientas/scripts/r15_carga.py`. Falta Frescos para el verano (11), sin foto.
- Fotos: `cajas_regalo/carga/png/` en esta rama (`carga-cajas-regalo`).
- `descripciones_boxes.py` arma las descripciones con la ficha de cada producto de la tienda.

## Corrección del 18/12 (21:15 y 22:10)
- Mientras cargan las cajas dice "Cargando…" en lugar de "Sin stock"; si ninguna sirve para ese regalo, la opción no se muestra y queda la bolsa; 32 px de margen debajo del bloque.
- `regalos.js` y `regalos.css` ya tienen la corrección. `bloque_carrito_publicar.html` es el código exacto que está en el borrador 15148942: se aplicó sobre el compactado publicado, así que los nombres internos difieren de los que da `build.py`, pero pasa las mismas pruebas.
