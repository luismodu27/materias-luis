#!/usr/bin/env python3
"""Convierte la guía de Electrónica Analógica (Markdown) en una página HTML
autocontenida: sin recursos externos, MathML nativo, navegación por capítulos."""

import html
import json
import re
import unicodedata
from pathlib import Path

import markdown
from latex2mathml.converter import convert as l2m

HERE = Path(__file__).resolve().parent          # electronica-analogica/
SRC = HERE.parent                               # raíz del repositorio
OUT = HERE / "guia-web.html"

CHAPTERS = [
    # (archivo, id, etiqueta corta, grupo, banda)
    ("electronica-analogica/README.md",                        "indice",     "Índice y temario",       "Inicio",     "negro"),
    ("electronica-analogica/00-como-usar-y-plan.md",           "plan",       "Plan de estudio",        "Base",       "negro"),
    ("electronica-analogica/01-prerrequisitos.md",             "prerreq",    "Prerrequisitos",         "Base",       "negro"),
    ("electronica-analogica/02-u1-semiconductores-y-diodos.md","u1",         "Diodos",                 "Unidad 1",   "cafe"),
    ("electronica-analogica/03-u2-fuentes-lineales.md",        "u2",         "Fuentes lineales",       "Unidad 2",   "rojo"),
    ("electronica-analogica/04-u3-bjt.md",                     "u3a",        "Transistor BJT",         "Unidad 3",   "naranja"),
    ("electronica-analogica/05-u3-fet.md",                     "u3b",        "Transistor FET",         "Unidad 3",   "naranja"),
    ("electronica-analogica/06-u3-multietapa-diferencial-opto.md","u3c",     "Diferencial y opto",     "Unidad 3",   "naranja"),
    ("electronica-analogica/07-u4-amplificadores-operacionales.md","u4",     "Amp. operacionales",     "Unidad 4",   "amarillo"),
    ("electronica-analogica/08-formulario.md",                 "formulario", "Formulario",             "Referencia", "plata"),
    ("electronica-analogica/09-problemario.md",                "problemario","Problemario",            "Referencia", "plata"),
    ("electronica-analogica/10-laboratorio-simulacion-datasheets.md","lab",  "Laboratorio",            "Referencia", "plata"),
]

FILE_TO_ID = {Path(f).name: cid for f, cid, *_ in CHAPTERS}

# ---------------------------------------------------------------- utilidades

def slug(text):
    """Replica el algoritmo de anclas de GitHub."""
    t = text.strip()
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"\*\*([^*]*)\*\*", r"\1", t)
    t = re.sub(r"\*([^*]*)\*", r"\1", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("$", "")
    t = t.lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = t.strip().replace(" ", "-")
    return t


def math_to_mathml(tex, display):
    tex = tex.strip()
    try:
        out = l2m(tex, display="block" if display else "inline")
    except Exception:
        return ('<code class="math-fallback">%s</code>' % html.escape(tex))
    if display:
        out = '<div class="math-block">%s</div>' % out
    return out


SEP_RE = re.compile(r"^\s*>?\s*\|?[\s:|-]*-[\s:|-]*\|?\s*$")


def is_table_sep(line):
    body = line.strip()
    if body.startswith(">"):
        body = body.lstrip(">").strip()
    if "|" not in body or "-" not in body:
        return False
    return set(body.replace("|", "").replace(" ", "").replace(":", "")) == {"-"}


def is_table_row(line):
    body = line.strip()
    if body.startswith(">"):
        body = body.lstrip(">").strip()
    return body.startswith("|")


def normalize_tables(raw):
    """GitHub acepta una tabla pegada al párrafo anterior; Python-Markdown no.
    Inserta la línea en blanco que falta (contando también tablas en citas)."""
    lines = raw.split("\n")
    out, fenced, added = [], False, 0
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if (not fenced and is_table_row(line) and i + 1 < len(lines)
                and is_table_sep(lines[i + 1]) and out):
            prev = out[-1]
            prev_body = prev.strip().lstrip(">").strip()
            if prev_body and not prev_body.startswith("|"):
                # una tabla dentro de una cita necesita que el hueco también la lleve
                out.append("> " if prev.strip().startswith(">") else "")
                added += 1
        out.append(line)
    return "\n".join(out), added


LIST_RE = re.compile(r"^(\s*)(\d+\.|[-*+])\s+\S")
QUOTE_RE = re.compile(r"^(\s*>+\s?)(.*)$")


def normalize_lists(raw):
    """GitHub abre una lista pegada al párrafo anterior; Python-Markdown la
    absorbe como continuación. Inserta la línea en blanco que falta, sin partir
    listas cuyos ítems tienen continuación de texto."""
    lines = raw.split("\n")
    out, fenced, block_has_list, added = [], False, False, 0
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            fenced = not fenced
            block_has_list = False
            out.append(line)
            continue
        if fenced:
            out.append(line)
            continue
        m = QUOTE_RE.match(line)
        prefix, content = (m.group(1), m.group(2)) if m else ("", line)
        if not content.strip():          # línea de cita vacía: cierra el bloque
            block_has_list = False
            out.append(line)
            continue

        lm = LIST_RE.match(content)
        if lm:
            pm = QUOTE_RE.match(out[-1]) if out else None
            pcontent = (pm.group(2) if pm else out[-1]) if out else ""
            plm = LIST_RE.match(pcontent)
            need = False
            if pcontent.strip() and bool(pm) == bool(m):
                if (not block_has_list
                        and not pcontent.startswith(("  ", "\t"))
                        and not pcontent.strip().startswith("|")):
                    need = True                                   # lista pegada a su párrafo
                elif m and plm and len(lm.group(1)) > len(plm.group(1)):
                    need = True                                   # sublista pegada dentro de una cita
            if need:
                out.append(prefix.rstrip() if m else "")
                added += 1
            block_has_list = True
        out.append(line)
    return "\n".join(out), added


def heading_slugs(raw):
    """Slugs de todos los encabezados, en orden, calculados sobre el Markdown
    original (antes de proteger las matemáticas) para coincidir con GitHub."""
    out, seen, fenced = [], {}, False
    for line in raw.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if not m:
            continue
        s = slug(m.group(2))
        seen[s] = seen.get(s, 0) + 1
        if seen[s] > 1:
            s = "%s-%d" % (s, seen[s] - 1)
        out.append(s)
    return out


def protect(text):
    """Saca bloques de código y matemáticas antes de procesar Markdown."""
    store = {}
    n = [0]

    def keep(payload):
        key = "ZQMATHTOKEN%05dZQ" % n[0]
        store[key] = payload
        n[0] += 1
        return key

    # 1. bloques de código cercados
    def code_repl(m):
        body = m.group(2)
        return keep('<figure class="diagram"><pre><code>%s</code></pre></figure>'
                    % html.escape(body))

    text = re.sub(r"```([a-zA-Z]*)\n(.*?)\n```", code_repl, text, flags=re.DOTALL)

    # 2. matemáticas en bloque
    text = re.sub(r"\$\$(.+?)\$\$",
                  lambda m: keep(math_to_mathml(m.group(1), True)),
                  text, flags=re.DOTALL)

    # 3. matemáticas en línea (respetando \$ escapado)
    text = re.sub(r"(?<!\\)\$([^\$\n]+?)(?<!\\)\$",
                  lambda m: keep(math_to_mathml(m.group(1), False)),
                  text)

    return text, store


def restore(html_text, store):
    for key, payload in store.items():
        html_text = html_text.replace(key, payload)
    return html_text


# ---------------------------------------------------------------- conversión

md = markdown.Markdown(extensions=["tables", "sane_lists", "md_in_html", "attr_list"])

chapters_html = []
nav_index = []          # para el buscador
anchor_ids = set()
anchor_links = []

for pos, (relpath, cid, label, group, band) in enumerate(CHAPTERS):
    raw = (SRC / relpath).read_text(encoding="utf-8")

    # quitar la barra de navegación Anterior/Siguiente del pie
    raw = re.sub(r"\n---\n+\*\*(?:Anterior|Siguiente|Volver al índice):\*\*.*$",
                 "\n", raw, flags=re.DOTALL)

    # título del capítulo = primer H1
    m = re.search(r"^#\s+(.+)$", raw, flags=re.MULTILINE)
    title = m.group(1).strip() if m else label
    title = re.sub(r"^\d+\s*·\s*", "", title)
    raw = re.sub(r"^#\s+.+$", "", raw, count=1, flags=re.MULTILINE)

    raw, added_t = normalize_tables(raw)
    raw, added_l = normalize_lists(raw)
    if added_t or added_l:
        print("  [%s] normalizadas %d tabla(s) y %d lista(s) sin línea en blanco previa"
              % (cid, added_t, added_l))

    # slugs en el orden en que aparecen, calculados sobre el Markdown original
    pending = heading_slugs(raw)

    # <details markdown="1"> para que el Markdown interno se procese
    raw = raw.replace("<details>", '<details markdown="1">')

    body, store = protect(raw)
    md.reset()
    out = md.convert(body)
    out = restore(out, store)

    # anclas con el mismo algoritmo que GitHub, prefijadas por capítulo
    queue = list(pending)

    def head_repl(m, cid=cid, queue=queue):
        level, attrs, inner = m.group(1), m.group(2), m.group(3)
        # los emoji de sección se vuelven etiquetas tipográficas
        tag = ""
        for emoji, word, kind in (("\u2705", "resuelto", "ok"),
                                  ("\U0001F4DD", "propuestos", "todo"),
                                  ("\u26a0\ufe0f", "cuidado", "warn")):
            if inner.lstrip().startswith(emoji):
                inner = inner.lstrip()[len(emoji):].lstrip()
                tag = '<span class="htag htag-%s">%s</span>' % (kind, word)
                break
        plain = re.sub(r"<[^>]+>", "", inner)
        s = queue.pop(0) if queue else slug(plain)
        full = "%s--%s" % (cid, s)
        anchor_ids.add(full)
        if level in ("1", "2", "3"):
            nav_index.append({"c": cid, "a": full, "t": plain, "l": int(level)})
        return ('<h%s id="%s"%s><a class="hanchor" href="#%s" '
                'aria-label="Enlace a esta sección">#</a>%s%s</h%s>'
                % (level, full, attrs, full, tag, inner, level))

    out = re.sub(r"<h([1-6])([^>]*)>(.*?)</h\1>", head_repl, out, flags=re.DOTALL)
    if queue:
        print("  [%s] %d encabezados sin emparejar: %s" % (cid, len(queue), queue[:3]))

    # enlaces internos: archivo.md[#ancla] -> #capitulo[--ancla]
    def link_repl(m):
        fname, anchor = m.group(1), m.group(2)
        target = FILE_TO_ID.get(fname)
        if not target:
            return m.group(0)
        if anchor:
            a = anchor.lstrip("#")
            anchor_links.append("%s--%s" % (target, a))
            return 'href="#%s--%s"' % (target, a)
        return 'href="#%s"' % target

    out = re.sub(r'href="([0-9A-Za-z._-]+\.md)(#[^"]*)?"', link_repl, out)

    # enlaces a anclas dentro del mismo capítulo
    already = tuple(c[1] + "--" for c in CHAPTERS)
    chapter_ids = {c[1] for c in CHAPTERS}

    def anchor_repl(m):
        a = m.group(1)
        if a.startswith(already) or a in chapter_ids:
            return m.group(0)          # ya apunta a un capítulo o a una sección resuelta
        anchor_links.append("%s--%s" % (cid, a))
        return 'href="#%s--%s"' % (cid, a)

    out = re.sub(r'href="#([^"]+)"', anchor_repl, out)

    # blockquotes -> notas / avisos
    def bq(m):
        inner = m.group(1)
        kind = "warn" if ("⚠️" in inner or "⚡" in inner) else "note"
        return '<blockquote class="callout %s">%s</blockquote>' % (kind, inner)

    out = re.sub(r"<blockquote>(.*?)</blockquote>", bq, out, flags=re.DOTALL)

    # tablas con scroll propio
    out = re.sub(r"<table>", '<div class="tablewrap"><table>', out)
    out = re.sub(r"</table>", "</table></div>", out)

    # <details> -> tarjeta de respuesta (md_in_html consume el atributo markdown="1")
    out = re.sub(r"<details(?:\s+markdown=\"1\")?>", '<details class="answer">', out)

    prev_c = CHAPTERS[pos - 1] if pos > 0 else None
    nxt_c = CHAPTERS[pos + 1] if pos + 1 < len(CHAPTERS) else None
    footnav = ['<nav class="pager">']
    if prev_c:
        footnav.append('<a class="pager-link prev" href="#%s"><span>Anterior</span><strong>%s</strong></a>'
                       % (prev_c[1], html.escape(prev_c[2])))
    else:
        footnav.append("<span></span>")
    if nxt_c:
        footnav.append('<a class="pager-link next" href="#%s"><span>Siguiente</span><strong>%s</strong></a>'
                       % (nxt_c[1], html.escape(nxt_c[2])))
    else:
        footnav.append("<span></span>")
    footnav.append("</nav>")

    chapters_html.append(
        '<article class="chapter" id="%s" data-band="%s" data-group="%s">\n'
        '<header class="chapter-head">'
        '<p class="eyebrow"><span class="band band-%s"></span>%s</p>'
        '<h1>%s</h1></header>\n%s\n%s\n</article>'
        % (cid, band, html.escape(group), band, html.escape(group),
           html.escape(title), out, "".join(footnav))
    )

# ---------------------------------------------------------- verificación de anclas
missing = sorted({a for a in anchor_links if a not in anchor_ids})
if missing:
    print("ANCLAS SIN DESTINO (%d):" % len(missing))
    for a in missing[:40]:
        print("   ", a)

# ---------------------------------------------------------------- ensamblado
sidebar = []
last_group = None
for relpath, cid, label, group, band in CHAPTERS:
    if group != last_group:
        sidebar.append('<p class="navgroup"><span class="band band-%s"></span>%s</p>'
                       % (band, html.escape(group)))
        last_group = group
    sidebar.append('<a class="navlink" data-target="%s" href="#%s">%s</a>' % (cid, cid, html.escape(label)))

CSS = Path(__file__).with_name("style.css").read_text(encoding="utf-8")
JS = Path(__file__).with_name("app.js").read_text(encoding="utf-8")

doc = f"""<title>Electrónica Analógica MTJ-1011</title>
<meta name="description" content="Guía completa de Electrónica Analógica, 5º semestre de Ingeniería Mecatrónica (TecNM).">
<style>
{CSS}
</style>

<a class="skip" href="#contenido">Saltar al contenido</a>

<div class="shell">
  <aside class="sidebar" id="sidebar">
    <div class="brand">
      <p class="course-code">MTJ-1011 · SATCA 4-2-6</p>
      <h2>Electrónica<br>Analógica</h2>
      <p class="course-sub">Ingeniería Mecatrónica · 5º semestre<br>Tecnológico Nacional de México</p>
    </div>
    <div class="searchbox">
      <input id="q" type="search" placeholder="Buscar tema…" autocomplete="off" aria-label="Buscar en la guía">
      <div id="results" class="results" hidden></div>
    </div>
    <nav class="nav" aria-label="Capítulos">
      {"".join(sidebar)}
    </nav>
    <p class="colophon">Las bandas de color siguen el código de resistencias:<br>
      negro 0 · café 1 · rojo 2 · naranja 3 · amarillo 4 · plata = tolerancia.</p>
  </aside>

  <div class="viewport">
    <header class="topbar">
      <button class="menu" id="menu" aria-label="Abrir el índice" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
      <p class="topbar-title" id="topbar-title">Índice y temario</p>
      <button class="theme" id="theme" aria-label="Cambiar entre tema claro y oscuro">
        <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
          <path class="sun" d="M12 4V2M12 22v-2M4 12H2m20 0h-2M6.3 6.3L4.9 4.9m14.2 14.2l-1.4-1.4M6.3 17.7l-1.4 1.4M19.1 4.9l-1.4 1.4"/>
          <circle class="sun" cx="12" cy="12" r="4"/>
          <path class="moon" d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z"/>
        </svg>
      </button>
    </header>
    <main id="contenido" class="content">
      {"".join(chapters_html)}
    </main>
  </div>
  <div class="scrim" id="scrim" hidden></div>
</div>

<script>
window.__INDEX__ = {json.dumps(nav_index, ensure_ascii=False)};
window.__CHAPTERS__ = {json.dumps([{"id": c[1], "label": c[2], "group": c[3], "band": c[4]} for c in CHAPTERS], ensure_ascii=False)};
{JS}
</script>
"""

OUT.write_text(doc, encoding="utf-8")
print("Escrito:", OUT, "%.2f MB" % (OUT.stat().st_size / 1e6))
print("Capítulos:", len(CHAPTERS), "· Entradas de búsqueda:", len(nav_index))
print("Anclas rotas:", len(missing))
