# Módulo 04 — Circuitos combinacionales MSI

> **MSI** = *Medium Scale Integration*: bloques de 12 a 100 compuertas ya integrados en
> un chip. En vez de armar cada función con compuertas sueltas, usas estos bloques
> prefabricados. Es como pasar de escribir todo en ensamblador a usar funciones.

---

## Índice
1. [Metodología de diseño combinacional](#1-metodología-de-diseño-combinacional)
2. [Decodificadores](#2-decodificadores)
3. [Codificadores](#3-codificadores)
4. [Multiplexores](#4-multiplexores-mux)
5. [Demultiplexores](#5-demultiplexores)
6. [Comparadores](#6-comparadores)
7. [Display de 7 segmentos](#7-display-de-7-segmentos)
8. [Generador/verificador de paridad](#8-generadorverificador-de-paridad)
9. [Ejercicios](#-ejercicios)

---

## 1. Metodología de diseño combinacional

> Este procedimiento de 7 pasos se usa **en todos los problemas de diseño** de la
> materia. Memorízalo.

```
PASO 1 — Entender el problema y definir entradas y salidas.
         ¿Cuántos bits de entrada? ¿Cuántos de salida?
         ¿Qué significa 1 y qué significa 0 en cada señal?

PASO 2 — Construir la tabla de verdad completa (2ⁿ renglones).
         Marca los don't care si los hay.

PASO 3 — Obtener la expresión canónica (Σm) de cada salida.

PASO 4 — Simplificar (Karnaugh o algebraico) cada salida por separado.

PASO 5 — Elegir la tecnología de implementación:
         compuertas sueltas / NAND / MUX / decodificador / ROM.

PASO 6 — Dibujar el diagrama y contar chips.

PASO 7 — VERIFICAR: simular y comprobar contra la tabla de verdad original.
```

### Ejemplo completo aplicando la metodología

**Problema:** *Diseña un circuito de seguridad para una prensa hidráulica. La prensa
baja (`P=1`) solo si: el operador presiona **ambos** botones (`B1` y `B2`, uno con cada
mano), la guarda de seguridad está cerrada (`G=1`) y **no** hay obstrucción detectada
(`O=1` significa obstrucción).*

```
PASO 1 — Entradas: B1, B2, G, O (4 entradas). Salida: P (1 bit).

PASO 2 — Tabla de verdad (16 renglones). P=1 solo si B1·B2·G·O'
         Por inspección: P = 1 únicamente cuando B1=1, B2=1, G=1, O=0
         → un solo renglón: m14 (1110)

PASO 3 — P = Σm(14) = B1·B2·G·O'

PASO 4 — Ya está mínima (un solo mintérmino).

PASO 5 — Implementación: una AND de 4 entradas + un inversor.
         Con NAND: NAND de 4 entradas + inversor (74LS20 + 7404)

PASO 6 — Diagrama:
         
         B1 ──┐
         B2 ──┤ AND ├─── P
         G  ──┤ (4) │
         O ──[>o]───┘

PASO 7 — Verificación: 
         B1=1,B2=1,G=1,O=0 → P=1 ✔
         B1=1,B2=1,G=1,O=1 → P=0 ✔ (obstrucción detiene)
         B1=1,B2=0,G=1,O=0 → P=0 ✔ (falta una mano)
```

**Nota de ingeniería real:** en un sistema de seguridad verdadero también hay que
detectar si un botón se quedó atascado, y por eso las prensas industriales exigen que
ambos botones se presionen **dentro de una ventana de 0.5 s** — eso ya requiere
lógica secuencial (módulo 09).

---

## 2. Decodificadores

### Idea central
Un decodificador convierte un código binario de `n` bits en `2ⁿ` líneas de salida,
**activando exactamente una**. Es literalmente un generador de mintérminos.

### Decodificador 2 a 4

```
                ┌──────────────┐
       A0 ──────┤              ├────── Y0
       A1 ──────┤   DEC 2:4    ├────── Y1
                │              ├────── Y2
        E ──────┤ (enable)     ├────── Y3
                └──────────────┘
```

| E | A1 | A0 | Y3 | Y2 | Y1 | Y0 |
|---|---|---|---|---|---|---|
| 0 | X | X | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| 1 | 0 | 1 | 0 | 0 | **1** | 0 |
| 1 | 1 | 0 | 0 | **1** | 0 | 0 |
| 1 | 1 | 1 | **1** | 0 | 0 | 0 |

**Las ecuaciones internas son los mintérminos:**
```
Y0 = A1'·A0'·E      ← m0
Y1 = A1'·A0 ·E      ← m1
Y2 = A1 ·A0'·E      ← m2
Y3 = A1 ·A0 ·E      ← m3
```

### El decodificador comercial: 74138 (3 a 8)

Es **el más usado** en la práctica. Tiene salidas **activas en BAJO** y tres entradas
de habilitación.

```
                ┌─────────────┐
        A ──────┤ 1     16 ├── VCC
        B ──────┤ 2     15 ├── Y0'
        C ──────┤ 3   7 14 ├── Y1'
      G2A'──────┤ 4   4 13 ├── Y2'
      G2B'──────┤ 5   1 12 ├── Y3'
        G1──────┤ 6   3 11 ├── Y4'
       Y7'──────┤ 7   8 10 ├── Y5'
       GND──────┤ 8      9 ├── Y6'
                └─────────────┘

Habilitación:  el chip funciona solo si  G1=1  Y  G2A'=0  Y  G2B'=0
               (si no, TODAS las salidas quedan en 1)
```

| G1 | G2A' | G2B' | C | B | A | Salida activa (en 0) |
|---|---|---|---|---|---|---|
| 0 | X | X | X | X | X | ninguna (todas en 1) |
| X | 1 | X | X | X | X | ninguna |
| X | X | 1 | X | X | X | ninguna |
| 1 | 0 | 0 | 0 | 0 | 0 | **Y0'** |
| 1 | 0 | 0 | 0 | 0 | 1 | **Y1'** |
| 1 | 0 | 0 | 0 | 1 | 0 | **Y2'** |
| 1 | 0 | 0 | 0 | 1 | 1 | **Y3'** |
| 1 | 0 | 0 | 1 | 0 | 0 | **Y4'** |
| 1 | 0 | 0 | 1 | 0 | 1 | **Y5'** |
| 1 | 0 | 0 | 1 | 1 | 0 | **Y6'** |
| 1 | 0 | 0 | 1 | 1 | 1 | **Y7'** |

> **⚠️ Cuidado con la nomenclatura de pines:** en el 74138 la entrada `A` es el LSB y
> `C` es el MSB. Muchos alumnos las conectan al revés. Verifica siempre en la hoja de
> datos.

### Implementar funciones lógicas con un decodificador

**Idea clave:** el decodificador genera **todos** los mintérminos. Solo tienes que
sumarlos.

```
Salidas ACTIVAS EN ALTO   →  suma los mintérminos con una compuerta OR
Salidas ACTIVAS EN BAJO   →  suma los mintérminos con una compuerta NAND
                             (por De Morgan: (m1'·m3'·m5')' = m1+m3+m5)
```

### Ejemplo resuelto — Implementar dos funciones con un solo 74138

**`F1(A,B,C) = Σm(0, 2, 5, 7)` y `F2(A,B,C) = Σm(1, 2, 4, 6)`**

```
Conexiones:
   C (MSB) → entrada C del 74138
   B       → entrada B
   A (LSB) → entrada A
   G1 = 1 (a VCC), G2A' = 0, G2B' = 0 (a GND)   → chip habilitado

Como las salidas son activas en bajo, se usan NAND:

   Y0'──┐
   Y2'──┤ NAND ├─── F1 = m0 + m2 + m5 + m7   ✔
   Y5'──┤ (4in)│
   Y7'──┘

   Y1'──┐
   Y2'──┤ NAND ├─── F2 = m1 + m2 + m4 + m6   ✔
   Y4'──┤ (4in)│
   Y6'──┘

Total: 1 chip 74138 + 1 chip 74LS20 (dos NAND de 4 entradas) = 2 chips
       para DOS funciones de 3 variables.
```

**Ventaja de este método:** puedes implementar **cualquier** conjunto de funciones de
las mismas 3 variables con un solo decodificador. Si tuvieras 5 funciones distintas,
seguirías usando un solo 74138.

**Desventaja:** no aprovecha la simplificación. Si la función se simplifica a
`F = A`, usar un decodificador es un desperdicio.

### Expansión: decodificador de 4 a 16 con dos 74138

```
              ┌──────────┐
   A,B,C ─────┤ 74138 #1 ├── Y0'..Y7'      (cubre las direcciones 0-7)
       D ──o──┤ G2A'     │                  D=0 habilita este
              └──────────┘
              
              ┌──────────┐
   A,B,C ─────┤ 74138 #2 ├── Y8'..Y15'     (cubre las direcciones 8-15)
       D ─────┤ G1       │                  D=1 habilita este
              └──────────┘

La entrada D (el bit más significativo) selecciona CUÁL de los dos chips
está activo. Nunca están activos ambos a la vez. ✔
```

**Este es exactamente el mecanismo de decodificación de direcciones de memoria**
(módulo 10).

---

## 3. Codificadores

### Idea central
Es la operación inversa del decodificador: recibe `2ⁿ` líneas (una activa) y produce
el número binario de `n` bits correspondiente.

### Codificador 4 a 2

| D3 | D2 | D1 | D0 | A1 | A0 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |

```
A0 = D1 + D3
A1 = D2 + D3
```

### ⚠️ El problema del codificador simple

```
¿Qué pasa si se activan DOS entradas a la vez?  Ej: D1=1 y D2=1
   A0 = D1 + D3 = 1
   A1 = D2 + D3 = 1
   → salida = 11 = 3   ¡pero nadie presionó D3!  ✘ RESULTADO BASURA

¿Y si NO se activa ninguna?
   → salida = 00, indistinguible de "se activó D0"  ✘ AMBIGUO
```

### La solución: codificador con prioridad

Si hay varias entradas activas, **gana la de mayor índice**. Además se agrega una
salida `V` (válido) que indica si al menos una entrada está activa.

**Tabla del codificador de prioridad 4 a 2:**

| D3 | D2 | D1 | D0 | A1 | A0 | V |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | X | X | **0** |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | X | 0 | 1 | 1 |
| 0 | 1 | X | X | 1 | 0 | 1 |
| 1 | X | X | X | 1 | 1 | 1 |

(`X` = no importa, porque una entrada de mayor prioridad ya ganó)

**Ecuaciones:**
```
A1 = D3 + D2
A0 = D3 + D2'·D1
V  = D3 + D2 + D1 + D0
```

### Chips comerciales
- **74147**: codificador decimal a BCD con prioridad (10 a 4 líneas)
- **74148**: codificador de prioridad de 8 a 3 líneas

### Aplicación real en Mecatrónica

**Sistema de interrupciones:** varios sensores pueden pedir atención al mismo tiempo.
El codificador de prioridad decide cuál atender primero (paro de emergencia > fin de
carrera > botón del operador).

**Teclado matricial:** convierte la tecla presionada en su código binario.

---

## 4. Multiplexores (MUX)

> **El bloque MSI más versátil.** Aparece en todos los exámenes.

### Idea central
Un multiplexor es un **selector de canal**: tiene `2ⁿ` entradas de datos, `n` entradas
de selección y **una** salida. La salida es igual a la entrada seleccionada.

**Analogía:** es la perilla de un selector de entradas de una televisión (HDMI 1,
HDMI 2, AV...). Muchas fuentes, una pantalla.

### MUX 4 a 1

```
        ┌───────────┐
   I0 ──┤           │
   I1 ──┤   MUX     ├──── Y
   I2 ──┤   4:1     │
   I3 ──┤           │
        └─────┬─────┘
              │
           S1  S0   (selección)
```

| S1 | S0 | Y |
|---|---|---|
| 0 | 0 | I0 |
| 0 | 1 | I1 |
| 1 | 0 | I2 |
| 1 | 1 | I3 |

**Ecuación general:**
```
Y = S1'·S0'·I0 + S1'·S0·I1 + S1·S0'·I2 + S1·S0·I3
```

**Fíjate en el patrón:** cada término tiene el **mintérmino de las señales de
selección** multiplicado por su entrada de datos. Eso es lo que permite el truco de la
sección siguiente.

### Chips comerciales

| Chip | Tipo |
|---|---|
| `74157` | Cuádruple MUX 2:1 |
| `74153` | Doble MUX 4:1 |
| `74151` | MUX 8:1 (con salida Y y Y' invertida) — **el más usado en clase** |
| `74150` | MUX 16:1 |

### Pinout del 74151 (MUX 8:1)

```
                ┌─────────────┐
        D3 ─────┤ 1     16 ├── VCC
        D2 ─────┤ 2     15 ├── D4
        D1 ─────┤ 3   7 14 ├── D5
        D0 ─────┤ 4   4 13 ├── D6
         Y ─────┤ 5   1 12 ├── D7
        W' ─────┤ 6   5 11 ├── A  (LSB de selección)
        E' ─────┤ 7   1 10 ├── B
       GND ─────┤ 8      9 ├── C  (MSB de selección)
                └─────────────┘

  Y  = salida normal        W' = salida complementada
  E' = enable activo bajo (si E'=1, Y=0)
```

---

### 4.1 Implementar funciones lógicas con MUX — método directo

**Regla:** con un MUX de `2ⁿ` entradas puedes implementar **cualquier** función de `n`
variables. Conectas las variables a la selección y pones los valores de la tabla de
verdad en las entradas de datos.

### Ejemplo resuelto A

**Implementa `F(A,B,C) = Σm(0, 2, 3, 5, 7)` con un 74151.**

```
Paso 1 — Tabla de verdad:

  # | A B C | F      → Conexión al MUX
  --|-------|---
  0 | 0 0 0 | 1      D0 = 1
  1 | 0 0 1 | 0      D1 = 0
  2 | 0 1 0 | 1      D2 = 1
  3 | 0 1 1 | 1      D3 = 1
  4 | 1 0 0 | 0      D4 = 0
  5 | 1 0 1 | 1      D5 = 1
  6 | 1 1 0 | 0      D6 = 0
  7 | 1 1 1 | 1      D7 = 1

Paso 2 — Conexiones:
  A → entrada C del MUX (MSB)     ⚠️ ojo con la correspondencia
  B → entrada B del MUX
  C → entrada A del MUX (LSB)
  
  D0=VCC, D1=GND, D2=VCC, D3=VCC, D4=GND, D5=VCC, D6=GND, D7=VCC

Paso 3 — Total: UN chip 74151. Sin simplificar, sin Karnaugh, sin AND ni OR. ✔
```

**Ventaja enorme:** no necesitas simplificar nada. Copias la tabla de verdad
directamente al hardware. Si el diseño cambia, solo mueves cables.

---

### 4.2 Implementar funciones con MUX — método de reducción de variable

**Regla avanzada:** con un MUX de `2ⁿ` entradas puedes implementar funciones de
**n+1 variables**. Se usan `n` variables en la selección y la última se conecta (o su
complemento, o 0, o 1) a las entradas de datos.

### Ejemplo resuelto B — Función de 4 variables con un MUX 8:1

**Implementa `F(A,B,C,D) = Σm(0, 1, 5, 6, 8, 9, 13, 14)` con un 74151.**

```
Paso 1 — Usa A, B, C en la selección. D será la "variable residual".

Paso 2 — Agrupa la tabla de verdad de dos en dos renglones:

  ABC | D=0        D=1       | Análisis        | Entrada del MUX
  ----|----------------------|-----------------|----------------
  000 | m0=1       m1=1      | F=1 siempre     | D0 = 1
  001 | m2=0       m3=0      | F=0 siempre     | D1 = 0
  010 | m4=0       m5=1      | F = D           | D2 = D
  011 | m6=1       m7=0      | F = D'          | D3 = D'
  100 | m8=1       m9=1      | F=1 siempre     | D4 = 1
  101 | m10=0      m11=0     | F=0 siempre     | D5 = 0
  110 | m12=0      m13=1     | F = D           | D6 = D
  111 | m14=1      m15=0     | F = D'          | D7 = D'

Paso 3 — Conexiones:
  A → C del MUX,  B → B del MUX,  C → A del MUX
  D0 = VCC        D4 = VCC
  D1 = GND        D5 = GND
  D2 = D          D6 = D
  D3 = D'         D7 = D'      (D' viene de un inversor 7404)

Total: 1 chip 74151 + 1 inversor. Para una función de 4 variables. ✔
```

**Las 4 posibilidades para cada entrada de datos:**
```
Si en ese par de renglones F vale:
   0, 0  →  conecta 0 (GND)
   1, 1  →  conecta 1 (VCC)
   0, 1  →  conecta D    (F sigue a D)
   1, 0  →  conecta D'   (F es el inverso de D)
```

**Truco para no equivocarte:** escribe la tabla de verdad ordenada por ABC y con D
como la variable de más adentro. Los renglones quedan emparejados naturalmente.

---

### 4.3 Expansión de multiplexores

**MUX 16:1 con dos MUX 8:1 y un MUX 2:1:**

```
   I0..I7  ──→ ┌──────────┐
   S0,S1,S2 ─→ │ MUX 8:1  ├──┐
               └──────────┘  │   ┌──────────┐
                             ├──→│ MUX 2:1  ├──── Y
   I8..I15 ──→ ┌──────────┐  │   └────┬─────┘
   S0,S1,S2 ─→ │ MUX 8:1  ├──┘        │
               └──────────┘          S3
```

También se puede hacer con la entrada de habilitación `E'`: habilitar un MUX cuando
`S3=0` y el otro cuando `S3=1`, uniendo las salidas (si son de tres estados) o con
una OR.

---

### 4.4 Aplicaciones reales del MUX

| Aplicación | Cómo funciona |
|---|---|
| **Selección de fuente de datos** | Elegir qué sensor leer con un solo cable hacia el ADC |
| **Conversión paralelo → serie** | Un contador barre la selección y saca los bits uno por uno |
| **Bus de datos compartido** | Varias fuentes, un solo bus |
| **Multiplexado de displays** | Encender 4 displays de 7 segmentos con una sola salida, rotando muy rápido |
| **Implementación de funciones** | Lo que acabas de ver |

**El multiplexado de displays lo vas a usar seguro** en el proyecto final: en vez de
28 salidas para 4 displays, usas 7 (segmentos) + 4 (habilitación) = 11 salidas. El ojo
humano no nota el parpadeo si la frecuencia es mayor a ~60 Hz por display.

---

## 5. Demultiplexores

### Idea central
Es la operación inversa del MUX: **una entrada de datos, `2ⁿ` salidas**, y la selección
decide a cuál salida se envía el dato. Las demás salidas quedan inactivas.

```
                  ┌───────────┐
                  │           ├──── Y0
   Dato  ─────────┤  DEMUX    ├──── Y1
                  │   1:4     ├──── Y2
                  │           ├──── Y3
                  └─────┬─────┘
                        │
                     S1  S0
```

| S1 | S0 | Y3 | Y2 | Y1 | Y0 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | **D** |
| 0 | 1 | 0 | 0 | **D** | 0 |
| 1 | 0 | 0 | **D** | 0 | 0 |
| 1 | 1 | **D** | 0 | 0 | 0 |

### 💡 Un decodificador ES un demultiplexor

**Esto se pregunta en examen.** Si tomas un decodificador y usas la entrada de
habilitación (`E`) como entrada de datos, obtienes un demultiplexor:

```
Decodificador:  Yi = mintérmino(A) · E
DEMUX:          Yi = mintérmino(S) · D

¡Es la MISMA ecuación!  E hace el papel de D.
```

Por eso el 74138 se vende como **"decodificador/demultiplexor 3 a 8"**. Es el mismo
silicio.

### Aplicación: transmisión multiplexada

```
   Sensor1 ──┐                                 ┌──→ Display1
   Sensor2 ──┤ MUX ├──── un solo cable ────┤DEMUX├──→ Display2
   Sensor3 ──┤     │      (o un radio)     │     ├──→ Display3
   Sensor4 ──┘                             └     └──→ Display4
                 ↑                              ↑
              contador  ──── sincronizados ─────┘
```

Ahorras cable a costa de compartir el tiempo. Es el principio del **TDM** (Time
Division Multiplexing) que se usa en telefonía y en buses industriales.

---

## 6. Comparadores

### Comparador de 1 bit

```
A = B  →  XNOR:   E = (A ⊕ B)' = A·B + A'·B'
A > B  →  G = A·B'
A < B  →  L = A'·B
```

| A | B | A>B | A=B | A<B |
|---|---|---|---|---|
| 0 | 0 | 0 | **1** | 0 |
| 0 | 1 | 0 | 0 | **1** |
| 1 | 0 | **1** | 0 | 0 |
| 1 | 1 | 0 | **1** | 0 |

### Comparador de igualdad de n bits

```
E = (A3⊙B3) · (A2⊙B2) · (A1⊙B1) · (A0⊙B0)

   donde ⊙ es XNOR

   ┌─────────┐
A3─┤ XNOR    ├──┐
B3─┤         │  │
   └─────────┘  │
   ┌─────────┐  │  ┌──────┐
A2─┤ XNOR    ├──┼──┤      │
B2─┤         │  │  │ AND  ├─── A = B
   └─────────┘  │  │ (4)  │
      ...       ├──┤      │
                │  └──────┘
```

**Implementación alternativa con XOR:** `E' = (A3⊕B3) + (A2⊕B2) + ...`, o sea, con
XOR y una NOR. Es más barata porque el XOR es más común que el XNOR.

### Comparador de magnitud de n bits (el razonamiento)

Para saber si `A > B` con números de varios bits, se compara **de MSB a LSB**:

```
A > B  si:
   A3 > B3
   O (A3 = B3  Y  A2 > B2)
   O (A3 = B3  Y  A2 = B2  Y  A1 > B1)
   O (A3 = B3  Y  A2 = B2  Y  A1 = B1  Y  A0 > B0)

Expresión:
G = A3B3' + (A3⊙B3)·A2B2' + (A3⊙B3)(A2⊙B2)·A1B1' + (A3⊙B3)(A2⊙B2)(A1⊙B1)·A0B0'
```

Es exactamente cómo comparas dos números decimales a mano: miras el dígito más
significativo primero.

### El 7485 (comparador de 4 bits)

```
                ┌─────────────┐
        B3 ─────┤ 1     16 ├── VCC
     A<B_in ────┤ 2     15 ├── A3
     A=B_in ────┤ 3   7 14 ├── B2
     A>B_in ────┤ 4   4 13 ├── A2
      A>B_out ──┤ 5   8 12 ├── A1
      A=B_out ──┤ 6   5 11 ├── B1
      A<B_out ──┤ 7      10├── A0
       GND ─────┤ 8      9 ├── B0
                └─────────────┘
```

**Las entradas en cascada** (`A<B_in`, `A=B_in`, `A>B_in`) permiten conectar varios
chips para comparar números de más de 4 bits:

```
Comparar dos números de 8 bits:

  ┌────────────┐         ┌────────────┐
  │  7485 #1   │         │  7485 #2   │
  │ bits 0-3   │────────→│ bits 4-7   │──→ resultado final
  │ (LSB)      │ cascada │ (MSB)      │
  └────────────┘         └────────────┘
  
  Entradas del #1:  A=B_in = 1,  A>B_in = 0,  A<B_in = 0
                    (así, si los bits bajos son iguales, gana el MSB)
```

> **⚠️ Regla de conexión en cascada:** el chip de los **bits menos significativos**
> recibe `A=B_in=1` y los otros dos en 0. Sus salidas van a las entradas en cascada
> del chip de los bits más significativos.

---

## 7. Display de 7 segmentos

### El display

```
        ── a ──
       │       │
       f       b
       │       │
        ── g ──
       │       │
       e       c
       │       │
        ── d ──   • dp (punto decimal)
```

### Dos tipos — no los confundas

```
CÁTODO COMÚN (CC)                  ÁNODO COMÚN (AC)
Todos los cátodos unidos a GND     Todos los ánodos unidos a VCC

       a ──[R]──|>|──┐                    a ──[R]──|<|──┐
       b ──[R]──|>|──┤                    b ──[R]──|<|──┤
       ...           ├── GND              ...           ├── VCC
                                                        
Se enciende con 1 (nivel alto)     Se enciende con 0 (nivel bajo)
```

**Cómo identificar cuál tienes:** con el multímetro en modo diodo, toca el pin común
con la punta negra y cualquier segmento con la roja. Si enciende, es **cátodo común**.

### ⚠️ Siempre una resistencia POR SEGMENTO

```
INCORRECTO ✘                          CORRECTO ✔
                                      
  a ──────┐                             a ──[330Ω]──┐
  b ──────┤                             b ──[330Ω]──┤
  ...     ├──[330Ω]── GND               ...         ├── GND
                                        g ──[330Ω]──┘
  
  Problema: el brillo cambia según        Cada segmento tiene su propia
  cuántos segmentos estén encendidos      corriente. Brillo uniforme.
```

Cálculo de la resistencia (igual que en el módulo 00): `R = (5 − 2)/0.015 = 200 Ω` →
usa 220 Ω o 330 Ω.

### Tabla de verdad del decodificador BCD a 7 segmentos (cátodo común)

| Dígito | D C B A | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|---|
| 0 | 0000 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1 | 0001 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 0010 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 0011 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 4 | 0100 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 5 | 0101 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 6 | 0110 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 7 | 0111 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 8 | 1000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | 1001 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 10–15 | | X | X | X | X | X | X | X (don't care) |

### Ejemplo resuelto — Diseñar el segmento `a` con Karnaugh

```
Segmento a = 1 para los dígitos: 0, 2, 3, 5, 6, 7, 8, 9
a = Σm(0, 2, 3, 5, 6, 7, 8, 9) + d(10,11,12,13,14,15)

Mapa (variables D C B A, con D = MSB):

                    BA
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  DC=00  │  1   │  0   │  1   │  1   │   m0, m3, m2
         ├──────┼──────┼──────┼──────┤
  DC=01  │  0   │  1   │  1   │  1   │   m5, m7, m6
         ├──────┼──────┼──────┼──────┤
  DC=11  │  X   │  X   │  X   │  X   │
         ├──────┼──────┼──────┼──────┤
  DC=10  │  1   │  1   │  X   │  X   │   m8, m9
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: columna BA=11 completa (m3,m7,m15,m11) → B·A
  G2: columna BA=10 completa (m2,m6,m14,m10) → B·A'
      (G1+G2 juntos = las dos columnas = B)
  G1': m2,m3,m6,m7,m10,m11,m14,m15 = columnas 11 y 10 = B  ← ¡grupo de 8!
  G3: m0, m2, m8, m10 (esquinas) → C'A'
  G4: m5, m7, m13, m15 → C·A
  G5: m8, m9, m12, m13 (filas 10 y 11, columnas 00 y 01) → D

  a = B + D + C'A' + CA
  
  Nota que C'A' + CA = (C ⊕ A)'  →  a = B + D + (C⊕A)'    ✔
```

**Los otros 6 segmentos se hacen igual.** Es un ejercicio largo pero es EL ejercicio
clásico de esta unidad.

### El chip que hace todo esto: el 7447 / 7448

| Chip | Salidas | Para display |
|---|---|---|
| `7447` | activas en **bajo** | **ánodo común** |
| `7448` | activas en **alto** | **cátodo común** |
| `4511` (CMOS) | activas en alto, con latch | cátodo común |

**Pines de control del 7447:**
```
LT'  (Lamp Test)      : en 0 enciende TODOS los segmentos (prueba del display)
RBI' (Ripple Blanking In)  : en 0 apaga el display si el dígito es 0
                             (sirve para no mostrar "0057" sino "  57")
BI'/RBO' : en 0 apaga todo el display
```

---

## 8. Generador/verificador de paridad

### Generador

```
P_par = D7 ⊕ D6 ⊕ D5 ⊕ D4 ⊕ D3 ⊕ D2 ⊕ D1 ⊕ D0

Implementación en árbol (más rápida que en cadena):

  D7─┐
     ├XOR┐
  D6─┘   │
         ├XOR┐
  D5─┐   │   │
     ├XOR┘   │
  D4─┘       ├XOR── P
  D3─┐       │
     ├XOR┐   │
  D2─┘   │   │
         ├XOR┘
  D1─┐   │
     ├XOR┘
  D0─┘
  
  Retardo del árbol: 3 niveles de XOR
  Retardo en cadena: 7 niveles de XOR   ← más lento
```

### Verificador
En el receptor se recalcula el XOR de **todos los bits incluido el de paridad**. Si el
resultado es 0, no se detectó error.

```
Error = D7 ⊕ D6 ⊕ ... ⊕ D0 ⊕ P

  Error = 0  →  paridad correcta (probablemente sin errores)
  Error = 1  →  ¡hubo un error!  (número impar de bits corrompidos)
```

**Chip comercial:** `74180` (generador/verificador de paridad de 9 bits).

---

## ⚠️ Errores típicos del módulo 04

1. **Conectar las variables al MUX en el orden equivocado.** La variable MSB va a la
   entrada de selección MSB. Si las intercambias, la tabla de verdad sale permutada.
2. **Olvidar habilitar el 74138.** Necesita `G1=1`, `G2A'=0`, `G2B'=0`. Si no,
   *todas* las salidas quedan en 1 y parece que el chip está muerto.
3. **Usar OR en vez de NAND** para sumar las salidas de un decodificador de salidas
   activas en bajo.
4. **Usar 7447 con display de cátodo común** (o 7448 con ánodo común). No enciende
   nada, o enciende el complemento.
5. **Una sola resistencia para todo el display.** Brillo desigual.
6. **En la cascada del 7485, poner `A=B_in = 0`** en el chip de bits bajos. Debe ir
   en 1.
7. **Confundir codificador con decodificador.** Decodificador: pocos bits → muchas
   líneas. Codificador: muchas líneas → pocos bits.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Decodificador | 10 (decodificación de direcciones de memoria), 08 (contador + decodificador) |
| MUX | 09 (selección del siguiente estado), 12 (multiplexado de canales del ADC) |
| Display 7 segmentos | 08 (contador con display), proyecto final |
| Comparador | 09 (detección de fin de cuenta), control de posición |
| Codificador de prioridad | Sistemas de interrupción en microcontroladores |

---

## 📝 Ejercicios

**Nivel 1 — Decodificadores**

1. Dibuja el circuito interno completo de un decodificador 2 a 4 con habilitación.
2. Implementa `F(A,B,C) = Σm(1, 3, 4, 6)` usando un 74138 y las compuertas mínimas.
3. Con dos 74138 construye un decodificador de 4 a 16. Dibuja las conexiones y explica
   qué hace la entrada D.

**Nivel 2 — Multiplexores**

4. Implementa `F(A,B,C) = Σm(0, 3, 5, 6)` con un MUX 8:1.
5. Implementa `F(A,B,C,D) = Σm(0, 2, 4, 7, 10, 12, 14)` con un MUX 8:1 (método de
   reducción). Muestra la tabla de emparejamiento.
6. Implementa la misma función con un MUX 4:1 (usando dos variables residuales).
   Pista: cada entrada de datos será una función de C y D.
7. Diseña un MUX 4:1 usando compuertas AND, OR y NOT. Cuenta las compuertas.

**Nivel 3 — Comparadores y display**

8. Diseña un comparador de igualdad de 3 bits con XOR y una NOR.
9. Con dos 7485 compara dos números de 8 bits. Dibuja el diagrama con las conexiones
   en cascada correctas.
10. Obtén con Karnaugh las expresiones simplificadas de los segmentos `b`, `c` y `g`
    de un decodificador BCD a 7 segmentos (cátodo común), usando los don't cares.

**Nivel 4 — Diseño integrado**

11. Diseña un sistema que reciba un número de 4 bits y encienda un LED verde si es
    primo, uno amarillo si es par y uno rojo si es mayor que 12. Un mismo número puede
    encender varios LEDs. Simplifica cada salida.
12. Diseña un convertidor de código Gray de 4 bits a binario de 4 bits (usa XOR).
13. Diseña un convertidor de BCD a exceso-3 (exceso-3 = BCD + 3). Usa don't cares y
    Karnaugh.

**Nivel 5 — Aplicación de Mecatrónica**

14. Un brazo robótico tiene 4 sensores de posición (uno por cada estación). Diseña la
    lógica que: (a) codifique la estación activa en 2 bits, (b) dé prioridad a la
    estación 3 si hay dos activas, (c) active una alarma si no hay ninguna activa o si
    hay más de una. Usa un codificador de prioridad y lógica adicional.
15. Diseña un sistema de multiplexado para 4 displays de 7 segmentos usando un
    74138 (para habilitar los displays) y un 74153 (para seleccionar los datos).
    Explica a qué frecuencia debe barrer para que no se vea parpadeo.

---

## ✅ Checklist del módulo 04

- [ ] Aplicar la metodología de diseño de 7 pasos
- [ ] Dibujar el circuito interno de un decodificador y su tabla
- [ ] Implementar cualquier función de 3 variables con un 74138 + NAND
- [ ] Explicar por qué un decodificador es también un demultiplexor
- [ ] Implementar cualquier función de 3 variables con un MUX 8:1 (método directo)
- [ ] Implementar una función de 4 variables con un MUX 8:1 (método de reducción)
- [ ] Explicar el problema del codificador simple y cómo lo resuelve la prioridad
- [ ] Conectar dos 7485 en cascada correctamente
- [ ] Distinguir un display de ánodo común de uno de cátodo común y elegir el chip
- [ ] Calcular la resistencia de los segmentos

**Siguiente:** [`05-aritmetica-binaria.md`](05-aritmetica-binaria.md)
