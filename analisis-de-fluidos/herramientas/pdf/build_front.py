# -*- coding: utf-8 -*-
"""Portada + índice con folios reales (leídos de pagemap.json)."""
import io, os, re, json

OUT = os.path.dirname(os.path.abspath(__file__))
SIM_URL = 'https://claude.ai/code/artifact/fd0df986-6f68-4f0e-b21d-89bdad527700'
REPO_URL = 'https://github.com/luismodu27/materias-luis'

toc = json.load(io.open(os.path.join(OUT, 'toc.json'), encoding='utf-8'))
pmap = json.load(io.open(os.path.join(OUT, 'pagemap.json'), encoding='utf-8'))
CSS = io.open(os.path.join(OUT, 'print.css'), encoding='utf-8').read()
NPAGES = int(io.open(os.path.join(OUT, 'bodypages.txt'), encoding='utf-8').read().strip())
try:
    FRONT_PAGES = int(io.open(os.path.join(OUT, 'frontpages.txt'), encoding='utf-8').read().strip())
except Exception:
    FRONT_PAGES = 4

def key(i):
    return re.sub(r'[^A-Za-z0-9]', '', i)

missing = [e['txt'] for e in toc if key(e['id']) not in pmap]
if missing:
    print('  ⚠ sin folio:', len(missing), missing[:5])

rows = []
for e in toc:
    p = pmap.get(key(e['id']), '')
    txt = (e['txt'].replace('&', '&amp;'))
    rows.append('<div class="e l%d"><span class="t">%s</span><span class="d"></span>'
                '<span class="p">%s</span></div>' % (e['lvl'], txt, p))

TAGS = ['Propiedades', 'Estática', 'Bernoulli', 'Momentum', 'Análisis dimensional',
        'Tuberías · Moody', 'Capa límite', 'Bombas · NPSH', 'Instrumentación', 'Potencia fluida']

cover = """
<div class="cover">
  <div class="cover-grid"></div>
  <div class="cover-top">
    <div class="cover-rule"></div>
    <div class="cover-eyebrow">TecNM · Ingeniería Mecatrónica · 5.º semestre</div>
    <h1>Análisis<br>de Fluidos</h1>
    <div class="sub">Guía completa de estudio. Teoría autocontenida, formulario, 30&nbsp;problemas
      resueltos paso a paso, tablas de propiedades y un plan de 16&nbsp;semanas.</div>
    <div class="tagbar">%(tags)s</div>
  </div>
  <div>
    <div class="cover-facts">
      <div class="f"><span class="n">9</span><span class="l">Unidades temáticas</span></div>
      <div class="f"><span class="n">30</span><span class="l">Problemas resueltos</span></div>
      <div class="f"><span class="n">10</span><span class="l">Calculadoras en línea</span></div>
      <div class="f"><span class="n">%(np)d</span><span class="l">Páginas</span></div>
    </div>
    <div class="cover-bottom">
      <p style="margin:0 0 3mm"><b>Cómo está organizada.</b> El capítulo 0 repasa desde cero todas las
      matemáticas y la física de semestres anteriores que la materia utiliza — cálculo vectorial, ecuaciones
      diferenciales, estática, dinámica, termodinámica y métodos numéricos — para que nada quede dado por
      hecho. Después vienen las nueve unidades del temario, el formulario, los enunciados de los problemas,
      las tablas y el plan de estudio. <b>Las soluciones completas están en el Apéndice A</b>, al final:
      intenta cada problema en papel antes de consultarlas.</p>
      <p style="margin:0 0 3mm"><b>Simulador interactivo.</b> Diez calculadoras que acompañan la guía
      (diagrama de Moody, pérdidas en tuberías, punto de operación de bombas, NPSH y más):<br>
      <a href="%(sim)s">%(sim)s</a></p>
      <p style="margin:0"><b>Versión editable y código fuente:</b> <a href="%(repo)s">%(repo)s</a><br>
      Documento de uso personal para estudio. Verifica los valores de tablas contra la bibliografía
      oficial de tu curso antes de un examen.</p>
    </div>
  </div>
</div>
""" % {'tags': ''.join('<span class="tag">%s</span>' % t for t in TAGS),
       'np': NPAGES + FRONT_PAGES, 'sim': SIM_URL, 'repo': REPO_URL}

index = """
<div class="toc-head" id="indice">
  <h1>Índice general</h1>
  <p>Los números remiten al folio impreso al pie de cada página. Las soluciones de los problemas
     están numeradas correlativamente dentro del Apéndice&nbsp;A.</p>
</div>
<div class="toc">%s</div>
""" % ''.join(rows)

html = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
        '<title>Análisis de Fluidos — Guía completa</title><style>%s</style></head>'
        '<body class="front">%s%s</body></html>' % (CSS, cover, index))

io.open(os.path.join(OUT, 'front.html'), 'w', encoding='utf-8').write(html)
print('front.html listo ·', len(rows), 'entradas de índice · cuerpo:', NPAGES, 'páginas')
