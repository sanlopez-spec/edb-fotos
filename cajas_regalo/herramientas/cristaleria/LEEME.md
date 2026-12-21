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

## Estado al 21/12, 16:25

- **Las diez están cargadas en la tienda, ocultas**, como kits nativos con descripción y categoría, y controladas en
  `/admin/kits/<ID>` (Oculto, dirección, foto y categorías). Kits: Vino para dos 389739686, Brindis 389728025,
  Rubias belgas 389736856, Ginger Balls 389738220, Cero 389737653, Alemana 389738660, Asado para 4 389739187,
  Córdoba 389530212, Vermut para dos 389740136 y Tennessee 389530102. Se cargaron con `scripts/kit_lib.js`.
- **Ginger Balls lleva Britvic Ginger Ale (2938-O, ID 113602519) desde las 16:20,** en lugar de la Ginger Beer, que está en
  0: lo pidió Santiago ("REEMPLAZALA POR LA GINGER ALE"). Mismo precio, $39.300; se arman 8. El kit se editó en
  `/admin/kits/389738220` (el botón "Acciones" de cada fila borra el producto del kit, sin preguntar) y la descripción,
  con el conector. La foto nueva (`recortes/113602519.png`, de `zipvi/113602519_v1.jpg` de la rama main) está en
  `../../carga/cristaleria/` y en la página, sin marcar; en la tienda sigue la de la Ginger Beer hasta que la apruebe.
- **Vaso La Fuerza con foto en la tienda:** un solo vaso, 1280 x 1280, sacado del recorte de la box
  (`scripts/foto_vaso_la_fuerza.py`, `../../carga/cristaleria/productos/`). El producto sigue oculto.
- **Brindis y Rubias belgas:** Santiago confirmó el 21/12 que entra todo en la caja.
- **Sin foto todavía: Vino para dos y Vermut para dos.** En la sexta vuelta Santiago las marcó Va pero pidió arreglar las
  fotos: "CORREJI LA COPA, QUEDO COMO MOVIDA EL CUERPO" y "CORREJI LA BASE DE LA BOTELLA ESTA COMO COMIDA". Las fotos
  de la séptima vuelta (`recortes_t7.py`, `specs_t7.py`; datos de la página, `armar_datos7.py`) ya están en
  `../../carga/cristaleria/` y en la página, sin marcar. Cuando las marque Va, se sube cada una a su kit con la
  dirección de `carga_cristaleria.json` (`foto_url`) y el texto alternativo de siempre.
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
- **Antes de publicar (solo con el OK de Santiago):** que apruebe las fotos de Vino para dos, Ginger Balls y Vermut
  para dos; Vermut para dos lleva el vaso La Fuerza (4591-O), que ya tiene foto pero sigue oculto; del Beefeater 0% hay
  4, menos que el mínimo de 5; la Tableta N°2 está en 2, así que Asado para 4 se arma una sola vez.
