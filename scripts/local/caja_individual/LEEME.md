# Foto de la EDB Box Individual (4003-O, 18/12/2026)

Foto del celu de Santiago (`fuentes/4003-O.jpg`): caja parada contra la pared, sacada de arriba y de cerca.

1. `rectificar.py <foto> <dir> 1200`: bordes por saturación, homografía a un rectángulo con la proporción real del frente (focal ~1200 px; se comprobó con el ícono de Instagram, que queda cuadrado) y corrección fila por fila de los bordes curvos.
2. `bordes.py <foto> <dir>/geo.json bordes.json`: bordes laterales finos con referencia de color local; después volver a correr `rectificar.py <foto> <dir> 1200 bordes.json`.
3. `componer.py <dir> salida.jpg 1.12`: costados y base recortados por geometría (3 px hacia adentro), manijas y esquinas por color contra la pared, luz pareja por canal y lienzo 1280x1280 con el producto a 1088 px de alto.

Los valores iniciales de los bordes (filas y columnas) son de esta foto: para otra caja hay que ajustarlos.
