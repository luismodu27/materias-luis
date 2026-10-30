"""Genera el PDF del reporte a partir de reporte.html (portada sin número + cuerpo numerado e índice con páginas)."""
import re, sys, subprocess, tempfile, pathlib
from pypdf import PdfReader, PdfWriter

AQUI = pathlib.Path(__file__).parent
SALIDA = AQUI / (sys.argv[1] if len(sys.argv) > 1 else "GRUPO_EQUIPO_X.pdf")
html = (AQUI / "reporte.html").read_text(encoding="utf-8")
cab, cuerpo = html.split("<body>", 1)
cuerpo = cuerpo.replace("</body>\n</html>", "")
portada, resto = cuerpo.split("<!-- ============================ ÍNDICE", 1)
resto = "<!-- " + resto.replace('<section class="salto">', "<section>", 1)

PIE = ('<div style="width:100%;font-size:8pt;font-family:Liberation Sans;color:#1f3b73;'
       'padding:0 2.2cm 0 2.5cm;display:flex;justify-content:space-between;">'
       '<span>Análisis de Fluidos · Unidad 2 · Actividad 1</span>'
       '<span>– <span class="pageNumber"></span> –</span></div>')

def render(body, ruta, pie):
    entrada = ruta.with_suffix(".html")
    entrada.write_text(cab + "<body>" + body + "</body></html>", encoding="utf-8")
    subprocess.run(["node", str(AQUI / "render.js"), str(entrada), str(ruta)] + ([PIE] if pie else []), check=True)

ids = re.findall(r"\{\{p:([\w-]+)\}\}", resto)
tmp = pathlib.Path(tempfile.mkdtemp())
if True:
    render(portada, tmp / "portada.pdf", False)
    # Pasada 1: localizar cada encabezado (marcado con un token único) para obtener su página.
    marcado = resto
    for i in ids:
        marcado = re.sub(rf'(id="{re.escape(i)}">)', rf'\1<span style="font-size:1px">QQ{ids.index(i)}QQ</span>', marcado, count=1)
    render(marcado.replace("{{p:", "{{x:"), tmp / "p1.pdf", True)
    paginas = {}
    for n, pag in enumerate(PdfReader(tmp / "p1.pdf").pages, 1):
        for k in re.findall(r"QQ(\d+)QQ", pag.extract_text().replace(" ", "")):
            paginas.setdefault(ids[int(k)], n)
    final = resto
    for i in ids:
        final = final.replace("{{p:%s}}" % i, str(paginas[i]))
    render(final, tmp / "cuerpo.pdf", True)

w = PdfWriter()
for f in ("portada.pdf", "cuerpo.pdf"):
    for pag in PdfReader(tmp / f).pages:
        w.add_page(pag)
w.add_metadata({"/Title": "Actividad 1 – Principio de Pascal en la Ingeniería Mecatrónica"})
w.write(SALIDA)
print(SALIDA, paginas)
