# 03 — Análisis de velocidad

> **La pregunta:** si la manivela gira a $\omega_2$, ¿qué tan rápido se mueve todo
> lo demás?
>
> **La idea:** ya tienes la ecuación de lazo del capítulo 02. **Derívala respecto al
> tiempo.** Eso es todo. Los tres métodos de este capítulo son tres formas de hacer
> lo mismo.

---

## Índice

1. [Qué significa $\omega$ y por qué el signo importa](#1-qué-significa-omega)
2. [Método 1: velocidad relativa (polígonos)](#2-método-1-velocidad-relativa)
3. [Método 2: centros instantáneos](#3-método-2-centros-instantáneos)
4. [Método 3: analítico (derivar el lazo)](#4-método-3-analítico)
5. [Los tres métodos sobre el ejemplo maestro](#5-verificación-cruzada-los-tres-métodos)
6. [Manivela–corredera](#6-manivela-corredera)
7. [Deslizamiento entre eslabones](#7-deslizamiento-entre-eslabones)
8. [Ventaja mecánica](#8-ventaja-mecánica)
9. [Código en Python](#9-código-en-python)
10. [Errores frecuentes](#errores-frecuentes)
11. [Problemas](#problemas)

---

## 1. Qué significa $\omega$

$$\omega = \frac{d\theta}{dt} \qquad [\text{rad/s}]$$

**Hechos que tienes que tener claros:**

1. **$\omega$ es una propiedad del eslabón completo, no de un punto.** Todos los
   puntos de un cuerpo rígido tienen la **misma** $\omega$. Lo que cambia de punto a
   punto es la **velocidad lineal** $\mathbf{v}$.

2. **Signo:** positivo = CCW. Un resultado $\omega_3 = -0.396$ rad/s significa que
   el acoplador gira **en sentido horario**.

3. **$\omega_2$ constante ≠ todo constante.** En el ejemplo maestro
   $\omega_2 = 10$ rad/s es constante (motor de velocidad fija), pero $\omega_3$ y
   $\omega_4$ **varían con $\theta_2$**. Esa variación es justamente lo que produce
   $\alpha_3$ y $\alpha_4$ en el capítulo 04.

4. **Relación con la velocidad lineal:** para un punto $P$ a distancia $r$ de un
   centro de rotación,
   $$v_P = \omega\,r$$
   con $\mathbf{v}_P$ **perpendicular** a $r$.

> **Conexión con Análisis de circuitos:** $\omega$ aquí es la misma idea que la
> frecuencia angular de un fasor. Y de hecho, un eslabón girando a $\omega$
> constante *es* un fasor: $Re^{j\omega t}$. La diferencia es que en un mecanismo
> los $\omega$ de cada eslabón son distintos y varían.

---

## 2. Método 1: velocidad relativa

### La ecuación fundamental

Para **dos puntos del mismo cuerpo rígido**:

$$\boxed{\ \mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}\ } \qquad \mathbf{v}_{B/A} = \boldsymbol{\omega}\times\mathbf{r}_{B/A}$$

- $|\mathbf{v}_{B/A}| = \omega\cdot|AB|$
- **Dirección: perpendicular a $AB$**, en el sentido de giro de $\omega$

```
     El punto B, visto desde A, solo puede girar alrededor de A
     (porque el eslabón es rigido -> |AB| no cambia).
     Por eso v_B/A es SIEMPRE perpendicular a AB.

              v_B/A
                ↑
                │
      A ●───────● B
```

### Aplicación al cuatro barras

Tenemos tres relaciones:

| Punto | Relación | Qué sabemos |
|---|---|---|
| $A$ (en eslabón 2) | $\mathbf{v}_A = \boldsymbol{\omega}_2\times\mathbf{r}_{A/O_2}$ | **Todo**: magnitud $a\omega_2$, dirección $\perp O_2A$ |
| $B$ (en eslabón 4) | $\mathbf{v}_B = \boldsymbol{\omega}_4\times\mathbf{r}_{B/O_4}$ | Solo la **dirección**: $\perp O_4B$ |
| $B$ desde $A$ (eslabón 3) | $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}_3\times\mathbf{r}_{B/A}$ | Solo la **dirección** de $\mathbf{v}_{B/A}$: $\perp AB$ |

Igualando:

$$\underbrace{\mathbf{v}_A}_{\text{conocida}} + \underbrace{\mathbf{v}_{B/A}}_{\text{dirección conocida}} = \underbrace{\mathbf{v}_B}_{\text{dirección conocida}}$$

**Dos incógnitas escalares** (las magnitudes) y **dos ecuaciones** (componentes $x$ e
$y$). ✓

### Construcción gráfica: el polígono de velocidades

1. Dibuja $\mathbf{v}_A$ a escala desde un punto origen $O_v$ (el "polo").
2. Desde la punta de $\mathbf{v}_A$, traza una **línea de dirección** perpendicular
   a $AB$ (ahí vivirá $\mathbf{v}_{B/A}$).
3. Desde el polo $O_v$, traza una línea perpendicular a $O_4B$ (ahí vivirá
   $\mathbf{v}_B$).
4. **La intersección cierra el polígono.**
5. Mide: $\omega_3 = |\mathbf{v}_{B/A}|/b$, $\omega_4 = |\mathbf{v}_B|/c$.

```
                       ┊  ⊥ a AB
                       ┊
          v_A          ┊  v_B/A
   O_v ●──────────────►●┄┄┄┄┄┄┄┄►●
        ╲                         ┊
          ╲                       ┊
            ╲  v_B                ┊  ⊥ a O₄B
              ╲                   ┊
                ╲                 ┊
                  ➘───────────────●
```

6. **Determinar el sentido de $\omega_3$:** mira hacia dónde apunta
   $\mathbf{v}_{B/A}$ (que va **de $A$ hacia $B$** en el polígono). Imagina ese
   vector aplicado en $B$ con $A$ fijo: si te hace girar CCW, $\omega_3 > 0$.

> **La imagen de velocidad (velocity image).** Un teorema bonito: los puntos de un
> mismo eslabón forman en el polígono de velocidades un triángulo **semejante** al
> triángulo físico del eslabón, rotado 90°. Sirve para encontrar la velocidad de
> cualquier punto del acoplador sin cálculos extra.

### Ventajas y desventajas

| ✅ | ❌ |
|---|---|
| Muy intuitivo, ves la física | Lento y con error de dibujo |
| Detecta errores conceptuales | Hay que rehacerlo para cada $\theta_2$ |
| Sirve para verificar | No sirve para programar |

---

## 3. Método 2: centros instantáneos

Este método es **el más rápido a mano** cuando solo necesitas relaciones de
velocidad, y es la base conceptual de la ventaja mecánica.

### Definición

> El **centro instantáneo de rotación (CIR)** $I_{ij}$ de dos cuerpos $i$ y $j$ es
> el punto que, **en ese instante**, tiene la **misma velocidad** en ambos cuerpos.
> Equivalentemente: el punto donde la **velocidad relativa entre $i$ y $j$ es cero**.

**Interpretación clave:** en ese instante, el cuerpo $i$ está girando **puramente**
alrededor de $I_{ij}$ visto desde $j$.

> ⚠️ **"Instantáneo" es literal.** El CIR **se mueve** conforme el mecanismo gira. No
> es un pivote fijo. La curva que traza se llama *centrodo* o *polodo*.

### Cuántos hay

Para $n$ cuerpos (incluyendo el bastidor), el número de centros es el número de
parejas:

$$\boxed{\ C = \frac{n(n-1)}{2}\ }$$

| $n$ | $C$ |
|---|---|
| 4 | 6 |
| 6 | 15 |
| 8 | 28 |

Para un cuatro barras: $I_{12}, I_{13}, I_{14}, I_{23}, I_{24}, I_{34}$.

### Ubicación por inspección

Cuatro de los seis son inmediatos:

| Situación | Dónde está el CIR |
|---|---|
| Junta de **pasador** entre $i$ y $j$ | **En el pasador** |
| Junta **prismática** | **En el infinito**, perpendicular a la dirección de deslizamiento |
| Contacto **rodante puro** | En el **punto de contacto** |
| Contacto **rodante + deslizante** | Sobre la **normal común** al contacto (posición indeterminada por inspección) |

Para el cuatro barras:
$$I_{12} = O_2 \qquad I_{23} = A \qquad I_{34} = B \qquad I_{14} = O_4$$

Faltan $I_{13}$ e $I_{24}$ — esos requieren Kennedy.

### Teorema de Kennedy (Aronhold-Kennedy)

> **Tres cuerpos** en movimiento plano relativo tienen exactamente **tres centros
> instantáneos**, y esos tres son **colineales**.

**Demostración intuitiva:** supón que $I_{13}$ no estuviera en la línea
$I_{12}$–$I_{23}$. Visto desde 2, el punto $I_{13}$ del cuerpo 1 gira alrededor de
$I_{12}$, así que su velocidad es $\perp$ a $I_{12}I_{13}$. Visto desde 2, el mismo
punto del cuerpo 3 gira alrededor de $I_{23}$, así que su velocidad es $\perp$ a
$I_{23}I_{13}$. Para que ambas velocidades sean **iguales** (definición de CIR),
las dos perpendiculares deben coincidir → los tres puntos son colineales. ∎

### Encontrar $I_{13}$ e $I_{24}$

**Para $I_{24}$:** aplica Kennedy a dos ternas que lo contengan:
- Terna $\{1,2,4\}$: $I_{12}$, $I_{14}$, $I_{24}$ colineales → $I_{24}$ está en la
  línea $O_2O_4$ (**el bastidor**)
- Terna $\{2,3,4\}$: $I_{23}$, $I_{34}$, $I_{24}$ colineales → $I_{24}$ está en la
  línea $AB$ (**el acoplador prolongado**)

$$\boxed{I_{24} = (\text{línea } O_2O_4) \cap (\text{línea } AB)}$$

**Para $I_{13}$:**
- Terna $\{1,2,3\}$: línea $O_2A$ (**la manivela prolongada**)
- Terna $\{1,3,4\}$: línea $O_4B$ (**el balancín prolongado**)

$$\boxed{I_{13} = (\text{línea } O_2A) \cap (\text{línea } O_4B)}$$

```
                                    I₁₃  ← interseccion de manivela y balancin
                                   ╱ ┊
                              B  ╱   ┊
                              ●╱     ┊
                             ╱ ╲     ┊
                            ╱   ╲    ┊
                     O₄ ●──╱─────╲───┘
                          ╱       ● A
   I₂₄ ●━━━━━━━━━━━━━━━━━╱━━━━━━━━━┃━━━━━━━●━━━━━━━━━━━●
    ↑        (prolongacion de AB)  ┃      O₂          O₄
    interseccion con la linea del bastidor
```

### Cómo usarlos

**Velocidad de un punto:**

$$v_P = \omega_i \times (\text{distancia de } P \text{ a } I_{i1})$$

donde $I_{i1}$ es el CIR del eslabón $i$ con el bastidor. Se llama **centro
instantáneo absoluto**.

**Razón de velocidad angular** (el resultado estrella):

$$\boxed{\ \frac{\omega_4}{\omega_2} = \frac{\overline{I_{12}I_{24}}}{\overline{I_{14}I_{24}}}\ }$$

**Demostración:** el punto $I_{24}$ tiene la misma velocidad visto desde 2 y desde 4.
- Como punto del eslabón 2 (que gira alrededor de $I_{12}$):
  $v = \omega_2\cdot\overline{I_{12}I_{24}}$
- Como punto del eslabón 4 (que gira alrededor de $I_{14}$):
  $v = \omega_4\cdot\overline{I_{14}I_{24}}$

Igualando y despejando. ∎

**Signo:** si $I_{24}$ cae **entre** $I_{12}$ e $I_{14}$, los eslabones giran en
sentidos **opuestos**. Si cae **fuera** del segmento, giran en el **mismo** sentido.

---

## 4. Método 3: analítico

**Este es el método que vas a usar en el 90% de los casos**, y el único que sirve
para programar.

### La derivación

Partimos de la ecuación de lazo del [capítulo 02](02-posicion.md#1-la-ecuación-de-lazo):

$$a\,e^{j\theta_2} + b\,e^{j\theta_3} - c\,e^{j\theta_4} - d = 0$$

Derivamos respecto a $t$. Las **longitudes son constantes** (eslabones rígidos) y
$d$ también, así que solo sobreviven las derivadas de las exponenciales, usando
$\frac{d}{dt}e^{j\theta} = j\omega e^{j\theta}$
([cap. 00](00-prerrequisitos.md#7-derivadas-la-regla-de-la-cadena-es-todo)):

$$j\,a\,\omega_2\,e^{j\theta_2} + j\,b\,\omega_3\,e^{j\theta_3} - j\,c\,\omega_4\,e^{j\theta_4} = 0$$

Dividiendo entre $j$ (no cambia nada, es solo un factor):

$$a\,\omega_2\,e^{j\theta_2} + b\,\omega_3\,e^{j\theta_3} - c\,\omega_4\,e^{j\theta_4} = 0$$

> **Fíjate en la belleza de esto:** la ecuación de velocidad tiene **exactamente la
> misma forma** que la de posición, pero con $a \to a\omega_2$, etc. Y ahora **es
> lineal en las incógnitas** $\omega_3$ y $\omega_4$. Ese es todo el truco.

### Separando en componentes

Con $e^{j\theta} = \cos\theta + j\sin\theta$:

$$\begin{cases}
a\omega_2\cos\theta_2 + b\omega_3\cos\theta_3 - c\omega_4\cos\theta_4 = 0 & \text{(real)}\\[4pt]
a\omega_2\sin\theta_2 + b\omega_3\sin\theta_3 - c\omega_4\sin\theta_4 = 0 & \text{(imag)}
\end{cases}$$

### Forma matricial (recomendada)

Reacomodando con las incógnitas del lado izquierdo:

$$\boxed{\ \begin{bmatrix} -b\sin\theta_3 & \ \ c\sin\theta_4\\[4pt] \ \ b\cos\theta_3 & -c\cos\theta_4 \end{bmatrix}
\begin{Bmatrix}\omega_3\\[4pt]\omega_4\end{Bmatrix} =
\begin{Bmatrix} \ \ a\omega_2\sin\theta_2\\[4pt] -a\omega_2\cos\theta_2\end{Bmatrix}\ }$$

**El determinante:**

$$\Delta = (-b\sin\theta_3)(-c\cos\theta_4) - (c\sin\theta_4)(b\cos\theta_3) = bc\big(\sin\theta_3\cos\theta_4 - \cos\theta_3\sin\theta_4\big)$$

$$\boxed{\ \Delta = bc\,\sin(\theta_3 - \theta_4)\ }$$

> **Este determinante es un regalo conceptual.** $\Delta = 0$ cuando
> $\theta_3 = \theta_4$, es decir, cuando **acoplador y balancín son colineales**.
> Esa es exactamente una **posición de agarrotamiento** del lado de la salida. La
> singularidad matemática **es** la singularidad física.
>
> En Robótica esto se llama **singularidad del jacobiano**, y es la misma cuenta.

### Solución cerrada (Cramer)

$$\boxed{\ \omega_3 = \frac{a\,\omega_2}{b}\cdot\frac{\sin(\theta_4 - \theta_2)}{\sin(\theta_3 - \theta_4)}\ }$$

$$\boxed{\ \omega_4 = \frac{a\,\omega_2}{c}\cdot\frac{\sin(\theta_2 - \theta_3)}{\sin(\theta_4 - \theta_3)}\ }$$

**Derivación de $\omega_3$:** multiplica la ecuación imaginaria por $\cos\theta_4$,
la real por $\sin\theta_4$, y resta. El término de $\omega_4$ se cancela:
$$a\omega_2\sin(\theta_2-\theta_4) + b\omega_3\sin(\theta_3-\theta_4) = 0$$
Despejando y usando $\sin(-x) = -\sin x$ se obtiene la fórmula. ∎

### Velocidades lineales

Una vez que tienes $\omega_3$ y $\omega_4$:

$$\mathbf{v}_A = j\,a\,\omega_2\,e^{j\theta_2} = a\omega_2\big(-\sin\theta_2,\ \cos\theta_2\big)$$
$$\mathbf{v}_{B/A} = j\,b\,\omega_3\,e^{j\theta_3} = b\omega_3\big(-\sin\theta_3,\ \cos\theta_3\big)$$
$$\mathbf{v}_B = j\,c\,\omega_4\,e^{j\theta_4} = c\omega_4\big(-\sin\theta_4,\ \cos\theta_4\big)$$

Y para un punto $P$ del acoplador (a distancia $p$ de $A$, ángulo $\delta_3$):

$$\mathbf{v}_P = \mathbf{v}_A + j\,p\,\omega_3\,e^{j(\theta_3+\delta_3)}$$

---

## 5. Verificación cruzada: los tres métodos

Ejemplo maestro: $a=40$, $b=120$, $c=80$, $d=100$ mm, $\theta_2 = 60°$,
$\omega_2 = 10$ rad/s (CCW).

Del [capítulo 02](02-posicion.md): $\theta_3 = 18.376°$, $\theta_4 = 64.944°$,
$A = (20.000,\ 34.641)$, $B = (133.881,\ 72.471)$.

---

### Método 3 (analítico) — primero, porque es el más rápido

$$\theta_4 - \theta_2 = 64.944° - 60° = 4.944° \qquad \sin = 0.086207$$
$$\theta_3 - \theta_4 = 18.376° - 64.944° = -46.568° \qquad \sin = -0.726243$$
$$\theta_2 - \theta_3 = 60° - 18.376° = 41.624° \qquad \sin = 0.664243$$

$$\omega_3 = \frac{40(10)}{120}\cdot\frac{0.086207}{-0.726243} = 3.3333\times(-0.118703) = \boxed{-0.3956\ \text{rad/s}}$$

$$\omega_4 = \frac{40(10)}{80}\cdot\frac{0.664243}{0.726243} = 5\times 0.914630 = \boxed{+4.5735\ \text{rad/s}}$$

**Interpretación:** el acoplador gira lentamente en sentido **horario**
($\omega_3 < 0$); el balancín gira **antihorario** casi 4.6 veces más rápido que la
manivela.

**Verificación con la ecuación de lazo (componente imaginaria):**
$$40(10)\sin 60° + 120(-0.3956)\sin 18.376° - 80(4.5735)\sin 64.944°$$
$$= 346.410 - 14.968 - 331.442 = 0.000\ \checkmark$$

---

### Método 2 (centros instantáneos) — verificación independiente

**Ubicar $I_{24}$:** intersección de la línea $AB$ con el eje $x$ (línea del
bastidor).

Recta $AB$: pasa por $A=(20,\ 34.641)$ con dirección $B - A = (113.881,\ 37.830)$.
Parametrizando y buscando $y = 0$:
$$34.641 + t(37.830) = 0 \quad\Rightarrow\quad t = -0.915714$$
$$x = 20 + (-0.915714)(113.881) = 20 - 104.280 = -84.280$$

$$I_{24} = (-84.280,\ 0)$$

**Distancias:**
$$\overline{I_{12}I_{24}} = |{-84.280} - 0| = 84.280 \qquad \overline{I_{14}I_{24}} = |{-84.280} - 100| = 184.280$$

$$\frac{\omega_4}{\omega_2} = \frac{84.280}{184.280} = 0.457349$$

$$\omega_4 = 0.457349\times 10 = \boxed{4.5735\ \text{rad/s}}$$

$$\text{Analítico: } \frac{4.5735}{10} = 0.457349 \qquad\checkmark\ \textbf{Coinciden a 6 cifras}$$

**Signo:** $I_{24}$ cae **fuera** del segmento $O_2O_4$ (a la izquierda de $O_2$) →
los eslabones 2 y 4 giran en el **mismo** sentido → ambos CCW ✓ (consistente con
$\omega_4 > 0$).

---

### Método 1 (velocidad relativa) — verificación del cierre del polígono

$$\mathbf{v}_A = 40(10)\big(-\sin 60°,\ \cos 60°\big) = 400(-0.866025,\ 0.5) = (-346.410,\ 200.000)\ \text{mm/s}$$
$$|\mathbf{v}_A| = 400\ \text{mm/s} = a\omega_2\ \checkmark$$

$$\mathbf{v}_{B/A} = 120(-0.3956)\big(-\sin 18.376°,\ \cos 18.376°\big) = -47.472(-0.315266,\ 0.948999)$$
$$= (14.965,\ -45.061)\ \text{mm/s}$$

$$\mathbf{v}_B = 80(4.5735)\big(-\sin 64.944°,\ \cos 64.944°\big) = 365.880(-0.905933,\ 0.423400)$$
$$= (-331.446,\ 154.913)\ \text{mm/s}$$

**Cierre del polígono:**
$$\mathbf{v}_A + \mathbf{v}_{B/A} = (-346.410 + 14.965,\ \ 200.000 - 45.061) = (-331.445,\ 154.939)$$
$$\approx \mathbf{v}_B = (-331.446,\ 154.913)\ \checkmark$$

**Chequeos de perpendicularidad** (el mejor detector de errores):
- $\mathbf{v}_A\cdot\overrightarrow{O_2A} = (-346.410)(20) + (200)(34.641) = -6928.2 + 6928.2 = 0$ ✓
- $\mathbf{v}_B\cdot\overrightarrow{O_4B} = (-331.446)(33.881) + (154.913)(72.471) = -11229.7 + 11227.7 \approx 0$ ✓
- $\mathbf{v}_{B/A}\cdot\overrightarrow{AB} = (14.965)(113.881) + (-45.061)(37.830) = 1704.2 - 1704.7 \approx 0$ ✓

---

### Tabla resumen

| Método | $\omega_3$ [rad/s] | $\omega_4$ [rad/s] | Esfuerzo |
|---|---|---|---|
| Analítico | $-0.3956$ | $+4.5735$ | ★☆☆ |
| Centros instantáneos | (requiere $I_{13}$) | $+4.5735$ | ★★☆ |
| Velocidad relativa | $-0.3956$ | $+4.5735$ | ★★★ |

> **Este es el punto pedagógico del capítulo.** Tres razonamientos completamente
> distintos — álgebra compleja, geometría proyectiva, y descomposición vectorial —
> dan **el mismo número**. Cuando en el examen resuelvas por uno y verifiques por
> otro, sabrás con certeza que está bien.

---

## 6. Manivela-corredera

Derivando la ecuación de lazo del [capítulo 02 §6](02-posicion.md#6-manivela-corredera):

$$a\,e^{j\theta_2} + b\,e^{j\theta_3} - d - je = 0$$

Ahora **$d$ SÍ varía** (es la posición de la corredera), y $e$ es constante:

$$j\,a\,\omega_2\,e^{j\theta_2} + j\,b\,\omega_3\,e^{j\theta_3} - \dot{d} = 0$$

Componentes:
$$\begin{cases}
-a\omega_2\sin\theta_2 - b\omega_3\sin\theta_3 - \dot{d} = 0 & \text{(real)}\\
\ \ \ a\omega_2\cos\theta_2 + b\omega_3\cos\theta_3 = 0 & \text{(imag)}
\end{cases}$$

La ecuación imaginaria tiene **una sola incógnita**:

$$\boxed{\ \omega_3 = -\frac{a\,\omega_2\cos\theta_2}{b\,\cos\theta_3}\ }$$

Y la real da la velocidad de la corredera:

$$\boxed{\ \dot{d} = -a\omega_2\sin\theta_2 - b\omega_3\sin\theta_3\ }$$

### Ejemplo numérico

$a=50$, $b=150$ mm, $e=0$, $\theta_2 = 45°$, $\omega_2 = 100$ rad/s.
Del capítulo 02: $\theta_3 = -13.633°$.

$$\omega_3 = -\frac{50(100)\cos 45°}{150\cos(-13.633°)} = -\frac{3535.534}{145.774} = \boxed{-24.254\ \text{rad/s}}$$

$$\dot{d} = -50(100)\sin 45° - 150(-24.254)\sin(-13.633°)$$
$$= -3535.534 - 857.494 = \boxed{-4393.03\ \text{mm/s} = -4.393\ \text{m/s}}$$

**Interpretación:** $\dot{d} < 0$ → la corredera se acerca a $O_2$. Correcto: en
$\theta_2 = 45°$ girando CCW, el pistón va del punto muerto superior hacia el
inferior. ✓

**Casos particulares que debes reconocer:**
- $\theta_2 = 0°$ y $180°$ (puntos muertos, $e=0$): $\dot{d} = 0$. El pistón se
  detiene y cambia de sentido.
- $\theta_2 \approx 90°$: $\cos\theta_2 = 0 \Rightarrow \omega_3 = 0$. **La biela
  tiene velocidad angular cero** en ese instante (aunque no está quieta: se
  traslada).

---

## 7. Deslizamiento entre eslabones

**Cuándo aplica:** un punto se mueve **sobre** otro eslabón (correderas sobre
balancines, mecanismos de retorno rápido).

### La regla que no puedes violar

$$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}_{B/A}$$

**solo vale si $A$ y $B$ están en el MISMO cuerpo rígido.** Si hay deslizamiento
entre ellos, necesitas:

$$\boxed{\ \mathbf{v}_{P_3} = \mathbf{v}_{P_2} + \mathbf{v}_{P_3/P_2}\ }$$

donde:
- $P_2$ y $P_3$ son **puntos coincidentes** (misma ubicación en este instante) pero
  **de eslabones distintos**
- $\mathbf{v}_{P_3/P_2}$ es la **velocidad de deslizamiento**, y va
  **a lo largo de la trayectoria de deslizamiento** (no perpendicular)

```
        eslabon 4 (gira)
          ╱
        ╱  ▄▄▄  <- corredera (3)
      ╱    ███
    ╱   ▀▀▀▀▀
  ╱      ┊
        ┊ v_rel  <- A LO LARGO del eslabon 4
        ↘
```

### Procedimiento

1. Identifica el punto de coincidencia.
2. Etiqueta claramente **a qué eslabón pertenece cada versión** del punto
   ($P_2$, $P_3$, $P_4$...).
3. La componente **perpendicular** a la trayectoria de deslizamiento es igual en
   ambos (no se pueden separar).
4. La componente **paralela** difiere: esa diferencia es $v_{\text{rel}}$.

> **Esta distinción es la fuente #1 de errores en Coriolis** ([cap. 04](04-aceleracion.md#7-aceleración-de-coriolis)).
> Si etiquetas mal los puntos, el término de Coriolis queda mal y el resultado se va
> al doble o a cero.

---

## 8. Ventaja mecánica

### Definición

$$MA = \frac{F_{\text{salida}}}{F_{\text{entrada}}} \qquad\text{o}\qquad MA = \frac{T_{\text{salida}}}{T_{\text{entrada}}}$$

### Derivación desde la potencia

Si el mecanismo es **ideal** (sin fricción ni inercia), la potencia que entra sale:

$$P_{\text{ent}} = P_{\text{sal}} \quad\Longrightarrow\quad T_2\,\omega_2 = T_4\,\omega_4$$

$$\boxed{\ MA = \frac{T_4}{T_2} = \frac{\omega_2}{\omega_4}\ }$$

> **Idea central:** la ventaja mecánica es el **inverso** de la relación de
> velocidades. Lo que ganas en fuerza lo pierdes en velocidad. Es la misma ley de la
> palanca que viste en Estática, aplicada instante a instante.

### En términos de centros instantáneos

$$MA = \frac{\omega_2}{\omega_4} = \frac{\overline{I_{14}I_{24}}}{\overline{I_{12}I_{24}}}$$

### Ejemplo maestro

$$MA = \frac{\omega_2}{\omega_4} = \frac{10}{4.5735} = \boxed{2.187}$$

El mecanismo **multiplica el par por 2.19** en esta posición (y divide la velocidad
por lo mismo).

**Con centros instantáneos:** $\frac{184.280}{84.280} = 2.187$ ✓

### Comportamiento en las posiciones extremas

$$MA \to \infty \quad\text{cuando}\quad \omega_4 \to 0$$

Y $\omega_4 = 0$ ocurre cuando $\sin(\theta_2 - \theta_3) = 0$, es decir, cuando
**manivela y acoplador son colineales** → **posición de agarrotamiento de la
entrada**.

```
     Ventaja mecanica a lo largo del ciclo
     
     MA │        ╱╲                    ╱╲
        │       ╱  ╲                  ╱  ╲
        │      ╱    ╲                ╱    ╲     <- picos en los toggles
        │  ___╱      ╲______________╱      ╲___
        └────────────────────────────────────────→ θ₂
             24.1°                  231.3°
```

**Aplicaciones que explotan esto:**
- **Prensas de rodillera (toggle press):** operan justo en el toggle → fuerza enorme
  con motor pequeño
- **Pinzas de presión (Vise-Grip):** se bloquean pasando ligeramente el toggle
- **Pinzas de soldadura por puntos robóticas:** kN de fuerza de sujeción con un
  actuador neumático pequeño
- **Mecanismos de cierre de moldes de inyección**

> **Advertencia de Mecatrónica:** $MA \to \infty$ también significa que **desde el
> lado de la salida no puedes mover nada** (auto-bloqueo). Si tu sistema necesita
> retroalimentación de fuerza o *backdrivability* (robots colaborativos,
> hápticos), **evita operar cerca del toggle**.

### Relación con el ángulo de transmisión

$MA$ y $\mu$ miden cosas distintas pero relacionadas:
- $\mu$ (ángulo de transmisión) mide qué **fracción de la fuerza del acoplador es
  útil** → es sobre las **cargas en los pasadores** y la eficiencia
- $MA$ mide la **relación global de par** entrada/salida

Un mecanismo puede tener $MA$ alta y $\mu$ malo simultáneamente: transmite mucho par
pero con fuerzas internas enormes que desgastan los pasadores. **Un buen diseño
necesita ambas cosas bien.**

---

## 9. Código en Python

Extiende el código del [capítulo 02](02-posicion.md#9-código-en-python):

```python
import numpy as np

def cuatro_barras_vel(a, b, c, d, th2, w2, rama='abierta'):
    """
    Analisis de posicion + velocidad de un cuatro barras.
    Devuelve th3, th4, w3, w4.
    """
    th3, th4 = cuatro_barras(a, b, c, d, th2, rama)   # del capitulo 02

    # Metodo de Cramer sobre el sistema lineal
    den = np.sin(th3 - th4)
    w3 = (a*w2/b) * np.sin(th4 - th2) / den
    w4 = (a*w2/c) * np.sin(th2 - th3) / den
    return th3, th4, w3, w4


def cuatro_barras_vel_matricial(a, b, c, d, th2, w2, rama='abierta'):
    """Misma cosa, resolviendo el sistema [M]{w} = {rhs} explicitamente.
    Util porque [M] es LA MISMA matriz del analisis de aceleracion (cap. 04)."""
    th3, th4 = cuatro_barras(a, b, c, d, th2, rama)
    M = np.array([[-b*np.sin(th3),  c*np.sin(th4)],
                  [ b*np.cos(th3), -c*np.cos(th4)]])
    rhs = np.array([ a*w2*np.sin(th2),
                    -a*w2*np.cos(th2)])
    w3, w4 = np.linalg.solve(M, rhs)
    return th3, th4, w3, w4


def centro_instantaneo_24(a, b, c, d, th2, th3, th4):
    """I24 = interseccion de la recta AB con el eje x (linea del bastidor)."""
    Ax, Ay = a*np.cos(th2), a*np.sin(th2)
    Bx, By = d + c*np.cos(th4), c*np.sin(th4)
    t = -Ay / (By - Ay)
    return Ax + t*(Bx - Ax)


# --- Ejemplo maestro ---
a, b, c, d = 40., 120., 80., 100.
th2, w2 = np.radians(60.), 10.

th3, th4, w3, w4 = cuatro_barras_vel(a, b, c, d, th2, w2)
print(f"w3 = {w3:8.4f} rad/s      w4 = {w4:8.4f} rad/s")
# w3 =  -0.3956 rad/s      w4 =   4.5735 rad/s

# Verificacion independiente por centros instantaneos
I24 = centro_instantaneo_24(a, b, c, d, th2, th3, th4)
razon_IC = abs(I24 - 0.) / abs(I24 - d)
print(f"I24 = {I24:.4f} mm")
print(f"w4/w2 por CI = {razon_IC:.6f}   analitico = {w4/w2:.6f}")
# I24 = -84.2804 mm
# w4/w2 por CI = 0.457349   analitico = 0.457349     <-- IDENTICOS

print(f"Ventaja mecanica = {w2/w4:.4f}")   # 2.1865
```

**Gráfica recomendada:** barre $\theta_2$ de 0° a 360° y grafica $\omega_4$. Vas a
ver que **cruza por cero exactamente en los toggles** ($\theta_2 = 24.15°$ y
$231.32°$), que es donde el balancín invierte su sentido de giro. Es la
confirmación visual de todo el capítulo 01.

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | Aplicar $\mathbf{v}_B = \mathbf{v}_A + \omega\times\mathbf{r}$ entre eslabones distintos | Solo dentro del **mismo** cuerpo rígido |
| 2 | Olvidar el signo de $\omega_3$ | El signo sale de la fórmula; **no lo "corrijas" a mano** |
| 3 | Usar $\lvert \omega_3\rvert $ en el cap. 04 | Los signos se propagan; llévalos con todo y signo |
| 4 | Creer que el CIR es un pivote fijo | Es **instantáneo** — se mueve cada instante |
| 5 | Contar mal los CI: $C = n(n-1)/2$ incluye el bastidor | Para 4 barras son **6**, no 4 |
| 6 | Confundir $\mathbf{v}_{B/A}$ con $\mathbf{v}_B$ | $\mathbf{v}_{B/A}$ es solo la parte rotacional |
| 7 | Pensar que $\omega_2$ constante $\Rightarrow \omega_3$ constante | **Falso.** Por eso existe el cap. 04 |
| 8 | En manivela–corredera, olvidar que $\dot d$ es incógnita | La corredera se traslada, no rota |
| 9 | Dividir entre $\sin(\theta_3-\theta_4)$ sin verificar que no sea 0 | Si es 0, estás en un toggle: el problema es singular |

---

## Problemas

### P3.1
Para el ejemplo maestro en $\theta_2 = 120°$ (donde $\theta_3 = 21.964°$,
$\theta_4 = 96.250°$ del problema P2.1), calcula $\omega_3$ y $\omega_4$ con
$\omega_2 = 10$ rad/s.

<details><summary>Solución</summary>

$\theta_4 - \theta_2 = 96.250 - 120 = -23.750° \Rightarrow \sin = -0.402740$
$\theta_3 - \theta_4 = 21.964 - 96.250 = -74.286° \Rightarrow \sin = -0.962626$
$\theta_2 - \theta_3 = 120 - 21.964 = 98.036° \Rightarrow \sin = 0.990181$

$$\omega_3 = \frac{400}{120}\cdot\frac{-0.402740}{-0.962626} = 3.3333(0.418377) = \boxed{+1.3946\ \text{rad/s}}$$
$$\omega_4 = \frac{400}{80}\cdot\frac{0.990181}{0.962626} = 5(1.028624) = \boxed{+5.1431\ \text{rad/s}}$$

**Compara con $\theta_2 = 60°$:** ahí $\omega_3 = -0.396$ (CW) y aquí $\omega_3 =
+1.395$ (CCW). **El acoplador cambió de sentido de giro** entre las dos posiciones.
Eso implica que $\alpha_3 \ne 0$, aunque $\alpha_2 = 0$ — justo el tema del cap. 04.
</details>

### P3.2
En el ejemplo maestro, ¿en qué valores de $\theta_2$ se anula $\omega_4$, y qué
significa físicamente?

<details><summary>Solución</summary>

$\omega_4 = 0$ requiere $\sin(\theta_2 - \theta_3) = 0$, es decir
$\theta_3 = \theta_2$ o $\theta_3 = \theta_2 \pm 180°$: **manivela y acoplador
colineales** = posiciones de agarrotamiento.

Del [problema P1.4](01-fundamentos.md#problemas): $\theta_2 = 24.147°$ (extendido) y
$\theta_2 = 231.318°$ (plegado).

**Significado físico:** el balancín está en un extremo de su oscilación y **está
invirtiendo su sentido de giro**. Su velocidad angular pasa por cero al cambiar de
signo. En esas posiciones $MA \to \infty$.
</details>

### P3.3
Un cuatro barras tiene $I_{24}$ ubicado exactamente en el punto medio entre $I_{12}$
e $I_{14}$. Si $\omega_2 = 60$ rpm CCW, ¿cuánto vale $\omega_4$ y en qué sentido?

<details><summary>Solución</summary>

$\overline{I_{12}I_{24}} = \overline{I_{14}I_{24}}$ → la razón es 1:
$$\frac{\omega_4}{\omega_2} = 1 \Rightarrow |\omega_4| = 60\ \text{rpm}$$

**Sentido:** $I_{24}$ cae **entre** $I_{12}$ e $I_{14}$ → los eslabones giran en
**sentidos opuestos** → $\omega_4 = 60$ rpm **CW**.

(Piénsalo como dos ruedas de fricción en contacto: el punto común entre ellas
obliga a que giren opuesto.)
</details>

### P3.4
Para el manivela–corredera del §6 ($a=50$, $b=150$, $e=0$, $\omega_2=100$ rad/s),
encuentra el $\theta_2$ donde la velocidad del pistón es máxima.

<details><summary>Solución</summary>

$\dot d = -a\omega_2\sin\theta_2 - b\omega_3\sin\theta_3$. Con $e=0$ y usando
$b\sin\theta_3 = -a\sin\theta_2$ y $\omega_3 = -a\omega_2\cos\theta_2/(b\cos\theta_3)$:

$$\dot d = -a\omega_2\left(\sin\theta_2 + \frac{a\sin\theta_2\cos\theta_2}{b\cos\theta_3}\right)$$

Con la aproximación $\cos\theta_3 \approx 1$ (válida para $a/b = 1/3$):
$$\dot d \approx -a\omega_2\left(\sin\theta_2 + \frac{a}{2b}\sin 2\theta_2\right)$$

Derivando e igualando a cero: $\cos\theta_2 + \frac{a}{b}\cos 2\theta_2 = 0$.
Con $a/b = 1/3$: $\cos\theta_2 + \frac{1}{3}(2\cos^2\theta_2 - 1) = 0$
$$2\cos^2\theta_2 + 3\cos\theta_2 - 1 = 0 \Rightarrow \cos\theta_2 = \frac{-3+\sqrt{17}}{4} = 0.280776$$
$$\boxed{\theta_2 \approx 73.7°\ \text{(y su simétrico } 286.3°)}$$

Barriendo numéricamente la expresión **exacta** (sin la aproximación
$\cos\theta_3\approx 1$) se obtiene $\theta_2 = 73.175°$ con
$|\dot d|_{\max} = 5273.20$ mm/s. La aproximación erró solo $0.5°$ en el ángulo y
$0.3$ mm/s en la magnitud — excelente para $a/b = 1/3$.

**Nota que NO es en $\theta_2 = 90°$** — esa es la intuición equivocada más común
(en $\theta_2 = 90°$ da $|\dot d| = 5000$ mm/s, 5% menos). La asimetría la introduce
la biela finita: si $b \to \infty$ (yugo escocés), sí sería exactamente 90°.
</details>

### P3.5
Demuestra que en un mecanismo de paralelogramo ($a=c$, $b=d$) se cumple
$\omega_4 = \omega_2$ y $\omega_3 = 0$ para todo $\theta_2$.

<details><summary>Solución</summary>

Del [problema P2.4](02-posicion.md#problemas): $\theta_3 = 0$ y $\theta_4 = \theta_2$
siempre. Sustituyendo en las fórmulas:

$$\omega_3 = \frac{a\omega_2}{b}\cdot\frac{\sin(\theta_2 - \theta_2)}{\sin(0 - \theta_2)} = \frac{a\omega_2}{b}\cdot\frac{0}{-\sin\theta_2} = \boxed{0}$$

$$\omega_4 = \frac{a\omega_2}{c}\cdot\frac{\sin(\theta_2 - 0)}{\sin(\theta_2 - 0)} = \frac{a\omega_2}{c} = \frac{a\omega_2}{a} = \boxed{\omega_2}$$

(usando $c = a$). El acoplador **se traslada sin rotar** — se mantiene siempre
paralelo a sí mismo. Por eso se usa en plataformas que deben mantenerse
horizontales, brazos de lámpara y elevadores de tijera.

⚠️ Ojo: falla en $\theta_2 = 0°$ y $180°$ (los puntos de cambio), donde
$\sin\theta_2 = 0$ y la expresión de $\omega_3$ es $0/0$ — indeterminada. Ahí es
donde el mecanismo puede saltar al modo antiparalelogramo.
</details>

---

**Anterior:** [02 — Análisis de posición](02-posicion.md) · **Siguiente:** [04 — Análisis de aceleración](04-aceleracion.md)
