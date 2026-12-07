# Materias — Luis · Ingeniería Mecatrónica (TecNM)

Repositorio personal de guías de estudio, formularios, problemas resueltos y
herramientas interactivas para la carrera de Ingeniería Mecatrónica.

## Plan de estudios

| Semestre | Materias |
|---|---|
| 1° | Cálculo diferencial · Química · Metrología y normalización · Dibujo asistido por computadora · Fundamentos de investigación · Administración y contabilidad |
| 2° | Cálculo integral · Ciencia e ingeniería de materiales · Estadística y control de calidad · Programación básica · Desarrollo sustentable · Taller de ética |
| 3° | Cálculo vectorial · Álgebra lineal · Electromagnetismo · Estática · Métodos numéricos · Procesos de fabricación |
| 4° | Ecuaciones diferenciales · Dinámica · Análisis de circuitos eléctricos · Mecánica de materiales · Fundamentos de termodinámica · Taller de investigación I |
| **5°** | Electrónica digital · Mecanismos · Electrónica analógica · **[Análisis de fluidos](./analisis-de-fluidos/)** · Máquinas eléctricas · Taller de investigación II |

## Guías disponibles

### 📘 [Análisis de Fluidos](./analisis-de-fluidos/) — 5° semestre

Guía completa del curso: 9 unidades temáticas, formulario, tablas de
propiedades, problemas resueltos paso a paso, plan de estudio de 16 semanas y
un simulador interactivo en HTML (diagrama de Moody, Bernoulli, pérdidas en
tuberías, punto de operación de bombas, conversor de unidades).

👉 **Empieza aquí:** [`analisis-de-fluidos/README.md`](./analisis-de-fluidos/README.md)
📄 **PDF completo para compartir (245 pp.):** [`Analisis-de-Fluidos-Guia-Completa.pdf`](./analisis-de-fluidos/Analisis-de-Fluidos-Guia-Completa.pdf)
🧮 **Simulador en línea:** https://claude.ai/code/artifact/fd0df986-6f68-4f0e-b21d-89bdad527700

---

## Cómo está organizado cada curso

```
<materia>/
  README.md              índice, mapa del curso y cómo estudiarlo
  00-prerrequisitos.md   repaso de lo que traes de semestres anteriores
  NN-<unidad>.md         una unidad temática por archivo
  10-formulario.md       todas las fórmulas en una sola hoja
  11-problemas-*.md      problemas resueltos paso a paso
  12-tablas-*.md         tablas de propiedades y conversiones
  13-plan-de-estudio.md  calendario de 16 semanas + errores comunes
  14-glosario.md         términos en español/inglés
  herramientas/          calculadoras y simuladores interactivos
```

## Convenciones

- **Unidades:** Sistema Internacional (SI) como base. Cuando el sistema inglés
  es común en la industria mexicana (psi, gpm, HP), se indica la conversión.
- **Notación matemática:** texto plano legible (`dP/dz`, `∫`, `∂`, `ρ`, `μ`)
  para que se lea bien en GitHub, en el celular y en papel impreso.
- **Notas de conexión:** los bloques `> 🔗 CONEXIÓN` señalan de dónde viene un
  concepto (qué materia previa) y hacia dónde va (qué materia futura).
- **Trampas:** los bloques `> ⚠️ TRAMPA` marcan los errores que más se cobran
  en examen.
