# -*- coding: utf-8 -*-
"""Compone la guía de Análisis de Fluidos en un PDF único.

front.html  -> portada + índice (sin folio)
body.html   -> presentación + capítulos + apéndices (folio desde 1)
"""
import io, os, re, json, unicodedata
import markdown

SRC = os.path.abspath(os.path.join(OUT, '..', '..'))
OUT = os.path.dirname(os.path.abspath(__file__))
SIM_URL = 'https://claude.ai/code/artifact/fd0df986-6f68-4f0e-b21d-89bdad527700'
REPO_URL = 'https://github.com/luismodu27/materias-luis'

# (archivo, id, etiqueta corta, rótulo de capítulo)
CHAPTERS = [
    ('00-prerrequisitos.md',                    'cap-00', 'Prerrequisitos',        'Capítulo 0'),
    ('01-propiedades-de-los-fluidos.md',        'cap-01', 'Unidad 1',              'Unidad 1'),
    ('02-estatica-de-fluidos.md',               'cap-02', 'Unidad 2',              'Unidad 2'),
    ('03-cinematica-y-ecuaciones-fundamentales.md','cap-03','Unidad 3',            'Unidad 3'),
    ('04-analisis-dimensional-y-semejanza.md',  'cap-04', 'Unidad 4',              'Unidad 4'),
    ('05-flujo-en-tuberias.md',                 'cap-05', 'Unidad 5',              'Unidad 5'),
    ('06-flujo-externo.md',                     'cap-06', 'Unidad 6',              'Unidad 6'),
    ('07-turbomaquinaria.md',                   'cap-07', 'Unidad 7',              'Unidad 7'),
    ('08-medicion-e-instrumentacion.md',        'cap-08', 'Unidad 8',              'Unidad 8'),
    ('09-puente-potencia-fluida.md',            'cap-09', 'Unidad 9',              'Unidad 9'),
    ('10-formulario.md',                        'cap-10', 'Formulario',            'Anexo'),
    ('11-problemas-resueltos.md',               'cap-11', 'Problemas',             'Anexo'),
    ('12-tablas-de-propiedades.md',             'cap-12', 'Tablas',                'Anexo'),
    ('13-plan-de-estudio.md',                   'cap-13', 'Plan de estudio',       'Anexo'),
    ('14-glosario.md',                          'cap-14', 'Glosario',              'Anexo'),
]
FILE2ID = {c[0]: c[1] for c in CHAPTERS}
FILE2LBL = {
    '00-prerrequisitos.md': 'Capítulo 0 · Prerrequisitos',
    '01-propiedades-de-los-fluidos.md': 'Unidad 1 · Propiedades de los fluidos',
    '02-estatica-de-fluidos.md': 'Unidad 2 · Estática de fluidos',
    '03-cinematica-y-ecuaciones-fundamentales.md': 'Unidad 3 · Ecuaciones fundamentales',
    '04-analisis-dimensional-y-semejanza.md': 'Unidad 4 · Análisis dimensional',
    '05-flujo-en-tuberias.md': 'Unidad 5 · Flujo en tuberías',
    '06-flujo-externo.md': 'Unidad 6 · Flujo externo',
    '07-turbomaquinaria.md': 'Unidad 7 · Turbomaquinaria',
    '08-medicion-e-instrumentacion.md': 'Unidad 8 · Medición e instrumentación',
    '09-puente-potencia-fluida.md': 'Unidad 9 · Potencia fluida',
    '10-formulario.md': 'el Formulario',
    '11-problemas-resueltos.md': 'los Problemas',
    '12-tablas-de-propiedades.md': 'las Tablas de propiedades',
    '13-plan-de-estudio.md': 'el Plan de estudio',
    '14-glosario.md': 'el Glosario',
}

# --------------------------------------------------------------------------
def slug(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s or 'sec'

def strip_nav(md):
    out = []
    for line in md.split('\n'):
        t = line.strip()
        if t.startswith('[⬅'):
            continue
        if t.startswith('👉 **Empieza aquí'):
            continue
        out.append(line)
    return '\n'.join(out)

TITLE_FIX = {
 '# 00 · Prerrequisitos — todo lo que necesitas, re-explicado desde cero':
   '# Capítulo 0 · Prerrequisitos',
 '# Formulario completo — Análisis de Fluidos': '# Formulario completo',
 '# Problemas resueltos paso a paso': '# Problemas · 30 ejercicios tipo examen',
 '# Plan de estudio, errores comunes y estrategia de examen':
   '# Plan de estudio y estrategia de examen',
}
TEXT_FIX = [
 ('> **Cómo usar este archivo:** no lo leas de corrido como novela. Léelo una vez\n'
  '> completo (≈40 min) para saber qué hay adentro, y después regresa a la sección\n'
  '> específica cada vez que un tema de fluidos te mande aquí con un `> 🔗 CONEXIÓN`.',
  '> **Cómo usar este capítulo:** no lo leas de corrido como novela. Léelo una vez\n'
  '> completo (≈40 min) para saber qué hay adentro, y después regresa a la sección\n'
  '> específica cada vez que un tema de fluidos te mande aquí con una nota de CONEXIÓN.'),
 ('> **Cómo usar este archivo:** las soluciones están **plegadas**. Lee el enunciado,\n'
  '> resuélvelo en papel, y solo entonces haz clic en *"Ver solución"*. Si abres la\n'
  '> solución antes de intentarlo, no estás estudiando: estás leyendo.',
  '> **Cómo usar este capítulo:** aquí están solo los **enunciados**. Las soluciones\n'
  '> completas, paso a paso, están en el **Apéndice A**, al final del documento.\n'
  '> Resuelve cada problema en papel antes de ir a buscarlas: si lees la solución\n'
  '> antes de intentarlo, no estás estudiando, estás leyendo.'),
 ('las 15 preguntas del capítulo 0', 'las 15 preguntas del capítulo 0'),
]

def clean_md(md):
    for a, b in TITLE_FIX.items():
        md = md.replace(a, b)
    for a, b in TEXT_FIX:
        md = md.replace(a, b)
    # un '#' a inicio de línea sin espacio NO es encabezado (p. ej. "#2 del curso")
    md = re.sub(r'^(#+)(?=[^#\s])', r'\\\1', md, flags=re.M)
    # los índices internos de cada capítulo son redundantes con el índice general
    md = re.sub(r'\n## (?:Contenido|Índice)\n.*?(?=\n---\n|\n## |\n# )', '\n', md, flags=re.S)
    # una lista que sigue inmediatamente a un párrafo necesita línea en blanco
    lines = md.split('\n'); out = []; fence = False; ins = 0
    LIST = re.compile(r'^\s{0,3}(?:\d+[.)]|[-*+])\s')
    for i, l in enumerate(lines):
        if l.lstrip().startswith('```'):
            fence = not fence
        if (not fence and LIST.match(l) and out and out[-1].strip()
                and not LIST.match(out[-1]) and not out[-1].lstrip().startswith(('#', '|', '>'))):
            out.append(''); ins += 1
        out.append(l)
    md = '\n'.join(out)
    clean_md.inserted = getattr(clean_md, 'inserted', 0) + ins
    # enlaces a anclas que ya no existen -> texto plano
    md = re.sub(r'\[([^\]]+)\]\(#(?!cap-\d\d\b|indice\b|ap-a\b|ap-b\b|sol-)[^)]*\)', r'\1', md)
    return md

def rewrite_links(md):
    # simulador
    md = md.replace('](./herramientas/simulador-fluidos.html)', '](%s)' % SIM_URL)
    md = md.replace('`herramientas/simulador-fluidos.html`', '`simulador-fluidos.html`')
    # enlaces a otros capítulos -> ancla interna, con texto legible
    def repl(m):
        fname = m.group('f')
        lbl = FILE2LBL.get(fname)
        cid = FILE2ID.get(fname)
        if not cid:
            return m.group(0)
        return '[%s](#%s)' % (lbl, cid)
    md = re.sub(r'\[[^\]]*\]\(\./(?P<f>\d\d-[a-z0-9\-]+\.md)(?:#[^)]*)?\)', repl, md)
    md = re.sub(r'\[[^\]]*\]\(\./README\.md\)', '[el índice](#indice)', md)
    return md

def demote(md):
    """Si el archivo tiene varios H1, baja todo un nivel (menos el título)."""
    lines = md.split('\n')
    h1 = [i for i, l in enumerate(lines) if l.startswith('# ')]
    if len(h1) <= 1:
        return md, False
    first = h1[0]
    out = []
    fence = False
    for i, l in enumerate(lines):
        if l.startswith('```'):
            fence = not fence
        if not fence and i != first and re.match(r'^#{1,5} ', l):
            l = '#' + l
        out.append(l)
    return '\n'.join(out), True

DETAILS_RE = re.compile(r'<details>\s*<summary>(?P<sum>.*?)</summary>(?P<body>.*?)</details>', re.S)

def split_details(md):
    """Devuelve (md_sin_details, [(resumen, cuerpo_md), ...]) en orden."""
    found = []
    def repl(m):
        found.append((m.group('sum'), m.group('body')))
        return '@@DETAILS_%d@@' % (len(found) - 1)
    return DETAILS_RE.sub(repl, md), found

MD_EXT = ['tables', 'fenced_code', 'sane_lists', 'attr_list', 'md_in_html']

def md2html(md):
    return markdown.markdown(md, extensions=MD_EXT, output_format='html5')

# ---- post-proceso del HTML ------------------------------------------------
CALLOUTS = [('⚠️', 'warn'), ('⭐', 'star'), ('🔗', 'link'), ('💡', 'tip'), ('📝', 'tip'), ('🧮', 'tip')]

def style_blockquotes(html):
    def repl(m):
        inner = m.group(1)
        cls = 'quote'
        plain = re.sub(r'<[^>]+>', '', inner)[:6]
        for emo, c in CALLOUTS:
            if emo in plain:
                cls = c
                break
        return '<div class="callout %s">%s</div>' % (cls, inner)
    prev = None
    while prev != html:
        prev = html
        html = re.sub(r'<blockquote>(.*?)</blockquote>', repl, html, flags=re.S)
    return html

def size_pre(html):
    def repl(m):
        code = m.group(2)
        raw = re.sub(r'<[^>]+>', '', code)
        raw = raw.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&').replace('&quot;', '"')
        w = max((len(l) for l in raw.split('\n')), default=0)
        if w <= 76:   cls = 'c1'
        elif w <= 86: cls = 'c2'
        elif w <= 96: cls = 'c3'
        else:         cls = 'c4'
        lines = raw.rstrip('\n').split('\n')
        art = any(ch in raw for ch in '─│┌┐└┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬╱╲╭╮╯╰▓░█▲▼◄►↑↓⭐')
        if len(lines) <= 12 or (art and len(lines) <= 30):
            cls += ' keep'
        return '<pre class="%s"%s><code>%s</code></pre>' % (cls, m.group(1), code)
    return re.sub(r'<pre([^>]*)><code[^>]*>(.*?)</code></pre>', repl, html, flags=re.S)

def add_ids(html, prefix, toc, level_max=2):
    """Numera y ancla h1..h3; alimenta el TOC con h1(cap) y h2(sección)."""
    counter = [0]
    def repl(m):
        lvl = int(m.group(1)); txt = m.group(2)
        counter[0] += 1
        hid = '%s-h%d' % (prefix, counter[0])
        mark = ''
        if lvl <= level_max:
            toc.append({'lvl': lvl, 'txt': re.sub(r'<[^>]+>', '', txt).strip(), 'id': hid})
            mark = '<span class="pm">Z%sZ</span>' % re.sub(r'[^A-Za-z0-9]', '', hid)
        return '<h%d id="%s">%s%s</h%d>' % (lvl, hid, mark, txt, lvl)
    return re.sub(r'<h([1-6])>(.*?)</h\1>', repl, html, flags=re.S)

# --------------------------------------------------------------------------
def build():
    toc = []
    body_parts = []
    solutions = []      # (num, titulo, html)
    quiz_answers = None

    # ---------- presentación (del README del curso) ----------
    rd = io.open(os.path.join(SRC, 'README.md'), encoding='utf-8').read()
    rd = strip_nav(rd)
    rd = clean_md(rd)
    # quitar el índice de archivos y la sección de herramienta (se reemplazan)
    rd = re.sub(r'## 2\. Índice de la guía.*?(?=## 3\. Cómo usar)', '', rd, flags=re.S)
    rd = rewrite_links(rd)
    rd = rd.replace('# Análisis de Fluidos — Guía completa', '# Presentación del curso')
    rd = re.sub(r'(?:^> .*\n)+', '', rd, count=1, flags=re.M)
    rd = rd.replace('## 3. Cómo usar esta guía', '## 2. Cómo usar esta guía')
    rd = rd.replace('## 4. Bibliografía recomendada', '## 3. Bibliografía recomendada')
    rd = rd.replace('## 5. Evaluación típica del curso', '## 4. Evaluación típica del curso')
    rd = re.sub(r'\n1\. \*\*Lee `00-prerrequisitos\.md` primero\.\*\*',
                '\n1. **Lee el capítulo 0 (Prerrequisitos) primero.**', rd)
    rd = rd.replace('haz los problemas\n   de esa unidad en [los Problemas](#cap-11) **tapando la solución**',
                    'haz los problemas\n   del anexo de problemas **sin abrir el apéndice de soluciones**')
    h = md2html(rd)
    h = style_blockquotes(h); h = size_pre(h)
    h = add_ids(h, 'pres', toc)
    body_parts.append('<section class="chapter" id="presentacion">%s</section>' % h)

    # ---------- capítulos ----------
    for fname, cid, short, kind in CHAPTERS:
        md = io.open(os.path.join(SRC, fname), encoding='utf-8').read()
        md = strip_nav(md)
        md = clean_md(md)
        md = rewrite_links(md)
        md, dem = demote(md)
        md, details = split_details(md)

        if fname == '11-problemas-resueltos.md':
            # el índice interno del anexo sobra: el TOC general ya lo cubre
            md = re.sub(r'## Índice\n.*?(?=\n# )', '', md, flags=re.S)
            # la tabla resumen de resultados es spoiler -> al apéndice
            m = re.search(r'\n## 📊 Tabla resumen de resultados.*?(?=\n---|\Z)', md, flags=re.S)
            resumen_md = m.group(0) if m else ''
            if m:
                md = md.replace(m.group(0), '')
        else:
            resumen_md = ''

        html = md2html(md)
        html = style_blockquotes(html)
        html = size_pre(html)

        # --- reinsertar / desviar los <details> ---
        if fname == '11-problemas-resueltos.md':
            # cada details corresponde al Problema n en orden
            nums = re.findall(r'<h2[^>]*>\s*Problema (\d+)\s*—\s*(.*?)</h2>', html) or \
                   re.findall(r'<h3[^>]*>\s*Problema (\d+)\s*—\s*(.*?)</h3>', html)
            for i, (summ, dbody) in enumerate(details):
                n = nums[i][0] if i < len(nums) else str(i + 1)
                t = nums[i][1] if i < len(nums) else ''
                sh = md2html(dbody)
                sh = style_blockquotes(sh); sh = size_pre(sh)
                solutions.append((n, t, sh))
                html = html.replace('<p>@@DETAILS_%d@@</p>' % i,
                    '<p class="xref">→ Solución completa en el <b>Apéndice A</b>, '
                    '<a href="#sol-%s">solución del problema %s</a>.</p>' % (n, n))
                html = html.replace('@@DETAILS_%d@@' % i, '')
            if resumen_md:
                rh = md2html(resumen_md)
                rh = style_blockquotes(rh); rh = size_pre(rh)
                globals()['RESUMEN_HTML'] = rh
        elif fname == '00-prerrequisitos.md':
            for i, (summ, dbody) in enumerate(details):
                qh = md2html(dbody)
                qh = style_blockquotes(qh); qh = size_pre(qh)
                quiz_answers = qh
                html = html.replace('<p>@@DETAILS_%d@@</p>' % i,
                    '<p class="xref">→ Respuestas en el <b>Apéndice B</b>, al final del documento.</p>')
                html = html.replace('@@DETAILS_%d@@' % i, '')
        else:
            for i, (summ, dbody) in enumerate(details):
                html = html.replace('@@DETAILS_%d@@' % i, md2html(dbody))

        html = add_ids(html, cid, toc)
        # el primer h1 recibe el id del capítulo
        html = re.sub(r'<h1 id="[^"]*">', '<h1 id="%s">' % cid, html, count=1)
        for t in toc:
            if t['id'] == cid + '-h1':
                t['id'] = cid + '-h1'
        body_parts.append('<section class="chapter" id="sec-%s">%s</section>' % (cid, html))

    # ---------- Apéndice A ----------
    ap = ['<section class="chapter" id="ap-a">',
          '<h1 id="ap-a"><span class="pm">ZapaZ</span>Apéndice A · Soluciones de los problemas</h1>',
          '<p class="lead">Las soluciones de los 30 problemas del anexo, paso a paso, con verificación '
          'e interpretación física. Intenta cada problema en papel antes de consultar esta sección: '
          'leer una solución no es estudiar.</p>']
    toc.append({'lvl': 1, 'txt': 'Apéndice A · Soluciones de los problemas', 'id': 'apa'})
    for n, t, sh in solutions:
        ap.append('<h2 id="sol-%s" class="soltitle">Solución del problema %s <span class="soldash">—</span> %s</h2>' % (n, n, t))
        ap.append(sh)
    if 'RESUMEN_HTML' in globals():
        ap.append('<div id="sol-resumen">%s</div>' % globals()['RESUMEN_HTML'])
    ap.append('</section>')
    body_parts.append('\n'.join(ap))

    # ---------- Apéndice B ----------
    if quiz_answers:
        toc.append({'lvl': 1, 'txt': 'Apéndice B · Respuestas del autodiagnóstico', 'id': 'apb'})
        body_parts.append(
            '<section class="chapter" id="ap-b"><h1 id="ap-b"><span class="pm">ZapbZ</span>Apéndice B · Respuestas del autodiagnóstico</h1>'
            '<p class="lead">Respuestas a las 15 preguntas del capítulo 0. Si fallaste más de cuatro, '
            'regresa a la sección correspondiente antes de seguir.</p>' + quiz_answers + '</section>')

    io.open(os.path.join(OUT, 'toc.json'), 'w', encoding='utf-8').write(json.dumps(toc, ensure_ascii=False))
    return '\n'.join(body_parts), toc

# --------------------------------------------------------------------------
CSS = io.open(os.path.join(OUT, 'print.css'), encoding='utf-8').read()

def page(title, body, cls=''):
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            '<title>%s</title><style>%s</style></head><body class="%s">%s</body></html>'
            % (title, CSS, cls, body))

if __name__ == '__main__':
    body_html, toc = build()
    io.open(os.path.join(OUT, 'body.html'), 'w', encoding='utf-8').write(
        page('Análisis de Fluidos — Guía completa', body_html))
    print('capítulos OK · entradas de TOC:', len(toc))
    print('  líneas en blanco insertadas antes de listas:', getattr(clean_md, 'inserted', 0))
    print('  H1:', sum(1 for t in toc if t['lvl'] == 1), ' H2:', sum(1 for t in toc if t['lvl'] == 2))
