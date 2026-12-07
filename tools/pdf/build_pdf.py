#!/usr/bin/env python3
"""Genera un PDF único a partir de la guía en markdown."""
import re, os, sys, html, pathlib, markdown

SRC = pathlib.Path(__file__).resolve().parents[2] / 'maquinas-electricas'
OUT = pathlib.Path(os.environ.get('BUILD_DIR', '/tmp/guia-build'))
KATEX = OUT / 'katex'

# orden y titulo de cada capitulo del PDF
CHAPTERS = [
    ('README.md',                        'Presentación'),
    ('00-prerrequisitos.md',             'Módulo 0 · Prerrequisitos'),
    ('01-circuitos-magneticos.md',       'Unidad 1 · Circuitos magnéticos'),
    ('02-transformadores.md',            'Unidad 2 · Transformadores'),
    ('03-maquinas-cd.md',                'Unidad 3 · Máquinas de CD'),
    ('04-maquinas-sincronas.md',         'Unidad 4 · Máquinas síncronas'),
    ('05-maquinas-induccion.md',         'Unidad 5 · Máquinas de inducción'),
    ('06-motores-especiales.md',         'Unidad 6 · Motores especiales'),
    ('07-formulario.md',                 'Formulario'),
    ('08-problemas-resueltos.md',        'Problemas resueltos'),
    ('09-glosario-y-placa-de-datos.md',  'Glosario y placa de datos'),
    ('10-plan-de-estudio.md',            'Plan de estudio'),
]

# secciones especificas del chat, sin sentido en un PDF que se comparte
DROP_SECTIONS = [
    ('README.md',            '## Cómo pedirme cosas en este chat'),
    ('10-plan-de-estudio.md','## Parte 7 — Qué pedirme en este chat'),
    ('README.md',            '## Cómo usar esta guía'),   # el indice del PDF lo sustituye
]

def drop_section(text, heading):
    """elimina desde 'heading' hasta el siguiente encabezado del mismo nivel"""
    lvl = len(heading) - len(heading.lstrip('#'))
    lines, out, skip = text.split('\n'), [], False
    for l in lines:
        if l.strip() == heading:
            skip = True; continue
        if skip:
            m = re.match(r'^(#{1,6})\s', l)
            if m and len(m.group(1)) <= lvl: skip = False
            elif l.strip() == '---': continue
            else: continue
        out.append(l)
    return '\n'.join(out)

def preprocess(md, fname):
    for f, h in DROP_SECTIONS:
        if f == fname: md = drop_section(md, h)
    # navegacion entre archivos: no aplica en un documento unico
    md = re.sub(r'^\*\*(Anterior|Siguiente|Inicio):.*$', '', md, flags=re.M)
    md = re.sub(r'^\*\*Anterior:\*\*.*$', '', md, flags=re.M)
    # enlaces a otros .md -> texto plano
    md = re.sub(r'\[([^\]]+)\]\((?:\./)?[\w.\-]+\.md(?:#[^)]*)?\)', r'\1', md)
    md = re.sub(r'\[([^\]]+)\]\(#[^)]*\)', r'\1', md)
    # checkboxes -> simbolo imprimible
    md = md.replace('- [ ] ', '- ☐ ')
    # <details> -> caja "Solución" siempre visible
    md = re.sub(r'<details>\s*\n?\s*<summary>(.*?)</summary>',
                lambda m: '\n@@SOLBEG:' + re.sub(r'<[^>]+>', '', m.group(1)).strip() + '@@\n',
                md, flags=re.S)
    md = md.replace('</details>', '\n@@SOLEND@@\n')
    return md

MATH, CODE = [], []

def stash_blocks(md):
    """saca bloques ```math y ``` antes de pasar por markdown"""
    def repl(m):
        lang, body = m.group(1).strip(), m.group(2)
        if lang == 'math':
            MATH.append(body.strip()); return f'\n@@MATHD{len(MATH)-1}@@\n'
        CODE.append(body); return f'\n@@CODE{len(CODE)-1}@@\n'
    return re.sub(r'```(\w*)\n(.*?)```', repl, md, flags=re.S)

INL = []
def stash_inline(md):
    def repl(m):
        INL.append(m.group(1)); return f'@@MATHI{len(INL)-1}@@'
    return re.sub(r'(?<!\\)\$([^$\n]+?)(?<!\\)\$', repl, md)

def restore(h):
    h = re.sub(r'<p>@@MATHD(\d+)@@</p>',
               lambda m: f'<div class="mathd">$${html.escape(MATH[int(m.group(1))])}$$</div>', h)
    h = re.sub(r'@@MATHD(\d+)@@',
               lambda m: f'<div class="mathd">$${html.escape(MATH[int(m.group(1))])}$$</div>', h)
    h = re.sub(r'<p>@@CODE(\d+)@@</p>',
               lambda m: f'<pre>{html.escape(CODE[int(m.group(1))])}</pre>', h)
    h = re.sub(r'@@CODE(\d+)@@',
               lambda m: f'<pre>{html.escape(CODE[int(m.group(1))])}</pre>', h)
    h = re.sub(r'@@MATHI(\d+)@@',
               lambda m: f'<span class="mathi">${html.escape(INL[int(m.group(1))])}$</span>', h)
    h = re.sub(r'<p>@@SOLBEG:(.*?)@@</p>',
               lambda m: f'<div class="sol"><div class="sol-h">{m.group(1)}</div>', h)
    h = h.replace('<p>@@SOLEND@@</p>', '</div>')
    return h

def slug(s, used):
    s = re.sub(r'[^\w\s\-·]', '', s, flags=re.U).strip().lower()
    s = re.sub(r'[\s·]+', '-', s)[:60] or 'sec'
    n, base = 1, s
    while s in used: n += 1; s = f'{base}-{n}'
    used.add(s); return s

def build():
    used, toc, body = set(), [], []
    for fname, title in CHAPTERS:
        md = preprocess((SRC / fname).read_text(), fname)
        md = stash_inline(stash_blocks(md))
        h = markdown.markdown(md, extensions=['tables', 'sane_lists', 'attr_list'])
        h = restore(h)
        cid = slug(title, used)
        toc.append((1, title, cid))          # el capítulo va antes que sus secciones
        # el h1 del archivo se sustituye por el título de capítulo
        h = re.sub(r'<h1>.*?</h1>', '', h, count=1, flags=re.S)
        # anclas + marcadores invisibles para localizar la página de cada sección
        def anchor(m):
            lvl, txt = m.group(1), m.group(2)
            plain = re.sub(r'<[^>]+>', '', txt)
            sid = slug(plain, used)
            if lvl == '2':
                toc.append((2, plain, sid))
            return (f'<h{lvl} id="{sid}">'
                    f'<span class="mk">⟦{sid}⟧</span>{txt}</h{lvl}>')
        h = re.sub(r'<h([23])>(.*?)</h\1>', anchor, h, flags=re.S)
        body.append(f'<section class="chap" id="{cid}">'
                    f'<h1><span class="mk">⟦{cid}⟧</span>{html.escape(title)}</h1>{h}</section>')
    return toc, '\n'.join(body)

def toc_html(toc):
    rows = []
    for lvl, txt, sid in toc:
        rows.append(f'<div class="toc{lvl}"><span class="tt">{html.escape(txt)}</span>'
                    f'<span class="dots"></span><span class="pg" data-id="{sid}">99</span></div>')
    return '<section class="toc"><h1>Índice</h1>' + '\n'.join(rows) + '</section>'

CSS = open(OUT / 'style.css').read()

def page_html(toc, body):
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8">
<link rel="stylesheet" href="katex/katex.min.css">
<style>{CSS}</style></head><body>
{toc_html(toc)}
{body}
<script src="katex/katex.min.js"></script>
<script src="katex/auto-render.min.js"></script>
<script>
renderMathInElement(document.body, {{
  delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],
  throwOnError:false, errorColor:'#c00', strict:false, trust:true
}});
window.__katexErrors=[].map.call(document.querySelectorAll('.katex-error'),
  function(e){{return (e.getAttribute('title')||e.textContent||'').slice(0,160);}});
document.title='listo';
</script></body></html>'''

if __name__ == '__main__':
    toc, body = build()
    (OUT / 'body.html').write_text(page_html(toc, body))
    print(f'HTML generado: {len(body)} bytes · {len(MATH)} bloques math · '
          f'{len(INL)} math inline · {len(CODE)} bloques de código · {len(toc)} entradas de índice')
