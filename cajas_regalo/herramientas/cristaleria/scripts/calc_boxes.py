import sys, csv, json
tsv = sys.argv[1]
cat = {}
with open(tsv, encoding="utf-8") as f:
    for row in csv.reader(f, delimiter="\t"):
        sku, pid, price, stock, fotos, nvar, brand, cats, name = row
        cat[sku] = dict(id=pid, price=int(float(price)), stock=(None if stock == "inf" else int(stock)), name=name)
# productos ocultos (no estan en el listado de publicados): leidos hoy de la tienda
cat["4591-O"] = dict(id="388491451", price=7500, stock=17, name="Vaso de Vermouth La Fuerza (OCULTO)")
boxes = [
 ("Box Fernet", [("0592-L",1),("3946-O",2),("4324-O",1)]),
 ("Box Tennessee", [("0706-L",1),("2440-O",2),("4324-O",1)]),
 ("Box Vino para dos", [("0456-V",1),("4019-O",2),("2200-O",1)]),
 ("Box Gran Malbec", [("3501-V",1),("5028-O",2),("2200-O",1)]),
 ("Box Rubias belgas", [("5022-C",1),("5023-C",1),("5020-C",1),("5027-O",2),("4498-O",1)]),
 ("Box Chivas 12", [("0674-L",1),("3914-O",2),("4324-O",1)]),
 ("Box Vermut para dos", [("3222-L",1),("4591-O",2),("4324-O",1)]),
 ("Box Gin tonic", [("1213-L",1),("2441-O",2),("2403-O",2),("4197-O",1)]),
 ("(suplente) Ron", [("0631-L",1),("4348-O",2),("4324-O",1)]),
 ("(suplente) Fireball x4 chupitos", [("1773-L",1),("3802-O",4),("4324-O",1)]),
 ("(alt) Vino para dos con Malbec-Malbec", [("0457-V",1),("4019-O",2),("2200-O",1)]),
 ("(alt) Vino para dos si Solo es precio por par", [("0456-V",1),("4019-O",1),("2200-O",1)]),
 ("(alt) Gran Malbec en Maletin", [("3501-V",1),("5028-O",2),("4498-O",1)]),
 ("(alt) Gin tonic sin tonicas", [("1213-L",1),("2441-O",2),("4197-O",1)]),
 ("(alt) Angelica + Ballet", [("0445-V",1),("5028-O",2),("2200-O",1)]),
]
for name, comps in boxes:
    total = 0; arm = None; lim = None; det = []
    for sku, q in comps:
        p = cat[sku]
        total += p["price"] * q
        if p["stock"] is not None:
            a = p["stock"] // q
            if arm is None or a < arm:
                arm, lim = a, p["name"]
        det.append(f'{q} x {p["name"]} (${p["price"]:,}; stock {p["stock"] if p["stock"] is not None else "inf"})'.replace(",", "."))
    print(f"{name}: TOTAL ${total:,}".replace(",", ".") + f" | armables {arm} (limita: {lim})")
    for d in det: print("     ", d)
