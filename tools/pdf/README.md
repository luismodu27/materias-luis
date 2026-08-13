# Generador del PDF

Convierte los archivos markdown de `maquinas-electricas/` en un solo PDF:
**`maquinas-electricas/Maquinas-Electricas-Guia-Completa.pdf`**.

## Cómo funciona

| Paso | Script | Qué hace |
|---|---|---|
| 1 | `build_pdf.py` | Une los 12 archivos, convierte markdown → HTML, expande las cajas `<details>` (las soluciones) y genera el índice |
| 2 | `render.py` | Renderiza con Chromium en **dos pasadas**: la primera localiza en qué página cae cada sección, la segunda escribe esos números en el índice. Luego pega la portada |

Las fórmulas se renderizan con **KaTeX**, no con imágenes: el texto del PDF es
seleccionable y buscable.

## Requisitos

```bash
pip install markdown playwright pypdf
# Chromium ya viene instalado en el entorno; NO ejecutes "playwright install"
```

Descargar KaTeX al directorio de trabajo (una sola vez):

```bash
BUILD_DIR=/tmp/guia-build
mkdir -p $BUILD_DIR/katex/fonts && cd $BUILD_DIR/katex
V=0.16.11
curl -sSLO https://cdn.jsdelivr.net/npm/katex@$V/dist/katex.min.css
curl -sSLO https://cdn.jsdelivr.net/npm/katex@$V/dist/katex.min.js
curl -sSLO https://cdn.jsdelivr.net/npm/katex@$V/dist/contrib/auto-render.min.js
for f in $(grep -o 'fonts/KaTeX_[A-Za-z0-9-]*\.woff2' katex.min.css | sort -u); do
  curl -sSL -o "$f" "https://cdn.jsdelivr.net/npm/katex@$V/dist/$f"
done
```

## Uso

```bash
export BUILD_DIR=/tmp/guia-build
cp tools/pdf/style.css $BUILD_DIR/
python3 tools/pdf/build_pdf.py     # markdown -> HTML
python3 tools/pdf/render.py        # HTML -> PDF (dos pasadas)
```

`render.py` avisa si la segunda pasada cambia el número de páginas
(`⚠ CORRIMIENTO`), lo que significaría que los números del índice quedaron
desfasados.

## Detalles que importan

- **`style.css`** controla toda la apariencia impresa: tamaño de página (Carta),
  márgenes, saltos de página por capítulo, encabezados de tabla que se repiten al
  cortar, y las cajas de "Solución".
- **Secciones omitidas:** `build_pdf.py` elimina del PDF las partes dirigidas al chat
  ("Cómo pedirme cosas en este chat", "Qué pedirme en este chat"), que no tienen
  sentido en un documento que se comparte. Ver la lista `DROP_SECTIONS`.
- **Verificación de fórmulas:** el HTML generado expone `window.__katexErrors`. Para
  comprobar que ninguna fórmula falló, tras cargar `body.html` en Chromium busca
  elementos de color `rgb(204, 0, 0)` dentro de `.katex` — deben ser **cero**.
