"""Arma boxes.json y las miniaturas de producto para la pagina de propuestas.
Uso: python3 -I armar_datos.py <json de la tienda> <repo de fotos> <carpeta de salida> <texto fecha stock>
"""
import sys, json, os
from PIL import Image
import numpy as np

tienda_json, repo, out, fecha_stock = sys.argv[1:5]
T = {}
for p in json.load(open(tienda_json, encoding="utf-8"))["products"]:
    v = p["variants"][0]
    T[p["id"]] = dict(precio=int(float(v["price"]["amount"])), stock=v.get("stock"), sku=v.get("sku"),
                      visible=p.get("published"), fotos=p.get("image_count"), nombre_tienda=p["name"])

# id -> (nombre a mostrar, foto en el repo o None, es_caja)
P = {
 "37148159": ("Fernet Branca 750 ml", "normalizado/0592-L.jpg"),
 "198877842": ("Vaso Ferchetto 800 ml", "zipvi2/198877842_v1.jpg"),
 "36887759": ("Jack Daniel's 750 ml", "zipv/36887759_v1.jpg"),
 "197073424": ("Vaso Jack Daniel's", "zipvi2/197073424_v1.jpg"),
 "36786209": ("DV Catena Cabernet-Malbec", "sinanada/0456-V.jpg"),
 "211470057": ("Copa Rona Solo 450 ml", "zipvi2/211470057_v1.jpg"),
 "197031785": ("Salentein Primus Malbec", "normalizado/3501-V.jpg"),
 "389012191": ("Copa Rona Ballet 740 ml", "zip8/389012191.jpg"),
 "388491014": ("Duvel", "zip7/388491014_v1.jpg"),
 "388491153": ("La Chouffe", "zip7/388491153_v1.jpg"),
 "388490991": ("Chimay Tripel", "zip7/388490991_v1.jpg"),
 "389012187": ("Copa Rona Craft Beer 540 ml", "zip8/389012187.jpg"),
 "197073351": ("Chivas 12 años 700 ml", "normalizado/0674-L.jpg"),
 "205257710": ("Vaso Chivas", None),
 "197073515": ("Vermouth La Fuerza 750 ml", "normalizado/3222-L.jpg"),
 "388491451": ("Vaso de vermut La Fuerza", None),
 "37148175": ("Beefeater 700 ml", "zipvi/37148175_v1.jpg"),
 "197031379": ("Copón Beefeater", "zipvi2/197031379_v1.jpg"),
 "361305785": ("Tónica Britvic 200 ml", "normalizado/2403-O.jpg"),
 "58651414": ("Santa Teresa Añejo", "zipvi_ex/58651414_v2.jpg"),
 "361305486": ("Vaso largo Santa Teresa", None),
 "58651551": ("Fireball 750 ml", "zipvi_ex/58651551_v2.jpg"),
 "197541226": ("Chupito Fireball", "zip8/197541226.jpg"),
 "361305649": ("Caja x2 Botellas", "sueltas/361305649_v1.jpg"),
 "361305650": ("Caja Vinos", "sueltas/361305650_v1.jpg"),
 "361305653": ("Caja Maletín", "sueltas/361305653_v1.jpg"),
 "361305652": ("Caja Gin / Cervezas", None),
}
CAJAS = {"361305649": "x2 Botellas", "361305650": "Vinos (3 divisiones)", "361305653": "Maletín", "361305652": "Gin / Cervezas"}

def mini(src, dst, lado=400):
    im = Image.open(src).convert("RGB")
    a = np.array(im.convert("L")) < 246
    ys, xs = np.where(a)
    im = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    m = int(lado * 0.07)
    im.thumbnail((lado - 2 * m, lado - 2 * m), Image.LANCZOS)
    bg = Image.new("RGB", (lado, lado), (255, 255, 255))
    bg.paste(im, ((lado - im.width) // 2, (lado - im.height) // 2))
    bg.save(dst, quality=84)

os.makedirs(os.path.join(out, "img"), exist_ok=True)
for pid, (nom, foto) in P.items():
    if foto:
        mini(os.path.join(repo, foto), os.path.join(out, "img", pid + ".jpg"))

SI_NO = ["Sí", "No"]
def entra(texto, nota=None):
    q = {"id": "entra", "tipo": "opcion", "texto": texto, "opciones": SI_NO}
    if nota: q["nota"] = nota
    return q
def alto(que):
    return {"id": "alto", "tipo": "cm", "texto": "Alto " + que}

# (id, nombre, idea, [(pid, cant)], estado, tope esperado (pids), texto del tope, dato, preguntas)
def alto_est(que, usado, botella=None):
    """Pregunta por el alto de un vaso o copa que en la foto va con una medida estimada. Si la botella también va estimada, se avisa acá."""
    if botella:
        nota = "En la foto usé " + usado + " cm para " + que.replace("del ", "el ").replace("de la ", "la ") + " y " + botella + " cm para la botella, las dos medidas a ojo. Con las reales ajusto la proporción."
    else:
        nota = "En la foto usé " + usado + " cm, a ojo. Con la medida real ajusto la proporción."
    return {"id": "alto", "tipo": "cm", "texto": "Alto " + que, "nota": nota}
DEF = [
 ("t1-fernet", "Box Fernet",
  "El ritual argentino: Fernet Branca y el vaso con forma de botella cortada. El Branca 750 es el destilado más vendido de la tienda online.",
  [("37148159", 1), ("198877842", 2), ("361305649", 1)], "armada", {"198877842"}, "los vasos Ferchetto", None,
  [entra("¿Entran los 2 Ferchetto apilados al lado de la botella, en la caja x2?", "Por medidas, sí: ocupan 29 cm de alto y 16,5 de ancho.")]),
 ("t1-tennessee", "Box Tennessee",
  "El whiskey americano con sus vasos. Se suma a Scotch, Whisky irlandés y Single malt.",
  [("36887759", 1), ("197073424", 2), ("361305649", 1)], "armada", {"197073424"}, "los vasos",
  "Ya vendés el estuche oficial con 1 vaso a $64.000. Esta box sale $14.500 más, con dos vasos y la caja EDB.",
  [entra("¿Entran los 2 vasos y la botella en la caja x2?"), alto_est("del vaso", "9,3", "25")]),
 ("t1-vino", "Box Vino para dos",
  "El tinto más vendido de la tienda online con dos copas que sirven para todo. La hermana de Brindis para dos.",
  [("36786209", 1), ("211470057", 2), ("361305650", 1)], "armada", {"36786209"}, "el vino", None,
  [entra("¿Entra una Rona Solo en cada división de la caja Vinos, con la botella al medio?"),
   {"id": "precio", "tipo": "opcion", "texto": "Los $10.500 de la Rona Solo, ¿son por copa o por el par?", "opciones": ["Por copa", "Por el par"],
    "nota": "Calculé por copa. Si es por el par, la box queda en $34.000."}]),
 ("t1-malbec", "Box Gran Malbec",
  "El Malbec más alto de Salentein en una copa grande, de 740 ml, para que se abra.",
  [("197031785", 1), ("389012191", 2), ("361305650", 1)], "armada", {"197031785", "389012191"}, "el vino y las copas",
  "En la foto, la copa va con su alto real (28 cm) y la botella con 31 cm, a ojo. Si la proporción no te cierra, decímelo en Sugerencia.",
  [entra("¿Entra la Ballet en una división de la caja Vinos?", "La copa mide 28 x 10 cm y la división, 10: es la que más dudo. Si no entra, va al Maletín y queda en $102.500.")]),
 ("t1-rubias", "Box Rubias belgas",
  "Tres rubias fuertes de Bélgica en la copa tulipa, que les sostiene la espuma.",
  [("388491014", 1), ("388491153", 1), ("388490991", 1), ("389012187", 2), ("361305653", 1)], "armada", {"389012187"}, "las copas", None,
  [entra("¿Entran los 3 porrones y las 2 copas en el Maletín?"), alto_est("de la copa", "17"),
   {"id": "foto_copa", "tipo": "opcion", "texto": "La foto que tengo de la copa está servida con cerveza.", "opciones": ["Usala así", "Te mando una vacía"]}]),
 ("t1-vermut", "Box Vermut para dos",
  "Vermut La Fuerza con sus vasos, para servir con hielo y soda.",
  [("197073515", 1), ("388491451", 2), ("361305649", 1)], "armada", {"388491451"}, "los vasos",
  "El vaso sale de la foto que mandaste: es chica y está servida, así que se ve un poco menos nítido que la botella. En la tienda el vaso sigue oculto y sin foto.",
  [{"id": "foto_vaso", "tipo": "opcion", "texto": "La foto del vaso, ¿sirve así?", "opciones": ["Sirve así", "Te mando otra"]},
   entra("¿Entran los 2 vasos y la botella en la caja x2?"), alto_est("del vaso", "11,5")]),
 ("t1-fireball", "Box Fireball",
  "Whisky con canela para tomar bien frío, con cuatro chupitos de la marca.",
  [("58651551", 1), ("197541226", 4), ("361305649", 1)], "armada", {"197541226"}, "los chupitos", None,
  [entra("¿Entran los 4 chupitos y la botella en la caja x2?"), alto_est("del chupito", "6", "25,5")]),
]
SUP = []
ESTADOS = {"armada": "Con foto armada", "lista": "Lista para foto", "foto": "Falta la foto del vaso", "caja": "Espera la caja"}

def armar(defs, n0):
    res = []
    for k, (bid, nombre, idea, comps, est, tope_ok, tope_txt, dato, pregs) in enumerate(defs):
        items, total, arm, lim, caja = [], 0, None, set(), ""
        for pid, q in comps:
            t = T[pid]; nom, foto = P[pid]
            total += t["precio"] * q
            if pid in CAJAS: caja = CAJAS[pid]
            if t["stock"] is not None:
                a = t["stock"] // q
                if arm is None or a < arm: arm, lim = a, {pid}
                elif a == arm: lim.add(pid)
            items.append({"pid": pid, "sku": t["sku"], "nombre": nom, "cant": q, "precio": t["precio"], "stock": t["stock"],
                          "img": ("img/" + pid + ".jpg") if foto or os.path.exists(os.path.join(out, "img", pid + ".jpg")) else None, "caja": pid in CAJAS})   # sin foto en el repo vale una miniatura hecha a mano en img/
        assert lim <= tope_ok or lim == tope_ok, (bid, lim, tope_ok)
        foto = "fotos/" + bid + ".jpg"
        res.append({"id": bid, "n": n0 + k, "nombre": nombre, "idea": idea, "caja": caja, "foto": foto if os.path.exists(os.path.join(out, foto)) else None,
                    "estado": est, "estado_txt": ESTADOS[est], "items": items, "total": total, "arman": arm,
                    "tope": tope_txt, "dato": dato, "preguntas": pregs})
    return res

prop = armar(DEF, 1)
sup = armar(SUP, len(prop) + 1)
data = {"rondas": [{"id": "t1", "titulo": "Boxes con copas y vasos", "fecha": "19/12/2026",
        "nota": fecha_stock,
        "grupos": [{"titulo": "Propuestas", "boxes": prop}] + ([{"titulo": "Suplentes", "nota": "Por si bajás alguna de las de arriba.", "boxes": sup}] if sup else [])}]}
with open(os.path.join(out, "boxes.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
for b in prop + sup:
    print(f'{b["n"]:>2} {b["nombre"]:<22} {b["caja"]:<22} ${b["total"]:>7,}  arman {b["arman"]:>2}  ({b["tope"]})'.replace(",", "."))
print("estuche JD:", T["361306187"])
print(sorted(os.listdir(os.path.join(out, "img"))), sum(os.path.getsize(os.path.join(out, "img", f)) for f in os.listdir(os.path.join(out, "img"))))
