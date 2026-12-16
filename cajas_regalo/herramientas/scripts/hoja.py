"""Hoja de contacto del lineup: 'Cajas de regalo EDB - lineup.jpg' (7 columnas, etiqueta NUEVA/CAMBIADA)."""
from PIL import Image, ImageDraw, ImageFont
import json, os, sys
os.chdir('/home/claude/cajas')
MAL, C3, MAN = 'Maletín', 'caja 3 divisiones', 'caja manijas'
orden = [(n, MAL) for n in ['Tres casas de burbujas','Grandes blancos de Uco','Una cena tres bodegas','Alta gama más allá del Malbec','Íconos de Catena Zapata','De la previa a la sobremesa','Whisky escocés en tres estilos','La hora del vermut','Aperitivo italiano','Ocho estilos de cerveza','Bélgica en siete estilos','Brindis sin alcohol','Negroni','Gin Tonic']] + \
        [(n, C3) for n in ['Del varietal al gran corte','Los tres Catena','De seco a dulce','Malbec en tres provincias','Burdeos en los Andes','Tres artesanales argentinas','Jabalina en tres estilos','Maltosas argentinas','IPA en tres escuelas','Tres trapenses','Belgas fuertes','Holanda en tres estilos','Alemania en tres estilos','Para el calor','Stella Artois en tres versiones','Sidras para el brindis']] + \
        [(n, MAN) for n in ['Chardonnay de Gualtallary','Malbec de altura','Blanco y rosado de alta gama','Rutini','Bourbon o Scotch','Spritz','Whisky','Malbec de todos los días','Dos clásicos de Luján de Cuyo','Malbec y Cabernet','Ámbar e IPA en pinta','Ron de Cuba y Venezuela','Tequila y calaveras']]
assert len(orden) == len(os.listdir('lineup')), (len(orden), len(os.listdir('lineup')))
nuevas = {v[0] for v in json.load(open('work/r11/nuevas.json')).values()}
cambiadas = set(sys.argv[1:])
T, cols, head = 370, 7, 58; rows = (len(orden) + cols - 1) // cols
sheet = Image.new('RGB', (cols * T, rows * (T + head)), 'white'); d = ImageDraw.Draw(sheet)
F = '/usr/share/fonts/truetype/dejavu/'
fb = ImageFont.truetype(F + 'DejaVuSans.ttf', 17); fs = ImageFont.truetype(F + 'DejaVuSans.ttf', 15); fn = ImageFont.truetype(F + 'DejaVuSans-Bold.ttf', 15)
for k, (n, c) in enumerate(orden):
    r, cc = divmod(k, cols); x = cc * T; y = r * (T + head)
    sheet.paste(Image.open(f'lineup/Box {n} - {c}.jpg').resize((T, T), Image.LANCZOS), (x, y + head))
    d.text((x + 4, y + 6), n, fill=(20, 20, 20), font=fb); d.text((x + 4, y + 30), c, fill=(110, 110, 110), font=fs)
    tag = '· CAMBIADA' if n in cambiadas else ('· NUEVA' if n in nuevas else '')
    if tag: w = d.textlength(c, font=fs); d.text((x + 10 + w, y + 30), tag, fill=(140, 20, 40), font=fn)
sheet.save('Cajas de regalo EDB - lineup.jpg', quality=90); print(sheet.size, len(orden))
