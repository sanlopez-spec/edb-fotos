"""Hojas de contacto del lineup.

python3 scripts/hoja.py "Nombre cambiado" ...  -> 'Cajas de regalo EDB - lineup.jpg' (todas, 7 columnas, etiqueta NUEVA/CAMBIADA)
                                                 y 'Cajas de regalo EDB - ronda 12.jpg' (solo las nuevas y cambiadas, más grandes)
"""
from PIL import Image, ImageDraw, ImageFont
import json, os, sys
os.chdir('/home/claude/cajas')
MAL, C3, MAN = 'Maletín', 'caja 3 divisiones', 'caja manijas'
orden = [(n, MAL) for n in ['Burbujas y chocolate', 'Grandes burbujas', 'Grandes blancos de Uco', 'Una cena tres bodegas',
                            'Alta gama más allá del Malbec', 'Íconos de Catena Zapata', 'Para todos los gustos',
                            'Whisky escocés en tres estilos', 'La hora del vermut', 'Aperitivo italiano', 'Negroni', 'Gin Tonic',
                            'Ocho estilos de cerveza', 'Bélgica en siete estilos', 'Brindis sin alcohol']] + \
        [(n, C3) for n in ['Del varietal al gran corte', 'Los tres Catena', 'Malbec en tres regiones', 'Burdeos en los Andes',
                           'Burbujas del aperitivo al postre', 'Tres espumantes para el brindis', 'Tres artesanales argentinas',
                           'Jabalina en tres estilos', 'Maltosas argentinas', 'IPA en tres escuelas', 'Tres trapenses', 'Belgas fuertes',
                           'Holanda en tres estilos', 'Alemania en tres estilos', 'Para el calor', 'Stella Artois en tres versiones',
                           'Cervezas sin alcohol']] + \
        [(n, MAN) for n in ['Chardonnay de Gualtallary', 'Malbec de altura', 'Malbec de todos los días', 'Dos clásicos de Luján de Cuyo',
                            'Malbec y Cabernet', 'Rutini', 'Blanco y rosado de alta gama', 'Frescos para el verano',
                            'Brindis para dos', 'Bourbon o Scotch', 'Whisky', 'Sobremesa irlandesa', 'Espresso Martini', 'Margarita',
                            'Spritz', 'Ámbar e IPA en pinta']]
assert len(orden) == len(os.listdir('lineup')) == len(set(orden)), (len(orden), len(os.listdir('lineup')))
nuevas = {v[0] for v in json.load(open('work/r12/nuevas.json')).values()}
cambiadas = set(sys.argv[1:])
F = '/usr/share/fonts/truetype/dejavu/'


def hoja(items, out, T, cols):
    head = 58; rows = (len(items) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * T, rows * (T + head)), 'white'); d = ImageDraw.Draw(sheet)
    fb = ImageFont.truetype(F + 'DejaVuSans.ttf', 17); fs = ImageFont.truetype(F + 'DejaVuSans.ttf', 15)
    fn = ImageFont.truetype(F + 'DejaVuSans-Bold.ttf', 15)
    for k, (n, c) in enumerate(items):
        r, cc = divmod(k, cols); x = cc * T; y = r * (T + head)
        sheet.paste(Image.open(f'lineup/Box {n} - {c}.jpg').resize((T, T), Image.LANCZOS), (x, y + head))
        d.text((x + 4, y + 6), n, fill=(20, 20, 20), font=fb); d.text((x + 4, y + 30), c, fill=(110, 110, 110), font=fs)
        tag = '· CAMBIADA' if n in cambiadas else ('· NUEVA' if n in nuevas else '')
        if tag:
            w = d.textlength(c, font=fs); d.text((x + 10 + w, y + 30), tag, fill=(140, 20, 40), font=fn)
    sheet.save(out, quality=90); print(out, sheet.size, len(items))


hoja(orden, 'Cajas de regalo EDB - lineup.jpg', 370, 7)
ronda = [o for o in orden if o[0] in nuevas | cambiadas]
hoja(ronda, 'Cajas de regalo EDB - ronda 12.jpg', 500, 5)
