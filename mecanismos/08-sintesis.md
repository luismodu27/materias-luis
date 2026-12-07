# 08 — Síntesis de mecanismos

> **El problema inverso.** En los capítulos 02–05 te daban el mecanismo y calculabas
> el movimiento. **Aquí te dan el movimiento y tienes que inventar el mecanismo.**
>
> Es más difícil, porque el análisis tiene **una** respuesta y la síntesis tiene
> **infinitas** (o ninguna). Por eso la síntesis es diseño de verdad, no solo cálculo.

---

## Índice

1. [Los tipos de síntesis](#1-los-tipos-de-síntesis)
2. [Las tres tareas](#2-las-tres-tareas)
3. [Síntesis de dos posiciones](#3-síntesis-de-dos-posiciones)
4. [Síntesis de tres posiciones (guiado de cuerpo rígido)](#4-síntesis-de-tres-posiciones)
5. [Generación de función: Freudenstein](#5-generación-de-función-freudenstein)
6. [Espaciamiento de Chebyshev y error estructural](#6-espaciamiento-de-chebyshev)
7. [La ecuación de díada estándar](#7-la-ecuación-de-díada-estándar)
8. [Mecanismos de retorno rápido](#8-mecanismos-de-retorno-rápido)
9. [Mecanismos de línea recta](#9-mecanismos-de-línea-recta)
10. [Mecanismos de detenimiento (dwell)](#10-mecanismos-de-detenimiento)
11. [Código en Python](#11-código-en-python)
12. [Errores frecuentes](#errores-frecuentes)
13. [Problemas](#problemas)

---

## 1. Los tipos de síntesis

| Tipo | Pregunta que responde | Cómo se hace |
|---|---|---|
| **De tipo** | ¿Barras, levas, engranes, actuador lineal? | Juicio de ingeniería, catálogos, experiencia |
| **De número** | ¿Cuántos eslabones y juntas? | Kutzbach ([cap. 01](01-fundamentos.md#3-grados-de-libertad)), tablas de cadenas |
| **Dimensional** | ¿Qué longitudes exactas? | **Este capítulo** |

También se distingue:
- **Síntesis cualitativa:** generar alternativas sin números (lluvia de ideas
  estructurada, atlas de curvas de acoplador)
- **Síntesis cuantitativa:** calcular dimensiones exactas

> **En la práctica el flujo real es:** síntesis cuantitativa para 2–3 posiciones →
> analizar el resultado (Grashof, ángulo de transmisión, tamaño) → casi siempre no
> sirve por alguna razón → cambiar las elecciones libres → repetir. **La síntesis es
> iterativa por naturaleza.** No esperes que salga a la primera.

---

## 2. Las tres tareas

### 2.1 Generación de función

Correlacionar el **ángulo de entrada** con el **ángulo de salida**:
$\theta_4 = f(\theta_2)$.

**Ejemplo:** una computadora mecánica que calcule $\log x$; el varillaje de dirección
Ackermann; un mecanismo que abra una válvula proporcionalmente a una temperatura.

### 2.2 Generación de trayectoria

Hacer que **un punto** siga una **curva** especificada.

**Ejemplo:** el brazo de un mecanismo de pluma que debe seguir un contorno; una
máquina de coser; un mecanismo caminante.

### 2.3 Generación de movimiento (guiado de cuerpo rígido)

Hacer que **todo un cuerpo** pase por **posiciones Y orientaciones** especificadas.

**Ejemplo:** la cuchara de una excavadora (importa dónde está *y* cómo está
inclinada); un mecanismo de volteo de cajas; la puerta trasera de una camioneta.

```
   GENERACION DE           GENERACION DE           GENERACION DE
   FUNCION                 TRAYECTORIA             MOVIMIENTO
   
   θ₄ = f(θ₂)              P sigue la curva        el cuerpo pasa por
                                                   posicion Y orientacion
      ↻       ↻                 ╭──╮                    ╱      ─      ╲
     in      out             ●─╯    ╰─●              ╱                  ╲
                                                    ═                    ═
```

> **La distinción importa muchísimo.** Generación de trayectoria = solo la **posición**
> del punto. Generación de movimiento = posición **y** orientación del cuerpo. La
> segunda es más restrictiva y requiere más parámetros.

---

## 3. Síntesis de dos posiciones

Es el caso más simple y **siempre tiene solución**.

### Caso A: salida en balancín (*rocker output*)

**Dato:** el balancín debe oscilar un ángulo $\Delta\theta_4$, con la manivela dando
vuelta completa.

**Construcción gráfica:**

1. Dibuja el balancín $O_4B$ en sus dos posiciones extremas $B_1$ y $B_2$.
2. Traza la recta $B_1B_2$.
3. Elige **cualquier** punto $O_2$ sobre esa recta (o su prolongación). ← **elección
   libre**
4. Entonces:
   $$a = \frac{|O_2B_2| - |O_2B_1|}{2} \qquad b = \frac{|O_2B_2| + |O_2B_1|}{2}$$

**Por qué funciona:** en las posiciones extremas del balancín, manivela y acoplador
están **colineales** (posiciones de agarrotamiento,
[cap. 01 §8](01-fundamentos.md#8-ángulo-de-transmisión-y-toggle)):
$|O_2B_1| = b - a$ y $|O_2B_2| = b + a$. Sumando y restando salen las fórmulas. ∎

> **La elección de $O_2$ es libre → hay infinitas soluciones.** Elige la que dé mejor
> ángulo de transmisión. Ese es el criterio de diseño real.

### Caso B: salida en acoplador (dos posiciones de un cuerpo)

**Dato:** el cuerpo debe pasar por $C_1D_1$ y $C_2D_2$.

**Construcción:**
1. Traza la **mediatriz** (bisectriz perpendicular) de $C_1C_2$ → el pivote fijo del
   lado de $C$ está **en cualquier punto de ella**.
2. Traza la mediatriz de $D_1D_2$ → el pivote fijo del lado de $D$ está en ella.
3. Elige un punto en cada mediatriz. ← **dos elecciones libres**

**Por qué:** si $O_2$ debe estar a la misma distancia de $C_1$ y $C_2$ (porque
$O_2C$ es un eslabón rígido de longitud fija), entonces $O_2$ está en la mediatriz de
$C_1C_2$. Es la definición de mediatriz. ∎

```
              C₁ ●╲                ╱● C₂
                   ╲     ╱ ╲     ╱
                     ╲ ╱     ╲ ╱
              ┄┄┄┄┄┄┄┄┄╳┄┄┄┄┄┄╳┄┄┄┄┄┄┄  mediatriz de C₁C₂
                       ┊
                       ● O₂  (cualquier punto de la mediatriz)
```

---

## 4. Síntesis de tres posiciones

**Aquí está lo bonito:** con **tres** posiciones, los pivotes fijos quedan
**determinados unívocamente** — ya no hay elección libre para ellos.

### El método (guiado de cuerpo rígido)

Dadas tres posiciones del cuerpo, $C_1D_1$, $C_2D_2$, $C_3D_3$:

1. **Pivote de $C$:** trazar las mediatrices de $C_1C_2$ **y** de $C_2C_3$.
   Se cortan en un punto → ese es $O_2$.
   *(Equivalentemente: $O_2$ es el **circuncentro** del triángulo $C_1C_2C_3$.)*
2. **Pivote de $D$:** circuncentro de $D_1D_2D_3$ → $O_4$.
3. **Longitudes:**
   $$a = |O_2C_1|, \qquad c = |O_4D_1|, \qquad b = |C_1D_1|, \qquad d = |O_2O_4|$$

**Fórmula del circuncentro** (para hacerlo analíticamente):

$$u_x = \frac{(x_1^2+y_1^2)(y_2-y_3) + (x_2^2+y_2^2)(y_3-y_1) + (x_3^2+y_3^2)(y_1-y_2)}{2\left[x_1(y_2-y_3) + x_2(y_3-y_1) + x_3(y_1-y_2)\right]}$$

$$u_y = \frac{(x_1^2+y_1^2)(x_3-x_2) + (x_2^2+y_2^2)(x_1-x_3) + (x_3^2+y_3^2)(x_2-x_1)}{2\left[x_1(y_2-y_3) + x_2(y_3-y_1) + x_3(y_1-y_2)\right]}$$

---

### Ejemplo completo

> **Problema:** un cuerpo rígido lleva un segmento $CD$ de 40 mm. Debe pasar por:
>
> | Posición | $C$ | Orientación |
> |---|---|---|
> | 1 | $(0,\ 0)$ | $0°$ |
> | 2 | $(25,\ 20)$ | $30°$ |
> | 3 | $(55,\ 25)$ | $60°$ |
>
> Diseña el cuatro barras.

**Paso 1 — Calcular las posiciones de $D$** ($D = C + 40\,e^{j\theta}$):

| Pos | $C$ | $D$ | $\lvert CD\rvert $ |
|---|---|---|---|
| 1 | $(0.000,\ 0.000)$ | $(40.000,\ 0.000)$ | 40.000 ✓ |
| 2 | $(25.000,\ 20.000)$ | $(59.641,\ 40.000)$ | 40.000 ✓ |
| 3 | $(55.000,\ 25.000)$ | $(75.000,\ 59.641)$ | 40.000 ✓ |

**Paso 2 — Circuncentro de $C_1C_2C_3$:**

$$\boxed{O_2 = (49.8684,\ -36.7105)}$$

**Verificación** (todos los radios deben ser iguales):
$$|O_2C_1| = |O_2C_2| = |O_2C_3| = 61.9235\ \text{mm}\ \checkmark$$

**Paso 3 — Circuncentro de $D_1D_2D_3$:**

$$\boxed{O_4 = (199.3437,\ -53.4197)}$$

$$|O_4D_1| = |O_4D_2| = |O_4D_3| = 168.0598\ \text{mm}\ \checkmark$$

**Paso 4 — Dimensiones del mecanismo:**

$$a = 61.92\ \text{mm}\qquad b = 40.00\ \text{mm}\qquad c = 168.06\ \text{mm}\qquad d = |O_2O_4| = 150.41\ \text{mm}$$

**Paso 5 — Evaluación crítica del resultado (¡este paso no se salta!):**

**Grashof:** $S = 40$, $L = 168.06$, $P = 61.92$, $Q = 150.41$
$$S+L = 208.06 \qquad P+Q = 212.33 \qquad 208.06 < 212.33 \Rightarrow \textbf{Grashof} ✓$$

Y $S$ (el más corto) es el **acoplador** → **doble balancín**. Es decir: **ningún
eslabón unido a tierra da vuelta completa**. Se puede accionar, pero solo dentro de
un rango; no se le puede poner un motor de giro continuo directamente.

**Tamaño:** un mecanismo de 168 mm de eslabón para mover un cuerpo de 40 mm entre
posiciones separadas ~60 mm es **desproporcionado**. En un diseño real ajustarías las
posiciones especificadas o aceptarías una solución aproximada.

> **Esta es la lección del capítulo:** la síntesis de tres posiciones **siempre da
> una respuesta**, pero **no siempre da una respuesta útil**. El circuncentro puede
> caer lejísimos (si los tres puntos son casi colineales, cae en el infinito). Por
> eso el diseño real es iterativo: cambias ligeramente las posiciones, o eliges
> puntos distintos del cuerpo como $C$ y $D$, y vuelves a calcular.

### El truco de los "puntos de circuito"

$C$ y $D$ **no tienen que ser puntos físicos importantes** del cuerpo — pueden ser
**cualquier** par de puntos fijos a él (incluso fuera del material). Como cada
elección da un mecanismo distinto, **tienes infinitas soluciones y puedes elegir la
mejor**. Es la elección libre que salva el diseño cuando el circuncentro sale mal.

---

## 5. Generación de función: Freudenstein

### La ecuación

Del [capítulo 02 §4](02-posicion.md#4-método-analítico-b-freudenstein):

$$\boxed{\ K_1\cos\theta_4 - K_2\cos\theta_2 + K_3 = \cos(\theta_2 - \theta_4)\ }$$

$$K_1 = \frac{d}{a}, \qquad K_2 = \frac{d}{c}, \qquad K_3 = \frac{a^2 - b^2 + c^2 + d^2}{2ac}$$

### Por qué es la ecuación de la síntesis

> **Es LINEAL en $K_1$, $K_2$, $K_3$.**

Si te dan **tres** pares $(\theta_{2i}, \theta_{4i})$, obtienes un sistema
lineal $3\times3$:

$$\begin{bmatrix}
\cos\theta_{41} & -\cos\theta_{21} & 1\\
\cos\theta_{42} & -\cos\theta_{22} & 1\\
\cos\theta_{43} & -\cos\theta_{23} & 1
\end{bmatrix}
\begin{Bmatrix}K_1\\K_2\\K_3\end{Bmatrix} =
\begin{Bmatrix}\cos(\theta_{21}-\theta_{41})\\ \cos(\theta_{22}-\theta_{42})\\ \cos(\theta_{23}-\theta_{43})\end{Bmatrix}$$

Y de ahí:
$$a = \frac{d}{K_1}, \qquad c = \frac{d}{K_2}, \qquad b = \sqrt{a^2 + c^2 + d^2 - 2ac\,K_3}$$

**$d$ es libre** (solo fija la escala) → toma $d = 1$ y escala al final.

### Procedimiento completo

1. Define los rangos: $x \in [x_0, x_f]$, $\theta_2 \in [\theta_{2,0}, \theta_{2,f}]$,
   $y \in [y_0, y_f]$, $\theta_4 \in [\theta_{4,0}, \theta_{4,f}]$.
2. Elige **3 puntos de precisión** (usa Chebyshev, §6).
3. Mapea linealmente:
   $$\theta_{2i} = \theta_{2,0} + (\theta_{2,f}-\theta_{2,0})\frac{x_i - x_0}{x_f - x_0}$$
   $$\theta_{4i} = \theta_{4,0} + (\theta_{4,f}-\theta_{4,0})\frac{y_i - y_0}{y_f - y_0}$$
4. Resuelve el $3\times3$ para $K_1, K_2, K_3$.
5. Calcula $a$, $b$, $c$ con $d=1$; escala.
6. **Verifica:** Grashof, ángulo de transmisión, longitudes positivas, y el **error
   estructural** en todo el rango.

> **⚠️ Si $a$ o $c$ salen negativas**, la solución es matemáticamente válida pero
> significa que el eslabón apunta 180° al revés de lo supuesto. Usa $|a|$ y corrige
> el ángulo, **o mejor: cambia los rangos angulares y vuelve a sintetizar.**

---

### Ejemplo completo: generador de logaritmos

> **Problema:** diseñar un cuatro barras que genere $y = \log_{10}x$ para
> $1 \le x \le 10$, usando 3 puntos de precisión.

**Paso 1 — Rangos.** Tras iterar sobre varias opciones (ver la advertencia de arriba),
los rangos que dan longitudes positivas, Grashof y bajo error son:

$$\theta_2:\ 175° \to 295° \quad (120° \text{ de manivela})$$
$$\theta_4:\ 155° \to 185° \quad (30° \text{ de balancín})$$

**Paso 2 — Puntos de precisión de Chebyshev** (§6) sobre $[1, 10]$:

| $j$ | $x_j$ | $y_j = \log_{10}x_j$ | $\theta_{2j}$ | $\theta_{4j}$ |
|---|---|---|---|---|
| 1 | 1.60289 | 0.20490 | 183.039° | 161.147° |
| 2 | 5.50000 | 0.74036 | 235.000° | 177.211° |
| 3 | 9.39711 | 0.97299 | 286.961° | 184.190° |

**Paso 3 — Resolver el $3\times3$:**

$$K_1 = 0.459770, \qquad K_2 = 0.872278, \qquad K_3 = 0.491944$$

**Paso 4 — Dimensiones** (con $d = 1$, luego escalado ×100 mm):

$$a = \frac{1}{0.459770} = 2.17500 \quad\to\quad \boxed{217.50\ \text{mm}}$$
$$c = \frac{1}{0.872278} = 1.14642 \quad\to\quad \boxed{114.64\ \text{mm}}$$
$$b = \sqrt{2.175^2 + 1.14642^2 + 1 - 2(2.175)(1.14642)(0.491944)} = 2.14281 \quad\to\quad \boxed{214.28\ \text{mm}}$$
$$d = 1 \quad\to\quad \boxed{100.00\ \text{mm}}$$

**Paso 5 — Verificación de Grashof:**
$$S = 100,\ L = 217.5,\ P = 114.64,\ Q = 214.28$$
$$S+L = 317.50 < P+Q = 328.92 \Rightarrow \textbf{Grashof} ✓$$

**Paso 6 — Error estructural.** Barriendo todo el rango:

| $x$ | $\theta_2$ | $\theta_4$ | $y$ generado | $y$ real | Error |
|---|---|---|---|---|---|
| 1.000 | 175.000° | 155.488° | 0.01626 | 0.00000 | $+0.0163$ |
| **1.603** | 183.039° | 161.147° | 0.20490 | 0.20490 | **$0.00000$** ← precisión |
| 2.000 | 188.333° | 164.202° | 0.30673 | 0.30103 | $+0.0057$ |
| 3.000 | 201.667° | 169.876° | 0.49588 | 0.47712 | $+0.0188$ |
| 5.000 | 228.333° | 176.147° | 0.70491 | 0.69897 | $+0.0059$ |
| **5.500** | 235.000° | 177.211° | 0.74036 | 0.74036 | **$0.00000$** ← precisión |
| 7.000 | 255.000° | 179.948° | 0.83159 | 0.84510 | $-0.0135$ |
| 8.000 | 268.333° | 181.643° | 0.88810 | 0.90309 | $-0.0150$ |
| **9.397** | 286.961° | 184.190° | 0.97299 | 0.97299 | **$0.00000$** ← precisión |
| 10.000 | 295.000° | 185.465° | 1.01551 | 1.00000 | $+0.0155$ |

$$\text{Error estructural máximo} = 0.0195 = \boxed{1.95\%\ \text{del rango de } y}$$

**Observa dos cosas importantes:**
1. En los **tres puntos de precisión** el error es **exactamente cero** ✓ — eso
   confirma que la síntesis está bien resuelta.
2. Entre ellos el error **oscila cambiando de signo** — típico de la aproximación de
   Chebyshev. Los picos de error son de magnitud parecida, que es justo lo que el
   espaciamiento de Chebyshev busca.

---

## 6. Espaciamiento de Chebyshev

### El problema

Si eliges los puntos de precisión **uniformemente espaciados**, el error se concentra
en los **extremos** del rango (fenómeno de Runge — lo viste en Métodos numéricos con
la interpolación polinomial).

### La solución

$$\boxed{\ x_j = \frac{x_0 + x_f}{2} - \frac{x_f - x_0}{2}\cos\left(\frac{(2j-1)\pi}{2n}\right), \qquad j = 1,\dots,n\ }$$

Los puntos quedan **más juntos cerca de los extremos** y más separados en el centro,
**equilibrando el error**.

```
   UNIFORME:      ●────●────●          error grande en los extremos
                  │         │
   CHEBYSHEV:   ●───●────────●   ●      error repartido
```

### Construcción gráfica

Traza un semicírculo de diámetro $(x_f - x_0)$. Divide el semicírculo en $2n$
sectores iguales. **Proyecta verticalmente** los puntos medios de los sectores sobre
el diámetro → esos son los puntos de Chebyshev.

### Ejemplo ($n=3$, rango $[1, 10]$)

$$x_j = 5.5 - 4.5\cos\left(\frac{(2j-1)\pi}{6}\right)$$

| $j$ | $\cos(\cdot)$ | $x_j$ |
|---|---|---|
| 1 | $\cos 30° = 0.86603$ | $5.5 - 3.897 = 1.60289$ |
| 2 | $\cos 90° = 0$ | $5.5 - 0 = 5.50000$ |
| 3 | $\cos 150° = -0.86603$ | $5.5 + 3.897 = 9.39711$ |

### Error estructural

$$\varepsilon = y_{\text{generado}} - y_{\text{deseado}}$$

- Es **cero exactamente en los puntos de precisión**
- Oscila entre ellos, cambiando de signo
- Con Chebyshev, los picos tienen magnitud aproximadamente igual

**Más puntos de precisión = menos error, pero más ecuaciones.** Con la díada estándar
(§7) se pueden manejar hasta **5 posiciones** analíticamente; más allá se usa
optimización numérica.

---

## 7. La ecuación de díada estándar

Es la herramienta general y potente de síntesis analítica. Se debe a Erdman y Sandor.

### La idea

Un cuatro barras son **dos díadas** (cadenas de dos eslabones) unidas por el
acoplador:

```
        díada izquierda        díada derecha
        W₂ + Z₂                W₄ + Z₄
        
             ●───────────●───────────●
            ╱       (acoplador)       ╲
        W₂ ╱                           ╲ W₄
          ●                             ●
         O₂                            O₄
```

Cada díada tiene un vector $\mathbf W$ (el eslabón que va a tierra) y un vector
$\mathbf Z$ (del pasador móvil al punto de interés del acoplador).

### La ecuación

Para que el cuerpo pase de la posición 1 a la posición $j$:

$$\boxed{\ \mathbf W\left(e^{j\beta_j} - 1\right) + \mathbf Z\left(e^{j\alpha_j} - 1\right) = \boldsymbol\delta_j\ }$$

| Símbolo | Significado |
|---|---|
| $\mathbf W$ | Vector del eslabón a tierra (**incógnita compleja** = 2 escalares) |
| $\mathbf Z$ | Vector del acoplador (**incógnita compleja** = 2 escalares) |
| $\beta_j$ | Rotación del eslabón $\mathbf W$ de la pos. 1 a la $j$ |
| $\alpha_j$ | Rotación del **acoplador** de la pos. 1 a la $j$ (**dato** en generación de movimiento) |
| $\boldsymbol\delta_j$ | Desplazamiento del punto de interés (**dato**) |

### El conteo de incógnitas — el corazón del método

Para **tres posiciones** ($j = 2, 3$): dos ecuaciones complejas = **4 ecuaciones
escalares**.

**Incógnitas:** $W_x, W_y, Z_x, Z_y, \beta_2, \beta_3$ = **6**.

$$6 - 4 = \boxed{2\ \text{elecciones libres}}$$

**Se eligen típicamente $\beta_2$ y $\beta_3$** (las rotaciones del eslabón de
entrada). Con esas dos fijadas, el sistema queda **lineal en $\mathbf W$ y
$\mathbf Z$** y se resuelve directo.

> **Esas dos elecciones libres son exactamente la libertad de diseño.** Barriendo
> $\beta_2$ y $\beta_3$ obtienes **una familia de mecanismos**, y eliges el que dé
> mejor Grashof y mejor ángulo de transmisión. Así es como se hace en el software
> profesional (LINCAGES, SyMech).

### Tabla de conteo para $n$ posiciones

| Posiciones | Ec. escalares | Incógnitas | Elecciones libres |
|---|---|---|---|
| 2 | 2 | 5 ($W_x,W_y,Z_x,Z_y,\beta_2$) | **3** |
| 3 | 4 | 6 | **2** |
| 4 | 6 | 7 | **1** |
| 5 | 8 | 8 | **0** (solución discreta, no lineal) |

> **Por qué 5 es el límite:** con 5 posiciones el sistema queda determinado pero
> **no lineal**, y tiene un número finito de soluciones (a veces ninguna real). Más
> de 5 posiciones **no tiene solución exacta en general** — hay que optimizar.

---

## 8. Mecanismos de retorno rápido

### El concepto

En muchos procesos, la carrera de **trabajo** debe ser lenta (para cortar, formar,
empujar con fuerza) y la de **retorno** rápida (no hace trabajo, es tiempo perdido).

### Relación de tiempos

$$\boxed{\ Q = \frac{\text{tiempo de avance}}{\text{tiempo de retorno}} = \frac{180° + \alpha}{180° - \alpha}\ }$$

donde $\alpha$ es el **ángulo de desbalance**: el ángulo que le sobra o le falta a la
manivela entre las dos posiciones extremas respecto a los 180° del caso simétrico.

**Despejando para el diseño:**

$$\boxed{\ \alpha = 180°\,\frac{Q-1}{Q+1}\ }$$

| $Q$ deseado | $\alpha$ requerido |
|---|---|
| 1.00 (simétrico) | 0° |
| 1.25 | 20.0° |
| 1.50 | 36.0° |
| 2.00 | 60.0° |
| 3.00 | 90.0° |

### Cómo obtenerlo

**Opción 1 — Manivela–corredera con offset.** El offset $e$ rompe la simetría.
Cuanto mayor $e$, mayor $\alpha$. Límite práctico: $Q \approx 1.3$.

**Opción 2 — Cuatro barras de retorno rápido.** Se sintetiza con el método de dos
posiciones (§3, caso A) imponiendo el ángulo $\alpha$ entre las dos posiciones de
agarrotamiento. Alcanza $Q \approx 1.5$.

**Opción 3 — Mecanismo de cepilladora / Whitworth (6 barras).** El que analizamos
con Coriolis en el [capítulo 04 §8](04-aceleracion.md#8-ejemplo-completo-con-coriolis).
Alcanza $Q > 2$ fácilmente.

**Recordatorio del cap. 04:** para el mecanismo de retorno rápido con $a = 40$ mm y
$L = 100$ mm, obtuvimos:

$$\alpha = 2\arcsin\!\left(\frac{a}{L}\right) = 47.16° \qquad Q = \frac{227.16}{132.84} = 1.710$$

> **Fórmula de diseño para el Whitworth:** dado el $Q$ deseado,
> $$\frac{a}{L} = \sin\left(\frac{\alpha}{2}\right) = \sin\left(90°\frac{Q-1}{Q+1}\right)$$
> Para $Q = 2$: $a/L = \sin 30° = 0.5$. Para $Q = 3$: $a/L = \sin 45° = 0.707$.

---

## 9. Mecanismos de línea recta

### Por qué existen

Antes del maquinado de precisión (siglo XIX), **hacer una guía deslizante recta y
precisa era carísimo**. Watt necesitaba guiar el pistón de su máquina de vapor y no
podía maquinar un cilindro largo con precisión. Su solución: usar un cuatro barras
cuyo punto de acoplador trazara una recta aproximada.

> **Y siguen siendo relevantes hoy** — no por el maquinado, sino porque **un
> mecanismo de solo pasadores no tiene guías que se contaminen ni se desgasten**. En
> equipo de alimentos, médico, aeroespacial o de sala limpia, eso vale oro.

### Los clásicos

| Mecanismo | Tipo | Proporciones | Característica |
|---|---|---|---|
| **Watt** (1784) | Aproximado | $a = c$, punto medio del acoplador | Traza un "8" alargado; el centro es casi recto |
| **Roberts** | Aproximado | Acoplador isósceles, $b$ = mitad de $d$ | Recta larga y buena |
| **Chebyshev** | Aproximado | $a=c=2.5$, $b=1$, $d=2$ | Muy usado |
| **Hoeken** | Aproximado | $a=1$, $b=c=2.5$, $d=2$ | **Recta + velocidad casi constante** |
| **Peaucellier** (1864) | **EXACTO** | 8 eslabones, con rombo | Recta matemáticamente exacta |
| **Scott-Russell** | **EXACTO** | Con corredera | Exacto pero necesita guía |

### Peaucellier: la solución exacta

El primer mecanismo de **línea recta exacta** de la historia (1864), basado en la
**inversión geométrica**: el producto de las distancias $\overline{OP}\cdot\overline{OQ}$
es constante. Si $Q$ recorre un círculo que pasa por $O$, entonces $P$ recorre una
**recta perfecta**.

Fue un resultado matemático celebrado en su época — el problema de "dibujar una línea
recta con eslabones" había estado abierto ~80 años.

### Hoeken: el más útil hoy

$$a : b : c : d = 1 : 2.5 : 2.5 : 2$$

con el punto de acoplador a $2.5$ del pasador móvil, alineado con $AB$ extendido.

**Ventaja doble:** durante el tramo recto, el punto se mueve a **velocidad casi
constante**. Eso lo hace ideal para bandas transportadoras intermitentes, mecanismos
de alimentación de material y **mecanismos caminantes** (patas de robot).

---

## 10. Mecanismos de detenimiento

**Detenimiento (*dwell*):** la salida **se queda quieta** mientras la entrada sigue
girando.

### ¿Por qué no usar simplemente una leva?

Puedes. Pero una leva tiene contacto de par superior (alto esfuerzo, desgaste,
lubricación crítica). Un mecanismo de barras con detenimiento usa **solo pasadores**
→ mucho más duradero para cargas altas.

### Método: aprovechar el arco de una curva de acoplador

**Idea:** muchas curvas de acoplador tienen un tramo que es **casi un arco de
círculo**. Si le agregas una **díada** cuya longitud sea igual al radio de ese arco,
y anclas su otro extremo en el centro del arco, entonces **mientras el punto recorre
el arco, la díada no se mueve** → detenimiento.

```
     curva de acoplador con un tramo de arco circular
     
              ╭──────╮  ← este tramo es casi un arco de radio R
             ╱        ╲
            │    ●─────┼──── diada de longitud R
             ╲   ↑      ╱     (anclada en el centro del arco)
              ╰──┼─────╯
                 centro del arco
```

- **Detenimiento simple** (un dwell por ciclo): cuatro barras + díada = **6 barras**
- **Detenimiento doble** (dos dwells): se usa una curva de acoplador con **dos** tramos
  de arco

Los mecanismos resultantes son de tipo **Watt** o **Stephenson**
([cap. 01 §7](01-fundamentos.md#7-cadenas-de-seis-barras)).

### Alternativa: mecanismo de Ginebra (*Geneva*)

Movimiento **intermitente indexado**: la salida gira un paso exacto y se detiene.
Se usa en indexadores de máquinas, proyectores de cine (¡el avance del fotograma!) y
carruseles de ensamble.

$$\text{Ángulo por paso} = \frac{360°}{n}, \qquad n = \text{número de ranuras}$$

⚠️ Tiene **aceleración discontinua** en la entrada y salida del perno → golpeteo.
Es su limitación de velocidad.

---

## 11. Código en Python

```python
import numpy as np

# ---------- Sintesis de 3 posiciones (guiado de cuerpo rigido) ----------
def circuncentro(P1, P2, P3):
    (x1,y1), (x2,y2), (x3,y3) = P1, P2, P3
    D = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
    if abs(D) < 1e-12:
        raise ValueError("puntos colineales: el pivote esta en el infinito")
    s1, s2, s3 = x1**2+y1**2, x2**2+y2**2, x3**2+y3**2
    ux = (s1*(y2-y3) + s2*(y3-y1) + s3*(y1-y2)) / D
    uy = (s1*(x3-x2) + s2*(x1-x3) + s3*(x2-x1)) / D
    return np.array([ux, uy])


def sintesis_3_posiciones(posiciones, L):
    """
    posiciones: lista de 3 tuplas ((Cx, Cy), angulo_en_grados)
    L: longitud del segmento CD del cuerpo
    """
    C = [np.array(p) for p, _ in posiciones]
    D = [c + L*np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
         for c, (_, t) in zip(C, posiciones)]

    O2, O4 = circuncentro(*C), circuncentro(*D)
    a = np.linalg.norm(C[0] - O2)
    c = np.linalg.norm(D[0] - O4)
    d = np.linalg.norm(O4 - O2)

    # verificacion: los tres radios deben coincidir
    rC = [np.linalg.norm(ci - O2) for ci in C]
    rD = [np.linalg.norm(di - O4) for di in D]
    assert np.allclose(rC, rC[0]) and np.allclose(rD, rD[0])

    S, LL, P, Q = sorted([a, L, c, d])
    return dict(O2=O2, O4=O4, a=a, b=L, c=c, d=d,
                grashof=(S + Q <= LL + P), radios_C=rC, radios_D=rD)


# ---------- Sintesis de generacion de funcion (Freudenstein) ----------
def chebyshev(x0, xf, n):
    j = np.arange(1, n+1)
    return (x0+xf)/2 - (xf-x0)/2 * np.cos((2*j-1)*np.pi/(2*n))


def sintesis_funcion(f, x0, xf, th2_0, th2_f, th4_0, th4_f, d=1.0):
    """Sintesis de 3 puntos de precision para theta4 = g(theta2) ~ y = f(x)."""
    x = chebyshev(x0, xf, 3)
    y = f(x)
    y0, yf = f(np.array([x0, xf]))

    th2 = np.radians(th2_0 + (th2_f-th2_0)*(x-x0)/(xf-x0))
    th4 = np.radians(th4_0 + (th4_f-th4_0)*(y-y0)/(yf-y0))

    A = np.column_stack([np.cos(th4), -np.cos(th2), np.ones(3)])
    rhs = np.cos(th2 - th4)
    K1, K2, K3 = np.linalg.solve(A, rhs)

    a, c = d/K1, d/K2
    b = np.sqrt(a**2 + c**2 + d**2 - 2*a*c*K3)
    return dict(a=a, b=b, c=c, d=d, K=(K1, K2, K3),
                x_prec=x, th2_prec=np.degrees(th2), th4_prec=np.degrees(th4))


def error_estructural(dis, f, x0, xf, th2_0, th2_f, th4_0, th4_f, n=301):
    a, b, c, d = dis['a'], dis['b'], dis['c'], dis['d']
    y0, yf = f(np.array([x0, xf]))
    x = np.linspace(x0, xf, n)
    th2 = np.radians(th2_0 + (th2_f-th2_0)*(x-x0)/(xf-x0))
    th3, th4 = cuatro_barras(a, b, c, d, th2)         # del capitulo 02
    y_gen = y0 + (yf-y0)*(np.degrees(th4) % 360 - th4_0)/(th4_f - th4_0)
    return x, y_gen - f(x)


# ===== Ejemplo 1: guiado de cuerpo rigido =====
r = sintesis_3_posiciones([((0,0), 0), ((25,20), 30), ((55,25), 60)], L=40.)
print(f"O2 = ({r['O2'][0]:.4f}, {r['O2'][1]:.4f})")   # (49.8684, -36.7105)
print(f"O4 = ({r['O4'][0]:.4f}, {r['O4'][1]:.4f})")   # (199.3437, -53.4197)
print(f"a={r['a']:.2f}  b={r['b']:.2f}  c={r['c']:.2f}  d={r['d']:.2f}")
print(f"Grashof: {r['grashof']}")
# a=61.92  b=40.00  c=168.06  d=150.41    Grashof: True

# ===== Ejemplo 2: generador de logaritmos =====
dis = sintesis_funcion(np.log10, 1., 10., 175., 295., 155., 185.)
print(f"\na={dis['a']:.5f}  b={dis['b']:.5f}  c={dis['c']:.5f}  d={dis['d']:.5f}")
print(f"K = {[f'{k:.6f}' for k in dis['K']]}")
# a=2.17500  b=2.14281  c=1.14642  d=1.00000
# K = ['0.459770', '0.872278', '0.491944']


# ===== Barrido de diseno: buscar los mejores rangos angulares =====
def buscar_rangos(f, x0, xf, lim=(0.3, 2.5)):
    mejor = None
    for t20 in range(0, 360, 5):
        for s2 in range(30, 131, 10):
            for t40 in range(0, 360, 5):
                for s4 in range(30, 131, 10):
                    try:
                        D = sintesis_funcion(f, x0, xf, t20, t20+s2, t40, t40+s4)
                    except np.linalg.LinAlgError:
                        continue
                    if not all(lim[0] <= v <= lim[1] for v in (D['a'], D['b'], D['c'])):
                        continue
                    try:
                        _, e = error_estructural(D, f, x0, xf, t20, t20+s2, t40, t40+s4)
                    except Exception:
                        continue
                    emax = np.nanmax(np.abs(e))
                    if mejor is None or emax < mejor[0]:
                        mejor = (emax, t20, t20+s2, t40, t40+s4, D)
    return mejor
# Resultado: theta2 175->295, theta4 155->185, error max = 1.95%
```

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | No verificar Grashof después de sintetizar | La síntesis **no** garantiza que gire |
| 2 | No verificar el ángulo de transmisión | Puede salir un mecanismo que se atasca |
| 3 | Usar espaciamiento uniforme en vez de Chebyshev | El error se dispara en los extremos |
| 4 | Creer que 3 posiciones da solución única | El par $(C, D)$ elegido cambia todo |
| 5 | Rechazar longitudes negativas como "error" | Significan un eslabón invertido 180° |
| 6 | Olvidar que $d$ es libre en Freudenstein | Toma $d=1$ y escala al final |
| 7 | Sintetizar 6 posiciones esperando exactitud | Máximo 5; más allá es optimización |
| 8 | No barrer las elecciones libres | Ahí está todo el diseño real |
| 9 | Confundir generación de trayectoria con de movimiento | La segunda incluye orientación |
| 10 | Puntos casi colineales en 3 posiciones | El circuncentro se va al infinito |

---

## Problemas

### P8.1
Diseña un cuatro barras cuyo balancín de 100 mm oscile 60°, colocando $O_2$ de modo
que $|O_2B_1| = 120$ mm.

<details><summary>Solución</summary>

Con el balancín en sus extremos, la cuerda $B_1B_2$ mide:
$$|B_1B_2| = 2(100)\sin(30°) = 100\ \text{mm}$$

$O_2$ está sobre la recta $B_1B_2$ con $|O_2B_1| = 120$. Si está del lado de $B_1$
(fuera del segmento):
$$|O_2B_2| = 120 + 100 = 220\ \text{mm}$$

$$a = \frac{220 - 120}{2} = \boxed{50\ \text{mm}} \qquad b = \frac{220 + 120}{2} = \boxed{170\ \text{mm}}$$

**Verificación de toggles:** $b - a = 120 = |O_2B_1|$ ✓ y $b + a = 220 = |O_2B_2|$ ✓

**Verificación de Grashof:** falta $d = |O_2O_4|$, que depende de la geometría exacta.
Si $B_1B_2$ es perpendicular a la bisectriz: $d = \sqrt{(100\cos30°)^2 + (120+50)^2}$…
En un problema real lo calcularías del dibujo. **Lo importante:** $S = 50$ (la
manivela). Para que sea Grashof necesitas $50 + L \le P + Q$.
</details>

### P8.2
Calcula los 4 puntos de precisión de Chebyshev para el rango $x \in [2, 8]$.

<details><summary>Solución</summary>

$$x_j = \frac{2+8}{2} - \frac{8-2}{2}\cos\left(\frac{(2j-1)\pi}{8}\right) = 5 - 3\cos\left(\frac{(2j-1)\cdot180°}{8}\right)$$

| $j$ | ángulo | $\cos$ | $x_j$ |
|---|---|---|---|
| 1 | 22.5° | 0.92388 | $5 - 2.7716 = \boxed{2.2284}$ |
| 2 | 67.5° | 0.38268 | $5 - 1.1480 = \boxed{3.8520}$ |
| 3 | 112.5° | $-0.38268$ | $5 + 1.1480 = \boxed{6.1480}$ |
| 4 | 157.5° | $-0.92388$ | $5 + 2.7716 = \boxed{7.7716}$ |

Nota la **simetría** respecto al centro (5) y que los puntos están **más juntos cerca
de los extremos** (separación 1.62 en los bordes vs 2.30 en el centro). Eso es
exactamente lo que compensa el fenómeno de Runge.
</details>

### P8.3
Un mecanismo de cepilladora debe tener $Q = 1.75$. Calcula el ángulo de desbalance y
la relación $a/L$ del mecanismo de Whitworth.

<details><summary>Solución</summary>

$$\alpha = 180°\frac{1.75-1}{1.75+1} = 180°\frac{0.75}{2.75} = \boxed{49.09°}$$

$$\frac{a}{L} = \sin\left(\frac{\alpha}{2}\right) = \sin(24.545°) = \boxed{0.41542}$$

Con $L = 200$ mm: $a = 83.08$ mm.

**Verificación:** $\alpha = 2\arcsin(0.41542) = 49.09°$ ✓
$$Q = \frac{180 + 49.09}{180 - 49.09} = \frac{229.09}{130.91} = 1.750\ \checkmark$$

**Contexto:** la herramienta corta durante 229.1° de giro de manivela y regresa en
130.9°. A 60 rpm (1 s por ciclo), corta durante 0.636 s y regresa en 0.364 s.
</details>

### P8.4
Explica por qué la síntesis de 5 posiciones tiene un número finito de soluciones,
mientras que la de 3 tiene infinitas.

<details><summary>Solución</summary>

Del conteo de la §7 con la ecuación de díada:

**3 posiciones:** 4 ecuaciones escalares, 6 incógnitas
($W_x, W_y, Z_x, Z_y, \beta_2, \beta_3$).
$6 - 4 = 2$ elecciones libres. Cada valor del par $(\beta_2, \beta_3)$ da una
solución distinta → **familia continua de infinitas soluciones** (biparamétrica).

**5 posiciones:** $j = 2,3,4,5$ → 4 ecuaciones complejas = **8 escalares**.
Incógnitas: $W_x, W_y, Z_x, Z_y, \beta_2, \beta_3, \beta_4, \beta_5$ = **8**.
$8 - 8 = 0$ elecciones libres → sistema **determinado**.

**Pero es NO LINEAL** (los $\beta_j$ aparecen dentro de exponenciales). Un sistema
no lineal determinado tiene un **número finito** de raíces — típicamente 4 díadas
reales, o menos si algunas resultan complejas.

**Con 6 o más posiciones** el sistema queda **sobredeterminado** (más ecuaciones que
incógnitas) → **no hay solución exacta en general**. Hay que recurrir a optimización
(mínimos cuadrados, algoritmos genéticos).

> **Resumen:** 3 posiciones → familia continua (eliges); 4 → familia de 1 parámetro;
> 5 → soluciones aisladas; ≥6 → solo aproximada. Este es un resultado clásico de la
> teoría de Burmester.
</details>

### P8.5
En el ejemplo de la §4, el mecanismo resultó "desproporcionado". Propón dos cambios
concretos que lo mejorarían y explica por qué.

<details><summary>Solución</summary>

**Cambio 1 — Elegir otros puntos $C$ y $D$ del cuerpo.**
Los pivotes fijos son los **circuncentros** de los triángulos $C_1C_2C_3$ y
$D_1D_2D_3$. Si los tres puntos $D_i$ están casi alineados, el circuncentro se va muy
lejos (por eso $c = 168$ mm). Eligiendo otro punto del cuerpo como $D$ — uno cuyas
tres posiciones formen un triángulo **más "gordo"** — el circuncentro queda cerca y
$c$ se reduce.

Esto es gratis: $C$ y $D$ pueden ser **cualquier** par de puntos rígidamente unidos
al cuerpo, incluso fuera del material físico.

**Cambio 2 — Relajar las posiciones especificadas.**
Casi siempre las tres posiciones tienen tolerancia. Mover la posición 2 unos pocos
milímetros o grados cambia mucho el circuncentro (es muy sensible cuando los puntos
tienden a colineales). Se hace un barrido sobre las tolerancias y se elige el
resultado con mejor Grashof y mejor ángulo de transmisión.

**Cambio 3 (bonus) — Aceptar solución aproximada.** Si las tres posiciones son
"deseables" más que obligatorias, optimizar numéricamente el mecanismo para minimizar
el error total suele dar un mecanismo mucho más compacto que la solución exacta.

> **La moraleja general:** en síntesis, **el resultado exacto rara vez es el mejor
> diseño**. El valor del método está en darte un punto de partida que luego iteras.
</details>

---

**Anterior:** [07 — Engranes y trenes](07-engranes.md) · **Siguiente:** [09 — Formulario](09-formulario.md)
