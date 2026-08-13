# Generador de la versión web

`guia-mecanismos.html` se compila a partir de los 12 capítulos en markdown.
Es un **archivo único autocontenido**: tipografías, KaTeX y todos los recursos
van embebidos como data URIs, así que funciona sin conexión y sin CDN.

## Regenerar

```bash
mkdir -p build && cd build

# KaTeX (renderizado de fórmulas) y tipografías IBM Plex
npm pack katex@0.16.11 && tar xzf katex-0.16.11.tgz
for p in ibm-plex-serif ibm-plex-sans-condensed ibm-plex-mono; do
  npm pack @fontsource/$p
  mkdir -p plex/$p && tar xzf fontsource-$p-*.tgz -C plex/$p --strip-components=1
done

cp ../mdconv.py ../build.py .
python3 build.py
```

Genera dos archivos:

- `mecanismos/guia-mecanismos.html` — el entregable, **sin** `<!doctype>`
  porque el host de artifacts envuelve el contenido al publicar.
- `build/preview.html` — copia local **con** doctype. Hace falta para probar
  en el navegador: sin doctype el navegador entra en *quirks mode* y KaTeX
  se niega a renderizar.

## Regenerar el PDF

Con el paso anterior hecho (KaTeX y tipografías en `build/`):

```bash
cd build && cp ../topdf.mjs ../build_pdf.py .
npm i playwright pdfjs-dist
node topdf.mjs
```

Son **dos pasadas**: la primera mide en qué página cae cada capítulo y sección,
la segunda vuelve a imprimir con esos números ya puestos en el índice. Al final
verifica sobre el PDF definitivo que lo impreso coincida con la realidad —
añadir los números podría haber alargado el índice y desplazado todo.

## Archivos

| Archivo | Qué hace |
|---|---|
| `mdconv.py` | Markdown → HTML a la medida del contenido: tablas, listas anidadas, `<details>`, diagramas ASCII y LaTeX. Replica el algoritmo de anclas de GitHub para que los enlaces entre capítulos coincidan. |
| `build.py` | Ensambla la página web: tokens de color, tipografía, índice lateral, buscador, ruteo por hash y estilos de impresión. |
| `build_pdf.py` | Genera el HTML de impresión: portada, índice con guías de puntos, capítulos que empiezan en página nueva y soluciones desplegadas. |
| `topdf.mjs` | Imprime a PDF con Chromium en dos pasadas y verifica los números de página. |

## Notas de implementación

- El orden de protección en `mdconv.py` importa: código cercado → código en
  línea → `$$…$$` → `$…$`. Así ningún `$` dentro de código se toma como
  fórmula y ningún `|` dentro de una fórmula rompe una tabla.
- `·` dentro de `\text{}` rompe KaTeX (se mapea a `\cdotp`, indefinido en modo
  texto). `Converter.fix_tex` lo convierte a `\text{N}\cdot\text{m}`.
- Las fórmulas se renderizan por capítulo, no de golpe, para que la carga
  inicial sea rápida en celular.
- Para el PDF, cada capítulo y cada sección llevan un marcador `⟦id⟧` invisible
  (blanco, 1 px). Ubicar las secciones por su título fallaba: "Problemas" casa
  con cualquier párrafo que mencione la palabra. Ojo: pdfjs extrae ese texto de
  1 px **glifo por glifo**, así que hay que quitarle los espacios intercalados.
- El HTML web se publica **sin** `<!doctype>` (el host de artifacts lo añade),
  pero para probar en local hace falta añadirlo: sin él el navegador entra en
  *quirks mode* y KaTeX se niega a renderizar.
