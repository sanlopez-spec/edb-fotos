"""Quinta vuelta (20/12, 11 h): arma boxes.json y las miniaturas de producto para la pagina de propuestas.
Uso: python3 -I armar_datos5.py <json de la tienda> <repo de fotos> <carpeta de salida> <hora del stock, ej. "11:20">

Santiago, 20/12 11:17: los 2 chocolates eran para la box del Gran Enemigo y el Yacochuya (Asado para 4, la 7), no para Alemana (la 6).
Cambian esas dos y van con id nuevo (t5-...) y sin marcar. Ginger Balls (t4-ginger) sigue sin marcar desde la cuarta vuelta.
Las otras siete conservan su id y su numero: Santiago las nombra por numero.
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
 "199428017": ("Britvic Ginger Beer 200 ml", None),         # la foto la mando Santiago el 19/12 a las 23:03
 "97647763": ("La Goulue Tableta N°2, 55% cacao con pimienta roja", None),   # miniatura del recorte: la foto del repo trae tambien la barra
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
mini("/mnt/user-data/uploads/f202f762-image.png", os.path.join(out, "img", "199428017.jpg"))      # la Ginger Beer, idem
mini_recorte("/home/claude/cajas/work/prod/97647763.png", os.path.join(out, "img", "97647763.jpg"))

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
C_ASADO = [("361305595", 1), ("361306251", 1), ("211470057", 4), ("97647763", 2), ("361305653", 1)]

# (n, id, nombre, idea, componentes, estado, quien pone el tope (ids), texto del tope, que cambio, dato, preguntas)
CORREGIDAS = [
 (4, "t4-ginger", "Box Ginger Balls",
  "Fireball con ginger beer: el trago se arma con mucho hielo.",
  C_GINGER, "armada", {"199428017"}, "la Ginger Beer, que hoy no tiene stock",
  "Igual que anoche: ya tiene la foto con la Ginger Beer que mandaste. Falta que la marques.",
  f"La Britvic Ginger Beer está en {T['199428017']['stock']} y oculta en la tienda: la box se puede vender recién cuando entre.",
  []),
 (6, "t5-alemana", "Box Alemana",
  "Una lager de Bamberg con su vaso y pretzels para picar.",
  C_ALEMANA, "armada", {"361305921"}, "la cerveza",
  f"Saqué los chocolates: eran para Asado para 4. Quedan la cerveza, el vaso y los pretzels, juntos a la derecha de la caja. Vuelve a {pesos(total(C_ALEMANA))}.",
  f"De la Schlenkerla Helles hay {T['361305921']['stock']}, menos que tu mínimo de 5. La foto de la cerveza que hay en la tienda es chica: si tenés una mejor, mandámela.",
  [entra("¿Entran la botella, el vaso y los pretzels en la caja x2?")]),
 (7, "t5-asado", "Box Asado para 4",
  "Dos grandes tintos, uno de Mendoza y uno de Cafayate, con cuatro copas para la mesa y chocolate con pimienta roja para el final.",
  C_ASADO, "armada", {"97647763"}, "los chocolates",
  f"Acá van los 2 chocolates: sumé las tabletas La Goulue N°2, una en cada punta, como en las otras boxes con chocolate. De $212.500 a {pesos(total(C_ASADO))}.",
  f"De la Tableta N°2 hay {T['97647763']['stock']} y cada box lleva 2: alcanza para {T['97647763']['stock'] // 2} boxes. Es la misma tableta que va en 4 boxes publicadas. Del Yacochuya hay {T['361306251']['stock']}.",
  [entra("¿Entran las 2 tabletas en el Maletín, con las 2 botellas y las 4 copas?")]),
]
APROBADAS = [
 (1, "t3-vino", "Box Vino para dos",
  "Un Malbec de autor, El Enemigo, con dos copas que sirven para todo.",
  C_VINO, "armada", {"211470057"}, "las copas", None, None, []),
 (2, "t3-brindis", "Box Brindis",
  "Alma Negra Blanc de Blancs, el espumante de Ernesto Catena, en copa grande para que se abra como un gran vino.",
  C_BRINDIS, "armada", {"389012191"}, "las copas", None,
  "Con esta son tres con Brindis en el nombre: Brindis para dos y Brindis sin alcohol ya están publicadas.",
  [entra("¿Entran el Alma Negra y las 2 Ballet en la caja Vinos?",
         "El 16/12 dijiste que los espumantes no entran en la caja de 3. La Ballet mide 28 cm de alto y 10 de diámetro.")]),
 (3, "t3-rubias", "Box Rubias belgas",
  "Tres rubias fuertes de Bélgica en la copa tulipa, que les sostiene la espuma, y pretzels para picar.",
  C_RUBIAS, "armada", {"389012187"}, "las copas", None, None,
  [entra("¿Entran las 3 cervezas, las 2 copas y los pretzels en el Maletín?")]),
 (5, "t3-cero", "Box Cero",
  "El aperitivo, el gin tonic y el brindis, los tres sin alcohol.",
  C_CERO, "armada", {"388491479"}, "el Beefeater 0%", None,
  f"Del Beefeater 0% hay {T['388491479']['stock']}, menos que tu mínimo de 5.", []),
 (8, "t2-cordoba", "Box Córdoba",
  "Fernet como en Córdoba: Buhero Negro y el Ferchetto, el vaso fernetero con forma de botella cortada.",
  C_CORDOBA, "armada", {"90645807"}, "el fernet", None, "Ya está cargada en la tienda, oculta.", []),
 (9, "t2-vermut", "Box Vermut para dos",
  "Vermut La Fuerza con sus vasos, para servir con hielo y soda.",
  C_VERMUT, "armada", {"388491451"}, "los vasos", None, None, []),
 (10, "t1-tennessee", "Box Tennessee",
  "El whiskey americano con sus vasos. Se suma a Scotch, Whisky irlandés y Single malt.",
  C_TENN, "armada", {"197073424"}, "los vasos", None, "Ya está cargada en la tienda, oculta.",
  [entra("¿Entran los 2 vasos y la botella en la caja x2?")]),
]
ESTADOS = {"armada": "Con foto armada", "lista": "Lista para foto", "foto": "Falta la foto del vaso", "caja": "Espera la caja"}

def armar(defs):
    res = []
    for (n, bid, nombre, idea, comps, est, tope_ok, tope_txt, cambio, dato, pregs) in defs:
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
        res.append({"id": bid, "n": n, "nombre": nombre, "idea": idea, "caja": caja, "foto": foto if os.path.exists(os.path.join(out, foto)) else None,
                    "estado": est, "estado_txt": est_txt, "items": items, "total": tot, "arman": arm,
                    "tope": tope_txt, "cambio": cambio, "dato": dato, "preguntas": pregs})
    return res

corr = armar(CORREGIDAS); apr = armar(APROBADAS)
data = {"rondas": [
 {"id": "t5", "titulo": "Quinta vuelta", "fecha": "20/12/2026",
  "nota": f"Precios y stock de la tienda al 20/12, {hora}. El total incluye la caja. Cada box conserva su número.",
  "grupos": [{"titulo": "Corregidas", "nota": "Las tres que faltan marcar. La 6 y la 7 cambiaron hoy: los chocolates pasaron de Alemana a Asado para 4. Marcá Va o No va en cada una; si todavía le falta algo, escribilo en Sugerencia.", "boxes": corr},
             {"titulo": "Aprobadas", "nota": "Las siete que ya diste por buenas. Quedan como están.", "boxes": apr}]}]}
with open(os.path.join(out, "boxes.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
for b in corr + apr:
    print(f'{b["n"]:>2} {b["nombre"]:<22} {b["caja"]:<22} {pesos(b["total"]):>9}  arman {b["arman"]:>2}  ({b["tope"]})  foto: {b["foto"]}')
usadas = {i["img"] for b in corr + apr for i in b["items"] if i["img"]}
print("miniaturas usadas:", len(usadas), "| sin usar en img/:", sorted(set("img/" + f for f in os.listdir(os.path.join(out, "img"))) - usadas))
print("fotos sin usar en fotos/:", sorted(set(os.listdir(os.path.join(out, "fotos"))) - {b["foto"].split("/")[1] for b in corr + apr if b["foto"]}))
