"""Tercera vuelta (19/12, noche): arma boxes.json y las miniaturas de producto para la pagina de propuestas.
Uso: python3 -I armar_datos3.py <json de la tienda> <repo de fotos> <carpeta de salida> <hora del stock, ej. "19:45">

Las siete que Santiago pidio cambiar van con id nuevo (t3-...) y sin marcar. Las tres aprobadas (Cordoba, Vermut para dos
y Tennessee) conservan su id, asi la pagina las sigue mostrando con el Va que ya tienen en la base.
"""
import sys, json, os
from PIL import Image
import numpy as np

tienda_json, repo, out, hora = sys.argv[1:5]
T = {}
for p in json.load(open(tienda_json, encoding="utf-8"))["products"]:
    v = p["variants"][0]
    T[p["id"]] = dict(precio=int(float(v["price"]["amount"])), stock=v.get("stock"), sku=v.get("sku"), visible=p.get("published"))

# id -> (nombre a mostrar, foto en el repo, o None si la miniatura sale de otro lado o no hay foto)
P = {
 "90645807": ("Fernet Buhero 700 ml", "normalizado/2481-L.jpg"),
 "198877842": ("Vaso Ferchetto 800 ml", "zipvi2/198877842_v1.jpg"),
 "36887759": ("Jack Daniel's 750 ml", "zipv/36887759_v1.jpg"),
 "197073424": ("Vaso Jack Daniel's", "zipvi2/197073424_v1.jpg"),
 "197031219": ("El Enemigo Malbec", "santi12/z197031219.jpg"),
 "211470057": ("Copa Rona Solo 450 ml", "zipvi2/211470057_v1.jpg"),
 "37148356": ("Alma Negra Blanc de Blancs", "zip8/37148356_v1.jpg"),
 "389012191": ("Copa Rona Ballet 740 ml", "zip8/389012191.jpg"),
 "388491014": ("Duvel", "zip7/388491014_v1.jpg"),
 "388491153": ("La Chouffe", "zip7/388491153_v1.jpg"),
 "388490991": ("Chimay Tripel", "zip7/388490991_v1.jpg"),
 "389012187": ("Copa Rona Craft Beer 540 ml", "zip8/389012187.jpg"),
 "197073515": ("Vermouth La Fuerza 750 ml", None),          # miniatura hecha con la foto que mando Santiago
 "388491451": ("Vaso de vermut La Fuerza", None),           # idem
 "58651551": ("Fireball 750 ml", "zipvi_ex/58651551_v2.jpg"),
 "199428017": ("Britvic Ginger Beer 200 ml", None),         # sin foto: el producto esta oculto y no esta en el repo
 "388491465": ("La Fuerza Aperitivo Sin Alcohol 750 ml", "zip7/388491465_v1.jpg"),
 "361306244": ("Codorníu Zero", "zipvi_ex/361306244_v2.jpg"),
 "388491479": ("Beefeater 0% 700 ml", "zip7/388491479_v1.jpg"),
 "361305921": ("Schlenkerla Lagerbier Helles 500 ml", "normalizado/4600-C.jpg"),
 "389012181": ("Vaso Rona Cónico 420 ml", "zip8/389012181.jpg"),
 "198877758": ("Pretzel Malteado 150 g", None),             # la foto la mando Santiago
 "361305595": ("El Gran Enemigo Red Blend", "zip8/361305595_v1.jpg"),
 "361306251": ("Yacochuya Malbec", "zipv/361306251_v1.jpg"),
 "361305649": ("Caja x2 Botellas", "sueltas/361305649_v1.jpg"),
 "361305650": ("Caja Vinos", "sueltas/361305650_v1.jpg"),
 "361305653": ("Caja Maletín", "sueltas/361305653_v1.jpg"),
}
CAJAS = {"361305649": "x2 Botellas", "361305650": "Vinos (3 divisiones)", "361305653": "Maletín"}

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
def mini_recorte(png, dst, lado=400):
    im = Image.open(png).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    m = int(lado * 0.07); im.thumbnail((lado - 2 * m, lado - 2 * m), Image.LANCZOS)
    bg = Image.new("RGBA", (lado, lado), (255, 255, 255, 255)); bg.alpha_composite(im, ((lado - im.width) // 2, (lado - im.height) // 2))
    bg.convert("RGB").save(dst, quality=88)

os.makedirs(os.path.join(out, "img"), exist_ok=True)
for pid, (nom, foto) in P.items():
    if foto: mini(os.path.join(repo, foto), os.path.join(out, "img", pid + ".jpg"))
mini_recorte("/home/claude/cajas/work/prod/197073515.png", os.path.join(out, "img", "197073515.jpg"))
mini_recorte("/home/claude/cajas/work/prod/388491451.png", os.path.join(out, "img", "388491451.jpg"))
mini("/mnt/user-data/uploads/4b8e5392-image.png", os.path.join(out, "img", "198877758.jpg"))      # el paquete de 150 g, de la foto que mando Santiago

SI_NO = ["Sí", "No"]
def entra(texto, nota=None):
    q = {"id": "entra", "tipo": "opcion", "texto": texto, "opciones": SI_NO}
    if nota: q["nota"] = nota
    return q
def pesos(n): return "$" + f"{n:,}".replace(",", ".")
def total(comps): return sum(T[p]["precio"] * q for p, q in comps)

C_CORDOBA = [("90645807", 1), ("198877842", 1), ("361305649", 1)]
C_VERMUT = [("197073515", 1), ("388491451", 2), ("361305649", 1)]
C_TENN = [("36887759", 1), ("197073424", 2), ("361305649", 1)]
C_VINO = [("197031219", 1), ("211470057", 2), ("361305650", 1)]
C_BRINDIS = [("37148356", 1), ("389012191", 2), ("361305650", 1)]
C_RUBIAS = [("388491014", 1), ("388491153", 1), ("388490991", 1), ("389012187", 2), ("198877758", 1), ("361305653", 1)]
C_GINGER = [("58651551", 1), ("199428017", 2), ("361305649", 1)]
C_CERO = [("388491465", 1), ("361306244", 1), ("388491479", 1), ("361305650", 1)]
C_ALEMANA = [("361305921", 1), ("389012181", 1), ("198877758", 1), ("361305649", 1)]
C_ASADO = [("361305595", 1), ("361306251", 1), ("211470057", 4), ("361305653", 1)]

# (id, nombre, idea, componentes, estado, quien pone el tope (ids), texto del tope, que cambio, dato, preguntas)
CORREGIDAS = [
 ("t3-vino", "Box Vino para dos",
  "Un Malbec de autor, El Enemigo, con dos copas que sirven para todo.",
  C_VINO, "armada", {"211470057"}, "las copas",
  f"El Enemigo Malbec en lugar del DV Catena, y vuelve el armado anterior: la botella de un lado de la caja y las copas del otro. De $44.500 a {pesos(total(C_VINO))}.",
  None, []),
 ("t3-brindis", "Box Brindis",
  "Alma Negra Blanc de Blancs, el espumante de Ernesto Catena, en copa grande para que se abra como un gran vino.",
  C_BRINDIS, "armada", {"389012191"}, "las copas",
  f"Alma Negra Blanc de Blancs en lugar del Cruzat Millésime, y pasa del Maletín a la caja Vinos. De $122.500 a {pesos(total(C_BRINDIS))}.",
  "Con esta son tres con Brindis en el nombre: Brindis para dos y Brindis sin alcohol ya están publicadas.",
  [entra("¿Entran el Alma Negra y las 2 Ballet en la caja Vinos?",
         "El 16/12 dijiste que los espumantes no entran en la caja de 3. La Ballet mide 28 cm de alto y 10 de diámetro.")]),
 ("t3-rubias", "Box Rubias belgas",
  "Tres rubias fuertes de Bélgica en la copa tulipa, que les sostiene la espuma, y pretzels para picar.",
  C_RUBIAS, "armada", {"389012187"}, "las copas",
  f"Sumé los pretzels de 150 g y las copas pasaron al costado de la caja. De $57.600 a {pesos(total(C_RUBIAS))}.",
  None,
  [entra("¿Entran las 3 cervezas, las 2 copas y los pretzels en el Maletín?")]),
 ("t3-ginger", "Box Ginger Balls",
  "Fireball con ginger beer: el trago se arma con mucho hielo.",
  C_GINGER, "armada", {"199428017"}, "la Ginger Beer, que hoy no tiene stock",
  f"Saqué el vaso y puse las bebidas delante de la caja, hacia los bordes, para que el logo quede a la vista. Con Ginger Beer queda en {pesos(total(C_GINGER))}. Ojo: en la foto todavía están las Ginger Ale.",
  f"Queda en espera de la Ginger Beer: la Britvic de 200 ml está en {T['199428017']['stock']}, oculta, y no tengo su foto. Cuando entre, mandame la foto y cambio las dos botellitas.",
  []),
 ("t3-cero", "Box Cero",
  "El aperitivo, el gin tonic y el brindis, los tres sin alcohol.",
  C_CERO, "armada", {"388491479"}, "el Beefeater 0%",
  "Solo la foto: las tres botellas van delante de la caja. El logo queda a la vista, arriba del Beefeater.",
  f"Del Beefeater 0% hay {T['388491479']['stock']}, menos que tu mínimo de 5.", []),
 ("t3-alemana", "Box Alemana",
  "Una lager de Bamberg, su vaso y pretzels: la picada de cervecería alemana.",
  C_ALEMANA, "armada", {"361305921"}, "la cerveza",
  "Solo la foto: los pretzels de un lado de la caja, y la cerveza con su vaso del otro.",
  f"De la Schlenkerla Helles hay {T['361305921']['stock']}, menos que tu mínimo de 5.",
  [entra("¿Entran la botella, el vaso y los pretzels en la caja x2?")]),
 ("t3-asado", "Box Asado para 4",
  "Dos grandes tintos, uno de Mendoza y uno de Cafayate, con cuatro copas para la mesa.",
  C_ASADO, "armada", {"361306251"}, "el Yacochuya",
  "Nombre nuevo (antes, Cena en familia). El Gran Enemigo con dos copas de un lado y el Yacochuya con dos copas del otro. Al Yacochuya le limpié la base y los bordes.",
  f"La foto del Yacochuya que hay en la tienda es chica y no da para más: si tenés una mejor, mandámela. Del Yacochuya hay {T['361306251']['stock']}, menos que tu mínimo de 5.",
  []),
]
APROBADAS = [
 ("t2-cordoba", "Box Córdoba",
  "El fernet cordobés con su vaso: Buhero Negro y el Ferchetto, que tiene forma de botella cortada.",
  C_CORDOBA, "armada", {"90645807"}, "el fernet", None, None, []),
 ("t2-vermut", "Box Vermut para dos",
  "Vermut La Fuerza con sus vasos, para servir con hielo y soda.",
  C_VERMUT, "armada", {"388491451"}, "los vasos", None, None, []),
 ("t1-tennessee", "Box Tennessee",
  "El whiskey americano con sus vasos. Se suma a Scotch, Whisky irlandés y Single malt.",
  C_TENN, "armada", {"197073424"}, "los vasos", None, None,
  [entra("¿Entran los 2 vasos y la botella en la caja x2?")]),
]
ESTADOS = {"armada": "Con foto armada", "lista": "Lista para foto", "foto": "Falta la foto del vaso", "caja": "Espera la caja"}

def armar(defs, n0):
    res = []
    for k, (bid, nombre, idea, comps, est, tope_ok, tope_txt, cambio, dato, pregs) in enumerate(defs):
        est, est_txt = (est, ESTADOS[est]) if isinstance(est, str) else est
        items, tot, arm, lim, caja = [], 0, None, set(), ""
        for pid, q in comps:
            t = T[pid]; nom, foto = P[pid]
            tot += t["precio"] * q
            if pid in CAJAS: caja = CAJAS[pid]
            if t["stock"] is not None:
                a = t["stock"] // q
                if arm is None or a < arm: arm, lim = a, {pid}
                elif a == arm: lim.add(pid)
            tiene = os.path.exists(os.path.join(out, "img", pid + ".jpg"))
            items.append({"pid": pid, "sku": t["sku"], "nombre": nom, "cant": q, "precio": t["precio"], "stock": t["stock"],
                          "img": ("img/" + pid + ".jpg") if tiene else None, "caja": pid in CAJAS})
        assert lim == tope_ok, (bid, lim, tope_ok)
        foto = "fotos/" + bid + ".jpg"
        res.append({"id": bid, "n": n0 + k, "nombre": nombre, "idea": idea, "caja": caja, "foto": foto if os.path.exists(os.path.join(out, foto)) else None,
                    "estado": est, "estado_txt": est_txt, "items": items, "total": tot, "arman": arm,
                    "tope": tope_txt, "cambio": cambio, "dato": dato, "preguntas": pregs})
    return res

corr = armar(CORREGIDAS, 1); apr = armar(APROBADAS, len(corr) + 1)
data = {"rondas": [
 {"id": "t3", "titulo": "Tercera vuelta", "fecha": "19/12/2026",
  "nota": f"Precios y stock de la tienda al 19/12, {hora}. El total incluye la caja.",
  "grupos": [{"titulo": "Corregidas", "nota": "Las siete que pediste cambiar, ya corregidas. Marcá Va o No va en cada una; si todavía le falta algo, escribilo en Sugerencia.", "boxes": corr},
             {"titulo": "Aprobadas", "nota": "Quedaron como están. Para cargarlas en la tienda falta tu OK en el chat.", "boxes": apr}]}]}
with open(os.path.join(out, "boxes.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
for b in corr + apr:
    print(f'{b["n"]:>2} {b["nombre"]:<22} {b["caja"]:<22} {pesos(b["total"]):>9}  arman {b["arman"]:>2}  ({b["tope"]})  foto: {b["foto"]}')
usadas = {i["img"] for b in corr + apr for i in b["items"] if i["img"]}
print("miniaturas usadas:", len(usadas), "| sin usar en img/:", sorted(set("img/" + f for f in os.listdir(os.path.join(out, "img"))) - usadas))
print("fotos sin usar en fotos/:", sorted(set(os.listdir(os.path.join(out, "fotos"))) - {b["foto"].split("/")[1] for b in corr + apr if b["foto"]}))
