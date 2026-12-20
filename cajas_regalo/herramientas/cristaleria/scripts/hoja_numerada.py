"""Hoja numerada con las boxes de una ronda de la pagina de propuestas, para mostrar en el chat.
Uso: python3 -I hoja_numerada.py <carpeta de la pagina> <id de ronda> <titulo> <subtitulo> <salida.jpg> [json de notas por id]
"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
raiz, ronda, titulo, sub, salida = sys.argv[1:6]
NOTAS = json.loads(sys.argv[6]) if len(sys.argv) > 6 else {}      # opcional: {id de box: aclaracion corta para el pie}
F = '/usr/share/fonts/opentype/inter/'
fb = lambda s: ImageFont.truetype(F + 'Inter-ExtraBold.otf', s)
fr = lambda s: ImageFont.truetype(F + 'Inter-Medium.otf', s)
d = json.load(open(raiz + '/boxes.json'))
boxes = [b for r in d['rondas'] if r['id'] == ronda for g in r['grupos'] for b in g['boxes']]
C, M, CAB, PIE = 760, 28, 84, 150
cols = 2; rows = (len(boxes) + 1) // 2
TOP = 150
W = cols * C + (cols + 1) * M
H = TOP + rows * (CAB + C + PIE) + (rows + 1) * M
KRAFT, TINTA, GRIS, LINEA = (243, 235, 223), (28, 24, 20), (107, 95, 82), (226, 213, 195)
hoja = Image.new('RGB', (W, H), KRAFT); dr = ImageDraw.Draw(hoja)
dr.text((M, 34), titulo, font=fb(54), fill=TINTA)
dr.text((M, 100), sub, font=fr(26), fill=GRIS)
def pesos(n): return '$' + f'{n:,}'.replace(',', '.')
def cortar(txt, font, ancho):
    lin, cur = [], ''
    for p in txt.split(' '):
        t = (cur + ' ' + p).strip()
        if dr.textlength(t, font=font) <= ancho: cur = t
        else: lin.append(cur); cur = p
    lin.append(cur); return lin
for i, b in enumerate(boxes):
    r, c = divmod(i, cols)
    x = M + c * (C + M); y = TOP + M + r * (CAB + C + PIE + M)
    dr.rounded_rectangle([x, y, x + C, y + CAB + C + PIE], radius=22, fill=(255, 255, 255), outline=LINEA, width=2)
    dr.ellipse([x + 20, y + 16, x + 72, y + 68], fill=TINTA)
    n = str(b['n']); tw = dr.textlength(n, font=fb(32)); dr.text((x + 46 - tw / 2, y + 22), n, font=fb(32), fill=(255, 255, 255))
    dr.text((x + 88, y + 20), b['nombre'], font=fb(36), fill=TINTA)
    p = pesos(b['total']); tw = dr.textlength(p, font=fb(34)); dr.text((x + C - 22 - tw, y + 22), p, font=fb(34), fill=TINTA)
    if b['foto']:
        foto = Image.open(raiz + '/' + b['foto']).convert('RGB').resize((C - 4, C - 4), Image.LANCZOS); hoja.paste(foto, (x + 2, y + CAB))
    else:
        msg = b['estado_txt']; tw = dr.textlength(msg, font=fb(34)); dr.rounded_rectangle([x + 60, y + CAB + 60, x + C - 60, y + CAB + C - 60], radius=18, outline=LINEA, width=3)
        dr.text((x + C / 2 - tw / 2, y + CAB + C / 2 - 24), msg, font=fb(34), fill=GRIS)
    dr.line([x + 20, y + CAB + C, x + C - 20, y + CAB + C], fill=LINEA, width=2)
    lleva = ' + '.join((f"{it['cant']} × " if it['cant'] > 1 else '') + it['nombre'] for it in b['items'] if not it['caja'])
    txt = lleva + ' · Caja ' + b['caja'].split(' (')[0] + f" · se arman {b['arman']}"
    if b['id'] in NOTAS: txt += ' · ' + NOTAS[b['id']]
    lineas = cortar(txt, fr(25), C - 44); assert len(lineas) <= 4, (b['id'], lineas)
    for k, l in enumerate(lineas): dr.text((x + 22, y + CAB + C + 14 + k * 33), l, font=fr(25), fill=GRIS)
hoja.save(salida, quality=88); print(hoja.size, len(boxes), 'boxes')
