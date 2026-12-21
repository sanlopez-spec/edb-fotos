# Boxes con cristalería (tanda del 19/12/2026)

Diez boxes con copas y vasos, armadas y revisadas con Santiago en la página "Propuestas de boxes"
(https://claude.ai/artifact/FzK6snQTwhVwCV53ScJEK3). El detalle de cada vuelta está en el proyecto de
claude.ai, en `claude/TRASPASO_boxes_cristaleria.md`.

## Qué hay acá

- `../../carga/cristaleria/box-<nombre>.jpg`: las diez fotos, de 1280 x 1280. Son las que van a la tienda.
- `../../carga/cristaleria/carga_cristaleria.json`: datos de carga de cada box. Nombre, dirección corta,
  componentes (ID, código de Dux y cantidad, con la caja vacía incluida), precio, categorías, texto
  alternativo y descripción. Precios y stock de la tienda al 19/12, 23:05.
- `specs/box-<nombre>.json`: el armado de cada foto, para `scripts/fuera4.py` de `../scripts/`.
- `recortes/<ID>.png`: los recortes que usan esos armados. `388491479v` es el Beefeater 0% con el vidrio
  semitransparente y las etiquetas opacas, para pararlo delante de la caja.
- `medidas_cristaleria.json`: alto y ancho en cm de cada recorte. Varios altos son estimados (ver el traspaso).
- `fuentes/`: las tres fotos que mandó Santiago por chat y que no están en ninguna otra carpeta:
  la botella y el vaso de La Fuerza, el paquete de pretzels de 150 g y la Britvic Ginger Beer.
- `scripts/`: lo que se usó en el chat. `recortes_t1.py` a `recortes_t7.py` hacen los recortes de cada
  vuelta; `specs_t1.py` a `specs_t7.py`, los armados; `armar_datos7.py` arma los datos de la página de
  revisión (la séptima vuelta); `hoja_numerada.py`, la hoja para el chat; `probar_pagina6.js`, la prueba de la
  página; `kit_lib.js`, la carga de kits.

## Para rehacer una foto

Desde una carpeta de trabajo con `work/` (las cajas limpias de `../bases/`, `medidas.json` y `work/prod/<ID>.png`):

    python3 -I scripts/specs_t7.py <ruta a ../scripts> t7-vino

Los scripts tienen rutas de la sesión del chat (`/home/claude/...`): hay que cambiarlas por las propias.

## Cómo se cargan los kits

`scripts/kit_paso1.js` y `scripts/kit_paso2.js` completan el formulario `/admin/kits/new` del administrador de
Tiendanube, en el navegador de la app de Claude y con la sesión de Santiago. El paso 1 arma el kit y controla el
precio contra lo aprobado; el paso 2 lo deja en "Oculto", le pone la dirección `box-…` y lo guarda. Arriba de cada
archivo está explicado cómo se usa. `carga_cristaleria.json` trae, por box, el ID del kit ya creado (`kit_id`) y la
dirección fija de su foto (`foto_url`).

## Estado al 21/12, 16:55

- **Las diez están publicadas desde las 16:43**, con el OK de Santiago ("hace visible todo"), junto con el Vaso de
  Vermouth La Fuerza (388491451), que aparece con su link en la página de Vermut para dos. Se controlaron en la tienda,
  como cliente: nombre, precio, foto y "Agregar al carrito" en las diez y en el vaso.
- **Regalos y EDB Box ordenados (21/12, 16:55):** "Orden manual", con Gift Card (solo en Regalos), espumantes, vinos,
  Spritz, whisky, cervezas y sin alcohol, de menor a mayor precio dentro de cada grupo; los seis tipos en "Menor
  precio". Se hizo con `scripts/orden_regalos.js` (arriba del archivo está cómo). Una box nueva entra al final de la
  lista manual: hay que ubicarla en su grupo.
- **Duvel y La Chouffe se llaman "330ml" desde el 21/12** (Santiago contestó "excelente" a la propuesta). El 18/12 él
  había pedido dejar esos nombres como estaban; se le avisó. Vedett White, Saison Dupont Dry Hop, Brouwerij Wit y
  Brouwerij IPA siguen en 300 ml.


- **Las diez quedaron cargadas, cada una con su foto,** descripción y categoría, y controladas en
  `/admin/kits/<ID>` (Oculto, dirección, foto y categorías). Kits: Vino para dos 389739686, Brindis 389728025,
  Rubias belgas 389736856, Ginger Balls 389738220, Cero 389737653, Alemana 389738660, Asado para 4 389739187,
  Córdoba 389530212, Vermut para dos 389740136 y Tennessee 389530102. Se cargaron con `scripts/kit_lib.js`.
- **Séptima vuelta, aprobada en el chat (16:36, "y sumalas vos"):** Vino para dos (copa de vino entera), Vermut para
  dos (botella con el talón rehecho) y Ginger Balls (con Britvic Ginger Ale, 2938-O, ID 113602519, en lugar de la
  Ginger Beer, que está en 0). Las tres fotos se subieron con el conector (`foto_url` de `carga_cristaleria.json`) y en
  Ginger Balls se sacó la foto vieja, con el tacho de basura de la foto en `/admin/kits/389738220` y "Guardar cambios".
  En la base de la página, las tres quedaron en Va con un campo `via`.
- **Ginger Balls:** el kit se editó en `/admin/kits/389738220`. El botón "Acciones" de cada fila saca ese producto del
  kit en el momento, sin preguntar; se guarda con "Guardar cambios". Mismo precio, $39.300; se arman 8. La foto sale de
  `recortes/113602519.png` (de `zipvi/113602519_v1.jpg`, en la rama main).
- **Vaso La Fuerza con foto en la tienda:** un solo vaso, 1280 x 1280, sacado del recorte de la box
  (`scripts/foto_vaso_la_fuerza.py`, `../../carga/cristaleria/productos/`). El producto sigue oculto.
- **Brindis y Rubias belgas:** Santiago confirmó el 21/12 que entra todo en la caja.
- **Copa de vino entera:** `recortes/211470057b2.png`. La mitad izquierda es, de arriba abajo, el espejo de la derecha;
  solo el logo queda como estaba. Reemplaza a `211470057b.png`, que tenía un escalón arriba a la izquierda y una marca
  en el vino.
- **Botella de La Fuerza con el talón rehecho:** `recortes/197073515b.png`. Abajo a la derecha, el contorno es el espejo
  del de la izquierda y el color es ese espejo corregido, columna por columna, con la diferencia que había entre los dos
  lados justo arriba: sigue el reflejo oscuro del costado derecho y se van los puntitos blancos.
- **Panel del navegador escondido:** la lista del buscador de productos no se dibuja y `kit_paso1.js` falla con
  "no apareció <código>". `scripts/kit_lib.js` fuerza cuadros con capturas chicas entre paso y paso.
- **Vino para dos va con la dirección `box-vino-para-dos-con-copas`:** `box-vino-para-dos` es de una box vieja oculta de
  2023 que no se toca.
- A tener en cuenta: Vermut para dos lleva el vaso La Fuerza (4591-O),
  que ya tiene foto pero sigue oculto; del Beefeater 0% hay 4, menos que el mínimo de 5; la Tableta N°2 está en 2, así
  que Asado para 4 se arma una sola vez.
