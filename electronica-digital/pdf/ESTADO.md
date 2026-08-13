# Estado del trabajo — pausa del 12/08/2026, 20:45 (México)

## Qué está terminado y verificado

**`Electronica-Digital-Guia-Completa.pdf` — 364 páginas, 3.6 MB, tamaño Carta.**
Commit `c41ba20`, ya subido a `origin/claude/electronica-digital-guide-mnbd8l`.

Comprobaciones automáticas, todas en verde sobre este PDF:

| Comprobación | Resultado |
|---|---|
| Sintaxis Markdown sin convertir (tablas, negritas, enlaces, casillas) | 0 |
| Enlaces internos rotos | 0 de 179 |
| Destinos nombrados sin resolver | 0 de 163 |
| Glifos faltantes (125 caracteres especiales de la guía) | 0 |
| Marcadores internos de construcción filtrados | 0 |
| Diagramas ASCII con líneas envueltas | 0 |
| Texto fuera del margen izquierdo | 0 |
| Texto fuera del margen derecho | 5, de 2.8 pt (voladizo de cursivas; despreciable) |
| Huecos de maquetación a media página | 0 |
| Títulos huérfanos sin nada debajo | 0 |
| Páginas casi vacías | 0 |
| Marcadores de navegación | 238 |
| Cobertura de contenido contra los `.md` | 1.00 |

## Defectos corregidos durante la verificación

Los cinco se arreglaron **en los `.md`**, no solo en el PDF, así que GitHub también mejoró.

1. **86 listas que no se convertían** y quedaban como párrafo corrido — afectaba a
   todas las secciones de *Ejercicios* y *Errores típicos* de los 16 módulos. Causa:
   lista pegada al párrafo anterior sin línea en blanco; CommonMark lo permite,
   otros conversores no.
2. **68 de 179 enlaces internos rotos.** Las anclas generadas quitaban los acentos y
   los enlaces escritos a mano los conservan. Ahora `slugify()` replica el algoritmo
   de GitHub.
3. **Una tabla del módulo 03 salía como texto crudo.** Le faltaba la línea en blanco
   previa; se corrigieron las 8 tablas en esa situación.
4. **Énfasis anidado ambiguo** en la práctica 3 del módulo 13.
5. **Casillas `- [ ]`** salían como corchetes literales; ahora son casillas ☐.

## Lo único pendiente

**Barrido visual página por página de las 364 páginas.** Detenido al pausar.

- Imágenes ya renderizadas y listas en `.revision-pdf2/` (364 PNG a 105 dpi,
  ignoradas por git).
- Script del workflow, reutilizable tal cual:
  `~/.claude/projects/-home-user-materias-luis/fc1f20dd-c3ce-59f1-b542-a491501b0c8b/workflows/scripts/revision-visual-final-wf_5a0e7b39-7f0.js`
- Para relanzarlo: `Workflow({scriptPath: "<ruta de arriba>"})`.

### Aviso importante sobre el primer intento

El primer barrido devolvió `confirmados: []`, pero **no significaba "sin defectos"**:
los 12 agentes fallaron porque las imágenes estaban en `/tmp`, fuera del directorio de
trabajo, y sus `Read` fueron bloqueados. Por eso las imágenes ahora viven dentro del
repo. Al relanzar, verificar en el resultado que `sin_acceso` sea 0 antes de dar por
bueno un resultado vacío.

## Cómo regenerar el PDF

```bash
pip install markdown playwright pymupdf fonttools
python3 electronica-digital/pdf/generar_pdf.py
```

## Scripts de verificación

Están en el scratchpad de la sesión (`/tmp/claude-0/.../scratchpad/`), no en el repo:
`check_pdf.py`, `check_links.py`, `scan_leaks.py`, `scan_lists.py`, `detect_layout2.py`.
Si la sesión se pierde, se pueden reescribir: cada uno abre el PDF con PyMuPDF y
compara contra los `.md`.
