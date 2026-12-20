"""Recortes de la tercera vuelta de boxes con cristaleria (19/12, noche). Correr desde la carpeta de trabajo (work/, src/).
Uso: python3 -I recortes_t3.py <repo de fotos> <scripts del repo>

- El Enemigo Malbec y Alma Negra Blanc de Blancs: recorte comun, de las fotos del repo.
- Yacochuya Malbec: la unica foto que hay es de 512 px, ampliada, con restos de una marca de agua en la base.
  Se limpia la base, se empareja el borde (venia escalonado) y se le da un poco de nitidez.
- Beefeater 0%: botella transparente fotografiada sobre blanco. Para pararla delante de la caja se hace una version
  "v" con el vidrio semitransparente y las etiquetas opacas.
"""
import sys, json, shutil, cv2, numpy as np
repo, scripts_repo = sys.argv[1], sys.argv[2]
sys.path.insert(0, scripts_repo)
from products import cutout

def suave(v, k_med=7, sigma=2.5):
    """Mediana + gaussiana sobre una serie por filas (bordes de la silueta)."""
    v = np.asarray(v, np.float32); n = len(v); r = k_med // 2
    med = np.array([np.median(v[max(0, i - r):min(n, i + r + 1)]) for i in range(n)], np.float32)
    return cv2.GaussianBlur(med.reshape(-1, 1), (1, 0), sigma, borderType=cv2.BORDER_REPLICATE).ravel()

def yacochuya(src, out):
    tmp = out.replace('.png', '_base.png'); cutout(src, tmp)
    im = cv2.imread(tmp, cv2.IMREAD_UNCHANGED); h, w = im.shape[:2]
    rgb = im[..., :3].copy(); m = (im[..., 3] > 128).astype(np.uint8); mn = rgb.min(2)
    # 1) base: en el ultimo 9 % la silueta es solo lo oscuro (afuera quedan las letras grises de la marca de agua)
    y_base = int(h * 0.91)
    for y in range(y_base, h):
        dk = np.where((mn[y] < 120) & (m[y] > 0))[0]
        if len(dk) < 0.5 * w: m[y] = 0; continue
        m[y, :dk[0]] = 0; m[y, dk[-1] + 1:] = 0
    ys = np.where(m.any(1))[0]; y0, y1 = ys.min(), ys.max()
    # 2) marca de agua adentro de la botella: la franja de la base se rellena con la fila de arriba (el cuerpo es parejo en vertical)
    ya, yb = int(h * 0.953), int(h * 0.984)
    fila = rgb[ya - 3:ya].astype(np.float32).mean(0)
    borde = rgb[yb + 1].astype(np.float32)
    for y in range(ya, yb + 1):
        t = max(0.0, (y - (yb - 6)) / 6.0)                       # las ultimas filas se funden con el canto de la base
        rgb[y] = np.clip(fila * (1 - t) + borde * t, 0, 255).astype(np.uint8)
    # 3) borde parejo: se suavizan los bordes izquierdo y derecho fila por fila y se dibuja la silueta con antialias
    L = np.zeros(h, np.float32); R = np.zeros(h, np.float32)
    for y in range(y0, y1 + 1):
        xs = np.where(m[y])[0]; L[y], R[y] = xs[0], xs[-1] + 1
    Ls, Rs = L.copy(), R.copy(); Ls[y0:y1 + 1] = suave(L[y0:y1 + 1]); Rs[y0:y1 + 1] = suave(R[y0:y1 + 1])
    Ls += 1.0; Rs -= 1.0                                           # un pixel hacia adentro: sin borde blanco
    xx = np.arange(w, dtype=np.float32)[None, :]
    a = np.clip(xx + 1 - Ls[:, None], 0, 1) * np.clip(Rs[:, None] - xx, 0, 1)
    a[:y0] = 0; a[y1 + 1:] = 0
    a[y0] *= 0.5; a[y1] *= 0.6                                     # arriba y abajo, medio pixel
    # 4) color del borde: los 3 px de cada lado toman el color de mas adentro (el original viene mezclado con el blanco del fondo)
    for y in range(y0, y1 + 1):
        l, r = int(np.floor(Ls[y])), int(np.ceil(Rs[y]))
        if r - l < 12: continue
        rgb[y, max(l - 1, 0):l + 3] = rgb[y, l + 3]; rgb[y, r - 3:min(r + 1, w)] = rgb[y, r - 4]
    # 5) nitidez: mascara de enfoque suave, solo adentro
    f = rgb.astype(np.float32); blur = cv2.GaussianBlur(f, (0, 0), 1.6)
    sharp = np.clip(f + 0.75 * (f - blur), 0, 255)
    adentro = cv2.erode((a > 0.99).astype(np.uint8), np.ones((5, 5), np.uint8))[..., None].astype(np.float32)
    rgb = (sharp * adentro + f * (1 - adentro)).astype(np.uint8)
    res = np.dstack([rgb, (a * 255).astype(np.uint8)])
    ys, xs = np.where(res[..., 3] > 0); res = res[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(out, res); return res.shape[1], res.shape[0]

def beefeater_vidrio(src_png, out, amin=0.6):
    """Vidrio semitransparente salvo las etiquetas de papel: asi el Beefeater 0% se puede parar delante de la caja."""
    im = cv2.imread(src_png, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0; h, w = im.shape[:2]
    lum = im[..., :3].min(2)
    t = np.clip((1.0 - lum) / 0.35, 0, 1); a = np.maximum(t, amin)
    opaco = np.zeros((h, w), np.float32)
    def caja(x0, x1, y0, y1): opaco[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 1
    caja(0.0, 1.0, 0.0, 0.178)          # tapa y cuello azul
    caja(0.150, 0.842, 0.328, 0.712)    # etiqueta principal (marco de lineas, Beefeater, Alcohol Free, 70 cl)
    caja(0.135, 0.865, 0.748, 0.816)    # etiqueta de abajo (0.0 % vol.)
    opaco = cv2.GaussianBlur(opaco, (0, 0), 1.2)
    a = np.maximum(a, opaco)
    out_im = im.copy(); aa = np.clip(a, 1e-3, 1)[..., None]
    out_im[..., :3] = np.clip((im[..., :3] - (1 - aa)) / aa, 0, 1)   # igual que glass_alpha de fuera4: sobre blanco queda identica
    out_im[..., 3] = im[..., 3] * a
    cv2.imwrite(out, (out_im * 255).round().astype(np.uint8)); return w, h

res = {}
res['197031219'] = cutout(f'{repo}/santi12/z197031219.jpg', 'work/prod/197031219.png')
res['37148356'] = cutout(f'{repo}/zip8/37148356_v1.jpg', 'work/prod/37148356.png')
import os
if not os.path.exists('work/prod/361306251_v2vuelta.png'): shutil.copy('work/prod/361306251.png', 'work/prod/361306251_v2vuelta.png')
res['361306251'] = yacochuya(f'{repo}/zipv/361306251_v1.jpg', 'work/prod/361306251.png')
res['388491479v'] = beefeater_vidrio('work/prod/388491479.png', 'work/prod/388491479v.png')
# medidas: alto en cm. El Enemigo Malbec es estimado; el Alma Negra ya estaba en medidas.json.
ALTOS = {'197031219': 30.5, '37148356': 31.0, '361306251': 31.0, '388491479v': 26.5}
med = json.load(open('work/medidas.json'))
for pid, (w, h) in res.items():
    a = ALTOS[pid]; med[pid] = {'alto': a, 'aspect': round(w / h, 4), 'ancho_cm': round(a * w / h, 2)}
    print(pid, (w, h), med[pid])
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
