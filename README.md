# materias-luis

Guías de estudio de Ingeniería Mecatrónica.

## Materias

| Semestre | Materia | Guía | Web | PDF |
|---|---|---|---|---|
| 5° | **Mecanismos** | [`mecanismos/`](mecanismos/) | [`.html`](mecanismos/guia-mecanismos.html) | [`.pdf`](mecanismos/guia-mecanismos.pdf) |

## Cómo están hechas estas guías

Cada materia vive en su propia carpeta y es autocontenida:

- Empieza con un capítulo **00 de prerrequisitos** que re-explica desde cero lo que
  viene de materias anteriores. No se asume que recuerdes nada: si la guía usa un
  producto cruz, primero te explica el producto cruz.
- Cada capítulo va de la **intuición física** → **formalismo matemático** →
  **ejemplo numérico completo** → **errores típicos** → **problemas propuestos**.
- Los ejemplos numéricos están **verificados computacionalmente**, no estimados.
- Las fórmulas usan LaTeX (GitHub las renderiza directamente).
- Cada materia se compila además a una **página web autocontenida** (un solo
  archivo HTML con buscador e índice, sin dependencias externas) y a un **PDF
  paginado** con índice numerado, para imprimir o leer sin conexión.

## Notación general

| Símbolo | Significado |
|---|---|
| $\theta$ | ángulo de posición (rad o grados) |
| $\omega$ | velocidad angular (rad/s) |
| $\alpha$ | aceleración angular (rad/s²) |
| $\mathbf{v}$, $\mathbf{a}$ | velocidad y aceleración lineales |
| CCW / CW | antihorario / horario (CCW = positivo) |
