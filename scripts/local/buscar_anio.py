"""Busca años (19xx/20xx) en fotos de vinos con tesseract, a varias escalas.
Uso: python3 -I buscar_anio.py <img1> [...]   -> imprime archivo, texto, caja (x0,y0,x1,y1) en coordenadas de la foto"""
import os, re, subprocess, sys, tempfile
import cv2

for p in sys.argv[1:]:
    im = cv2.imread(p)
    hallados = {}
    for esc in (2.0, 3.0):
        big = cv2.resize(im, None, fx=esc, fy=esc, interpolation=cv2.INTER_CUBIC)
        for variante, img in (("gris", cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)),
                              ("inv", 255 - cv2.cvtColor(big, cv2.COLOR_BGR2GRAY))):
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t:
                cv2.imwrite(t.name, img)
                for psm in ("11", "6"):
                    out = subprocess.run(["tesseract", t.name, "-", "--psm", psm, "tsv"], capture_output=True, text=True).stdout
                    for linea in out.splitlines()[1:]:
                        c = linea.split("\t")
                        if len(c) < 12:
                            continue
                        txt = c[11].strip()
                        m = re.search(r"(19[5-9]\d|20[0-2]\d)", txt)
                        if m and float(c[10]) > 20:
                            x, y, w, h = (int(int(v) / esc) for v in c[6:10])
                            clave = (m.group(1), x // 15, y // 15)
                            hallados[clave] = (m.group(1), txt, (x, y, x + w, y + h), variante, psm, esc)
            os.unlink(t.name)
    nombre = os.path.basename(p)
    if not hallados:
        print(nombre, "SIN AÑOS")
    for v in sorted(hallados.values(), key=lambda v: v[2][1]):
        print(nombre, v[0], repr(v[1]), v[2], v[3], v[4], v[5])
