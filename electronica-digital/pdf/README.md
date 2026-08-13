# PDF de la guía

**[`Electronica-Digital-Guia-Completa.pdf`](Electronica-Digital-Guia-Completa.pdf)** —
los 16 módulos en un solo archivo, listo para compartir o imprimir.

| | |
|---|---|
| Páginas | 359 |
| Tamaño | Carta (8.5 × 11 in) |
| Peso | ~3.6 MB |
| Marcadores | 238 (índice navegable en el visor de PDF) |
| Índice impreso | Con números de página, al inicio |

## Cómo se genera

El PDF se construye a partir de los mismos archivos `.md` del directorio padre, así que
**la fuente de verdad siempre son los Markdown**. Si editas un módulo, regenera el PDF:

```bash
python3 electronica-digital/pdf/generar_pdf.py
```

### Requisitos

```bash
pip install markdown playwright pymupdf fonttools
```

Además necesita **Chromium** (el script lo busca en la ruta de Playwright) y las fuentes
**DejaVu**, que traen los glifos de dibujo de cajas (`┌ ─ │ └`) que usan los diagramas
ASCII de la guía.

### Qué hace el script

1. Convierte los 17 `.md` a un solo documento HTML con anclas únicas por módulo.
2. **Dimensiona cada bloque de código** para que su línea más ancha quepa sin
   envolverse — crítico para que los diagramas ASCII no se rompan. El bloque más ancho
   de la guía tiene 90 columnas.
3. Renderiza con Chromium, localiza cada encabezado y **reconstruye el índice con los
   números de página reales**, repitiendo hasta que el paginado se estabiliza.
4. Hace una pasada final sin los marcadores internos (para que copiar y pegar quede
   limpio).
5. Estampa encabezado corrido con el módulo, pie con número de página, y agrega los
   marcadores de navegación y los metadatos.

## Verificación

El PDF pasó estas comprobaciones automáticas:

- Sin sintaxis Markdown sin convertir (tablas, negritas, enlaces, casillas).
- Sin glifos faltantes: los 125 caracteres especiales de la guía existen en las fuentes
  embebidas.
- Sin líneas de diagramas ASCII envueltas ni texto fuera de márgenes.
- Cobertura de contenido 1.00 respecto a los Markdown de origen.
- Las 359 páginas revisadas visualmente una por una.
