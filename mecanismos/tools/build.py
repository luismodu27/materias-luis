#!/usr/bin/env python3
"""Compila los 12 capítulos de la guía en una sola página autocontenida."""
import base64, html, json, os, re, sys
from pathlib import Path
from mdconv import convert, slug

SRC = Path('/home/user/materias-luis/mecanismos')
OUT = Path('/home/user/materias-luis/mecanismos/guia-mecanismos.html')
B = Path(__file__).parent

CHAPTERS = [
    ('README',                 'Índice',            None),
    ('00-prerrequisitos',      'Prerrequisitos',    '00'),
    ('01-fundamentos',         'Fundamentos',       '01'),
    ('02-posicion',            'Posición',          '02'),
    ('03-velocidad',           'Velocidad',         '03'),
    ('04-aceleracion',         'Aceleración',       '04'),
    ('05-fuerzas',             'Fuerzas',           '05'),
    ('06-levas',               'Levas',             '06'),
    ('07-engranes',            'Engranes',          '07'),
    ('08-sintesis',            'Síntesis',          '08'),
    ('09-formulario',          'Formulario',        '09'),
    ('10-problemas-resueltos', 'Problemas',         '10'),
    ('11-errores-frecuentes',  'Errores',           '11'),
]

# --------------------------------------------------------------- recursos

def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()

def font_face(family, weight, style, path, extra=''):
    return ("@font-face{font-family:'%s';font-style:%s;font-weight:%d;"
            "font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');%s}"
            % (family, style, weight, b64(path), extra))

PLEX = B / 'plex'
def plex(fam, w, st):
    return PLEX / fam / 'files' / ('%s-latin-%d-%s.woff2' % (fam, w, st))

FONT_CSS = ''.join([
    font_face('Plex Serif', 400, 'normal', plex('ibm-plex-serif', 400, 'normal')),
    font_face('Plex Serif', 400, 'italic', plex('ibm-plex-serif', 400, 'italic')),
    font_face('Plex Serif', 600, 'normal', plex('ibm-plex-serif', 600, 'normal')),
    font_face('Plex Cond', 500, 'normal', plex('ibm-plex-sans-condensed', 500, 'normal')),
    font_face('Plex Cond', 600, 'normal', plex('ibm-plex-sans-condensed', 600, 'normal')),
    font_face('Plex Mono', 400, 'normal', plex('ibm-plex-mono', 400, 'normal')),
])

KATEX_FONTS = ['Main-Regular', 'Main-Bold', 'Main-Italic', 'Main-BoldItalic',
               'Math-Italic', 'Math-BoldItalic', 'AMS-Regular',
               'Size1-Regular', 'Size2-Regular', 'Size3-Regular', 'Size4-Regular']

def katex_css():
    css = (B / 'package/dist/katex.min.css').read_text()
    keep = set(KATEX_FONTS)
    # descarta @font-face de familias que no usamos
    def drop(m):
        block = m.group(0)
        f = re.search(r'fonts/KaTeX_([A-Za-z0-9-]+)\.woff2', block)
        return block if (f and f.group(1) in keep) else ''
    css = re.sub(r'@font-face\{[^}]*\}', drop, css)
    for name in KATEX_FONTS:
        data = b64(B / ('package/dist/fonts/KaTeX_%s.woff2' % name))
        css = re.sub(
            r'url\(fonts/KaTeX_%s\.woff2\)\s*format\("woff2"\)\s*,\s*'
            r'url\(fonts/KaTeX_%s\.woff\)\s*format\("woff"\)\s*,\s*'
            r'url\(fonts/KaTeX_%s\.ttf\)\s*format\("truetype"\)' % (name, name, name),
            'url(data:font/woff2;base64,%s) format("woff2")' % data, css)
    css = re.sub(r'url\(fonts/[^)]*\)\s*format\("[a-z]+"\)\s*,?\s*', '', css)
    return css

KATEX_JS = (B / 'package/dist/katex.min.js').read_text().replace('</script', '<\\/script')

# --------------------------------------------------------------- contenido

def plain(text):
    """Texto plano para el índice de búsqueda."""
    t = re.sub(r'^```.*?^```', ' ', text, flags=re.S | re.M)
    t = re.sub(r'\$\$?[^$]*\$\$?', ' ', t)
    t = re.sub(r'`[^`]*`', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'[#*_>|`-]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def build_chapters():
    arts, nav, index = [], [], []
    for cid, short, num in CHAPTERS:
        raw = (SRC / (cid + '.md')).read_text(encoding='utf-8')

        m = re.match(r'^#\s+(.*?)\n', raw)
        title = m.group(1).strip() if m else short
        body_md = raw[m.end():] if m else raw
        # el pie de navegación entre archivos lo reemplaza el paginador
        body_md = re.sub(r'\n---\n+\*\*(Anterior|Siguiente)\b.*$', '\n', body_md, flags=re.S)

        body, heads = convert(body_md, cid)

        display = re.sub(r'^\d\d\s*[—-]\s*', '', title).strip()
        if cid == 'README':
            display = 'Índice general'
        badge = ('<span class="cbadge">%s</span>' % num) if num else ''
        header = ('<header class="chead">%s<div><p class="ceyebrow">%s</p>'
                  '<h1>%s</h1></div></header>'
                  % (badge, 'Capítulo %s' % num if num else 'Guía completa',
                     html.escape(display)))
        arts.append('<article class="chapter" id="ch-%s" hidden>%s%s</article>'
                    % (cid, header, body))

        secs = [(t, i) for lvl, t, i in heads
                if lvl == 2 and t.strip().lower() not in ('índice', 'indice')]
        nav.append({'id': cid, 'short': short, 'num': num,
                    'title': display, 'secs': [{'t': t, 'i': i} for t, i in secs]})

        # índice de búsqueda por sección de nivel 2
        parts = re.split(r'^##\s+(.*)$', body_md, flags=re.M)
        lead = plain(parts[0])
        if lead:
            index.append({'c': cid, 'h': display, 'i': 'ch-' + cid, 't': lead[:2500].lower()})
        for k in range(1, len(parts), 2):
            htitle = parts[k].strip()
            index.append({'c': cid, 'h': plain(htitle),
                          'i': '%s--%s' % (cid, slug(htitle)),
                          't': (plain(htitle) + ' ' + plain(parts[k + 1]))[:2500].lower()})
    return '\n'.join(arts), nav, index


ARTICLES, NAV, INDEX = build_chapters()

# --------------------------------------------------------------------- css

CSS = FONT_CSS + katex_css() + r"""
:root{
  --paper:#EEF1F3; --sheet:#FCFDFD; --tint:#F2F6F8;
  --ink:#0E1D28; --ink2:#54656F; --ink3:#8496A0;
  --rule:#D2DAE0; --rule2:#E5EBEF;
  --blue:#17557F; --blue-soft:#E7EFF5;
  --brass:#8A6112; --brass-soft:#FAF3E4;
  --ok:#2C7A50; --warn:#96660C; --bad:#A63A31;
  --shadow:0 1px 2px rgba(14,29,40,.05),0 12px 32px -18px rgba(14,29,40,.28);
  --rail:288px;
  --serif:'Plex Serif',Georgia,'Times New Roman',serif;
  --cond:'Plex Cond','Helvetica Neue',Arial,sans-serif;
  --mono:'Plex Mono',ui-monospace,'SFMono-Regular',Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --paper:#0A1219; --sheet:#101B24; --tint:#16232E;
    --ink:#DBE5EB; --ink2:#8998A4; --ink3:#63737E;
    --rule:#22323F; --rule2:#1A2833;
    --blue:#7DB6DF; --blue-soft:#152634;
    --brass:#E0B160; --brass-soft:#1F1B12;
    --ok:#63C08B; --warn:#DCA94D; --bad:#E88479;
    --shadow:0 1px 2px rgba(0,0,0,.4),0 14px 36px -20px rgba(0,0,0,.7);
  }
}
:root[data-theme="dark"]{
  --paper:#0A1219; --sheet:#101B24; --tint:#16232E;
  --ink:#DBE5EB; --ink2:#8998A4; --ink3:#63737E;
  --rule:#22323F; --rule2:#1A2833;
  --blue:#7DB6DF; --blue-soft:#152634;
  --brass:#E0B160; --brass-soft:#1F1B12;
  --ok:#63C08B; --warn:#DCA94D; --bad:#E88479;
  --shadow:0 1px 2px rgba(0,0,0,.4),0 14px 36px -20px rgba(0,0,0,.7);
}

*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:var(--serif); font-size:17px; line-height:1.68;
  font-feature-settings:"kern" 1;
}
::selection{background:var(--blue-soft); color:var(--ink)}
a{color:var(--blue); text-decoration:none;
  text-decoration-line:underline; text-decoration-thickness:.055em;
  text-underline-offset:.18em; text-decoration-color:color-mix(in srgb,var(--blue) 38%,transparent)}
a:hover{text-decoration-color:var(--blue)}
:focus-visible{outline:2px solid var(--brass); outline-offset:2px; border-radius:2px}

/* ---------------------------------------------------------------- shell */
.app{display:grid; grid-template-columns:var(--rail) minmax(0,1fr); min-height:100vh}

.rail{
  position:sticky; top:0; height:100vh; overflow:auto;
  background:var(--sheet); border-right:1px solid var(--rule);
  display:flex; flex-direction:column;
}
.tb{padding:26px 22px 18px; border-bottom:1px solid var(--rule)}
.tb-eyebrow{font-family:var(--cond); font-size:10.5px; font-weight:600;
  letter-spacing:.13em; text-transform:uppercase; color:var(--ink3)}
.tb-title{font-family:var(--cond); font-weight:600; font-size:29px;
  letter-spacing:-.012em; line-height:1.05; margin:.28em 0 .18em}
.tb-meta{font-family:var(--cond); font-size:12px; color:var(--ink2); letter-spacing:.02em}
.tb-rule{height:1px;background:var(--brass);width:34px;margin-top:12px;opacity:.75}

.searchbox{padding:14px 18px; border-bottom:1px solid var(--rule)}
.searchbox input{
  width:100%; padding:9px 11px; font-family:var(--cond); font-size:14px;
  color:var(--ink); background:var(--paper);
  border:1px solid var(--rule); border-radius:3px;
}
.searchbox input::placeholder{color:var(--ink3)}
.searchbox input:focus{outline:none; border-color:var(--blue);
  box-shadow:0 0 0 3px color-mix(in srgb,var(--blue) 15%,transparent)}
.skbd{display:block; margin-top:7px; font-family:var(--cond); font-size:11px; color:var(--ink3)}

nav.toc{padding:12px 0 40px; flex:1}
nav.toc ol{list-style:none; margin:0; padding:0}
.toc-item>a{
  display:flex; gap:11px; align-items:baseline; padding:6px 22px;
  font-family:var(--cond); font-size:14.5px; color:var(--ink2);
  text-decoration:none; border-left:2px solid transparent;
}
.toc-item>a:hover{color:var(--ink); background:var(--tint)}
.toc-item.on>a{color:var(--ink); border-left-color:var(--brass); font-weight:600}
.toc-n{font-size:11.5px; font-variant-numeric:tabular-nums; color:var(--ink3); min-width:1.4em}
.toc-item.on .toc-n{color:var(--brass)}
.toc-secs[hidden]{display:none}
.toc-secs{list-style:none; margin:2px 0 8px; padding:0 22px 0 51px;
  display:flex; flex-direction:column; gap:1px}
.toc-secs a{font-family:var(--cond); font-size:12.5px; color:var(--ink3);
  text-decoration:none; padding:3px 0; display:block; line-height:1.35}
.toc-secs a:hover{color:var(--blue)}
.toc-secs a.on{color:var(--brass)}

/* ---------------------------------------------------------------- main */
main{min-width:0; display:flex; flex-direction:column}
.topbar{
  position:sticky; top:0; z-index:20; display:none; align-items:center; gap:12px;
  padding:9px 14px; background:color-mix(in srgb,var(--paper) 88%,transparent);
  backdrop-filter:blur(9px); border-bottom:1px solid var(--rule);
}
.menub{display:inline-flex; align-items:center; gap:7px; padding:7px 12px;
  font-family:var(--cond); font-size:13.5px; font-weight:600; color:var(--ink);
  background:var(--sheet); border:1px solid var(--rule); border-radius:3px; cursor:pointer}
.crumb{font-family:var(--cond); font-size:13px; color:var(--ink2);
  overflow:hidden; text-overflow:ellipsis; white-space:nowrap}

.prog{position:sticky; top:0; z-index:19; height:2px; background:transparent}
.prog i{display:block; height:100%; width:0; background:var(--brass); transition:width .12s linear}

.sheet{
  width:min(100% - 32px, 812px); margin:34px auto 0; padding:0 0 60px;
  background:var(--sheet); border:1px solid var(--rule); border-radius:2px;
  box-shadow:var(--shadow); position:relative;
}
.sheet::before,.sheet::after{
  content:""; position:absolute; width:13px; height:13px; pointer-events:none;
  border-color:var(--brass); opacity:.5;
}
.sheet::before{top:9px; left:9px; border-left:1px solid; border-top:1px solid}
.sheet::after{bottom:9px; right:9px; border-right:1px solid; border-bottom:1px solid}
.pad{padding:0 clamp(20px,4.4vw,56px)}

/* -------------------------------------------------------- chapter head */
.chead{display:flex; gap:18px; align-items:flex-start;
  padding:44px clamp(20px,4.4vw,56px) 26px; border-bottom:1px solid var(--rule);
  margin-bottom:34px}
.cbadge{
  flex:none; width:44px; height:44px; border-radius:50%;
  border:1.5px solid var(--brass); color:var(--brass);
  display:grid; place-items:center; font-family:var(--cond); font-weight:600;
  font-size:16px; font-variant-numeric:tabular-nums; margin-top:5px;
}
.ceyebrow{margin:0; font-family:var(--cond); font-size:11px; font-weight:600;
  letter-spacing:.14em; text-transform:uppercase; color:var(--ink3)}
.chead h1{margin:.15em 0 0; font-family:var(--cond); font-weight:600;
  font-size:clamp(28px,4.6vw,40px); line-height:1.1; letter-spacing:-.018em;
  text-wrap:balance}

/* ------------------------------------------------------------- prose */
.chapter{padding:0}
.chapter>*:not(.chead){margin-left:clamp(20px,4.4vw,56px); margin-right:clamp(20px,4.4vw,56px)}
.chapter h2,.chapter h3,.chapter h4,.chapter h5{
  font-family:var(--cond); font-weight:600; line-height:1.22;
  letter-spacing:-.008em; text-wrap:balance; position:relative}
.chapter h2{font-size:26px; margin:2.2em 0 .55em; padding-top:.5em; border-top:1px solid var(--rule2)}
.chapter h3{font-size:20px; margin:1.9em 0 .45em}
.chapter h4{font-size:16.5px; margin:1.6em 0 .4em; color:var(--ink2);
  letter-spacing:.02em; text-transform:none}
.chapter h5{font-size:14px; margin:1.4em 0 .35em; color:var(--ink2)}
.chapter h2:first-of-type{margin-top:.4em; border-top:0; padding-top:0}
.chapter hr + h2{border-top:0; padding-top:0; margin-top:.9em}
.chapter hr{margin:2.2em 0 0}
.anchor{position:absolute; left:-.85em; color:var(--ink3); opacity:0;
  text-decoration:none; font-weight:400; transition:opacity .12s}
h2:hover .anchor,h3:hover .anchor,h4:hover .anchor{opacity:.55}
.anchor:hover{opacity:1 !important; color:var(--brass)}
p{margin:0 0 1.05em; max-width:68ch}
strong{font-weight:600}
em{font-style:italic}
hr{border:0; height:1px; background:var(--rule2); margin:2.4em 0}


ul,ol{margin:0 0 1.15em; padding-left:1.35em; max-width:68ch}
li{margin:.32em 0}
li::marker{color:var(--ink3)}
ul ul,ol ol,ul ol,ol ul{margin:.35em 0 .1em}
li.task{list-style:none; margin-left:-1.35em; display:flex; gap:.6em; align-items:flex-start}
.cbx{flex:none; width:1em; height:1em; margin-top:.36em; border-radius:2px;
  border:1.5px solid var(--ink3)}
.cbx.done{background:var(--ok); border-color:var(--ok)}

/* ------------------------------------------------------------- callouts */
blockquote{
  margin:1.5em 0; padding:.9em 1.2em; max-width:68ch;
  background:var(--tint); border-left:2.5px solid var(--blue); border-radius:0 3px 3px 0;
}
blockquote>*:last-child{margin-bottom:0}
blockquote p{max-width:none}
blockquote h3,blockquote h4{margin-top:.2em; font-size:16px}
blockquote.warn{border-left-color:var(--warn); background:color-mix(in srgb,var(--warn) 7%,var(--sheet))}
blockquote.key{border-left-color:var(--brass); background:var(--brass-soft)}

/* ---------------------------------------------------------------- code */
.codewrap{position:relative; margin:1.5em 0}
.code-lang{position:absolute; top:0; right:0; padding:3px 9px;
  font-family:var(--cond); font-size:10px; font-weight:600; letter-spacing:.11em;
  text-transform:uppercase; color:var(--ink3); background:var(--tint);
  border-left:1px solid var(--rule2); border-bottom:1px solid var(--rule2)}
pre{margin:0; padding:16px 18px; overflow-x:auto; background:var(--tint);
  border:1px solid var(--rule2); border-radius:3px}
pre code{font-family:var(--mono); font-size:13px; line-height:1.6; color:var(--ink)}
:not(pre)>code{font-family:var(--mono); font-size:.875em; padding:.13em .38em;
  background:var(--tint); border:1px solid var(--rule2); border-radius:3px;
  overflow-wrap:break-word}

.dgm{margin:1.7em 0; padding:0; border:1px solid var(--rule); border-radius:3px;
  overflow:hidden; background:
    repeating-linear-gradient(0deg,transparent 0 15px,var(--rule2) 15px 15.5px),
    repeating-linear-gradient(90deg,transparent 0 15px,var(--rule2) 15px 15.5px),
    var(--sheet)}
.dgm pre{background:transparent; border:0; padding:20px 18px}
.dgm pre code{font-size:12.5px; line-height:1.42; color:var(--ink2)}

/* --------------------------------------------------------------- tables */
.tablewrap{margin:1.6em 0; overflow-x:auto; border:1px solid var(--rule); border-radius:3px}
table{border-collapse:collapse; width:100%; font-size:15px}
thead th{
  font-family:var(--cond); font-size:11.5px; font-weight:600; letter-spacing:.08em;
  text-transform:uppercase; color:var(--ink2); text-align:left;
  padding:10px 14px; background:var(--tint); border-bottom:1px solid var(--rule);
  white-space:nowrap;
}
td{padding:9px 14px; border-bottom:1px solid var(--rule2); vertical-align:top;
  font-variant-numeric:tabular-nums}
tbody tr:last-child td{border-bottom:0}
tbody tr:hover{background:color-mix(in srgb,var(--blue) 4%,transparent)}
td>strong:only-child{font-family:var(--cond)}
.ok{color:var(--ok); font-weight:600}
.bad{color:var(--bad); font-weight:600}

/* ----------------------------------------------------------------- math */
.mathblock{margin:1.35em 0; overflow-x:auto; overflow-y:hidden; padding:2px 0}
.mathblock.key{background:var(--brass-soft); border:1px solid color-mix(in srgb,var(--brass) 32%,transparent);
  border-radius:3px; padding:14px 16px; margin:1.6em 0}
.katex{font-size:1.045em}
.mathblock .katex-display{margin:0}
.katex .fbox,.katex .boxpad{border-color:var(--brass)}
.mathblock.key .katex .fbox,.mathblock.key .katex .boxpad{border-color:transparent}

/* -------------------------------------------------------------- details */
details{margin:1.5em 0; border:1px solid var(--rule); border-radius:3px;
  background:var(--tint); overflow:hidden}
details>summary{
  cursor:pointer; padding:11px 16px; list-style:none;
  font-family:var(--cond); font-size:13.5px; font-weight:600; letter-spacing:.05em;
  text-transform:uppercase; color:var(--blue);
  display:flex; align-items:center; gap:9px;
}
details>summary::-webkit-details-marker{display:none}
details>summary::before{content:"▸"; font-size:11px; transition:transform .15s}
details[open]>summary::before{transform:rotate(90deg)}
details>summary:hover{background:var(--blue-soft)}
details[open]>summary{border-bottom:1px solid var(--rule)}
details>*:not(summary){margin-left:18px; margin-right:18px}
details>*:not(summary):first-of-type{margin-top:16px}
details>*:not(summary):last-child{margin-bottom:18px}
details .tablewrap,details pre,details .dgm{background:var(--sheet)}

/* --------------------------------------------------------------- pager */
.pager{width:min(100% - 32px,812px); margin:24px auto 60px;
  display:flex; gap:12px; justify-content:space-between}
.pager a{
  flex:1; display:flex; flex-direction:column; gap:2px; padding:14px 17px;
  background:var(--sheet); border:1px solid var(--rule); border-radius:3px;
  text-decoration:none; transition:border-color .13s;
}
.pager a:hover{border-color:var(--brass)}
.pager a.next{text-align:right; align-items:flex-end}
.pager .plabel{font-family:var(--cond); font-size:10.5px; font-weight:600;
  letter-spacing:.13em; text-transform:uppercase; color:var(--ink3)}
.pager .ptitle{font-family:var(--cond); font-size:15px; font-weight:600; color:var(--ink)}
.pager .ghost{visibility:hidden}

/* -------------------------------------------------------------- results */
.results{position:fixed; inset:0; z-index:60; display:none;
  background:color-mix(in srgb,var(--paper) 82%,transparent); backdrop-filter:blur(7px);
  padding:8vh 16px; overflow:auto}
.results.open{display:block}
.results-inner{width:min(100%,720px); margin:0 auto; background:var(--sheet);
  border:1px solid var(--rule); border-radius:4px; box-shadow:var(--shadow); overflow:hidden}
.results-head{padding:12px 18px; border-bottom:1px solid var(--rule);
  font-family:var(--cond); font-size:12px; letter-spacing:.06em;
  text-transform:uppercase; color:var(--ink3); display:flex; justify-content:space-between}
.rhit{display:block; padding:13px 18px; border-bottom:1px solid var(--rule2);
  text-decoration:none}
.rhit:last-child{border-bottom:0}
.rhit:hover,.rhit.sel{background:var(--blue-soft)}
.rhit .rc{font-family:var(--cond); font-size:10.5px; font-weight:600;
  letter-spacing:.11em; text-transform:uppercase; color:var(--brass)}
.rhit .rh{font-family:var(--cond); font-size:16px; font-weight:600; color:var(--ink); margin:1px 0 3px}
.rhit .rt{font-size:13.5px; color:var(--ink2); line-height:1.5;
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}
.rhit mark{background:color-mix(in srgb,var(--brass) 30%,transparent); color:inherit;
  border-radius:2px; padding:0 .1em}
.rempty{padding:26px 18px; color:var(--ink2); font-size:14.5px}

.scrim{display:none; position:fixed; inset:0; z-index:29; background:rgba(4,10,16,.45)}
.scrim.open{display:block}

/* -------------------------------------------------------------- mobile */
@media (max-width:960px){
  .app{grid-template-columns:1fr}
  .rail{position:fixed; z-index:30; width:min(88vw,320px); transform:translateX(-102%);
    transition:transform .2s ease; box-shadow:var(--shadow)}
  .rail.open{transform:none}
  .topbar{display:flex}
  .sheet{width:100%; margin-top:0; border-left:0; border-right:0; border-radius:0}
  .sheet::before,.sheet::after{display:none}
  .pager{width:calc(100% - 24px)}
  body{font-size:16.5px}
  .chead{padding-top:30px}
}
@media (max-width:560px){
  .cbadge{width:36px;height:36px;font-size:14px}
  .pager{flex-direction:column}
  .pager a.next{text-align:left; align-items:flex-start}
}
@media (prefers-reduced-motion:reduce){*{transition:none !important; animation:none !important}}

/* --------------------------------------------------------------- print */
@media print{
  .rail,.topbar,.pager,.results,.scrim,.prog,.anchor{display:none !important}
  .app{display:block}
  body{background:#fff; color:#000; font-size:10.5pt}
  .sheet{width:auto; margin:0; border:0; box-shadow:none; background:#fff}
  .chapter[hidden]{display:block !important}
  .chapter{break-before:page}
  details{break-inside:avoid}
  details>*:not(summary){display:block !important}
  h1,h2,h3{break-after:avoid}
  .tablewrap,.dgm,pre{break-inside:avoid}
}
"""

# ---------------------------------------------------------------------- js

JS = r"""
const NAV = __NAV__, IDX = __IDX__;
const $ = (s,r=document)=>r.querySelector(s);
const $$ = (s,r=document)=>[...r.querySelectorAll(s)];

/* ---------------------------------------------------------------- índice */
const toc = $('#toc');
toc.innerHTML = NAV.map(c=>`
  <li class="toc-item" data-ch="${c.id}">
    <a href="#/${c.id}"><span class="toc-n">${c.num??'—'}</span><span>${c.short}</span></a>
    <ol class="toc-secs" hidden>${c.secs.map(s=>
      `<a href="#/${c.id}/${s.i.split('--')[1]}" data-sec="${s.i}">${s.t}</a>`).join('')}</ol>
  </li>`).join('');

/* -------------------------------------------------------------- router */
let current = null;

function renderMath(root){
  if(root.dataset.math) return;
  root.dataset.math = '1';
  $$('.tex', root).forEach(el=>{
    const disp = el.classList.contains('tex-d');
    const src = el.textContent;
    try{
      katex.render(el.textContent, el, {displayMode:disp, throwOnError:false,
        strict:false, trust:true, output:'html'});
      if(disp && el.parentElement.classList.contains('mathblock')
         && src.includes('\\boxed')) el.parentElement.classList.add('key');
    }catch(e){ el.classList.add('tex-err'); }
  });
}

function decorate(root){
  if(root.dataset.deco) return;
  root.dataset.deco = '1';
  $$('blockquote', root).forEach(b=>{
    const t = b.textContent;
    if(/⚠️|❌|Advertencia|Cuidado|trampa/i.test(t.slice(0,180))) b.classList.add('warn');
    else if(/🔑|🎯|Regla de oro|La idea central/i.test(t.slice(0,180))) b.classList.add('key');
  });
  $$('td', root).forEach(td=>{
    if(/^[✅✓]$/.test(td.textContent.trim())) td.innerHTML = `<span class="ok">${td.textContent.trim()}</span>`;
    else if(/^[❌✗]$/.test(td.textContent.trim())) td.innerHTML = `<span class="bad">${td.textContent.trim()}</span>`;
  });
}

function show(chId, anchor, push){
  const art = document.getElementById('ch-'+chId);
  if(!art) return;
  if(current !== chId){
    $$('.chapter').forEach(a=>a.hidden = true);
    art.hidden = false;
    renderMath(art); decorate(art);
    current = chId;
    $$('.toc-item').forEach(li=>{
      const on = li.dataset.ch === chId;
      li.classList.toggle('on', on);
      $('.toc-secs', li).hidden = !on;
    });
    const c = NAV.find(c=>c.id===chId);
    $('#crumb').textContent = (c.num? c.num+' · ':'') + c.title;
    document.title = c.num ? `${c.num} ${c.title} · Guía de Mecanismos`
                           : 'Guía de Mecanismos';
    buildPager(chId);
  }
  closeRail();
  requestAnimationFrame(()=>{
    if(anchor){
      const el = document.getElementById(chId+'--'+decodeURIComponent(anchor));
      if(el){ el.scrollIntoView({block:'start'}); window.scrollBy(0,-14); return; }
    }
    window.scrollTo(0,0);
  });
}

function buildPager(chId){
  const k = NAV.findIndex(c=>c.id===chId);
  const p = NAV[k-1], n = NAV[k+1];
  $('#pager').innerHTML =
    (p? `<a class="prev" href="#/${p.id}"><span class="plabel">← Anterior</span>
         <span class="ptitle">${p.num? p.num+' · ':''}${p.title}</span></a>`
      : `<a class="prev ghost" href="#"></a>`) +
    (n? `<a class="next" href="#/${n.id}"><span class="plabel">Siguiente →</span>
         <span class="ptitle">${n.num? n.num+' · ':''}${n.title}</span></a>`
      : `<a class="next ghost" href="#"></a>`);
}

function route(){
  const h = location.hash.replace(/^#\/?/,'');
  if(!h){ show('README'); return; }
  const [ch, anc] = h.split('/');
  show(NAV.some(c=>c.id===ch)? ch : 'README', anc);
}
addEventListener('hashchange', route);

/* ----------------------------------------------------------- scroll spy */
let spyTick = 0;
addEventListener('scroll', ()=>{
  const doc = document.documentElement;
  const max = doc.scrollHeight - doc.clientHeight;
  $('#prog i').style.width = (max>0? (doc.scrollTop/max*100):0) + '%';
  if(Date.now() - spyTick < 140) return;
  spyTick = Date.now();
  const art = document.getElementById('ch-'+current);
  if(!art) return;
  let active = null;
  $$('h2[id]', art).forEach(h=>{ if(h.getBoundingClientRect().top < 130) active = h.id; });
  $$('.toc-secs a').forEach(a=>a.classList.toggle('on', a.dataset.sec === active));
}, {passive:true});

/* -------------------------------------------------------------- búsqueda */
const q = $('#q'), res = $('#results'), inner = $('#results-inner');
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
const IDXN = IDX.map(o=>({...o, n:norm(o.t), hn:norm(o.h)}));

function esc(s){ return s.replace(/[&<>]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])); }
function snippet(text, term){
  const i = norm(text).indexOf(term);
  if(i < 0) return esc(text.slice(0,160));
  const a = Math.max(0, i-60), b = Math.min(text.length, i+term.length+110);
  return (a>0?'…':'') + esc(text.slice(a,i)) + '<mark>' + esc(text.slice(i,i+term.length))
       + '</mark>' + esc(text.slice(i+term.length,b)) + (b<text.length?'…':'');
}

function search(){
  const term = norm(q.value.trim());
  if(term.length < 2){ res.classList.remove('open'); return; }
  const hits = [];
  for(const o of IDXN){
    const inH = o.hn.includes(term), inT = o.n.includes(term);
    if(inH || inT) hits.push({o, score:(inH?0:1)});
  }
  hits.sort((a,b)=>a.score-b.score);
  const top = hits.slice(0,40);
  inner.innerHTML =
    `<div class="results-head"><span>${hits.length} resultado${hits.length===1?'':'s'}</span>
     <span>Esc para cerrar</span></div>` +
    (top.length? top.map(({o})=>{
      const c = NAV.find(c=>c.id===o.c);
      const anc = o.i.includes('--')? o.i.split('--')[1] : '';
      return `<a class="rhit" href="#/${o.c}${anc?'/'+anc:''}">
        <div class="rc">${c.num? c.num+' · ':''}${c.short}</div>
        <div class="rh">${esc(o.h)}</div>
        <div class="rt">${snippet(o.t, term)}</div></a>`;
    }).join('') : `<div class="rempty">Sin resultados para “${esc(q.value)}”.</div>`);
  res.classList.add('open');
}
q.addEventListener('input', search);
res.addEventListener('click', e=>{ if(e.target === res) res.classList.remove('open'); });
inner.addEventListener('click', e=>{ if(e.target.closest('.rhit')) res.classList.remove('open'); });

/* --------------------------------------------------------------- rail */
const rail = $('#rail'), scrim = $('#scrim');
function closeRail(){ rail.classList.remove('open'); scrim.classList.remove('open'); }
$('#menu').addEventListener('click', ()=>{
  const on = rail.classList.toggle('open'); scrim.classList.toggle('open', on);
});
scrim.addEventListener('click', closeRail);

/* ------------------------------------------------------------- teclado */
addEventListener('keydown', e=>{
  if(e.key === 'Escape'){ res.classList.remove('open'); closeRail(); q.blur(); return; }
  const typing = /^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName);
  if(e.key === '/' && !typing){ e.preventDefault(); q.focus(); q.select(); return; }
  if(typing || e.metaKey || e.ctrlKey || e.altKey) return;
  const k = NAV.findIndex(c=>c.id===current);
  if(e.key === 'ArrowLeft'  && k>0)            location.hash = '#/'+NAV[k-1].id;
  if(e.key === 'ArrowRight' && k<NAV.length-1) location.hash = '#/'+NAV[k+1].id;
});

route();
"""

# --------------------------------------------------------------------- html

def esc_json(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

js = (JS.replace('__NAV__', esc_json(NAV))
        .replace('__IDX__', esc_json(INDEX)))

HTML = f"""<title>Guía de Mecanismos</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Guía completa de la materia Mecanismos para Ingeniería Mecatrónica: 12 capítulos con teoría, fórmulas verificadas y problemas resueltos.">
<style>{CSS}</style>

<div class="app">
  <aside class="rail" id="rail">
    <div class="tb">
      <p class="tb-eyebrow">Ingeniería Mecatrónica · 5.º semestre</p>
      <p class="tb-title">Mecanismos</p>
      <p class="tb-meta">Guía completa · 12 capítulos</p>
      <div class="tb-rule"></div>
    </div>
    <div class="searchbox">
      <input id="q" type="search" placeholder="Buscar en la guía…"
             autocomplete="off" spellcheck="false" aria-label="Buscar en la guía">
      <span class="skbd">Atajos: <b>/</b> buscar · <b>←</b> <b>→</b> capítulo</span>
    </div>
    <nav class="toc" aria-label="Índice de capítulos"><ol id="toc"></ol></nav>
  </aside>

  <div class="scrim" id="scrim"></div>

  <main>
    <div class="topbar">
      <button class="menub" id="menu" aria-label="Abrir índice">☰ Índice</button>
      <span class="crumb" id="crumb"></span>
    </div>
    <div class="prog"><i></i></div>
    <div class="sheet">
      {ARTICLES}
    </div>
    <nav class="pager" id="pager" aria-label="Navegación entre capítulos"></nav>
  </main>
</div>

<div class="results" id="results" role="dialog" aria-label="Resultados de búsqueda">
  <div class="results-inner" id="results-inner"></div>
</div>

<script>{KATEX_JS}</script>
<script>{js}</script>
"""

OUT.write_text(HTML, encoding='utf-8')
# El host de artifacts envuelve el archivo en <!doctype html><head>…<body>.
# Para verificar en local hace falta reproducir ese envoltorio: sin doctype
# el navegador entra en quirks mode y KaTeX se niega a renderizar.
PREVIEW = Path('/tmp/claude-0/-home-user-materias-luis/cec7bd29-9d03-5112-b5fd-13f6a2b78ffa/scratchpad/build/preview.html')
PREVIEW.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">'
                   + HTML + '</head><body></body></html>', encoding='utf-8')
print('escrito %s  (%.2f MB)' % (OUT, OUT.stat().st_size / 1e6))
print('capítulos: %d · secciones indexadas: %d' % (len(NAV), len(INDEX)))
