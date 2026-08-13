# 02 — Análisis de posición

> **La pregunta:** dado el ángulo de entrada $\theta_2$, ¿dónde está cada eslabón?
>
> Todo lo demás (velocidad, aceleración, fuerzas) sale de derivar la respuesta de
> este capítulo. Si te equivocas aquí, todo lo demás está mal. **Este es el
> capítulo más importante de la materia.**

---

## Índice

1. [La ecuación de lazo: la idea central](#1-la-ecuación-de-lazo)
2. [Método gráfico](#2-método-gráfico)
3. [Método analítico A: ley de cosenos (el que debes usar en examen)](#3-método-analítico-a-ley-de-cosenos)
4. [Método analítico B: Freudenstein / Norton](#4-método-analítico-b-freudenstein)
5. [Las dos ramas: configuración abierta y cruzada](#5-las-dos-ramas)
6. [Manivela–corredera](#6-manivela-corredera)
7. [Manivela–corredera invertida](#7-manivela-corredera-invertida)
8. [Puntos del acoplador y sus curvas](#8-puntos-del-acoplador-y-sus-curvas)
9. [Código en Python](#9-código-en-python)
10. [Errores frecuentes](#errores-frecuentes)
11. [Problemas](#problemas)

---

## 1. La ecuación de lazo

### La idea, en una frase

> Si recorres el mecanismo dando la vuelta completa por sus eslabones,
> **regresas al punto de partida**. Es decir: la suma vectorial de los eslabones
> alrededor del lazo cerrado es **cero**.

Eso es todo. No hay más física en el análisis de posición. Es geometría pura.

### Construcción para el cuatro barras

Definimos un vector por cada eslabón, con su cola y su punta:

```
                       B
                       ●
                      ╱ ┊╲
                 R₄  ╱  ┊  ╲  R₃
                    ╱   ┊    ╲
                   ╱    ┊      ● A
                  ╱     ┊     ╱
             O₄  ●      ┊    ╱ R₂
                  ╲     ┊   ╱
        ───────────●────┴──●──────────→ x
                   O₄  R₁   O₂
```

$$\mathbf{R}_2 = \overrightarrow{O_2A} \quad \mathbf{R}_3 = \overrightarrow{AB} \quad
\mathbf{R}_4 = \overrightarrow{O_4B} \quad \mathbf{R}_1 = \overrightarrow{O_2O_4}$$

Recorriendo $O_2 \to A \to B \to O_4 \to O_2$:

$$\mathbf{R}_2 + \mathbf{R}_3 - \mathbf{R}_4 - \mathbf{R}_1 = \mathbf{0}$$

(Los signos negativos porque $\mathbf{R}_4$ y $\mathbf{R}_1$ los recorremos **al
revés** de como los definimos.)

### En notación compleja

$$\boxed{\ a\,e^{j\theta_2} + b\,e^{j\theta_3} - c\,e^{j\theta_4} - d\,e^{j\theta_1} = 0\ }$$

**Simplificación estándar:** colocamos el eje $x$ **a lo largo del bastidor**, con
$O_2$ en el origen. Entonces $\theta_1 = 0$ y $e^{j\theta_1} = 1$:

$$a\,e^{j\theta_2} + b\,e^{j\theta_3} - c\,e^{j\theta_4} - d = 0$$

### Separando en componentes

Usando $e^{j\theta} = \cos\theta + j\sin\theta$
([cap. 00](00-prerrequisitos.md#4-números-complejos-como-vectores)):

$$\begin{cases}
a\cos\theta_2 + b\cos\theta_3 - c\cos\theta_4 - d = 0 & \text{(x)}\\[4pt]
a\sin\theta_2 + b\sin\theta_3 - c\sin\theta_4 = 0 & \text{(y)}
\end{cases}$$

**Dos ecuaciones, dos incógnitas** ($\theta_3$ y $\theta_4$; $\theta_2$ es dato).
El problema está bien planteado. ✓

Pero son ecuaciones **no lineales** (los ángulos van dentro de senos y cosenos), así
que no se resuelven con álgebra lineal directa. Hay dos caminos, que veremos en las
secciones 3 y 4.

> **Chequeo de consistencia con el capítulo 01:** este sistema tiene dos incógnitas
> porque $M = 1$ y hay 3 eslabones móviles ($\theta_2$ conocido + 2 desconocidos).
> Cuadra. ✓

---

## 2. Método gráfico

Aunque hoy se hace todo por computadora, **saber dibujarlo te salva en el examen** y
te da intuición inmediata.

### Procedimiento (cuatro barras)

1. Elige una escala (p. ej. 1:1, o 1 mm dibujo = 2 mm real).
2. Dibuja el bastidor: marca $O_2$ y $O_4$ separados $d$.
3. Traza la manivela: desde $O_2$, a un ángulo $\theta_2$, marca $A$ a distancia $a$.
4. Con el compás centrado en $A$, traza un arco de radio $b$.
5. Con el compás centrado en $O_4$, traza un arco de radio $c$.
6. **Las intersecciones son las dos posiciones posibles de $B$** (rama abierta y
   cruzada). Elige la que corresponda a tu mecanismo.
7. Mide $\theta_3$ y $\theta_4$ con transportador.

```
              arco radio b desde A
                  ╭─────╮
                 ╱   ✕ B₁ ╲          ← rama 1 (abierta)
                │  ╱   ╲   │
         A ●────┼─╱     ╲──┤
                │╱       ╲ │
                ✕ B₂      ╲│         ← rama 2 (cruzada)
               ╱ ╲         │
              ╱   ╰────────╯
        arco radio c desde O₄
```

### Cuándo no hay solución

Si los arcos **no se intersecan**, el mecanismo **no se puede ensamblar** en ese
$\theta_2$. Ocurre cuando:

$$|AO_4| > b + c \qquad\text{o}\qquad |AO_4| < |b - c|$$

Esto pasa en mecanismos no-Grashof: hay rangos de $\theta_2$ físicamente
inalcanzables. **Analíticamente se detecta porque un `acos` recibe un argumento
fuera de $[-1, 1]$.**

### Herramienta recomendada

Haz esto en **GeoGebra** (gratis, 10 minutos): defines los puntos, usas
`Circunferencia` e `Intersecta`, y arrastras $\theta_2$ con un deslizador. Ves el
mecanismo moverse en tiempo real y entiendes las dos ramas de inmediato. Vale más
que 20 problemas resueltos a mano.

---

## 3. Método analítico A: ley de cosenos

**Este es el método que recomiendo para el examen.** Es más largo de escribir que
Freudenstein, pero es **imposible de olvidar** porque reconstruyes cada paso con
geometría, y cada resultado intermedio tiene significado físico (así detectas
errores sobre la marcha).

### La estrategia

Traza una **diagonal** de $O_4$ a $A$. Eso parte el cuadrilátero en **dos
triángulos**, y cada uno se resuelve con ley de cosenos.

```
                       B
                       ●
                      ╱ ╲
                 c  ╱     ╲  b
                  ╱         ╲
             O₄ ●═════════════● A
                 ╲     f     ╱
                  ╲        ╱ a
                d  ╲     ╱
                     ╲ ╱
                      ● O₂
```

### Procedimiento (5 pasos)

**Paso 1 — Coloca el sistema.** $O_2 = (0,0)$, $O_4 = (d, 0)$.

**Paso 2 — Ubica $A$** (es directo, la manivela es el dato):
$$A = \big(a\cos\theta_2,\ \ a\sin\theta_2\big)$$

**Paso 3 — Calcula la diagonal $f = |AO_4|$** y su dirección $\gamma$:
$$f = \sqrt{(A_x - d)^2 + A_y^2} \qquad \text{(o bien } f = \sqrt{a^2+d^2-2ad\cos\theta_2}\text{)}$$
$$\gamma = \operatorname{atan2}\big(A_y - 0,\ \ A_x - d\big) \quad\longleftarrow\ \textbf{dirección de } O_4 \to A$$

> ⚠️ **`atan2`, no `atan`.** Y ojo con el orden: el vector va **de $O_4$ hacia $A$**,
> así que restas $O_4$ de $A$. Ver [cap. 00 §6](00-prerrequisitos.md#6-atan2).

**Paso 4 — Resuelve el triángulo $O_4$–$A$–$B$** (lados $f$, $b$, $c$).
El ángulo $\psi$ en el vértice $O_4$, entre $\overrightarrow{O_4A}$ y $\overrightarrow{O_4B}$:

$$\boxed{\ \cos\psi = \frac{f^2 + c^2 - b^2}{2\,f\,c}\ }$$

Entonces:

$$\boxed{\ \theta_4 = \gamma \mp \psi\ } \qquad \begin{cases}-\psi:\ \text{rama abierta}\\ +\psi:\ \text{rama cruzada}\end{cases}$$

**Paso 5 — Ubica $B$ y obtén $\theta_3$:**
$$B = \big(d + c\cos\theta_4,\ \ c\sin\theta_4\big)$$
$$\theta_3 = \operatorname{atan2}\big(B_y - A_y,\ \ B_x - A_x\big)$$

**Verificación obligatoria:** $|B - A|$ debe dar exactamente $b$. Si no, hay error.

---

### Ejemplo maestro, resuelto paso a paso

$$a = 40,\quad b = 120,\quad c = 80,\quad d = 100\ \text{mm},\qquad \theta_2 = 60°$$

**Paso 1–2:**
$$A = \big(40\cos 60°,\ 40\sin 60°\big) = (20.000,\ 34.641)\ \text{mm}$$

**Paso 3:**
$$A - O_4 = (20 - 100,\ 34.641 - 0) = (-80.000,\ 34.641)$$
$$f = \sqrt{(-80)^2 + 34.641^2} = \sqrt{6400 + 1200} = \sqrt{7600} = 87.178\ \text{mm}$$
$$\gamma = \operatorname{atan2}(34.641,\ -80) = 156.587°$$

> Nota cómo $x < 0$ e $y > 0$ → segundo cuadrante. `atan(34.641/-80)` habría dado
> $-23.41°$, un error de 180°.

**Paso 4:**
$$\cos\psi = \frac{87.178^2 + 80^2 - 120^2}{2(87.178)(80)} = \frac{7600 + 6400 - 14400}{13948.5} = \frac{-400}{13948.5} = -0.028677$$
$$\psi = 91.643°$$
$$\theta_4 = 156.587° - 91.643° = \boxed{64.944°}\quad\text{(rama abierta)}$$

**Paso 5:**
$$B = \big(100 + 80\cos 64.944°,\ \ 80\sin 64.944°\big) = (100 + 33.881,\ 72.471) = (133.881,\ 72.471)$$
$$B - A = (113.881,\ 37.830)$$
$$\theta_3 = \operatorname{atan2}(37.830,\ 113.881) = \boxed{18.376°}$$

**Verificación:**
$$|B-A| = \sqrt{113.881^2 + 37.830^2} = \sqrt{12968.9 + 1431.1} = \sqrt{14400.0} = 120.000\ \checkmark$$

**Verificación adicional con la ecuación de lazo (componente x):**
$$40\cos 60° + 120\cos 18.376° - 80\cos 64.944° - 100$$
$$= 20.000 + 113.881 - 33.881 - 100 = 0.000\ \checkmark$$

**Componente y:**
$$40\sin 60° + 120\sin 18.376° - 80\sin 64.944° = 34.641 + 37.830 - 72.471 = 0.000\ \checkmark$$

> **Haz siempre esta verificación.** Toma 20 segundos y detecta el 100% de los
> errores de signo y cuadrante.

---

## 4. Método analítico B: Freudenstein

Este es el método de Norton. Da fórmulas cerradas directas — útil para programar y
para la síntesis del [capítulo 08](08-sintesis.md), pero **difícil de memorizar sin
errores**.

### Para $\theta_4$

Constantes del mecanismo:
$$K_1 = \frac{d}{a} \qquad K_2 = \frac{d}{c} \qquad K_3 = \frac{a^2 - b^2 + c^2 + d^2}{2ac}$$

Coeficientes (dependen de $\theta_2$):
$$A = \cos\theta_2 - K_1 - K_2\cos\theta_2 + K_3$$
$$B = -2\sin\theta_2$$
$$C = K_1 - (K_2+1)\cos\theta_2 + K_3$$

$$\boxed{\ \theta_4 = 2\arctan\!\left(\frac{-B \mp \sqrt{B^2-4AC}}{2A}\right)\ }$$

### Para $\theta_3$

$$K_4 = \frac{d}{b} \qquad K_5 = \frac{c^2 - d^2 - a^2 - b^2}{2ab}$$
$$D = \cos\theta_2 - K_1 + K_4\cos\theta_2 + K_5$$
$$E = -2\sin\theta_2$$
$$F = K_1 + (K_4 - 1)\cos\theta_2 + K_5$$

$$\theta_3 = 2\arctan\!\left(\frac{-E \mp \sqrt{E^2-4DF}}{2D}\right)$$

### Qué significan las cosas

- El **signo $-$** dentro del radical → **configuración abierta**; el **$+$** →
  **cruzada**. (Es el análogo del $\mp\psi$ del método A.)
- Si $B^2 - 4AC < 0$: **no hay solución real** → el mecanismo **no se puede
  ensamblar** en ese $\theta_2$.
- El factor $2\arctan(\cdot)$ viene de la **sustitución de medio ángulo**
  (sustitución de Weierstrass), $t = \tan(\theta/2)$, que convierte la ecuación
  trigonométrica en una cuadrática en $t$. Ahí está el "por qué" de la fórmula.

### La ecuación de Freudenstein propiamente dicha

Eliminando $\theta_3$ del sistema de lazo se llega a:

$$\boxed{\ K_1\cos\theta_4 - K_2\cos\theta_2 + K_3 = \cos(\theta_2 - \theta_4)\ }$$

**Esta forma es la clave de la síntesis** ([cap. 08](08-sintesis.md)): es **lineal en
$K_1, K_2, K_3$**. Así que si te dan tres pares deseados $(\theta_2, \theta_4)$,
obtienes un sistema lineal $3\times 3$ y despejas las proporciones del mecanismo.
Genial.

### Mi recomendación

| Situación | Usa |
|---|---|
| Examen a mano | **Método A** (ley de cosenos) — imposible de olvidar |
| Programar un barrido | Cualquiera; A es más estable numéricamente |
| Síntesis de generación de función | **Freudenstein** (es el único que sirve) |

---

## 5. Las dos ramas

Un cuatro barras ensamblado tiene **siempre dos configuraciones posibles** para el
mismo $\theta_2$. Se llaman:

- **Abierta** (*open*, o *crossed = no*) — los eslabones no se cruzan
- **Cruzada** (*crossed*) — el acoplador cruza al balancín

```
        RAMA ABIERTA                    RAMA CRUZADA
              B                              
              ●                          ●B
             ╱ ╲                        ╱ ╲
            ╱   ╲                      ╱   ╲
      O₄ ● ╱     ● A            O₄ ●──╳─────● A
          ╲╱     │                   ╱ ╲    │
           ╲     │                  ╱   ╲   │
            ●────●                 ●─────────●
           O₂                     O₂
```

### Los tres hechos que debes saber

**1. Un mecanismo físico real solo puede estar en una rama.** Los eslabones son
sólidos; no puede saltar de una a otra sin desarmarse.

**2. La única excepción son las posiciones de agarrotamiento.** Ahí las dos ramas
se tocan ($\psi = 0$ o $\psi = 180°$, es decir, $\theta_3 = \theta_4$). Un mecanismo
que pasa por un toggle **puede cambiar de rama**. Por eso los mecanismos de
paralelogramo pueden "saltar" a antiparalelogramo.

**3. Cómo elegir la rama correcta en un problema:** si el enunciado te da un dibujo,
mídelo. Si te da un valor de $\theta_4$ o $\theta_3$ inicial, úsalo para decidir el
signo. Si no te dice nada, **elige una, decláralo explícitamente**, y resuelve
consistentemente. En esta guía siempre uso la **abierta** ($\theta_4 = \gamma - \psi$).

> **Consecuencia importante:** si al calcular $\omega_4$ te sale con signo contrario
> al del libro, probablemente elegiste la otra rama. Antes de buscar el error de
> álgebra, verifica la rama.

---

## 6. Manivela-corredera

El segundo mecanismo más importante de la materia. Es el motor de combustión, el
compresor de pistón, la prensa mecánica.

### Geometría

```
              A
              ●
        a   ╱  ╲                                        corredera
          ╱      ╲  b                            ┌──────────────┐
        ╱          ╲                             │              │
  O₂ ●────────────────╲──────────────────────────●──────────────┤
   ┊  ) θ₂              ╲                        B              │
   ┊                      ╲                      └──────────────┘
   ┊- - - - - - - - - - - - - - - - - - - - - - -┊
   ┊              d (posición de la corredera)   ┊
   │
   ├─ e (excentricidad / offset), positiva hacia +y
```

- $a$ = manivela, $b$ = biela (*connecting rod*)
- $d$ = **posición de la corredera** (¡es la incógnita, no una constante!)
- $e$ = **excentricidad** u *offset*: distancia perpendicular del pivote $O_2$ a la
  línea de deslizamiento. Si $e = 0$ es un **manivela–corredera centrado**.

### Ecuación de lazo

Recorriendo $O_2 \to A \to B \to O_2$, con $B = (d, e)$:

$$a\,e^{j\theta_2} + b\,e^{j\theta_3} - d - je = 0$$

Componentes:
$$\begin{cases}
a\cos\theta_2 + b\cos\theta_3 - d = 0\\
a\sin\theta_2 + b\sin\theta_3 - e = 0
\end{cases}$$

### Solución

La segunda ecuación **contiene una sola incógnita** ($\theta_3$) → se despeja
directo:

$$\boxed{\ \sin\theta_3 = \frac{e - a\sin\theta_2}{b} \quad\Longrightarrow\quad \theta_3 = \arcsin\!\left(\frac{e - a\sin\theta_2}{b}\right)\ }$$

Y luego, de la primera:

$$\boxed{\ d = a\cos\theta_2 + b\cos\theta_3\ }$$

> **Sobre las dos ramas aquí:** `arcsin` devuelve el valor en $[-90°, 90°]$ (biela
> "abajo"). La otra rama es $180° - \theta_3$. Para un motor real siempre es la
> primera.

### Forma cerrada (sin offset)

Con $e = 0$, sustituyendo $\cos\theta_3 = \sqrt{1-\sin^2\theta_3}$:

$$d = a\cos\theta_2 + b\sqrt{1 - \left(\frac{a}{b}\right)^2\sin^2\theta_2}$$

**Aproximación clásica de motores** (expandiendo la raíz en serie binomial, válida
para $a/b \lesssim 0.3$):

$$d \approx a\cos\theta_2 + b - \frac{a^2}{2b}\sin^2\theta_2$$

El término $\frac{a^2}{2b}\sin^2\theta_2$ es el que genera las **vibraciones de
segundo orden** de un motor de pistón. Por eso los motores en línea de 4 cilindros
vibran a $2\times$ la frecuencia de giro y necesitan ejes balanceadores.

### Ejemplo numérico

$a = 50$ mm, $b = 150$ mm, $e = 0$, $\theta_2 = 45°$:

$$\sin\theta_3 = \frac{0 - 50\sin 45°}{150} = \frac{-35.355}{150} = -0.235702$$
$$\theta_3 = \arcsin(-0.235702) = -13.633°$$
$$d = 50\cos 45° + 150\cos(-13.633°) = 35.355 + 145.774 = \boxed{181.129\ \text{mm}}$$

**Verificación** (componente $y$ del lazo):
$$50\sin 45° + 150\sin(-13.633°) - 0 = 35.355 - 35.355 = 0\ \checkmark$$

### Carrera del pistón

$$\text{Carrera} = d_{\max} - d_{\min}$$

- Sin offset ($e=0$): $d_{\max} = a+b$ (en $\theta_2=0°$, PMS), $d_{\min} = b-a$
  (en $\theta_2=180°$, PMI) → **carrera $= 2a$**. Solo depende de la manivela.
- Con offset: $d_{\max} = \sqrt{(a+b)^2 - e^2}$, $d_{\min} = \sqrt{(b-a)^2 - e^2}$
  → la carrera **no** es $2a$, y **el mecanismo tiene retorno rápido**.

> **Ese es justo el punto del offset**: introducirlo a propósito para obtener
> retorno rápido. Ver [cap. 08](08-sintesis.md).

---

## 7. Manivela-corredera invertida

Es la **inversión 3** del [capítulo 01](01-fundamentos.md#6-inversión-cinemática):
la corredera desliza **sobre un eslabón que gira**. Es la base de los mecanismos de
retorno rápido de cepilladora y del mecanismo de Whitworth.

```
                      ╱ eslabón 4 (oscila)
                    ╱
                  ╱ ▄▄ ← corredera (3) que desliza SOBRE el eslabón 4
                ╱  ██
              ╱   ▀▀ ● A  ← pasador de la manivela
            ╱      ╱
      O₄  ●      ╱ a
             ╲ ╱
              ● O₂
```

### Por qué es especial

El punto $A$ pertenece **a la manivela (2)** y también hay un punto coincidente que
pertenece **al eslabón 4**. Como $A$ **desliza a lo largo de 4 mientras 4 rota**,
la fórmula $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}$
**no aplica entre ellos** — están en cuerpos distintos con deslizamiento.

Esto obliga a usar la ecuación de movimiento relativo, y en aceleración aparece
**Coriolis** ([cap. 04](04-aceleracion.md#7-aceleración-de-coriolis)).

### Posición

Sea $O_2 = (0,0)$, $O_4 = (0, -d)$ (el pivote fijo debajo). El punto $A$:

$$A = (a\cos\theta_2,\ a\sin\theta_2)$$

El eslabón 4 pasa por $O_4$ y por $A$, así que:

$$\boxed{\ \theta_4 = \operatorname{atan2}(A_y - O_{4y},\ \ A_x - O_{4x})\ }$$
$$\boxed{\ s = |A - O_4| \quad \text{(distancia de deslizamiento a lo largo del eslabón 4)}\ }$$

Es **más simple** que el cuatro barras: no hay que resolver ningún triángulo.

### Relación de tiempos (retorno rápido)

El eslabón 4 oscila entre los dos ángulos donde la manivela es tangente al círculo
de radio $a$ visto desde $O_4$:

$$\theta_{4,\text{extremos}} = 90° \pm \arcsin\!\left(\frac{a}{d}\right) \quad\text{(medido desde } O_4\text{)}$$

Ver el [capítulo 08](08-sintesis.md#8-mecanismos-de-retorno-rápido) para el cálculo
completo de la relación de tiempos $Q$.

---

## 8. Puntos del acoplador y sus curvas

### Posición de un punto arbitrario del acoplador

Sea $P$ un punto **fijo al acoplador** (eslabón 3), a distancia $p$ de $A$ y
formando un ángulo $\delta_3$ con la línea $AB$:

```
                  P ●
                   ╱ ┊
                p ╱  ┊
                 ╱ δ₃┊
          A ●───────────────● B
                   b
```

$$\boxed{\ \mathbf{R}_P = \mathbf{R}_A + p\,e^{j(\theta_3 + \delta_3)}\ }$$

En componentes:
$$P_x = a\cos\theta_2 + p\cos(\theta_3 + \delta_3)$$
$$P_y = a\sin\theta_2 + p\sin(\theta_3 + \delta_3)$$

> **Clave:** $\delta_3$ y $p$ son **constantes** (el acoplador es rígido). Lo único
> que varía es $\theta_3$, que ya calculaste. Así que agregar un punto de acoplador
> **no cuesta trabajo extra** — es una línea más.

### Curvas de acoplador

Al barrer $\theta_2$ de 0° a 360°, el punto $P$ traza una curva cerrada llamada
**curva de acoplador** (*coupler curve*).

**Hechos importantes:**

- Es una curva algebraica de **sexto orden**. No es una elipse ni un círculo.
- Puede tener formas asombrosas: figura de ocho, lágrima, con segmentos **casi
  rectos**, con segmentos de **arco casi circular**.
- Los segmentos casi rectos permiten hacer **mecanismos de línea recta sin
  correderas** (Watt, Roberts, Chebyshev, Hoeken).
- Los segmentos de arco casi circular permiten hacer **mecanismos de detenimiento
  (dwell)**: le agregas una díada al punto $P$ y la salida se queda quieta mientras
  $P$ recorre el arco.
- El **Atlas de Hrones–Nelson** (1951) tiene ~7000 curvas de acoplador dibujadas.
  Era la herramienta de diseño antes de las computadoras; sigue siendo útil para
  intuición.

> **Por qué esto importa en Mecatrónica:** un mecanismo de línea recta con solo
> pasadores no tiene guías que se desgasten ni se contaminen. En equipo de
> alimentos, médico o aeroespacial eso vale mucho más que la simplicidad de una
> corredera.

---

## 9. Código en Python

Ya llevaste Programación básica (2° semestre) y Métodos numéricos (3°), así que esto
te va a resultar directo. **Escribir este código y graficarlo es la mejor inversión
de tiempo de toda la materia.**

```python
import numpy as np
import matplotlib.pyplot as plt

def cuatro_barras(a, b, c, d, th2, rama='abierta'):
    """
    Analisis de posicion de un mecanismo de cuatro barras.

    a: manivela (entrada, eslabon 2)     b: acoplador (eslabon 3)
    c: balancin (salida, eslabon 4)      d: bastidor (eslabon 1)
    th2: angulo de entrada [rad]  (escalar o arreglo)
    rama: 'abierta' o 'cruzada'

    Devuelve th3, th4 [rad].  NaN donde el mecanismo no se puede ensamblar.
    """
    th2 = np.atleast_1d(np.asarray(th2, dtype=float))

    # Paso 2: punto A
    Ax, Ay = a*np.cos(th2), a*np.sin(th2)

    # Paso 3: diagonal O4 -> A
    f     = np.hypot(Ax - d, Ay)
    gamma = np.arctan2(Ay, Ax - d)          # atan2, NUNCA arctan(y/x)

    # Paso 4: triangulo O4-A-B por ley de cosenos
    cos_psi = (f**2 + c**2 - b**2) / (2*f*c)
    cos_psi = np.where(np.abs(cos_psi) <= 1.0, cos_psi, np.nan)  # no ensamblable
    psi = np.arccos(cos_psi)

    signo = -1.0 if rama == 'abierta' else +1.0
    th4 = gamma + signo*psi

    # Paso 5: punto B y angulo del acoplador
    Bx, By = d + c*np.cos(th4), c*np.sin(th4)
    th3 = np.arctan2(By - Ay, Bx - Ax)

    return th3, th4


def verificar_lazo(a, b, c, d, th2, th3, th4, tol=1e-9):
    """Residual de la ecuacion de lazo. Debe ser ~0."""
    rx = a*np.cos(th2) + b*np.cos(th3) - c*np.cos(th4) - d
    ry = a*np.sin(th2) + b*np.sin(th3) - c*np.sin(th4)
    return np.hypot(rx, ry)


# --- Ejemplo maestro ---
a, b, c, d = 40., 120., 80., 100.
th2 = np.radians(60.)
th3, th4 = cuatro_barras(a, b, c, d, th2)
print(f"th3 = {np.degrees(th3)[0]:.3f} deg")   # 18.376
print(f"th4 = {np.degrees(th4)[0]:.3f} deg")   # 64.944
print(f"residual = {verificar_lazo(a,b,c,d,th2,th3,th4)[0]:.2e}")  # ~1e-15

# --- Barrido completo + curva de acoplador ---
th2s = np.radians(np.linspace(0, 360, 721))
th3s, th4s = cuatro_barras(a, b, c, d, th2s)

# Punto P del acoplador: a 60 mm de A, 30 grados por encima de AB
p, delta = 60., np.radians(30.)
Px = a*np.cos(th2s) + p*np.cos(th3s + delta)
Py = a*np.sin(th2s) + p*np.sin(th3s + delta)

fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].plot(np.degrees(th2s), np.degrees(th3s), label=r'$\theta_3$')
ax[0].plot(np.degrees(th2s), np.degrees(th4s), label=r'$\theta_4$')
ax[0].set_xlabel(r'$\theta_2$ [deg]'); ax[0].set_ylabel('angulo [deg]')
ax[0].legend(); ax[0].grid(alpha=.3); ax[0].set_title('Posicion')

ax[1].plot(Px, Py); ax[1].plot([0, d], [0, 0], 'ko-')
ax[1].set_aspect('equal'); ax[1].grid(alpha=.3)
ax[1].set_title('Curva de acoplador del punto P')
plt.tight_layout(); plt.show()
```

**Qué observar en la gráfica:**
- $\theta_4$ oscila entre $54.9°$ y $128.7°$ → confirma que es un **manivela–balancín**
  (el balancín no da vuelta completa), consistente con Grashof del
  [capítulo 01](01-fundamentos.md#5-la-ley-de-grashof). ✓
- Los máximos y mínimos de $\theta_4$ ocurren exactamente en los **toggles**
  ($\theta_2 = 24.15°$ y $231.32°$).
- $\theta_3$ **sí** da vuelta completa (el acoplador rota, no oscila).

---

## Errores frecuentes

| # | Error | Cómo evitarlo |
|---|---|---|
| 1 | Usar `atan(y/x)` en lugar de `atan2(y, x)` | Regla: si $x<0$, súmale 180° |
| 2 | Restar al revés al calcular la diagonal | $\gamma$ es la dirección **$O_4 \to A$**: es $A - O_4$ |
| 3 | Elegir la rama inconsistente entre pasos | Decide al inicio y usa el mismo signo en todo |
| 4 | Calculadora en grados dentro de fórmulas con $\pi$ | Todo en **radianes** |
| 5 | Tratar $d$ como constante en manivela–corredera | En manivela–corredera $d$ es **la incógnita** |
| 6 | No verificar $\lvert B-A\rvert  = b$ | Hazlo siempre; toma 20 segundos |
| 7 | Confundir $\theta_3$ con el ángulo de transmisión $\mu$ | $\theta_3$ es respecto a $+x$; $\mu$ es entre eslabones |
| 8 | Ignorar que `acos` puede recibir argumento $>1$ | Significa **no ensamblable**, no error de cálculo |

---

## Problemas

### P2.1
Para el ejemplo maestro, calcula $\theta_3$ y $\theta_4$ en $\theta_2 = 120°$.

<details><summary>Solución</summary>

$A = (40\cos120°, 40\sin120°) = (-20.000,\ 34.641)$
$A - O_4 = (-120,\ 34.641)$; $f = \sqrt{14400+1200} = \sqrt{15600} = 124.900$
$\gamma = \operatorname{atan2}(34.641,\ -120) = 163.898°$
$\cos\psi = \frac{15600 + 6400 - 14400}{2(124.900)(80)} = \frac{7600}{19984.0} = 0.380304 \Rightarrow \psi = 67.648°$
$\theta_4 = 163.898° - 67.648° = \boxed{96.250°}$
$B = (100 + 80\cos96.250°,\ 80\sin96.250°) = (91.290,\ 79.524)$
$\theta_3 = \operatorname{atan2}(79.524-34.641,\ 91.290+20) = \operatorname{atan2}(44.883,\ 111.290) = \boxed{21.964°}$
Verificación: $|B-A| = \sqrt{111.290^2+44.883^2} = 120.000$ ✓
</details>

### P2.2
Un manivela–corredera tiene $a = 30$ mm, $b = 100$ mm, offset $e = 15$ mm. Encuentra
$\theta_3$ y $d$ para $\theta_2 = 90°$, y calcula la carrera total.

<details><summary>Solución</summary>

$\sin\theta_3 = \frac{15 - 30\sin90°}{100} = \frac{15-30}{100} = -0.15 \Rightarrow \theta_3 = -8.627°$
$d = 30\cos90° + 100\cos(-8.627°) = 0 + 98.869 = \boxed{98.869\ \text{mm}}$

**Carrera:**
$d_{\max} = \sqrt{(a+b)^2 - e^2} = \sqrt{130^2 - 15^2} = \sqrt{16900-225} = \sqrt{16675} = 129.132$
$d_{\min} = \sqrt{(b-a)^2 - e^2} = \sqrt{70^2 - 15^2} = \sqrt{4900-225} = \sqrt{4675} = 68.374$
Carrera $= 129.132 - 68.374 = \boxed{60.758\ \text{mm}}$

Nota que **no** es $2a = 60$ mm: el offset la aumentó 0.758 mm. Esa asimetría es
exactamente lo que produce el retorno rápido.
</details>

### P2.3
¿Para qué rango de $\theta_2$ **no** se puede ensamblar un cuatro barras con
$a=30$, $b=40$, $c=50$, $d=90$?

<details><summary>Solución</summary>

Primero, Grashof: $S=30$, $L=90$, $P+Q = 40+50 = 90$. $S+L = 120 > 90$ →
**No-Grashof**, triple balancín. Por tanto la manivela **no** puede dar vuelta
completa, y sí habrá rangos inalcanzables.

Condición de ensamble: $|b-c| \le f \le b+c$, es decir $10 \le f \le 90$, con
$f^2 = a^2+d^2-2ad\cos\theta_2 = 900 + 8100 - 5400\cos\theta_2 = 9000 - 5400\cos\theta_2$.

- $f \le 90$: $9000 - 5400\cos\theta_2 \le 8100 \Rightarrow \cos\theta_2 \ge 0.16\overline{6} \Rightarrow |\theta_2| \le 80.406°$
- $f \ge 10$: $9000 - 5400\cos\theta_2 \ge 100 \Rightarrow \cos\theta_2 \le 1.648$ → **siempre se cumple**

**Rango ensamblable:** $\theta_2 \in [-80.406°,\ +80.406°]$
**Rango imposible:** $\boxed{80.406° < \theta_2 < 279.594°}$

El "eslabón de entrada" solo oscila $\pm 80.4°$. ✓ Consistente con no-Grashof.
</details>

### P2.4
Demuestra que si $a = c$ y $b = d$ (mecanismo de paralelogramo), entonces
$\theta_4 = \theta_2$ y $\theta_3 = 0$ para todo $\theta_2$.

<details><summary>Solución</summary>

Sustituye $\theta_3 = 0$, $\theta_4 = \theta_2$ en la ecuación de lazo con $c=a$,
$d=b$:

Componente $x$: $a\cos\theta_2 + b\cos 0 - a\cos\theta_2 - b = b - b = 0$ ✓
Componente $y$: $a\sin\theta_2 + b\sin 0 - a\sin\theta_2 = 0$ ✓

Se satisface idénticamente para **cualquier** $\theta_2$. La salida copia
exactamente a la entrada: $\omega_4 = \omega_2$, $\alpha_4 = \alpha_2$.

Nota que existe además la rama **antiparalelogramo**, donde los eslabones se cruzan
y la relación **no** es constante. Como $S+L = P+Q$ (clase III), el mecanismo puede
saltar entre ambas al pasar por la posición colineal.
</details>

### P2.5
Para el ejemplo maestro con la **rama cruzada** ($\theta_4 = \gamma + \psi$),
calcula $\theta_3$ y $\theta_4$ en $\theta_2 = 60°$ y compáralos con la rama abierta.

<details><summary>Solución</summary>

Mismos $\gamma = 156.587°$ y $\psi = 91.643°$:
$$\theta_4 = 156.587° + 91.643° = \boxed{248.230°}\ (\equiv -111.770°)$$
$B = (100 + 80\cos 248.230°,\ 80\sin 248.230°) = (100 - 29.670,\ -74.294) = (70.330,\ -74.294)$
$\theta_3 = \operatorname{atan2}(-74.294 - 34.641,\ 70.330 - 20) = \operatorname{atan2}(-108.935,\ 50.330) = \boxed{-65.203°}$

Verificación: $|B-A| = \sqrt{50.330^2 + 108.935^2} = 120.000$ ✓

**Comparación:** rama abierta da $(18.4°,\ 64.9°)$; cruzada da $(-65.2°,\ 248.2°)$.
Son mecanismos **físicamente distintos** aunque tengan las mismas longitudes.
</details>

---

**Anterior:** [01 — Fundamentos](01-fundamentos.md) · **Siguiente:** [03 — Análisis de velocidad](03-velocidad.md)
