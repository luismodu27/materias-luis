# Módulo 07 — Latches y flip-flops

> **El salto conceptual más grande de la materia.** Hasta ahora la salida dependía
> solo de las entradas actuales. A partir de aquí, el circuito **tiene memoria**: la
> salida depende también de lo que pasó antes.

---

## Índice
1. [Combinacional vs. secuencial](#1-combinacional-vs-secuencial)
2. [El latch SR](#2-el-latch-sr)
3. [El latch SR con habilitación](#3-latch-sr-con-habilitación)
4. [El latch D](#4-el-latch-d)
5. [Disparo por flanco: el flip-flop](#5-disparo-por-flanco-el-flip-flop)
6. [Flip-flop D](#6-flip-flop-d)
7. [Flip-flop JK](#7-flip-flop-jk)
8. [Flip-flop T](#8-flip-flop-t)
9. [Entradas asíncronas: PRESET y CLEAR](#9-entradas-asíncronas)
10. [Parámetros de tiempo: setup, hold y metaestabilidad](#10-parámetros-de-tiempo)
11. [Tablas de excitación](#11-tablas-de-excitación)
12. [Diagramas de tiempo](#12-diagramas-de-tiempo)
13. [Ejercicios](#-ejercicios)

---

## 1. Combinacional vs. secuencial

```
CIRCUITO COMBINACIONAL              CIRCUITO SECUENCIAL

Salida = f(entradas)                Salida = f(entradas, estado anterior)

No tiene memoria                    Tiene memoria

    ┌──────────┐                        ┌──────────┐
 ──→│  Lógica  │──→                  ──→│  Lógica  │──→
    └──────────┘                        └────┬─────┘
                                             │  ▲
                                        ┌────▼──┴──┐
                                        │ MEMORIA  │  ← realimentación
                                        └──────────┘
                                        
Ejemplo: sumador, MUX, decoder      Ejemplo: contador, registro, máquina de estados
```

### La clave: la realimentación

Un circuito con memoria se construye **realimentando la salida hacia la entrada**. Eso
crea un lazo que se "sostiene" a sí mismo.

```
   ┌──[NOT]──┬──[NOT]──┐
   │                    │
   └────────────────────┘
   
   Si el nodo está en 1 → el primer NOT da 0 → el segundo da 1 → se sostiene
   Si el nodo está en 0 → el primer NOT da 1 → el segundo da 0 → se sostiene
   
   ¡Dos estados estables! Eso es un BIT de memoria. ✔
```

Este par de inversores cruzados es la **celda básica de memoria**. Todo lo demás
(latches, flip-flops, SRAM) es este circuito con mecanismos para escribirle.

### Latch vs. Flip-flop — la distinción crítica

```
LATCH (cerrojo)                    FLIP-FLOP (biestable)

Sensible al NIVEL                  Sensible al FLANCO
                                   
Mientras EN=1, la salida sigue     Solo captura en el instante del
a la entrada continuamente         flanco de reloj (subida o bajada)
                                   
   EN ──┐   ┌────                     CLK ──┐ ┌─┐ ┌─┐ ┌─
        └───┘                                └─┘ └─┘ └─┘
        ↑transparente↑                       ↑   ↑   ↑
                                            captura aquí
                                            
"Transparente" mientras esté       "Congela" el dato en un instante
habilitado                         puntual
```

> **⚠️ El vocabulario importa en el examen.** *Latch* = por nivel. *Flip-flop* = por
> flanco. Muchos libros en español usan "cerrojo" y "biestable". Algunos profesores
> usan "flip-flop" para ambos; pregunta cuál convención sigue el tuyo.

---

## 2. El latch SR

### Construcción con NOR

```
         ┌─────┐
   R ────┤ NOR ├───┬──── Q
      ┌──┤     │   │
      │  └─────┘   │
      │            │
      │  ┌─────┐   │
      └──┤ NOR ├───┼──── Q'
   S ────┤     │   │
         └─────┘   │
            ▲      │
            └──────┘
       (realimentación cruzada)
```

### Tabla de verdad (análisis paso a paso)

| S | R | Q(siguiente) | Estado |
|---|---|---|---|
| 0 | 0 | Q (sin cambio) | **Memoria** |
| 0 | 1 | 0 | **Reset** (borrar) |
| 1 | 0 | 1 | **Set** (poner) |
| 1 | 1 | **Prohibido** | Q = Q' = 0, inválido |

### Análisis detallado de cada caso

```
CASO S=1, R=0 (SET):
   R=0 entra a la NOR superior junto con Q'
   S=1 entra a la NOR inferior → su salida (Q') es 0 sin importar nada más
   Q' = 0 entra a la NOR superior con R=0 → NOR(0,0) = 1 → Q = 1  ✔
   Estado: Q=1, Q'=0

CASO S=0, R=1 (RESET):
   R=1 → NOR superior da 0 → Q = 0
   Q=0 y S=0 → NOR inferior da 1 → Q' = 1  ✔
   Estado: Q=0, Q'=1

CASO S=0, R=0 (MEMORIA):
   Supón que veníamos de Q=1, Q'=0:
     NOR superior: NOR(R=0, Q'=0) = 1 → Q sigue en 1  ✔
     NOR inferior: NOR(S=0, Q=1) = 0 → Q' sigue en 0  ✔
   El estado se SOSTIENE. Eso es la memoria.
   
   Igualmente si veníamos de Q=0, Q'=1, se mantiene.

CASO S=1, R=1 (PROHIBIDO):
   Ambas NOR tienen una entrada en 1 → ambas salidas dan 0
   → Q = 0 Y Q' = 0    ← ¡CONTRADICCIÓN! Q' debería ser el complemento de Q
   
   Peor aún: si S y R vuelven a 0 al mismo tiempo, el latch entra en una
   CARRERA CRÍTICA y el estado final es IMPREDECIBLE (depende de qué
   compuerta sea unos picosegundos más rápida).
   
   POR ESO SE PROHÍBE.  ✘
```

### Construcción con NAND (latch S'R' — entradas activas en bajo)

```
         ┌──────┐
   S' ───┤ NAND ├───┬──── Q
      ┌──┤      │   │
      │  └──────┘   │
      │             │
      │  ┌──────┐   │
      └──┤ NAND ├───┼──── Q'
   R' ───┤      │   │
         └──────┘   │
            ▲       │
            └───────┘
```

| S' | R' | Q(siguiente) |
|---|---|---|
| 1 | 1 | Q (memoria) |
| 1 | 0 | 0 (reset) |
| 0 | 1 | 1 (set) |
| 0 | 0 | **Prohibido** |

**Todo está invertido** respecto a la versión con NOR. Se llama latch `S'R'` o
`SR` de entradas activas en bajo.

### Aplicación real: antirrebote con latch SR

**La mejor solución para eliminar rebotes** (mejor que RC + Schmitt en muchos casos):

```
              5V
               │
             [10k]
               │
       ┌───────┴─────────┐  S'
       │              ┌──┴───┐
       │              │ NAND ├───┬── Salida limpia
   ┌───┴───┐       ┌──┤      │   │
   │ botón │       │  └──────┘   │
   │  ┌────┼───────┘             │
   │  │    │       ┌──────┐      │
   │  └────┼───────┤ NAND ├──────┘
   └───────┴─────┐ │      │
               [10k]└──┬───┘  R'
                 │     │
                5V    GND

Es un interruptor de UN POLO DOS TIROS (SPDT). Cuando la palanca está en
tránsito (rebotando), ninguna entrada se activa y el latch MANTIENE su
último valor. En cuanto toca el otro contacto, cambia limpiamente. ✔
```

---

## 3. Latch SR con habilitación

Agrega una entrada `EN` (enable) que controla **cuándo** el latch puede cambiar.

```
   S ──┐
       ├──[AND]──┐
   EN ─┤         ├──→ (al latch SR)
       ├──[AND]──┘
   R ──┘
```

| EN | S | R | Q(siguiente) |
|---|---|---|---|
| **0** | X | X | **Q (sin cambio)** |
| 1 | 0 | 0 | Q |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | Prohibido |

Con `EN=0`, el latch está **aislado** de las entradas. Este es el primer paso hacia
el control por reloj.

---

## 4. El latch D

### Idea central
Resuelve el problema del estado prohibido: **haciendo `R = S'`**, es imposible que
ambas entradas sean 1 a la vez.

```
              ┌────────────┐
   D ──┬──────┤    S       │
       │      │  Latch SR  ├──── Q
       │  ┌───┤    R       │
       └─[>o] └────────────┘
              
   S = D
   R = D'
   
   Nunca pueden ser 1 simultáneamente. ✔
```

### Con habilitación (el latch D transparente)

```
              ┌─────┐
   D ──┬──────┤ AND ├──── S
       │  ┌───┤     │
       │  │   └─────┘        ┌────────┐
   EN ─┼──┤                  │ Latch  ├── Q
       │  │   ┌─────┐        │   SR   │
       │  └───┤ AND ├──── R  └────────┘
       └─[>o]─┤     │
              └─────┘
```

| EN | D | Q(siguiente) | Comportamiento |
|---|---|---|---|
| 0 | X | Q | **Retiene** (opaco) |
| 1 | 0 | 0 | Sigue a D |
| 1 | 1 | 1 | Sigue a D |

**Ecuación característica:**
```
Q(t+1) = EN·D + EN'·Q
```

### El problema de la transparencia

```
   EN   ──────┐              ┌──────
              └──────────────┘
              ←  transparente →
              
   D    ──┐  ┌────┐   ┌──┐  ┌───────
          └──┘    └───┘  └──┘
          
   Q    ──┐  ┌────┐   ┌──┐  ┌───────    ← ¡la salida copia TODO lo que pasa en D!
          └──┘    └───┘  └──┘
          
Mientras EN=1, cualquier cambio en D (incluidos GLITCHES) se propaga a Q.
En un sistema con realimentación, esto causa oscilaciones y comportamiento
impredecible.
```

**Chip comercial:** `7475` (cuádruple latch D), `74373` (octal latch D con tri-state).

---

## 5. Disparo por flanco: el flip-flop

### La solución al problema de la transparencia
En vez de que la salida siga a la entrada durante todo el nivel alto, se captura
**solo en el instante del flanco**: la transición de 0→1 (flanco de subida) o de 1→0
(flanco de bajada).

```
   Flanco de subida (positivo) ↑        Flanco de bajada (negativo) ↓
   
        ┌──────                              ──────┐
        │                                          │
   ─────┘                                          └─────
        ↑                                                ↑
     captura aquí                                  captura aquí
     
   Símbolo: triángulo en la entrada de reloj:  ─▷
   Con flanco de bajada: triángulo + burbuja:  ─o▷
```

### Cómo se logra: la configuración maestro-esclavo

```
   ┌─────────────┐            ┌─────────────┐
   │   LATCH D   │            │   LATCH D   │
D ─┤   MAESTRO   ├──── Qm ────┤   ESCLAVO   ├──── Q
   │             │            │             │
   └──────┬──────┘            └──────┬──────┘
          │ EN                       │ EN
          │                          │
     CLK ─┴──[>o]───────────────────┘
     (invertido para el maestro)

FUNCIONAMIENTO:
   CLK = 0 →  Maestro TRANSPARENTE (captura D),  Esclavo OPACO (retiene)
   CLK = 1 →  Maestro OPACO (congela),           Esclavo TRANSPARENTE (copia)
   
   En ningún momento hay un camino directo de D a Q. ✔
   El dato "avanza" un latch por cada semiciclo → efecto de flanco.
```

### Comparación visual latch vs. flip-flop

```
   CLK  ──┐  ┌───┐  ┌───┐  ┌───
          └──┘   └──┘   └──┘

   D    ──┐ ┌─┐  ┌────┐    ┌───
          └─┘ └──┘    └────┘

   Q(latch D)  ──┐ ┌─┐  ┌────┐    ← copia todo mientras CLK=1
                 └─┘ └──┘    └──

   Q(FF D, ↑)  ────┐      ┌───────  ← solo cambia en los flancos ↑
                   └──────┘
```

---

## 6. Flip-flop D

### El más usado de todos

```
        ┌────────┐
   D ───┤D      Q├─── Q
        │        │
 CLK ──▷│       Q'├─── Q'
        └────────┘
```

| CLK | D | Q(t+1) |
|---|---|---|
| ↑ | 0 | 0 |
| ↑ | 1 | 1 |
| 0, 1, ↓ | X | Q (sin cambio) |

**Ecuación característica (la más simple que existe):**
```
   Q(t+1) = D
```

**En palabras:** "lo que haya en D, aparece en Q en el siguiente flanco de reloj".

### Aplicaciones

| Uso | Cómo |
|---|---|
| **Registro de 1 bit** | Almacena un dato |
| **Sincronizador** | Alinea una señal externa asíncrona con el reloj del sistema |
| **Retardo de un ciclo** | La salida es la entrada retrasada un periodo de reloj |
| **Divisor de frecuencia** | Conectando `Q'` a `D` divide la frecuencia entre 2 |

### El divisor entre 2 (lo vas a usar muchísimo)

```
        ┌────────┐
     ┌──┤D      Q├─── Q  (frecuencia = f_CLK / 2)
     │  │        │
CLK ─┼─▷│       Q'├──┐
     │  └────────┘   │
     └───────────────┘
     
   CLK  ──┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─
          └─┘ └─┘ └─┘ └─┘ └─┘
          
   Q    ────┐   ┌───┐   ┌───┐      ← periodo del doble → f/2 ✔
            └───┘   └───┘   └──
```

**Chip comercial:** `7474` (doble flip-flop D con preset y clear).

### Pinout del 7474

```
                ┌─────────────┐
      CLR1' ────┤ 1     14 ├── VCC
         D1 ────┤ 2     13 ├── CLR2'
       CLK1 ────┤ 3   7 12 ├── D2
       PRE1'────┤ 4   4 11 ├── CLK2
         Q1 ────┤ 5   7 10 ├── PRE2'
        Q1' ────┤ 6   4  9 ├── Q2
        GND ────┤ 7      8 ├── Q2'
                └─────────────┘
                
   Dispara en flanco de SUBIDA
   PRE' y CLR' son ASÍNCRONOS y ACTIVOS EN BAJO
```

---

## 7. Flip-flop JK

### Idea central
Es el flip-flop más versátil: elimina el estado prohibido del SR y **lo convierte en
una función útil (toggle)**.

```
        ┌────────┐
   J ───┤J      Q├─── Q
        │        │
 CLK ──▷│        │
        │        │
   K ───┤K     Q'├─── Q'
        └────────┘
```

| J | K | Q(t+1) | Nombre |
|---|---|---|---|
| 0 | 0 | Q | **Retención** (no cambia) |
| 0 | 1 | 0 | **Reset** |
| 1 | 0 | 1 | **Set** |
| 1 | 1 | **Q'** | **Toggle** (se invierte) |

### Ecuación característica

```
   Q(t+1) = J·Q' + K'·Q
```

**Derivación desde el mapa de Karnaugh:**
```
              J K
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  Q=0  │  0  │  0  │  1  │  1  │
       ├─────┼─────┼─────┼─────┤
  Q=1  │  1  │  0  │  0  │  1  │
       └─────┴─────┴─────┴─────┘
       
  Grupos: (Q=0, JK=11 y 10) → J·Q'
          (Q=1, JK=00 y 10) → K'·Q
          
  Q(t+1) = JQ' + K'Q   ✔
```

### Verificación de los 4 casos

```
J=0, K=0:  Q(t+1) = 0·Q' + 1·Q = Q          ✔ retiene
J=0, K=1:  Q(t+1) = 0·Q' + 0·Q = 0          ✔ reset
J=1, K=0:  Q(t+1) = 1·Q' + 1·Q = Q' + Q = 1 ✔ set
J=1, K=1:  Q(t+1) = 1·Q' + 0·Q = Q'         ✔ toggle
```

### ⚠️ El problema del "race-around" en JK maestro-esclavo

```
Si el JK se implementa como maestro-esclavo (sensible al nivel) y J=K=1,
mientras CLK está en alto la salida se invierte MUCHAS VECES
(oscila a la velocidad del retardo de propagación).

Al bajar CLK, el estado final es impredecible.  ✘

SOLUCIÓN: los JK modernos (74LS76A, 74LS112) son de DISPARO POR FLANCO
puro, no maestro-esclavo. El problema no existe. Verifica en la hoja de
datos si tu chip es "edge-triggered".
```

**Chip comercial:** `7476` (doble JK con preset y clear, flanco de bajada),
`74LS112` (doble JK, flanco de bajada, edge-triggered).

---

## 8. Flip-flop T

### Idea central
Solo tiene dos comportamientos: **retener** o **invertirse**. Se obtiene uniendo J y K.

```
        ┌────────┐             ┌────────┐
   T ───┤T      Q├───    ≡  T ─┬┤J      Q├───
        │        │             ││        │
 CLK ──▷│       Q'├───   CLK ─▷││       Q'├───
        └────────┘             └┤K       │
                                └────────┘
```

| T | Q(t+1) |
|---|---|
| 0 | Q (retiene) |
| 1 | **Q'** (invierte) |

**Ecuación característica:**
```
   Q(t+1) = T ⊕ Q
```

**Es EL flip-flop para contadores.** Un contador binario es simplemente una cadena de
flip-flops T con `T=1` (módulo 08).

### Cómo obtener un FF-T desde un FF-D

```
   Q(t+1) = T ⊕ Q     y en un FF-D,  Q(t+1) = D
   
   → D = T ⊕ Q
   
        ┌─────┐    ┌────────┐
   T ───┤ XOR ├────┤D      Q├──┬─── Q
     ┌──┤     │    │        │  │
     │  └─────┘  ▷─┤        │  │
     │        CLK  └────────┘  │
     └────────────────────────┘
```

**No existe un chip comercial de FF-T.** Se construye con un D o un JK.

---

## 9. Entradas asíncronas

### PRESET y CLEAR

Fuerzan la salida **inmediatamente**, sin esperar al reloj.

```
              PRE' (preset, activo en bajo)
               │
        ┌──────┴──────┐
   D ───┤D           Q├─── Q
        │             │
 CLK ──▷│            Q'├─── Q'
        └──────┬──────┘
               │
              CLR' (clear, activo en bajo)
```

| PRE' | CLR' | Efecto |
|---|---|---|
| 1 | 1 | Operación normal (síncrona con CLK) |
| **0** | 1 | **Q = 1 inmediatamente** (independiente de CLK y D) |
| 1 | **0** | **Q = 0 inmediatamente** |
| 0 | 0 | **Prohibido** (Q y Q' ambos en 1) |

### ⚠️ Regla de laboratorio crítica

```
Si dejas PRE' o CLR' sin conectar en un chip TTL, suelen leerse como 1 y
"funciona". En CMOS es indefinido y el flip-flop hace cosas aleatorias.

SIEMPRE conecta PRE' y CLR' a VCC (a través de 1kΩ en TTL) si no los usas.

Es LA causa #1 de que "el contador cuenta mal" en el laboratorio.
```

### Uso correcto: reset de encendido (power-on reset)

```
              VCC
               │
             [10k]
               │
               ├──────→ a todos los CLR' del sistema
               │
              ═╪═ 10 µF
               │
              GND

Al encender, el capacitor está descargado → CLR' = 0 → todos los
flip-flops se ponen en 0. Conforme el capacitor se carga (τ = 100 ms),
CLR' sube a 1 y el sistema arranca desde un estado conocido. ✔

Sin esto, tu contador arranca en un valor aleatorio.
```

---

## 10. Parámetros de tiempo

> **Esta sección es la que separa un diseño que funciona a 1 MHz de uno que funciona a
> 100 MHz.** Y es tema seguro de examen.

### Los tres tiempos fundamentales

```
                    ┌──────────
   CLK    ──────────┘
                    ↑ flanco
                    
              │←ts→│←th→│
   D      ────┬─────────┬────────
              │  VÁLIDO │
              
   ts = TIEMPO DE ESTABLECIMIENTO (setup time)
        El dato debe estar estable ANTES del flanco
        
   th = TIEMPO DE RETENCIÓN (hold time)
        El dato debe permanecer estable DESPUÉS del flanco
        
                    ┌──────────
   CLK    ──────────┘
                    │←── tCO ──→│
   Q      ──────────────────────┬────────
                                │
   tCO = TIEMPO CLOCK-TO-OUTPUT
         Cuánto tarda Q en actualizarse tras el flanco
```

**Valores típicos (74LS74):**
```
   ts  = 20 ns
   th  = 5 ns
   tCO = 25 ns (máximo)
```

### ⚠️ Qué pasa si se viola el setup o el hold: METAESTABILIDAD

```
Si D cambia justo en la ventana de setup/hold, el flip-flop entra en un
estado METAESTABLE: la salida se queda en un voltaje INTERMEDIO
(ni 0 ni 1) durante un tiempo impredecible.

   Q  ──────┐
            └╌╌╌╌╌╌╌╌╌╌?????╌╌╌┬──── (se resuelve en 0 o en 1, al azar)
                                │
            ←── tiempo de resolución (impredecible) ──→

CONSECUENCIAS:
  - La lógica que lee Q ve un valor inválido
  - Distintas compuertas pueden interpretarlo distinto (¡una ve 0 y otra ve 1!)
  - El sistema entra en un estado inconsistente
```

### La solución: sincronizador de dos flip-flops

```
   Señal                ┌────┐        ┌────┐
   asíncrona ───────────┤D  Q├────────┤D  Q├──── Señal sincronizada
   (botón, sensor)      │    │        │    │      (segura de usar)
                     ┌─▷│    │     ┌─▷│    │
                     │  └────┘     │  └────┘
   CLK ──────────────┴─────────────┘
   
   El primer FF puede volverse metaestable, PERO tiene un ciclo de reloj
   completo para resolverse antes de que el segundo lo lea.
   
   Probabilidad de falla: se reduce por un factor de ~10⁶ o más.
```

**REGLA DE ORO:** **toda señal externa asíncrona** (un botón, un sensor, una señal de
otro sistema con distinto reloj) debe pasar por un sincronizador de 2 flip-flops antes
de entrar a tu lógica. Sin excepciones.

### Cálculo de la frecuencia máxima de un sistema secuencial

```
   T_min = tCO + t_lógica_combinacional + ts
   
   f_max = 1 / T_min
```

### Ejemplo resuelto

```
Un contador usa 74LS74 (tCO = 25 ns, ts = 20 ns) con lógica combinacional
de 2 niveles de 74LS (9 ns cada uno) entre flip-flops.

   T_min = 25 + (2 × 9) + 20 = 63 ns
   
   f_max = 1 / 63 ns = 15.9 MHz
   
Si quisieras operar a 20 MHz (T = 50 ns), NO se puede: el dato no llegaría
a tiempo. Tendrías que:
   - Usar flip-flops más rápidos (74AC74: tCO = 8 ns, ts = 3 ns)
   - Reducir los niveles de lógica combinacional
   - Usar "pipelining" (partir la lógica en etapas con FF intermedios)
```

### Skew del reloj (clock skew)

```
Si la señal de reloj llega a distintos flip-flops en instantes distintos
(por longitudes de pista diferentes), se llama SKEW.

   FF1 recibe CLK a los 0 ns
   FF2 recibe CLK a los 3 ns    ← skew de 3 ns
   
   Efecto: reduce el margen de tiempo disponible, y en el peor caso
           puede violar el hold time y corromper datos.
           
   Solución: distribuir el reloj en árbol balanceado (todas las ramas
             con la misma longitud). En FPGAs esto lo hace la herramienta
             automáticamente con redes de reloj dedicadas.
```

---

## 11. Tablas de excitación

### Para qué sirven
En el módulo 09 vas a diseñar máquinas de estado. Ahí conoces el estado **actual** y
el **siguiente**, y necesitas saber **qué entradas** poner en el flip-flop. Eso es lo
inverso de la tabla característica.

### Las cuatro tablas de excitación (memorízalas)

**Flip-flop D:**

| Q(t) | Q(t+1) | D |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

> `D = Q(t+1)` siempre. Por eso el FF-D es el más fácil para diseñar.

**Flip-flop T:**

| Q(t) | Q(t+1) | T |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | 0 |

> `T = Q(t) ⊕ Q(t+1)`. Si el estado cambia, T=1.

**Flip-flop JK:**

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | **X** |
| 0 | 1 | 1 | **X** |
| 1 | 0 | **X** | 1 |
| 1 | 1 | **X** | 0 |

> **Las `X` (don't care) son la gran ventaja del JK:** dan mucha libertad al
> simplificar con Karnaugh, y suelen producir la lógica más barata.

**Flip-flop SR:**

| Q(t) | Q(t+1) | S | R |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | X | 0 |

### Tabla comparativa de ecuaciones características

| FF | Ecuación característica | Tabla de excitación |
|---|---|---|
| **D** | `Q(t+1) = D` | `D = Q(t+1)` |
| **T** | `Q(t+1) = T ⊕ Q` | `T = Q ⊕ Q(t+1)` |
| **JK** | `Q(t+1) = JQ' + K'Q` | con don't cares |
| **SR** | `Q(t+1) = S + R'Q` (con `SR=0`) | con don't cares |

---

## 12. Diagramas de tiempo

> **Habilidad obligatoria de examen:** te dan un circuito y las formas de onda de
> entrada, y debes dibujar la salida.

### Método paso a paso

```
1. Identifica el TIPO de disparo (flanco ↑, flanco ↓, o nivel).
2. Marca con una línea vertical CADA flanco activo del reloj.
3. En cada línea, lee el valor de las entradas JUSTO ANTES del flanco.
4. Aplica la tabla de verdad del flip-flop.
5. Dibuja el nuevo valor de Q, DESPLAZADO ligeramente a la derecha
   (por el tCO). Ese pequeño retardo demuestra que entendiste.
6. Verifica el efecto de PRE' y CLR' (son asíncronos: actúan de inmediato,
   sin esperar al reloj).
```

### Ejemplo resuelto — Flip-flop D con flanco de subida

```
              1    2    3    4    5    6      ← flancos ↑ numerados
              ↑    ↑    ↑    ↑    ↑    ↑
   CLK   ─┐ ┌─┴┐ ┌─┴┐ ┌─┴┐ ┌─┴┐ ┌─┴┐ ┌─┴┐ ┌─
          └─┘  └─┘  └─┘  └─┘  └─┘  └─┘  └─┘

   D     ──────┐         ┌─────────┐    ┌────
               └─────────┘         └────┘

   Análisis flanco por flanco:
     Flanco 1: D = 1  →  Q = 1
     Flanco 2: D = 0  →  Q = 0
     Flanco 3: D = 0  →  Q = 0
     Flanco 4: D = 1  →  Q = 1
     Flanco 5: D = 1  →  Q = 1
     Flanco 6: D = 0  →  Q = 0

   Q     ──────┬────┐              ┌─────────┐
               │    └──────────────┘         └──
             (sube en el flanco 1, baja en el 2, sube en el 4, baja en el 6)
```

### Ejemplo resuelto — Flip-flop JK con flanco de bajada

```
              1    2    3    4         ← flancos ↓
              ↓    ↓    ↓    ↓
   CLK   ┌─┐  ┌─┐  ┌─┐  ┌─┐  ┌─
       ──┘ └──┘ └──┘ └──┘ └──┘

   J     ────────┐    ┌──────────
             └───┘    └──

   K     ──┐       ┌──────────────
           └───────┘

   Estado inicial: Q = 0

   Flanco 1: J=0, K=1  →  RESET  →  Q = 0
   Flanco 2: J=1, K=0  →  SET    →  Q = 1
   Flanco 3: J=1, K=1  →  TOGGLE →  Q = 0
   Flanco 4: J=0, K=1  →  RESET  →  Q = 0
```

### Consejos para no equivocarte

```
✔ Lee las entradas ANTES del flanco, nunca durante ni después.
✔ Si es flanco de bajada, ignora completamente los flancos de subida.
✔ PRE' y CLR' actúan INMEDIATAMENTE, no esperan al reloj.
✔ Dibuja las transiciones de Q ligeramente después del flanco (tCO).
✔ Si no hay estado inicial dado, supón Q=0 y anótalo explícitamente.
```

---

## ⚠️ Errores típicos del módulo 07

1. **Confundir latch con flip-flop.** Latch = nivel. Flip-flop = flanco.
2. **Dejar PRE' y CLR' sin conectar.** El flip-flop se comporta al azar.
3. **Leer las entradas después del flanco** al hacer diagramas de tiempo.
4. **Usar el estado prohibido del latch SR** (S=R=1).
5. **No sincronizar señales externas asíncronas.** Metaestabilidad.
6. **Olvidar el reset de encendido.** El circuito arranca en un estado aleatorio.
7. **Confundir la tabla característica con la de excitación.** La característica dice
   "dadas las entradas, ¿cuál es la salida?". La de excitación dice "dada la
   transición deseada, ¿qué entradas necesito?".
8. **Aplicar reloj a un flip-flop sin considerar el setup time.** El circuito falla a
   frecuencias altas.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| FF-D | 08 (registros), 09 (registro de estado), 11 (VHDL `process(clk)`) |
| FF-T y JK | 08 (contadores) |
| Tablas de excitación | 09 (diseño de máquinas de estado) — indispensables |
| Setup/hold | 11 (análisis de tiempos en FPGA), diseño de alta velocidad |
| Metaestabilidad | Toda interfaz con el mundo real: botones, sensores, comunicaciones |
| Latch SR | Antirrebote, celdas de memoria SRAM (módulo 10) |

---

## 📝 Ejercicios

**Nivel 1 — Latches**

1. Construye la tabla de verdad completa de un latch SR con NOR analizando cada
   entrada paso a paso.
2. Explica por qué S=R=1 está prohibido y qué es una carrera crítica.
3. Diseña un latch D a partir de un latch SR con NAND. Dibuja el circuito.
4. Dibuja el diagrama de tiempos de un latch D transparente con: EN alto entre t=2 y
   t=6, y D cambiando 3 veces en ese intervalo.

**Nivel 2 — Flip-flops**

5. Explica el funcionamiento maestro-esclavo con un diagrama de tiempos que muestre Qm
   y Q.
6. Deduce la ecuación característica del FF-JK usando Karnaugh (muestra el mapa).
7. Convierte un FF-D en FF-T. Dibuja el circuito y verifica con la tabla.
8. Convierte un FF-JK en FF-D. ¿Qué lógica necesitas?
9. Convierte un FF-JK en FF-T. ¿Y en FF-SR?

**Nivel 3 — Diagramas de tiempo**

10. Dibuja Q para un FF-D con flanco de subida, dados CLK y D
    (usa el patrón del ejemplo, pero con D invertida).
11. Dibuja Q para un FF-JK con flanco de bajada, con J=1 constante y K alternando.
12. Dibuja Q para un FF-D con `D = Q'` realimentado. ¿Qué frecuencia tiene Q respecto
    a CLK?
13. Dibuja Q para un FF-D al que se le aplica CLR'=0 durante 2 ciclos de reloj a la
    mitad de la secuencia.

**Nivel 4 — Tiempos**

14. Un FF tiene ts=15 ns, th=3 ns, tCO=18 ns. Con 3 niveles de lógica de 7 ns entre
    etapas, calcula la frecuencia máxima.
15. Explica qué es la metaestabilidad y diseña un sincronizador de 2 etapas para un
    botón. ¿Por qué 2 y no 1?
16. Un sistema tiene 5 ns de clock skew entre dos flip-flops. Si th=4 ns y tCO=6 ns,
    ¿hay riesgo de violación de hold? Justifica.

**Nivel 5 — Aplicación**

17. Diseña un circuito antirrebote con latch SR y un interruptor SPDT. Explica por qué
    funciona mejor que un filtro RC.
18. Diseña un circuito de reset de encendido con RC que mantenga CLR'=0 durante al
    menos 50 ms. Elige R y C comerciales.
19. Diseña un detector de flanco: una salida que dé un pulso de un ciclo de reloj cada
    vez que la entrada pasa de 0 a 1. (Pista: usa un FF-D y una AND.)
20. Diseña un circuito "atrapa-pulso": si llega un pulso corto (de cualquier duración),
    la salida se pone en 1 y se queda ahí hasta que se presione un botón de reset.

---

## ✅ Checklist del módulo 07

- [ ] Explicar la diferencia entre circuito combinacional y secuencial
- [ ] Analizar el latch SR con NOR caso por caso
- [ ] Explicar por qué S=R=1 está prohibido
- [ ] Distinguir latch (nivel) de flip-flop (flanco)
- [ ] Explicar el funcionamiento maestro-esclavo
- [ ] Recitar las tablas características de D, T, JK y SR
- [ ] Recitar las tablas de excitación de D, T, JK y SR
- [ ] Convertir entre tipos de flip-flop
- [ ] Dibujar diagramas de tiempo correctamente
- [ ] Explicar setup, hold, tCO y metaestabilidad
- [ ] Calcular la frecuencia máxima de un sistema secuencial
- [ ] Diseñar un sincronizador de dos etapas

**Siguiente:** [`08-registros-contadores.md`](08-registros-contadores.md)
