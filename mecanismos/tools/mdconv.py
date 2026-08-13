"""Conversor markdown -> HTML hecho a la medida del contenido de la guía.

Soporta exactamente los constructos usados en los 12 capítulos:
encabezados, párrafos, listas (anidadas y de tareas), tablas GFM, citas,
reglas horizontales, bloques de código cercados, <details>/<summary> crudos,
énfasis, código en línea, enlaces y LaTeX ($...$ y $$...$$).

El orden de protección importa: código cercado -> código en línea ->
matemáticas de bloque -> matemáticas en línea. Así ningún `$` dentro de
código se interpreta como fórmula, y ningún `|` dentro de una fórmula
rompe una tabla.
"""
import re, html, unicodedata

# ---------------------------------------------------------------- utilidades

def slug(text):
    """Replica el algoritmo de anclas de GitHub."""
    s = re.sub(r'`([^`]*)`', r'\1', text.strip().lower())
    s = re.sub(r'\*\*|__|\*|_', '', s)
    out = []
    for c in s:
        if c.isalnum() or c in '-_' or unicodedata.category(c) == 'Mn':
            out.append(c)
        elif c.isspace():
            out.append('-')
    return re.sub(r'-{3,}', '--', ''.join(out))


TEX2TXT = [
    (r'\\alpha', 'α'), (r'\\beta', 'β'), (r'\\gamma', 'γ'), (r'\\delta', 'δ'),
    (r'\\Delta', 'Δ'), (r'\\epsilon', 'ε'), (r'\\theta', 'θ'), (r'\\lambda', 'λ'),
    (r'\\mu', 'μ'), (r'\\pi', 'π'), (r'\\rho', 'ρ'), (r'\\sigma', 'σ'),
    (r'\\tau', 'τ'), (r'\\phi', 'φ'), (r'\\psi', 'ψ'), (r'\\omega', 'ω'),
    (r'\\Omega', 'Ω'), (r'\\ne', '≠'), (r'\\leq?', '≤'), (r'\\geq?', '≥'),
    (r'\\times', '×'), (r'\\cdot', '·'), (r'\\pm', '±'), (r'\\mp', '∓'),
    (r'\\infty', '∞'), (r'\\perp', '⊥'), (r'\\approx', '≈'), (r'\\to', '→'),
    (r'\\Rightarrow', '⇒'), (r'\\rightarrow', '→'), (r'\\circ', '°'),
]
SUBS = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
SUPS = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


def tex_to_text(tex):
    """Aproxima una fórmula a texto legible para el índice lateral."""
    for pat, rep in TEX2TXT:
        tex = re.sub(pat + r'(?![A-Za-z])', rep, tex)
    tex = re.sub(r'_\{?(\d+)\}?', lambda m: m.group(1).translate(SUBS), tex)
    tex = re.sub(r'\^\{?(\d+)\}?', lambda m: m.group(1).translate(SUPS), tex)
    tex = re.sub(r'\\(?:mathbf|mathrm|text|boldsymbol|hat|vec|operatorname)\s*', '', tex)
    tex = re.sub(r'\\[A-Za-z]+\s*', '', tex)
    return re.sub(r'\s+', ' ', tex.replace('{', '').replace('}', '').replace('\\', '')).strip()


DIAGRAM_CHARS = set('─│┌┐└┘├┤┬┴┼╱╲╳═║╭╮╰╯▓▄▀█●○◯⊙✕✓⊥∩┄┊↑↓←→↗↘↖➘⟹╔╗╚╝▪')


class Converter:
    def __init__(self, chapter_id, link_mode='app'):
        self.ch = chapter_id
        self.link_mode = link_mode
        self.code = []          # bloques cercados
        self.icode = []         # código en línea
        self.mathd = []         # $$ ... $$
        self.mathi = []         # $ ... $
        self.headings = []      # (nivel, texto, id)

    # ------------------------------------------------------------ protección

    def protect(self, text):
        def take_code(m):
            lang = (m.group(1) or '').strip()
            self.code.append((lang, m.group(2)))
            return '\x00C%d\x00' % (len(self.code) - 1)
        text = re.sub(r'^```([^\n`]*)\n(.*?)^```[ \t]*$',
                      take_code, text, flags=re.S | re.M)

        def take_icode(m):
            self.icode.append(m.group(1))
            return '\x00I%d\x00' % (len(self.icode) - 1)
        text = re.sub(r'`([^`\n]+)`', take_icode, text)

        def take_mathd(m):
            self.mathd.append(m.group(1))
            return '\x00D%d\x00' % (len(self.mathd) - 1)
        text = re.sub(r'\$\$(.+?)\$\$', take_mathd, text, flags=re.S)

        def take_mathi(m):
            self.mathi.append(m.group(1))
            return '\x00M%d\x00' % (len(self.mathi) - 1)
        text = re.sub(r'\$([^$\n]+?)\$', take_mathi, text)
        return text

    TEXTDOT = re.compile(r'\\text\{([^{}]*)·([^{}]*)\}')

    @classmethod
    def fix_tex(cls, tex):
        prev = None
        while prev != tex:
            prev = tex
            tex = cls.TEXTDOT.sub(r'\\text{\1}\\cdot\\text{\2}', tex)
        return tex

    def restore(self, s):
        def code_block(m):
            lang, body = self.code[int(m.group(1))]
            esc = html.escape(body.rstrip('\n'))
            if not lang and any(c in DIAGRAM_CHARS for c in body):
                return ('<figure class="dgm"><pre><code>%s</code></pre></figure>'
                        % esc)
            cls = ' class="lang-%s"' % lang if lang else ''
            label = ('<span class="code-lang">%s</span>' % html.escape(lang)) if lang else ''
            return ('<div class="codewrap">%s<pre><code%s>%s</code></pre></div>'
                    % (label, cls, esc))
        s = re.sub(r'\x00C(\d+)\x00', code_block, s)
        s = re.sub(r'\x00I(\d+)\x00',
                   lambda m: '<code>%s</code>' % html.escape(self.icode[int(m.group(1))]), s)
        s = re.sub(r'\x00D(\d+)\x00',
                   lambda m: '<span class="tex tex-d">%s</span>'
                             % html.escape(self.fix_tex(self.mathd[int(m.group(1))])), s)
        s = re.sub(r'\x00M(\d+)\x00',
                   lambda m: '<span class="tex tex-i">%s</span>'
                             % html.escape(self.fix_tex(self.mathi[int(m.group(1))])), s)
        return s

    # --------------------------------------------------------------- inline

    def inline(self, s):
        s = html.escape(s, quote=False)

        def link(m):
            label, target = m.group(1), m.group(2)
            if target.startswith(('http://', 'https://', 'mailto:')):
                return ('<a href="%s" target="_blank" rel="noopener">%s</a>'
                        % (target, self.inline_no_link(label)))
            path, _, anc = target.partition('#')
            ch = re.sub(r'\.md$', '', path) if path else self.ch
            if self.link_mode == 'doc':
                href = '#%s--%s' % (ch, anc) if anc else '#ch-%s' % ch
            else:
                href = '#/%s' % ch + ('/%s' % anc if anc else '')
            return '<a class="xref" href="%s">%s</a>' % (href, self.inline_no_link(label))
        s = re.sub(r'\[([^\]]*)\]\(([^)\s]+)\)', link, s)

        s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
        s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
        return s

    def inline_no_link(self, s):
        s = html.escape(s, quote=False)
        s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
        s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
        return s

    # ---------------------------------------------------------------- bloques

    HEAD = re.compile(r'^(#{1,6})\s+(.*)$')
    HR = re.compile(r'^(-{3,}|\*{3,}|_{3,})\s*$')
    ULI = re.compile(r'^(\s*)([-*+])\s+(.*)$')
    OLI = re.compile(r'^(\s*)(\d+)\.\s+(.*)$')
    TROW = re.compile(r'^\s*\|.*\|\s*$')
    TSEP = re.compile(r'^\s*\|[\s:|-]+\|\s*$')
    RAWHTML = re.compile(r'^\s*</?(details|summary|div|br)\b', re.I)

    def starts_block(self, line):
        return bool(self.HEAD.match(line) or self.HR.match(line)
                    or self.ULI.match(line) or self.OLI.match(line)
                    or line.startswith('>') or self.TROW.match(line)
                    or self.RAWHTML.match(line) or line.strip() == '')

    def parse(self, lines):
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue

            if self.RAWHTML.match(line):
                out.append(line.strip())
                i += 1
                continue

            m = self.HEAD.match(line)
            if m:
                lvl = len(m.group(1))
                raw = m.group(2).strip()
                sl = slug(self.unprotect_text(raw))
                hid = '%s--%s' % (self.ch, sl)
                self.headings.append((lvl, self.strip_md(raw), hid))
                out.append('<h%d id="%s"><a class="anchor" href="#/%s/%s" '
                           'aria-label="Enlace a esta sección">#</a>%s</h%d>'
                           % (lvl, hid, self.ch, sl, self.inline(raw), lvl))
                i += 1
                continue

            if self.HR.match(line):
                out.append('<hr>')
                i += 1
                continue

            if line.startswith('>'):
                buf = []
                while i < n and (lines[i].startswith('>') or
                                 (lines[i].strip() and buf and not self.starts_block(lines[i]))):
                    buf.append(re.sub(r'^>\s?', '', lines[i]))
                    i += 1
                out.append('<blockquote>%s</blockquote>' % self.parse(buf))
                continue

            if self.TROW.match(line) and i + 1 < n and self.TSEP.match(lines[i + 1]):
                rows = []
                while i < n and self.TROW.match(lines[i]):
                    rows.append(lines[i])
                    i += 1
                out.append(self.table(rows))
                continue

            if self.ULI.match(line) or self.OLI.match(line):
                buf = []
                while i < n and (lines[i].strip() and
                                 (self.ULI.match(lines[i]) or self.OLI.match(lines[i])
                                  or lines[i].startswith(('  ', '\t')))):
                    buf.append(lines[i])
                    i += 1
                out.append(self.list_block(buf))
                continue

            buf = [line]
            i += 1
            while i < n and lines[i].strip() and not self.starts_block(lines[i]):
                buf.append(lines[i])
                i += 1
            para = ' '.join(x.strip() for x in buf)
            # Las fórmulas de bloque son elementos de bloque aunque compartan
            # párrafo con texto (p. ej. "**Etiqueta:**" y la fórmula debajo,
            # sin línea en blanco entre ambas).
            for piece in re.split(r'(\x00D\d+\x00)', para):
                if not piece.strip():
                    continue
                if re.fullmatch(r'\x00D\d+\x00', piece):
                    out.append('<div class="mathblock">%s</div>' % piece)
                else:
                    out.append('<p>%s</p>' % self.inline(piece.strip()))
        return '\n'.join(out)

    def unprotect_text(self, s):
        """Devuelve el texto original de un encabezado, con los marcadores
        de código y matemáticas sustituidos por su fuente literal, para que
        el ancla coincida exactamente con la que genera GitHub."""
        s = re.sub(r'\x00C(\d+)\x00', lambda m: self.code[int(m.group(1))][1], s)
        s = re.sub(r'\x00I(\d+)\x00', lambda m: '`%s`' % self.icode[int(m.group(1))], s)
        s = re.sub(r'\x00D(\d+)\x00', lambda m: '$$%s$$' % self.mathd[int(m.group(1))], s)
        s = re.sub(r'\x00M(\d+)\x00', lambda m: '$%s$' % self.mathi[int(m.group(1))], s)
        return s

    def strip_md(self, s):
        s = self.unprotect_text(s)
        s = re.sub(r'\*\*|__|\*|_', '', s)
        s = re.sub(r'\$\$?([^$]*)\$\$?', lambda m: tex_to_text(m.group(1)), s)
        s = s.replace('`', '')
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'\x00[CIDM]\d+\x00', '', s)
        return s.strip()

    def table(self, rows):
        def cells(r):
            r = r.strip()
            if r.startswith('|'):
                r = r[1:]
            if r.endswith('|'):
                r = r[:-1]
            return [c.strip() for c in r.split('|')]
        head = cells(rows[0])
        aligns = []
        for c in cells(rows[1]):
            c = c.strip()
            aligns.append('center' if c.startswith(':') and c.endswith(':')
                          else 'right' if c.endswith(':')
                          else 'left' if c.startswith(':') else '')
        body = [cells(r) for r in rows[2:]]
        st = lambda k: (' style="text-align:%s"' % aligns[k]) if k < len(aligns) and aligns[k] else ''
        h = ''.join('<th%s>%s</th>' % (st(k), self.inline(c)) for k, c in enumerate(head))
        b = ''.join('<tr>%s</tr>' % ''.join(
            '<td%s>%s</td>' % (st(k), self.inline(c)) for k, c in enumerate(r)) for r in body)
        return ('<div class="tablewrap"><table><thead><tr>%s</tr></thead>'
                '<tbody>%s</tbody></table></div>' % (h, b))

    def list_block(self, lines, base=None):
        items, cur, cur_indent = [], None, 0
        ordered = bool(self.OLI.match(lines[0]))
        if base is None:
            base = len(self.ULI.match(lines[0]).group(1)) if self.ULI.match(lines[0]) \
                else len(self.OLI.match(lines[0]).group(1))
        for line in lines:
            mu, mo = self.ULI.match(line), self.OLI.match(line)
            m = mu or mo
            if m and len(m.group(1)) <= base:
                if cur is not None:
                    items.append(cur)
                cur = [m.group(3)]
                cur_indent = len(m.group(1))
            elif cur is not None:
                cur.append(line[min(len(line) - len(line.lstrip()), cur_indent + 2):])
        if cur is not None:
            items.append(cur)

        out = []
        for it in items:
            first = it[0]
            task = re.match(r'^\[( |x|X)\]\s*(.*)$', first)
            klass = ''
            if task:
                done = task.group(1).lower() == 'x'
                first = ('<span class="cbx%s" aria-hidden="true"></span>%s'
                         % (' done' if done else '', self.inline(task.group(2))))
                klass = ' class="task"'
            else:
                first = self.inline(first)
            rest = it[1:]
            sub = ''
            if rest and any(x.strip() for x in rest):
                if any(self.ULI.match(x) or self.OLI.match(x) for x in rest):
                    inner = [x for x in rest if x.strip()]
                    sub = self.list_block(inner)
                else:
                    cont = ' '.join(x.strip() for x in rest if x.strip())
                    if cont:
                        first += ' ' + self.inline(cont)
            out.append('<li%s>%s%s</li>' % (klass, first, sub))
        tag = 'ol' if ordered else 'ul'
        return '<%s>%s</%s>' % (tag, ''.join(out), tag)

    # ------------------------------------------------------------------ api

    def run(self, text):
        text = self.protect(text)
        body = self.parse(text.replace('\r\n', '\n').split('\n'))
        return self.restore(body)


def convert(text, chapter_id, link_mode='app'):
    c = Converter(chapter_id, link_mode)
    return c.run(text), c.headings
