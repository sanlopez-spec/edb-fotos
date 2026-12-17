"""Arma los bloques de código para el tema y una página de prueba local."""
import json, pathlib, re, sys

D = pathlib.Path('/home/claude/tema')
js = (D / 'regalos.min.js').read_text(encoding='utf-8').strip()
css = (D / 'regalos.css').read_text(encoding='utf-8')
djs = (D / 'drawer.min.js').read_text(encoding='utf-8').strip()
dcss = ('.edbr-dw{display:flex;align-items:center;gap:10px;margin:0 0 12px;padding:10px 12px;border:1px solid #E6D3D9;border-radius:8px;'
        'background:#F7EEF1;color:#111!important;text-decoration:none!important;font-size:13px;line-height:1.35;text-align:left}'
        '.edbr-dw:hover{border-color:#6E1A2F}.edbr-dw b{display:block;color:#6E1A2F;font-size:14px;margin-bottom:1px}'
        '.edbr-dw svg{flex:none;color:#6E1A2F}.edbr-dw-ar{margin-left:auto;font-size:22px;color:#6E1A2F;line-height:1}')


def compactar_css(t):
    t = re.sub(r'\s*\n\s*', '', t)
    return t.replace('}}', '} }')


bloque_carrito = '<style>' + compactar_css(css) + '</style><div id="edbr" class="edbr" hidden></div><script>' + js + '</script>'
bloque_drawer = '<style>' + dcss + '</style><script>' + djs + '</script>'
for nombre, b in (('carrito', bloque_carrito), ('drawer', bloque_drawer)):
    for malo in ('{{', '{%', '{#'):
        if malo in b:
            sys.exit(f'El bloque {nombre} tiene {malo!r}: Twig podría leerlo')
    (D / f'bloque_{nombre}.html').write_text(b, encoding='utf-8')
    print(nombre, len(b.encode('utf-8')), 'bytes')
