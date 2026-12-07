# Cómo se genera el PDF

El archivo [`Analisis-de-Fluidos-Guia-Completa.pdf`](../../Analisis-de-Fluidos-Guia-Completa.pdf)
se compone automáticamente a partir de los archivos Markdown de la guía. **No lo
edites a mano:** edita el Markdown y vuelve a generarlo.

## Qué hace cada archivo

| Archivo | Función |
|---|---|
| `build_pdf.py` | Fusiona los 16 Markdown en un solo HTML (`body.html`). Reordena las 30 soluciones al Apéndice A y las respuestas del autodiagnóstico al Apéndice B, reescribe los enlaces internos, convierte las citas en llamados de color y ajusta el tamaño de cada bloque de diagrama ASCII para que quepa a lo ancho de la página. |
| `print.css` | Hoja de estilo de impresión: tamaño carta, cuerpo en Charter, rótulos y diagramas en DejaVu Sans Mono, tablas, llamados y portada. |
| `render.mjs` | Renderiza a PDF con Chromium (Playwright), detecta desbordes horizontales y extrae de qué página quedó cada título para poder numerar el índice. |
| `build_front.py` | Arma la portada y el índice general **con los folios reales** leídos del paso anterior. |

## Regenerar

```bash
cd analisis-de-fluidos/herramientas/pdf
npm i playwright pdf-lib pdfjs-dist
pip install markdown

python3 build_pdf.py          # -> body.html
node    render.mjs body       # -> body.pdf + pagemap.json  (imprime el nº de páginas)
echo <n_paginas> > bodypages.txt
python3 build_front.py        # -> front.html (portada + índice con folios)
node    render.mjs front      # -> une todo en Analisis-de-Fluidos-Guia-Completa.pdf
```

El paso `render.mjs body` imprime cuántas páginas tiene el cuerpo; ese número va
en `bodypages.txt` para que la portada muestre el total correcto.

## Verificaciones automáticas

`render.mjs` reporta:

- **errores de JavaScript** en la página (deben ser cero),
- **desbordes horizontales** — cualquier tabla o diagrama más ancho que la caja
  de texto (deben ser cero; si aparece alguno, baja el tamaño de fuente del
  bloque en `size_pre()` de `build_pdf.py`),
- **marcadores no hallados** — títulos que no se pudieron localizar para el
  índice (deben ser cero).

## Notas de composición

- Página **carta** (215.9 × 279.4 mm), márgenes 18/22 mm.
- Los diagramas ASCII se agrupan en cuatro tamaños según su línea más larga
  (hasta 76, 86, 96 o más caracteres) para que nunca se corten a lo ancho.
- Un bloque se mantiene íntegro en una sola página si es un diagrama (contiene
  caracteres de dibujo) y no pasa de 30 líneas; los listados largos de fórmulas
  sí pueden partirse entre páginas.
- El índice se numera en dos pasadas: primero se imprime el cuerpo con
  marcadores invisibles en cada título, se lee en qué página cayó cada uno, y
  con eso se compone la portada y el índice, que van sin folio al inicio.
