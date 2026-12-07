#!/usr/bin/env python3
"""Renderiza el HTML a PDF con Chromium, en dos pasadas para numerar el índice."""
import os, re, pathlib, datetime
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

OUT = pathlib.Path(os.environ.get('BUILD_DIR', '/tmp/guia-build'))
CHROME = '/opt/pw-browsers/chromium'

FOOTER = ('<div style="font-size:7.5px;width:100%;padding:0 16mm;color:#5a6673;'
          'font-family:DejaVu Sans,sans-serif;display:flex;justify-content:space-between;">'
          '<span>Máquinas Eléctricas · Guía completa · Ing. Mecatrónica, 5.º semestre</span>'
          '<span class="pageNumber"></span></div>')
EMPTY = '<span></span>'

COVER = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@page{{size:Letter;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;overflow:hidden;font-family:"DejaVu Sans",Arial,sans-serif;color:#14181d}}
.wrap{{height:279mm;display:flex;flex-direction:column;padding:26mm 22mm 20mm}}
.rule{{height:7pt;background:#0f4c81;margin-bottom:26mm}}
.kicker{{font-size:11pt;letter-spacing:3.2pt;color:#0f4c81;font-weight:700;text-transform:uppercase}}
h1{{font-size:44pt;line-height:1.05;margin:9mm 0 5mm;color:#14181d;font-weight:700}}
.sub{{font-size:14pt;color:#4a5563;line-height:1.45;max-width:132mm}}
.spacer{{flex:1}}
.box{{border-left:4pt solid #0f4c81;padding:5mm 0 5mm 7mm;background:#f4f6f8;
      padding-right:7mm;border-radius:0 3pt 3pt 0;max-width:140mm}}
.box b{{color:#0f4c81}}
.meta{{font-size:9.5pt;color:#4a5563;line-height:1.7;margin-top:12mm;
       border-top:0.8pt solid #d4dae1;padding-top:5mm}}
.tags{{margin-top:7mm;font-size:9pt;color:#4a5563}}
.tag{{display:inline-block;border:0.8pt solid #c3ccd6;border-radius:11pt;
      padding:1.6mm 4mm;margin:0 2mm 2mm 0}}
</style></head><body><div class="wrap">
<div class="rule"></div>
<div class="kicker">Guía completa de estudio</div>
<h1>Máquinas<br>Eléctricas</h1>
<div class="sub">Del circuito magnético al servomotor: transformadores, máquinas de CD,
síncronas, de inducción y motores especiales.</div>
<div class="tags">
<span class="tag">Ingeniería Mecatrónica</span>
<span class="tag">5.º semestre</span>
<span class="tag">TecNM</span>
</div>
<div class="spacer"></div>
<div class="box">Escrita bajo una regla: <b>no dar por hecho ningún prerrequisito</b>.
Todo lo que viene de Electromagnetismo, Análisis de Circuitos, Ecuaciones Diferenciales,
Cálculo o Dinámica se reexplica desde cero en el punto donde se necesita.</div>
<div class="meta">
6 unidades · 30 problemas resueltos · formulario completo · glosario ES/EN<br>
Resultados numéricos verificados · {datetime.date.today().strftime('%d/%m/%Y')}
</div></div></body></html>'''


def render(page, url, path, footer=True):
    page.goto(url, wait_until='networkidle')
    page.wait_for_function("document.title==='listo'", timeout=120000) if footer else None
    page.pdf(path=path, prefer_css_page_size=True, print_background=True,
             display_header_footer=footer,
             header_template=EMPTY, footer_template=FOOTER if footer else EMPTY)


def marker_pages(pdf_path):
    """devuelve {id: numero_de_pagina} leyendo los marcadores ⟦id⟧"""
    pages = {}
    rd = PdfReader(str(pdf_path))
    for i, pg in enumerate(rd.pages, start=1):
        txt = pg.extract_text() or ''
        for sid in re.findall(r'⟦([^⟧]+)⟧', txt.replace('\n', '')):
            pages.setdefault(sid, i)
    return pages, len(rd.pages)


def main():
    body = OUT / 'body.html'
    src = body.read_text()
    (OUT / 'cover.html').write_text(COVER)

    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox',
                               '--font-render-hinting=none'])
        pg = br.new_page()

        # ---- pasada 1: localizar en qué página cae cada sección ----
        render(pg, body.as_uri(), OUT / 'pass1.pdf')
        pages, n1 = marker_pages(OUT / 'pass1.pdf')
        print(f'pasada 1: {n1} páginas · {len(pages)} marcadores localizados')

        # ---- rellenar el índice ----
        missing = []
        def fill(m):
            sid = m.group(1)
            if sid not in pages: missing.append(sid)
            return m.group(0).replace('>99<', f'>{pages.get(sid,"—")}<')
        src2 = re.sub(r'<span class="pg" data-id="([^"]+)">99</span>', fill, src)
        if missing: print(f'  ⚠ sin página: {missing[:5]}')
        (OUT / 'body_final.html').write_text(src2)

        # ---- pasada 2: PDF definitivo ----
        render(pg, (OUT / 'body_final.html').as_uri(), OUT / 'body.pdf')
        n2 = len(PdfReader(str(OUT / 'body.pdf')).pages)
        print(f'pasada 2: {n2} páginas' + ('  ✓ sin corrimiento' if n2 == n1
              else f'  ⚠ CORRIMIENTO ({n1}→{n2})'))

        render(pg, (OUT / 'cover.html').as_uri(), OUT / 'cover.pdf', footer=False)
        br.close()

    # ---- unir portada + cuerpo ----
    w = PdfWriter()
    for f in ('cover.pdf', 'body.pdf'):
        for page in PdfReader(str(OUT / f)).pages:
            w.add_page(page)
    w.add_metadata({'/Title': 'Máquinas Eléctricas — Guía completa',
                    '/Subject': 'Ingeniería Mecatrónica, 5.º semestre (TecNM)',
                    '/Keywords': 'máquinas eléctricas, transformadores, motores, TecNM'})
    dest = (pathlib.Path(__file__).resolve().parents[2] /
                        'maquinas-electricas' / 'Maquinas-Electricas-Guia-Completa.pdf')
    with open(dest, 'wb') as fh:
        w.write(fh)
    print(f'\n✓ {dest.name}: {len(PdfReader(str(dest)).pages)} páginas · '
          f'{dest.stat().st_size/1e6:.1f} MB')


if __name__ == '__main__':
    main()
