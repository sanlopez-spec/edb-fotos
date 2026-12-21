"""Recortes de la sexta vuelta (21/12/2026). Correr desde la carpeta de trabajo (work/prod, src/).
Uso: python3 -I recortes_t6.py <scripts del repo>

Santiago revisó la quinta vuelta el 21/12 y pidió:
- Vino para dos: "MEJORA LA POSICION DE LAS COPAS, AHORA PARECE QUE ESTAN FLOTANDO". La foto de la Rona Solo trae las
  dos copas juntas, una detrás de la otra: la de atrás tiene el pie más arriba y sin sombra, y parece que flota. Se
  separan en dos copas sueltas (la vacía de adelante y la de atrás con vino), para pararlas cada una en el piso.
  Cada copa se completa con el espejo de su lado sano: la parte que tapaba la otra copa se reemplaza. Los logos quedan
  como están.
- Vermut para dos: "UNO DE LOS VASOS TIENE LA BASE CORTADA". En el recorte del vaso La Fuerza la base quedó despareja:
  le faltaba la parte derecha y abajo a la izquierda tenía un pedazo de la sombra de la mesa. La base se rehace con
  el espejo de su lado izquierdo y termina pareja, con las esquinas redondeadas.
- Alemana: "LA CERVEZA CAMBIALA POR UNA Schlenkerla MARZEN". Recorte de la Aecht Schlenkerla Rauchbier Märzen 500 ml
  (361305922), de la foto de la tienda de 512 px, igual que la Helles en la cuarta vuelta.
"""
import sys, cv2, numpy as np
scripts_repo = sys.argv[1]
sys.path.insert(0, scripts_repo)
from products import cutout


def runs(row, thr):
    idx = np.where(row > thr)[0]
    if not len(idx): return []
    return [(int(q[0]), int(q[-1])) for q in np.split(idx, np.where(np.diff(idx) > 2)[0] + 1)]


def espejo_fila(src_row, x_from, x_to, c):
    """Devuelve los píxeles de x_from..x_to (inclusive) tomados del espejo de src_row respecto de c (con interpolación)."""
    xs = np.arange(x_from, x_to + 1, dtype=np.float32)
    xm = 2 * c - xs
    w = src_row.shape[0]
    out = np.zeros((len(xs), src_row.shape[1]), np.float32)
    ok = (xm >= 0) & (xm <= w - 1)
    for ch in range(src_row.shape[1]):
        out[ok, ch] = np.interp(xm[ok], np.arange(w, dtype=np.float32), src_row[:, ch])
    return out


def recortar(im):
    ys, xs = np.where(im[..., 3] > 3)
    return im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def rona_separar(png_in, out_adelante, out_atras, cf=189.0, cb=413.5, logo_f=(137, 207, 225), fin_atras=980):
    im = cv2.imread(png_in, cv2.IMREAD_UNCHANGED).astype(np.float32)
    h, w = im.shape[:2]; a = im[..., 3]
    F = np.zeros_like(im); B = np.zeros_like(im)
    Rf = np.full(h, -1.0)
    # copa de adelante (izquierda, vacía): mitad izquierda original; la derecha, espejo de la izquierda
    for y in range(h):
        rr = runs(a[y], 100)
        rr = [q for q in rr if q[0] < 300]
        if not rr: continue
        lf = rr[0][0]
        if lf > cf: continue
        rf = 2 * cf - lf; Rf[y] = rf
        k = logo_f[2] if logo_f[0] - 3 <= y <= logo_f[1] + 3 else int(cf)
        F[y, :k + 1] = im[y, :k + 1]
        x1 = min(int(np.ceil(rf)) + 2, w - 1)
        if x1 > k: F[y, k + 1:x1 + 1] = espejo_fila(im[y], k + 1, x1, cf)
    # copa de atrás (derecha, con vino): mitad derecha original; lo que tapaba la de adelante, espejo de la derecha
    for y in range(min(h, fin_atras + 1)):
        rr = runs(a[y], 100)
        rr = [q for q in rr if q[1] > 240]
        if not rr: continue
        rb = rr[-1][1]
        if rb < cb: continue
        lb = 2 * cb - rb
        xb = int(np.ceil(Rf[y])) + 3 if Rf[y] > lb else int(np.floor(lb)) - 2
        xb = max(xb, 0)
        B[y, xb:rb + 1] = im[y, xb:rb + 1]
        x0 = max(int(np.floor(lb)) - 2, 0)
        if xb > x0: B[y, x0:xb] = espejo_fila(im[y], x0, xb - 1, cb)
    # en la zona del tallo y el pie, la copa de atrás son solo los tramos de la derecha (sin espejo)
    for y in range(540, min(h, fin_atras + 1)):
        rr = runs(a[y], 60)
        B[y] = 0
        for q in rr:
            if q[0] >= 240: B[y, max(q[0] - 2, 0):min(q[1] + 3, w)] = im[y, max(q[0] - 2, 0):min(q[1] + 3, w)]
    for out, L in ((out_adelante, F), (out_atras, B)):
        L = recortar(np.clip(L, 0, 255))
        cv2.imwrite(out, L.astype(np.uint8))
        print(out, L.shape[1], 'x', L.shape[0])


def vaso_base(png_in, png_out, y_ini=600, rampa=12, y_fin=654, radio=10):
    im = cv2.imread(png_in, cv2.IMREAD_UNCHANGED).astype(np.float32)
    h, w = im.shape[:2]; a = im[..., 3]
    cs = []
    for y in range(420, 600):
        idx = np.where(a[y] > 128)[0]; cs.append((idx[0] + idx[-1]) / 2)
    c = float(np.mean(cs))
    out = im.copy()
    for y in range(y_ini, h):
        if y > y_fin: out[y] = 0; continue
        nueva = np.zeros_like(im[y])
        k = int(np.floor(c))
        nueva[:k + 1] = im[y, :k + 1]
        nueva[k + 1:] = espejo_fila(im[y], k + 1, w - 1, c)
        t = min(1.0, (y - y_ini) / rampa)
        out[y] = im[y] * (1 - t) + nueva * t
    # esquinas de abajo redondeadas: el borde izquierdo de las últimas filas se curva hacia adentro, y el derecho igual
    idx = np.where(out[y_fin - radio, :, 3] > 128)[0]
    l0, r0 = idx[0], idx[-1]
    xx = np.arange(w, dtype=np.float32)
    for y in range(y_fin - radio, y_fin + 1):
        d = y - (y_fin - radio)
        entra = radio - np.sqrt(max(radio ** 2 - d ** 2, 0))
        m = np.clip(xx - (l0 + entra) + 1, 0, 1) * np.clip((r0 - entra) - xx + 1, 0, 1)
        out[y, :, 3] *= m
    out[y_fin, :, 3] *= 0.55
    out = recortar(np.clip(out, 0, 255))
    cv2.imwrite(png_out, out.astype(np.uint8))
    print(png_out, out.shape[1], 'x', out.shape[0], 'eje', round(c, 1))


# --- Märzen: lo mismo que la Helles en recortes_t4.py (foto de 512 px, ampliada una vez, borde parejo y nitidez) ---
def suave(v, k_med=7, sigma=2.5):
    v = np.asarray(v, np.float32); n = len(v); r = k_med // 2
    med = np.array([np.median(v[max(0, i - r):min(n, i + r + 1)]) for i in range(n)], np.float32)
    return cv2.GaussianBlur(med.reshape(-1, 1), (1, 0), sigma, borderType=cv2.BORDER_REPLICATE).ravel()


def emparejar(png_in, png_out, nitidez=0.75, sigma_nit=1.6, adentro_px=1.0, k_med=7, sigma=2.5):
    im = cv2.imread(png_in, cv2.IMREAD_UNCHANGED); h, w = im.shape[:2]
    rgb = im[..., :3].copy(); m = (im[..., 3] > 128).astype(np.uint8)
    ys = np.where(m.any(1))[0]; y0, y1 = ys.min(), ys.max()
    L = np.zeros(h, np.float32); R = np.zeros(h, np.float32)
    for y in range(y0, y1 + 1):
        xs = np.where(m[y])[0]; L[y], R[y] = xs[0], xs[-1] + 1
    Ls, Rs = L.copy(), R.copy()
    Ls[y0:y1 + 1] = suave(L[y0:y1 + 1], k_med, sigma); Rs[y0:y1 + 1] = suave(R[y0:y1 + 1], k_med, sigma)
    Ls += adentro_px; Rs -= adentro_px
    xx = np.arange(w, dtype=np.float32)[None, :]
    a = np.clip(xx + 1 - Ls[:, None], 0, 1) * np.clip(Rs[:, None] - xx, 0, 1)
    a[:y0] = 0; a[y1 + 1:] = 0; a[y0] *= 0.5; a[y1] *= 0.6
    for y in range(y0, y1 + 1):
        l, r = int(np.floor(Ls[y])), int(np.ceil(Rs[y]))
        if r - l < 12: continue
        rgb[y, max(l - 1, 0):l + 3] = rgb[y, l + 3]; rgb[y, r - 3:min(r + 1, w)] = rgb[y, r - 4]
    f = rgb.astype(np.float32); blur = cv2.GaussianBlur(f, (0, 0), sigma_nit)
    sharp = np.clip(f + nitidez * (f - blur), 0, 255)
    adentro = cv2.erode((a > 0.99).astype(np.uint8), np.ones((5, 5), np.uint8))[..., None].astype(np.float32)
    rgb = (sharp * adentro + f * (1 - adentro)).astype(np.uint8)
    res = np.dstack([rgb, (a * 255).astype(np.uint8)])
    ys, xs = np.where(res[..., 3] > 0); res = res[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(png_out, res); return res.shape[1], res.shape[0]


def schlenkerla(src512, out):
    im = cv2.imread(src512)
    suavizada = cv2.bilateralFilter(im, 5, 14, 2)
    grande = cv2.resize(suavizada, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_LANCZOS4)
    tmp_png = out.replace('.png', '_amp.png'); cv2.imwrite(tmp_png, grande)
    tmp = out.replace('.png', '_base.png'); cutout(tmp_png, tmp)
    r = emparejar(tmp, out, nitidez=1.0, sigma_nit=2.4, k_med=9, sigma=3.0)
    print(out, r)
    return r


if __name__ == '__main__':
    rona_separar('work/prod/211470057.png', 'work/prod/211470057f.png', 'work/prod/211470057b.png')
    vaso_base('work/prod/388491451.png', 'work/prod/388491451b.png')
    schlenkerla('src/361305922_512.jpg', 'work/prod/361305922.png')
