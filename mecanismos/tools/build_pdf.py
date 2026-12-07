#!/usr/bin/env python3
"""Genera el HTML de impresión del que sale guia-mecanismos.pdf.

Se ejecuta dos veces: la primera sin números de página (para medir dónde cae
cada capítulo) y la segunda con el mapa de páginas ya resuelto, que llega en
paginas.json. Los marcadores ⟦id⟧ son el enlace entre ambas pasadas: se
imprimen en blanco sobre blanco pero sí quedan en la capa de texto del PDF,
así que se pueden localizar página por página.
"""
import base64, html, json, re, sys
from pathlib import Path
from mdconv import convert, slug
from build import (CHAPTERS, FONT_CSS, katex_css, KATEX_JS, SRC, B)

PAGEMAP = B / 'paginas.json'
OUT = B / 'print.html'

pages = {}
if PAGEMAP.exists():
    pages = json.loads(PAGEMAP.read_text())


def build():
    arts, toc = [], []
    for cid, short, num in CHAPTERS:
        raw = (SRC / (cid + '.md')).read_text(encoding='utf-8')
        m = re.match(r'^#\s+(.*?)\n', raw)
        title = m.group(1).strip() if m else short
        body_md = raw[m.end():] if m else raw
        body_md = re.sub(r'\n---\n+\*\*(Anterior|Siguiente)\b.*$', '\n', body_md, flags=re.S)
        # El índice de cada capítulo es redundante con el índice general.
        body_md = re.sub(r'\n## Índice\n.*?(?=\n---\n)', '\n', body_md, flags=re.S)

        body, heads = convert(body_md, cid, link_mode='doc')
        # Marcador invisible en cada h2: ubicar las secciones por su texto
        # fallaba con títulos genéricos ("Problemas" casa con cualquier
        # párrafo que mencione la palabra).
        body = re.sub(r'(<h2 id="([^"]+)">)',
                      lambda m: m.group(1) + '<span class="pmark">⟦%s⟧</span>' % m.group(2),
                      body)
        display = 'Índice general' if cid == 'README' else \
            re.sub(r'^\d\d\s*[—-]\s*', '', title).strip()

        mark = '<span class="pmark">⟦%s⟧</span>' % cid
        head = ('<header class="chead">%s<div class="cnum">%s</div>'
                '<h1 id="ch-%s">%s%s</h1></header>'
                % ('<div class="ceyebrow">Capítulo</div>' if num else '',
                   num or '—', cid, mark, html.escape(display)))
        arts.append('<section class="chapter">%s%s</section>' % (head, body))

        secs = [(t, i) for lvl, t, i in heads
                if lvl == 2 and t.strip().lower() not in ('índice', 'indice')]
        toc.append((cid, num, display, secs))
    return arts, toc


ARTS, TOC = build()


def leader(label, key, cls=''):
    pg = pages.get(key)
    return ('<li class="%s"><a href="#%s"><span class="tl">%s</span>'
            '<span class="td"></span><span class="tp">%s</span></a></li>'
            % (cls, key if key.startswith('ch-') else key,
               html.escape(label), pg if pg else ''))


toc_html = []
for cid, num, display, secs in TOC:
    toc_html.append(leader(('%s  %s' % (num, display)) if num else display,
                           'ch-' + cid, 'tc-ch'))
    for t, i in secs:
        toc_html.append(leader(t, i, 'tc-sec'))
TOC_HTML = '<ol class="toc">%s</ol>' % ''.join(toc_html)

CSS = FONT_CSS + katex_css() + r"""
@page{ size: letter; margin: 19mm 18mm 16mm; }
*{box-sizing:border-box}
:root{
  --ink:#12202B; --ink2:#4E5F6A; --ink3:#7C8D97;
  --rule:#C9D2D8; --rule2:#E2E8EC; --tint:#F3F6F8;
  --blue:#17557F; --brass:#8A6112; --brass-soft:#FBF5E7;
  --serif:'Plex Serif',Georgia,serif;
  --cond:'Plex Cond',Arial,sans-serif;
  --mono:'Plex Mono',Consolas,monospace;
}
html,body{margin:0;padding:0}
body{font-family:var(--serif); font-size:10.2pt; line-height:1.52; color:var(--ink);
  background:#fff; -webkit-print-color-adjust:exact; print-color-adjust:exact}
a{color:var(--blue); text-decoration:none}
p{margin:0 0 .62em; orphans:3; widows:3}
strong{font-weight:600}
.pmark{color:#fff; font-size:1px; line-height:0}
.anchor{display:none}

/* -------------------------------------------------------------- portada */
.cover{height:calc(100vh - 36mm); display:flex; flex-direction:column;
  justify-content:center; break-after:page; text-align:left}
.cover .rule{width:52px;height:2px;background:var(--brass);margin:0 0 22px}
.cover .kicker{font-family:var(--cond); font-size:10pt; font-weight:600;
  letter-spacing:.2em; text-transform:uppercase; color:var(--ink3); margin:0 0 10px}
.cover h1{font-family:var(--cond); font-weight:600; font-size:52pt; line-height:.98;
  letter-spacing:-.02em; margin:0}
.cover .sub{font-family:var(--cond); font-size:16pt; color:var(--ink2); margin:10px 0 0}
.cover .meta{margin-top:auto; font-family:var(--cond); font-size:9.5pt; color:var(--ink3);
  border-top:1px solid var(--rule); padding-top:12px; display:flex; justify-content:space-between}
.cover .blurb{margin:34px 0 0; max-width:34em; font-size:10.5pt; color:var(--ink2)}

/* ---------------------------------------------------------------- índice */
.tocpage{break-after:page}
.tocpage h2{font-family:var(--cond); font-size:20pt; font-weight:600; margin:0 0 4px}
.tocpage .hint{font-family:var(--cond); font-size:9pt; color:var(--ink3);
  border-bottom:1px solid var(--rule); padding-bottom:10px; margin:0 0 14px}
ol.toc{list-style:none; margin:0; padding:0; font-family:var(--cond)}
ol.toc a{display:flex; align-items:baseline; gap:6px; color:inherit; text-decoration:none}
.tl{white-space:nowrap; overflow:hidden; text-overflow:ellipsis}
.td{flex:1; border-bottom:1px dotted var(--rule); transform:translateY(-3px); min-width:14px}
.tp{font-variant-numeric:tabular-nums; color:var(--ink2); font-size:9.5pt}
li.tc-ch{margin:11px 0 2px; font-size:11.5pt; font-weight:600}
li.tc-ch .tl{color:var(--ink)}
li.tc-ch .tp{color:var(--brass); font-weight:600}
li.tc-sec{font-size:9.3pt; color:var(--ink2); margin:1px 0 1px 15px}

/* ------------------------------------------------------------- capítulos */
.chapter{break-before:page}
.chead{display:grid; grid-template-columns:auto 1fr; gap:0 14px;
  align-items:end; border-bottom:1.5px solid var(--ink); padding-bottom:9px; margin:0 0 20px}
.ceyebrow{grid-column:2; font-family:var(--cond); font-size:8.5pt; font-weight:600;
  letter-spacing:.18em; text-transform:uppercase; color:var(--ink3)}
.cnum{grid-row:1/3; font-family:var(--cond); font-size:40pt; font-weight:600;
  line-height:.85; color:var(--brass); font-variant-numeric:tabular-nums}
.chead h1{grid-column:2; font-family:var(--cond); font-weight:600; font-size:25pt;
  line-height:1.05; letter-spacing:-.015em; margin:0}

h2,h3,h4,h5{font-family:var(--cond); font-weight:600; line-height:1.2;
  break-after:avoid; margin:0}
h2{font-size:14.5pt; margin:1.5em 0 .42em; padding-top:.34em; border-top:1px solid var(--rule)}
h3{font-size:11.8pt; margin:1.25em 0 .34em}
h4{font-size:10.2pt; margin:1em 0 .28em; color:var(--ink2)}
h5{font-size:9.4pt; margin:.9em 0 .25em; color:var(--ink2)}
.chapter>h2:first-of-type{border-top:0; padding-top:0; margin-top:.2em}
hr{border:0;height:1px;background:var(--rule2);margin:1.5em 0 0}
hr + h2{border-top:0; padding-top:0; margin-top:.75em}

ul,ol:not(.toc){margin:0 0 .7em; padding-left:1.25em}
li{margin:.16em 0}
li.task{list-style:none;margin-left:-1.25em}
.cbx{display:inline-block;width:.78em;height:.78em;border:1px solid var(--ink3);
  border-radius:1px;margin-right:.45em;vertical-align:-1px}
.cbx.done{background:var(--ink3)}

blockquote{margin:.85em 0; padding:.5em .85em; background:var(--tint);
  border-left:2pt solid var(--blue); break-inside:avoid}
blockquote>*:last-child{margin-bottom:0}
blockquote.warn{border-left-color:#96660C;background:#FDF7EC}
blockquote.key{border-left-color:var(--brass);background:var(--brass-soft)}

pre{margin:.7em 0; padding:8px 10px; background:var(--tint);
  border:1px solid var(--rule2); border-radius:2px; break-inside:avoid;
  white-space:pre-wrap; word-break:break-word}
pre code{font-family:var(--mono); font-size:7.6pt; line-height:1.42}
:not(pre)>code{font-family:var(--mono); font-size:.86em; background:var(--tint);
  border:1px solid var(--rule2); border-radius:2px; padding:0 .22em}
.codewrap{position:relative}
.code-lang{display:none}
figure.dgm{margin:.85em 0; padding:0; border:1px solid var(--rule); border-radius:2px;
  break-inside:avoid; background:#fff}
figure.dgm pre{background:transparent;border:0;margin:0;padding:9px 10px;white-space:pre}
figure.dgm pre code{font-size:7.1pt; line-height:1.32; color:var(--ink2)}

.tablewrap{margin:.85em 0; border:1px solid var(--rule); border-radius:2px;
  break-inside:avoid; overflow:hidden}
table{border-collapse:collapse;width:100%;font-size:8.6pt}
thead th{font-family:var(--cond); font-size:7.6pt; font-weight:600; letter-spacing:.06em;
  text-transform:uppercase; color:var(--ink2); text-align:left; padding:5px 7px;
  background:var(--tint); border-bottom:1px solid var(--rule)}
td{padding:4.5px 7px;border-bottom:1px solid var(--rule2);vertical-align:top;
  font-variant-numeric:tabular-nums}
tbody tr:last-child td{border-bottom:0}

.mathblock{margin:.7em 0; break-inside:avoid; text-align:center}
.mathblock.key{background:var(--brass-soft);border:1px solid #E0CDA0;
  border-radius:2px;padding:7px 9px}
.katex{font-size:1.0em}
.katex-display{margin:0}
.mathblock.key .katex .fbox,.mathblock.key .katex .boxpad{border-color:transparent}
.katex .fbox,.katex .boxpad{border-color:var(--brass)}

details{margin:.85em 0;border:1px solid var(--rule);border-radius:2px;background:#fff}
details>summary{list-style:none; padding:5px 9px; background:var(--tint);
  border-bottom:1px solid var(--rule); font-family:var(--cond); font-size:8.4pt;
  font-weight:600; letter-spacing:.09em; text-transform:uppercase; color:var(--blue)}
details>summary::-webkit-details-marker{display:none}
details>*:not(summary){margin-left:10px;margin-right:10px}
details>*:not(summary):first-of-type{margin-top:9px}
details>*:not(summary):last-child{margin-bottom:10px}
"""

DOC = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Mecanismos — Guía completa</title><style>%s</style></head><body>

<section class="cover">
  <p class="kicker">Ingeniería Mecatrónica · 5.º semestre</p>
  <div class="rule"></div>
  <h1>Mecanismos</h1>
  <p class="sub">Guía completa</p>
  <p class="blurb">Doce capítulos: desde los prerrequisitos de cálculo, álgebra
  vectorial, estática y dinámica — re-explicados desde cero — hasta síntesis
  dimensional, levas y trenes planetarios. Todos los ejemplos numéricos están
  verificados computacionalmente.</p>
  <div class="meta"><span>Análisis y síntesis de mecanismos planos</span>
  <span>%d capítulos · %d problemas resueltos</span></div>
</section>

<section class="tocpage">
  <h2>Contenido</h2>
  <p class="hint">Los números remiten a la página impresa. En pantalla, cada
  entrada es un enlace.</p>
  %s
</section>

%s

<script>%s</script>
<script>
document.querySelectorAll('details').forEach(d=>d.open=true);
document.querySelectorAll('.tex').forEach(el=>{
  const disp = el.classList.contains('tex-d'), src = el.textContent;
  try{
    katex.render(src, el, {displayMode:disp, throwOnError:false, strict:false,
                           trust:true, output:'html'});
    if(disp && el.parentElement.classList.contains('mathblock') && src.includes('\\\\boxed'))
      el.parentElement.classList.add('key');
  }catch(e){}
});
document.querySelectorAll('blockquote').forEach(b=>{
  const t=b.textContent.slice(0,180);
  if(/⚠️|❌|Advertencia|Cuidado|trampa/i.test(t)) b.classList.add('warn');
  else if(/🔑|🎯|Regla de oro|La idea central/i.test(t)) b.classList.add('key');
});
document.title='listo';
</script></body></html>""" % (
    CSS, len(CHAPTERS) - 1,
    sum(len(re.findall(r'<details>', a)) for a in ARTS),
    TOC_HTML, '\n'.join(ARTS), KATEX_JS)

OUT.write_text(DOC, encoding='utf-8')
(B / 'toc.json').write_text(json.dumps(
    [[cid, [[t, i] for t, i in secs]] for cid, num, disp, secs in TOC],
    ensure_ascii=False), encoding='utf-8')
print('print.html escrito (%.2f MB) · páginas conocidas: %d' % (
    OUT.stat().st_size / 1e6, len(pages)))
