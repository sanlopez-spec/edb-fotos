# Filtros de la categoría Regalos (18/12/2026)

Borrador del tema: "Regalos: filtros EDB Box, fotos completas y carrito corregido", id 15148942 (clon del 15140679).
Vista previa: https://www.estaciondebebidas.com/regalos/?sort_by=user&theme_installation_id=15148942

## Qué cambia
- `templates/pages/category.json`
  - Sección nueva `edb_regalos_filtros` (custom + code), después de `edb_sinalcohol`: es `bloque_filtros.html` (`filtros.css` + `filtros.js` pasado por `terser -c -m`).
    - Arma el filtro "Tipo de regalo" en la columna de compu y en el panel "Filtrar" del celular: EDB Box con sus tipos, Gift Card y los accesos de la tira "O buscá por tipo de regalo" (los lee de ahí, con sus mínimos de precio).
    - También aparece en los listados a los que se llega desde Regalos (clase `edb-gift`), con el actual marcado.
    - Las tarjetas de Regalos pasan a ser cuadradas, como las fotos.
  - Sección `regalos_edb`: los bloques "¿Cuánto querés gastar?" y la tira salen solo en `/regalos/`, no al filtrar (clase `edb-regsub`).
- `templates/layout/header.json`
  - `fix_edb`: en toda la tienda, las fotos de productos con dirección `/productos/box-…/` se ven enteras. La tienda recorta las fotos para llenar la tarjeta (`object-fit: cover`), y en el celular come más del 10 % de cada lado.
  - `nav_edb`: "EDB Box" en el desplegable de Regalos.
- `templates/pages/cart.json`: las dos correcciones del carrito (ver `../tema_carrito_regalos/`).

## Para sumar un tipo de box
1. Crear la subcategoría adentro de EDB Box (42691665) y asignarle las boxes.
2. Agregar una línea en la lista `T` de `filtros.js` (nombre y final de la dirección), compactar y reemplazar el código de la sección en un borrador clonado.
