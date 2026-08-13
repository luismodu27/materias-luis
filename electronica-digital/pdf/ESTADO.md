# Verificación del PDF — cerrada

**`Electronica-Digital-Guia-Completa.pdf` — 366 páginas, 3.6 MB, tamaño Carta.**

## Resultado

| Comprobación | Resultado |
|---|---|
| Paridad con CommonMark (criterio de GitHub) en los 17 `.md` | **sin desviación** |
| Sintaxis Markdown sin convertir en el PDF | 0 |
| Tablas o listas mal pegadas en el origen | 0 |
| Enlaces internos rotos | 0 de 179 |
| Destinos nombrados sin resolver | 0 de 163 |
| Glifos faltantes (125 caracteres especiales) | 0 |
| Marcadores internos de construcción filtrados | 0 |
| Diagramas ASCII con líneas envueltas | 0 |
| Texto fuera del margen izquierdo | 0 |
| Texto fuera del margen derecho | 5, de 2.8 pt (voladizo de cursivas) |
| Huecos de maquetación a media página | 0 |
| Títulos completamente solos al pie | 0 |
| Bloques de código partidos dejando 1–2 renglones sueltos | 0 |
| Páginas casi vacías | 0 |
| Marcadores de navegación | 238 |
| Cobertura de contenido contra los `.md` | 1.00 |

## Los nueve defectos corregidos

Todos se arreglaron **en los `.md`**, así que la versión de GitHub también mejoró.

1. **86 listas** pegadas al párrafo anterior que se convertían en párrafo corrido —
   afectaba a todas las secciones de *Ejercicios* y *Errores típicos* de los 16 módulos.
2. **68 de 179 enlaces internos rotos**: las anclas generadas quitaban los acentos y
   los enlaces escritos a mano los conservan.
3. **8 tablas** sin línea en blanco previa; una de ellas (módulo 03) salía como texto
   crudo con las barras verticales a la vista.
4. **Énfasis anidado ambiguo** en la práctica 3 del módulo 13.
5. **Casillas `- [ ]`** que salían como corchetes literales.
6. **2 bloques de código indentados dentro de listas** (módulos 09 y 13): se aplastaban
   a código en línea. El cálculo del 555 salía como un renglón corrido.
7. **1 bloque de código dentro de una cita** (módulo 11): el fragmento VHDL de la
   advertencia sobre divisores de reloj no se reconocía como código.
8. **2 listas dentro de citas** pegadas al texto anterior (módulo 01).
9. **Un salto de línea que dejaba `1)` al inicio de renglón** (módulo 03). CommonMark lo
   lee como marcador de lista: **este se veía mal en GitHub y bien en el PDF.**

## Nota sobre el método

La revisión visual con subagentes **no es posible en este entorno**: el manejador de
permisos les quita los parámetros a sus llamadas de herramienta (`Read` sin
`file_path`, `Bash` sin `command`), así que ningún subagente puede abrir un archivo.
Dos intentos devolvieron "cero defectos" que en realidad significaban "cero agentes
pudieron trabajar". **Un resultado vacío de un workflow aquí no es evidencia de nada.**

La verificación efectiva salió de dos frentes:

- **Comparación de parsers** (`diff_parsers.py`): contrasta bloque a bloque la salida
  de python-markdown contra markdown-it-py en modo CommonMark. Cazó los defectos 6 a 9,
  que ninguna revisión a ojo habría encontrado de forma sistemática.
- **Detectores geométricos sobre el PDF** más revisión visual directa de las páginas de
  mayor riesgo (código más ancho, tablas más densas, títulos al pie, aperturas de
  módulo).

## Cómo regenerar

```bash
pip install markdown playwright pymupdf fonttools markdown-it-py
python3 electronica-digital/pdf/generar_pdf.py
```

Si editas los `.md`, vuelve a correr la comparación de parsers antes de publicar: es la
red que atrapa las incompatibilidades invisibles en GitHub.
