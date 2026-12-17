# Carrito con regalos y carga de las EDB Box (17/12/2026)

## Carrito con regalos (tema de Tiendanube)
- Borrador del tema: "Carrito con regalos (borrador)", id 15140679. Vista previa del carrito: https://www.estaciondebebidas.com/comprar/?theme_installation_id=15140679
- El tema Ipanema no deja cambiar su código: el armado va como bloque de código.
  - `templates/pages/cart.json`, sección `regalos_edb` (custom + code): `regalos.css` y `regalos.js` minificados (`build.py` arma el bloque).
  - `templates/layout/header.json`, sección `regalos_drawer_edb`: `drawer.js`, el acceso "¿Es para regalo?" en el carrito lateral, que lleva a `/comprar/?regalo=1`.
- Qué hace: el cliente arma regalos con lo que tiene en el carrito; para cada uno elige caja EDB (se suma como producto con un POST `add_to_cart` al carrito, o con los botones de cantidad del tema) o bolsa sin costo. Los regalos viajan al pedido como campos `custom[Regalo N]`.
- Las cajas: manijas 361305649, 3 divisiones 361305650, Maletín 361305653. Precio y stock se leen de la página de cada caja; si una no está a la venta, sugiere la siguiente.
- Pruebas: `node test_carrito.js` y `node test_drawer.js` (jsdom).

## Carga de las 28 EDB Box
- `boxes_carga.json`: por box, nombre, componentes (id x cantidad), foto (URL fija al commit) y descripción en HTML.
- Fotos: `cajas_regalo/carga/png/` en esta rama (`carga-cajas-regalo`).
- `descripciones_boxes.py` arma las descripciones con la ficha de cada producto de la tienda.
