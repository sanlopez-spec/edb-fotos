"""Recortes de la tanda 1 de boxes con cristaleria. Correr desde la carpeta de trabajo (work/, src/).
Uso: python3 -I recortes_t1.py <repo de fotos> <scripts del repo>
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

def de_rembg(nombre, pid, **kw):
    rg = cv2.imread(f'src/{nombre}_rembg.png', cv2.IMREAD_UNCHANGED); rgb = cv2.imread(f'src/{nombre}_rgb.png')
    return guardar(rgb, solido(rg[..., 3], **kw), f'work/prod/{pid}.png')

def por_filas(src, pid, thr, y_base=None):
    """Vidrio claro sobre blanco: en cada fila, de la primera a la ultima columna que no es blanco."""
    im = cv2.imread(src); mn = im.min(2); fg = (mn < thr).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(fg, np.ones((7, 7), np.uint8)), 8)
    fg[lab != 1 + np.argmax(st[1:, 4])] = 0
    if y_base: fg[y_base:] = 0
    m = np.zeros_like(fg)
    for y in np.where(fg.any(1))[0]:
        xs = np.where(fg[y])[0]; m[y, xs.min():xs.max() + 1] = 1
    return guardar(im, m, f'work/prod/{pid}.png')

res = {}
# botellas
for pid, src in {'37148159': 'normalizado/0592-L.jpg', '36887759': 'zipv/36887759_v1.jpg', '36786209': 'sinanada/0456-V.jpg',
                 '197031785': 'normalizado/3501-V.jpg', '197073515': 'normalizado/3222-L.jpg'}.items():
    res[pid] = cutout(f'{repo}/{src}', f'work/prod/{pid}.png')
res['58651551'] = de_rembg('fireball', '58651551')
# copas y vasos
res['198877842'] = de_rembg('ferchetto', '198877842')
res['197073424'] = de_rembg('vasojd', '197073424')
res['389012191'] = de_rembg('ballet', '389012191', corte_pie=True)
res['389012187'] = de_rembg('craft', '389012187', corte_pie=True)
res['388491451'] = de_rembg('lafuerza_vaso', '388491451')
res['197541226'] = por_filas(f'{repo}/zip8/197541226.jpg', '197541226', 247)
# medidas: alto real en cm (los estimados se avisan en la pagina)
ALTOS = {'37148159': 29.0, '36887759': 25.0, '36786209': 30.5, '197031785': 31.0, '197073515': 31.0, '58651551': 25.5,
         '198877842': 14.5, '197073424': 9.3, '389012191': 28.0, '389012187': 17.0, '388491451': 11.5, '197541226': 6.0}
med = json.load(open('work/medidas.json'))
for pid, (w, h) in res.items():
    a = ALTOS[pid]; med[pid] = {'alto': a, 'aspect': round(w / h, 4), 'ancho_cm': round(a * w / h, 2)}
    print(pid, (w, h), med[pid])
json.dump(med, open('work/medidas.json', 'w'), ensure_ascii=False, indent=1)
