# Mecanismos — Guía completa

Ingeniería Mecatrónica, 5° semestre.

> **📖 Versión web:** [`guia-mecanismos.html`](guia-mecanismos.html) reúne los 12
> capítulos en una sola página con buscador, índice lateral y fórmulas
> renderizadas. Es un archivo autocontenido: se puede abrir sin conexión y
> compartir tal cual.
>
> **📄 Versión PDF:** [`guia-mecanismos.pdf`](guia-mecanismos.pdf) — 183 páginas
> tamaño carta, con índice numerado y las soluciones desplegadas, para imprimir
> o leer sin conexión.
>
> Ambas se regeneran con [`tools/`](tools/).

---

## ¿De qué trata esta materia, en una frase?

**Mecanismos es la materia donde aprendes a diseñar y analizar los "huesos y
articulaciones" de una máquina**: qué se mueve, hacia dónde, qué tan rápido, con
qué aceleración y con qué fuerzas — antes de que exista un motor, un sensor o una
línea de código.

En Mecatrónica esto importa porque **el control no puede arreglar una geometría mal
diseñada**. Si un brazo pasa por una posición de agarrotamiento, ningún PID lo
saca de ahí. Si una leva tiene aceleración discontinua, el servo va a vibrar sin
importar qué tan fino sintonices. Mecanismos es la capa de abajo de todo lo demás
que vas a hacer.

---

## Mapa de la materia

Toda la materia es, en el fondo, **una sola idea aplicada seis veces**:

> Escribe una ecuación que diga "el mecanismo está cerrado" (ecuación de lazo).
> Deriva esa ecuación una vez → velocidades. Derívala otra vez → aceleraciones.
> Aplica Newton → fuerzas.

```
                    ┌─────────────────────────────┐
                    │  01. FUNDAMENTOS            │
                    │  ¿Qué es y cuántos GDL      │
                    │  tiene? ¿Puede girar?       │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │  02. POSICIÓN               │  ecuación de lazo
                    │  ¿Dónde está cada eslabón?  │  R₂+R₃−R₄−R₁ = 0
                    └──────────────┬──────────────┘
                                   │  d/dt
                    ┌──────────────▼──────────────┐
                    │  03. VELOCIDAD              │
                    │  ¿Qué tan rápido?           │
                    └──────────────┬──────────────┘
                                   │  d/dt
                    ┌──────────────▼──────────────┐
                    │  04. ACELERACIÓN            │
                    │  ¿Cómo cambia la velocidad? │
                    └──────────────┬──────────────┘
                                   │  × masa (Newton)
                    ┌──────────────▼──────────────┐
                    │  05. FUERZAS Y DINÁMICA     │
                    │  ¿Qué motor necesito?       │
                    └─────────────────────────────┘

        Casos especiales con teoría propia:
        06. LEVAS          — movimiento programado punto por punto
        07. ENGRANES       — transmisión con relación exacta y constante
        08. SÍNTESIS       — el problema inverso: dado el movimiento, diseña
```

---

## Índice

| # | Capítulo | Qué aprendes |
|---|---|---|
| 00 | [Prerrequisitos](00-prerrequisitos.md) | Vectores, complejos, derivadas, estática y dinámica — **re-explicados desde cero** |
| 01 | [Fundamentos y movilidad](01-fundamentos.md) | Eslabones, juntas, grados de libertad, Grashof, inversiones |
| 02 | [Análisis de posición](02-posicion.md) | Dónde está todo, para cualquier ángulo de entrada |
| 03 | [Análisis de velocidad](03-velocidad.md) | Centros instantáneos, velocidad relativa, método analítico |
| 04 | [Análisis de aceleración](04-aceleracion.md) | Componentes normal/tangencial y la aceleración de Coriolis |
| 05 | [Análisis de fuerzas](05-fuerzas.md) | Estático, dinámico, D'Alembert, volantes, balanceo |
| 06 | [Levas](06-levas.md) | Diagramas SVAJ, leyes de movimiento, ángulo de presión |
| 07 | [Engranes y trenes](07-engranes.md) | Involuta, nomenclatura, trenes ordinarios y planetarios |
| 08 | [Síntesis de mecanismos](08-sintesis.md) | El problema inverso: diseñar el mecanismo |
| 09 | [Formulario](09-formulario.md) | Todas las fórmulas en 4 páginas, para el examen |
| 10 | [Problemas resueltos](10-problemas-resueltos.md) | 12 problemas tipo examen, paso a paso |
| 11 | [Errores frecuentes](11-errores-frecuentes.md) | Los 25 errores que más cuestan puntos |

---

## El ejemplo maestro

Para que no tengas que reaprender un mecanismo nuevo en cada capítulo, **casi
todos los capítulos usan el mismo mecanismo de cuatro barras**:

$$a = 40 \text{ mm} \quad b = 120 \text{ mm} \quad c = 80 \text{ mm} \quad d = 100 \text{ mm}$$
$$\theta_2 = 60°, \quad \omega_2 = 10 \text{ rad/s (CCW)}, \quad \alpha_2 = 0$$

Lo vas a ver resuelto por posición (cap. 02), por tres métodos de velocidad
(cap. 03), por aceleración (cap. 04) y por fuerzas (cap. 05). Así ves que **los
métodos distintos dan el mismo número**, que es la mejor forma de convencerte de
que entendiste.

Resultados de referencia (memorízalos para autoverificarte):

| Cantidad | Valor |
|---|---|
| $\theta_3$ | $18.376°$ |
| $\theta_4$ | $64.944°$ |
| $\mu$ (ángulo de transmisión) | $46.57°$ |
| $\omega_3$ | $-0.3956$ rad/s |
| $\omega_4$ | $+4.5735$ rad/s |
| $\alpha_3$ | $+26.68$ rad/s² |
| $\alpha_4$ | $+31.99$ rad/s² |

---

## Cómo estudiar esta materia (consejo honesto)

1. **No memorices las fórmulas cerradas de Freudenstein.** Memoriza el *método*:
   escribe el lazo, sepáralo en componentes, deriva. En un examen puedes
   reconstruir todo en 5 minutos. Si memorizas la fórmula y se te olvida un
   signo, estás perdido.

2. **Dibuja siempre, a escala, antes de calcular.** El 80% de los errores en esta
   materia son de configuración (rama abierta vs cruzada) o de signo, y un dibujo
   a escala los detecta en 10 segundos.

3. **Verifica con un método distinto.** Si sacaste $\omega_4$ analíticamente,
   compruébalo con centros instantáneos. Si coinciden, es casi imposible que ambos
   estén mal.

4. **Los ángulos siempre medidos desde el eje $+x$, positivos CCW.** Sin
   excepciones. La mitad de los errores de signo vienen de cambiar de convención
   a media hoja.

5. **`atan2(y, x)`, nunca `atan(y/x)`.** `atan` pierde el cuadrante y te manda
   180° de error. Está explicado en el [capítulo 00](00-prerrequisitos.md#6-atan2).

---

## Software recomendado

| Herramienta | Para qué | Costo |
|---|---|---|
| **GeoGebra** | Simular un mecanismo en 10 min sin programar. Lo mejor para entender. | Gratis |
| **Python + numpy/matplotlib** | Barrer $\theta_2$ de 0° a 360° y graficar. Ya sabes programar de 2° semestre. | Gratis |
| **SolidWorks Motion** | Ya usas SolidWorks de Dibujo asistido. Módulo de movimiento. | Licencia escolar |
| **Linkage** (David Rector) | Diseño rápido de 4 barras y curvas de acoplador. | Gratis |
| **Working Model 2D** | El clásico de la materia. | De paga |

---

## Bibliografía

- **Norton, R.** *Diseño de Maquinaria*, McGraw-Hill. — El estándar de la materia
  en el TecNM. La notación de esta guía sigue la suya ($a, b, c, d$ para los
  eslabones, $\theta_2$ como entrada).
- **Myszka, D.** *Máquinas y Mecanismos*, Pearson. — Más fácil, muy gráfico. Bueno
  si Norton se te hace pesado.
- **Shigley & Uicker.** *Teoría de Máquinas y Mecanismos*. — Más riguroso,
  excelente en engranes y centros instantáneos.
- **Erdman & Sandor.** *Diseño de Mecanismos*. — El mejor en síntesis.
