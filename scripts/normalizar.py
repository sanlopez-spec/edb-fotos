"""Normalización uniforme de fotos de producto EDB.

Estándar:
- lienzo 1280x1280, fondo blanco puro (255), JPG calidad 95
- silueta del producto recortada con un modelo de segmentación (isnet), sin sombras ni halos
- producto escalado para ocupar exactamente 1088 px de alto (85 %), o 1152 px de ancho si es más ancho que alto
- centrado exacto horizontal y vertical
- niveles de tono ajustados con suavidad (negros y blancos del producto en un rango común)
"""
import numpy as np, cv2, onnxruntime as ort, os
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

LADO, ALTO, ANCHO = 1280, 1088, 1152
_ses = None


def isnet(im):
    global _ses
    if _ses is None:
        _ses = ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'), providers=['CPUExecutionProvider'])
    x = im.convert('RGB').resize((1024, 1024), Image.LANCZOS)
    x = np.asarray(x).astype(np.float32); x = x / max(x.max(), 1e-6)
    x = (x - 0.5) / 1.0
    x = x.transpose(2, 0, 1)[None]
    p = _ses.run(None, {_ses.get_inputs()[0].name: x})[0][:, 0]
    p = (p - p.min()) / max(p.max() - p.min(), 1e-6)
    m = Image.fromarray((p[0] * 255).astype(np.uint8)).resize(im.size, Image.LANCZOS)
    return np.asarray(m).astype(np.float32) / 255


def componentes(m, frac=0.12):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
    if n <= 1: return m
    ar = st[1:, cv2.CC_STAT_AREA]; big = ar.max()
    keep = [i + 1 for i, a in enumerate(ar) if a >= frac * big]
    return np.isin(lab, keep)


def normalizar(im, tono=True, modo='modelo'):
    """im: PIL RGB (ya sobre blanco). Devuelve (PIL 1280x1280, info)."""
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    h, w = a.shape[:2]
    al = isnet(im)
    mn = a.min(axis=2); sat = a.max(axis=2) - mn
    gx = cv2.Sobel(mn, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(mn, cv2.CV_32F, 0, 1, ksize=3)
    grad = np.hypot(gx, gy)
    core = componentes(al > 0.5)
    if modo == 'casco':
        # productos con estuche blanco: silueta = envolvente convexa de todo lo no blanco, unida a la del modelo
        nb = componentes((mn < 250) | core, 0.05)
        n_, lab_, _, _ = cv2.connectedComponentsWithStats(nb.astype(np.uint8))
        casco = np.zeros((h, w), np.uint8)
        for i in range(1, n_):
            pts = cv2.findNonZero((lab_ == i).astype(np.uint8))
            cv2.fillConvexPoly(casco, cv2.convexHull(pts), 1)
        core = casco > 0
    core = ndi.binary_fill_holes(core)
    ys, _ = np.where(core); cy0, cy1 = ys.min(), ys.max(); alto_c = cy1 - cy0
    # todo lo no blanco que el modelo dejó afuera: se analiza por zonas
    resto = (mn < 246) & ~core
    n, lab, st, cen = cv2.connectedComponentsWithStats(resto.astype(np.uint8), connectivity=8)
    cerca = ndi.binary_dilation(core, iterations=8)
    banda = np.zeros_like(core); banda[int(cy1 - 0.08 * alto_c):, :] = True
    sombra_px, recup_px = 0, 0
    agregar = np.zeros_like(core)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] < 30: continue
        z = lab == i
        top = st[i, cv2.CC_STAT_TOP]; bot = top + st[i, cv2.CC_STAT_HEIGHT]
        es_sombra = (sat[z].mean() < 22 and np.median(mn[z]) > 150 and np.percentile(grad[z], 90) < 60
                     and top > cy0 + 0.6 * alto_c and bot >= cy1 - 0.02 * alto_c)
        relleno = st[i, cv2.CC_STAT_AREA] / max(st[i, cv2.CC_STAT_WIDTH] * st[i, cv2.CC_STAT_HEIGHT], 1)
        es_halo = (st[i, cv2.CC_STAT_AREA] < 0.002 * h * w and np.median(mn[z]) > 225) or \
                  (relleno < 0.10 and np.median(mn[z]) > 220 and sat[z].mean() < 25)
        lejos_arriba = int((z & ~cerca & ~banda).sum())
        if (es_sombra or es_halo) and lejos_arriba < 800:
            sombra_px += int(z.sum())
        else:
            agregar |= z; recup_px += int(z.sum())
    core = ndi.binary_fill_holes(componentes(core | agregar))
    # base: lo claro y gris que sobresale a los costados del cuerpo en el 8 % inferior es sombra
    ys, xs = np.where(core); cy0, cy1 = ys.min(), ys.max(); alto_c = cy1 - cy0
    cuerpo = core[int(cy0 + 0.72 * alto_c):int(cy0 + 0.84 * alto_c)]
    cx = np.where(cuerpo.any(axis=0))[0]
    if len(cx):
        mx = int(0.02 * (cx.max() - cx.min()) + 3)
        fuera = np.ones_like(core); fuera[:, max(cx.min() - mx, 0):cx.max() + mx + 1] = False
        fuera[:int(cy1 - 0.14 * alto_c), :] = False
        quitar = core & fuera & (mn > 190) & (sat < 25) & (grad < 80)
        sombra_px += int(quitar.sum()); core = componentes(core & ~quitar)
    agregar &= core
    inter = ndi.binary_erosion(core, iterations=2)
    alpha = np.where(inter, 1.0, np.where(core, np.maximum(al, 0.6), 0.0))
    alpha = np.where(agregar & ~inter, 1.0, alpha)
    alpha = cv2.GaussianBlur(alpha.astype(np.float32), (3, 3), 0.7)
    sombra = sombra_px
    # tono
    info = {}
    if tono:
        lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[inter]
        lo, hi = np.percentile(lum, 0.5), np.percentile(lum, 99.5)
        nlo = min(lo, 12.0) if lo <= 30 else lo - min(lo - 12, 18)   # negros: bajar como mucho 18 niveles
        nhi = hi if hi >= 242 else min(244.0, hi * 1.15)             # blancos: subir hasta 15 %
        g = (nhi - nlo) / max(hi - lo, 1.0)
        a = np.clip((a - lo) * g + nlo, 0, 255)
        info.update(lo=round(float(lo)), hi=round(float(hi)), gan=round(float(g), 3))
    comp = a * alpha[..., None] + 255 * (1 - alpha[..., None])
    ys, xs = np.where(alpha > 0.5)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    crop = Image.fromarray(comp[y0:y1 + 1, x0:x1 + 1].round().astype(np.uint8))
    cw, ch = crop.size
    s = min(ALTO / ch, ANCHO / cw)
    nw, nh = max(1, round(cw * s)), max(1, round(ch * s))
    crop = crop.resize((nw, nh), Image.LANCZOS)
    if s > 1.05:
        crop = crop.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2))
    out = Image.new('RGB', (LADO, LADO), 'white')
    out.paste(crop, ((LADO - nw) // 2, (LADO - nh) // 2))
    # blanco puro fuera del producto (limpia restos de jpg)
    o = np.asarray(out).copy(); o[o.min(axis=2) >= 250] = 255
    info.update(escala=round(float(s), 3), sombra=sombra, recup=recup_px)
    return Image.fromarray(o), info
