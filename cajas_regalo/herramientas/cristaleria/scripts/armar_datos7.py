"""Datos de la página de revisión, séptima vuelta (21/12/2026, tarde; Ginger Balls con Ginger Ale desde las 16:20). Escribe boxes.json.
Stock y precios de la tienda al 21/12, 14:30 (conector de Tiendanube)."""
import json

CAJA = {
    'x2': {"pid": "361305649", "sku": "4324-O", "nombre": "Caja x2 Botellas", "cant": 1, "precio": 2500, "stock": None, "img": "img/361305649.jpg", "caja": True},
    'vinos': {"pid": "361305650", "sku": "2200-O", "nombre": "Caja Vinos", "cant": 1, "precio": 3000, "stock": None, "img": "img/361305650.jpg", "caja": True},
    'maletin': {"pid": "361305653", "sku": "4498-O", "nombre": "Caja Maletín", "cant": 1, "precio": 3500, "stock": None, "img": "img/361305653.jpg", "caja": True},
}
def p(pid, sku, nombre, cant, precio, stock):
    return {"pid": pid, "sku": sku, "nombre": nombre, "cant": cant, "precio": precio, "stock": stock, "img": f"img/{pid}.jpg", "caja": False}
def box(id, n, nombre, idea, caja, items, arman, tope, cambio=None, dato=None, preguntas=None):
    total = sum(i['precio'] * i['cant'] for i in items)
    return {"id": id, "n": n, "nombre": nombre, "idea": idea, "caja": caja, "foto": f"fotos/{id}.jpg", "estado": "armada",
            "estado_txt": "Con foto armada", "items": items, "total": total, "arman": arman, "tope": tope,
            "cambio": cambio, "dato": dato, "preguntas": preguntas or []}

ROLA = p("211470057", "4019-O", "Copa Rona Solo 450 ml", 2, 10500, 50)

corregidas = [
    box("t7-vino", 1, "Box Vino para dos", "Un Malbec de autor, El Enemigo, con dos copas que sirven para todo.", "Vinos (3 divisiones)",
        [p("197031219", "0566-V", "El Enemigo Malbec", 1, 27500, 37), ROLA, CAJA['vinos']], 25, "las copas",
        cambio="La copa con vino quedó entera: ya no tiene el corte arriba a la izquierda ni la marca en el vino.",
        dato="Ya está cargada en la tienda, oculta, con esta foto (la aprobaste en el chat el 21/12 a las 16:36)."),
    box("t7-ginger", 4, "Box Ginger Balls", "Fireball con ginger ale: el trago se arma con mucho hielo.", "x2 Botellas",
        [p("58651551", "1773-L", "Fireball 750 ml", 1, 29000, 10), p("113602519", "2938-O", "Britvic Ginger Ale 200 ml", 2, 3900, 17), CAJA['x2']], 8, "la Ginger Ale",
        cambio="Cambié la Ginger Beer por la Britvic Ginger Ale, como pediste. Cuesta lo mismo, así que la box sigue en $39.300, y con 17 en stock se arman 8.",
        dato="Ya está cargada en la tienda, oculta, con la Ginger Ale, la descripción nueva y esta foto (la aprobaste en el chat el 21/12 a las 16:36). La foto de la Ginger Beer ya no está."),
    box("t7-vermut", 9, "Box Vermut para dos", "Vermut La Fuerza con sus vasos, para servir con hielo y soda.", "x2 Botellas",
        [p("197073515", "3222-L", "Vermouth La Fuerza 750 ml", 1, 24500, 10), p("388491451", "4591-O", "Vaso de vermut La Fuerza", 2, 7500, 17), CAJA['x2']], 8, "los vasos",
        cambio="La base de la botella quedó redonda y pareja de los dos lados, sin la parte comida ni los puntitos blancos.",
        dato="Ya está cargada en la tienda, oculta, con esta foto (la aprobaste en el chat el 21/12 a las 16:36). El vaso La Fuerza ya tiene su foto en la tienda, con un solo vaso; el producto sigue oculto."),
]
aprobadas = [
    box("t3-brindis", 2, "Box Brindis", "Alma Negra Blanc de Blancs, el espumante de Ernesto Catena, en copa grande para que se abra como un gran vino.", "Vinos (3 divisiones)",
        [p("37148356", "1148-V", "Alma Negra Blanc de Blancs", 1, 30000, 48), p("389012191", "5028-O", "Copa Rona Ballet 740 ml", 2, 17000, 22), CAJA['vinos']], 11, "las copas",
        dato="Ya está cargada en la tienda, oculta. Me confirmaste en el chat que entra todo en la caja.",
        preguntas=[{"id": "entra", "tipo": "opcion", "texto": "¿Entran el Alma Negra y las 2 Ballet en la caja Vinos?", "opciones": ["Sí", "No"],
                    "nota": "Hay que saberlo antes de publicarla. La Ballet mide 28 cm de alto y 10 de diámetro."}]),
    box("t3-rubias", 3, "Box Rubias belgas", "Tres rubias fuertes de Bélgica en la copa tulipa, que les sostiene la espuma, y pretzels para picar.", "Maletín",
        [p("388491014", "5022-C", "Duvel", 1, 8800, 15), p("388491153", "5023-C", "La Chouffe", 1, 8800, 20), p("388490991", "5020-C", "Chimay Tripel", 1, 12500, 17),
         p("389012187", "5027-O", "Copa Rona Craft Beer 540 ml", 2, 12000, 11), p("198877758", "3091-O", "Pretzel Malteado 150 g", 1, 5500, 28), CAJA['maletin']], 5, "las copas",
        dato="Ya está cargada en la tienda, oculta. Me confirmaste en el chat que entra todo en la caja.",
        preguntas=[{"id": "entra", "tipo": "opcion", "texto": "¿Entran las 3 cervezas, las 2 copas y los pretzels en el Maletín?", "opciones": ["Sí", "No"],
                    "nota": "Hay que saberlo antes de publicarla."}]),
    box("t6-alemana", 6, "Box Alemana", "La cerveza ahumada de Bamberg, con su vaso y pretzels para picar.", "x2 Botellas",
        [p("361305922", "1373-C", "Schlenkerla Rauchbier Märzen 500 ml", 1, 11500, 6), p("389012181", "5026-O", "Vaso Rona Cónico 420 ml", 1, 12000, 12),
         p("198877758", "3091-O", "Pretzel Malteado 150 g", 1, 5500, 28), CAJA['x2']], 6, "la cerveza",
        dato="Ya está cargada en la tienda, oculta. De la Märzen hay 6: es la misma que va en la box publicada 8 cervezas del mundo."),
    box("t6-asado", 7, "Box Asado para 4", "Dos grandes tintos, uno de Mendoza y uno de Cafayate, con cuatro copas para la mesa y chocolate con pimienta roja para el final.", "Maletín",
        [p("361305595", "0925-V", "El Gran Enemigo Red Blend", 1, 69500, 12), p("361306251", "3019-V", "Yacochuya Malbec", 1, 97500, 4),
         dict(ROLA, cant=4), p("97647763", "2572-O", "La Goulue Tableta N°2, 55% cacao con pimienta roja", 2, 6300, 2), CAJA['maletin']], 1, "los chocolates",
        dato="Ya está cargada en la tienda, oculta. La Tableta N°2 está en 2: hoy se arma una sola."),
    box("t3-cero", 5, "Box Cero", "El aperitivo, el gin tonic y el brindis, los tres sin alcohol.", "Vinos (3 divisiones)",
        [p("388491465", "5009-L", "La Fuerza Aperitivo Sin Alcohol 750 ml", 1, 16500, 9), p("361306244", "4325-V", "Codorníu Zero", 1, 20000, 14),
         p("388491479", "4686-L", "Beefeater 0% 700 ml", 1, 31000, 4), CAJA['vinos']], 4, "el Beefeater 0%",
        dato="Ya está cargada en la tienda, oculta. Del Beefeater 0% hay 4, menos que tu mínimo de 5."),
    box("t2-cordoba", 8, "Box Córdoba", "Fernet como en Córdoba: Buhero Negro y el Ferchetto, el vaso fernetero con forma de botella cortada.", "x2 Botellas",
        [p("90645807", "2481-L", "Fernet Buhero 700 ml", 1, 10000, 15), p("198877842", "3946-O", "Vaso Ferchetto 800 ml", 1, 18000, 20), CAJA['x2']], 15, "el fernet",
        dato="Ya está cargada en la tienda, oculta."),
    box("t1-tennessee", 10, "Box Tennessee", "El whiskey americano con sus vasos. Se suma a Scotch, Whisky irlandés y Single malt.", "x2 Botellas",
        [p("36887759", "0706-L", "Jack Daniel's 750 ml", 1, 57000, 14), p("197073424", "2440-O", "Vaso Jack Daniel's", 2, 9500, 10), CAJA['x2']], 5, "los vasos",
        dato="Ya está cargada en la tienda, oculta."),
]
esperado = {"t7-vino": 51500, "t6-alemana": 31500, "t6-asado": 225100, "t7-vermut": 42000, "t3-brindis": 67000, "t3-rubias": 63100,
            "t7-ginger": 39300, "t3-cero": 70500, "t2-cordoba": 30500, "t1-tennessee": 78500}
aprobadas.sort(key=lambda b: b['n'])
for b in corregidas + aprobadas:
    assert b['total'] == esperado[b['id']], (b['id'], b['total'])
datos = {"rondas": [{
    "id": "t7", "titulo": "Séptima vuelta", "fecha": "21/12/2026",
    "nota": "Las 10 ya están cargadas en la tienda, ocultas, cada una con su foto. Precios y stock de la tienda al 21/12, 14:30 (la Ginger Ale, a las 16:15). El total incluye la caja. Cada box conserva su número.",
    "grupos": [
        {"titulo": "Corregidas", "nota": "Las tres en las que pediste cambios: las dos fotos y la Ginger Ale en Ginger Balls. Las aprobaste en el chat y ya están en la tienda con esta foto.", "boxes": corregidas},
        {"titulo": "Aprobadas", "nota": "Las siete que ya diste por buenas, cargadas con su foto. Quedan como están.", "boxes": aprobadas},
    ]}]}
json.dump(datos, open('boxes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(len(g['boxes']) for g in datos['rondas'][0]['grupos']), 'boxes')
