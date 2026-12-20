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
- `scripts/`: lo que se usó en el chat. `recortes_t1.py` a `recortes_t4.py` hacen los recortes de cada
  vuelta; `specs_t1.py` a `specs_t5.py`, los armados; `armar_datos5.py` arma los datos de la página de
  revisión (la quinta vuelta); `hoja_numerada.py`, la hoja para el chat; `probar_pagina6.js`, la prueba de la página.

## Para rehacer una foto

Desde una carpeta de trabajo con `work/` (las cajas limpias de `../bases/`, `medidas.json` y `work/prod/<ID>.png`):

    python3 -I scripts/specs_t5.py <ruta a ../scripts> t5-alemana

Los scripts tienen rutas de la sesión del chat (`/home/claude/...`): hay que cambiarlas por las propias.

## Cómo se cargan los kits

`scripts/kit_paso1.js` y `scripts/kit_paso2.js` completan el formulario `/admin/kits/new` del administrador de
Tiendanube, en el navegador de la app de Claude y con la sesión de Santiago. El paso 1 arma el kit y controla el
precio contra lo aprobado; el paso 2 lo deja en "Oculto", le pone la dirección `box-…` y lo guarda. Arriba de cada
archivo está explicado cómo se usa. `carga_cristaleria.json` trae, por box, el ID del kit ya creado (`kit_id`) y la
dirección fija de su foto (`foto_url`).

## Estado al 20/12, 11:30

- **Cambio del 20/12:** Santiago aclaró que los 2 chocolates (La Goulue Tableta N°2) eran para Asado para 4, no para
  Alemana. Alemana vuelve a $31.500, con la cerveza, el vaso y los pretzels juntos a la derecha de la caja. Asado para 4
  pasa a $225.100, con una tableta en cada punta. Las dos fotos y los datos de carga ya están corregidos acá
  (`specs_t5.py`, `armar_datos5.py`).
- **Cargadas, ocultas (2 de 10):** Box Tennessee (kit 389530102) y Box Córdoba (kit 389530212), con descripción,
  foto y categoría.
- **Faltan 8.** La compu de Santiago se desconecta cada diez minutos. Ninguna de las dos que cambiaron estaba cargada.
- Ginger Balls no se puede vender hasta que entre la Britvic Ginger Beer (3498-O), que está en 0 y oculta.
- Vermut para dos lleva el vaso La Fuerza (4591-O), que está oculto y sin foto en la tienda: en el buscador del
  kit aparece, pero sin foto, y hay que tildarlo por nombre.
- Ginger Balls, Alemana y Asado para 4 están en la página de revisión, sin marcar.
