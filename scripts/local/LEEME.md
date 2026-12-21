# Herramientas locales para procesar fotos (ZIP VII, 16/12/2026)

Se usan en el workspace de Claude, sin GitHub Actions. Todas con `python3 -I`.

1. `emparejar.py <carpeta_fotos> <a_crear.csv> <creados_ids.csv> <salida>`: empareja cada archivo con su producto e ID, lo pasa a PNG y mide tamaño y fondo.
2. `procesar_local.py <trabajos.csv> <salida>`: fondo blanco, 1280x1280, producto a ~85% de alto. Columnas de `trabajos.csv`: `png,salida,modo,tol,reflejo,izq,solo,caja`.
   - `modo`: `blanco` (fondo ya blanco), `norm` (fondo parejo de otro color), `rembg` (fondo con degradé; requiere `pip install rembg[cpu]`).
   - `tol`: 12 normal, 3 para productos claros (blancos, rosados, vidrio, latas plateadas).
   - `solo`: `izq`, `der` o `mayor` para quitar carteles de tiendas al costado (ej. «330 ml», sellos de puntaje).
   - `caja`: `x0:y0:x1:y1` para recortar antes de procesar (ej. cartel pegado debajo de la botella).
   - El informe marca escala > 1,5 (foto chica), blancos y base cortada.
3. `buscar_anio.py <fotos>`: OCR de años (tesseract). No alcanza solo: revisar siempre las etiquetas al 100%.
4. `borrar_anio.py <entrada> <salida> <umbral> x0,y0,x1,y1 ...`: borra la añada con inpaint TELEA. Recuadros dorados con números: rellenar todo el interior desde el marco. Fondos con textura de líneas: copiar un parche de la misma fila.
5. `pack.py` y `hoja.py`: hojas de revisión (al 50% y miniaturas).
6. `encuadrar_alfa.py <original_rgba.png> <rgb_sobre_blanco|-> <salida.jpg>`: para fotos con transparencia (PNG de bodega). Usa el alfa para recortar y pone el producto a ~85% de alto sobre blanco, sin relleno por inundación (no se come tapas blancas). Si se le pasa un RGB (p. ej. la versión sin añada), usa ese RGB con el alfa del original. (21/12/2026)
