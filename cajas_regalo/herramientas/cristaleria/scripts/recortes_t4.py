"""Recortes de la cuarta vuelta (19/12, 23 h). Correr desde la carpeta de trabajo (work/, src/).
Uso: python3 -I recortes_t4.py <repo de fotos> <scripts del repo>

- Britvic Ginger Beer 200 ml: de la foto que mando Santiago por chat (1024 x 1024, fondo blanco).
- La Goulue Tableta N2: recorte comun, de la foto del repo.
- Schlenkerla Helles: la unica foto que hay es de 512 px. Se parte de esa, se amplia una sola vez, se empareja el borde
  (el recorte anterior venia ondulado) y se le da nitidez.
"""
import sys, json, os, shutil, cv2, numpy as np
repo, scripts_repo = sys.argv[1], sys.argv[2]
sys.path.insert(0, scripts_repo)
from products import cutout

def suave(v, k_med=7, sigma=2.5):
    v = np.asarray(v, np.float32); n = len(v); r = k_med // 2
    med = np.array([np.median(v[max(0, i - r):min(n, i + r + 1)]) for i in range(n)], np.float32)
    return cv2.GaussianBlur(med.reshape(-1, 1), (1, 0), sigma, borderType=cv2.BORDER_REPLICATE).ravel()

def emparejar(png_in, png_out, nitidez=0.75, sigma_nit=1.6, adentro_px=1.0, k_med=7, sigma=2.5):
    """Silueta pareja (bordes izquierdo y derecho suavizados fila por fila, con antialias), sin borde blanco, y mascara de enfoque."""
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
    im = cv2.imread(src512)                                             # 512 x 512, la foto original de la tienda
    suavizada = cv2.bilateralFilter(im, 5, 14, 2)                       # baja el ruido del JPEG sin borrar las letras
    grande = cv2.resize(suavizada, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_LANCZOS4)
    tmp_jpg = out.replace('.png', '_amp.png'); cv2.imwrite(tmp_jpg, grande)
    tmp = out.replace('.png', '_base.png'); cutout(tmp_jpg, tmp)
    return emparejar(tmp, out, nitidez=1.0, sigma_nit=2.4, k_med=9, sigma=3.0)

res = {}
res['199428017'] = cutout('/mnt/user-data/uploads/f202f762-image.png', 'work/prod/199428017.png')
def tableta(src, out):
    """La foto del repo trae la caja de la tableta y, al lado, la barra envuelta. Queda solo la caja, sin la sombra clara que la rodea."""
    tmp = out.replace('.png', '_base.png'); cutout(src, tmp)
    im = cv2.imread(tmp, cv2.IMREAD_UNCHANGED)
    vacias = np.where(~(im[..., 3] > 40).any(0))[0]
    im = im[:, :vacias.min()]                                           # el componente de la izquierda: la caja
    h, w = im.shape[:2]; mn = im[..., :3].min(2)
    oscuro = (mn < 185) & (im[..., 3] > 128)                            # el carton bordo y sus letras doradas; la sombra es mas clara
    cuenta = oscuro.sum(1); tipico = np.median(cuenta[cuenta > 0])
    filas = np.where(cuenta > 0.85 * tipico)[0]; y0, y1 = filas.min(), filas.max()
    ys = np.arange(y0, y1 + 1)
    L = np.array([np.where(oscuro[y])[0].min() for y in ys], np.float32); R = np.array([np.where(oscuro[y])[0].max() + 1 for y in ys], np.float32)
    def recta(v):                                                       # los bordes de la caja son rectos: se ajusta una recta, sin los puntos sueltos
        ok = np.ones(len(v), bool)
        for _ in range(3):
            c = np.polyfit(ys[ok], v[ok], 1); d = np.abs(np.polyval(c, ys) - v); ok = d < max(2.0, 2.5 * d[ok].std())
        return np.polyval(c, ys)
    Ls, Rs = recta(L) + 0.8, recta(R) - 0.8
    xx = np.arange(w, dtype=np.float32)[None, :]
    a = np.zeros((h, w), np.float32)
    a[y0:y1 + 1] = np.clip(xx + 1 - Ls[:, None], 0, 1) * np.clip(Rs[:, None] - xx, 0, 1)
    a[y0] *= 0.5; a[y1] *= 0.5
    rgb = im[..., :3].copy()
    for k, y in enumerate(ys):                                          # el borde toma el color de mas adentro
        l, r = int(np.floor(Ls[k])), int(np.ceil(Rs[k]))
        rgb[y, max(l - 1, 0):l + 2] = rgb[y, l + 2]; rgb[y, r - 2:min(r + 1, w)] = rgb[y, r - 3]
    res = np.dstack([rgb, (a * 255).astype(np.uint8)])
    yy, xs = np.where(res[..., 3] > 0); res = res[yy.min():yy.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(out, res); return res.shape[1], res.shape[0]

res['97647763'] = tableta(f'{repo}/zipvi2/97647763_v1.jpg', 'work/prod/97647763.png')
if not os.path.exists('work/prod/361305921_v3vuelta.png'): shutil.copy('work/prod/361305921.png', 'work/prod/361305921_v3vuelta.png')
res['361305921'] = schlenkerla(f'{repo}/auditoria/primeras/361305921.jpg', 'work/prod/361305921.png')
ALTOS = {'199428017': 17.5, '97647763': 17.0, '361305921': 25.5}        # la Ginger Beer usa la misma botella que la Ginger Ale
med = json.load(open('work/medidas.json'))
for pid, (w, h) in res.items():
    a = ALTOS[pid]; antes = med.get(pid)
    med[pid] = {'alto': a, 'aspect': round(w / h, 4), 'ancho_cm': round(a * w / h, 2)}
    print(pid, (w, h), med[pid], '| antes:', antes)
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
