#!/usr/bin/env python3
"""
Genera un PDF único, imprimible y compartible a partir de los .md de la guía
de Electrónica Digital.

Pipeline:
  1. Markdown -> HTML (un solo documento, anclas únicas por módulo)
  2. Chromium (Playwright) -> PDF sin encabezados
  3. PyMuPDF: localizar marcadores -> números de página reales
  4. Reconstruir el índice con páginas correctas y re-renderizar (itera hasta estabilizar)
  5. PyMuPDF: estampar encabezado/pie corridos, marcadores (bookmarks) y metadatos
"""
import os, re, sys, glob, json, shutil, subprocess
from pathlib import Path

import markdown
import pymupdf
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright

SRC = Path("/home/user/materias-luis/electronica-digital")
OUT = Path("/home/user/materias-luis/electronica-digital/pdf")
WORK = Path(os.environ.get("PDF_WORK", "/tmp/pdf-guia-build"))
CHROME = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"

DEJAVU_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
DEJAVU_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------- geometría
# Carta (Letter): 8.5 x 11 in = 612 x 792 pt
PAGE_W, PAGE_H = 612.0, 792.0
MARGIN_X = 44.0      # ~15.5 mm
MARGIN_TOP = 52.0    # deja aire para el encabezado estampado
MARGIN_BOT = 52.0    # deja aire para el pie estampado
CONTENT_W = PAGE_W - 2 * MARGIN_X          # 524 pt
CODE_PAD = 9.0
CODE_W = CONTENT_W - 2 * CODE_PAD - 2      # ancho útil dentro de <pre>

MONO_ADVANCE = None                        # se calcula del propio TTF
MAX_CODE_FS = 9.6
MIN_CODE_FS = 6.4


def mono_advance_em():
    f = TTFont(DEJAVU_MONO, lazy=True)
    upem = f["head"].unitsPerEm
    adv = f["hmtx"]["A"][0]
    return adv / upem


# ---------------------------------------------------------------- orden y títulos
ORDER = [
    ("README.md",                        "m00", "Cómo usar esta guía",                      "Presentación"),
    ("00-prerrequisitos.md",             "m01", "Prerrequisitos explicados desde cero",     "Módulo 00"),
    ("01-sistemas-numericos.md",         "m02", "Sistemas numéricos y códigos",             "Módulo 01"),
    ("02-algebra-booleana-compuertas.md","m03", "Álgebra booleana y compuertas lógicas",    "Módulo 02"),
    ("03-simplificacion-karnaugh.md",    "m04", "Simplificación: mapas de Karnaugh",        "Módulo 03"),
    ("04-combinacionales-msi.md",        "m05", "Circuitos combinacionales MSI",            "Módulo 04"),
    ("05-aritmetica-binaria.md",         "m06", "Circuitos aritméticos",                    "Módulo 05"),
    ("06-familias-logicas.md",           "m07", "Familias lógicas y la realidad eléctrica", "Módulo 06"),
    ("07-latches-flipflops.md",          "m08", "Latches y flip-flops",                     "Módulo 07"),
    ("08-registros-contadores.md",       "m09", "Registros y contadores",                   "Módulo 08"),
    ("09-maquinas-de-estado.md",         "m10", "Máquinas de estado finitas (FSM)",         "Módulo 09"),
    ("10-memorias.md",                   "m11", "Memorias semiconductoras",                 "Módulo 10"),
    ("11-pld-fpga-vhdl.md",              "m12", "Dispositivos programables y HDL",          "Módulo 11"),
    ("12-interfaz-analogica.md",         "m13", "Interfaz analógica: ADC y DAC",            "Módulo 12"),
    ("13-practicas-laboratorio.md",      "m14", "Prácticas de laboratorio",                 "Módulo 13"),
    ("14-problemas-resueltos.md",        "m15", "Problemas resueltos",                      "Módulo 14"),
    ("15-formulario.md",                 "m16", "Formulario y hoja de repaso",              "Módulo 15"),
]
FILE2ANCHOR = {f: a for f, a, _, _ in ORDER}


# ---------------------------------------------------------------- utilidades
def slugify(text, _sep=None):
    """Réplica del algoritmo de GitHub (github-slugger), que es el que usan los
    enlaces internos escritos a mano en los .md:
      minúsculas -> quitar puntuación y emoji -> cada espacio pasa a guion.
    Conserva acentos y NO recorta los guiones de los extremos: ambas cosas son
    necesarias para que '#5-semiconductores-por-qué-existe-el-transistor' y
    '#-ejercicios' resuelvan."""
    t = text.strip().lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = re.sub(r"\s", "-", t)
    return t or "s"


def size_code_blocks(html):
    """Ajusta el tamaño de fuente de cada <pre> para que la línea más ancha
    quepa sin envolverse. Los bloques angostos quedan más grandes y legibles."""
    def fix(m):
        inner = m.group(0)
        body = re.sub(r"<[^>]+>", "", m.group(2))
        body = (body.replace("&lt;", "<").replace("&gt;", ">")
                    .replace("&quot;", '"').replace("&#39;", "'")
                    .replace("&amp;", "&"))
        lines = body.split("\n")
        cols = max((len(l.rstrip()) for l in lines), default=1)
        nlines = len(lines)
        fs = MAX_CODE_FS if cols <= 1 else min(MAX_CODE_FS, CODE_W / (MONO_ADVANCE * cols))
        fs = max(MIN_CODE_FS, fs)
        # bloques cortos: evitar que se partan entre páginas
        avoid = " brk-avoid" if nlines <= 34 else ""
        return (f'<pre class="code{avoid}" style="font-size:{fs:.2f}pt" '
                f'data-cols="{cols}" data-lines="{nlines}">{m.group(2)}</pre>')
    return re.sub(r"<pre>(.*?)</pre>", lambda m: fix(re.match(r"<pre>(())(.*)", "x") or m),
                  html, flags=re.S) if False else re.sub(
        r"(<pre>)(.*?)(</pre>)", fix, html, flags=re.S)


def convert_module(path, anchor):
    raw = path.read_text(encoding="utf-8")

    # El H1 lo pinta la portadilla del módulo; se retira del cuerpo.
    lines = raw.split("\n")
    title = ""
    for i, l in enumerate(lines):
        if l.startswith("# "):
            title = l[2:].strip()
            lines[i] = ""
            break
    raw = "\n".join(lines)

    # listas de verificación -> casilla tipográfica real
    BOX, BOXCHK, NBSP = "\u2610", "\u2611", "\u00a0"
    raw = re.sub(r"^(\s*)- \[ \] ",
                 lambda m: f"{m.group(1)}- {BOX}{NBSP}", raw, flags=re.M)
    raw = re.sub(r"^(\s*)- \[[xX]\] ",
                 lambda m: f"{m.group(1)}- {BOXCHK}{NBSP}", raw, flags=re.M)

    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists",
                                       "toc", "attr_list"],
                           extension_configs={"toc": {"slugify": lambda v, s: slugify(v),
                                                      "toc_depth": "2-3"}})
    html = md.convert(raw)
    toc_tokens = md.toc_tokens

    # anclas únicas por módulo
    html = re.sub(r'id="([^"]+)"', lambda m: f'id="{anchor}-{m.group(1)}"', html)
    def fix_href(m):
        tgt = m.group(1)
        if tgt.startswith("#"):
            return f'href="#{anchor}-{tgt[1:]}"'
        base = tgt.split("#")[0]
        if base in FILE2ANCHOR:
            return f'href="#{FILE2ANCHOR[base]}"'
        if base == "README.md":
            return 'href="#indice"'
        return f'href="{tgt}"'
    html = re.sub(r'href="([^"]+)"', fix_href, html)

    # listas de verificación: sin viñeta (la casilla ya hace de marcador)
    html = re.sub(r"<ul>(\s*<li>[\u2610\u2611])", r'<ul class="checklist">\1', html)

    html = size_code_blocks(html)
    return title, html, toc_tokens



EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\u2190-\u21FF\u2300-\u27BF\u2B00-\u2BFF\uFE0F\u2705\u26A0]+")


def toc_label(name):
    """Limpia el texto de una entrada del índice: sin HTML, sin emoji."""
    t = re.sub(r"<[^>]+>", "", name).strip()
    t = EMOJI_RE.sub("", t).strip()
    return re.sub(r"\s{2,}", " ", t)


def toc_skip(name):
    low = name.lower().lstrip("# ").strip()
    return (not low) or low.startswith("índice")


# ---------------------------------------------------------------- CSS
CSS = f"""
@page {{
  size: Letter;
  margin: {MARGIN_TOP}pt {MARGIN_X}pt {MARGIN_BOT}pt {MARGIN_X}pt;
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{
  font-family: "DejaVu Serif", "DejaVu Sans", "Unifont", "Noto Color Emoji", serif;
  font-size: 10pt;
  line-height: 1.46;
  color: #16181d;
  margin: 0;
  hyphens: none;
}}
p {{ margin: 0 0 7pt; text-align: justify; }}
strong {{ color: #000; }}

/* ---------- portada ---------- */
.cover {{
  height: {PAGE_H - MARGIN_TOP - MARGIN_BOT}pt;
  display: flex; flex-direction: column; justify-content: center;
  text-align: left; page-break-after: always;
}}
.cover .kicker {{
  font-family: "DejaVu Sans", sans-serif; font-size: 10pt; letter-spacing: 2.2pt;
  text-transform: uppercase; color: #7a4f1d; font-weight: bold; margin-bottom: 10pt;
}}
.cover h1 {{
  font-family: "DejaVu Sans", sans-serif; font-size: 40pt; line-height: 1.04;
  margin: 0 0 6pt; color: #16181d; border: 0; padding: 0; letter-spacing: -1pt;
}}
.cover .sub {{
  font-family: "DejaVu Sans", sans-serif; font-size: 15pt; color: #4a4f58;
  margin: 0 0 26pt; font-weight: normal;
}}
.cover .rule {{ height: 3pt; width: 150pt; background: #b45309; margin: 0 0 26pt; }}
.cover .meta {{ font-family: "DejaVu Sans", sans-serif; font-size: 10.5pt; color: #4a4f58; line-height: 1.85; }}
.cover .meta b {{ color: #16181d; }}
.cover .note {{
  margin-top: 30pt; padding: 11pt 13pt; background: #faf6f0;
  border-left: 3pt solid #b45309; font-size: 9.5pt; color: #3f434a;
  font-family: "DejaVu Sans", sans-serif; line-height: 1.55; text-align: left;
}}

/* ---------- índice ---------- */
.toc {{ page-break-after: always; }}
.toc h1 {{
  font-family: "DejaVu Sans", sans-serif; font-size: 22pt; margin: 0 0 4pt;
  border: 0; padding: 0; color: #16181d;
}}
.toc .lead {{ font-family:"DejaVu Sans",sans-serif; font-size:9.5pt; color:#6b7079; margin:0 0 16pt; }}
.toc .grp {{
  font-family: "DejaVu Sans", sans-serif; font-size: 8.5pt; letter-spacing: 1.4pt;
  text-transform: uppercase; color: #b45309; font-weight: bold;
  margin: 15pt 0 6pt; border-bottom: .8pt solid #e4e0d9; padding-bottom: 3pt;
}}
.toc .grp:first-of-type {{ margin-top: 6pt; }}
.toc ol {{ list-style: none; margin: 0; padding: 0; }}
.toc .l1 {{
  display: flex; align-items: baseline; font-family: "DejaVu Sans", sans-serif;
  font-size: 10.2pt; margin: 3.5pt 0; color: #16181d;
}}
.toc .l1 .num {{ width: 76pt; flex: none; color: #b45309; font-weight: bold; font-size: 9pt; }}
.toc .l1 .nm {{ font-weight: bold; }}
.toc .l2 {{
  display: flex; align-items: baseline; font-family: "DejaVu Sans", sans-serif;
  font-size: 8.8pt; margin: 1.4pt 0 1.4pt 76pt; color: #52575f;
}}
.toc .dots {{ flex: 1; border-bottom: .6pt dotted #b9bcc2; margin: 0 5pt 2.5pt; min-width: 12pt; }}
.toc .pg {{ flex: none; font-variant-numeric: tabular-nums; color: #52575f; font-size: 9pt; }}
.toc a {{ color: inherit; text-decoration: none; }}

/* ---------- módulos ---------- */
.module {{ page-break-before: always; }}
.modhead {{ margin: 0 0 16pt; padding: 0 0 9pt; border-bottom: 2.4pt solid #b45309; }}
.modhead .tag {{
  font-family: "DejaVu Sans", sans-serif; font-size: 8.5pt; letter-spacing: 2pt;
  text-transform: uppercase; color: #b45309; font-weight: bold;
}}
.modhead h1 {{
  font-family: "DejaVu Sans", sans-serif; font-size: 24pt; line-height: 1.14;
  margin: 3pt 0 0; border: 0; padding: 0; color: #16181d; letter-spacing: -.3pt;
}}

h1, h2, h3, h4 {{
  font-family: "DejaVu Sans", sans-serif; color: #16181d;
  page-break-after: avoid; break-after: avoid-page;
  orphans: 3; widows: 3;
}}
/* el bloque que sigue a un título no debe quedar separado de él */
h2 + *, h3 + *, h4 + * {{ page-break-before: avoid; break-before: avoid-page; }}
/* dos títulos seguidos (p. ej. "17. Recursos" + "Simuladores") viajan juntos */
h2 + h3, h3 + h4 {{ page-break-after: avoid; break-after: avoid-page; }}
p, li {{ orphans: 2; widows: 2; }}
h2 {{
  font-size: 14pt; margin: 18pt 0 8pt; padding-bottom: 3.5pt;
  border-bottom: .9pt solid #ded9d1; letter-spacing: -.2pt;
}}
h3 {{ font-size: 11.4pt; margin: 13pt 0 5pt; color: #8a4c0a; }}
h4 {{ font-size: 10.2pt; margin: 10pt 0 4pt; }}
h2 + h3 {{ margin-top: 8pt; }}

hr {{ border: 0; border-top: .7pt solid #e2ded7; margin: 13pt 0; }}

/* ---------- listas ---------- */
ul, ol {{ margin: 0 0 7pt; padding-left: 23pt; }}
li {{ margin: 2pt 0; }}
li > p {{ margin: 0 0 3pt; }}
ul ul, ol ol, ul ol, ol ul {{ margin: 2pt 0; }}
input[type=checkbox] {{ margin-right: 4pt; }}
ul.checklist {{ list-style: none; padding-left: 3pt; }}
ul.checklist li {{ margin: 3pt 0; }}

/* ---------- código ---------- */
pre.code {{
  font-family: "DejaVu Sans Mono", "Unifont", "Noto Color Emoji", monospace;
  line-height: 1.28;
  background: #f7f5f1;
  border: .7pt solid #e3ded4;
  border-left: 2.6pt solid #c8a878;
  border-radius: 2pt;
  padding: {CODE_PAD}pt;
  margin: 8pt 0;
  white-space: pre;
  overflow: visible;
  color: #1d2026;
  -webkit-text-size-adjust: none;
}}
pre.code.brk-avoid {{ page-break-inside: avoid; break-inside: avoid; }}
/* un bloque de código largo nunca deja 1-2 renglones sueltos al cambiar de página */
pre.code {{ orphans: 3; widows: 3; }}
pre.code code {{ font-family: inherit; font-size: inherit; background: none; padding: 0; border: 0; }}
code {{
  font-family: "DejaVu Sans Mono", "Unifont", monospace;
  font-size: 8.9pt; background: #f2efe9; padding: .5pt 2.6pt;
  border-radius: 2pt; color: #7a3d0a; border: .5pt solid #e6e1d8;
}}

/* ---------- tablas ---------- */
table {{
  border-collapse: collapse; width: 100%; margin: 8pt 0;
  font-family: "DejaVu Sans", "Noto Color Emoji", sans-serif; font-size: 8.6pt;
  line-height: 1.32;
}}
thead {{ display: table-header-group; }}
tr {{ page-break-inside: avoid; break-inside: avoid; }}
th, td {{
  border: .6pt solid #ddd8cf; padding: 3pt 5pt; text-align: left;
  vertical-align: top; overflow-wrap: break-word;
}}
th {{ background: #f2ede5; font-weight: bold; color: #16181d; }}
tbody tr:nth-child(even) {{ background: #fbfaf8; }}
td code, th code {{ font-size: 8.1pt; }}

/* ---------- citas / avisos ---------- */
blockquote {{
  margin: 9pt 0; padding: 8pt 11pt;
  background: #fdf9f2; border-left: 2.6pt solid #d99a3c;
  border-radius: 2pt; page-break-inside: avoid; break-inside: avoid;
}}
blockquote p {{ margin: 0 0 4pt; }}
blockquote p:last-child {{ margin-bottom: 0; }}
blockquote h3 {{ margin: 0 0 5pt; font-size: 10.4pt; color: #92400e; }}
blockquote pre.code {{ background: #fff; }}

a {{ color: #8a4c0a; text-decoration: none; }}

/* marcador invisible para mapear páginas */
.pgm {{ font-size: .8pt; color: #ffffff; letter-spacing: 0; }}

img {{ max-width: 100%; }}
"""


# ---------------------------------------------------------------- HTML
def build_html(page_map=None, markers=True):
    """page_map: {marker_id: page_number} o None en la primera pasada."""
    modules = []
    for fname, anchor, nice, tag in ORDER:
        p = SRC / fname
        title, body, toks = convert_module(p, anchor)
        modules.append(dict(file=fname, anchor=anchor, title=nice, tag=tag,
                            h1=title, body=body, toks=toks))

    # ---- índice
    def pg(mid):
        if not page_map:
            return "&nbsp;"
        return str(page_map.get(mid, "—"))

    groups = [
        ("Puesta a punto",             ["m00", "m01"]),
        ("Bloque 1 · Fundamentos",     ["m02", "m03", "m04"]),
        ("Bloque 2 · Lógica combinacional", ["m05", "m06"]),
        ("Bloque 3 · La parte eléctrica",   ["m07"]),
        ("Bloque 4 · Lógica secuencial",    ["m08", "m09", "m10"]),
        ("Bloque 5 · Sistemas digitales completos", ["m11", "m12", "m13"]),
        ("Bloque 6 · Práctica y repaso",    ["m14", "m15", "m16"]),
    ]
    by_anchor = {m["anchor"]: m for m in modules}

    toc_html = ['<section class="toc" id="indice">',
                '<h1>Contenido</h1>',
                '<p class="lead">16 módulos · Los números de página remiten al pie de cada hoja.</p>']
    for gname, anchors in groups:
        toc_html.append(f'<div class="grp">{gname}</div><ol>')
        for a in anchors:
            m = by_anchor[a]
            toc_html.append(
                f'<li><div class="l1"><span class="num">{m["tag"]}</span>'
                f'<span class="nm">{m["title"]}</span>'
                f'<span class="dots"></span><span class="pg">{pg(a)}</span></div></li>')
            # subsecciones (H2) del módulo
            for t in m["toks"]:
                if t["level"] != 2:
                    continue
                name = toc_label(t["name"])
                if toc_skip(name):
                    continue
                sid = f'{a}-{t["id"]}'
                toc_html.append(
                    f'<li><div class="l2"><span>{name}</span>'
                    f'<span class="dots"></span><span class="pg">{pg(sid)}</span></div></li>')
        toc_html.append("</ol>")
    toc_html.append("</section>")

    # ---- cuerpo
    body_html = []
    for m in modules:
        mk = f'<span class="pgm">ZQ{m["anchor"]}QZ</span>' if markers else ""
        subs = ""
        body = m["body"]
        # marcador invisible en cada H2 para mapear su página
        def mark_h2(mo):
            hid = mo.group(1)
            tok = f'<span class="pgm">ZQ{hid}QZ</span>' if markers else ""
            return f'<h2 id="{hid}">{tok}'
        body = re.sub(r'<h2 id="([^"]+)">', mark_h2, body)
        body_html.append(
            f'<section class="module" id="{m["anchor"]}">'
            f'<div class="modhead">{mk}<div class="tag">{m["tag"]}</div>'
            f'<h1>{m["title"]}</h1></div>{body}</section>')

    cover = f"""
<section class="cover">
  <div class="kicker">Ingeniería Mecatrónica · 5.º semestre</div>
  <h1>Electrónica<br>Digital</h1>
  <div class="sub">Guía completa de estudio</div>
  <div class="rule"></div>
  <div class="meta">
    <b>16 módulos</b> — de los prerrequisitos a FPGA y conversión A/D<br>
    <b>Problemas resueltos</b> paso a paso y tres exámenes tipo<br>
    <b>12 prácticas</b> de laboratorio con material y diagramas<br>
    <b>Formulario</b> imprimible con pinouts y tablas de referencia
  </div>
  <div class="note">
    <b>Cómo está escrita.</b> No supone conocimientos previos: cada vez que hace falta
    algo de Análisis de Circuitos, Electromagnetismo, Química, Programación Básica o
    Metrología, se explica desde cero en el módulo 00 antes de usarlo.
    Los módulos pueden leerse en orden o consultarse por separado.
  </div>
</section>"""

    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Electrónica Digital — Guía completa</title>
<style>{CSS}</style></head>
<body>{cover}{''.join(toc_html)}{''.join(body_html)}</body></html>"""


# ---------------------------------------------------------------- render
def render(html_path, pdf_path):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--font-render-hinting=none"])
        pg = b.new_page()
        pg.goto(f"file://{html_path}", wait_until="networkidle")
        pg.emulate_media(media="print")
        pg.pdf(path=str(pdf_path), format="Letter", print_background=True,
               display_header_footer=False,
               margin={"top": f"{MARGIN_TOP/72:.4f}in", "bottom": f"{MARGIN_BOT/72:.4f}in",
                       "left": f"{MARGIN_X/72:.4f}in", "right": f"{MARGIN_X/72:.4f}in"})
        b.close()


def scan_markers(pdf_path):
    """Devuelve {marker_id: página (1-based)}."""
    doc = pymupdf.open(pdf_path)
    found = {}
    pat = re.compile(r"ZQ([\w\-]+?)QZ", re.UNICODE)
    for i, page in enumerate(doc, start=1):
        for mid in pat.findall(page.get_text()):
            found.setdefault(mid, i)
    n = doc.page_count
    doc.close()
    return found, n


# ---------------------------------------------------------------- estampado
def stamp(pdf_path, out_path, module_ranges, total_pages):
    doc = pymupdf.open(pdf_path)
    sans = "dejavu"
    bold = "dejavu-b"

    F_SANS = pymupdf.Font(fontfile=DEJAVU_SANS)
    F_BOLD = pymupdf.Font(fontfile=DEJAVU_SANS_BOLD)

    ACCENT = (0.706, 0.325, 0.035)     # #b45309
    GREY = (0.42, 0.44, 0.47)
    RULE = (0.87, 0.85, 0.82)

    for i, page in enumerate(doc, start=1):
        if i <= 2:                     # portada e índice sin encabezado
            if i == 2:
                pass
            continue
        label = "Electrónica Digital"
        for tag, nice, first, last in module_ranges:
            if first <= i <= last:
                label = f"{tag} · {nice}"
                break

        y = MARGIN_TOP - 20
        page.insert_font(fontname=sans, fontfile=DEJAVU_SANS)
        page.insert_font(fontname=bold, fontfile=DEJAVU_SANS_BOLD)

        # encabezado (se recorta si invadiría el texto de la derecha)
        limit = CONTENT_W - F_SANS.text_length("Guía completa de estudio", fontsize=7.6) - 14
        while F_SANS.text_length(label, fontsize=7.6) > limit and len(label) > 12:
            label = label[:-2].rstrip(" ·") + "…"
        page.insert_text((MARGIN_X, y), label, fontname=sans, fontsize=7.6, color=GREY)
        rt = "Guía completa de estudio"
        rw = F_SANS.text_length(rt, fontsize=7.6)
        page.insert_text((PAGE_W - MARGIN_X - rw, y), rt,
                         fontname=sans, fontsize=7.6, color=GREY)
        page.draw_line(pymupdf.Point(MARGIN_X, y + 5), pymupdf.Point(PAGE_W - MARGIN_X, y + 5),
                       color=RULE, width=0.6)

        # pie
        yf = PAGE_H - MARGIN_BOT + 24
        page.draw_line(pymupdf.Point(MARGIN_X, yf - 11), pymupdf.Point(PAGE_W - MARGIN_X, yf - 11),
                       color=RULE, width=0.6)
        page.insert_text((MARGIN_X, yf), "Ingeniería Mecatrónica · 5.º semestre",
                         fontname=sans, fontsize=7.2, color=GREY)
        num = str(i)
        w = F_BOLD.text_length(num, fontsize=9)
        page.insert_text((PAGE_W - MARGIN_X - w, yf), num, fontname=bold, fontsize=9, color=ACCENT)

    doc.save(out_path, garbage=4, deflate=True)
    doc.close()


def add_outline(pdf_path, entries, meta):
    doc = pymupdf.open(pdf_path)
    doc.set_toc(entries)
    doc.set_metadata(meta)
    doc.saveIncr()
    doc.close()


# ---------------------------------------------------------------- main
def main():
    global MONO_ADVANCE
    MONO_ADVANCE = mono_advance_em()
    print(f"[i] avance monoespaciado = {MONO_ADVANCE:.4f} em  "
          f"-> 90 col @ {CODE_W/(MONO_ADVANCE*90):.2f} pt")

    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    page_map, prev_n = None, None
    for it in range(1, 5):
        html = build_html(page_map)
        hp = WORK / f"guia_{it}.html"
        hp.write_text(html, encoding="utf-8")
        pp = WORK / f"guia_{it}.pdf"
        render(hp, pp)
        found, n = scan_markers(pp)
        print(f"[{it}] páginas={n}  marcadores={len(found)}")
        if page_map is not None and n == prev_n:
            page_map = found
            final_pdf = pp
            break
        page_map, prev_n, final_pdf = found, n, pp
    else:
        print("[!] no estabilizó, se usa la última pasada")

    # ---- pasada final SIN marcadores (para que no ensucien copiar/pegar)
    clean_html = build_html(page_map, markers=False)
    chp = WORK / "guia_final.html"
    chp.write_text(clean_html, encoding="utf-8")
    clean_pdf = WORK / "guia_final.pdf"
    render(chp, clean_pdf)
    cdoc = pymupdf.open(clean_pdf)
    if cdoc.page_count != prev_n:
        print(f"[!] la pasada limpia cambió el paginado "
              f"({prev_n} -> {cdoc.page_count}); se conserva la versión con marcadores")
        cdoc.close()
    else:
        # comprobar que cada módulo sigue arrancando donde dice el mapa
        ok = True
        for fname, a, nice, tag in ORDER:
            p1 = page_map.get(a)
            if p1 and nice.split(":")[0][:24] not in cdoc[p1 - 1].get_text():
                print(f"[!] desajuste en {tag} (pág. {p1})")
                ok = False
        cdoc.close()
        if ok:
            final_pdf = clean_pdf
            print(f"[i] pasada limpia verificada: {prev_n} págs, marcadores retirados")
        else:
            print("[!] se conserva la versión con marcadores")

    # rangos por módulo
    order_anchors = [a for _, a, _, _ in ORDER]
    ranges = []
    for idx, (fname, a, nice, tag) in enumerate(ORDER):
        first = page_map.get(a)
        if first is None:
            continue
        nxt = None
        for a2 in order_anchors[idx + 1:]:
            if page_map.get(a2):
                nxt = page_map[a2]
                break
        last = (nxt - 1) if nxt else prev_n
        ranges.append((tag, nice, first, last))

    stamped = WORK / "guia_stamped.pdf"
    stamp(final_pdf, stamped, ranges, prev_n)

    # marcadores (bookmarks) de navegación
    toc_entries = [[1, "Portada", 1], [1, "Contenido", 2]]
    for fname, a, nice, tag in ORDER:
        p1 = page_map.get(a)
        if not p1:
            continue
        toc_entries.append([1, f"{tag} — {nice}", p1])
        _, _, toks = convert_module(SRC / fname, a)
        for t in toks:
            if t["level"] != 2:
                continue
            name = toc_label(t["name"])
            if toc_skip(name):
                continue
            sp = page_map.get(f'{a}-{t["id"]}')
            if sp:
                toc_entries.append([2, name, sp])

    final = OUT / "Electronica-Digital-Guia-Completa.pdf"
    shutil.copy(stamped, final)
    add_outline(final, toc_entries, {
        "title": "Electrónica Digital — Guía completa de estudio",
        "author": "Guía de estudio · Ingeniería Mecatrónica, 5.º semestre",
        "subject": "Electrónica Digital: sistemas numéricos, álgebra booleana, "
                   "lógica combinacional y secuencial, memorias, FPGA/VHDL y conversión A/D",
        "keywords": "electrónica digital, Karnaugh, flip-flops, VHDL, ADC, DAC, TecNM, mecatrónica",
        "creator": "materias-luis",
        "producer": "Chromium + PyMuPDF",
    })

    d = pymupdf.open(final)
    print(f"[OK] {final}")
    print(f"     páginas: {d.page_count}   tamaño: {final.stat().st_size/1e6:.2f} MB   "
          f"marcadores: {len(d.get_toc())}")
    d.close()


if __name__ == "__main__":
    main()
