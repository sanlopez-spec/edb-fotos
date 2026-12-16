"""Empareja las fotos del ZIP VII con los productos nuevos de Dux y mide cada foto.

Uso: python3 -I emparejar.py <carpeta_fotos> <a_crear.csv> <creados_ids.csv> <salida_dir>
Escribe <salida_dir>/png/<id><sufijo>.png y <salida_dir>/emparejado.csv
"""
import csv, difflib, os, re, sys, unicodedata
import numpy as np
from PIL import Image

carpeta, a_crear, creados, salida = sys.argv[1:5]
os.makedirs(os.path.join(salida, "png"), exist_ok=True)


def norm(s):
    s = s.replace("#U00f1", "ñ").replace("#U00d1", "Ñ")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9%]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


ids = {r["sku"]: r["id"] for r in csv.DictReader(open(creados, encoding="utf-8"))}
prods = []
for r in csv.DictReader(open(a_crear, encoding="utf-8")):
    if r["codigo"] in ids and not r["nombre"].startswith("Kit de Regalo Ceresa"):
        prods.append((r["codigo"], r["nombre"], ids[r["codigo"]], r["categorias"]))
prods.append(("4379-O", "Dr Yannis Espuma Vegana para Tragos", "388510270", "Destilados > BItters"))
por_norm = {norm(n): (c, n, i, cat) for c, n, i, cat in prods}
ALIAS = {norm("LA GOULUE BARRA CHAMPAGNE"): norm("La Goulue Barra de Chocolate Champagne")}

filas = []
for f in sorted(os.listdir(carpeta)):
    base, ext = os.path.splitext(f)
    ext = ext.lower()
    n = norm(base)
    suf = ""
    m = re.match(r"^(.*) ([bc])$", n)
    if m and m.group(1) in por_norm:
        n, suf = m.group(1), m.group(2)
    n = ALIAS.get(n, n)
    hit = por_norm.get(n)
    cand = ""
    if not hit:
        best = difflib.get_close_matches(n, list(por_norm), n=3, cutoff=0.6)
        cand = " | ".join(por_norm[b][1] for b in best)
        if best and difflib.SequenceMatcher(None, n, best[0]).ratio() >= 0.93:
            hit = por_norm[best[0]]
    row = {"archivo": f, "ext": ext, "sufijo": suf, "codigo": "", "producto": "", "id": "", "categoria": "",
           "candidatos": cand, "w": "", "h": "", "borde_blanco": "", "obj_w": "", "obj_h": "", "toca": "", "png": ""}
    if hit:
        row.update(codigo=hit[0], producto=hit[1], id=hit[2], categoria=hit[3])
    if ext in (".jpg", ".jpeg", ".png", ".webp", ".avif"):
        try:
            im = Image.open(os.path.join(carpeta, f))
            im.load()
            if im.mode in ("RGBA", "LA", "P", "PA"):
                im = im.convert("RGBA")
                bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
                bg.alpha_composite(im)
                im = bg
            im = im.convert("RGB")
            a = np.asarray(im)
            h, w = a.shape[:2]
            b = max(2, min(h, w) // 50)
            borde = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3), a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
            bb = (borde.min(axis=1) >= 235).mean()
            g = a.min(axis=2)
            ys, xs = np.where(g < 240)
            if len(ys):
                y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
                toca = "".join(t for t, c in (("T", y0 <= 2), ("B", y1 >= h - 3), ("L", x0 <= 2), ("R", x1 >= w - 3)) if c)
                row.update(obj_w=x1 - x0 + 1, obj_h=y1 - y0 + 1, toca=toca)
            nombre = (row["id"] or "SIN_" + re.sub(r"[^A-Za-z0-9]+", "_", base)[:40]) + suf
            dst = os.path.join(salida, "png", nombre + ".png")
            im.save(dst)
            row.update(w=w, h=h, borde_blanco=round(float(bb), 3), png=os.path.basename(dst))
        except Exception as e:
            row["candidatos"] = f"ERROR {type(e).__name__}: {e}"[:120]
    filas.append(row)

with open(os.path.join(salida, "emparejado.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
    wr.writeheader()
    wr.writerows(filas)

sin = [r for r in filas if not r["id"]]
print("total", len(filas), "emparejadas", len(filas) - len(sin))
for r in sin:
    print("SIN PAREJA:", r["archivo"], "->", r["candidatos"])
dup = {}
for r in filas:
    if r["id"]:
        dup.setdefault((r["id"], r["sufijo"]), []).append(r["archivo"])
for k, v in dup.items():
    if len(v) > 1:
        print("DUPLICADO:", k, v)
