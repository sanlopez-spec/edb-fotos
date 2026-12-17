"""Hojas de contacto del lineup.

python3 scripts/hoja.py "Nombre cambiado" ...  -> 'Cajas de regalo EDB - lineup.jpg' (todas, 7 columnas, etiqueta NUEVA/CAMBIADA)
                                                 y 'Cajas de regalo EDB - ronda 13.jpg' (solo las nuevas y cambiadas, más grandes)
"""
from PIL import Image, ImageDraw, ImageFont
import json, os, sys
os.chdir('/home/claude/cajas')
MAL, C3, MAN = 'Maletín', 'caja 3 divisiones', 'caja manijas'
orden = [(n, MAL) for n in ['Burbujas y chocolate', 'Para todos los gustos', 'Burdeos en los Andes', 'Ocho estilos de cerveza',
                            'Bélgica en siete estilos', 'Brindis sin alcohol']] + \
        [(n, C3) for n in ['El Malbec y sus cortes', 'Malbec tres terruños', 'Los tres Catena', 'Malbec en tres regiones',
                           'Angélica Zapata a la mesa', 'Íconos de Catena Zapata',
                           'Holanda en tres estilos', 'Tres trapenses', 'Belgas fuertes', 'Aperitivo italiano', 'La hora del vermut',
                           'Cervezas sin alcohol']] + \
        [(n, MAN) for n in ['Malbec de todos los días', 'Malbec y Cabernet', 'Dúo Malbec', 'Malbec de altura', 'Rutini',
                            'Frescos para el verano', 'Brindis para dos', 'Dúo Cruzat', 'Blanco y rosado de alta gama',
                            'Whisky irlandés', 'Whisky', 'Single malt escocés', 'Spritz']]
assert len(orden) == len(os.listdir('lineup')) == len(set(orden)), (len(orden), len(os.listdir('lineup')))
# tanda 2 (17/12): las 6 que aprobó Santiago en la segunda página
nuevas = {'Malbec tres terruños', 'Angélica Zapata a la mesa', 'Dúo Malbec', 'Dúo Cruzat', 'Whisky irlandés', 'Single malt escocés'}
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
hoja(ronda, 'Cajas de regalo EDB - nuevas y cambiadas.jpg', 500, 4)
