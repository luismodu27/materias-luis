# Módulo 09 — Máquinas de estado finitas (FSM)

> **El tema más importante para tu carrera.** Cualquier sistema de control secuencial
> —un semáforo, una lavadora, un brazo robótico, un protocolo de comunicación— se
> describe como una máquina de estados. Y es lo que va a caer en el examen final.

---

## Índice
1. [Qué es una máquina de estados](#1-qué-es-una-máquina-de-estados)
2. [Moore vs. Mealy](#2-moore-vs-mealy)
3. [Diagrama de estados](#3-diagrama-de-estados)
4. [Procedimiento de diseño completo](#4-procedimiento-de-diseño-completo)
5. [Ejemplo resuelto 1: detector de secuencia (Moore)](#5-ejemplo-1-detector-de-secuencia-moore)
6. [Ejemplo resuelto 2: el mismo en Mealy](#6-ejemplo-2-el-mismo-detector-en-mealy)
7. [Ejemplo resuelto 3: semáforo](#7-ejemplo-3-semáforo)
8. [Ejemplo resuelto 4: control de motor con fin de carrera](#8-ejemplo-4-control-de-motor)
9. [Asignación de estados](#9-asignación-de-estados)
10. [Estados no usados y recuperación](#10-estados-no-usados)
11. [Minimización de estados](#11-minimización-de-estados)
12. [Ejercicios](#-ejercicios)

---

## 1. Qué es una máquina de estados

### Idea central
Un sistema que **recuerda en qué situación está** y que, según esa situación y las
entradas actuales, decide qué hacer y a qué situación pasar.

### Ejemplo cotidiano: un torniquete de metro

```
   ESTADOS:  BLOQUEADO,  DESBLOQUEADO
   ENTRADAS: moneda, empujón
   SALIDAS:  luz roja / luz verde

   Estando BLOQUEADO:
      si insertas moneda  → pasa a DESBLOQUEADO
      si empujas          → se queda BLOQUEADO (y suena alarma)

   Estando DESBLOQUEADO:
      si empujas          → pasa a BLOQUEADO
      si insertas moneda  → se queda DESBLOQUEADO (perdiste tu moneda)
```

Ese es exactamente el nivel de abstracción de una FSM.

### Arquitectura general de una FSM

```
                    ┌──────────────────┐
  Entradas ────────→│                  │
                    │   LÓGICA DEL     │──→ Siguiente estado
              ┌────→│ SIGUIENTE ESTADO │        │
              │     │  (combinacional) │        │
              │     └──────────────────┘        │
              │                                 ↓
              │                        ┌────────────────┐
              │                        │   REGISTRO DE  │
              │                        │     ESTADO     │◄── CLK
              │                        │  (flip-flops)  │
              │                        └───────┬────────┘
              │                                │
              └────────────────────────────────┤ Estado actual
                                               │
                    ┌──────────────────┐       │
  Entradas ────────→│  LÓGICA DE       │◄──────┘
  (solo en Mealy)   │    SALIDA        │──→ Salidas
                    │ (combinacional)  │
                    └──────────────────┘
```

**Los tres bloques:**

1. **Registro de estado** — flip-flops que guardan en qué estado estás
2. **Lógica del siguiente estado** — combinacional, decide a dónde ir
3. **Lógica de salida** — combinacional, decide qué hacer

---

## 2. Moore vs. Mealy

> **La distinción se pregunta SIEMPRE.** Apréndela bien.

```
MÁQUINA DE MOORE                    MÁQUINA DE MEALY

Salida = f(estado)                  Salida = f(estado, entradas)

La salida depende SOLO del estado   La salida depende del estado Y de las
actual                              entradas actuales

La salida se escribe DENTRO         La salida se escribe SOBRE LA FLECHA
del círculo del estado              (junto a la entrada)

    ┌───────┐                            entrada / salida
    │  S1   │                        ────────────────────→
    │ out=1 │                       (S1)                (S2)
    └───────┘

Salida SÍNCRONA (cambia solo        Salida ASÍNCRONA (cambia en cuanto
en el flanco de reloj)              cambia la entrada)

Más estados, más robusta            Menos estados, más rápida

Sin glitches en la salida           Puede tener glitches
```

### Comparación visual de las formas de onda

```
   CLK    ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐
        ──┘ └─┘ └─┘ └─┘ └─┘ └──

   Entrada  ────┐     ┌────────
                └─────┘

   Salida MOORE  ──────┐   ┌────    ← cambia solo en flancos
                       └───┘

   Salida MEALY  ────┐    ┌──────   ← cambia en cuanto cambia la entrada
                     └────┘            (un ciclo antes que Moore)
```

### Cuál usar

| Situación | Recomendación |
|---|---|
| La salida controla algo crítico (motor, válvula) | **Moore** (sin glitches) |
| Necesitas respuesta lo más rápida posible | **Mealy** (un ciclo antes) |
| Vas a encadenar con otra FSM | **Moore** (evita lazos combinacionales) |
| Quieres menos flip-flops | **Mealy** (menos estados) |
| **En clase / examen, si no especifican** | **Moore** (más fácil de verificar) |

---

## 3. Diagrama de estados

### Notación de Moore

```
              entrada=0
              ┌─────┐
              │     ▼
        ┌─────────────┐    entrada=1    ┌─────────────┐
   ────→│     S0      │───────────────→│      S1     │
        │  salida=0   │                 │  salida=1   │
        └─────────────┘←────────────────└─────────────┘
                          entrada=0
                          
   Elementos:
     Círculo    = un estado (con su nombre y su salida)
     Flecha     = una transición
     Etiqueta   = la condición de entrada que causa la transición
     Flecha suelta al inicio = estado de arranque (reset)
```

### Notación de Mealy

```
             0/0
            ┌───┐
            │   ▼
        ┌────────┐    1/1     ┌────────┐
   ────→│   S0   │──────────→│   S1   │
        └────────┘←───────────└────────┘
                    0/0
                    
   La etiqueta es  entrada / salida
```

### Reglas para dibujar un diagrama correcto

```
1. Cada estado debe tener una transición definida para CADA combinación
   posible de entradas. Si tienes 2 entradas, cada estado necesita 4 flechas
   salientes (o menos, si usas condiciones agrupadas como "X" o "else").

2. Las transiciones deben ser MUTUAMENTE EXCLUYENTES (no puede haber dos
   flechas válidas al mismo tiempo desde el mismo estado).

3. Debe haber un estado inicial claramente marcado.

4. Todos los estados deben ser ALCANZABLES desde el estado inicial.

5. Nombra los estados con algo descriptivo (S0, S1... o mejor: ESPERA,
   AVANZANDO, ALARMA).
```

---

## 4. Procedimiento de diseño completo

> **Memoriza estos 9 pasos.** Es el algoritmo que resuelve cualquier problema de FSM.

```
PASO 1 — Entender el problema. Identificar entradas, salidas y qué debe
         "recordar" el sistema.

PASO 2 — Dibujar el DIAGRAMA DE ESTADOS. (El paso más creativo y el más
         importante. Si el diagrama está mal, todo lo demás está mal.)

PASO 3 — Construir la TABLA DE ESTADOS (presente / siguiente / salida).

PASO 4 — Minimizar estados si es posible (sección 11).

PASO 5 — ASIGNACIÓN DE ESTADOS: darle un código binario a cada estado.
         Número de flip-flops = ⌈log₂(número de estados)⌉

PASO 6 — Construir la TABLA DE TRANSICIÓN con los códigos binarios.

PASO 7 — Elegir el tipo de flip-flop y aplicar su TABLA DE EXCITACIÓN
         para obtener las entradas de cada FF.

PASO 8 — SIMPLIFICAR con Karnaugh cada entrada de flip-flop y cada salida.

PASO 9 — DIBUJAR el circuito y VERIFICAR (simular, revisar estados no usados).
```

---

## 5. Ejemplo 1: detector de secuencia (Moore)

> **El problema clásico de examen.** Estúdialo hasta poder reproducirlo de memoria.

### Enunciado
*Diseña una máquina de Moore que detecte la secuencia **1011** en una entrada serie
`X`. La salida `Z` se pone en 1 cuando se detecta la secuencia. Se permiten
solapamientos (la secuencia `1011011` contiene dos ocurrencias).*

---

### PASO 1 — Análisis

```
Entrada:  X (1 bit, serie)
Salida:   Z (1 bit)

¿Qué debe recordar el sistema? Cuánto de la secuencia lleva reconocido.

Estados necesarios:
   S0: no he reconocido nada
   S1: reconocí "1"
   S2: reconocí "10"
   S3: reconocí "101"
   S4: reconocí "1011"  → SALIDA = 1
```

---

### PASO 2 — Diagrama de estados

```
Razonamiento para cada transición:

Desde S0 (nada reconocido):
   X=1 → llevo "1"      → S1
   X=0 → sigo sin nada  → S0

Desde S1 (llevo "1"):
   X=0 → llevo "10"     → S2
   X=1 → llevo "11", pero el último 1 puede empezar una nueva secuencia → S1

Desde S2 (llevo "10"):
   X=1 → llevo "101"    → S3
   X=0 → llevo "100", inútil, empiezo de cero → S0

Desde S3 (llevo "101"):
   X=1 → ¡llevo "1011"! → S4  (detectado)
   X=0 → llevo "1010", pero el "10" final sirve como inicio → S2

Desde S4 (acabo de detectar "1011"):
   X=1 → el "11" final... el último "1" puede iniciar otra → S1
         (con solapamiento: "1011" + "1" = tengo "1" reconocido)
   X=0 → el "10" final sirve → S2
         (con solapamiento: "1011" + "0"... el último "1" y este "0" dan "10") 
```

```
                            X=1
                          ┌─────┐
                          │     ▼
      X=0     ┌──────┐   ┌──────────┐      X=0     ┌──────────┐
     ┌───┐    │ Z=0  │   │   S1     │─────────────→│    S2    │
     │   ▼    │      │   │  Z=0     │              │   Z=0    │
   ┌──────────┐ X=1  │   └──────────┘              └──────────┘
   │    S0    │──────┘        ▲                          │  ▲
   │   Z=0    │               │                     X=1  │  │ X=0
   └──────────┘               │ X=1                      ▼  │
        ▲                     │                    ┌──────────┐
        │ X=0                 │                    │    S3    │
        └─────────────────────┼────────────────────│   Z=0    │
                              │                    └──────────┘
                              │                          │ X=1
                        ┌──────────┐                     ▼
                        │    S4    │←────────────────────┘
                        │   Z=1    │
                        └──────────┘
                          │      │
                       X=1│      │X=0
                          ▼      ▼
                        (S1)   (S2)
```

---

### PASO 3 — Tabla de estados

| Estado presente | Siguiente (X=0) | Siguiente (X=1) | Salida Z |
|---|---|---|---|
| S0 | S0 | S1 | 0 |
| S1 | S2 | S1 | 0 |
| S2 | S0 | S3 | 0 |
| S3 | S2 | S4 | 0 |
| S4 | S2 | S1 | **1** |

---

### PASO 5 — Asignación de estados

```
5 estados → necesito ⌈log₂(5)⌉ = 3 flip-flops

Asignación binaria secuencial:
   S0 = 000
   S1 = 001
   S2 = 010
   S3 = 011
   S4 = 100
   
   Estados no usados: 101, 110, 111
```

---

### PASO 6 — Tabla de transición

| Q2 Q1 Q0 | X | Q2⁺ Q1⁺ Q0⁺ | Z |
|---|---|---|---|
| 0 0 0 (S0) | 0 | 0 0 0 | 0 |
| 0 0 0 (S0) | 1 | 0 0 1 | 0 |
| 0 0 1 (S1) | 0 | 0 1 0 | 0 |
| 0 0 1 (S1) | 1 | 0 0 1 | 0 |
| 0 1 0 (S2) | 0 | 0 0 0 | 0 |
| 0 1 0 (S2) | 1 | 0 1 1 | 0 |
| 0 1 1 (S3) | 0 | 0 1 0 | 0 |
| 0 1 1 (S3) | 1 | 1 0 0 | 0 |
| 1 0 0 (S4) | 0 | 0 1 0 | **1** |
| 1 0 0 (S4) | 1 | 0 0 1 | **1** |
| 1 0 1 | X | d d d | d |
| 1 1 0 | X | d d d | d |
| 1 1 1 | X | d d d | d |

---

### PASO 7 — Con flip-flops D (los más simples: `D = Q⁺`)

```
D2 = Q2⁺,   D1 = Q1⁺,   D0 = Q0⁺
```

---

### PASO 8 — Simplificación con Karnaugh

**Para D2** (vale 1 solo en Q2Q1Q0=011 con X=1):

```
              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
Q2Q1=00│  0  │  0  │  0  │  0  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=01│  0  │  0  │  1  │  0  │   ← Q2Q1=01, Q0=1, X=1 → 1
       ├─────┼─────┼─────┼─────┤
Q2Q1=11│  d  │  d  │  d  │  d  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=10│  0  │  0  │  d  │  d  │
       └─────┴─────┴─────┴─────┘

Grupo con don't cares: (Q1Q0X = 111) sin importar Q2
D2 = Q1·Q0·X
```

**Para D1** (vale 1 en: S1/X=0 → 010; S2/X=1 → 011; S3/X=0 → 010; S4/X=0 → 010):

```
Renglones donde Q1⁺ = 1:
   001,X=0  (Q2Q1Q0X = 0010)
   010,X=1  (0101)
   011,X=0  (0110)
   100,X=0  (1000)

              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
Q2Q1=00│  0  │  0  │  0  │  1  │   ← Q0=1,X=0
       ├─────┼─────┼─────┼─────┤
Q2Q1=01│  0  │  1  │  0  │  1  │   ← Q0=0,X=1  y  Q0=1,X=0
       ├─────┼─────┼─────┼─────┤
Q2Q1=11│  d  │  d  │  d  │  d  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=10│  1  │  0  │  d  │  d  │   ← Q0=0,X=0
       └─────┴─────┴─────┴─────┘

Grupos (aprovechando don't cares):
  G1: Q0=1, X=0 en las filas 00, 01, 11 (con d) → Q0·X'
  G2: Q2Q1=01, Q0=0, X=1 → Q1·Q0'·X   (con el don't care de la fila 11: Q1·Q0'·X)
  G3: Q2Q1=10, Q0=0, X=0 → Q2·Q0'·X'  (con d de la fila 11: se puede ampliar)
  
D1 = Q0·X' + Q1·Q0'·X + Q2·Q0'·X'
```

**Para D0** (vale 1 en: S0/X=1 → 001; S1/X=1 → 001; S3/X=0... no; S4/X=1 → 001):

```
Renglones donde Q0⁺ = 1:
   000,X=1   (0001)
   001,X=1   (0011)
   010,X=1   (0101)  ← S2 con X=1 va a S3 = 011, Q0⁺=1 ✔
   100,X=1   (1001)

Observa: en TODOS los casos X=1. Y ¿en cuáles X=1 NO da Q0⁺=1?
   011,X=1 → S4 = 100, Q0⁺=0   ← este es el único

              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
Q2Q1=00│  0  │  1  │  1  │  0  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=01│  0  │  1  │  0  │  0  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=11│  d  │  d  │  d  │  d  │
       ├─────┼─────┼─────┼─────┤
Q2Q1=10│  0  │  1  │  d  │  d  │
       └─────┴─────┴─────┴─────┘

Grupos:
  G1: X=1, Q0=0 (columna 01) en todas las filas → Q0'·X
  G2: X=1, Q0=1, Q1=0 → Q1'·Q0·X  (con don't cares se puede ampliar a Q1'·X)
  
D0 = Q0'·X + Q1'·X = X·(Q0' + Q1')
```

**Para Z** (vale 1 solo en el estado S4 = 100):

```
Z = Q2·Q1'·Q0'

Con don't cares (101, 110, 111 no ocurren):
Z = Q2      ← ¡mucho más simple!  ✔
```

---

### PASO 9 — Circuito y verificación

```
Ecuaciones finales:
   D2 = Q1·Q0·X
   D1 = Q0·X' + Q1·Q0'·X + Q2·Q0'·X'
   D0 = X·(Q0' + Q1')
   Z  = Q2

Verificación con la entrada 1 0 1 1 0 1 1:

   Ciclo | X | Estado actual | Siguiente | Z
   ------|---|---------------|-----------|---
     0   | - | S0 (000)      |           | 0
     1   | 1 | S0            | S1 (001)  | 0
     2   | 0 | S1            | S2 (010)  | 0
     3   | 1 | S2            | S3 (011)  | 0
     4   | 1 | S3            | S4 (100)  | 0
     5   | 0 | S4            | S2 (010)  | 1  ← ¡DETECTADO 1011!
     6   | 1 | S2            | S3 (011)  | 0
     7   | 1 | S3            | S4 (100)  | 0
     8   | - | S4            |           | 1  ← ¡DETECTADO otra vez (solapado)!
```

> **⚠️ Nota importante sobre Moore:** la salida `Z=1` aparece **un ciclo después** de
> que se recibió el último bit de la secuencia, porque primero hay que llegar al
> estado S4. Eso es característico de Moore y es correcto.

---

## 6. Ejemplo 2: el mismo detector en Mealy

### Diagrama de estados

Con Mealy solo necesitamos **4 estados** (no hace falta S4, porque la salida se
produce en la transición):

```
   S0: nada
   S1: llevo "1"
   S2: llevo "10"
   S3: llevo "101"
   
   Desde S3 con X=1: SALIDA=1 y voy a S1 (solapamiento)
```

### Tabla de estados

| Presente | X=0: (siguiente / Z) | X=1: (siguiente / Z) |
|---|---|---|
| S0 | S0 / 0 | S1 / 0 |
| S1 | S2 / 0 | S1 / 0 |
| S2 | S0 / 0 | S3 / 0 |
| S3 | S2 / 0 | **S1 / 1** |

### Asignación (2 flip-flops bastan)

```
S0 = 00,  S1 = 01,  S2 = 10,  S3 = 11
```

### Tabla de transición

| Q1 Q0 | X | Q1⁺ Q0⁺ | Z |
|---|---|---|---|
| 0 0 | 0 | 0 0 | 0 |
| 0 0 | 1 | 0 1 | 0 |
| 0 1 | 0 | 1 0 | 0 |
| 0 1 | 1 | 0 1 | 0 |
| 1 0 | 0 | 0 0 | 0 |
| 1 0 | 1 | 1 1 | 0 |
| 1 1 | 0 | 1 0 | 0 |
| 1 1 | 1 | 0 1 | **1** |

### Ecuaciones (con FF-D)

```
D1 = Q1⁺:  vale 1 en (01,X=0), (10,X=1), (11,X=0)

              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  Q1=0 │  0  │  0  │  0  │  1  │
       ├─────┼─────┼─────┼─────┤
  Q1=1 │  0  │  1  │  0  │  1  │
       └─────┴─────┴─────┴─────┘
       
  Grupos: (Q0=1,X=0) en ambas filas → Q0·X'
          (Q1=1,Q0=0,X=1) → Q1·Q0'·X
          
  D1 = Q0·X' + Q1·Q0'·X

D0 = Q0⁺:  vale 1 en (00,X=1), (01,X=1), (10,X=1), (11,X=1)
           → ¡siempre que X=1!
           
  D0 = X

Z:  vale 1 solo en (11, X=1)
  Z = Q1·Q0·X
```

### Comparación de costos

| | Moore | Mealy |
|---|---|---|
| Estados | 5 | 4 |
| Flip-flops | 3 | **2** |
| Complejidad de la lógica | Mayor | Menor |
| Momento de la salida | 1 ciclo después | **Inmediato** |
| Salida limpia (sin glitches) | **Sí** | No (depende de X) |

---

## 7. Ejemplo 3: semáforo

### Enunciado
*Diseña el controlador de un semáforo de dos calles (Norte-Sur y Este-Oeste) con la
siguiente secuencia:*
```
   Estado 1: NS verde,    EO rojo       (dura 4 unidades de tiempo)
   Estado 2: NS amarillo, EO rojo       (dura 1 unidad)
   Estado 3: NS rojo,     EO verde      (dura 4 unidades)
   Estado 4: NS rojo,     EO amarillo   (dura 1 unidad)
```

### Diseño

```
Es una máquina de MOORE (las luces dependen solo del estado).

Para manejar los tiempos, se usa un CONTADOR auxiliar. La FSM cambia de
estado cuando el contador llega al valor correspondiente.

Entradas:  T (señal del temporizador: 1 cuando el tiempo del estado terminó)
Salidas:   NS_R, NS_A, NS_V, EO_R, EO_A, EO_V  (6 luces)
```

```
DIAGRAMA DE ESTADOS:

           T=0                T=0                T=0                T=0
          ┌───┐              ┌───┐              ┌───┐              ┌───┐
          │   ▼              │   ▼              │   ▼              │   ▼
        ┌───────┐  T=1     ┌───────┐  T=1     ┌───────┐  T=1     ┌───────┐
   ────→│  S0   │────────→│  S1   │────────→│  S2   │────────→│  S3   │
        │NS=VER │          │NS=AMA │          │NS=ROJ │          │NS=ROJ │
        │EO=ROJ │          │EO=ROJ │          │EO=VER │          │EO=AMA │
        └───────┘          └───────┘          └───────┘          └───────┘
            ▲                                                          │
            └──────────────────────────────────────────────────────────┘
                                     T=1
```

### Tabla de estados y salidas

| Estado | Q1 Q0 | NS_V | NS_A | NS_R | EO_V | EO_A | EO_R | Siguiente (T=1) |
|---|---|---|---|---|---|---|---|---|
| S0 | 0 0 | 1 | 0 | 0 | 0 | 0 | 1 | S1 |
| S1 | 0 1 | 0 | 1 | 0 | 0 | 0 | 1 | S2 |
| S2 | 1 0 | 0 | 0 | 1 | 1 | 0 | 0 | S3 |
| S3 | 1 1 | 0 | 0 | 1 | 0 | 1 | 0 | S0 |

### Ecuaciones de salida (directas del mapa)

```
NS_V = Q1'·Q0'          (solo en S0)
NS_A = Q1'·Q0           (solo en S1)
NS_R = Q1               (en S2 y S3)
EO_V = Q1·Q0'           (solo en S2)
EO_A = Q1·Q0            (solo en S3)
EO_R = Q1'              (en S0 y S1)
```

**Nota bonita:** las 6 salidas se obtienen con un **decodificador 2 a 4** (74139) más
dos OR. O directamente: `NS_R = Q1` y `EO_R = Q1'` son cables.

### Lógica del siguiente estado

```
Con T=1, la secuencia es 00 → 01 → 10 → 11 → 00: ¡es un contador binario!

  D1 = T·(Q1 ⊕ Q0) + T'·Q1
  D0 = T·Q0' + T'·Q0 = T ⊕ Q0
  
Verificación con T=1:
  Estado 00: D1 = 0⊕0 = 0, D0 = 1  →  01  ✔
  Estado 01: D1 = 0⊕1 = 1, D0 = 0  →  10  ✔
  Estado 10: D1 = 1⊕0 = 1, D0 = 1  →  11  ✔
  Estado 11: D1 = 1⊕1 = 0, D0 = 0  →  00  ✔
```

### El temporizador

```
   ┌─────────────┐        ┌──────────────┐
   │  Contador   │───────→│  Comparador  │────→ T
   │  (74163)    │        │              │
   └──────┬──────┘        └──────┬───────┘
          │                      │
          │              ┌───────┴────────┐
          │              │  Valor límite  │
          │              │  (4 o 1, según │
          │              │   el estado)   │
          │              └────────────────┘
          │
          └── se resetea cuando T=1

   El "valor límite" se selecciona con un MUX según el estado:
      S0, S2 → 4
      S1, S3 → 1
```

---

## 8. Ejemplo 4: control de motor

### Enunciado (muy típico de Mecatrónica)
*Un cilindro neumático debe avanzar cuando se presiona el botón `START`, hasta activar
el fin de carrera `FC2`. Entonces espera 2 segundos y retrocede hasta el fin de carrera
`FC1`, donde se detiene. Si en cualquier momento se presiona `PARO`, el cilindro se
detiene inmediatamente y solo se reactiva con `RESET`.*

### PASO 1 — Análisis

```
ENTRADAS:  START, FC1, FC2, PARO, RESET, T (fin del temporizador)
SALIDAS:   AVANZA (electroválvula A), RETROCEDE (electroválvula B),
           TIMER_EN (habilita el temporizador)

ESTADOS:
  REPOSO      — cilindro retraído, esperando START
  AVANZANDO   — electroválvula A energizada
  ESPERANDO   — cilindro extendido, temporizador corriendo
  RETROCEDIENDO — electroválvula B energizada
  EMERGENCIA  — todo apagado, esperando RESET
```

### PASO 2 — Diagrama de estados

```
                       ┌─────────────────────────────────┐
                       │                                 │
                       │            PARO=1               │
                       │        (desde cualquier         │
                       │           estado)               │
                       ▼                                 │
              ┌─────────────────┐                        │
              │   EMERGENCIA    │                        │
              │  AVANZA=0       │                        │
              │  RETROCEDE=0    │                        │
              └────────┬────────┘                        │
                       │ RESET=1                         │
                       ▼                                 │
              ┌─────────────────┐                        │
        ┌────→│     REPOSO      │                        │
        │     │  AVANZA=0       │                        │
        │     │  RETROCEDE=0    │                        │
        │     └────────┬────────┘                        │
        │              │ START=1                         │
        │              ▼                                 │
        │     ┌─────────────────┐                        │
        │     │   AVANZANDO     │────────────────────────┤
        │     │  AVANZA=1       │                        │
        │     └────────┬────────┘                        │
        │              │ FC2=1                           │
        │              ▼                                 │
        │     ┌─────────────────┐                        │
        │     │   ESPERANDO     │────────────────────────┤
        │     │  TIMER_EN=1     │                        │
        │     └────────┬────────┘                        │
        │              │ T=1 (pasaron 2 s)               │
        │              ▼                                 │
        │     ┌─────────────────┐                        │
        │     │ RETROCEDIENDO   │────────────────────────┘
        │     │  RETROCEDE=1    │
        │     └────────┬────────┘
        │              │ FC1=1
        └──────────────┘
```

### PASO 3 — Tabla de estados

| Estado | Q2 Q1 Q0 | Condición | Siguiente | AVANZA | RETROCEDE | TIMER_EN |
|---|---|---|---|---|---|---|
| REPOSO | 000 | PARO | EMERGENCIA | 0 | 0 | 0 |
| REPOSO | 000 | START·PARO' | AVANZANDO | 0 | 0 | 0 |
| REPOSO | 000 | else | REPOSO | 0 | 0 | 0 |
| AVANZANDO | 001 | PARO | EMERGENCIA | **1** | 0 | 0 |
| AVANZANDO | 001 | FC2·PARO' | ESPERANDO | **1** | 0 | 0 |
| AVANZANDO | 001 | else | AVANZANDO | **1** | 0 | 0 |
| ESPERANDO | 010 | PARO | EMERGENCIA | 0 | 0 | **1** |
| ESPERANDO | 010 | T·PARO' | RETROCEDIENDO | 0 | 0 | **1** |
| ESPERANDO | 010 | else | ESPERANDO | 0 | 0 | **1** |
| RETROCEDIENDO | 011 | PARO | EMERGENCIA | 0 | **1** | 0 |
| RETROCEDIENDO | 011 | FC1·PARO' | REPOSO | 0 | **1** | 0 |
| RETROCEDIENDO | 011 | else | RETROCEDIENDO | 0 | **1** | 0 |
| EMERGENCIA | 100 | RESET | REPOSO | 0 | 0 | 0 |
| EMERGENCIA | 100 | else | EMERGENCIA | 0 | 0 | 0 |

### Ecuaciones de salida (muy simples con esta asignación)

```
AVANZA    = Q2'·Q1'·Q0        (estado 001)
RETROCEDE = Q2'·Q1 ·Q0        (estado 011)
TIMER_EN  = Q2'·Q1 ·Q0'       (estado 010)
```

### Notas de ingeniería real (importantes para el proyecto)

```
1. PARO debe ser una entrada de PRIORIDAD ABSOLUTA. En un sistema real
   se implementa además con un relevador de seguridad CABLEADO, no solo
   por lógica, porque si la FSM falla el paro debe funcionar igual.
   
2. Los fines de carrera (FC1, FC2) son interruptores mecánicos: REBOTAN.
   Hay que pasarlos por antirrebote (módulo 07, sección 2) y por un
   SINCRONIZADOR de 2 flip-flops (módulo 07, sección 10).
   
3. Las electroválvulas son cargas inductivas: necesitan transistor de
   potencia + diodo de retorno (módulo 00, sección 6).
   
4. Nunca deben activarse AVANZA y RETROCEDE simultáneamente. Con esta
   asignación de estados es imposible por construcción, pero conviene
   agregar un enclavamiento (interlock) por hardware:
      AVANZA_real    = AVANZA · RETROCEDE'
      RETROCEDE_real = RETROCEDE · AVANZA'
```

---

## 9. Asignación de estados

### El problema
Con `n` estados hay muchas formas de asignarles códigos binarios, y **la elección
afecta cuánta lógica necesitas**.

### Las tres estrategias principales

#### A) Asignación binaria secuencial
```
S0=000, S1=001, S2=010, S3=011, S4=100

✔ Mínimo número de flip-flops: ⌈log₂(n)⌉
✘ La lógica combinacional puede ser compleja
```

#### B) Asignación Gray
```
S0=000, S1=001, S2=011, S3=010, S4=110

✔ Solo cambia un bit entre estados consecutivos → menos glitches
✔ Útil cuando la secuencia es mayormente lineal
```

#### C) Asignación one-hot (un flip-flop por estado)
```
S0=00001, S1=00010, S2=00100, S3=01000, S4=10000

✔ Lógica de siguiente estado MUY simple (casi sin compuertas)
✔ Decodificación de salida trivial (la salida ES un flip-flop)
✔ Fácil de depurar (ves directamente en qué estado estás)
✘ Muchos más flip-flops (n en vez de log₂n)

→ ES LA ESTÁNDAR EN FPGA, porque los flip-flops sobran y las compuertas
  (LUTs) son el recurso caro.
```

### Ejemplo comparativo con el detector 1011

```
BINARIA (3 FF):
   D2 = Q1·Q0·X
   D1 = Q0·X' + Q1·Q0'·X + Q2·Q0'·X'
   D0 = X·(Q0' + Q1')
   
ONE-HOT (5 FF), donde Yi=1 significa "estoy en Si":
   D_Y0 = Y0·X' + Y2·X'
   D_Y1 = Y0·X + Y1·X + Y4·X
   D_Y2 = Y1·X' + Y3·X' + Y4·X'
   D_Y3 = Y2·X
   D_Y4 = Y3·X
   Z    = Y4
   
   Cada ecuación es directa del diagrama: "llego a Si desde... con..."
   Se escribe SIN Karnaugh, mirando las flechas que ENTRAN a cada estado. ✔
```

### Reglas heurísticas para asignar (cuando quieres minimizar lógica)

```
1. Estados que tienen el MISMO estado siguiente deben tener códigos adyacentes.
2. Estados que son siguientes del MISMO estado deben tener códigos adyacentes.
3. Estados con las MISMAS salidas deben tener códigos adyacentes.
4. El estado de RESET debe ser 000 (así el CLEAR de los flip-flops te lleva ahí).
```

---

## 10. Estados no usados

### El problema
Si tienes 5 estados y usas 3 flip-flops, hay 3 códigos (101, 110, 111) que **no
corresponden a ningún estado**. Un pico de ruido, una falla momentánea de
alimentación o un arranque sin reset pueden meter la máquina ahí.

### Las dos estrategias

#### A) Tratarlos como don't care (mínima lógica)
```
✔ Produce el circuito más simple
✘ Si la máquina cae en un estado no usado, puede quedarse atorada ahí
   PARA SIEMPRE (o entrar en un ciclo del que no sale)
   
→ Después de simplificar, hay que VERIFICAR a dónde va cada estado no usado.
```

#### B) Asignarles explícitamente el estado de reset (diseño seguro)
```
✔ Garantiza recuperación: cualquier estado no usado va al inicio
✘ Requiere más lógica
   
→ Es lo que se hace en sistemas críticos (automotriz, médico, aeronáutico).
```

### Cómo verificar (paso obligatorio)

**Con las ecuaciones del ejemplo 1:**
```
   D2 = Q1·Q0·X
   D1 = Q0·X' + Q1·Q0'·X + Q2·Q0'·X'
   D0 = X·(Q0' + Q1')

Estado 101 (Q2=1,Q1=0,Q0=1):
   X=0:  D2 = 0·1·0 = 0
         D1 = 1·1 + 0 + 1·0·1 = 1
         D0 = 0·(...) = 0
         → 010 = S2   ✔ ¡Recupera!
   X=1:  D2 = 0·1·1 = 0
         D1 = 1·0 + 0·0·1 + 1·0·0 = 0
         D0 = 1·(0 + 1) = 1
         → 001 = S1   ✔ ¡Recupera!

Estado 110 (Q2=1,Q1=1,Q0=0):
   X=0:  D2 = 1·0·0 = 0
         D1 = 0·1 + 1·1·0 + 1·1·1 = 1
         D0 = 0
         → 010 = S2   ✔
   X=1:  D2 = 1·0·1 = 0
         D1 = 0 + 1·1·1 + 0 = 1
         D0 = 1·(1+0) = 1
         → 011 = S3   ✔

Estado 111 (Q2=1,Q1=1,Q0=1):
   X=0:  D2 = 1·1·0 = 0
         D1 = 1·1 + 0 + 0 = 1
         D0 = 0
         → 010 = S2   ✔
   X=1:  D2 = 1·1·1 = 1
         D1 = 0 + 1·0·1 + 1·0·0 = 0
         D0 = 1·(0+0) = 0
         → 100 = S4   ✔ (recupera, aunque genera un falso Z=1 por un ciclo)

CONCLUSIÓN: los 3 estados no usados regresan a la secuencia normal
            en un ciclo de reloj. El diseño es AUTO-CORRECTIVO. ✔
```

---

## 11. Minimización de estados

### Idea central
Dos estados son **equivalentes** si producen la misma salida y van a estados
equivalentes para toda entrada. Se pueden fusionar en uno solo, ahorrando flip-flops.

### Criterio de equivalencia

```
Los estados Si y Sj son EQUIVALENTES si:
   1. Tienen la MISMA salida para toda combinación de entradas, Y
   2. Para cada entrada, van a estados que también son equivalentes
      (o al mismo estado)
```

### Método de la tabla de implicación (paso a paso)

**Ejemplo:**

| Estado | Siguiente (X=0) | Siguiente (X=1) | Salida |
|---|---|---|---|
| A | B | C | 0 |
| B | D | E | 0 |
| C | D | E | 0 |
| D | A | A | 1 |
| E | A | A | 1 |

```
PASO 1 — Agrupar por salida:
   Grupo P0 = {A, B, C}   (salida 0)
   Grupo P1 = {D, E}      (salida 1)

PASO 2 — Refinar: ¿los estados dentro de cada grupo van a los mismos grupos?

   Para {A, B, C} con X=0:
      A → B (grupo P0)
      B → D (grupo P1)     ← ¡diferente!
      C → D (grupo P1)
      → A se separa de {B, C}
      
   Nuevos grupos: {A}, {B, C}, {D, E}

PASO 3 — Verificar {B, C}:
      X=0:  B→D,  C→D    (mismo estado) ✔
      X=1:  B→E,  C→E    (mismo estado) ✔
      → B y C son EQUIVALENTES  ✔

PASO 4 — Verificar {D, E}:
      X=0:  D→A,  E→A    ✔
      X=1:  D→A,  E→A    ✔
      → D y E son EQUIVALENTES  ✔

RESULTADO: la máquina se reduce de 5 a 3 estados:
   A,  BC (=B),  DE (=D)
```

**Tabla minimizada:**

| Estado | X=0 | X=1 | Salida |
|---|---|---|---|
| A | BC | BC | 0 |
| BC | DE | DE | 0 |
| DE | A | A | 1 |

```
Ahorro: de 3 flip-flops (5 estados) a 2 flip-flops (3 estados)  ✔
```

---

## ⚠️ Errores típicos del módulo 09

1. **Diagrama de estados incompleto:** falta una transición para alguna combinación de
   entradas. Cada estado necesita cubrir todos los casos.
2. **Transiciones ambiguas:** dos flechas salientes del mismo estado que pueden ser
   verdaderas simultáneamente.
3. **Confundir Moore con Mealy.** En Moore la salida va DENTRO del círculo; en Mealy va
   SOBRE la flecha.
4. **Olvidar el estado de reset.** El sistema arranca en un estado aleatorio.
5. **No verificar los estados no usados.** El diseño puede atorarse.
6. **Usar la tabla característica en vez de la tabla de excitación** al calcular las
   entradas de los flip-flops.
7. **En Mealy, esperar que la salida sea síncrona.** No lo es: cambia con la entrada.
8. **No sincronizar las entradas externas.** Botones y sensores necesitan antirrebote
   y sincronizador antes de entrar a la FSM.
9. **En el examen, no verificar la máquina con una secuencia de prueba.** Siempre haz
   una traza de 6–8 ciclos.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| FSM | 11 (VHDL: es el patrón de diseño estándar), PLC, control secuencial |
| One-hot | 11 (FPGA), programación de PLC (bit por etapa) |
| Diagrama de estados | GRAFCET/SFC en automatización, UML, diseño de protocolos |
| Sincronización de entradas | Toda interfaz con sensores reales |
| Detector de secuencia | Decodificación de protocolos, comunicaciones |

---

## 📝 Ejercicios

**Nivel 1 — Conceptos**

1. Explica con un diagrama de tiempos la diferencia entre Moore y Mealy.
2. Convierte una máquina de Mealy de 3 estados a Moore. ¿Cuántos estados resultan?
3. ¿Cuántos flip-flops necesitas para 9 estados? ¿Y con codificación one-hot?

**Nivel 2 — Diseño básico**

4. Diseña una FSM de Moore que detecte la secuencia `110` con solapamiento.
5. Diseña la misma en Mealy y compara el número de estados y de flip-flops.
6. Diseña una FSM que detecte la secuencia `0101` **sin** solapamiento (después de
   detectar, empieza de cero).
7. Diseña un detector de paridad serie: la salida es 1 si el número de unos recibidos
   hasta ahora es impar.

**Nivel 3 — Diseño completo**

8. Diseña un contador módulo 5 como máquina de estados con FF-JK. Compara el resultado
   con el del módulo 08, sección 7.
9. Diseña una FSM que controle una máquina expendedora que acepta monedas de 5 y 10
   pesos, entrega el producto a los 15 pesos y da cambio si es necesario.
10. Diseña el controlador de una puerta automática: sensor de presencia `P`, fin de
    carrera abierto `FA`, fin de carrera cerrado `FC`, temporizador `T` (5 s de espera
    antes de cerrar). Salidas: `ABRIR`, `CERRAR`.

**Nivel 4 — Aplicación de Mecatrónica**

11. Diseña la FSM del semáforo de la sección 7, pero agregando un botón peatonal que,
    al presionarse, adelanta el cambio a rojo en ambas direcciones y da 8 unidades de
    paso peatonal.
12. Diseña el control de dos cilindros neumáticos A y B con la secuencia
    `A+ B+ A− B−` (notación estándar de neumática: `A+` = avanza A). Cada movimiento
    termina cuando se activa su fin de carrera.
13. Diseña un controlador de elevador de 3 pisos: botones de llamada en cada piso,
    sensores de posición, salidas SUBIR/BAJAR/ABRIR_PUERTA.

**Nivel 5 — Análisis**

14. Dada la siguiente tabla, minimiza los estados usando el método de implicación:

    | Estado | X=0 | X=1 | Salida |
    |---|---|---|---|
    | A | F | B | 0 |
    | B | D | C | 0 |
    | C | F | E | 0 |
    | D | G | A | 1 |
    | E | D | C | 0 |
    | F | F | B | 0 |
    | G | G | A | 1 |

15. Para la FSM del ejemplo 1 (detector 1011), reescribe todas las ecuaciones usando
    codificación one-hot. Compara la cantidad de compuertas.
16. Analiza la siguiente FSM y determina qué secuencia detecta:
    ```
    D1 = X·Q0
    D0 = X
    Z  = Q1·Q0·X'
    ```

---

## ✅ Checklist del módulo 09

- [ ] Explicar la diferencia entre Moore y Mealy con diagramas de tiempo
- [ ] Dibujar un diagrama de estados completo y sin ambigüedades
- [ ] Aplicar los 9 pasos del procedimiento de diseño
- [ ] Construir la tabla de estados y la de transición
- [ ] Elegir una asignación de estados y justificarla
- [ ] Usar las tablas de excitación de D, JK y T para obtener la lógica
- [ ] Simplificar con Karnaugh usando los don't cares de los estados no usados
- [ ] Verificar que los estados no usados regresan a la secuencia
- [ ] Minimizar estados con el método de implicación
- [ ] Explicar por qué las entradas externas necesitan sincronizador
- [ ] Diseñar completo un detector de secuencia y un controlador de proceso

**Siguiente:** [`10-memorias.md`](10-memorias.md)
