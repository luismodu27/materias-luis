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

## Archivos

| Archivo | Qué hace |
|---|---|
| `mdconv.py` | Markdown → HTML a la medida del contenido: tablas, listas anidadas, `<details>`, diagramas ASCII y LaTeX. Replica el algoritmo de anclas de GitHub para que los enlaces entre capítulos coincidan. |
| `build.py` | Ensambla la página: tokens de color, tipografía, índice lateral, buscador, ruteo por hash y estilos de impresión. |

## Notas de implementación

- El orden de protección en `mdconv.py` importa: código cercado → código en
  línea → `$$…$$` → `$…$`. Así ningún `$` dentro de código se toma como
  fórmula y ningún `|` dentro de una fórmula rompe una tabla.
- `·` dentro de `\text{}` rompe KaTeX (se mapea a `\cdotp`, indefinido en modo
  texto). `Converter.fix_tex` lo convierte a `\text{N}\cdot\text{m}`.
- Las fórmulas se renderizan por capítulo, no de golpe, para que la carga
  inicial sea rápida en celular.
