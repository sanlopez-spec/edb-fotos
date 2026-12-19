# Regalos en la home y en el menú (19/12/2026)

Borrador del tema: "Regalos primero en la home y menú de Regalos completo", id 15150485 (clon del 15148942, que Santiago publicó el 19/12).
Vista previa: https://www.estaciondebebidas.com/?theme_installation_id=15150485

## Home (`templates/pages/home.json`)
Tres secciones nuevas, después de `banners_edb`:
- `band_regalos` (custom + code): la franja malbec, en `band_regalos.html`. Lleva el mismo CSS `.edbs` que `band_whisky`, porque ahora es la primera franja.
- `regalos_home_edb` (product-list): muestra la categoría "Regalos destacados" (42694146), 5 por fila en compu y 2 en celular.
- `regalos_home_fin` (custom + code): el script, en `regalos_home_fin.html`.
  - Ordena las boxes según la lista `o` (IDs de los kits). Se ven las primeras 5 en compu y las primeras 4 en celular.
  - Una box sin stock pasa al final, y entra la siguiente.
  - Agrega el botón "Ver qué trae", porque el tema no pone "Comprar" en las tarjetas de kits.
  - Si la categoría queda vacía, esconde la franja.

Orden actual: Brindis para dos, 8 cervezas del mundo (antes, Ocho estilos de cerveza), Para todos los gustos, Dúo Cruzat, Bélgica en nueve estilos. Suplentes: Spritz, Blanco y rosado de alta gama, Aperitivo italiano.

## Cambiar las boxes de la home
- Sumar una: asignarle la categoría "Regalos destacados". Si no está en la lista `o`, aparece primera.
- Sacar una: quitarle esa categoría.
- La categoría tiene que ser visible: con una oculta, la home no muestra nada. No aparece en el menú ni en los filtros de Regalos.

## Menú (`templates/layout/header.json`, sección `nav_edb`)
- El desplegable de Regalos suma Estuches, Vinos ícono, Whiskys de colección, Destilados de alta gama y Grandes espumantes. El menú del celular se arma con los mismos links.
- Los mínimos de precio ($100.000, y $50.000 en espumantes) están en dos lugares: acá y en la tira de `regalos_edb` (`templates/pages/category.json`). Si cambian, cambiarlos en los dos.
