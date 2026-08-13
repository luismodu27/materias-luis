# Módulo 08 — Registros y contadores

> Aquí conectas varios flip-flops para formar bloques útiles. Los contadores son el
> circuito secuencial más usado del mundo: relojes, temporizadores, PWM, medición de
> frecuencia, control de motores paso a paso.

---

## Índice
1. [Registros de almacenamiento](#1-registros-de-almacenamiento)
2. [Registros de desplazamiento](#2-registros-de-desplazamiento)
3. [Registro universal](#3-registro-universal)
4. [Aplicaciones de los registros de desplazamiento](#4-aplicaciones-de-los-registros-de-desplazamiento)
5. [Contadores asíncronos](#5-contadores-asíncronos-ripple)
6. [Contadores síncronos](#6-contadores-síncronos)
7. [Contadores de módulo N](#7-contadores-de-módulo-n)
8. [Contadores ascendente/descendente](#8-contadores-ascendentedescendente)
9. [Contadores comerciales](#9-contadores-comerciales)
10. [Aplicaciones](#10-aplicaciones)
11. [Ejercicios](#-ejercicios)

---

## 1. Registros de almacenamiento

### Idea central
Un registro de `n` bits son `n` flip-flops D compartiendo el mismo reloj. Almacena una
palabra completa.

```
   D3      D2      D1      D0
   │       │       │       │
 ┌─┴─┐   ┌─┴─┐   ┌─┴─┐   ┌─┴─┐
 │ D │   │ D │   │ D │   │ D │
 │FF3│   │FF2│   │FF1│   │FF0│
 └─┬─┘   └─┬─┘   └─┬─┘   └─┬─┘
   │  ▲    │  ▲    │  ▲    │  ▲
   │  │    │  │    │  │    │  │
  Q3  │   Q2  │   Q1  │   Q0 │
      └───────┴───────┴──────┴──── CLK (común a todos)
```

**En cada flanco de reloj, las 4 entradas se capturan simultáneamente.**

### Registro con habilitación de carga

Muchas veces no quieres cargar en cada flanco, sino solo cuando lo decidas.

```
   ┌──────── MUX 2:1 ──────┐
   │                       │
D ─┤ I1                    │      ┌────┐
   │              Y ───────┼──────┤D  Q├──┬── Q
   │ I0                    │   ┌─▷│    │  │
   └──┬────────────────────┘   │  └────┘  │
      │        ▲               │          │
      │        LOAD          CLK          │
      └───────────────────────────────────┘
      (realimentación de Q)

   LOAD = 1  →  D entra al FF     (carga)
   LOAD = 0  →  Q se realimenta   (retiene)
   
   Ecuación:  D_ff = LOAD·D + LOAD'·Q
```

> **⚠️ Nunca uses una compuerta AND en la línea de reloj para "deshabilitar" el
> registro.** Eso se llama *clock gating* mal hecho y genera glitches en el reloj que
> disparan el flip-flop en momentos equivocados. **Siempre controla el dato, no el
> reloj.**

### Chips comerciales

| Chip | Descripción |
|---|---|
| `74173` | Registro de 4 bits con habilitación y salidas tri-state |
| `74273` | Registro octal (8 bits) con clear |
| `74373` | Latch octal transparente con tri-state |
| `74374` | Registro octal (flip-flops D) con tri-state |

---

## 2. Registros de desplazamiento

### Idea central
Los flip-flops se conectan **en cadena**: la salida de uno alimenta la entrada del
siguiente. En cada flanco, todos los bits se corren una posición.

```
        ┌────┐   ┌────┐   ┌────┐   ┌────┐
 SI ────┤D  Q├───┤D  Q├───┤D  Q├───┤D  Q├──── SO
        │FF3 │   │FF2 │   │FF1 │   │FF0 │
      ┌▷│    │ ┌▷│    │ ┌▷│    │ ┌▷│    │
      │ └────┘ │ └────┘ │ └────┘ │ └────┘
      │        │        │        │
      └────────┴────────┴────────┴──── CLK

  SI = Serial In (entrada serie)
  SO = Serial Out (salida serie)
```

### Ejemplo de operación (desplazamiento a la derecha)

```
Estado inicial: Q3Q2Q1Q0 = 0000,  SI = 1 en los primeros 4 pulsos, luego 0

  Pulso | SI | Q3 Q2 Q1 Q0
  ------|----|-------------
   inicio| - | 0  0  0  0
    1   | 1  | 1  0  0  0
    2   | 1  | 1  1  0  0
    3   | 1  | 1  1  1  0
    4   | 1  | 1  1  1  1
    5   | 0  | 0  1  1  1
    6   | 0  | 0  0  1  1
    7   | 0  | 0  0  0  1
    8   | 0  | 0  0  0  0
```

### Los 4 modos de entrada/salida

| Modo | Nombre | Descripción |
|---|---|---|
| **SISO** | Serie-entrada / Serie-salida | Los datos entran y salen bit por bit |
| **SIPO** | Serie-entrada / Paralelo-salida | Entran bit por bit, salen todos juntos |
| **PISO** | Paralelo-entrada / Serie-salida | Entran juntos, salen bit por bit |
| **PIPO** | Paralelo-entrada / Paralelo-salida | Es un registro normal |

```
SIPO — conversión SERIE a PARALELO (para recibir datos)
   
   SI ──→ [FF][FF][FF][FF]
              │   │   │   │
              Q3  Q2  Q1  Q0    ← se leen todos a la vez

PISO — conversión PARALELO a SERIE (para transmitir datos)
   
        D3  D2  D1  D0
         │   │   │   │
       [FF][FF][FF][FF] ──→ SO   ← salen uno por uno
```

**Esta es la base de toda comunicación serial** (UART, SPI, I²C). El microcontrolador
tiene el dato en paralelo (8 bits), lo mete a un PISO, y lo saca bit por bit por un
solo cable. Del otro lado, un SIPO lo reconstruye.

---

## 3. Registro universal

Combina todos los modos con dos bits de selección.

```
                  S1 S0
                   │  │
        ┌──────────┴──┴──────────┐
        │                        │
   ─────┤   REGISTRO UNIVERSAL   ├─────
        │      (74194)           │
        └────────────────────────┘
```

| S1 | S0 | Operación |
|---|---|---|
| 0 | 0 | **Retener** (no hace nada) |
| 0 | 1 | **Desplazar a la derecha** |
| 1 | 0 | **Desplazar a la izquierda** |
| 1 | 1 | **Carga paralela** |

### Implementación de cada etapa con MUX 4:1

```
                 ┌───────────┐
   Q_i (retener)─┤ I0        │
   Q_{i+1} (der)─┤ I1        │      ┌────┐
   Q_{i-1} (izq)─┤ I2    Y ──┼──────┤D  Q├──── Q_i
   D_i (carga) ──┤ I3        │   ┌─▷│    │
                 └─────┬─────┘   │  └────┘
                       │        CLK
                    S1  S0
```

**El registro universal es literalmente un MUX 4:1 por cada bit + un flip-flop D.**
Esta idea (multiplexar la entrada del FF según el modo) se usa en todos los diseños
secuenciales complejos.

**Chip comercial:** `74194` (registro universal de 4 bits), `74195`.

---

## 4. Aplicaciones de los registros de desplazamiento

### 4.1 Multiplicación y división por 2

```
Desplazar a la IZQUIERDA = multiplicar por 2
Desplazar a la DERECHA   = dividir entre 2

   0011 (3)  <<1  →  0110 (6)   ✔
   0110 (6)  >>1  →  0011 (3)   ✔
```

**Cuidado con el desplazamiento a la derecha de números con signo:** hay que replicar
el bit de signo (*desplazamiento aritmético*), no meter 0.
```
   1110 (−2)  >>1 lógico     →  0111 (+7)  ✘ MAL
   1110 (−2)  >>1 aritmético →  1111 (−1)  ✔ BIEN
```

### 4.2 Contador en anillo

Un solo `1` circulando. Se realimenta `Q0 → SI`.

```
        ┌────┐   ┌────┐   ┌────┐   ┌────┐
    ┌───┤D  Q├───┤D  Q├───┤D  Q├───┤D  Q├───┐
    │   │FF3 │   │FF2 │   │FF1 │   │FF0 │   │
    │ ┌▷│    │ ┌▷│    │ ┌▷│    │ ┌▷│    │   │
    │ │ └────┘ │ └────┘ │ └────┘ │ └────┘   │
    │ └────────┴────────┴────────┘          │
    └───────────────────────────────────────┘

Secuencia (arrancando en 1000):
   1000 → 0100 → 0010 → 0001 → 1000 → ...
   
   Módulo = n (número de flip-flops) = 4 estados
```

**Ventaja:** no necesita decodificador. Cada salida ya es una fase. **Se usa
directamente para controlar motores paso a paso** (4 fases).

**Desventaja:** desperdicia estados. Con 4 FF podrías tener 16 estados, y solo usas 4.

**Requiere inicialización:** hay que precargar `1000` con PRE'/CLR', o el registro se
queda en `0000` para siempre.

### 4.3 Contador Johnson (anillo torcido)

Igual que el anillo, pero se realimenta `Q0'` (complementado).

```
   ...[FF1][FF0]───┐
                   │
    ┌──────[NOT]───┘
    │
    └──→ SI

Secuencia con 4 FF (arrancando en 0000):
   0000 → 1000 → 1100 → 1110 → 1111 → 0111 → 0011 → 0001 → 0000 → ...
   
   Módulo = 2n = 8 estados con 4 flip-flops  ✔ el doble que el anillo
```

**Propiedad útil:** entre estados consecutivos **solo cambia un bit** (como el código
Gray). Eso lo hace inmune a glitches de decodificación.

**Decodificación:** cada estado se detecta con **una sola AND de 2 entradas**:
```
   Estado 0000 → Q3'·Q0'
   Estado 1000 → Q3·Q2'
   Estado 1100 → Q2·Q1'
   Estado 1110 → Q1·Q0'
   Estado 1111 → Q3·Q0
   Estado 0111 → Q3'·Q2
   ... etc.
```

**Aplicación clásica:** generador de secuencias para motores paso a paso y para
control de fases. **Chip:** `4017` (contador Johnson de década, muy usado en
proyectos).

### 4.4 Generador de secuencias pseudoaleatorias (LFSR)

Se realimenta el XOR de ciertos bits (los "taps").

```
        ┌────┐   ┌────┐   ┌────┐   ┌────┐
    ┌───┤D  Q├───┤D  Q├───┤D  Q├───┤D  Q├──┬──
    │   │FF3 │   │FF2 │   │FF1 │   │FF0 │  │
    │   └────┘   └────┘   └──┬─┘   └────┘  │
    │                        │              │
    │                     ┌──┴──┐           │
    └─────────────────────┤ XOR ├───────────┘
                          └─────┘

Con 4 bits y taps en Q1 y Q0: genera 15 estados distintos antes de repetirse
(2⁴ − 1; el estado 0000 queda excluido porque se auto-sostiene).
```

**Usos reales:** generación de ruido, cifrado simple, pruebas de circuitos (BIST),
códigos de comunicación (CDMA, Bluetooth).

---

## 5. Contadores asíncronos (ripple)

### Idea central
La salida de cada flip-flop sirve de **reloj** para el siguiente. Los flip-flops no
cambian simultáneamente: el cambio se "propaga" (*ripple*).

### Contador ascendente de 4 bits

```
       ┌────┐      ┌────┐      ┌────┐      ┌────┐
   1 ──┤J  Q├──┬───┤J  Q├──┬───┤J  Q├──┬───┤J  Q├──── Q3
       │    │  │   │    │  │   │    │  │   │    │
 CLK ─o▷│   │  └──o▷│   │  └──o▷│   │  └──o▷│   │
       │    │      │    │      │    │      │    │
   1 ──┤K  Q'│     ┤K  Q'│     ┤K  Q'│     ┤K  Q'│
       └────┘      └────┘      └────┘      └────┘
         Q0          Q1          Q2          Q3

   Todos los JK están en modo TOGGLE (J=K=1)
   Cada flip-flop dispara con el flanco de BAJADA del anterior
```

### Secuencia y por qué funciona

```
   CLK  ┐ ┌┐ ┌┐ ┌┐ ┌┐ ┌┐ ┌┐ ┌┐ ┌
        └─┘└─┘└─┘└─┘└─┘└─┘└─┘└─
   
   Q0   ──┐   ┌───┐   ┌───┐   ┌──    f/2   (cambia en cada ↓ de CLK)
          └───┘   └───┘   └───┘
   
   Q1   ────┐       ┌───────┐         f/4   (cambia en cada ↓ de Q0)
            └───────┘       └───
   
   Q2   ────────┐               ┌     f/8
                └───────────────┘
   
   Q3Q2Q1Q0:  0000, 0001, 0010, 0011, 0100, ... 1111, 0000 ...
```

**Cada etapa divide la frecuencia entre 2.** Un contador de n bits divide entre 2ⁿ.

### Contador descendente
Se conecta `Q'` al reloj del siguiente en vez de `Q` (o se usa flanco de subida en
vez de bajada).

### ⚠️ El gran problema: los estados transitorios (glitches)

```
Transición de 0111 (7) a 1000 (8):

   Cada flip-flop tarda 10 ns en conmutar. La cascada tarda:
   
   t=0 ns:   0111  (estado inicial)
   t=10 ns:  0110  ← FF0 cambió, los demás no todavía   ✘ estado falso (6)
   t=20 ns:  0100  ← FF1 cambió                          ✘ estado falso (4)
   t=30 ns:  0000  ← FF2 cambió                          ✘ estado falso (0)
   t=40 ns:  1000  ← FF3 cambió, ¡AHORA sí es correcto!  ✔
   
   Durante 30 ns el contador mostró 6, 4 y 0. ¡Valores que nunca debieron existir!
```

**Consecuencias reales:**

- Si decodificas el estado con compuertas (por ejemplo, para detectar el 8), obtienes
  pulsos espurios.
- Un display de 7 segmentos parpadea con dígitos raros a alta frecuencia.
- Cualquier lógica que lea el contador puede tomar decisiones erróneas.

**Retardo total:** `t_total = n × t_FF`. Con 4 FF de 10 ns → 40 ns → frecuencia máxima
segura de ~25 MHz. Con 8 FF → 80 ns → ~12 MHz.

### Cuándo SÍ usar contadores asíncronos
```
✔ Divisores de frecuencia simples (solo te interesa la última salida)
✔ Aplicaciones lentas donde no decodificas estados intermedios
✔ Cuando el ahorro de compuertas es crítico
✘ NUNCA cuando decodifiques los estados
✘ NUNCA en sistemas rápidos
```

**Chip comercial:** `7493` (contador binario de 4 bits asíncrono), `7490` (década
asíncrona).

---

## 6. Contadores síncronos

### Idea central
**Todos** los flip-flops reciben el **mismo reloj** simultáneamente. La lógica
combinacional decide cuáles deben cambiar. No hay estados transitorios.

### El principio de conteo binario

```
Observa cuándo cambia cada bit al contar:

   Q3 Q2 Q1 Q0
   0  0  0  0
   0  0  0  1    ← Q0 cambia SIEMPRE
   0  0  1  0    ← Q1 cambia cuando Q0 era 1
   0  0  1  1
   0  1  0  0    ← Q2 cambia cuando Q1 y Q0 eran 1
   0  1  0  1
   0  1  1  0
   0  1  1  1
   1  0  0  0    ← Q3 cambia cuando Q2, Q1 y Q0 eran 1
   ...

REGLA: un bit se invierte cuando TODOS los bits menores están en 1.
```

### Ecuaciones (contador ascendente síncrono con FF-T)

```
   T0 = 1
   T1 = Q0
   T2 = Q0 · Q1
   T3 = Q0 · Q1 · Q2
   T4 = Q0 · Q1 · Q2 · Q3
   ...
```

### Diagrama del contador síncrono de 4 bits

```
      1        Q0       Q0·Q1     Q0·Q1·Q2
      │         │          │          │
    ┌─┴──┐   ┌──┴─┐    ┌───┴┐     ┌───┴┐
    │J  Q├─┬─┤J  Q├──┬─┤J  Q├───┬─┤J  Q├── Q3
    │    │ │ │    │  │ │    │   │ │    │
   ▷│    │ │▷│    │  │▷│    │   │▷│    │
    │K   │ │ │K   │  │ │K   │   │ │K   │
    └────┘ │ └────┘  │ └────┘   │ └────┘
     Q0    │  Q1     │  Q2      │  Q3
           │         │          │
           └─[AND]───┘          │
                  └───[AND]─────┘
    
    CLK ──────┴────────┴─────────┴────────  (común a TODOS)
```

### Dos arquitecturas de acarreo

```
ACARREO SERIE (ripple carry):
   T1 = Q0
   T2 = T1 · Q1  = Q0·Q1
   T3 = T2 · Q2  = Q0·Q1·Q2
   
   Menos compuertas, pero los AND se encadenan → más lento
   
ACARREO PARALELO (look-ahead):
   T1 = Q0
   T2 = Q0 · Q1              ← AND de 2 entradas, directo
   T3 = Q0 · Q1 · Q2         ← AND de 3 entradas, directo
   T4 = Q0 · Q1 · Q2 · Q3    ← AND de 4 entradas, directo
   
   Más compuertas, pero todos los AND operan en paralelo → más rápido ✔
```

### Comparación asíncrono vs. síncrono

| | Asíncrono (ripple) | Síncrono |
|---|---|---|
| Reloj | En cascada | Común a todos |
| Lógica extra | Ninguna | AND en cada etapa |
| Estados transitorios | **Sí** (glitches) | **No** |
| Velocidad | `n × t_FF` | `t_FF + t_AND` |
| Compuertas | Mínimo | Más |
| Uso | Divisores simples | **Todo lo demás** |

---

## 7. Contadores de módulo N

### Idea central
Un contador de `n` flip-flops cuenta naturalmente hasta `2ⁿ`. Para que cuente hasta un
número distinto (por ejemplo, 0 a 9), hay que **forzar el reinicio**.

---

### Método 1: Reset asíncrono (el más simple)

**Se detecta el estado N y se usa para activar el CLEAR.**

### Ejemplo resuelto — Contador de década (módulo 10, cuenta 0 a 9)

```
Necesitamos 4 flip-flops (2⁴=16 ≥ 10).
Queremos que después del 9 (1001) regrese a 0.

Detectamos el estado 10 (1010) y lo usamos para borrar:

   CLR' = (Q3 · Q1)'      ← NAND de Q3 y Q1
   
   ¿Por qué Q3·Q1? Porque 1010 es el primer estado donde ambos son 1.
   (Q3=1 y Q1=1 no ocurre en ningún estado de 0 a 9.)

        Q3    Q1
         │     │
       ┌─┴─────┴─┐
       │  NAND   ├──→ a todos los CLR' de los flip-flops
       └─────────┘
```

**Secuencia real:** 0,1,2,...,9, **10 (fugaz)**, 0, 1, ...

### ⚠️ El problema del reset asíncrono: el estado fugaz

```
El estado 1010 EXISTE brevemente (unos 20-30 ns) antes de que el CLEAR
lo borre. Esto causa:

  - Un glitch en las salidas (visible en el osciloscopio)
  - Si decodificas los estados, aparece un pulso espurio en el "10"
  - Peor: si los flip-flops tienen tiempos de CLEAR distintos, ALGUNOS
    se borran y otros no, y el contador puede atorarse en un estado raro

  Q1  ────┐  ┌─┐            ← el glitch de 20 ns
          └──┘ └───────
```

**Es aceptable en aplicaciones lentas** (contar segundos, por ejemplo), pero es mala
práctica en diseño profesional.

---

### Método 2: Reset síncrono (la forma correcta)

En vez de usar CLEAR asíncrono, se usa la **carga síncrona** o se diseña la lógica
para que el siguiente estado después del 9 sea el 0.

```
Con un contador con carga paralela (74163):
   
   Detecta el estado 9 (1001) → activa LOAD' con las entradas en 0000
   
   LOAD' = (Q3 · Q0)'      ← detecta el 9
   D3D2D1D0 = 0000
   
   En el SIGUIENTE flanco de reloj, se carga el 0000.
   El estado 1010 NUNCA existe.  ✔
```

**Diferencia clave:**
```
74161 / 74163:  ambos son contadores de 4 bits con carga
   74161 → CLEAR ASÍNCRONO
   74163 → CLEAR SÍNCRONO   ← este es el bueno
```

---

### Método 3: Diseño desde cero con tablas de excitación

Es el método general que también sirve para secuencias arbitrarias (módulo 09).

### Ejemplo resuelto — Contador módulo 5 síncrono con FF-JK

```
PASO 1 — Estados: 000 → 001 → 010 → 011 → 100 → 000 (5 estados, 3 FF)

PASO 2 — Tabla de estados presente/siguiente + excitación JK:

  Presente     Siguiente    J2 K2  J1 K1  J0 K0
  Q2 Q1 Q0     Q2 Q1 Q0
  ---------    ---------    ------------------
  0  0  0      0  0  1      0  X   0  X   1  X
  0  0  1      0  1  0      0  X   1  X   X  1
  0  1  0      0  1  1      0  X   X  0   1  X
  0  1  1      1  0  0      1  X   X  1   X  1
  1  0  0      0  0  0      X  1   0  X   0  X
  1  0  1      X (no usado) X  X   X  X   X  X
  1  1  0      X (no usado) X  X   X  X   X  X
  1  1  1      X (no usado) X  X   X  X   X  X

  (Recuerda la tabla de excitación del FF-JK, módulo 07 sección 11:
     0→0: J=0, K=X      0→1: J=1, K=X
     1→0: J=X, K=1      1→1: J=X, K=0)

PASO 3 — Karnaugh para cada entrada (usando los don't care):

  J2:                              K2:
        Q1Q0                            Q1Q0
       00  01  11  10                  00  01  11  10
  Q2=0 │0│ 0 │ 1 │ 0 │            Q2=0 │X│ X │ X │ X │
  Q2=1 │X│ X │ X │ X │            Q2=1 │1│ X │ X │ X │
  
  J2 = Q1·Q0                       K2 = 1

  J1:                              K1:
       00  01  11  10                  00  01  11  10
  Q2=0 │0│ 1 │ X │ X │            Q2=0 │X│ X │ 1 │ 0 │
  Q2=1 │0│ X │ X │ X │            Q2=1 │X│ X │ X │ X │
  
  J1 = Q2'·Q0                      K1 = Q0

  J0:                              K0:
       00  01  11  10                  00  01  11  10
  Q2=0 │1│ X │ X │ 1 │            Q2=0 │X│ 1 │ 1 │ X │
  Q2=1 │0│ X │ X │ X │            Q2=1 │X│ X │ X │ X │
  
  J0 = Q2'                         K0 = 1

PASO 4 — Ecuaciones finales:
  J2 = Q1·Q0    K2 = 1
  J1 = Q2'·Q0   K1 = Q0
  J0 = Q2'      K0 = 1

PASO 5 — Verificar los estados no usados (¡importante!):
  Si por ruido el contador cae en 101, 110 o 111, ¿regresa a la secuencia?
  
  Estado 101 (Q2=1,Q1=0,Q0=1):
     J2 = 0·1 = 0,  K2 = 1  →  Q2: 1→0
     J1 = 0·1 = 0,  K1 = 1  →  Q1: 0→0
     J0 = 0,        K0 = 1  →  Q0: 1→0
     Siguiente estado: 000  ✔ ¡Regresa a la secuencia!
     
  Estado 110:  J2=0,K2=1 → Q2→0;  J1=X..., calculando: J1=Q2'Q0=0, K1=Q0=0 → Q1 retiene=1
               J0=Q2'=0, K0=1 → Q0→0
     Siguiente: 010  ✔ Regresa
     
  Estado 111:  J2=1·1=1,K2=1 → toggle → Q2→0
               J1=0·1=0, K1=1 → Q1→0
               J0=0, K0=1 → Q0→0
     Siguiente: 000  ✔ Regresa
     
  El contador es AUTO-CORRECTIVO.  ✔ (No siempre pasa: hay que verificarlo)
```

> **⚠️ Los estados no usados SÍ se preguntan en examen.** Un contador que se atora en
> un estado no usado es un diseño defectuoso. Siempre verifica que todos los estados
> no usados regresen a la secuencia, o fuerza el diseño para que lo hagan.

---

## 8. Contadores ascendente/descendente

### Idea central
Una señal `U/D'` selecciona la dirección. El truco es multiplexar entre `Q` y `Q'`
para generar el acarreo.

```
   Contando HACIA ARRIBA:  Ti = Q0·Q1·...·Q(i-1)
   Contando HACIA ABAJO:   Ti = Q0'·Q1'·...·Q(i-1)'
   
   Combinando:
   
   Ti = U·(Q0·Q1·...) + U'·(Q0'·Q1'·...)
```

```
Para el bit 1:
   T1 = U·Q0 + U'·Q0'
   
   Esto es un XNOR:  T1 = (U ⊕ Q0)'
   
Para el bit 2:
   T2 = U·Q0·Q1 + U'·Q0'·Q1'
```

**Chip comercial:** `74191` (binario up/down), `74193` (binario up/down con dos
entradas de reloj separadas), `74192` (década up/down).

### El 74193 (el más usado en laboratorio)

```
                ┌─────────────┐
         B ─────┤ 1     16 ├── VCC
        QB ─────┤ 2     15 ├── A
        QA ─────┤ 3   7 14 ├── CLR   (asíncrono, activo ALTO)
      CPD ──────┤ 4   4 13 ├── BO'   (borrow out)
      CPU ──────┤ 5   1 12 ├── CO'   (carry out)
        QC ─────┤ 6   9 11 ├── LOAD' (carga paralela, activo bajo)
        QD ─────┤ 7   3 10 ├── C
       GND ─────┤ 8      9 ├── D
                └─────────────┘

   CPU = clock para contar hacia ARRIBA (el otro debe estar en 1)
   CPD = clock para contar hacia ABAJO
   CO' = pulso cuando llega a 15 (para cascada)
   BO' = pulso cuando llega a 0
```

**Cascada de dos 74193 para contar de 0 a 255:**
```
   CO' del chip #1  →  CPU del chip #2
   BO' del chip #1  →  CPD del chip #2
```

---

## 9. Contadores comerciales

| Chip | Tipo | Módulo | Notas |
|---|---|---|---|
| `7490` | Asíncrono | 10 (2×5) | Década clásica; hay que unir QA a CKB |
| `7492` | Asíncrono | 12 | |
| `7493` | Asíncrono | 16 (2×8) | Binario de 4 bits |
| `74160` | Síncrono | 10 | Clear asíncrono, carga síncrona |
| `74161` | Síncrono | 16 | Clear **asíncrono** |
| `74162` | Síncrono | 10 | Clear **síncrono** |
| `74163` | Síncrono | 16 | Clear **síncrono** ← el mejor |
| `74190/191` | Síncrono up/down | 10 / 16 | Un solo reloj + entrada U/D' |
| `74192/193` | Síncrono up/down | 10 / 16 | Dos entradas de reloj |
| `4017` | Johnson | 10 salidas decodificadas | CMOS, muy usado en proyectos |
| `4020/4040` | Asíncrono | 2¹⁴ / 2¹² | Divisores de frecuencia grandes |

### Pinout del 74163

```
                ┌─────────────┐
      CLR' ─────┤ 1     16 ├── VCC
       CLK ─────┤ 2     15 ├── RCO   (ripple carry out)
         A ─────┤ 3   7 14 ├── QA
         B ─────┤ 4   4 13 ├── QB
         C ─────┤ 5   1 12 ├── QC
         D ─────┤ 6   6 11 ├── QD
       ENP ─────┤ 7   3 10 ├── ENT
       GND ─────┤ 8      9 ├── LOAD'
                └─────────────┘

   ENP y ENT: habilitación de conteo (ambas deben estar en 1 para contar)
   RCO: se activa cuando el contador llega a 15 Y ENT=1  → para cascada
   LOAD': carga síncrona de A,B,C,D
   CLR': clear SÍNCRONO
```

### Cascada de dos 74163 (contador de 8 bits)

```
   ┌─────────────┐              ┌─────────────┐
   │  74163 #1   │ RCO          │  74163 #2   │
   │  (LSB)      ├─────────────→│  (MSB)      │
   │  ENP=1      │              │  ENT ←──────┘
   │  ENT=1      │              │  ENP=1      │
   └─────────────┘              └─────────────┘
       CLK ─────────┬────────────────┘
                    (mismo reloj a los dos)
```

**Importante:** ambos chips comparten el reloj (es síncrono). El `RCO` del primero
habilita al segundo, no lo relojea.

---

## 10. Aplicaciones

### 10.1 Divisor de frecuencia

```
Tienes un cristal de 4 MHz y necesitas 1 Hz para un reloj digital.

   Factor de división = 4 000 000 / 1 = 4 000 000

   ¿Cuántos bits? 2²² = 4 194 304 (cercano pero no exacto)
   
   Solución práctica: cascada de contadores de década
   4 MHz → ÷10 → 400 kHz → ÷10 → 40 kHz → ÷10 → 4 kHz
        → ÷10 → 400 Hz → ÷10 → 40 Hz → ÷40 → 1 Hz
        
   O directamente: seis 7490 en cascada (÷10⁶) → 4 Hz, luego un ÷4.
```

### 10.2 Reloj digital (el proyecto clásico)

```
   Cristal      ÷N        Segundos      Minutos        Horas
   32.768 kHz → ÷32768 → [mod 60] ──→ [mod 60] ──→ [mod 24]
                 (÷2¹⁵)      │             │             │
                  = 1 Hz     ↓             ↓             ↓
                          Display       Display       Display
                          (2 dígitos)  (2 dígitos)   (2 dígitos)
                          
   Cada "mod 60" son dos contadores: uno mod 10 (unidades) y uno mod 6 (decenas)
   
   El cristal de 32.768 kHz existe precisamente porque 32768 = 2¹⁵,
   así que 15 flip-flops en cascada dan exactamente 1 Hz. ✔
```

### 10.3 Medidor de frecuencia

```
   Señal de entrada ──→ [CONTADOR] ──→ [LATCH] ──→ [DISPLAY]
                            ▲            ▲
                            │            │
   Base de tiempo ──────────┴────────────┘
   (compuerta de 1 segundo)
   
   PRINCIPIO: cuenta cuántos pulsos llegan en exactamente 1 segundo.
              Ese número ES la frecuencia en Hz.
              
   Secuencia:
     1. Reset del contador
     2. Habilitar la compuerta durante 1 s exacto
     3. Cerrar la compuerta
     4. Transferir el conteo al latch (para que el display no parpadee)
     5. Repetir
```

### 10.4 Control de motor paso a paso

```
   Motor unipolar de 4 fases:
   
   Contador en anillo (4017 o registro de desplazamiento):
      1000 → 0100 → 0010 → 0001 → repetir     (paso completo, una fase)
      
   Secuencia de medio paso (8 estados, más suave):
      1000 → 1100 → 0100 → 0110 → 0010 → 0011 → 0001 → 1001
      ← esto es exactamente un contador JOHNSON de 4 bits
      
   Cada salida va a un transistor (módulo 00, sección 6) que maneja
   una bobina, con su diodo de retorno.
   
   La FRECUENCIA del reloj determina la VELOCIDAD del motor.
   La DIRECCIÓN se cambia invirtiendo el sentido del desplazamiento.
```

**Esto lo vas a usar en Mecatrónica constantemente.**

### 10.5 Generador de PWM

```
   ┌──────────┐          ┌────────────┐
   │ CONTADOR ├─────────→│ COMPARADOR ├──→ salida PWM
   │  0 a 255 │          │  (7485)    │
   └──────────┘          └─────┬──────┘
                               │
                       valor de ciclo de trabajo
                       
   El contador barre de 0 a 255 continuamente.
   El comparador da 1 mientras contador < valor.
   
   Si valor = 64  →  ciclo de trabajo = 64/256 = 25 %
   Si valor = 192 →  ciclo de trabajo = 75 %
   
   Frecuencia PWM = f_reloj / 256
```

**Aplicación directa:** control de velocidad de motores DC, atenuación de LEDs,
control de servomotores.

---

## ⚠️ Errores típicos del módulo 08

1. **Poner una AND en la línea de reloj** para habilitar/deshabilitar. Genera glitches.
   Usa un MUX en la entrada D.
2. **Usar un contador asíncrono y luego decodificar sus estados.** Glitches
   garantizados.
3. **Olvidar inicializar un contador en anillo.** Se queda en 0000 para siempre.
4. **No verificar los estados no usados** en un contador de módulo N. Puede atorarse.
5. **Usar 74161 (clear asíncrono) cuando querías 74163 (síncrono).**
6. **En el reset asíncrono, detectar el estado N−1 en vez del N.** El contador cuenta
   uno menos de lo esperado.
7. **En cascada de 74163, conectar el RCO al reloj del segundo.** Va a ENT, no a CLK.
8. **Olvidar los capacitores de desacoplo.** Los contadores conmutan muchas salidas a
   la vez y generan picos de corriente enormes.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Registro de desplazamiento | Comunicación serial (UART, SPI), 11 (VHDL) |
| Contador síncrono | 09 (es un caso particular de máquina de estados) |
| Contador Johnson | Control de motores paso a paso |
| PWM | 12 (conversión D/A por PWM), control de motores |
| Divisor de frecuencia | Generación de bases de tiempo en microcontroladores |
| Medidor de frecuencia | Instrumentación, medición de velocidad con encoder |

---

## 📝 Ejercicios

**Nivel 1 — Registros**

1. Dibuja un registro de 4 bits con carga habilitada usando MUX 2:1 y FF-D.
2. Explica por qué está mal poner una AND en la línea de reloj para deshabilitar.
3. Con un registro de desplazamiento de 8 bits, ¿cuántos ciclos de reloj se necesitan
   para cargar un byte en serie? ¿Y para sacarlo?

**Nivel 2 — Desplazamiento**

4. Dibuja el diagrama de tiempos de un registro de desplazamiento de 4 bits con
   `SI = 1,0,1,1,0,0` durante 6 ciclos, partiendo de 0000.
5. Diseña un contador en anillo de 5 estados. ¿Cómo lo inicializas?
6. Diseña un contador Johnson de 3 flip-flops. Escribe su secuencia completa y las
   ecuaciones de decodificación de cada estado.
7. Diseña un LFSR de 4 bits con taps en Q3 y Q2. Escribe la secuencia completa e
   indica cuántos estados distintos genera.

**Nivel 3 — Contadores asíncronos**

8. Dibuja un contador asíncrono descendente de 3 bits con FF-JK.
9. Analiza todos los estados transitorios en la transición 1111 → 0000 de un contador
   asíncrono de 4 bits, suponiendo 12 ns por flip-flop.
10. Un contador asíncrono de 6 bits usa FF con tPD = 15 ns. ¿Cuál es su frecuencia
    máxima de operación?

**Nivel 4 — Contadores síncronos**

11. Diseña un contador síncrono de 3 bits ascendente con FF-T. Escribe las ecuaciones.
12. Diseña un contador síncrono módulo 6 (0 a 5) con FF-JK. Incluye las tablas de
    excitación, los mapas de Karnaugh, las ecuaciones y la verificación de estados no
    usados.
13. Diseña un contador que siga la secuencia 0 → 3 → 5 → 6 → 0 con FF-D.
14. Diseña un contador módulo 12 usando un 74163 con carga síncrona.

**Nivel 5 — Aplicaciones**

15. Diseña un divisor que convierta 1 MHz en 1 kHz. ¿Cuántos chips necesitas y de qué
    tipo?
16. Diseña el circuito completo de un contador de 0 a 99 con dos displays de 7
    segmentos: dos 7490 (o 74160) + dos 7447 + dos displays. Dibuja el diagrama.
17. Diseña un generador de PWM de 4 bits (16 niveles) con un 74163 y un 7485. Calcula
    la frecuencia de salida si el reloj es de 160 kHz.
18. Diseña el circuito de control de un motor paso a paso de 4 fases con secuencia de
    medio paso (8 estados), incluyendo los transistores de potencia y los diodos de
    retorno.
19. Diseña un contador de piezas para una banda transportadora: un sensor da un pulso
    por pieza, se muestra la cuenta en 3 displays (0–999) y hay un botón de reset.
    Incluye el antirrebote del sensor.

---

## ✅ Checklist del módulo 08

- [ ] Dibujar un registro con carga habilitada correctamente (MUX, no clock gating)
- [ ] Explicar los 4 modos SISO, SIPO, PISO, PIPO y dónde se usa cada uno
- [ ] Diseñar un contador en anillo y uno Johnson, con sus secuencias
- [ ] Explicar por qué un contador asíncrono genera estados transitorios
- [ ] Deducir las ecuaciones `Ti = Q0·Q1·...·Q(i−1)` de un contador síncrono
- [ ] Diseñar un contador de módulo N con reset asíncrono y con reset síncrono
- [ ] Explicar la diferencia entre el 74161 y el 74163
- [ ] Diseñar desde cero un contador de secuencia arbitraria con tablas de excitación
- [ ] Verificar los estados no usados
- [ ] Conectar contadores en cascada correctamente
- [ ] Diseñar un divisor de frecuencia para un valor dado

**Siguiente:** [`09-maquinas-de-estado.md`](09-maquinas-de-estado.md)
