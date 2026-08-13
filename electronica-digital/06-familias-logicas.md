# Módulo 06 — Familias lógicas y la realidad eléctrica

> **El módulo que hace la diferencia entre un circuito que funciona en el simulador y
> uno que funciona en el protoboard.** Aquí es donde se explican todas esas fallas
> misteriosas del laboratorio.

---

## Índice
1. [Por qué existen las familias lógicas](#1-por-qué-existen-las-familias-lógicas)
2. [Niveles lógicos y márgenes de ruido](#2-niveles-lógicos-y-márgenes-de-ruido)
3. [La familia TTL](#3-la-familia-ttl)
4. [La familia CMOS](#4-la-familia-cmos)
5. [Parámetros de tiempo](#5-parámetros-de-tiempo)
6. [Fan-out y fan-in](#6-fan-out-y-fan-in)
7. [Consumo de potencia](#7-consumo-de-potencia)
8. [Salidas especiales: colector abierto y tres estados](#8-salidas-especiales)
9. [Schmitt trigger](#9-schmitt-trigger)
10. [Interfaz entre familias y entre voltajes](#10-interfaz-entre-familias)
11. [Buenas prácticas de laboratorio](#11-buenas-prácticas-de-laboratorio)
12. [Ejercicios](#-ejercicios)

---

## 1. Por qué existen las familias lógicas

Una **familia lógica** es un conjunto de circuitos integrados fabricados con la misma
tecnología interna, que por lo tanto son eléctricamente compatibles entre sí.

```
La misma función lógica (una NAND de 2 entradas) existe en:

  7400      TTL estándar          (1964, obsoleto)
  74LS00    TTL Low-power Schottky (el clásico de laboratorio)
  74HC00    CMOS High-speed        (el que deberías usar hoy)
  74HCT00   CMOS compatible con TTL
  74AC00    Advanced CMOS
  74LVC00   CMOS de bajo voltaje (3.3 V)
  CD4011    CMOS serie 4000 (3 a 18 V)
  
  MISMA tabla de verdad. DIFERENTES características eléctricas.
```

**Lo que cambia entre familias:**

- Voltaje de alimentación
- Umbrales de decisión (a partir de qué voltaje es 1)
- Velocidad
- Consumo
- Cuánta corriente puede entregar/absorber

---

## 2. Niveles lógicos y márgenes de ruido

### El problema fundamental
Un cable no está exactamente en 5.00 V o 0.00 V. Está en 4.87 V, o en 0.13 V, o en
2.4 V si está flotando. **El chip necesita reglas para decidir.**

### Los cuatro parámetros clave

```
   V_OH  (Output High)  : mínimo voltaje que la SALIDA garantiza cuando entrega 1
   V_OL  (Output Low)   : máximo voltaje que la SALIDA garantiza cuando entrega 0
   V_IH  (Input High)   : mínimo voltaje que la ENTRADA interpreta como 1
   V_IL  (Input Low)    : máximo voltaje que la ENTRADA interpreta como 0
```

### Diagrama de niveles (TTL, 5 V)

```
   5.0 V ┬───────────────────────────────────────────
         │                                            
         │      ZONA "1" GARANTIZADA
         │                                            
   2.7 V ┼─── V_OH (mín) ────────────────────────────  ← lo que la salida entrega
         │        ▲                                    
         │        │ MARGEN DE RUIDO ALTO = 2.7−2.0 = 0.7 V
         │        ▼                                    
   2.0 V ┼─── V_IH (mín) ────────────────────────────  ← lo que la entrada exige
         │                                            
         │  ⚠️ ZONA PROHIBIDA — comportamiento IMPREDECIBLE
         │                                            
   0.8 V ┼─── V_IL (máx) ────────────────────────────  ← lo que la entrada tolera
         │        ▲                                    
         │        │ MARGEN DE RUIDO BAJO = 0.8−0.4 = 0.4 V
         │        ▼                                    
   0.4 V ┼─── V_OL (máx) ────────────────────────────  ← lo que la salida entrega
         │      ZONA "0" GARANTIZADA                   
   0.0 V ┴───────────────────────────────────────────
```

### Márgenes de ruido — las fórmulas

```
   NM_H = V_OH − V_IH        (margen de ruido en nivel alto)
   NM_L = V_IL − V_OL        (margen de ruido en nivel bajo)
```

**Interpretación:** es cuánto ruido puede sumarse a la señal sin que el receptor se
equivoque. Un margen de 0.4 V significa que un pico de ruido de 0.3 V no causa
problemas, pero uno de 0.5 V sí.

### Ejemplo resuelto — Comparando márgenes de ruido

**Compara TTL (74LS) contra CMOS (74HC) a 5 V.**

```
TTL 74LS:
   V_OH = 2.7 V,  V_IH = 2.0 V   →  NM_H = 2.7 − 2.0 = 0.7 V
   V_OL = 0.5 V,  V_IL = 0.8 V   →  NM_L = 0.8 − 0.5 = 0.3 V
   
   Margen crítico: 0.3 V  ← el peor de los dos manda

CMOS 74HC (VCC = 5 V):
   V_OH = 4.4 V,  V_IH = 3.5 V   →  NM_H = 4.4 − 3.5 = 0.9 V
   V_OL = 0.1 V,  V_IL = 1.5 V   →  NM_L = 1.5 − 0.1 = 1.4 V
   
   Margen crítico: 0.9 V

CONCLUSIÓN: CMOS tolera 3 veces más ruido que TTL. ✔
            Por eso CMOS ganó en aplicaciones industriales ruidosas.
```

### La regla del 30 %/70 % de CMOS

```
Para CMOS puro alimentado a VCC:
   V_IL ≈ 0.3 × VCC
   V_IH ≈ 0.7 × VCC

Con VCC = 5 V:   V_IL = 1.5 V,  V_IH = 3.5 V
Con VCC = 3.3 V: V_IL = 1.0 V,  V_IH = 2.3 V
```

**Esto se escala con la alimentación**, cosa que TTL no hace (TTL siempre usa 0.8 V y
2.0 V). Ese detalle causa la mayoría de los problemas de interfaz (sección 10).

---

## 3. La familia TTL

### Tecnología
**T**ransistor-**T**ransistor **L**ogic. Basada en transistores bipolares (BJT).
Inventada en 1961, dominó hasta los años 90.

### Circuito de una NAND TTL (para que entiendas de dónde salen sus rarezas)

```
                    VCC (5V)
                     │
          ┌──────────┼──────────┬────────┐
         [4k]       [1.6k]     [130Ω]    │
          │          │          │        │
     ┌────┴────┐     │       ┌──┴──┐     │
  A──┤ multi-  │     ├───────┤ Q3  │     │
  B──┤ emisor  │     │       └──┬──┘     │
     │   Q1    ├─────┤          │  ▼ diodo
     └─────────┘  ┌──┴──┐       ├──|>|───┼──── Y (salida)
                  │ Q2  │       │        │
                  └──┬──┘    ┌──┴──┐     │
                     ├───────┤ Q4  │     │
                    [1k]     └──┬──┘     │
                     │          │        │
                    GND        GND      GND
                    
    Salida "TÓTEM-POLE": Q3 arriba y Q4 abajo, nunca conducen a la vez
```

### Características que debes conocer

| Parámetro | Valor típico (74LS) |
|---|---|
| VCC | 5 V ± 5 % (4.75 a 5.25 V) |
| V_OH mín | 2.7 V |
| V_OL máx | 0.5 V |
| V_IH mín | 2.0 V |
| V_IL máx | 0.8 V |
| Retardo de propagación | 9 ns |
| Consumo por compuerta | 2 mW |
| I_OL (corriente que absorbe en bajo) | 8 mA |
| I_OH (corriente que entrega en alto) | 0.4 mA |

### ⚠️ Las 4 rarezas de TTL que causan problemas

**1. Una entrada TTL flotante se comporta como un `1`.**
```
Si dejas un pin de entrada sin conectar, la corriente interna hace que
el chip lo lea como 1 (la mayoría de las veces). Pero es MUY sensible al
ruido: acercar la mano puede cambiarlo.

REGLA: NUNCA dejes entradas TTL flotando. Conéctalas a VCC (con 1kΩ) o a GND.
```

**2. TTL absorbe mucha más corriente de la que entrega.**
```
I_OL = 8 mA  (absorbe, "sink")   ← mucha
I_OH = 0.4 mA (entrega, "source") ← poca

CONSECUENCIA PRÁCTICA: los LEDs se conectan al REVÉS de lo intuitivo:

   INCORRECTO ✘                      CORRECTO ✔ (para TTL)
   
   salida ──[330Ω]──|>|── GND        VCC ──[330Ω]──|>|── salida
   (el LED enciende con 1,           (el LED enciende con 0,
    pero apenas brilla)               y brilla bien)
```

**3. Nunca conectes una salida TTL a VCC ni a GND directamente.** La destruyes.

**4. Las salidas tótem-pole NO se pueden unir entre sí.** Si una está en alto y otra
en bajo, hay un corto entre VCC y GND. Ambos chips se dañan. (Solución: colector
abierto o tres estados — sección 8.)

### Subfamilias TTL

| Serie | Nombre | Retardo | Consumo | Nota |
|---|---|---|---|---|
| `74` | Estándar | 10 ns | 10 mW | Obsoleto |
| `74L` | Low power | 33 ns | 1 mW | Obsoleto |
| `74S` | Schottky | 3 ns | 19 mW | Rápido pero glotón |
| `74LS` | Low-power Schottky | 9 ns | 2 mW | **El clásico de laboratorio** |
| `74AS` | Advanced Schottky | 1.7 ns | 8 mW | |
| `74ALS` | Advanced LS | 4 ns | 1.2 mW | |
| `74F` | Fast | 3 ns | 4 mW | |

---

## 4. La familia CMOS

### Tecnología
**C**omplementary **M**etal-**O**xide-**S**emiconductor. Usa pares de MOSFET tipo P y
tipo N (justo el inversor CMOS del módulo 00, sección 6). **Es la tecnología de
absolutamente todos los chips modernos**, desde tu celular hasta un supercomputador.

### Ventajas de CMOS

```
1. Consumo estático prácticamente CERO (nanoamperes)
2. Márgenes de ruido mucho mayores (30 %/70 % de VCC)
3. Rango de alimentación amplio (2 a 6 V en HC; 3 a 18 V en la serie 4000)
4. Fan-out enorme (limitado por capacitancia, no por corriente)
5. Salida casi rail-to-rail (llega casi exactamente a VCC y a GND)
```

### Desventajas

```
1. Sensible a descargas electrostáticas (ESD) — la compuerta aislada se perfora
2. El consumo crece con la frecuencia:  P = C·V²·f
3. Entradas flotantes son CATASTRÓFICAS (peor que en TTL)
```

### ⚠️ Entradas CMOS flotantes: el error más destructivo

```
Una entrada CMOS es un capacitor con resistencia de aislamiento de ~10¹² Ω.
Si la dejas flotando, se queda en un voltaje INDEFINIDO, típicamente cerca
de VCC/2.

¿Qué pasa cuando la entrada está en VCC/2?
   El PMOS conduce parcialmente Y el NMOS conduce parcialmente
   → hay un CAMINO DIRECTO de VCC a GND
   → circula mucha corriente
   → EL CHIP SE CALIENTA Y SE QUEMA

REGLA ABSOLUTA: en CMOS, TODA entrada no usada debe ir a VCC o a GND.
                Incluidas las entradas de compuertas que no estás usando
                dentro del mismo encapsulado.
```

### Subfamilias CMOS

| Serie | VCC | Retardo | Nota |
|---|---|---|---|
| `CD4000` | 3–18 V | 50–100 ns | Lento pero flexible; tolera 12 V y 15 V |
| `74HC` | 2–6 V | 8 ns | **El estándar moderno para 5 V** |
| `74HCT` | 5 V | 10 ns | Umbrales compatibles con TTL |
| `74AC` | 2–6 V | 5 ns | Rápido, genera mucho ruido |
| `74LVC` | 1.65–3.6 V | 4 ns | Para sistemas de 3.3 V |
| `74AUC` | 0.8–2.7 V | 2 ns | Para 1.8 V y menos |

### La diferencia entre HC y HCT (pregunta de examen)

```
74HC   : umbrales CMOS puros    V_IH = 0.7×VCC = 3.5 V (a 5 V)
74HCT  : umbrales tipo TTL      V_IH = 2.0 V

CONSECUENCIA:
   Una salida TTL entrega V_OH = 2.7 V como mínimo.
   
   ¿Puede manejar una entrada 74HC?  2.7 V < 3.5 V  →  ✘ NO GARANTIZADO
   ¿Puede manejar una entrada 74HCT? 2.7 V > 2.0 V  →  ✔ SÍ
   
   Por eso existe la serie HCT: para poner CMOS en sistemas TTL.
```

---

## 5. Parámetros de tiempo

### Retardo de propagación

```
                    ┌───────────
   Entrada    ──────┘
                    │
                    │←─ tPLH ─→│
                              ┌───────────
   Salida     ────────────────┘
   
   tPHL = tiempo de propagación de alto a bajo (en la salida)
   tPLH = tiempo de propagación de bajo a alto
   
   tPD = (tPHL + tPLH) / 2      ← el "retardo de propagación" promedio
   
   Todo se mide al 50 % de la amplitud.
```

### Tiempos de transición

```
                     ┌────────
                    ╱│  90 %
                   ╱ │
                  ╱  │  10 %
   ──────────────╱───┘
                 │←─→│
                   tr = tiempo de subida (rise time)
                        se mide del 10 % al 90 %
                        
   tf = tiempo de bajada (fall time), del 90 % al 10 %
```

**De dónde salen estos tiempos:** del transitorio RC del módulo 00, sección 4. La
resistencia de salida del chip carga la capacitancia de entrada del siguiente.

### Ejemplo resuelto — Frecuencia máxima de un circuito

```
Un circuito combinacional tiene 4 niveles de compuertas 74LS (tPD = 9 ns cada una).

Retardo total = 4 × 9 = 36 ns

Para operación segura, el período de reloj debe ser al menos el doble:
   T_min = 2 × 36 = 72 ns
   f_max = 1/72 ns = 13.9 MHz

Con 74HC (tPD = 8 ns):  f_max ≈ 15.6 MHz
Con 74AC (tPD = 5 ns):  f_max ≈ 25 MHz
```

### Producto retardo-potencia (figura de mérito)

```
   PDP = tPD × P        [picojoules]
   
   Es la energía consumida por operación. Entre menor, mejor tecnología.
   
   74LS:  9 ns × 2 mW  = 18 pJ
   74HC:  8 ns × 0.003 mW (a 1 MHz) = 0.024 pJ    ← ¡muchísimo mejor!
```

---

## 6. Fan-out y fan-in

### Fan-in
Número de **entradas** que tiene una compuerta. Una NAND de 4 entradas tiene fan-in 4.
Entre mayor el fan-in, más lenta la compuerta.

### Fan-out
Número de **entradas que una salida puede manejar** sin salirse de especificación.

### Cálculo del fan-out en TTL (limitado por corriente)

```
   Fan-out = min( I_OL_max / I_IL_max ,  I_OH_max / I_IH_max )

Para 74LS:
   I_OL = 8 mA   (la salida puede absorber 8 mA en estado bajo)
   I_IL = 0.4 mA (cada entrada inyecta 0.4 mA cuando está en bajo)
   → Fan-out bajo = 8 / 0.4 = 20

   I_OH = 0.4 mA = 400 µA
   I_IH = 20 µA
   → Fan-out alto = 400 / 20 = 20

   FAN-OUT = 20 entradas 74LS   ✔
```

> **⚠️ Nota sobre la convención de signos:** las hojas de datos indican I_OL e I_IL
> con signos que representan el sentido de la corriente (entrando o saliendo del pin).
> Para el cálculo del fan-out se usan las **magnitudes**, como arriba.

### Cálculo del fan-out en CMOS (limitado por capacitancia)

```
En CMOS la corriente de entrada es de ~1 µA, así que el límite NO es la corriente.
El límite es la CAPACITANCIA acumulada, que hace lento el circuito.

Cada entrada CMOS ≈ 5 pF
Una salida 74HC maneja bien hasta ≈ 50 pF sin degradarse mucho

Fan-out práctico = 50 pF / 5 pF = 10 entradas

Se puede conectar más, pero el circuito se vuelve más lento
(τ = R_salida × C_total, módulo 00 sección 4)
```

### Qué pasa si excedes el fan-out

```
Nivel alto degradado:  V_OH cae de 2.7 V a 2.1 V
                       → se acerca peligrosamente a V_IH = 2.0 V
                       → margen de ruido casi cero
                       → el circuito falla intermitentemente ✘

Retardo aumentado:     más capacitancia = más tiempo de subida
                       → el circuito no alcanza la frecuencia esperada
```

**Solución cuando necesitas más fan-out:** usa un **buffer** (74LS244, 74HC244) que
tiene salidas de alta corriente.

---

## 7. Consumo de potencia

### En TTL: constante
```
P = VCC × I_CC
Consumo prácticamente independiente de la frecuencia.
74LS00 (4 NAND): I_CC ≈ 1.6 mA → P = 5 × 1.6m = 8 mW
```

### En CMOS: proporcional a la frecuencia

```
   P_total = P_estático + P_dinámico
   
   P_estático ≈ 0  (nanowatts)
   
   P_dinámico = C_L · V_DD² · f
   
   donde  C_L = capacitancia de carga
          V_DD = voltaje de alimentación
          f = frecuencia de conmutación
```

### Ejemplo resuelto — Por qué bajar el voltaje ahorra tanta energía

```
Un chip CMOS con C_L = 50 pF conmutando a 10 MHz:

A 5 V:    P = 50×10⁻¹² × 5² × 10×10⁶ = 50×10⁻¹² × 25 × 10⁷ = 12.5 mW

A 3.3 V:  P = 50×10⁻¹² × 3.3² × 10×10⁶ = 50×10⁻¹² × 10.89 × 10⁷ = 5.4 mW

AHORRO: 57 %  con solo bajar el voltaje.  

¿Por qué tanto? Porque el voltaje está ELEVADO AL CUADRADO.
Bajar V a la mitad reduce el consumo a la CUARTA parte.
```

**Esta ecuación explica toda la industria de los últimos 30 años:** el motivo por el
que los procesadores pasaron de 5 V a 3.3 V, luego a 1.8 V, y hoy a 0.7 V. Y por qué
tu celular baja la frecuencia del procesador cuando no lo estás usando.

---

## 8. Salidas especiales

### 8.1 El problema de conectar dos salidas

```
   Chip A (salida en ALTO)  ──┬──  Chip B (salida en BAJO)
                              │
   Chip A conecta el nodo a VCC por su PMOS
   Chip B conecta el nodo a GND por su NMOS
   
   → CORTOCIRCUITO de VCC a GND a través de los dos chips
   → corriente de cientos de mA
   → AMBOS CHIPS SE QUEMAN  ✘
```

**Nunca unas dos salidas tótem-pole.** Para eso existen las dos soluciones siguientes.

---

### 8.2 Colector abierto / drenaje abierto

La etapa de salida solo tiene el transistor **de abajo**. No hay nada arriba.

```
   Salida tótem-pole normal        Salida de colector abierto
   
        VCC                              (nada aquí arriba)
         │                                    
        ┌┴┐                                   
        │ │ (transistor superior)             
        └┬┘                                   
         ├──── Y                              ├──── Y
        ┌┴┐                                  ┌┴┐
        │ │ (transistor inferior)            │ │
        └┬┘                                  └┬┘
        GND                                  GND
        
   Estados: ALTO o BAJO             Estados: BAJO o "DESCONECTADO"
```

**Necesita una resistencia de pull-up externa:**

```
              VCC
               │
             [R_pull-up]  (típicamente 1kΩ a 10kΩ)
               │
   ────────────┼──────────── línea común
               │
       ┌───────┼───────┐
       │       │       │
     [A]     [B]     [C]     ← tres salidas de colector abierto
```

**Función lógica resultante — AND cableada (wired-AND):**
```
Si TODAS las salidas están "desconectadas" → la resistencia sube la línea a 1
Si ALGUNA salida está en bajo             → la línea baja a 0

Línea = A · B · C     ← ¡un AND sin usar ninguna compuerta AND!
```

### Aplicaciones del colector abierto

| Aplicación | Por qué |
|---|---|
| **Bus I²C** | Varios dispositivos comparten SDA y SCL |
| **Líneas de interrupción compartidas** | Cualquier dispositivo puede bajar la línea |
| **Manejar cargas de mayor voltaje** | El pull-up puede ir a 12 V o 24 V |
| **Manejar LEDs y relevadores** | El 7406/7407 aguanta 30 mA |

### Cálculo de la resistencia de pull-up

```
   R_min = (VCC − V_OL) / I_OL_max      ← límite por corriente máxima del chip
   R_max = (VCC − V_IH) / (n × I_IH + I_leak)  ← límite por nivel alto válido

Ejemplo: VCC = 5 V, chip 7406 (I_OL = 40 mA), 4 entradas TTL conectadas

   R_min = (5 − 0.4) / 0.040 = 115 Ω
   R_max = (5 − 2.0) / (4 × 20µA + 100µA) = 3 / 180µA = 16.6 kΩ
   
   Elige algo intermedio: 1 kΩ o 2.2 kΩ  ✔
   
   Más pequeña → más rápida (menos τ) pero consume más
   Más grande  → menos consumo pero más lenta
```

---

### 8.3 Salidas de tres estados (tri-state)

Tiene **tres** estados posibles: `0`, `1` y **alta impedancia (Z)** — desconectado.

```
        ┌─────┐
   A ───┤     ├─── Y
        │ BUF │
        └──┬──┘
           │
          OE  (Output Enable)
          
   OE = 1  →  Y = A       (buffer normal)
   OE = 0  →  Y = Z       (desconectado, como si el cable estuviera cortado)
```

| OE | A | Y |
|---|---|---|
| 0 | X | **Z** (alta impedancia) |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

### El bus de datos: la aplicación estrella

```
   Dispositivo A ──[buffer 3-state]──┐
   Dispositivo B ──[buffer 3-state]──┼───── BUS DE DATOS ───── CPU
   Dispositivo C ──[buffer 3-state]──┤
   Memoria       ──[buffer 3-state]──┘
   
   REGLA DE ORO: solo UN dispositivo puede tener su OE activo a la vez.
   
   Si dos hablan al mismo tiempo → CONTENCIÓN DE BUS → corriente alta
   y datos corruptos. Por eso el decodificador de direcciones (módulo 10)
   garantiza que solo un chip se habilite.
```

### Diferencia entre tri-state y colector abierto

| | Colector abierto | Tres estados |
|---|---|---|
| Necesita pull-up | **Sí** | No |
| Velocidad | Lenta (depende de R·C) | Rápida (transistor activo) |
| Estado alto | Pasivo (por la resistencia) | Activo (por el transistor) |
| Varias salidas activas | Permitido (hace AND) | **Prohibido** (contención) |
| Uso típico | I²C, interrupciones | Buses de datos, memorias |

**Chips comunes:**

- `74LS244` — buffer octal de tres estados (no inversor)
- `74LS245` — transceptor bidireccional de 8 bits
- `74LS125` / `74LS126` — cuádruple buffer tri-state

---

## 9. Schmitt trigger

### El problema
Una señal que sube lentamente (por ejemplo, la salida de un filtro RC o un sensor
analógico) pasa mucho tiempo en la zona prohibida. Durante ese tránsito, el ruido
hace que la salida **oscile varias veces** en vez de conmutar una sola vez.

```
   Entrada lenta con ruido:
                       ╱╲╱╲──────
                    ╱─╯
   umbral ─────────╳──────────────
                 ╱
        ───────╱
        
   Salida de una compuerta normal:
        ─────────┐ ┌┐ ┌──────────    ← ¡múltiples transiciones!
                 └─┘└─┘
```

### La solución: histéresis (dos umbrales)

```
   V_T+  = umbral de subida  (ej. 1.7 V)
   V_T−  = umbral de bajada  (ej. 0.9 V)
   
   Histéresis = V_T+ − V_T− = 0.8 V
   
   Comportamiento:
     Subiendo:  la salida cambia solo al cruzar V_T+ (1.7 V)
     Bajando:   la salida cambia solo al cruzar V_T− (0.9 V)
     
   Entre 0.9 V y 1.7 V la salida MANTIENE su valor anterior.
   → el ruido de menos de 0.8 V no la afecta.  ✔
```

```
   Entrada:                          
              ╱─╲╱╲───────           
   V_T+ ─────╳────────────           
   V_T− ───╱──────────────           
         ╱                           
   ─────╯                            
                                     
   Salida con Schmitt trigger:
         ──────┐                     
               └───────────  ← UNA sola transición limpia ✔
```

### Símbolo
El símbolo del Schmitt trigger lleva un pequeño lazo de histéresis dibujado dentro:

```
        ┌──────┐
   A ───┤ ⎍⎍   ├o─── Y      (el símbolo interno parece una "S" cuadrada)
        └──────┘
```

### Chips
- `74LS14` / `74HC14` — seis inversores Schmitt trigger. **El más usado.**
- `74LS132` — cuatro NAND Schmitt trigger de 2 entradas
- `40106` — versión CMOS serie 4000

### Aplicaciones (las vas a usar en el laboratorio)

```
1. ANTIRREBOTE DE BOTONES
   filtro RC (módulo 00, sección 4) + 74HC14 = señal perfectamente limpia
   
        5V ──[10k]──┬──[74HC14]──→ señal limpia
                    │
        botón ──────┤
          │        ═╪═ 1µF
         GND        │
                   GND

2. OSCILADOR SIMPLE
                 ┌───[R]───┐
                 │         │
        ─────────┴─[74HC14]┴────→ salida cuadrada
                 │
                ═╪═ C
                 │
                GND
        
        f ≈ 1 / (0.8 × R × C)     (aproximación)

3. ACONDICIONAR SEÑALES DE SENSORES
   Convertir la salida lenta/ruidosa de un sensor en una señal digital limpia.
   
4. RECUPERAR SEÑALES DEGRADADAS POR CABLE LARGO
```

---

## 10. Interfaz entre familias

> **La sección más práctica del módulo.** Vas a necesitar esto cuando conectes un
> Arduino de 5 V a un sensor de 3.3 V, o un ESP32 a un display de 5 V.

### 10.1 TTL manejando CMOS (5 V)

```
Problema:  V_OH de TTL = 2.7 V mínimo
           V_IH de 74HC = 3.5 V
           2.7 < 3.5  →  ✘ NO FUNCIONA CONFIABLEMENTE

Soluciones:
  a) Resistencia de pull-up de 4.7 kΩ en la línea
     (la salida TTL en alto es débil; el pull-up la lleva hasta ~5 V)  ✔
  b) Usar 74HCT en vez de 74HC (V_IH = 2.0 V)  ✔ ← la mejor
  c) Usar un buffer 74LS07 (colector abierto) con pull-up a 5 V  ✔
```

### 10.2 CMOS manejando TTL (5 V)

```
V_OH de 74HC = 4.4 V  >  V_IH de TTL = 2.0 V   ✔ OK en nivel
V_OL de 74HC = 0.1 V  <  V_IL de TTL = 0.8 V   ✔ OK en nivel

PERO: ¿aguanta la corriente?
   74HC entrega/absorbe 4 mA
   Cada entrada 74LS pide 0.4 mA en bajo
   Fan-out = 4 / 0.4 = 10 entradas   ✔ suficiente en la práctica
   
CONCLUSIÓN: funciona directamente, respetando el fan-out.
```

### 10.3 De 5 V a 3.3 V (¡el caso más común hoy!)

```
PROBLEMA: aplicar 5 V a una entrada de 3.3 V la DESTRUYE
          (a menos que el chip sea "5V tolerant" — revisa la hoja de datos)

SOLUCIÓN A — Divisor de voltaje (módulo 00, sección 3)
   
   5V salida ──[1kΩ]──┬──→ entrada 3.3V
                      │
                    [2kΩ]
                      │
                     GND
                     
   Vout = 5 × 2/(1+2) = 3.33 V   ✔
   
   ⚠️ Limitación: es lento (el RC con la capacitancia de entrada).
      Solo para señales por debajo de ~1 MHz.

SOLUCIÓN B — Diodo + pull-up (rápida y barata)
   
                        3.3V
                         │
                       [10kΩ]
                         │
   5V salida ───|>|──────┴──→ entrada 3.3V
              (1N4148)
              
   Cuando la salida está en 0, el diodo conduce y baja la línea.
   Cuando está en 5 V, el diodo se bloquea y el pull-up la deja en 3.3 V. ✔

SOLUCIÓN C — Convertidor de nivel dedicado (la profesional)
   Chips: TXB0104, TXS0102, 74LVC245
   Bidireccionales, rápidos, seguros. Es lo que se usa en productos reales.

SOLUCIÓN D — MOSFET (para I²C bidireccional)
   
        3.3V              5V
         │                │
       [4.7k]           [4.7k]
         │                │
   SDA_3V3 ──┬──┤├──┬── SDA_5V
             │  G   │
             S      D      (BSS138, MOSFET canal N)
             │
        G conectada a 3.3V
```

### 10.4 De 3.3 V a 5 V

```
V_OH de 3.3V CMOS = 3.0 V

¿Es suficiente para una entrada de 5 V?
   Si la entrada es TTL o 74HCT:  V_IH = 2.0 V  →  3.0 > 2.0  ✔ FUNCIONA DIRECTO
   Si la entrada es 74HC a 5 V:   V_IH = 3.5 V  →  3.0 < 3.5  ✘ NO FUNCIONA

SOLUCIÓN: usar 74HCT (no 74HC) del lado de 5 V, o un convertidor de nivel.
```

### Tabla resumen de interfaces

| De ↓ / A → | TTL 5V | 74HC 5V | 74HCT 5V | CMOS 3.3V |
|---|---|---|---|---|
| **TTL 5V** | ✔ directo | ✘ pull-up | ✔ directo | ✘ divisor |
| **74HC 5V** | ✔ directo | ✔ directo | ✔ directo | ✘ divisor |
| **CMOS 3.3V** | ✔ directo | ✘ level shifter | ✔ directo | ✔ directo |

---

## 11. Buenas prácticas de laboratorio

> **Esta sección te va a ahorrar horas de frustración.** Cada punto corresponde a un
> error que se comete todo el tiempo.

### 11.1 Capacitores de desacoplo (el más importante y el más ignorado)

```
   VCC ──┬───────┬───────┬─────── a los chips
         │       │       │
        ═╪═     ═╪═     ═╪═     ← 100 nF cerámico junto a CADA chip
         │       │       │        (lo más cerca posible de los pines VCC y GND)
   GND ──┴───────┴───────┴───────

   Además, UN capacitor electrolítico de 10-100 µF en la entrada de
   alimentación de todo el circuito.
```

**Por qué es indispensable:** cuando una compuerta conmuta, pide un pico de corriente
de decenas de mA en 2 ns. La fuente y los cables tienen inductancia y no pueden
responder tan rápido → el voltaje de VCC se hunde momentáneamente → **otros chips ven
un VCC bajo y se reinician o dan salidas erróneas**. El capacitor es un tanque local
de carga que sí puede responder en nanosegundos.

**Síntoma de que falta:** el circuito "funciona a veces", o falla cuando muchas
salidas cambian a la vez.

### 11.2 Entradas no usadas

```
✘ NUNCA dejar flotando

✔ Entradas de compuertas AND/NAND no usadas  → conectar a VCC
✔ Entradas de compuertas OR/NOR no usadas    → conectar a GND
✔ Compuertas completas sin usar en un chip   → entradas a GND y salida al aire
✔ En TTL, si conectas a VCC, usa 1 kΩ en serie (protege contra picos de VCC)
✔ En CMOS puedes conectar directo a VCC o GND
```

### 11.3 Alimentación y tierra

```
✔ Todas las tierras unidas (el error #1 del módulo 00)
✔ Cables de alimentación cortos y gruesos
✔ Verificar el voltaje CON EL CIRCUITO ENCENDIDO (no en vacío)
✔ Nunca conectar/desconectar chips con la fuente encendida
✔ Verificar el pin 1 antes de energizar (la muesca del encapsulado)
```

### 11.4 Manejo de CMOS (ESD)

```
✔ Tocar una superficie metálica aterrizada antes de manipular chips
✔ Guardar los chips en espuma conductora
✘ No trabajar sobre alfombra ni con ropa sintética
✘ No tocar los pines directamente
```

### 11.5 Diagnóstico cuando "no funciona"

```
CHECKLIST EN ORDEN:
 1. ¿Hay 5 V entre el pin de VCC y el de GND de CADA chip? (mide, no supongas)
 2. ¿Está el chip al revés? Busca la muesca.
 3. ¿Hay alguna entrada flotando?
 4. ¿Hay capacitores de desacoplo?
 5. ¿Están todas las tierras unidas?
 6. Con el multímetro, verifica cada entrada: ¿está en 0 V o en 5 V,
    o en algún valor intermedio raro (2.4 V = flotando)?
 7. Verifica la lógica compuerta por compuerta, empezando por las entradas.
 8. ¿Hay dos salidas conectadas entre sí? (busca cortos con el multímetro)
 9. ¿El chip se calienta? Si sí, apaga inmediatamente: hay un corto.
10. Sustituye el chip por otro (a veces sí está quemado).
```

---

## ⚠️ Errores típicos del módulo 06

1. **Dejar entradas CMOS flotando.** Quema el chip.
2. **Unir dos salidas tótem-pole.** Quema ambos chips.
3. **Olvidar los capacitores de desacoplo.** Fallas intermitentes imposibles de
   depurar.
4. **Aplicar 5 V a una entrada de 3.3 V.** Destruye el chip.
5. **Usar 74HC alimentado por una salida TTL** sin pull-up.
6. **Olvidar la resistencia de pull-up en salidas de colector abierto.** La salida
   nunca llega a nivel alto.
7. **Habilitar dos buffers tri-state al mismo tiempo en el mismo bus.**
8. **Exceder el fan-out** y luego no entender por qué el nivel alto está en 2.1 V.
9. **Confundir V_OH con V_IH.** La `O` es de *output*, la `I` es de *input*.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Tri-state | 10 (buses de memoria), 08 (registros con salida a bus) |
| Schmitt trigger | 13 (antirrebote), acondicionamiento de sensores |
| Colector abierto | Comunicación I²C con sensores, PLC |
| Interfaz de voltajes | Cada vez que conectes un Arduino a un sensor |
| Capacitores de desacoplo | Todo diseño de PCB de tu carrera |
| P = CV²f | Diseño de sistemas embebidos de bajo consumo |

---

## 📝 Ejercicios

**Nivel 1 — Niveles y márgenes**

1. Un chip tiene V_OH=3.8 V, V_OL=0.35 V, V_IH=2.4 V, V_IL=0.9 V. Calcula NM_H y NM_L.
   ¿Cuál es el margen crítico?
2. Un 74HC alimentado a 3.3 V: calcula V_IH y V_IL usando la regla 30/70.
3. Si una señal llega con 1.6 V a una entrada 74LS, ¿cómo se interpreta? ¿Y a una
   74HC de 5 V? ¿Y a una 74HC de 3.3 V?

**Nivel 2 — Fan-out y tiempos**

4. Una salida 74LS (I_OL=8 mA, I_OH=400 µA) maneja entradas 74LS (I_IL=0.4 mA,
   I_IH=20 µA). Calcula el fan-out. ¿Cuántas puedes conectar realmente?
5. Un circuito tiene 6 niveles de compuertas 74HC (tPD = 8 ns). Calcula el retardo
   total y la frecuencia máxima segura.
6. Calcula la constante de tiempo de una salida con R=150 Ω manejando 12 entradas de
   5 pF cada una. ¿Cuánto tarda en llegar al 95 %?

**Nivel 3 — Potencia**

7. Un chip CMOS con C_L = 80 pF opera a 5 V y 20 MHz. Calcula su potencia dinámica.
8. El mismo chip a 3.3 V y 20 MHz. ¿Qué porcentaje de ahorro se obtiene?
9. ¿A qué frecuencia consumiría un 74HC00 lo mismo que un 74LS00 (8 mW)? Usa
   C_L = 50 pF y VCC = 5 V.

**Nivel 4 — Colector abierto y tri-state**

10. Diseña un sistema donde 4 sensores comparten una línea de alarma con salidas de
    colector abierto. Calcula la resistencia de pull-up si VCC=5 V, I_OL=16 mA y hay
    3 entradas TTL conectadas.
11. Explica qué pasa físicamente si dos buffers tri-state se habilitan simultáneamente,
    uno con salida 1 y el otro con 0. Estima la corriente si cada uno tiene 25 Ω de
    resistencia de salida.
12. Diseña un bus de 4 bits donde 3 fuentes distintas puedan escribir, usando 74LS244
    y un decodificador 74138 para el control de habilitación.

**Nivel 5 — Interfaz y práctica**

13. Diseña la interfaz para conectar una salida de un Arduino (5 V) a la entrada de un
    módulo ESP32 (3.3 V, no tolerante a 5 V). Da dos soluciones y compáralas.
14. Diseña un circuito antirrebote completo para un botón, usando RC + 74HC14.
    Calcula R y C para filtrar rebotes de 15 ms.
15. Diseña un oscilador de 1 kHz con un 74HC14, R y C. Usa `f ≈ 1/(0.8·R·C)` y elige
    valores comerciales.
16. Un circuito con 8 chips 74HC funciona bien a 100 kHz pero falla a 5 MHz. Enumera
    5 causas posibles ordenadas de la más probable a la menos, y cómo verificar cada
    una.

---

## ✅ Checklist del módulo 06

- [ ] Dibujar el diagrama de niveles lógicos y ubicar V_OH, V_OL, V_IH, V_IL
- [ ] Calcular márgenes de ruido y decir cuál es el crítico
- [ ] Explicar por qué CMOS tolera más ruido que TTL
- [ ] Explicar por qué una entrada CMOS flotante destruye el chip
- [ ] Calcular el fan-out de TTL por corriente y el de CMOS por capacitancia
- [ ] Usar `P = C·V²·f` y explicar por qué bajar el voltaje ahorra tanto
- [ ] Explicar el AND cableado y calcular la resistencia de pull-up
- [ ] Distinguir colector abierto de tri-state y decir cuándo usar cada uno
- [ ] Explicar la histéresis del Schmitt trigger y dibujar sus formas de onda
- [ ] Diseñar la interfaz entre 5 V y 3.3 V en ambos sentidos
- [ ] Enumerar las buenas prácticas de laboratorio y el checklist de diagnóstico

**Siguiente:** [`07-latches-flipflops.md`](07-latches-flipflops.md)
