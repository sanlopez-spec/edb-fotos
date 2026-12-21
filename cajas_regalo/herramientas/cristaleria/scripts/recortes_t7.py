"""Recortes de la séptima vuelta (21/12/2026, tarde). Correr desde la carpeta de trabajo (work/prod).
Uso: python3 -I recortes_t7.py

Santiago revisó la sexta vuelta el 21/12 a las 15:40:
- Vino para dos: "CORREJI LA COPA, QUEDO COMO MOVIDA EL CUERPO". En la copa de vino (211470057b) solo se había
  reemplazado, fila por fila, lo que tapaba la copa vacía: arriba a la izquierda quedaba un escalón entre lo original
  (con el brillo blanco del borde) y el espejo. Ahora la mitad izquierda entera es el espejo de la derecha, de arriba
  abajo, y solo el logo queda como estaba.
- Vermut para dos: "CORREJI LA BASE DE LA BOTELLA ESTA COMO COMIDA". En el recorte de la botella de La Fuerza
  (197073515) el talón derecho estaba comido, con puntitos blancos, y el fondo terminaba en punta. Ahora el contorno de
  abajo a la derecha es el espejo del de la izquierda, y el color sigue el reflejo oscuro del costado derecho.
"""
import cv2, numpy as np


def runs(row, thr):
    idx = np.where(row > thr)[0]
    if not len(idx): return []
    return [(int(q[0]), int(q[-1])) for q in np.split(idx, np.where(np.diff(idx) > 2)[0] + 1)]


def espejo_fila(src_row, x_from, x_to, c):
    xs = np.arange(x_from, x_to + 1, dtype=np.float32); xm = 2 * c - xs; w = src_row.shape[0]
    out = np.zeros((len(xs), src_row.shape[1]), np.float32); ok = (xm >= 0) & (xm <= w - 1)
    for ch in range(src_row.shape[1]):
        out[ok, ch] = np.interp(xm[ok], np.arange(w, dtype=np.float32), src_row[:, ch])
    return out


def recortar(im):
    ys, xs = np.where(im[..., 3] > 3)
    return im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def copa_vino(png_in, png_out, cb=413.5, logo=(60, 139, 374), copa_hasta=540, fin=980):
    """La copa de atrás de la foto de la Rona Solo, entera: mitad derecha original y mitad izquierda en espejo,
    de arriba abajo (sin escalones). En las filas del logo, desde x=374 queda lo original."""
    im = cv2.imread(png_in, cv2.IMREAD_UNCHANGED).astype(np.float32)
    h, w = im.shape[:2]; a = im[..., 3]
    B = np.zeros_like(im)
    for y in range(min(h, fin + 1)):
        if y < copa_hasta:
            rr = [q for q in runs(a[y], 100) if q[1] > 240]
            if not rr or rr[-1][1] < cb: continue
            k = logo[2] if logo[0] <= y <= logo[1] else int(np.floor(cb))
            B[y, k:] = im[y, k:]
            B[y, :k] = espejo_fila(im[y], 0, k - 1, cb)
        else:   # tallo y pie: solo los tramos de la derecha, sin espejo (no los tapaba la otra copa)
            for q in runs(a[y], 60):
                if q[0] >= 240: B[y, max(q[0] - 2, 0):min(q[1] + 3, w)] = im[y, max(q[0] - 2, 0):min(q[1] + 3, w)]
    B = recortar(np.clip(B, 0, 255)); cv2.imwrite(png_out, B.astype(np.uint8))
    print(png_out, B.shape[1], 'x', B.shape[0])


def botella_base(png_in, png_out, y_ref=(1560, 1585), y0=1585, rampa=6):
    """El talon derecho de la botella, rehecho: el contorno de abajo a la derecha es el espejo del de la izquierda
    (que esta sano) y el color es el espejo de la izquierda corregido columna por columna con la diferencia que habia
    entre los dos lados justo arriba (y_ref), asi sigue el reflejo oscuro del costado derecho hasta el fondo y no
    queda escalon. Los puntitos blancos del talon desaparecen con el resto de lo comido."""
    im = cv2.imread(png_in, cv2.IMREAD_UNCHANGED).astype(np.float32)
    h, w = im.shape[:2]; a = im[..., 3]
    cs = []
    for y in range(*y_ref):
        idx = np.where(a[y] > 128)[0]; cs.append((idx[0] + idx[-1]) / 2)
    c = float(np.mean(cs))
    xs = np.arange(w, dtype=np.float32); xm = 2 * c - xs
    der = xs > c
    def espejo(y):
        fila = np.zeros((w, 4), np.float32); ok = (xm >= 0) & (xm <= w - 1)
        for ch in range(4):
            fila[ok, ch] = np.interp(xm[ok], xs, im[y, :, ch])
        return fila
    # diferencia de color derecha - espejo de la izquierda, promediada en las filas de referencia
    D = np.zeros((w, 3), np.float32); n = 0
    for y in range(*y_ref):
        D += im[y, :, :3] - espejo(y)[:, :3]; n += 1
    D /= n
    D = cv2.GaussianBlur(D.reshape(1, w, 3), (0, 0), sigmaX=2).reshape(w, 3)
    out = im.copy()
    for y in range(y0, h):
        m = espejo(y)
        t = min(1.0, (y - y0 + 1) / rampa)
        col = np.clip(m[:, :3] + D, 0, 255)
        out[y, der, :3] = im[y, der, :3] * (1 - t) + col[der] * t
        out[y, der, 3] = a[y, der] * (1 - t) + m[der, 3] * t
    out = recortar(np.clip(out, 0, 255)); cv2.imwrite(png_out, out.astype(np.uint8))
    print(png_out, out.shape[1], 'x', out.shape[0], 'eje', round(c, 2))


if __name__ == '__main__':
    copa_vino('work/prod/211470057.png', 'work/prod/211470057b2.png')
    botella_base('work/prod/197073515.png', 'work/prod/197073515b.png')
