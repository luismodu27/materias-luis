# Módulo 05 — Circuitos aritméticos

> Aquí construyes lo que hay dentro de la ALU de un procesador. Al terminar este
> módulo podrás explicar, transistor por transistor, cómo una computadora suma.

---

## Índice
1. [Semisumador (half adder)](#1-semisumador-half-adder)
2. [Sumador completo (full adder)](#2-sumador-completo-full-adder)
3. [Sumador de n bits con acarreo serie](#3-sumador-de-n-bits-con-acarreo-serie)
4. [Acarreo anticipado (look-ahead carry)](#4-acarreo-anticipado)
5. [Sumador/restador con complemento a 2](#5-sumadorrestador)
6. [Detección de overflow en hardware](#6-detección-de-overflow-en-hardware)
7. [Sumador BCD](#7-sumador-bcd)
8. [Multiplicador binario](#8-multiplicador-binario)
9. [La ALU](#9-la-alu)
10. [Ejercicios](#-ejercicios)

---

## 1. Semisumador (half adder)

### Idea central
Suma **dos bits** y produce la suma y el acarreo. Se llama "medio" sumador porque
**no acepta acarreo de entrada**, así que no sirve por sí solo para sumar números de
varios bits.

### Tabla de verdad

| A | B | S (suma) | C (acarreo) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | **1** |

### Ecuaciones (derivadas directamente de la tabla)

```
S = A'B + AB' = A ⊕ B         ← ¡es un XOR!
C = A·B                        ← es un AND
```

### Circuito

```
        ┌─────┐
   A ─┬─┤ XOR ├──── S
      │ │     │
   B ─┼─┤     │
      │ └─────┘
      │ ┌─────┐
      └─┤ AND ├──── C
   B ───┤     │
        └─────┘
        
   Solo 2 compuertas. Un 7486 y un 7408.
```

### Por qué el XOR "es" la suma binaria
```
0 + 0 = 0   (sin acarreo)      XOR: 0⊕0 = 0  ✔
0 + 1 = 1   (sin acarreo)      XOR: 0⊕1 = 1  ✔
1 + 0 = 1   (sin acarreo)      XOR: 1⊕0 = 1  ✔
1 + 1 = 10  (suma 0, lleva 1)  XOR: 1⊕1 = 0  ✔ y el AND da el acarreo 1 ✔
```

---

## 2. Sumador completo (full adder)

### Idea central
Suma **tres bits**: los dos operandos más el acarreo que viene de la posición
anterior. Es el bloque que sí se puede encadenar.

### Tabla de verdad

| A | B | Cin | S | Cout |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | **1** |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | **1** |
| 1 | 1 | 0 | 0 | **1** |
| 1 | 1 | 1 | 1 | **1** |

**Lectura de la tabla:** `S` es 1 cuando hay una cantidad **impar** de unos entre las
tres entradas. `Cout` es 1 cuando hay **dos o más** unos (es un votador por mayoría —
justo el circuito del módulo 00, sección 7).

### Deducción de las ecuaciones

**Para S:**
```
S = Σm(1, 2, 4, 7) = A'B'Cin + A'BCin' + AB'Cin' + ABCin
```
En el mapa de Karnaugh este patrón es un **tablero de ajedrez**: no se puede agrupar
nada. Eso es la firma característica del XOR.

```
              B Cin
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  0  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  0  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
       Patrón de ajedrez → XOR
```

Simplificación algebraica:
```
S = A'(B'Cin + BCin') + A(B'Cin' + BCin)
  = A'(B ⊕ Cin) + A(B ⊕ Cin)'
  = A ⊕ (B ⊕ Cin)
  
S = A ⊕ B ⊕ Cin     ✔
```

**Para Cout:**
```
Cout = Σm(3, 5, 6, 7)

              B Cin
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  0  │  1  │  0  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  1  │  1  │  1  │
       └─────┴─────┴─────┴─────┘
       
  Grupos:  (m3,m7) → B·Cin
           (m5,m7) → A·Cin
           (m6,m7) → A·B

Cout = AB + A·Cin + B·Cin      ✔
```

### Implementación con dos semisumadores

```
                 ┌──── HA1 ────┐            ┌──── HA2 ────┐
                 │             │            │             │
   A ────────────┤ XOR ├───────┼────────────┤ XOR ├───────┼──── S
   B ────────────┤     │       │            │     │       │
                 └─────┘       │   Cin ─────┤     │       │
                 ┌─────┐       │            └─────┘       │
   A ────────────┤ AND ├── C1  │            ┌─────┐       │
   B ────────────┤     │       │            │ AND ├── C2  │
                 └─────┘       │   Cin ─────┤     │       │
                               │            └─────┘       │
                               └──────┬─────────────┘
                                   ┌──┴──┐
                                   │ OR  ├──── Cout
                                   └─────┘

   Cout = C1 + C2 = A·B + (A⊕B)·Cin
```

**Verificación de que `AB + (A⊕B)Cin` = `AB + ACin + BCin`:**
```
AB + (A⊕B)Cin = AB + (A'B + AB')Cin
              = AB + A'B·Cin + AB'·Cin

  Comparando con AB + A·Cin + B·Cin:
  A·Cin = A·Cin(B + B') = ABCin + AB'Cin
  B·Cin = B·Cin(A + A') = ABCin + A'BCin
  
  AB + ACin + BCin = AB + ABCin + AB'Cin + ABCin + A'BCin
                   = AB(1 + Cin + Cin) + AB'Cin + A'BCin
                   = AB + AB'Cin + A'BCin   ✔ ¡Coinciden!
```

### Conteo de compuertas
```
Con XOR:  2 XOR + 2 AND + 1 OR = 5 compuertas
Solo NAND: 9 compuertas NAND de 2 entradas
```

---

## 3. Sumador de n bits con acarreo serie

### El "ripple carry adder"

Se encadenan `n` sumadores completos: el `Cout` de cada uno alimenta el `Cin` del
siguiente.

```
   A3 B3        A2 B2        A1 B1        A0 B0
    │  │         │  │         │  │         │  │
   ┌┴──┴┐       ┌┴──┴┐       ┌┴──┴┐       ┌┴──┴┐
C4 │ FA │ C3    │ FA │ C2    │ FA │ C1    │ FA │◄── C0 = 0
◄──┤ #3 ├◄──────┤ #2 ├◄──────┤ #1 ├◄──────┤ #0 │
   └─┬──┘       └─┬──┘       └─┬──┘       └─┬──┘
     │            │            │            │
     S3           S2           S1           S0
```

### ⚠️ El problema: el retardo se acumula

```
Si cada FA tarda 20 ns en producir su Cout:

  FA0 produce C1 en 20 ns
  FA1 produce C2 en 40 ns   (necesita esperar a C1)
  FA2 produce C3 en 60 ns
  FA3 produce C4 en 80 ns   ← el resultado NO es válido hasta aquí

  Retardo total = n × t_FA

  Para 32 bits:  32 × 20 ns = 640 ns  →  frecuencia máxima ~1.5 MHz  ✘
```

**Este es el cuello de botella** que motivó el acarreo anticipado.

### El chip 7483 (sumador de 4 bits)

```
                ┌─────────────┐
        A4 ─────┤ 1     16 ├── B4
        S3 ─────┤ 2     15 ├── S4
        A3 ─────┤ 3   7 14 ├── C4  (carry out)
        B3 ─────┤ 4   4 13 ├── C0  (carry in)
       VCC ─────┤ 5   8 12 ├── GND
        S2 ─────┤ 6   3 11 ├── B1
        B2 ─────┤ 7     10 ├── A1
        A2 ─────┤ 8      9 ├── S1
                └─────────────┘
```

**Cascada de dos 7483 para sumar 8 bits:**
```
  ┌──────────┐              ┌──────────┐
  │ 7483 #1  │ C4           │ 7483 #2  │
  │ bits 0-3 ├─────────────→│ bits 4-7 ├──→ C8 (acarreo final)
  │      C0=0│              │       C0 │
  └──────────┘              └──────────┘
```

---

## 4. Acarreo anticipado

### Idea central
En vez de esperar a que el acarreo se propague, se **calcula directamente** cada
acarreo a partir de las entradas originales. Cuesta más compuertas pero es
muchísimo más rápido.

### Las funciones Generar y Propagar

```
Gi = Ai · Bi          "GENERA acarreo": si ambos bits son 1, esta posición
                       produce acarreo sin importar lo que venga de atrás
                       
Pi = Ai ⊕ Bi          "PROPAGA acarreo": si exactamente uno es 1, esta posición
                       deja pasar el acarreo que viene de atrás
```

Con eso, el acarreo de salida de cada etapa es:
```
Ci+1 = Gi + Pi·Ci
```

### Desarrollando la recursión (aquí está la magia)

```
C1 = G0 + P0·C0

C2 = G1 + P1·C1
   = G1 + P1(G0 + P0·C0)
   = G1 + P1·G0 + P1·P0·C0

C3 = G2 + P2·C2
   = G2 + P2·G1 + P2·P1·G0 + P2·P1·P0·C0

C4 = G3 + P3·G2 + P3·P2·G1 + P3·P2·P1·G0 + P3·P2·P1·P0·C0
```

**¡Todas las expresiones dependen solo de A, B y C0!** No hay dependencia en cadena.
Todas se calculan **en paralelo**, en 2 niveles de compuertas.

### Comparación de retardos

| | Ripple carry (4 bits) | Look-ahead (4 bits) |
|---|---|---|
| Retardo | 8 niveles de compuerta | 4 niveles de compuerta |
| Retardo (32 bits) | 64 niveles | ~8 niveles (con jerarquía) |
| Compuertas | ~20 | ~60 |

**El compromiso clásico de la ingeniería digital: velocidad a cambio de área.**

**Chip comercial:** `74181` (ALU de 4 bits) y `74182` (generador de acarreo
anticipado).

---

## 5. Sumador/restador

### Idea central
Recordando el módulo 01: `A − B = A + (−B) = A + complemento_a_2(B)`. Y el
complemento a 2 es "invertir todos los bits y sumar 1".

**El truco:** el XOR es un inversor controlado (módulo 02).
```
B ⊕ 0 = B      (pasa igual)     → modo SUMA
B ⊕ 1 = B'     (pasa invertido) → modo RESTA
```

Y el "+1" del complemento a 2 se logra poniendo `C0 = 1`. ¡La misma señal de control
hace las dos cosas!

### Circuito completo

```
                  M (modo: 0=suma, 1=resta)
                  │
      ┌───────────┼───────────┬───────────┬──────────┐
      │           │           │           │          │
   ┌──┴──┐     ┌──┴──┐     ┌──┴──┐     ┌──┴──┐       │
B3─┤ XOR │  B2─┤ XOR │  B1─┤ XOR │  B0─┤ XOR │       │
   └──┬──┘     └──┬──┘     └──┬──┘     └──┬──┘       │
      │           │           │           │          │
   A3─┤        A2─┤        A1─┤        A0─┤          │
   ┌──┴──┐     ┌──┴──┐     ┌──┴──┐     ┌──┴──┐       │
   │ FA3 │◄────┤ FA2 │◄────┤ FA1 │◄────┤ FA0 │◄──────┘
   └──┬──┘ C3  └──┬──┘ C2  └──┬──┘ C1  └──┬──┘   C0 = M
      │           │           │           │
     S3          S2          S1          S0
     
   M = 0 →  B pasa igual, C0 = 0  →  S = A + B          ✔
   M = 1 →  B se invierte, C0 = 1 →  S = A + B' + 1
                                       = A + (−B) = A − B  ✔
```

### Ejemplo resuelto — Verificando la resta

**Calcula `9 − 5` con el circuito, en 4 bits.**

```
A = 1001 (9),  B = 0101 (5),  M = 1 (resta)

Paso 1 — Cada bit de B pasa por XOR con M=1:
         B ⊕ 1111 = 0101 ⊕ 1111 = 1010    (B invertido)

Paso 2 — El sumador calcula A + 1010 + C0, con C0 = M = 1:

           1 1     ← acarreos
           1 0 0 1   (A = 9)
         + 1 0 1 0   (B invertido)
         + 0 0 0 1   (C0 = 1)
         ─────────
        1  0 1 0 0
        ↑
    C4 = 1 (se descarta en aritmética con signo)
    
Resultado: S = 0100 = 4    ✔   9 − 5 = 4 ✔
```

### Cómo interpretar el acarreo final en la resta

```
En operaciones SIN SIGNO:
   C4 = 1  →  el resultado es positivo (A ≥ B), resultado válido
   C4 = 0  →  el resultado es negativo (A < B), lo que sale es el
              complemento a 2 del resultado real

Ejemplo:  5 − 9 en 4 bits
   B invertido = 0110, C0 = 1
   0101 + 0110 + 1 = 1100,  C4 = 0
   
   C4 = 0 → resultado negativo.  
   1100 en complemento a 2 = −4   ✔  (5 − 9 = −4)
```

---

## 6. Detección de overflow en hardware

Del módulo 01: **overflow = Cn ⊕ Cn−1** (el acarreo que sale del MSB XOR el que entra
al MSB).

```
                  C4        C3
                   │         │
                   └──┬──────┘
                   ┌──┴──┐
                   │ XOR ├──── V (overflow)
                   └─────┘
                   
   Una sola compuerta XOR. ✔
```

### Tabla completa de banderas de una ALU

| Bandera | Símbolo | Se activa cuando | Ecuación |
|---|---|---|---|
| **Cero** | Z | El resultado es todo ceros | `Z = (S3+S2+S1+S0)'` |
| **Negativo** | N | El MSB del resultado es 1 | `N = S3` |
| **Acarreo** | C | Hay acarreo de salida | `C = C4` |
| **Overflow** | V | El resultado con signo no cabe | `V = C4 ⊕ C3` |

**Estas 4 banderas son exactamente las que tiene el registro de estado de cualquier
microcontrolador** (AVR, PIC, ARM). Cuando programes en ensamblador y uses `BRNE`
(branch if not equal), estarás leyendo la bandera Z que acabas de diseñar.

---

## 7. Sumador BCD

### El problema
Al sumar dos dígitos BCD el resultado puede exceder 9 (hasta 19 con acarreo), y las
combinaciones 1010–1111 no son BCD válido.

### La regla de corrección (del módulo 01)
```
Si el resultado > 9  O  hay acarreo de salida  →  SUMAR 6 (0110)
```

### Detección de "resultado inválido"

```
Necesitamos detectar: S > 9  (o sea, S = 10,11,12,13,14,15) o Cout = 1

  Mapa de Karnaugh de la condición para S3 S2 S1 S0:
  
                    S1S0
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
 S3S2=00 │  0   │  0   │  0   │  0   │   0,1,3,2
         ├──────┼──────┼──────┼──────┤
 S3S2=01 │  0   │  0   │  0   │  0   │   4,5,7,6
         ├──────┼──────┼──────┼──────┤
 S3S2=11 │  1   │  1   │  1   │  1   │   12,13,15,14
         ├──────┼──────┼──────┼──────┤
 S3S2=10 │  0   │  1   │  1   │  1   │   8,9,11,10
         └──────┴──────┴──────┴──────┘
         
  Grupos: fila S3S2=11 completa → S3·S2
          m10,m11,m14,m15 → S3·S1
          
  Corrección = Cout + S3·S2 + S3·S1
```

### Circuito del sumador BCD de un dígito

```
   A(4 bits)  B(4 bits)
       │          │
    ┌──┴──────────┴──┐
    │   7483 #1      │──── Cout1
    │  (suma binaria)│
    └────────┬───────┘
             │ S (4 bits)
             ├──────────────────┐
             │                  │
    ┌────────┴────────┐         │
    │ Lógica de       │         │
    │ corrección:     ├── K     │
    │ K = Cout+S3S2   │         │
    │      +S3S1      │         │
    └─────────────────┘         │
                                │
             ┌──────────────────┘
             │        0  K  K  0    ← si K=1, suma 0110 (=6)
    ┌────────┴────────────┴───┐
    │       7483 #2           │──── acarreo al siguiente dígito (= K)
    │   (suma la corrección)  │
    └────────┬────────────────┘
             │
        Resultado BCD (4 bits)
```

### Ejemplo resuelto

**Suma `7 + 8` en BCD.**

```
Paso 1 — Suma binaria:
    0111  (7)
  + 1000  (8)
  ──────
    1111  = 15,  Cout1 = 0

Paso 2 — ¿Necesita corrección?
    K = Cout + S3·S2 + S3·S1 = 0 + 1·1 + 1·1 = 1  →  SÍ

Paso 3 — Sumar 6:
    1111
  + 0110
  ──────
  1 0101
  ↑
  acarreo = 1

Resultado:  acarreo = 1, dígito = 0101 = 5   →  "15" en BCD  ✔
```

---

## 8. Multiplicador binario

### Multiplicador de 2×2 bits

```
        A1 A0
      × B1 B0
      ─────────
        A1B0  A0B0        ← primer producto parcial
   A1B1 A0B1              ← segundo producto parcial, desplazado
   ──────────────────
    P3  P2   P1   P0
```

**Cada producto parcial es simplemente un AND.** El desplazamiento es cableado (no
cuesta compuertas).

```
P0 = A0·B0

P1 = A1·B0 ⊕ A0·B1                  (suma de dos términos)
C1 = A1·B0 · A0·B1

P2 = A1·B1 ⊕ C1
C2 = A1·B1 · C1

P3 = C2

Implementación: 4 compuertas AND + 2 semisumadores
```

### Multiplicador de 4×4 bits (arreglo)

```
                A3   A2   A1   A0
              × B3   B2   B1   B0
        ──────────────────────────────
              A3B0 A2B0 A1B0 A0B0
         A3B1 A2B1 A1B1 A0B1
    A3B2 A2B2 A1B2 A0B2
A3B3 A2B3 A1B3 A0B3
────────────────────────────────────────
P7  P6  P5  P4  P3  P2  P1  P0

Necesita: 16 compuertas AND  +  12 sumadores completos
Resultado: 8 bits (n bits × n bits = 2n bits)
```

**Regla importante que se pregunta:** el producto de dos números de `n` bits necesita
`2n` bits.

### Multiplicación por potencias de 2 — gratis

```
A × 2  = A << 1  (desplazar 1 a la izquierda, meter 0)
A × 4  = A << 2
A × 8  = A << 3

A ÷ 2  = A >> 1  (desplazar a la derecha)
```

**Esto no cuesta ninguna compuerta**: es puro cableado. Por eso en programación de
microcontroladores se prefiere `x << 3` sobre `x * 8`. Y por eso multiplicar por 10 se
implementa como `(x<<3) + (x<<1)` = `8x + 2x`.

---

## 9. La ALU

### Idea central
La **Unidad Aritmético-Lógica** es un bloque que puede realizar varias operaciones
distintas sobre dos operandos. Una señal de selección elige cuál. Es el corazón de
cualquier procesador.

### ALU sencilla de 4 bits — arquitectura

```
    A (4 bits)  B (4 bits)
        │            │
        ├────────────┼────────────┬───────────┬──────────┐
        │            │            │           │          │
   ┌────┴────┐  ┌────┴────┐  ┌────┴────┐ ┌────┴────┐ ┌───┴────┐
   │ SUMADOR │  │   AND   │  │   OR    │ │   XOR   │ │  NOT A │
   │/RESTADOR│  │ bit a   │  │ bit a   │ │ bit a   │ │        │
   └────┬────┘  │  bit    │  │  bit    │ │  bit    │ └───┬────┘
        │       └────┬────┘  └────┬────┘ └────┬────┘     │
        │            │            │           │          │
        └────────────┴────────────┴───────────┴──────────┘
                            │
                     ┌──────┴──────┐
                     │  MUX 8:1    │◄──── S2 S1 S0 (selección de operación)
                     │ (×4, uno    │
                     │  por bit)   │
                     └──────┬──────┘
                            │
                       Resultado (4 bits)
                            │
                     ┌──────┴──────┐
                     │  Banderas   │──→ Z, N, C, V
                     └─────────────┘
```

### Tabla de operaciones

| S2 | S1 | S0 | Operación | Tipo |
|---|---|---|---|---|
| 0 | 0 | 0 | `F = A + B` | Aritmética |
| 0 | 0 | 1 | `F = A − B` | Aritmética |
| 0 | 1 | 0 | `F = A + 1` (incremento) | Aritmética |
| 0 | 1 | 1 | `F = A − 1` (decremento) | Aritmética |
| 1 | 0 | 0 | `F = A AND B` | Lógica |
| 1 | 0 | 1 | `F = A OR B` | Lógica |
| 1 | 1 | 0 | `F = A XOR B` | Lógica |
| 1 | 1 | 1 | `F = NOT A` | Lógica |

### El chip 74181
Es la ALU de 4 bits clásica: **16 operaciones aritméticas y 16 lógicas**, seleccionadas
con 4 bits (`S3..S0`) más un bit de modo (`M`).

```
M = 1  →  operaciones LÓGICAS (el acarreo se deshabilita)
M = 0  →  operaciones ARITMÉTICAS
```

**Dato histórico:** este chip se usó en las minicomputadoras PDP-11 y en las primeras
Data General Nova. Es literalmente el ancestro directo de la ALU de tu laptop.

### Cómo esto conecta con la programación

Cuando escribes en C:
```c
int c = a + b;
if (c == 0) { ... }
```

Lo que pasa en el hardware es:

1. `a` y `b` van a las entradas A y B de la ALU
2. La unidad de control pone `S = 000` (suma)
3. El resultado se guarda en un registro (módulo 08)
4. La bandera `Z` (que diseñaste en la sección 6) se activa si el resultado es 0
5. La instrucción de salto lee la bandera Z

**Todo el circuito de la sección 9 lo acabas de diseñar tú.**

---

## ⚠️ Errores típicos del módulo 05

1. **Usar semisumadores para sumar números de varios bits.** No tienen `Cin`, no se
   pueden encadenar.
2. **Olvidar poner `C0 = 0` en el sumador de la posición 0.** Si queda flotante, la
   suma sale mal la mitad de las veces.
3. **En el restador, olvidar que `C0` debe ser igual a `M`.** Si dejas `C0 = 0` en modo
   resta, obtienes complemento a 1, con error de 1 unidad.
4. **Confundir carry con overflow al interpretar el resultado.** Carry para sin signo,
   overflow para con signo.
5. **En el sumador BCD, sumar 6 siempre.** Solo se suma cuando el resultado excede 9.
6. **Asumir que el producto de dos números de 4 bits cabe en 4 bits.** Necesita 8.
7. **En la cascada de 7483, olvidar conectar `C4` del primero al `C0` del segundo.**

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Full adder | 08 (contadores implementados como sumador + registro) |
| Banderas Z, N, C, V | Microcontroladores, ensamblador, control de flujo |
| ALU | 11 (la vas a describir en VHDL), Arquitectura de Computadoras |
| Desplazamiento = multiplicar | 08 (registros de desplazamiento), programación embebida |
| Sumador BCD | 04 (display), instrumentación digital |

---

## 📝 Ejercicios

**Nivel 1 — Sumadores básicos**

1. Diseña un semisumador usando solo compuertas NAND. ¿Cuántas necesitas?
2. Construye la tabla de verdad de un sumador completo y verifica que
   `Cout = AB + (A⊕B)Cin` coincide con `AB + ACin + BCin` en los 8 renglones.
3. Dibuja un sumador de 4 bits con acarreo serie e indica el retardo total si cada FA
   tarda 15 ns.

**Nivel 2 — Restador y complemento a 2**

4. Diseña un **semirrestador** (half subtractor): entradas A y B, salidas D
   (diferencia) y Bo (préstamo). Obtén las ecuaciones.
5. Diseña un **restador completo** (full subtractor) con Bin.
6. Con el circuito sumador/restador de la sección 5, calcula paso a paso:
   (a) `6 + 3` (b) `6 − 3` (c) `3 − 6` (d) `7 + 5`. Indica en cada caso el valor de
   C4, S y si hay overflow.

**Nivel 3 — Diseño**

7. Diseña un circuito que sume 3 a un número de 4 bits, usando un solo 7483.
8. Diseña un circuito que calcule el complemento a 2 de un número de 4 bits usando un
   7483 y compuertas.
9. Diseña un incrementador/decrementador de 4 bits controlado por una señal `U/D'`.
10. Con un 7483 y compuertas XOR, construye un circuito que calcule el **valor
    absoluto** de un número de 4 bits en complemento a 2.

**Nivel 4 — Aritmética avanzada**

11. Diseña el multiplicador de 2×2 bits completo. Dibuja el circuito y verifica con
    `3 × 3 = 9`.
12. Escribe las ecuaciones de acarreo anticipado `C1`, `C2`, `C3`, `C4` y cuenta
    cuántas compuertas se necesitan para implementarlas.
13. Diseña la lógica de corrección de un sumador BCD y verifica con `9 + 9`.
14. Diseña un comparador de magnitud de 4 bits usando un **restador**: la resta `A−B`
    te dice si `A>B`, `A=B` o `A<B` a partir de las banderas. Escribe las ecuaciones de
    las tres salidas en función de Z, N, C y V.

**Nivel 5 — ALU**

15. Diseña una ALU de 2 bits con 4 operaciones (suma, resta, AND, OR) usando MUX 4:1.
    Dibuja el diagrama completo.
16. Escribe las ecuaciones de las 4 banderas para una ALU de 8 bits.
17. Investiga en la hoja de datos del 74181 qué operación realiza con
    `M=0, S3S2S1S0 = 1001, Cn=1` y explica para qué serviría.

---

## ✅ Checklist del módulo 05

- [ ] Deducir las ecuaciones del semisumador y del sumador completo desde la tabla
- [ ] Explicar por qué el patrón de ajedrez en Karnaugh significa XOR
- [ ] Construir un sumador de n bits con acarreo serie y calcular su retardo
- [ ] Explicar Generar y Propagar, y por qué el acarreo anticipado es más rápido
- [ ] Dibujar el sumador/restador con XOR y explicar el papel de `M` en `C0`
- [ ] Calcular una resta completa paso a paso e interpretar `C4`
- [ ] Escribir las ecuaciones de las banderas Z, N, C, V
- [ ] Aplicar la corrección del sumador BCD
- [ ] Explicar por qué `n bits × n bits = 2n bits`
- [ ] Describir la arquitectura de una ALU con MUX

**Siguiente:** [`06-familias-logicas.md`](06-familias-logicas.md)
