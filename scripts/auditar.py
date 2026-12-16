"""Audita las fotos de todos los productos publicados de estaciondebebidas.com.

Lee el sitemap de la tienda, abre cada página de producto y anota:
id, código (SKU), nombre, cantidad de fotos, primera imagen, si la primera es
una foto nueva (archivo con nombre = código), si la botella está cortada
(el objeto toca un borde de la imagen) y si la foto nueva está repetida.
Resultado: auditoria/catalogo.csv y auditoria/_cortadas_N.jpg (hojas de revisión).
# 08/12: corrida para revisar bases cortadas en vinos y espumantes (ver corte.py en el chat).
# 16/12: también cuenta como nueva la foto con nombre = ID de Tiendanube (lotes zip8, zipv, zipvi, zip7, sueltas, santi12).
"""
import csv, io, json, os, re, html
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
from PIL import Image, ImageDraw

BASE = "https://www.estaciondebebidas.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"}
S = requests.Session(); S.headers.update(UA)
FONDO = {}


def locs(url):
    try:
        t = S.get(url, timeout=60).text
    except Exception as e:
        print("error sitemap", url, e); return []
    return [html.unescape(x) for x in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", t)]


def urls_productos():
    out, vistos, cola = [], set(), [BASE + "/sitemap.xml"]
    while cola:
        u = cola.pop()
        if u in vistos: continue
        vistos.add(u)
        for l in locs(u):
            if l.endswith(".xml"): cola.append(l)
            elif "/productos/" in l: out.append(l)
    return sorted(set(out))


def imagenes(t):
    # archivos de imagen de producto de la galería, en orden, sin repetir
    vis, res = set(), []
    for m in re.finditer(r"(?:https?:)?//[^\"'\s]*mitiendanube\.com/stores/[0-9/]+/products/([^\"'\s]+?)-(?:\d+|1024|640|480|320|240|100)-\d+\.(?:jpg|jpeg|png|webp)", t):
        f = m.group(1)
        if f not in vis:
            vis.add(f); res.append((f, m.group(0) if m.group(0).startswith("http") else "https:" + m.group(0)))
    return res


# Fotos nuevas subidas desde este repo: nombre = código (0445-v), código con sufijo (0445-vb, 0445-v_v2),
# ID de Tiendanube (388491630_v1, 58651407c_v1) o ID con "z" adelante (z102802734). Después Tiendanube agrega "-<hash>".
NUEVA = re.compile(r"^(?:z?\d{8,10}[bc]?(?:_v\d+)?|\d{4}-[a-z][bc]?(?:_v\d+)?)-[0-9a-f]{16,}$")


def es_foto_nueva(f, codl=""):
    f = f.lower()
    return bool((codl and f.startswith(codl + "-")) or NUEVA.match(f))


def cortada(url):
    try:
        u = re.sub(r"-\d+-\d+\.(jpg|jpeg|png|webp)$", r"-640-0.\1", url)
        im = Image.open(io.BytesIO(S.get(u, timeout=60).content)).convert("L")
        a = np.asarray(im)
        h, w = a.shape
        borde = np.concatenate([a[:3].ravel(), a[-3:].ravel(), a[:, :3].ravel(), a[:, -3:].ravel()])
        frac = float((borde > 240).mean())
        FONDO[url] = round(frac, 3)
        if frac < 0.85:
            return "", "fondo no blanco"
        m = a < 232
        lados = []
        if m[:2].mean() > 0.01: lados.append("arriba")
        if m[-2:].mean() > 0.01: lados.append("abajo")
        if m[:, :2].mean() > 0.01: lados.append("izquierda")
        if m[:, -2:].mean() > 0.01: lados.append("derecha")
        return ("si" if lados else "no"), ",".join(lados)
    except Exception as e:
        return "", f"error {e}"[:80]


def leer(url):
    import time
    t = ""
    for intento in range(6):
        try:
            r = S.get(url, timeout=60); t = r.text
            if "LS.product" in t: break
        except Exception as e:
            t = ""
        time.sleep(3 * (intento + 1))
    if "LS.product" not in t:
        return {"url": url, "error": "pagina sin datos (bloqueo o error)"}
    dec = lambda x: json.loads('"' + x + '"') if x else ""
    pid = re.search(r"LS\.product\s*=\s*\{\s*id\s*:\s*(\d+)", t)
    nombre = re.search(r"LS\.product\s*=\s*\{\s*id\s*:\s*\d+,\s*name\s*:\s*'((?:[^'\\]|\\.)*)'", t)
    sku = re.search(r'LS\.variants\s*=\s*\[\{.*?"sku":"((?:[^"\\]|\\.)*)"', t, re.S)
    cant = re.search(r'data-product-images-amount="(\d+)"', t)
    slides = re.findall(r'js-product-slide[^"]*"[^>]*data-image-position="\d+">\s*<a href="([^"]+)"', t)
    vis, imgs = set(), []
    for h in slides:
        f = re.search(r"/products/(.+?)-\d+-\d+\.\w+$", h)
        f = f.group(1) if f else h
        if f not in vis: vis.add(f); imgs.append((f, ("https:" + h) if h.startswith("//") else h))
    if not imgs:
        og = re.search(r'og:image" content="([^"]+)"', t)
        if og and "/products/" in og.group(1):
            f = re.search(r"/products/(.+?)-\d+-\d+\.\w+$", og.group(1))
            imgs = [(f.group(1) if f else og.group(1), og.group(1))]
    cod = dec(sku.group(1)) if sku else ""
    codl = cod.lower()
    nuevas = [f for f, _ in imgs if es_foto_nueva(f, codl)]
    primera = imgs[0] if imgs else ("", "")
    es_nueva = bool(primera[0]) and es_foto_nueva(primera[0], codl)
    c, lados = cortada(primera[1]) if primera[1] else ("", "")
    fb = FONDO.get(primera[1], "")
    return {"fondo_blanco": fb, "url": url, "id": pid.group(1) if pid else "", "codigo": cod,
            "nombre": dec(nombre.group(1)) if nombre else "", "fotos": int(cant.group(1)) if cant else len(imgs),
            "primera": primera[1], "primera_nueva": "si" if es_nueva else "no",
            "fotos_nuevas": len(nuevas), "cortada": c, "detalle": lados, "error": ""}


def guardar_primera(f):
    """Guarda la primera foto (máx. 512 px) en auditoria/primeras/<id>.jpg y anota su tamaño original."""
    u = f.get("primera") or ""
    if not u or not f.get("id") or "no-photo" in u: return
    try:
        u = re.sub(r"-\d+-\d+\.(jpg|jpeg|png|webp)$", r"-1024-1024.\1", u)
        im = Image.open(io.BytesIO(S.get(u, timeout=60).content))
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
        im = im.convert("RGB")
        f["tam"] = f"{im.size[0]}x{im.size[1]}"
        im.thumbnail((512, 512), Image.LANCZOS)
        im.save(f"auditoria/primeras/{f["id"]}.jpg", quality=93)
    except Exception as e:
        f["tam"] = f"error {e}"[:60]


def main():
    os.makedirs("auditoria", exist_ok=True)
    os.makedirs("auditoria/primeras", exist_ok=True)
    us = urls_productos()
    print(len(us), "productos en el sitemap")
    with ThreadPoolExecutor(2) as ex:
        filas = list(ex.map(leer, us))
        list(ex.map(guardar_primera, filas))
    os.makedirs("auditoria", exist_ok=True)
    campos = ["id", "codigo", "nombre", "fotos", "primera_nueva", "fotos_nuevas", "cortada", "detalle", "fondo_blanco", "primera", "tam", "url", "error"]
    with open("auditoria/catalogo.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, extrasaction="ignore"); w.writeheader()
        for f in filas: w.writerow({k: f.get(k, "") for k in campos})
    cort = [f for f in filas if f.get("cortada") == "si"]
    T = 240
    for n in range(0, len(cort), 24):
        g = cort[n:n + 24]
        sh = Image.new("RGB", (8 * T, 3 * (T + 20)), (200, 200, 200)); dr = ImageDraw.Draw(sh)
        for i, f in enumerate(g):
            try:
                im = Image.open(io.BytesIO(S.get(f["primera"], timeout=60).content)).convert("RGB"); im.thumbnail((T - 4, T - 4))
                x, y = (i % 8) * T, (i // 8) * (T + 20)
                sh.paste(im, (x + 2, y + 2)); dr.text((x + 4, y + T + 2), f"{f['codigo']} {f['detalle']}"[:38], fill=(0, 0, 0))
            except Exception:
                pass
        sh.save(f"auditoria/_cortadas_{n // 24 + 1}.jpg", quality=85)
    print("listo:", len(filas), "productos,", len(cort), "posibles cortadas")


if __name__ == "__main__":
    main()
