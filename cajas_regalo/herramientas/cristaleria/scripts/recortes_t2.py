"""Recortes de la segunda vuelta de boxes con cristaleria (19/12, tarde). Correr desde la carpeta de trabajo (work/, src/).
Uso: python3 -I recortes_t2.py <repo de fotos> <scripts del repo>
"""
import sys, json, cv2, numpy as np
repo, scripts_repo = sys.argv[1], sys.argv[2]
sys.path.insert(0, scripts_repo)
from products import cutout

def solido(alpha, corte_pie=False, umbral=100):
    m = (alpha > umbral).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    h, w = m.shape; inv = (1 - m).astype(np.uint8); pad = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(inv, pad, (0, 0), 2); m[inv == 1] = 1            # tapa los huecos de adentro
    if corte_pie:                                                    # saca el reflejo del piso, debajo del pie de la copa
        anchos = m.sum(1); ys = np.where(anchos > 0)[0]; y0, y1 = ys.min(), ys.max()
        zona = np.arange(int(y0 + 0.7 * (y1 - y0)), y1 + 1)
        ypie = zona[np.argmax(anchos[zona])]; wpie = anchos[ypie]
        for y in range(ypie, y1 + 1):
            if anchos[y] < 0.5 * wpie: m[y:] = 0; break
    return m

def guardar(rgb, m, out, erosion=1, blur=1.0):
    if erosion: m = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=erosion)
    a = cv2.GaussianBlur((m * 255).astype(np.uint8), (0, 0), blur)
    ys, xs = np.where(a > 0); box = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(out, np.dstack([rgb, a])[box]); im = cv2.imread(out, cv2.IMREAD_UNCHANGED)
    return im.shape[1], im.shape[0]

def de_rembg(nombre, pid, erosion=1, **kw):
    rg = cv2.imread(f'src/{nombre}_rembg.png', cv2.IMREAD_UNCHANGED); rgb = cv2.imread(f'src/{nombre}_rgb.png')
    return guardar(rgb, solido(rg[..., 3], **kw), f'work/prod/{pid}.png', erosion=erosion)

def botella_con_estuche(src, pid, y_cuello=(0.02, 0.16)):
    """Botella parada delante de su estuche (Cruzat Millesime): el borde derecho se pierde contra el estuche,
    asi que la silueta se arma espejando el borde izquierdo sobre el eje del cuello."""
    im = cv2.imread(src); mn = im.min(2); fg = (mn < 246).astype(np.uint8)
    ys = np.where(fg.any(1))[0]; y0, y1 = ys.min(), ys.max(); h = y1 - y0
    izq = np.array([np.argmax(fg[y]) if fg[y].any() else -1 for y in range(im.shape[0])])
    ejes = []
    for y in range(int(y0 + y_cuello[0] * h), int(y0 + y_cuello[1] * h)):           # en el cuello la botella esta sola
        xs = np.where(fg[y])[0]
        if len(xs) == 0: continue
        cortes = np.where(np.diff(xs) > 3)[0]; fin = xs[cortes[0]] if len(cortes) else xs[-1]
        ejes.append((xs[0] + fin) / 2)
    eje = float(np.median(ejes)); m = np.zeros_like(fg)
    for y in range(y0, y1 + 1):
        if izq[y] < 0 or izq[y] > eje: continue
        m[y, izq[y]:int(round(2 * eje - izq[y])) + 1] = 1
    # la base: hasta la ultima fila donde la botella tiene mas de un tercio de su ancho maximo
    anchos = m.sum(1); amax = anchos.max(); filas = np.where(anchos > amax / 3)[0]; m[filas.max() + 1:] = 0
    print('  eje', round(eje, 1), 'ancho max', int(amax))
    return guardar(im, m, f'work/prod/{pid}.png')

res = {}
# botellas con fondo blanco
for pid, src in {'90645807': 'normalizado/2481-L.jpg', '361305878': 'zipv/361305878_v1.jpg', '361306244': 'zipvi_ex/361306244_v2.jpg',
                 '361305921': 'normalizado/4600-C.jpg', '361305595': 'zip8/361305595_v1.jpg', '361306251': 'zipv/361306251_v1.jpg',
                 '113602519': 'zipvi/113602519_v1.jpg', '388491465': 'zip7/388491465_v1.jpg'}.items():
    res[pid] = cutout(f'{repo}/{src}', f'work/prod/{pid}.png')
res['102802726'] = botella_con_estuche(f'{repo}/zip8/102802726_v1.jpg', '102802726')
# botella transparente y vasos: silueta del recorte automatico
res['388491479'] = de_rembg('beefeater0', '388491479')
res['361305692'] = de_rembg('pinta', '361305692')
res['389012181'] = de_rembg('conico', '389012181', corte_pie=True)
# botella de La Fuerza, de la foto que mando Santiago (500 x 500, fondo gris): recorte automatico a 4x
res['197073515'] = de_rembg('lafuerza_bot', '197073515', erosion=3)
# medidas: alto en cm. Los estimados se anotan en el traspaso.
ALTOS = {'90645807': 24.0, '361305878': 31.0, '361306244': 30.5, '361305921': 25.5, '361305595': 31.5, '361306251': 31.0,
         '113602519': 17.5, '388491465': 30.0, '102802726': 31.0, '388491479': 25.5, '361305692': 15.0, '389012181': 22.0,
         '197073515': 31.0}
med = json.load(open('work/medidas.json'))
for pid, (w, h) in res.items():
    a = ALTOS[pid]; med[pid] = {'alto': a, 'aspect': round(w / h, 4), 'ancho_cm': round(a * w / h, 2)}
    print(pid, (w, h), med[pid])
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
