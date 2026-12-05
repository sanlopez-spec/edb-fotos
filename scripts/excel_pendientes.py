"""Genera el Excel de fotos pendientes a partir de productos_sin_foto.csv.

Uso: python scripts/excel_pendientes.py <salida.xlsx>
Una pestaña de Resumen (con fórmulas) y una por categoría. Excluye lo que ya está en "Foto cargada".
"""
import csv, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

EST = {'Sin foto': 'Le falta foto', 'Foto a reemplazar': 'Tiene foto vieja'}
DUDAS = {
    '361305780': 'Dice "NO ESTÁ A LA VENTA" pero está publicado: ¿despublicar?',
    '361305607': 'Confirmar si se vende sin los vinos',
    '88713326': 'Asignarle una categoría',
    '52851974': 'Falta saber qué variante es',
    '205258417': 'No se sabe qué producto es',
}
ORDEN = ['Vinos', 'Cervezas', 'Aperitivos y destilados', 'Cristalería y accesorios', 'Gin y tónica', 'Licores',
         'Whisky', 'Tabaquería', 'Almacén', 'Espumantes', 'Miniaturas y bebidas', 'Cajas EDB', 'Sidras', 'Sin categoría']


def nota(r):
    if r['ID Tiendanube'] in DUDAS:
        return DUDAS[r['ID Tiendanube']]
    if r['Nota'].startswith('Foto chica'):
        return r['Nota']
    return ''


def main(salida):
    rows = [r for r in csv.DictReader(open('productos_sin_foto.csv', encoding='utf-8')) if r['Estado'] != 'Foto cargada']
    F = 'Arial'
    hdr = PatternFill('solid', fgColor='6E1A2F')
    thin = Side(style='thin', color='D0D0D0')
    wb = Workbook()
    res = wb.active
    res.title = 'Resumen'
    res['A1'] = 'Fotos pendientes de cargar — EDB tienda online'
    res['A1'].font = Font(name=F, bold=True, size=14)
    res['A2'] = ('Al cargar la foto de un producto, cambiá su Estado a "Foto cargada" en la pestaña de la categoría: '
                 'este resumen se actualiza solo.')
    res['A2'].font = Font(name=F, size=10, italic=True, color='555555')
    for j, h in enumerate(['Categoría', 'Le falta foto', 'Tiene foto vieja', 'Foto cargada', 'Pendientes'], 1):
        c = res.cell(4, j, h)
        c.font = Font(name=F, bold=True, color='FFFFFF'); c.fill = hdr; c.alignment = Alignment(horizontal='center')
    for i, cat in enumerate(ORDEN, 5):
        items = sorted([r for r in rows if r['Categoría'] == cat],
                       key=lambda r: (r['Estado'] != 'Sin foto', r['Producto'].lower()))
        ws = wb.create_sheet(cat)
        n = len(items)
        for j, h in enumerate(['Producto', 'ID Tiendanube', 'Estado', 'Nota'], 1):
            c = ws.cell(1, j, h); c.font = Font(name=F, bold=True, color='FFFFFF'); c.fill = hdr
        for k, r in enumerate(items, 2):
            ws.cell(k, 1, r['Producto']); ws.cell(k, 2, int(r['ID Tiendanube']))
            ws.cell(k, 3, EST[r['Estado']]); ws.cell(k, 4, nota(r))
            for j in range(1, 5):
                c = ws.cell(k, j); c.font = Font(name=F, size=10); c.border = Border(bottom=thin)
            ws.cell(k, 2).number_format = '0'; ws.cell(k, 2).alignment = Alignment(horizontal='left')
        dv = DataValidation(type='list', formula1='"Le falta foto,Tiene foto vieja,Foto cargada"', allow_blank=False)
        ws.add_data_validation(dv); dv.add(f'C2:C{max(n, 1) + 1}')
        for col, w in zip('ABCD', (55, 16, 18, 60)):
            ws.column_dimensions[col].width = w
        ws.freeze_panes = 'A2'; ws.auto_filter.ref = f'A1:D{n + 1}'
        q = f"'{cat}'"
        res.cell(i, 1, cat)
        for j, lab in [(2, 'Le falta foto'), (3, 'Tiene foto vieja'), (4, 'Foto cargada')]:
            res.cell(i, j, f'=COUNTIF({q}!$C:$C,"{lab}")')
        res.cell(i, 5, f'=B{i}+C{i}')
        for j in range(1, 6):
            res.cell(i, j).font = Font(name=F, size=10); res.cell(i, j).border = Border(bottom=thin)
    t = 5 + len(ORDEN)
    res.cell(t, 1, 'Total')
    for j, L in [(2, 'B'), (3, 'C'), (4, 'D'), (5, 'E')]:
        res.cell(t, j, f'=SUM({L}5:{L}{t - 1})')
    for j in range(1, 6):
        res.cell(t, j).font = Font(name=F, bold=True)
    res.column_dimensions['A'].width = 28
    for L in 'BCDE':
        res.column_dimensions[L].width = 17
    for rr in range(5, t + 1):
        for j in range(2, 6):
            res.cell(rr, j).alignment = Alignment(horizontal='center')
    wb.save(salida)
    print(len(rows))


if __name__ == '__main__':
    main(sys.argv[1])
