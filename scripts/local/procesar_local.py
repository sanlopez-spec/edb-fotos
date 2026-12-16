"""Procesa las fotos del ZIP VII con las reglas de EDB (fondo blanco, 1280x1280, producto a ~85% de alto).

Uso: python3 -I procesar7.py <trabajos.csv> <salida_dir>
trabajos.csv: png,salida,modo,tol,reflejo,izq
  modo: blanco (fondo ya blanco) | norm (fondo parejo no blanco: se divide por el color del borde) | rembg
  tol: tolerancia del relleno del fondo (12 normal, 3 para productos claros)
  reflejo: 1 para recortar el reflejo de abajo
  izq: 1 para quedarse solo con el objeto de la izquierda
Escribe <salida_dir>/<salida> y <salida_dir>/_informe.csv
"""
import csv, os, sys
import numpy as np, cv2
from PIL import Image

LADO, ALTO, ANCHO = 1280, 1088, 1152
_rembg = None


def a_blanco(im):
    if im.mode in ("RGBA", "LA", "P", "PA"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg
    return im.convert("RGB")


def quitar_fondo(im):
    global _rembg
    if _rembg is None:
        from rembg import remove, new_session
        _rembg = (remove, new_session("isnet-general-use"))
    remove, ses = _rembg
    return remove(im, session=ses)


def normalizar(a):
    h, w = a.shape[:2]
    b = max(2, min(h, w) // 50)
    borde = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3), a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
    bg = np.median(borde, axis=0).astype(np.float32)
    lut = [np.clip(np.arange(256, dtype=np.float32) * (255.0 / max(c, 1)), 0, 255).astype(np.uint8) for c in bg]
    out = a.copy()
    for c in range(3):
        out[..., c] = cv2.LUT(a[..., c], lut[c])
    return out


def procesar(im, modo="blanco", tol=12, reflejo=False, izq=False, solo="", caja=""):
    nota = []
    if caja:
        x0c, y0c, x1c, y1c = [int(v) for v in caja.split(":")]
        im = a_blanco(im).crop((x0c, y0c, x1c, y1c))
        nota.append(f"recorte {caja}")
    if modo == "rembg":
        a = np.array(a_blanco(quitar_fondo(a_blanco(im))))
        nota.append("fondo quitado (rembg)")
    else:
        a = np.array(a_blanco(im))
        if modo == "norm":
            a = normalizar(a)
            nota.append("fondo normalizado")
    g = a.min(axis=2)
    h, w = g.shape
    mask = np.zeros((h + 2, w + 2), np.uint8)
    tmp = a.copy()
    semillas = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2),
                (w // 4, 0), (3 * w // 4, 0), (w // 4, h - 1), (3 * w // 4, h - 1), (0, h // 4), (0, 3 * h // 4), (w - 1, h // 4), (w - 1, 3 * h // 4)]
    for (x, y) in semillas:
        if g[y, x] >= 235 and mask[y + 1, x + 1] == 0:
            cv2.floodFill(tmp, mask, (x, y), (255, 255, 255), (tol, tol, tol), (tol, tol, tol),
                          cv2.FLOODFILL_FIXED_RANGE | 4 | (255 << 8))
    bgm = mask[1:-1, 1:-1] > 0
    a[bgm] = 255
    g = a.min(axis=2)
    obj = ((~bgm) & (g < 250)).astype(np.uint8)
    k = max(3, int(min(h, w) * 0.01))
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(obj, np.ones((k, k), np.uint8)))
    areas = st[1:, cv2.CC_STAT_AREA]
    big = areas.max()
    keep = [i + 1 for i, ar in enumerate(areas) if ar >= 0.15 * big]
    quitados = [i + 1 for i, ar in enumerate(areas) if ar < 0.15 * big and ar > 0.002 * big]
    if quitados:
        nota.append(f"{len(quitados)} manchas/logos sueltos borrados")
    if izq and not solo:
        solo = "izq"
    if solo and len(keep) > 1:
        if solo == "izq":
            keep = [min(keep, key=lambda i: st[i, cv2.CC_STAT_LEFT])]
        elif solo == "der":
            keep = [max(keep, key=lambda i: st[i, cv2.CC_STAT_LEFT] + st[i, cv2.CC_STAT_WIDTH])]
        elif solo == "mayor":
            keep = [max(keep, key=lambda i: st[i, cv2.CC_STAT_AREA])]
        nota.append(f"solo objeto {solo}")
    km = np.isin(lab, keep) & (obj > 0)
    dentro = np.zeros((h, w), np.uint8)
    for i in keep:
        pts = cv2.findNonZero(((lab == i) & (obj > 0)).astype(np.uint8))
        if pts is not None:
            cv2.fillConvexPoly(dentro, cv2.convexHull(pts), 1)
    a[dentro == 0] = 255
    ys, xs = np.where(km)
    y0, y1 = ys.min(), ys.max()
    if reflejo:
        strong = (km & (g < 170)).sum(axis=1).astype(float)
        mid = strong[y0 + int((y1 - y0) * 0.3):y0 + int((y1 - y0) * 0.8)]
        ref = np.median(mid) if len(mid) else 0
        if ref > 5:
            filas = np.where(strong[y0:y1 + 1] >= 0.2 * ref)[0]
            last = y0 + filas.max()
            if (y1 - last) > 0.03 * (y1 - y0):
                a[last + 1:, :] = 255
                y1 = last
                nota.append("reflejo recortado")
    ys, xs = np.where(km[:y1 + 1])
    x0, x1 = xs.min(), xs.max()
    crop = a[y0:y1 + 1, x0:x1 + 1]
    ch, cw = crop.shape[:2]
    s = min(ALTO / ch, ANCHO / cw)
    interp = cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA
    crop = cv2.resize(crop, (max(1, round(cw * s)), max(1, round(ch * s))), interpolation=interp)
    out = np.full((LADO, LADO, 3), 255, np.uint8)
    oy, ox = (LADO - crop.shape[0]) // 2, (LADO - crop.shape[1]) // 2
    out[oy:oy + crop.shape[0], ox:ox + crop.shape[1]] = crop
    return out, s, "; ".join(nota), (cw, ch)


def metricas(out):
    g = out.min(axis=2)
    m = g < 250
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    fuera = np.ones_like(m)
    fuera[max(0, y0 - 2):y1 + 3, max(0, x0 - 2):x1 + 3] = False
    blancos_ok = bool((g[fuera] >= 253).all())
    anchos = np.array([(np.ptp(np.where(m[y])[0]) + 1) if m[y].any() else 0 for y in range(y0, y1 + 1)])
    H = len(anchos)
    cuerpo = np.median(anchos[int(H * 0.55):int(H * 0.85)]) if H > 10 else anchos.max()
    base = anchos[-3:].mean()
    gris = cv2.cvtColor(out[y0:y1 + 1, x0:x1 + 1], cv2.COLOR_RGB2GRAY)
    nitidez = cv2.Laplacian(gris, cv2.CV_64F).var()
    return blancos_ok, round(float(base / max(cuerpo, 1)), 3), round(float(nitidez), 1), (int(x0), int(y0), int(x1), int(y1))


def main():
    trabajos, salida = sys.argv[1], sys.argv[2]
    os.makedirs(salida, exist_ok=True)
    filas = []
    for r in csv.DictReader(open(trabajos, encoding="utf-8")):
        try:
            im = Image.open(r["png"])
            im.load()
            out, s, nota, (cw, ch) = procesar(im, r.get("modo") or "blanco", int(r.get("tol") or 12),
                                             r.get("reflejo") == "1", r.get("izq") == "1",
                                             r.get("solo") or "", r.get("caja") or "")
            Image.fromarray(out).save(os.path.join(salida, r["salida"]), quality=92)
            bok, base, nit, bbox = metricas(out)
            filas.append([r["salida"], "ok", round(s, 2), f"{cw}x{ch}", bok, base, nit, bbox, nota])
        except Exception as e:
            filas.append([r["salida"], "error", "", "", "", "", "", "", f"{type(e).__name__}: {e}"[:160]])
    with open(os.path.join(salida, "_informe.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["salida", "estado", "escala", "producto_px", "blancos_ok", "base_vs_cuerpo", "nitidez", "bbox", "nota"])
        w.writerows(filas)
    for f in filas:
        print(*f, sep=" | ")


if __name__ == "__main__":
    main()
