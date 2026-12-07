# 01 — Fundamentos y movilidad

> **La pregunta de este capítulo:** antes de calcular *cómo* se mueve un mecanismo,
> hay que saber *si* se mueve, *cuántos motores* necesita y *qué eslabones pueden
> dar vuelta completa*. Todo eso se contesta con geometría de conteo, sin una sola
> derivada.

---

## Índice

1. [Vocabulario: eslabón, junta, cadena, mecanismo](#1-vocabulario)
2. [Clasificación de juntas](#2-clasificación-de-juntas)
3. [Grados de libertad: el criterio de Kutzbach–Grübler](#3-grados-de-libertad)
4. [Paradojas: cuándo falla Kutzbach](#4-paradojas-cuándo-falla-kutzbach)
5. [La ley de Grashof](#5-la-ley-de-grashof)
6. [Inversión cinemática](#6-inversión-cinemática)
7. [Cadenas de seis barras: Watt y Stephenson](#7-cadenas-de-seis-barras)
8. [Ángulo de transmisión y posiciones de agarrotamiento](#8-ángulo-de-transmisión-y-toggle)
9. [Errores frecuentes](#errores-frecuentes)
10. [Problemas](#problemas)

---

## 1. Vocabulario

Esta sección parece "puro definir", pero **en los exámenes del TecNM la unidad 1
casi siempre incluye preguntas de definiciones y de conteo de GDL**. Vale la pena.

### Eslabón (link)

Un **cuerpo rígido** con al menos dos puntos de conexión (llamados **nodos**).

Se clasifican por número de nodos:

| Tipo | Nodos | Dibujo |
|---|---|---|
| **Binario** | 2 | `●━━━━━●` |
| **Ternario** | 3 | triángulo con nodos en los vértices |
| **Cuaternario** | 4 | |

```
   BINARIO           TERNARIO              CUATERNARIO
   ●━━━━━━━●            ●                    ●━━━━━●
                       ╱ ╲                   ┃     ┃
                      ╱   ╲                  ●━━━━━●
                     ●─────●
```

> "Rígido" es una **idealización**: suponemos que no se deforma. En Mecánica de
> materiales estudiaste justamente lo contrario (cómo se deforma). Aquí lo
> ignoramos porque las deformaciones son ~1000 veces menores que los movimientos.
> Cuando no lo son, se llama *mecanismo flexible* (compliant mechanism) y es otra
> materia.

### Junta o par cinemático (joint / kinematic pair)

La **conexión entre dos eslabones que permite movimiento relativo** entre ellos.

Una junta **quita** grados de libertad. Dos cuerpos sueltos en el plano tienen
$3+3 = 6$ GDL. Si los unes con un pasador, quedan 4 → el pasador **quitó 2 GDL**.

### Cadena cinemática

Un ensamble de eslabones conectados por juntas.

- **Cerrada:** cada eslabón tiene al menos dos juntas → forma uno o más lazos.
  (Un cuatro barras.)
- **Abierta:** hay al menos un eslabón con una sola junta → hay un extremo libre.
  (Un brazo robótico.)

### Mecanismo

Una cadena cinemática **con un eslabón fijo** (llamado **bastidor**, *frame* o
*tierra*), diseñada para **transmitir movimiento**.

### Máquina

Un mecanismo diseñado para **transmitir fuerza/potencia significativa**. La
distinción es de propósito, no de estructura: el mismo cuatro barras puede ser un
mecanismo (limpiaparabrisas) o una máquina (prensa de troquelado).

### Nombres de los eslabones en un cuatro barras

```
                      B
                      ●
                 c ╱     ╲  b  (acoplador / biela)
     (balancín)  ╱         ╲
                ╱            ● A
              ╱             ╱
           O₄●            ╱ a  (manivela)
              ╲         ╱
                ╲     ╱
                  ╲ ╱
        ═══════════●═══════════
                  O₂
              d (bastidor, eslabón 1 — FIJO)
```

| Eslabón | Nombre | Notación | Definición |
|---|---|---|---|
| 1 | **Bastidor** (frame, ground) | $d$ | El que se fija |
| 2 | **Manivela** (crank) | $a$ | Unido a tierra, **gira 360°** |
| 3 | **Acoplador** o **biela** (coupler) | $b$ | **No toca tierra** — flota |
| 4 | **Balancín** (rocker) | $c$ | Unido a tierra, **oscila** (no da vuelta completa) |

- Si **ambos** eslabones de tierra giran 360° → **doble manivela** (*drag link*).
- Si **ninguno** gira 360° → **doble balancín**.
- Si uno gira y otro oscila → **manivela–balancín**.

> **Convención de numeración:** el bastidor es SIEMPRE el eslabón 1, y la entrada
> (donde va el motor) es SIEMPRE el eslabón 2. Por eso el ángulo de entrada se
> llama $\theta_2$ y la velocidad de entrada $\omega_2$. Es un convenio universal
> en la materia — respétalo y todas las fórmulas de los libros te van a servir.

---

## 2. Clasificación de juntas

### Por tipo de contacto

**Par inferior (lower pair)** — contacto **superficial** entre los eslabones.

Hay exactamente **seis** pares inferiores posibles:

| Par | Símbolo | GDL | Movimiento permitido |
|---|---|---|---|
| **Revoluta** (pasador) | R | 1 | Rotación alrededor de un eje |
| **Prismática** (corredera) | P | 1 | Traslación a lo largo de una línea |
| **Helicoidal** (tornillo) | H | 1 | Rotación + traslación acopladas |
| **Cilíndrica** | C | 2 | Rotación + traslación independientes |
| **Esférica** (rótula) | S | 3 | Tres rotaciones |
| **Plana** | F | 3 | 2 traslaciones + 1 rotación |

**Par superior (higher pair)** — contacto **puntual o lineal**.

| Par | GDL en el plano | Ejemplo |
|---|---|---|
| Rodante puro | 1 | Rueda sobre riel sin patinar |
| Rodante + deslizante | 2 | Leva–seguidor, dientes de engranes |

```
   PAR INFERIOR (revoluta)         PAR SUPERIOR (leva-seguidor)
   contacto en toda la superficie   contacto en un punto
   del pasador
        ┌───┐                              ○  ← seguidor
     ───┤ ⊙ ├───                          ╱ ╲
        └───┘                         ╭──●───╮  ← contacto puntual
                                      │  leva │
```

> **Por qué importa la distinción:** los pares inferiores distribuyen la carga sobre
> un área → **menor desgaste y menor esfuerzo de contacto**. Los pares superiores
> concentran la carga en un punto o línea → hay que revisar **esfuerzo de contacto
> hertziano** (lo verás si llevas Diseño de elementos de máquinas). Por eso los
> mecanismos de barras suelen durar más que las levas.

### Por orden de la junta

- **Junta simple:** conecta **2** eslabones. Cuenta como **1 junta**.
- **Junta múltiple:** conecta $n$ eslabones en el mismo pasador. Cuenta como
  $(n-1)$ **juntas**.

```
   JUNTA SIMPLE          JUNTA MÚLTIPLE (3 eslabones)
   2 eslabones            = cuenta como 2 juntas
                                  │
      ───●───                  ───●───
                                  │
```

> **⚠️ Este es el error #1 en problemas de GDL.** Si ves tres eslabones en el mismo
> pasador, son **dos** juntas, no una. Cuenta siempre: (número de eslabones que
> concurren) − 1.

### Por cierre

- **Cierre de forma (form closure):** la geometría misma mantiene el contacto
  (un pasador dentro de un agujero, una ranura).
- **Cierre de fuerza (force closure):** hace falta una fuerza externa (resorte,
  gravedad, presión) para mantener el contacto. Típico de levas.

---

## 3. Grados de libertad

**Grado de libertad (GDL) o movilidad $M$:** el número de **parámetros
independientes** que hay que especificar para determinar completamente la posición
de todos los eslabones.

**Equivalente práctico:** **cuántos actuadores (motores) necesitas.**

### De dónde sale la fórmula

Razonamiento en el plano:

1. Un cuerpo rígido libre en el plano tiene **3 GDL** ($x$, $y$, $\theta$).
2. Si hay $L$ eslabones y uno se fija (el bastidor), quedan $(L-1)$ móviles →
   $3(L-1)$ GDL antes de conectar nada.
3. Cada junta de **1 GDL** (revoluta, prismática) **quita 2 GDL**.
4. Cada junta de **2 GDL** (leva, engrane con rodadura+deslizamiento) **quita 1 GDL**.

$$\boxed{\ M = 3(L-1) - 2J_1 - J_2\ }$$

**Criterio de Kutzbach** (también llamado Grübler o Grübler–Kutzbach).

| Símbolo | Significado |
|---|---|
| $L$ | Número total de eslabones, **incluyendo el bastidor** |
| $J_1$ | Juntas de 1 GDL (*full joints*): revolutas y prismáticas |
| $J_2$ | Juntas de 2 GDL (*half joints*): leva–seguidor, engranes |

### Interpretación del resultado

| $M$ | Significado |
|---|---|
| $M \ge 1$ | **Mecanismo.** Necesita $M$ actuadores para quedar determinado |
| $M = 0$ | **Estructura.** No se mueve (una armadura) |
| $M < 0$ | **Estructura hiperestática** (precargada, con redundancia) |

### Ejemplos resueltos

**(a) Cuatro barras**

$L = 4$ (bastidor, manivela, acoplador, balancín), $J_1 = 4$ revolutas, $J_2 = 0$.

$$M = 3(4-1) - 2(4) - 0 = 9 - 8 = \boxed{1}$$

Un motor en la manivela determina todo el mecanismo. ✓ Coincide con la intuición.

**(b) Manivela–corredera**

$L = 4$ (bastidor, manivela, biela, corredera), $J_1 = 4$ (3 revolutas + 1
prismática), $J_2 = 0$.

$$M = 3(3) - 2(4) = 9 - 8 = \boxed{1}$$

Es el motor de combustión interna. Un GDL: el ángulo del cigüeñal.

**(c) Leva con seguidor de rodillo (con traslación)**

Eslabones: bastidor (1), leva (2), rodillo (3), seguidor (4) → $L = 4$.
Juntas: revoluta leva–bastidor, revoluta rodillo–seguidor, prismática
seguidor–bastidor → $J_1 = 3$. Contacto leva–rodillo (rueda **y** desliza) →
$J_2 = 1$.

$$M = 3(3) - 2(3) - 1 = 9 - 6 - 1 = \boxed{2}$$

**¿Dos GDL? ¿Está mal?** No: el segundo GDL es la **rotación libre del rodillo
sobre su propio eje**, que no afecta el movimiento del seguidor. Se llama **GDL
redundante o pasivo**. Si en lugar del rodillo pusieras un seguidor de cuña
(contacto directo), tendrías $L=3$, $J_1=2$, $J_2=1$ → $M = 3(2)-4-1 = 1$. ✓

> **Cómo reportarlo en un examen:** "$M = 2$, de los cuales uno es un GDL
> redundante (giro del rodillo). La movilidad efectiva es 1." Eso demuestra que
> entendiste, no que te equivocaste.

**(d) Mecanismo de seis barras de Watt**

$L = 6$, $J_1 = 7$, $J_2 = 0$.

$$M = 3(5) - 2(7) = 15 - 14 = \boxed{1}$$

**(e) Brazo robótico plano de 3 articulaciones (cadena abierta)**

$L = 4$ (base + 3 eslabones), $J_1 = 3$ revolutas.

$$M = 3(3) - 2(3) = 9 - 6 = \boxed{3}$$

Tres motores, tres GDL. Es exactamente el brazo SCARA plano. ✓

### Versión espacial (3D)

Para mecanismos tridimensionales, un cuerpo libre tiene 6 GDL:

$$M = 6(L-1) - \sum_{i=1}^{J}(6 - f_i)$$

donde $f_i$ son los GDL de la junta $i$. Expandido:

$$M = 6(L-1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$$

**Ejemplo:** un brazo robótico industrial de 6 ejes: $L = 7$, seis revolutas
($J_1 = 6$):
$$M = 6(6) - 5(6) = 36 - 30 = 6\ \checkmark$$

---

## 4. Paradojas: cuándo falla Kutzbach

El criterio de Kutzbach **solo cuenta eslabones y juntas — no mira las
dimensiones**. Cuando la geometría es especial, falla.

### Paradoja 1: el paralelogramo con eslabón redundante

```
        ●─────────●─────────●
        │         │         │
        │         │         │       Los tres eslabones verticales
        │         │         │       son iguales y paralelos
     ═══●═════════●═════════●═══
```

$L = 5$, $J_1 = 6$ → $M = 3(4) - 2(6) = 12 - 12 = 0$ → **"estructura"**.

**Pero sí se mueve.** El eslabón central es geométricamente redundante: no impone
ninguna restricción nueva porque su longitud coincide exactamente con la de los
otros dos. Kutzbach no lo sabe.

> **Aplicación real:** las locomotoras de vapor usaban justo esta configuración
> (varillas de acoplamiento entre ruedas) para repartir la carga entre varios
> pasadores sin sobre-restringir el mecanismo. En robótica, los mecanismos de
> **paralelogramo** de los brazos delta usan el mismo truco.

### Paradoja 2: el rodillo de radio "casual"

Un mecanismo puede tener $M = 0$ por Kutzbach pero moverse si dos radios son
exactamente iguales, o tener $M = 1$ y no moverse si un ángulo es exactamente 90°.

### Cómo lidiar con esto en un examen

1. Aplica Kutzbach.
2. **Verifica físicamente** (mentalmente o con un croquis) si se mueve.
3. Si no coinciden, **declara la paradoja explícitamente**: "Kutzbach predice
   $M=0$, pero la geometría especial (eslabones paralelos e iguales) hace que una
   restricción sea redundante; la movilidad real es $M = 1$."

Esto siempre da más puntos que aplicar la fórmula a ciegas.

---

## 5. La ley de Grashof

Kutzbach te dice **si se mueve**. Grashof te dice **si algún eslabón puede dar
vuelta completa** — que es lo que necesitas saber para ponerle un motor.

### Enunciado

Sea, entre los cuatro eslabones:
- $S$ = el **más corto** (*shortest*)
- $L$ = el **más largo** (*longest*)
- $P$, $Q$ = los otros dos

$$\boxed{\ S + L \le P + Q \quad\Longrightarrow\quad \text{Grashof}\ }$$

**Si se cumple:** al menos un eslabón puede girar 360° respecto a otro.
**Si no se cumple** ($S + L > P + Q$): **ningún** eslabón da vuelta completa →
todos oscilan → **triple balancín** (mecanismo clase II).

### Las tres clases

| Clase | Condición | Nombre |
|---|---|---|
| **I** | $S + L < P + Q$ | Grashof — hay rotación completa |
| **II** | $S + L > P + Q$ | No-Grashof — triple balancín |
| **III** | $S + L = P + Q$ | Caso especial / punto de cambio |

### Las inversiones de Grashof (clase I)

**Cuál eslabón gira depende de dónde pongas el eslabón corto $S$:**

| Dónde está $S$ | Resultado |
|---|---|
| $S$ es el **bastidor** | **Doble manivela** (*drag link*) — ambos eslabones de tierra giran 360° |
| $S$ es **adyacente al bastidor** (es la manivela o el balancín) | **Manivela–balancín** — el corto gira, el otro oscila |
| $S$ es el **acoplador** | **Doble balancín** — ninguno de tierra gira, pero el acoplador sí da vueltas |

```
  S = BASTIDOR              S = MANIVELA             S = ACOPLADOR
  Doble manivela            Manivela-balancín        Doble balancín
  (ambos giran 360°)        (uno gira, otro oscila)  (el acoplador gira)
```

> **Regla memorable:** *el eslabón más corto es el único que puede dar vuelta
> completa respecto a todos los demás.* Si lo fijas al piso, entonces sus dos
> vecinos giran completo respecto a él (doble manivela). Si lo pones como acoplador,
> él gira pero sus vecinos oscilan.

### El caso especial (clase III): puntos de cambio

Cuando $S + L = P + Q$, el mecanismo pasa por posiciones donde **los cuatro
eslabones quedan colineales**. En ese instante el mecanismo puede seguir por
**dos ramas distintas** — el movimiento es **indeterminado**.

Dos configuraciones famosas:
- **Paralelogramo:** $a = c$ y $b = d$. La salida copia la entrada exactamente
  ($\omega_4 = \omega_2$). Se usa en pantógrafos, plataformas que se mantienen
  horizontales, brazos de lámparas de escritorio.
- **Antiparalelogramo:** los eslabones se cruzan. La relación de velocidad **no** es
  constante.

**Problema de ingeniería:** un mecanismo de paralelogramo, al pasar por la posición
colineal, puede "saltar" al modo antiparalelogramo. Se evita con:
- Un eslabón redundante (la paradoja de la locomotora)
- Un volante de inercia que lo pase por el punto muerto
- Topes mecánicos

### Ejemplo: el ejemplo maestro

$a = 40$, $b = 120$, $c = 80$, $d = 100$ mm.

$$S = 40\ (=a) \qquad L = 120\ (=b) \qquad P = 80,\ Q = 100$$
$$S + L = 160 \qquad P + Q = 180$$
$$160 < 180 \quad\Longrightarrow\quad \textbf{Grashof clase I}\ \checkmark$$

¿Dónde está $S$? Es el eslabón $a$, la manivela, **adyacente al bastidor** →
**manivela–balancín**. ✓

Esto confirma que podemos poner un motor de giro continuo en el eslabón 2, que es
justo lo que asumimos ($\omega_2 = 10$ rad/s constante).

### Otro ejemplo: no-Grashof

$a = 40$, $b = 50$, $c = 60$, $d = 70$.
$S + L = 40 + 70 = 110$; $P + Q = 50 + 60 = 110$. → **Clase III**, punto de cambio.

$a = 40$, $b = 50$, $c = 60$, $d = 80$.
$S + L = 40 + 80 = 120$; $P + Q = 50 + 60 = 110$. $120 > 110$ → **No-Grashof**,
triple balancín. **No le puedes poner un motor de giro continuo.**

---

## 6. Inversión cinemática

**Definición:** fijar un eslabón **diferente** de la misma cadena cinemática produce
un mecanismo **distinto**.

**Punto clave conceptual:**

> Los **movimientos relativos entre eslabones NO cambian** al invertir.
> Los **movimientos absolutos SÍ cambian**.

Piénsalo así: el mecanismo "no sabe" cuál eslabón está fijo. Lo que cambia es
**desde dónde lo miras**.

Una cadena de $n$ eslabones tiene **$n$ inversiones** (aunque algunas pueden ser
cinemáticamente equivalentes por simetría).

### Las cuatro inversiones de la cadena manivela-corredera

Esta es la pregunta clásica de examen.

```
  Cadena base:  bastidor(1) — manivela(2) — biela(3) — corredera(4)
```

| Se fija | Mecanismo resultante | Aplicación real |
|---|---|---|
| **1** (bastidor) | Manivela–corredera estándar | Motor de combustión interna, compresor de pistón |
| **2** (manivela) | **Motor rotativo** | Motor Gnome de avión (WWI): el cigüeñal fijo y los cilindros girando |
| **3** (biela) | **Mecanismo de retorno rápido** | Cepilladora de codo (*shaper*), mecanismo Whitworth |
| **4** (corredera) | **Bomba de mano / motor oscilante** | Bomba de agua manual, motor de vapor oscilante |

**Por qué la inversión 3 da retorno rápido:** al fijar la biela, la corredera desliza
sobre un eslabón que rota. El punto de contacto barre ángulos desiguales en tiempos
iguales → la carrera de avance dura más que la de retorno. Este es el mecanismo que
te obliga a usar **Coriolis** en el capítulo 04.

### Las inversiones del cuatro barras

Al ser todas revolutas, las cuatro inversiones son las que ya viste en la tabla de
Grashof: doble manivela, manivela–balancín (dos versiones espejo), doble balancín.

---

## 7. Cadenas de seis barras

Con $M = 1$ y solo revolutas, la fórmula de Kutzbach obliga a:

$$1 = 3(L-1) - 2J \quad\Longrightarrow\quad J = \frac{3L - 4}{2}$$

| $L$ | $J$ | Cadenas distintas posibles |
|---|---|---|
| 4 | 4 | **1** (el cuatro barras) |
| 6 | 7 | **2** (Watt y Stephenson) |
| 8 | 10 | 16 |

(Para que $J$ sea entero, $L$ debe ser **par**. Por eso no existen mecanismos de
5 barras con un GDL y solo revolutas.)

### Watt vs Stephenson

Con 6 eslabones y 7 juntas hay **4 eslabones binarios y 2 ternarios**. La diferencia
está en **dónde están los ternarios**:

| Cadena | Regla |
|---|---|
| **Watt** | Los dos eslabones **ternarios son adyacentes** (comparten una junta) |
| **Stephenson** | Los dos ternarios están **separados** por eslabones binarios |

```
   WATT                          STEPHENSON
   ▲───▲  ternarios juntos       ▲───■───▲  ternarios separados
                                      por un binario
```

> **Truco para el examen:** "**W**att = ternarios **W**eldeados (pegados).
> **S**tephenson = **S**eparados."

**Para qué sirven:** los seis barras permiten cosas que un cuatro barras no puede —
detenimientos (*dwell*, el mecanismo se detiene aunque la entrada siga girando),
trayectorias más complejas, y mayores relaciones de retorno rápido.

---

## 8. Ángulo de transmisión y toggle

Estos dos conceptos son de **calidad de diseño**, no de existencia. Un mecanismo
puede cumplir Grashof y aun así ser terrible.

### Ángulo de transmisión $\mu$

**Definición:** el ángulo (agudo) entre el **acoplador** y el **eslabón de salida**.

```
                      B
                      ●
             c      ╱ ┊ ╲                 μ = ángulo en B
        (salida)  ╱   ┊μ  ╲  b            entre BA y BO₄
                ╱     ┊     ╲
            O₄ ●              ● A
```

**Por qué importa:** la fuerza que el acoplador transmite al balancín va **a lo largo
del acoplador** (es un miembro de dos fuerzas, ver [cap. 00](00-prerrequisitos.md#9-estática)).
Esa fuerza se descompone en:

- Componente **útil** (perpendicular al balancín): $F\sin\mu$ → genera par
- Componente **desperdiciada** (a lo largo del balancín): $F\cos\mu$ → solo carga el
  pasador y genera fricción

$$\text{Par de salida} \propto F\,c\,\sin\mu$$

| $\mu$ | Situación |
|---|---|
| $90°$ | **Óptimo** — toda la fuerza es útil |
| $40° \le \mu \le 140°$ | **Aceptable** (criterio de diseño estándar) |
| $\mu \to 0°$ o $180°$ | **Pésimo** — el mecanismo se atasca, los pasadores se sobrecargan |

### Cálculo de $\mu$

Usando la ley de cosenos en el triángulo $A$–$B$–$O_4$, con
$f = |AO_4| = \sqrt{a^2 + d^2 - 2ad\cos\theta_2}$ (la diagonal):

$$\boxed{\ \cos\mu = \frac{b^2 + c^2 - f^2}{2bc}\ }$$

**Los extremos de $\mu$ ocurren en $\theta_2 = 0°$ y $\theta_2 = 180°$**, donde la
diagonal $f$ toma sus valores extremos $f = d - a$ y $f = d + a$:

$$\cos\mu_{1} = \frac{b^2+c^2-(d-a)^2}{2bc} \qquad \cos\mu_{2} = \frac{b^2+c^2-(d+a)^2}{2bc}$$

y $\mu_{\min}$ es el que quede más lejos de 90°.

### Ejemplo maestro

$a=40$, $b=120$, $c=80$, $d=100$, $\theta_2 = 60°$:

$$f = \sqrt{40^2 + 100^2 - 2(40)(100)\cos 60°} = \sqrt{1600+10000-4000} = \sqrt{7600} = 87.178\ \text{mm}$$

$$\cos\mu = \frac{120^2 + 80^2 - 7600}{2(120)(80)} = \frac{14400+6400-7600}{19200} = \frac{13200}{19200} = 0.6875$$

$$\mu = 46.57° \quad\checkmark \text{ (dentro del rango aceptable, aunque no ideal)}$$

**Extremos:**
- $\theta_2 = 0°$: $f = 60$ → $\cos\mu = \frac{14400+6400-3600}{19200} = 0.8958$ → $\mu = 26.4°$ ⚠️
- $\theta_2 = 180°$: $f = 140$ → $\cos\mu = \frac{14400+6400-19600}{19200} = 0.0625$ → $\mu = 86.4°$ ✓

**Conclusión de diseño:** $\mu_{\min} = 26.4°$ está **por debajo de 40°**. Este
mecanismo funciona, pero tiene una zona de mala transmisión cerca de $\theta_2 = 0°$.
Para mejorarlo habría que acortar el bastidor o alargar el balancín.

> Este tipo de conclusión — "cumple Grashof pero tiene mal ángulo de transmisión" —
> es exactamente lo que te van a pedir justificar en un examen de diseño.

### Posiciones de agarrotamiento (toggle)

Ocurren cuando la **manivela y el acoplador quedan colineales**. Hay dos:

- **Extendida:** $|O_2B| = a + b$
- **Plegada:** $|O_2B| = b - a$

```
   EXTENDIDA                        PLEGADA
   O₂ ●───●───────────● B           O₂ ●──●
        A                              A └────────● B
   (a y b alineados, sumando)      (a doblado sobre b)
```

Los ángulos de manivela donde ocurren (ley de cosenos en el triángulo
$O_2$–$O_4$–$B$, donde $|O_2B| = a \pm b$):

$$\boxed{\ \cos\theta_{2,\text{toggle}} = \frac{(a\pm b)^2 + d^2 - c^2}{2\,d\,(a\pm b)}\ }$$

> **⚠️ Cuidado con el signo en el caso plegado.** La cantidad $(a-b)$ suele ser
> **negativa** (el acoplador casi siempre es más largo que la manivela). **No le
> pongas valor absoluto**: déjala negativa y la fórmula te da el cuadrante correcto
> automáticamente. Si pones $|b-a|$, obtienes un ángulo espejeado y el rango de
> oscilación del balancín te sale mal.
>
> Físicamente: cuando $b > a$, el punto $B$ queda del **lado opuesto** de $O_2$
> respecto a la manivela (el acoplador se dobla hacia atrás y pasa de largo), por
> eso el ángulo se corre 180°.

**Consecuencias:**

1. En el toggle, el **balancín llega a su posición extrema** (invierte el sentido de
   giro). Por eso el ángulo de oscilación del balancín se calcula con las posiciones
   de toggle.
2. La **ventaja mecánica tiende a infinito** ahí (el mecanismo puede ejercer fuerza
   enorme). Se aprovecha en **prensas de rodillera, alicates de presión, pinzas de
   soldadura por puntos**.
3. Es una **singularidad**: matemáticamente, $\Delta = bc\sin(\theta_3-\theta_4) = 0$
   en el análisis de velocidad ([cap. 00](00-prerrequisitos.md#8-sistemas-lineales-y-regla-de-cramer)).
4. **No puedes conducir el mecanismo desde el eslabón que está en toggle.** Si
   pusieras el motor en el eslabón 4 y este llega a su extremo, no arranca.

> **Conexión con Mecatrónica:** un actuador lineal montado de forma que llegue a
> toggle en el extremo de carrera es un error de diseño clásico — el sistema se
> vuelve incontrolable ahí. Pero *aprovechado a propósito*, es cómo funcionan las
> pinzas de soldadura robóticas: alta fuerza de sujeción con un actuador pequeño.

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | Contar una junta múltiple de 3 eslabones como 1 junta | Son **2** juntas: $(n-1)$ |
| 2 | Olvidar el bastidor al contar $L$ | El bastidor **sí** cuenta en $L$ |
| 3 | Aplicar Grashof a algo que no es un cuatro barras | Grashof **solo** aplica al cuatro barras |
| 4 | Decir "$S$ es la manivela" siempre | Depende de dónde esté $S$; si $S$ es el bastidor es doble manivela |
| 5 | Reportar $M=2$ en una leva con rodillo sin explicar | Menciona el **GDL redundante** del rodillo |
| 6 | Confundir el ángulo de transmisión con el ángulo del acoplador $\theta_3$ | $\mu$ es entre acoplador y **salida**, no respecto a $x$ |
| 7 | Creer que Grashof garantiza buen mecanismo | Grashof solo dice que gira; $\mu$ dice si sirve |
| 8 | Aplicar Kutzbach ciegamente en un paralelogramo | Verifica físicamente; declara la paradoja |

---

## Problemas

### P1.1
Calcula los GDL de un mecanismo con 8 eslabones, 9 juntas de pasador simples y 1
junta múltiple donde concurren 3 eslabones.

<details><summary>Solución</summary>

La junta múltiple de 3 eslabones cuenta como $3-1 = 2$ juntas.
$J_1 = 9 + 2 = 11$, $L = 8$, $J_2 = 0$.
$$M = 3(8-1) - 2(11) = 21 - 22 = -1$$
Estructura **hiperestática** (precargada). No se mueve y además tiene esfuerzos
internos por el ensamble.
</details>

### P1.2
Un cuatro barras tiene eslabones de 25, 60, 80 y 105 mm. (a) ¿Es Grashof?
(b) Si el eslabón de 105 mm es el bastidor, ¿qué tipo de mecanismo es?
(c) ¿Y si el bastidor es el de 25 mm?

<details><summary>Solución</summary>

(a) $S = 25$, $L = 105$, $P = 60$, $Q = 80$.
$S+L = 130$, $P+Q = 140$. $130 < 140$ → **Grashof clase I** ✓

(b) $S = 25$ no es el bastidor; es adyacente al bastidor (o el acoplador). Si el
bastidor es 105 y el de 25 está unido a él → **manivela–balancín**, donde el
eslabón de 25 mm es la manivela.

(c) Si $S = 25$ es el bastidor → **doble manivela** (*drag link*): ambos eslabones
unidos a tierra dan vuelta completa.
</details>

### P1.3
Demuestra que no existe un mecanismo plano de 5 eslabones con solo juntas de
revoluta y $M = 1$.

<details><summary>Solución</summary>

$M = 3(L-1) - 2J = 1$ con $L = 5$:
$$1 = 3(4) - 2J \Rightarrow 2J = 11 \Rightarrow J = 5.5$$
No entero → **imposible**. En general $J = (3L-4)/2$ requiere $L$ par. Por eso
los mecanismos de un GDL con solo revolutas tienen 4, 6, 8, ... eslabones.
</details>

### P1.4
Para el ejemplo maestro ($a=40$, $b=120$, $c=80$, $d=100$), encuentra los dos
ángulos $\theta_2$ de agarrotamiento y el ángulo total de oscilación del balancín.

<details><summary>Solución</summary>

**Toggle extendido** ($a+b = +160$):
$$\cos\theta_2 = \frac{160^2 + 100^2 - 80^2}{2(100)(160)} = \frac{25600+10000-6400}{32000} = \frac{29200}{32000} = 0.9125$$
$$\theta_2 = \pm 24.147°$$

**Toggle plegado** ($a-b = 40-120 = \mathbf{-80}$, ¡negativo!):
$$\cos\theta_2 = \frac{(-80)^2 + 100^2 - 80^2}{2(100)(-80)} = \frac{6400+10000-6400}{-16000} = \frac{10000}{-16000} = -0.625$$
$$\theta_2 = \pm 128.682°$$

*(Si hubieras usado $|b-a| = +80$ te habría dado $+0.625 \Rightarrow 51.3°$, que es
el resultado espejeado — el error que advierte la nota de arriba.)*

**Ubicación de $B$ y ángulos del balancín.** En el toggle, $B$ está sobre la línea
de la manivela: $B = (a\pm b)\,e^{j\theta_2}$.

| Caso | $\theta_2$ | $B$ (mm) | $\theta_4$ |
|---|---|---|---|
| Extendido | $+24.147°$ | $(146.00,\ 65.45)$ | $54.900°$ |
| Plegado | $-128.682°$ | $(50.00,\ 62.45)$ | $128.682°$ |

(Verificación: $|B - O_4| = 80 = c$ en ambos ✓)

Estos dos son los toggles de la **rama abierta** (la del ejemplo maestro). Los otros
dos signos ($\theta_2 = -24.147°$ y $+128.682°$) corresponden a la rama cruzada.

**Oscilación del balancín:** $128.682° - 54.900° = \boxed{73.78°}$

Confirmado con barrido numérico completo de $\theta_2 \in [0°, 360°)$: en la rama
abierta $\theta_4$ va exactamente de $54.900°$ a $128.682°$, y en ambos extremos se
verifica $\theta_3 = \theta_2$ (extendido) y $\theta_3 = \theta_2 - 180°$ (plegado),
que es la definición de agarrotamiento. ✓
</details>

### P1.5
Un mecanismo de leva de disco con seguidor de **cara plana** oscilante. Cuenta $L$,
$J_1$, $J_2$ y calcula $M$.

<details><summary>Solución</summary>

$L = 3$: bastidor (1), leva (2), seguidor oscilante (3).
$J_1 = 2$: revoluta leva–bastidor, revoluta seguidor–bastidor.
$J_2 = 1$: contacto leva–cara plana (rueda y desliza).
$$M = 3(3-1) - 2(2) - 1 = 6 - 4 - 1 = \boxed{1}$$
Sin rodillo no hay GDL redundante. ✓
</details>

---

**Anterior:** [00 — Prerrequisitos](00-prerrequisitos.md) · **Siguiente:** [02 — Análisis de posición](02-posicion.md)
