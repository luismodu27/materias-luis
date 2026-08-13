# Módulo 00 — Prerrequisitos explicados desde cero

> **Por qué existe este módulo.** En Electrónica Digital los profesores dan por
> hecho cosas de Análisis de Circuitos, Electromagnetismo, Química, Programación y
> Metrología. Aquí está todo eso re-explicado desde cero, **solo lo que realmente se
> usa**, sin suponer que te acuerdas. Si algo ya lo dominas, salta a la siguiente
> sección: el módulo está diseñado para leerse en desorden.

---

## Índice del módulo

1. [Carga, voltaje y corriente](#1-carga-voltaje-y-corriente)
2. [Ley de Ohm y potencia](#2-ley-de-ohm-y-potencia)
3. [Serie, paralelo y divisor de voltaje](#3-serie-paralelo-y-divisor-de-voltaje)
4. [El capacitor y el transitorio RC](#4-el-capacitor-y-el-transitorio-rc)
5. [Semiconductores: por qué existe el transistor](#5-semiconductores-por-qué-existe-el-transistor)
6. [El transistor como interruptor](#6-el-transistor-como-interruptor)
7. [Lógica de programación = lógica digital](#7-lógica-de-programación--lógica-digital)
8. [Potencias de 2 y logaritmo base 2](#8-potencias-de-2-y-logaritmo-base-2)
9. [Instrumentación: multímetro, osciloscopio, generador](#9-instrumentación)
10. [Señal analógica vs. señal digital](#10-señal-analógica-vs-señal-digital)

---

## 1. Carga, voltaje y corriente

### Idea central
La electricidad es **carga eléctrica moviéndose**. El *voltaje* es lo que empuja, la
*corriente* es cuánto se mueve, y la *resistencia* es qué tanto estorba el camino.

### Desarrollo

**Carga (Q).** Se mide en coulombs (C). Un electrón tiene una carga de
−1.602×10⁻¹⁹ C. En electrónica digital nunca vas a contar electrones, pero necesitas
saber que existen porque el capacitor (sección 4) **almacena carga**, y eso explica
por qué los circuitos digitales tienen retardos.

**Corriente (I).** Es carga por unidad de tiempo:

```
I = Q / t        [amperes]  =  [coulombs / segundo]
```

Si por un cable pasa 1 coulomb cada segundo, circula 1 ampere. En digital trabajamos
con **miliamperes (mA)** y **microamperes (µA)**:

```
1 A = 1000 mA = 1 000 000 µA
```

Un LED común consume ~15 mA. Una entrada de un chip CMOS consume ~0.001 µA. Esa
diferencia de 7 órdenes de magnitud es la razón de ser de toda la sección de
*fan-out* en el módulo 06.

**Voltaje (V).** Es la **diferencia de energía potencial por unidad de carga** entre
dos puntos. La analogía que sí funciona:

```
        Circuito eléctrico          Sistema hidráulico
        ------------------          ------------------
        Voltaje  (V)          ←→    Presión / altura del agua
        Corriente (I)         ←→    Caudal (litros por segundo)
        Resistencia (R)       ←→    Estrechez de la tubería
        Capacitor (C)         ←→    Tinaco (almacena)
```

**Punto crítico que casi nadie explica:** el voltaje **siempre** es entre dos puntos.
Cuando dices "este pin está en 5 V" en realidad dices "hay 5 V entre este pin y la
tierra (GND)". Por eso **todos los circuitos digitales necesitan una tierra común**.

> ### ⚠️ El error #1 del laboratorio
> Armas un circuito con dos fuentes distintas (por ejemplo, un Arduino y una fuente
> externa) y no conectas sus tierras entre sí. El circuito "no funciona" y no sabes
> por qué. **Siempre une las tierras.** Es el error más frecuente en la práctica.

### En digital solo hay dos voltajes que importan
Toda la Electrónica Digital se reduce a que un cable esté cerca de dos valores:

```
   5 V  ──────  se interpreta como  →  1  (ALTO, HIGH, verdadero, SET)
   0 V  ──────  se interpreta como  →  0  (BAJO, LOW, falso, RESET)
```

(En sistemas modernos son 3.3 V, 1.8 V o 1.2 V en lugar de 5 V. El módulo 06 explica
exactamente dónde están las fronteras y qué pasa con los valores intermedios.)

---

## 2. Ley de Ohm y potencia

### Idea central
Voltaje, corriente y resistencia están amarrados por una sola ecuación. Si conoces
dos, sabes la tercera.

### Desarrollo

```
V = I · R
```

Despejada de las tres formas:

```
V = I · R          I = V / R          R = V / I
```

**Potencia (P):** energía por segundo, en watts.

```
P = V · I          P = I² · R          P = V² / R
```

### Ejemplo resuelto A — La resistencia del LED (lo vas a hacer 100 veces)

Quieres encender un LED rojo desde una salida digital de 5 V. El LED, cuando conduce,
tiene una **caída de voltaje fija** de ≈ 2 V (esto es propiedad del diodo, no obedece
Ohm) y quieres que le pasen 15 mA.

```
Paso 1 — ¿Cuánto voltaje "sobra" para la resistencia?
         V_R = V_fuente − V_LED = 5 V − 2 V = 3 V

Paso 2 — Ley de Ohm sobre la resistencia (por ella pasan los mismos 15 mA,
         porque están en serie):
         R = V_R / I = 3 V / 0.015 A = 200 Ω

Paso 3 — Valor comercial más cercano hacia arriba: 220 Ω
         (o 330 Ω si quieres más margen; el LED brilla un poco menos)

Paso 4 — Verificación de potencia:
         P = I² · R = (0.015)² × 220 = 0.0495 W ≈ 50 mW
         Una resistencia de 1/4 W (250 mW) sobra. ✔
```

**Por qué importa en digital:** si te saltas la resistencia, el LED pide una corriente
enorme y **quemas la salida del chip**, que típicamente aguanta 20–25 mA.

### Ejemplo resuelto B — Resistencia de pull-up

Un botón conectado a la entrada de un chip digital necesita una **resistencia de
pull-up** de 10 kΩ. ¿Cuánta corriente circula cuando presionas el botón?

```
Cuando el botón se presiona, conecta la entrada a GND, y la resistencia
queda entre 5 V y 0 V:

I = V / R = 5 V / 10 000 Ω = 0.0005 A = 0.5 mA          Despreciable ✔

P = V² / R = 25 / 10000 = 2.5 mW                        Despreciable ✔
```

Por eso 10 kΩ es el valor estándar: suficientemente pequeño para imponer el nivel
alto, suficientemente grande para no desperdiciar corriente. El diagrama y la
explicación completa están en el módulo 06.

---

## 3. Serie, paralelo y divisor de voltaje

### Serie
Los elementos comparten **la misma corriente**. Los voltajes se suman.

```
     ┌──[R1]──[R2]──┐
   5V│              │GND

   R_total = R1 + R2
   I es la misma en ambas
   V1 + V2 = 5 V
```

### Paralelo
Los elementos comparten **el mismo voltaje**. Las corrientes se suman.

```
     ┌──[R1]──┐
   5V│        │GND
     └──[R2]──┘

   1/R_total = 1/R1 + 1/R2      →  para dos:  R_total = (R1·R2)/(R1+R2)
   V es el mismo en ambas
   I1 + I2 = I_total
```

### Divisor de voltaje — la fórmula que más vas a usar

```
      Vin
       │
      [R1]
       │
       ├───── Vout
      [R2]
       │
      GND

                 R2
   Vout = Vin · ──────
                R1 + R2
```

**Deducción en 3 líneas** (para que no la memorices ciegamente):

1. Están en serie ⇒ la misma corriente: `I = Vin / (R1 + R2)`
2. `Vout` es el voltaje sobre R2: `Vout = I · R2`
3. Sustituyendo: `Vout = Vin · R2 / (R1 + R2)` ✔

### Para qué lo usas en Electrónica Digital
- **Bajar 5 V a 3.3 V** para conectar un chip de 5 V a uno de 3.3 V (módulo 06).
- Entender por qué una entrada "flotante" (sin conectar) toma valores aleatorios.
- La escalera R-2R de un DAC (módulo 12) es literalmente divisores de voltaje
  encadenados.

### Ejemplo resuelto — Adaptar 5 V a 3.3 V

```
Quieres Vout = 3.3 V cuando Vin = 5 V.

3.3 = 5 · R2/(R1+R2)
0.66 = R2/(R1+R2)
0.66·R1 + 0.66·R2 = R2
0.66·R1 = 0.34·R2
R2/R1 = 1.94  ≈ 2

Solución práctica:  R1 = 1 kΩ,  R2 = 2 kΩ  →  Vout = 5 · 2/3 = 3.33 V ✔
(Valores comerciales típicos: R1 = 1 kΩ, R2 = 2 kΩ, o 1.8 kΩ + 3.3 kΩ)
```

---

## 4. El capacitor y el transitorio RC

> Esta es la sección que **explica por qué los circuitos digitales tienen límite de
> velocidad**. Si la entiendes, entiendes el 80 % de los problemas reales.

### Idea central
Un capacitor almacena carga. **No puede cambiar su voltaje instantáneamente**, y por
eso las señales digitales no son cuadrados perfectos, sino que suben y bajan con una
curva. Esa curva es el límite de velocidad de todo circuito digital.

### Desarrollo

Un capacitor son dos placas conductoras separadas por un aislante. Su ecuación
fundamental:

```
Q = C · V          [coulombs] = [farads] × [volts]
```

Derivando respecto al tiempo (única derivada de toda la guía, y aquí está su
significado en palabras):

```
      dQ         dV
 I = ────  = C · ────
      dt          dt
```

**Traducción a español:** la corriente que entra a un capacitor es proporcional a
**qué tan rápido cambia su voltaje**. Consecuencias directas:

- Si el voltaje no cambia (`dV/dt = 0`), no circula corriente → **en DC el capacitor
  es un circuito abierto**.
- Para cambiar el voltaje muy rápido harías falta corriente infinita → **imposible**.
  Por eso las transiciones digitales tardan.

### El circuito RC — la curva que gobierna todo

```
        R
  5V ──[███]──┬──── Vc
              │
             ═╪═ C
              │
             GND
```

Al cerrar el interruptor, el capacitor se carga siguiendo:

```
                    ( 1 − e^(−t/RC) )
  Vc(t) = V_final ·

  donde  τ = R · C   se llama CONSTANTE DE TIEMPO   [segundos]
```

Y al descargarse:

```
  Vc(t) = V_inicial · e^(−t/RC)
```

**No necesitas resolver la ecuación diferencial.** Necesitas esta tabla, que sí se
memoriza:

| Tiempo transcurrido | % del valor final alcanzado |
|---|---|
| 1τ | 63.2 % |
| 2τ | 86.5 % |
| 3τ | 95.0 % |
| 4τ | 98.2 % |
| **5τ** | **99.3 % → se considera "ya cargado"** |

### Ejemplo resuelto — Antirrebote (debounce) de un botón

Cuando presionas un push-button, los contactos metálicos **rebotan** físicamente
durante 1–10 ms, generando decenas de pulsos falsos. Un contador digital contaría 30
en vez de 1. Solución: un filtro RC.

```
Quieres filtrar rebotes de hasta 10 ms.
Regla práctica: τ debe ser del orden de 10 ms.

  τ = R · C = 10 ms = 0.01 s

  Eliges C = 1 µF = 1×10⁻⁶ F

  R = τ / C = 0.01 / 1×10⁻⁶ = 10 000 Ω = 10 kΩ   ✔

Circuito:
                 10 kΩ
      5V ────────[███]───┬──────► a la entrada del chip
                         │
      botón ─────────────┤
        │               ═╪═ 1 µF
       GND               │
                        GND

El capacitor "suaviza" los rebotes. Para que quede perfectamente cuadrada,
la señal pasa después por un Schmitt trigger (74HC14) — ver módulo 06.
```

### Ejemplo resuelto — Por qué un circuito digital tiene velocidad máxima

Toda entrada de un chip tiene una **capacitancia parásita** (típicamente 5 pF) y toda
salida una **resistencia interna** (típicamente 100 Ω).

```
Una salida maneja 8 entradas:
  C_total = 8 × 5 pF = 40 pF = 40×10⁻¹² F
  R_salida = 100 Ω

  τ = 100 × 40×10⁻¹² = 4×10⁻⁹ s = 4 ns

  Tiempo para llegar a nivel válido ≈ 3τ = 12 ns

  Frecuencia máxima ≈ 1 / (2 × 12 ns) ≈ 41 MHz
```

**Conclusión que se pregunta en examen:** entre más entradas conectas a una salida,
más lento va el circuito. Ese es el fundamento físico del *fan-out* (módulo 06).

---

## 5. Semiconductores: por qué existe el transistor

> Lo viste de refilón en Química y en Ciencia e Ingeniería de Materiales. Aquí está lo
> mínimo indispensable, sin física cuántica.

### Idea central
El silicio no es ni conductor ni aislante. Ensuciándolo a propósito con otros átomos
("dopado") puedes controlar si conduce o no. Eso permite hacer un **interruptor sin
partes móviles**, que es el ladrillo de todo lo digital.

### Desarrollo

**Silicio puro (Si).** Tiene 4 electrones de valencia. Cada átomo comparte sus 4
electrones con 4 vecinos formando una red cristalina perfecta. No sobran electrones
libres → **no conduce bien**.

**Dopado tipo N (negativo).** Le agregas átomos de fósforo o arsénico, que tienen
**5** electrones de valencia. Cuatro forman enlaces; **sobra uno**, que queda libre
para moverse.

```
  Si   Si   Si          Portadores mayoritarios: ELECTRONES (carga negativa)
  Si   [P]  Si   ← el fósforo aporta un electrón extra ●
  Si   Si   Si
```

**Dopado tipo P (positivo).** Le agregas boro o galio, con **3** electrones de
valencia. **Falta uno** para completar el enlace: queda un "hueco" que se comporta
como una carga positiva móvil.

```
  Si   Si   Si          Portadores mayoritarios: HUECOS (carga positiva)
  Si   [B]  Si   ← al boro le falta un electrón ○
  Si   Si   Si
```

**La unión PN (un diodo).** Al juntar material P con material N, los electrones del
lado N se cruzan a llenar huecos del lado P. Eso crea una zona sin portadores libres
(*zona de deplexión*) que actúa como barrera. Resultado:

```
  Corriente en un sentido  →  SÍ pasa (polarización directa, cae ~0.7 V)
  Corriente en el otro     →  NO pasa (polarización inversa)
```

Eso es un **diodo**: una válvula de una sola dirección. Y el LED es un diodo que
además emite luz al conducir (por eso la resistencia limitadora de la sección 2).

### Por qué esto te importa
1. Explica los **0.7 V** que se pierden en cada unión (aparecen en la lógica TTL).
2. Explica el **MOSFET**, que es lo que hay literalmente dentro de todos los chips
   digitales que vas a usar.
3. Explica por qué los chips tienen **temperatura máxima**: el calor genera pares
   electrón-hueco espontáneos y arruina el control.

---

## 6. El transistor como interruptor

### Idea central
En electrónica **analógica** el transistor se usa como amplificador (lo verás en
Electrónica Analógica, tu otra materia de este semestre). En electrónica **digital**
solo se usa de dos maneras: **totalmente encendido** o **totalmente apagado**. Nada
en medio. Es un interruptor controlado por voltaje.

### El MOSFET (el que realmente está dentro de los chips)

Tiene 3 terminales: **Compuerta (G)**, **Drenaje (D)** y **Fuente (S)**.

```
   MOSFET canal N (NMOS)                MOSFET canal P (PMOS)
                                        
        D  (drain)                            S
        │                                     │
   G ──┤                               G ──○─┤
        │                                     │
        S  (source) → a GND                   D
        
   G en ALTO (5V)  →  CONDUCE            G en BAJO (0V)  →  CONDUCE
   G en BAJO (0V)  →  NO conduce         G en ALTO (5V)  →  NO conduce
   
   (Se comporta como el interruptor de una lámpara,
    solo que el "dedo" que lo acciona es un voltaje.)
```

**Nota clave:** la compuerta (G) está **aislada eléctricamente** del resto por una
capa de óxido de silicio. Es literalmente un capacitor. Consecuencias:

- No consume corriente en estado estable → **CMOS consume casi 0 en reposo**.
- Sí consume corriente al conmutar (hay que cargar ese capacitor) → **el consumo de
  un chip CMOS es proporcional a la frecuencia de reloj**. Por eso tu laptop se
  calienta más cuando trabaja rápido.

### El inversor CMOS — el circuito más importante de la electrónica moderna

Combinando un PMOS arriba y un NMOS abajo obtienes un **NOT** perfecto:

```
              VDD (5V)
               │
              ┌┴┐
        ┌─────┤ │ PMOS
        │     └┬┘
   A ───┤      ├───── Y = A'
        │     ┌┴┐
        └─────┤ │ NMOS
              └┬┘
               │
              GND

   A = 0  →  PMOS conduce, NMOS abierto  →  Y conectado a VDD  →  Y = 1  ✔
   A = 1  →  PMOS abierto, NMOS conduce  →  Y conectado a GND  →  Y = 0  ✔

   En AMBOS estados estables, solo UNO conduce: nunca hay camino directo
   de VDD a GND  →  consumo estático ≈ 0.  Esa es la genialidad de CMOS.
```

Todo lo que verás en esta materia —compuertas, flip-flops, memorias, un procesador
completo— está construido con miles de millones de copias de ese patrón.

### El transistor BJT como interruptor (para manejar cargas)

Cuando necesites que una salida digital encienda un motor, un relevador o una tira de
LEDs (más de 20 mA), la salida del chip **no aguanta**. Usas un BJT:

```
                        +12V
                          │
                       [carga]  (motor, relevador, LEDs)
                          │
                          │  C
   salida     1 kΩ        ├─┘
   digital ──[███]────────┤  BJT NPN (2N2222, BC547)
   (5V/0V)              B ├─┐
                          │  E
                         GND

   Salida = 1 (5V)  →  circula corriente por la base  →  transistor SATURADO
                       → la carga se enciende
   Salida = 0 (0V)  →  sin corriente de base          →  transistor en CORTE
                       → la carga se apaga
```

**Cálculo de la resistencia de base** (te lo van a pedir en el proyecto final):

```
Supón: carga que consume I_C = 100 mA,  transistor con β (ganancia) = 100

Paso 1 — Corriente de base mínima:   I_B = I_C / β = 100/100 = 1 mA
Paso 2 — Sobredimensiona ×3 para garantizar saturación:  I_B = 3 mA
Paso 3 — Voltaje sobre la resistencia:  V_R = 5 V − 0.7 V = 4.3 V
         (los 0.7 V son la unión base-emisor, sección 5)
Paso 4 — R_B = 4.3 / 0.003 = 1433 Ω  →  usa 1 kΩ  ✔
```

> ### ⚠️ Si manejas un motor o relevador: pon el diodo de retorno
> Una bobina almacena energía en su campo magnético (Electromagnetismo). Al apagarla,
> esa energía genera un pico de voltaje inverso de cientos de volts que **destruye el
> transistor**. Se resuelve con un diodo (1N4007) en paralelo con la carga, en
> **polarización inversa** (cátodo hacia +V). Se llama *diodo de rueda libre* o
> *flyback*. Nunca lo omitas.

---

## 7. Lógica de programación = lógica digital

### Idea central
Lo que en Programación Básica escribiste como `if (a && b)`, en Electrónica Digital
es **un pedazo de silicio**. Es exactamente la misma álgebra, expresada en hardware
en vez de en software.

### La tabla de equivalencias

| Programación Básica | Electrónica Digital | Símbolo algebraico |
|---|---|---|
| `a && b` / `AND` | Compuerta AND | `A · B` |
| `a \|\| b` / `OR` | Compuerta OR | `A + B` |
| `!a` / `NOT` | Compuerta NOT (inversor) | `A'` |
| `a ^ b` / `XOR` | Compuerta XOR | `A ⊕ B` |
| `true` / `1` | 5 V (nivel ALTO) | `1` |
| `false` / `0` | 0 V (nivel BAJO) | `0` |
| Variable booleana | Un cable | `A` |
| Una función que devuelve bool | Un circuito combinacional | `F(A,B,C)` |
| Una variable que guarda estado | Un flip-flop | `Q` |

### La diferencia conceptual que sí debes entender

```
SOFTWARE                              HARDWARE DIGITAL
--------                              ----------------
Se ejecuta línea por línea            TODO ocurre al mismo tiempo
(secuencial)                          (concurrente / paralelo)

if (a && b) x = 1;                    El AND está evaluando SIEMPRE.
else       x = 0;                     No "espera su turno".

Si tienes 100 condiciones,            Si tienes 100 compuertas,
tardas 100 veces más.                 tardan lo mismo que una.
```

Esta diferencia es **la razón de ser del hardware digital**: paralelismo real. Y es
lo que más cuesta al empezar VHDL (módulo 11), porque el código *parece* un programa
pero describe circuitos que operan simultáneamente.

### El ejercicio mental que aclara todo

En programación escribirías:

```c
int mayoria(int a, int b, int c) {
    return (a && b) || (a && c) || (b && c);
}
```

En digital eso es exactamente:

```
F = A·B + A·C + B·C

           ┌─────┐
   A ──┬───┤ AND ├──┐
   B ──┼─┬─┤     │  │   ┌────┐
       │ │ └─────┘  ├───┤    │
       │ │ ┌─────┐  │   │ OR ├─── F
   A ──┘ │ │ AND ├──┤   │    │
   C ──┬─┼─┤     │  │   └────┘
       │ │ └─────┘  │
       │ │ ┌─────┐  │
   B ──┘ └─┤ AND ├──┘
   C ──────┤     │
           └─────┘
```

Mismo resultado, misma álgebra. Solo que aquí es físico, funciona en nanosegundos y
no necesita procesador. Este circuito concreto (**votador por mayoría**) se usa de
verdad en sistemas críticos: tres sensores redundantes y se toma lo que digan dos.

---

## 8. Potencias de 2 y logaritmo base 2

### Idea central
Todo en digital se cuenta en potencias de 2. Memorizar hasta 2¹⁶ te ahorra tiempo en
cada examen.

### Tabla que debes memorizar

| n | 2ⁿ | Se lee como |
|---|---|---|
| 0 | 1 | |
| 1 | 2 | |
| 2 | 4 | |
| 3 | 8 | |
| 4 | 16 | 1 dígito hex |
| 5 | 32 | |
| 6 | 64 | |
| 7 | 128 | |
| 8 | **256** | 1 byte completo |
| 9 | 512 | |
| 10 | **1024** | 1 K |
| 12 | 4096 | 4 K |
| 16 | **65 536** | 64 K |
| 20 | 1 048 576 | 1 M |
| 24 | 16 777 216 | 16 M (colores RGB) |
| 32 | 4 294 967 296 | 4 G |

### Las dos preguntas que siempre aparecen

**Pregunta tipo A: "Con n bits, ¿cuántas combinaciones tengo?"**
```
Combinaciones = 2ⁿ
Con 4 bits → 2⁴ = 16 combinaciones (de 0000 a 1111, o sea 0 a 15)
```

**Pregunta tipo B: "Para representar N valores, ¿cuántos bits necesito?"**
```
n = ⌈log₂(N)⌉      (techo: siempre se redondea HACIA ARRIBA)

Ejemplo: quiero representar 100 valores distintos
         log₂(100) = ln(100)/ln(2) = 4.605/0.693 = 6.64
         ⌈6.64⌉ = 7 bits

Verificación:  2⁶ = 64  < 100  ✘  (no alcanza)
               2⁷ = 128 ≥ 100  ✔  (sí alcanza)
```

**Truco sin calculadora:** cuenta hacia arriba en la tabla hasta pasarte.
«¿100 valores? 64 no alcanza, 128 sí → **7 bits**.»

**Cambio de base para logaritmos** (por si la calculadora solo tiene `log` y `ln`):
```
log₂(x) = log₁₀(x) / log₁₀(2) = log₁₀(x) / 0.30103
log₂(x) = ln(x) / ln(2)       = ln(x) / 0.6931
```

---

## 9. Instrumentación

> De Metrología y Normalización. Aquí solo lo que usarás en el laboratorio de digital.

### Multímetro

| Medición | Cómo se conecta | Cuidado |
|---|---|---|
| **Voltaje (DC)** | En **paralelo** con el elemento | Punta negra a GND, roja al punto |
| **Corriente** | En **serie** (hay que abrir el circuito) | Cambiar el cable de puerto; si lo dejas en A y mides voltaje, **fundes el fusible** |
| **Resistencia** | Componente **desconectado** del circuito | Con el circuito energizado la lectura es basura |
| **Continuidad** | Pitido si R ≈ 0 | El mejor amigo para encontrar cables rotos en el protoboard |

**Uso #1 en digital:** verificar que un pin realmente está en 5 V o en 0 V, y no
"flotando" en 2.4 V (que es lo que ocurre en una entrada sin conectar y causa
comportamiento aleatorio).

### Osciloscopio
Es lo que te permite **ver la señal en el tiempo**. Imprescindible en digital.

```
Controles que sí importan:
  VOLTS/DIV   → escala vertical.  Ej: 2 V/div, y la señal ocupa 2.5 divisiones
                                      → amplitud = 5 V
  TIME/DIV    → escala horizontal. Ej: 1 µs/div, y un ciclo ocupa 4 divisiones
                                      → T = 4 µs → f = 1/T = 250 kHz
  TRIGGER     → sincroniza la imagen. Si la señal "se corre" en la pantalla,
                es que el trigger está mal ajustado. Ponlo en flanco de subida
                y a la mitad de la amplitud.
  ACOPLE      → siempre DC en digital (AC te quitaría el nivel de referencia)
```

**Qué buscas con el osciloscopio en esta materia:**

- Medir el **período** y sacar la frecuencia del reloj: `f = 1/T`
- Ver el **tiempo de subida** (efecto RC de la sección 4)
- Detectar **glitches**: pulsos parásitos de nanosegundos que causan errores
  intermitentes (módulo 03, sección de *hazards*)
- Verificar el **ciclo de trabajo** de un PWM: `D = t_alto / T × 100 %`

### Generador de funciones
Genera la señal de reloj para probar contadores y flip-flops. En digital usas onda
**cuadrada**, con offset ajustado para que oscile entre 0 V y 5 V (no entre −2.5 V y
+2.5 V, eso dañaría el chip).

**Alternativa barata:** un temporizador `555` en configuración astable te da un reloj
sin necesidad de generador. Está en la práctica 7 del módulo 13.

---

## 10. Señal analógica vs. señal digital

### La distinción fundamental de toda la materia

```
ANALÓGICA                              DIGITAL
---------                              -------
Infinitos valores posibles             Solo 2 valores válidos
     ╱╲    ╱╲                          ┌──┐  ┌──┐  ┌─
    ╱  ╲  ╱  ╲                         │  │  │  │  │
   ╱    ╲╱    ╲                     ───┘  └──┘  └──┘

El ruido se acumula y degrada          El ruido se elimina en cada etapa
irreversiblemente                      (mientras no cruce el umbral)

Un cassette copiado 10 veces           Un archivo copiado 10 000 veces
suena horrible                         es idéntico al original
```

### Por qué digital ganó — la razón técnica

Supón que a la señal se le suma ruido de 0.8 V:

```
ANALÓGICA:  querías transmitir 3.20 V, llega 4.00 V.
            El receptor no tiene forma de saber cuál era el original. Dato perdido.

DIGITAL:    querías transmitir 5 V ("1"), llega 4.2 V.
            El receptor pregunta: "¿está por encima de 2.0 V?" → SÍ → es un 1.
            REGENERA una señal limpia de 5.00 V.
            El ruido desapareció por completo. ✔
```

Eso se llama **margen de ruido** y es la propiedad que hace posible las computadoras,
el internet y los celulares. Se cuantifica formalmente en el módulo 06.

### El precio que se paga
La conversión analógico→digital **pierde información** (cuantización) y **necesita
muestrear suficientemente rápido** (teorema de Nyquist). Eso lo cubre completo el
módulo 12.

---

## ✅ Checklist del módulo 00

Márcalo solo si puedes hacerlo **sin ver los apuntes**:

- [ ] Explicar con la analogía hidráulica qué son voltaje, corriente y resistencia
- [ ] Calcular la resistencia limitadora de un LED
- [ ] Aplicar la fórmula del divisor de voltaje y deducirla
- [ ] Decir qué es τ = RC y qué porcentaje se alcanza en 1τ y en 5τ
- [ ] Explicar por qué un capacitor limita la velocidad de un circuito digital
- [ ] Distinguir material tipo N de tipo P
- [ ] Dibujar el inversor CMOS y explicar por qué no consume en reposo
- [ ] Calcular la resistencia de base de un BJT para manejar una carga
- [ ] Traducir `if (a && !b)` a una expresión booleana
- [ ] Decir de memoria 2⁸, 2¹⁰ y 2¹⁶
- [ ] Calcular cuántos bits se necesitan para N valores
- [ ] Sacar la frecuencia de una señal a partir de la pantalla de un osciloscopio

Si fallaste 3 o más, **regresa a esas secciones antes del módulo 01**. Todo lo que
viene se apoya en esto.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto de este módulo | Módulo donde reaparece |
|---|---|
| Divisor de voltaje | 06 (niveles lógicos), 12 (escalera R-2R del DAC) |
| Transitorio RC | 06 (tiempos de propagación), 07 (setup/hold), 13 (antirrebote) |
| Inversor CMOS | 02 (compuertas), 06 (familias lógicas) |
| BJT como interruptor | 13 (prácticas), proyecto final |
| Potencias de 2 | 01 (todo), 10 (memorias), 12 (resolución del ADC) |
| Osciloscopio | 07, 08 (diagramas de tiempo reales) |
| Analógico vs. digital | 12 (ADC/DAC) — y el resto de tu carrera |

**Siguiente:** [`01-sistemas-numericos.md`](01-sistemas-numericos.md)
