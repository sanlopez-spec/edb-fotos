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

## Estado al 21/12, 15:20

- **Sexta vuelta (21/12):** Santiago marcó las diez como Va, con cuatro cambios que volvieron a la página sin marcar:
  Vino para dos (las copas parecían flotar: van sueltas, paradas en el piso), Asado para 4 (cada tableta al lado de su
  vino; las copas, sueltas como en Vino para dos), Vermut para dos (uno de los vasos tenía la base cortada) y Alemana
  (la Schlenkerla Rauchbier Märzen, 361305922, en lugar de la Helles; mismo precio). Recortes y armados: `recortes_t6.py`,
  `specs_t6.py`; datos de la página: `armar_datos6.py`. Las fotos de `../../carga/cristaleria/` ya son las nuevas.
- **Copas Rona Solo sueltas:** `recortes/211470057f.png` (la vacía) y `211470057b.png` (la de vino) salen de la foto de
  las dos juntas; cada una se completó con el espejo de su lado sano. Alto: 21,3 cm.
- **Cargadas, ocultas (3 de 10):** Box Tennessee (kit 389530102), Box Córdoba (kit 389530212) y Box Brindis
  (kit 389728025, el 21/12), con descripción, foto y categoría. Tennessee y Córdoba, controladas el 21/12 en `/admin/kits/<ID>`; en Brindis falta mirar ahí que la foto haya quedado (la compu se suspendió).
- **Faltan 7:** Rubias belgas, Cero y Ginger Balls (aprobadas) y las cuatro de la sexta vuelta. La compu de Santiago se
  suspende a los diez minutos.
- **Panel del navegador escondido:** la lista del buscador de productos no se dibuja y `kit_paso1.js` falla con
  "no apareció <código>". Se usa `scripts/kit_lib.js`, que fuerza cuadros con capturas chicas entre paso y paso.
- **Vino para dos va con la dirección `box-vino-para-dos-con-copas`:** `box-vino-para-dos` es de una box vieja oculta de
  2023 que no se toca.
- Ginger Balls no se puede vender hasta que entre la Britvic Ginger Beer (3498-O), que está en 0 y oculta.
- Vermut para dos lleva el vaso La Fuerza (4591-O), que está oculto y sin foto en la tienda: en el buscador del
  kit aparece sin foto, y se tilda por nombre.
- La Goulue Tableta N°2 bajó a 2 el 21/12: Asado para 4 se arma una sola vez.
