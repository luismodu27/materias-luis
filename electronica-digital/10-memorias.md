# Módulo 10 — Memorias semiconductoras

> Todo lo que has visto hasta ahora almacena unos pocos bits. Aquí escalas a millones.
> Es el puente hacia microcontroladores y Arquitectura de Computadoras.

---

## Índice
1. [Conceptos y organización](#1-conceptos-y-organización)
2. [Clasificación de memorias](#2-clasificación-de-memorias)
3. [ROM y sus variantes](#3-rom-y-sus-variantes)
4. [RAM estática (SRAM)](#4-ram-estática-sram)
5. [RAM dinámica (DRAM)](#5-ram-dinámica-dram)
6. [Memorias no volátiles modernas](#6-memorias-no-volátiles-modernas)
7. [Señales de control y ciclos de lectura/escritura](#7-señales-de-control)
8. [Expansión de memoria](#8-expansión-de-memoria)
9. [Decodificación de direcciones y mapa de memoria](#9-decodificación-de-direcciones)
10. [Implementar funciones lógicas con ROM](#10-implementar-funciones-lógicas-con-rom)
11. [Ejercicios](#-ejercicios)

---

## 1. Conceptos y organización

### Organización de una memoria

```
Una memoria se describe como  N × M  donde:
   N = número de LOCALIDADES (palabras)
   M = número de BITS por localidad (ancho de palabra)

Ejemplo: memoria de 1024 × 8
   → 1024 localidades, cada una de 8 bits
   → capacidad total = 1024 × 8 = 8192 bits = 8 Kbit = 1 KByte
```

### Las tres señales fundamentales

```
                    ┌───────────────┐
   Direcciones  ───→│               │
   A0..An-1         │               │
                    │    MEMORIA    │
   Datos        ←──→│    N × M      │
   D0..Dm-1         │               │
                    │               │
   Control      ───→│               │
   CS', OE', WE'    └───────────────┘
```

| Grupo | Función | Dirección |
|---|---|---|
| **Direcciones (A)** | Seleccionan qué localidad | Entrada |
| **Datos (D)** | Transportan el contenido | Bidireccional |
| **Control** | Habilitación, lectura, escritura | Entrada |

### La relación entre líneas de dirección y localidades

```
   Número de localidades = 2^(número de líneas de dirección)

   10 líneas (A0..A9)  →  2¹⁰ = 1024 localidades = 1 K
   16 líneas           →  2¹⁶ = 65 536 localidades = 64 K
   20 líneas           →  2²⁰ = 1 048 576 = 1 M
   32 líneas           →  2³² = 4 G
```

### Ejemplo resuelto

```
Una memoria tiene 13 líneas de dirección y 8 líneas de datos.
(a) ¿Cuántas localidades tiene?
(b) ¿Cuál es su capacidad total?
(c) ¿Cuál es la última dirección en hexadecimal?

(a) 2¹³ = 8192 localidades = 8 K
(b) 8192 × 8 bits = 65 536 bits = 8 KBytes
(c) La primera dirección es 0, la última es 8191
    8191 en binario = 1 1111 1111 1111 (13 bits, todos en 1)
    En hex: 1FFF₁₆   ✔
    
    → El rango completo es 0000₁₆ a 1FFF₁₆
```

---

## 2. Clasificación de memorias

```
                         MEMORIAS
                            │
          ┌─────────────────┴─────────────────┐
          │                                   │
      VOLÁTILES                          NO VOLÁTILES
   (pierden datos sin                 (conservan datos sin
     alimentación)                       alimentación)
          │                                   │
     ┌────┴────┐               ┌──────────────┼──────────────┐
     │         │               │              │              │
   SRAM      DRAM            ROM           EPROM         FLASH
     │         │            PROM          EEPROM         (NAND/NOR)
  rápida    densa          (fija)      (reprogramable)
  cara      barata
  (caché)   (RAM PC)
```

### Tabla comparativa

| Tipo | Volátil | Escribible | Velocidad | Densidad | Costo/bit | Uso típico |
|---|---|---|---|---|---|---|
| **SRAM** | Sí | Sí | Muy rápida (1–10 ns) | Baja | Alto | Caché, registros |
| **DRAM** | Sí | Sí | Media (50 ns) | **Alta** | Bajo | RAM principal |
| **ROM** | No | No (de fábrica) | Media | Alta | Muy bajo (en volumen) | Firmware masivo |
| **PROM** | No | Una vez | Media | Alta | Bajo | Producción pequeña |
| **EPROM** | No | Sí (borrado UV) | Media | Media | Medio | Obsoleta |
| **EEPROM** | No | Sí (eléctrico, por byte) | Lenta al escribir | Baja | Alto | Configuración, calibración |
| **Flash** | No | Sí (por bloques) | Lenta al escribir | Muy alta | Muy bajo | SSD, USB, firmware |

---

## 3. ROM y sus variantes

### Estructura interna de una ROM

Una ROM es literalmente un **decodificador + una matriz de conexiones**.

```
              ┌───────────┐
   A1 ────────┤           ├── W0 ──●───○───●───○──  (● = hay conexión → 1)
   A0 ────────┤ DECOD 2:4 ├── W1 ──○───●───●───○──  (○ = sin conexión → 0)
              │           ├── W2 ──●───●───○───●──
              │           ├── W3 ──○───○───●───●──
              └───────────┘        │   │   │   │
                                   D3  D2  D1  D0
                                   
   Cada línea de palabra (Wi) se activa para una dirección.
   Los puntos de conexión determinan el dato almacenado.

   Contenido:
      Dirección 00 → 1010
      Dirección 01 → 0110
      Dirección 10 → 1101
      Dirección 11 → 0011
```

> **Observación clave:** las líneas `W` del decodificador son los **mintérminos** de
> las direcciones. Por eso una ROM puede implementar cualquier función lógica
> (sección 10).

### Variantes

| Tipo | Cómo se programa | Cómo se borra |
|---|---|---|
| **Mask ROM** | En la fábrica, con la máscara del chip | No se borra |
| **PROM** | El usuario funde fusibles internos | No se borra (OTP: *one-time programmable*) |
| **EPROM** | Con un programador (voltaje alto) | Luz ultravioleta por 20 min (ventana de cuarzo) |
| **EEPROM** | Eléctricamente, byte por byte | Eléctricamente, byte por byte |
| **Flash** | Eléctricamente, por páginas | Eléctricamente, por **bloques** completos |

**La EPROM con ventanita de cuarzo** (27C64, 27C256) es la que sale en los libros
clásicos. Ya no se usa, pero se pregunta en examen: la ventana es para que la luz UV
llegue al chip y descargue las compuertas flotantes.

---

## 4. RAM estática (SRAM)

### Celda de 6 transistores

```
        VDD                VDD
         │                  │
        ┌┴┐                ┌┴┐
     ┌──┤ │ PMOS        ┌──┤ │ PMOS
     │  └┬┘             │  └┬┘
     │   ├──────┬───────┼───┤
     │   │      │       │   │
     │  ┌┴┐     │      ┌┴┐  │
     └──┤ │ NMOS│  ┌───┤ │ NMOS
        └┬┘     │  │   └┬┘  │
         │      │  │    │   │
        GND     └──┼────┘  GND
                   │
     M1 ───┤├──────┴──────┤├─── M2   (transistores de acceso)
           │                 │
      Bit line          Bit line'
                   │
              Word line (selección)
```

**Es literalmente dos inversores CMOS realimentados** (el latch del módulo 07,
sección 1) más dos transistores de acceso.

### Características

```
✔ No necesita refresco: mientras haya alimentación, el dato se mantiene
✔ Muy rápida (el latch responde en 1-2 ns)
✔ Interfaz simple
✘ 6 transistores por bit → poca densidad, chip grande y caro
✘ Consume corriente estática (pequeña, pero no cero)
```

**Usos:** caché de procesadores (L1, L2, L3), memoria de microcontroladores, buffers
rápidos.

**Chips clásicos:** `6116` (2K×8), `6264` (8K×8), `62256` (32K×8).

---

## 5. RAM dinámica (DRAM)

### Celda de 1 transistor + 1 capacitor

```
   Word line
       │
       ├──┤├──┬───────
       │      │
      (T)    ═╪═ C  (≈ 30 fF)
              │
             GND
       │
   Bit line
```

**Solo 2 componentes por bit.** Por eso una DRAM cabe 6 veces más datos que una SRAM
del mismo tamaño físico.

### El problema: la fuga

```
El capacitor de 30 femtofarads pierde su carga por corrientes de fuga
en unos MILISEGUNDOS.

→ Hay que REFRESCAR: leer y reescribir cada fila cada ~64 ms.

Consecuencias:
  - Se necesita un CONTROLADOR DE MEMORIA que haga el refresco
  - Durante el refresco, la memoria no está disponible (~1-2 % del tiempo)
  - Consume energía constantemente aunque no la uses
  - Si apagas la PC, todo se pierde en milisegundos
```

### Multiplexado de direcciones

Para reducir el número de pines, la DRAM recibe la dirección **en dos partes**:

```
   Dirección de 20 bits (1M localidades):
   
   Primero:  se envían los 10 bits de FILA    → se activa RAS' (Row Address Strobe)
   Después:  se envían los 10 bits de COLUMNA → se activa CAS' (Column Address Strobe)
   
   Solo se necesitan 10 pines de dirección en vez de 20.  ✔
   
   RAS'  ───┐                    ┌───
            └────────────────────┘
   CAS'  ─────────┐        ┌─────────
                  └────────┘
   Addr  ─────[FILA]──[COLUMNA]──────
```

### Comparación SRAM vs. DRAM

| | SRAM | DRAM |
|---|---|---|
| Transistores por bit | 6 | 1 (+ capacitor) |
| Refresco | No | **Sí** (cada ~64 ms) |
| Velocidad de acceso | 1–10 ns | 40–60 ns |
| Densidad | Baja | **Alta** |
| Costo por bit | Alto | **Bajo** |
| Complejidad de control | Simple | Necesita controlador |
| Uso | Caché | RAM principal |

**Evolución de la DRAM:** FPM → EDO → SDRAM → DDR → DDR2 → DDR3 → DDR4 → DDR5. Todas
usan la misma celda de 1T1C; lo que cambia es el protocolo de acceso.

---

## 6. Memorias no volátiles modernas

### El transistor de compuerta flotante (el corazón de EEPROM y Flash)

```
              Compuerta de control
                     │
        ┌────────────┴────────────┐
        │      óxido aislante     │
        ├─────────────────────────┤
        │   COMPUERTA FLOTANTE    │  ← aquí se atrapan los electrones
        ├─────────────────────────┤
        │      óxido aislante     │
   ┌────┴─────┐             ┌─────┴────┐
   │  FUENTE  │  canal      │ DRENAJE  │
   └──────────┘             └──────────┘

FUNCIONAMIENTO:
  Sin carga en la flotante  →  el transistor conduce normalmente  →  "1"
  Con electrones atrapados  →  se necesita más voltaje para conducir  →  "0"
  
  Los electrones quedan atrapados por el óxido aislante durante
  DÉCADAS sin alimentación. Por eso es no volátil.  ✔
  
PROGRAMACIÓN: se aplica alto voltaje (12-20 V) para que los electrones
              atraviesen el óxido (efecto túnel / inyección de portadores calientes)
              
BORRADO:      voltaje inverso para sacar los electrones
```

### Por qué la Flash tiene ciclos de escritura limitados

```
Cada vez que los electrones atraviesan el óxido, lo dañan un poco.
Después de miles de ciclos, el óxido se degrada y la celda ya no retiene bien.

   EEPROM:  ~1 000 000 ciclos de escritura
   Flash NOR: ~100 000 ciclos
   Flash NAND SLC: ~100 000 ciclos
   Flash NAND MLC/TLC/QLC: 3 000 a 1 000 ciclos  ← los SSD baratos

→ Por eso los SSD tienen "wear leveling": distribuyen las escrituras
  para que no se desgaste siempre la misma zona.
  
→ Por eso en un microcontrolador NO debes escribir en EEPROM dentro de
  un bucle rápido: la quemas en minutos.
```

### NOR Flash vs. NAND Flash

| | NOR Flash | NAND Flash |
|---|---|---|
| Acceso | Aleatorio (byte por byte) | Secuencial (por página) |
| Lectura | Rápida | Más lenta |
| Escritura | Lenta | Rápida (por página) |
| Densidad | Menor | **Mucho mayor** |
| Uso | Firmware ejecutable (código) | Almacenamiento masivo (SSD, USB, SD) |

**Regla:** el código se ejecuta desde NOR (o se copia a RAM); los datos se guardan en
NAND.

---

## 7. Señales de control

### Las tres señales estándar

```
   CS'  (Chip Select) o CE' (Chip Enable)
        Activa el chip completo. Si CS'=1, el chip está "dormido":
        no responde, su bus de datos queda en alta impedancia (Z),
        y consume mínima corriente.
        
   OE'  (Output Enable)
        Habilita las salidas de datos (buffers tri-state).
        Se usa para LECTURA.
        
   WE'  (Write Enable)  o  R/W'
        Cuando está activo, se ESCRIBE el dato del bus en la localidad.
```

### Tabla de operación de una RAM típica

| CS' | OE' | WE' | Operación | Bus de datos |
|---|---|---|---|---|
| 1 | X | X | **Deshabilitado** | Alta impedancia (Z) |
| 0 | 0 | 1 | **Lectura** | La memoria maneja el bus (salida) |
| 0 | X | 0 | **Escritura** | La CPU maneja el bus (entrada) |
| 0 | 1 | 1 | Seleccionado, sin operación | Alta impedancia (Z) |

> **Nota:** en escritura, `WE'` tiene prioridad sobre `OE'` en la mayoría de los chips
> (así se evita que la memoria y la CPU manejen el bus a la vez).

### Ciclo de lectura (diagrama de tiempos)

```
   Direcciones  ─────┬──────────────────────┬────────
                     │      VÁLIDAS         │
                     
   CS'          ─────┐                  ┌───────────
                     └──────────────────┘
                     
   OE'          ───────┐              ┌─────────────
                       └──────────────┘
                       
   Datos        ────────────────┬─────────┬─────────
                (alta Z)        │ VÁLIDOS │  (alta Z)
                
                     │←── tAA ──→│
                     
   tAA = TIEMPO DE ACCESO desde dirección
         (el parámetro más importante: define qué tan rápida es la memoria)
         Típico: 55 ns, 70 ns, 100 ns en SRAM clásicas
```

### Ciclo de escritura

```
   Direcciones  ─────┬──────────────────────┬────────
                     │      VÁLIDAS         │
                     
   CS'          ─────┐                  ┌───────────
                     └──────────────────┘
                     
   WE'          ───────┐          ┌─────────────────
                       └──────────┘
                       │← tWP →│
                       
   Datos        ──────────┬──────────┬──────────────
                          │  VÁLIDOS │
                          │←tDS→│←tDH→│
                
   tWP = ancho mínimo del pulso de escritura
   tDS = tiempo de setup del dato antes del flanco de subida de WE'
   tDH = tiempo de hold del dato después
```

> **⚠️ Es el mismo concepto de setup/hold del módulo 07.** La memoria es un montón de
> flip-flops (o latches), así que tiene los mismos requisitos de tiempo.

---

## 8. Expansión de memoria

### 8.1 Expansión del ancho de palabra (más bits por localidad)

**Problema:** tienes chips de 2K × 4 y necesitas 2K × 8.

```
        A0-A10  (11 líneas, compartidas)
           │
     ┌─────┴─────┐         ┌───────────┐
     │           │         │           │
   ┌─┴─────────┐ │       ┌─┴─────────┐ │
   │  2K × 4   │ │       │  2K × 4   │ │
   │   #1      │ │       │   #2      │ │
   └─┬─┬─┬─┬───┘ │       └─┬─┬─┬─┬───┘ │
     │ │ │ │     │         │ │ │ │     │
    D0 D1 D2 D3  │        D4 D5 D6 D7  │
                 │                     │
     CS' ────────┴─────────────────────┘
     (los DOS chips se seleccionan a la vez)

RESULTADO: 2K × 8   ✔
   - Mismas líneas de dirección a ambos chips
   - Mismo CS' a ambos (siempre trabajan juntos)
   - Los datos se CONCATENAN
```

### 8.2 Expansión de capacidad (más localidades)

**Problema:** tienes chips de 2K × 8 y necesitas 8K × 8.

```
   Necesitas 4 chips.
   
   2K necesita 11 líneas de dirección (2¹¹ = 2048)
   8K necesita 13 líneas de dirección (2¹³ = 8192)
   
   → Las 11 líneas bajas (A0-A10) van a TODOS los chips
   → Las 2 líneas altas (A11, A12) van a un DECODIFICADOR que elige el chip
```

```
              A0-A10 (a todos los chips)
                 │
   A11 ──┐   ┌───┴────┬────────┬────────┬────────┐
   A12 ──┤   │        │        │        │        │
       ┌─┴───┴──┐  ┌──┴───┐ ┌──┴───┐ ┌──┴───┐ ┌──┴───┐
       │ DECOD  ├──┤2K×8  │ │2K×8  │ │2K×8  │ │2K×8  │
       │  2:4   │Y0│ #1   │ │ #2   │ │ #3   │ │ #4   │
       │ (74139)├──┼──────┘ │      │ │      │ │      │
       └────────┘Y1└────────┼──────┘ │      │ │      │
                 Y2─────────┴────────┼──────┘ │      │
                 Y3──────────────────┴────────┴──────┘
                 (cada salida va al CS' de un chip)
                 
   Los buses de DATOS de los 4 chips se unen entre sí
   (es seguro porque solo un CS' está activo a la vez → los demás
    están en alta impedancia).  ← ¡Aquí es donde se usa el tri-state
                                   del módulo 06!
```

### Mapa de direcciones resultante

| Chip | A12 A11 | Rango de direcciones | Hex |
|---|---|---|---|
| #1 | 0 0 | 0 – 2047 | `0000` – `07FF` |
| #2 | 0 1 | 2048 – 4095 | `0800` – `0FFF` |
| #3 | 1 0 | 4096 – 6143 | `1000` – `17FF` |
| #4 | 1 1 | 6144 – 8191 | `1800` – `1FFF` |

---

## 9. Decodificación de direcciones

### El problema real
Un microcontrolador tiene un espacio de direcciones (por ejemplo, 64 K con 16 líneas)
y hay que repartirlo entre RAM, ROM y periféricos.

### Ejemplo resuelto completo

**Sistema con bus de 16 bits de dirección (64 K). Se requiere:**
```
   ROM  de 8 K  en las direcciones  0000H – 1FFFH
   RAM  de 8 K  en las direcciones  8000H – 9FFFH
   Puerto de E/S en la dirección    C000H
```

### PASO 1 — Analizar los bits de dirección

```
ROM (0000H a 1FFFH):
   0000H = 0000 0000 0000 0000
   1FFFH = 0001 1111 1111 1111
            ↑↑↑ ↑
            │││ └── A12..A0 varían (13 bits → 8 K) ✔
            └┴┴──── A15=0, A14=0, A13=0  (constantes)
            
   → Condición de selección:  A15'·A14'·A13'

RAM (8000H a 9FFFH):
   8000H = 1000 0000 0000 0000
   9FFFH = 1001 1111 1111 1111
            ↑↑↑
            └┴┴──── A15=1, A14=0, A13=0
            
   → Condición de selección:  A15·A14'·A13'

PUERTO (C000H):
   C000H = 1100 0000 0000 0000
            ↑↑
            └┴──── A15=1, A14=1
            
   → Condición (decodificación parcial): A15·A14
```

### PASO 2 — Implementar con un 74138

```
Conectando A15, A14, A13 a las entradas C, B, A del 74138:

   A15 → C (MSB)
   A14 → B
   A13 → A (LSB)
   
   G1 = 1, G2A' = 0, G2B' = 0 (habilitado siempre)

   Salida │ A15 A14 A13 │ Rango de direcciones │ Dispositivo
   -------|-------------|----------------------|-------------
     Y0'  │  0   0   0  │  0000H - 1FFFH       │  ROM     ✔
     Y1'  │  0   0   1  │  2000H - 3FFFH       │  (libre)
     Y2'  │  0   1   0  │  4000H - 5FFFH       │  (libre)
     Y3'  │  0   1   1  │  6000H - 7FFFH       │  (libre)
     Y4'  │  1   0   0  │  8000H - 9FFFH       │  RAM     ✔
     Y5'  │  1   0   1  │  A000H - BFFFH       │  (libre)
     Y6'  │  1   1   0  │  C000H - DFFFH       │  PUERTO  ✔
     Y7'  │  1   1   1  │  E000H - FFFFH       │  (libre)
```

### PASO 3 — Diagrama completo

```
   A15 ───┐
   A14 ───┤ 74138  Y0' ─────────────→ CS' de la ROM
   A13 ───┤        Y4' ─────────────→ CS' de la RAM
          │        Y6' ─────────────→ CS' del PUERTO
          └────────
          
   A0-A12 ────────┬──────────┬─────── (a ROM y RAM)
                  │          │
   D0-D7  ───────┬┴─────────┬┴─────── (bus de datos común, tri-state)
                 │          │
   RD' (lectura)─┴──────────┴──────── a OE' de ambas
   WR' (escritura)──────────┴──────── a WE' de la RAM
```

### Decodificación completa vs. parcial

```
DECODIFICACIÓN COMPLETA:
   Se usan TODAS las líneas de dirección. Cada dispositivo ocupa
   exactamente su rango.
   ✔ Sin ambigüedades
   ✘ Más compuertas

DECODIFICACIÓN PARCIAL:
   Se ignoran algunas líneas altas. El dispositivo aparece REPETIDO
   ("imágenes fantasma") en varias zonas del mapa.
   
   Ejemplo: el puerto de C000H con decodificación parcial (solo A15·A14)
            responde en TODO el rango C000H-FFFFH, o sea 16 384 direcciones
            distintas apuntan al mismo puerto.
            
   ✔ Menos compuertas, más barato
   ✘ Desperdicia espacio de direcciones
   → Es común en sistemas embebidos pequeños donde sobra espacio
```

---

## 10. Implementar funciones lógicas con ROM

### Idea central
Una ROM de `2ⁿ × m` puede implementar **m funciones distintas de n variables**, sin
simplificar nada. Las entradas son las direcciones, y el contenido es la tabla de
verdad.

### Ejemplo resuelto — Convertidor de binario a Gray de 3 bits con ROM

```
Necesito: 3 entradas → ROM de 2³ = 8 localidades
          3 salidas  → 3 bits por localidad
          
→ ROM de 8 × 3

Contenido:

   Dirección (binario)  │  Dato (Gray)
   A2 A1 A0             │  D2 D1 D0
   ---------------------|-------------
    0  0  0   (0)       │  0  0  0
    0  0  1   (1)       │  0  0  1
    0  1  0   (2)       │  0  1  1
    0  1  1   (3)       │  0  1  0
    1  0  0   (4)       │  1  1  0
    1  0  1   (5)       │  1  1  1
    1  1  0   (6)       │  1  0  1
    1  1  1   (7)       │  1  0  0

Ni una sola compuerta. Ni un mapa de Karnaugh. ✔
```

### Ejemplo resuelto — Decodificador BCD a 7 segmentos con ROM

```
4 entradas (BCD) → ROM de 16 localidades
7 salidas (segmentos) → 7 bits (se usa una ROM de 16 × 8, sobra 1 bit)

   Dir │ Dígito │ dp g f e d c b a  (hex)
   ----|--------|-------------------------
    0  │   0    │ 0 0 1 1 1 1 1 1  = 3F
    1  │   1    │ 0 0 0 0 0 1 1 0  = 06
    2  │   2    │ 0 1 0 1 1 0 1 1  = 5B
    3  │   3    │ 0 1 0 0 1 1 1 1  = 4F
    4  │   4    │ 0 1 1 0 0 1 1 0  = 66
    5  │   5    │ 0 1 1 0 1 1 0 1  = 6D
    6  │   6    │ 0 1 1 1 1 1 0 1  = 7D
    7  │   7    │ 0 0 0 0 0 1 1 1  = 07
    8  │   8    │ 0 1 1 1 1 1 1 1  = 7F
    9  │   9    │ 0 1 1 0 1 1 1 1  = 6F
   10  │  (A)   │ 0 1 1 1 0 1 1 1  = 77   ← ¡puedes agregar hexadecimal gratis!
   11  │  (b)   │ 0 1 1 1 1 1 0 0  = 7C
   12  │  (C)   │ 0 0 1 1 1 0 0 1  = 39
   13  │  (d)   │ 0 1 0 1 1 1 1 0  = 5E
   14  │  (E)   │ 0 1 1 1 1 0 0 1  = 79
   15  │  (F)   │ 0 1 1 1 0 0 0 1  = 71

Estos valores hexadecimales son los MISMOS que usarás cuando programes
un display de 7 segmentos en un microcontrolador. Guárdalos.
```

### Comparación de enfoques para implementar funciones

| Método | Ventaja | Desventaja |
|---|---|---|
| **Compuertas** | Rápido, barato para funciones simples | Hay que simplificar; cambiar = rediseñar |
| **MUX** | Sin simplificar; 1 chip | Una función por MUX |
| **Decodificador + NAND** | Varias funciones | Solo hasta 3–4 variables |
| **ROM** | Cualquier función, cualquier cantidad; **cambiar el diseño = reprogramar** | Lenta (~50 ns); crece 2ⁿ |
| **PLD/FPGA** (módulo 11) | Lo mejor de todo | Requiere herramientas |

> **La gran ventaja de la ROM:** si cambias el diseño, no tocas ni un cable. Solo
> reprogramas. Esa idea es lo que llevó a los PLD y las FPGA (módulo 11) y, en última
> instancia, al microprocesador.

---

## ⚠️ Errores típicos del módulo 10

1. **Confundir capacidad en bits con capacidad en bytes.** Una memoria de 64 Kbit es
   de 8 KByte.
2. **Calcular mal las líneas de dirección.** 8 K necesita 13 líneas (2¹³=8192), no 8.
3. **Al expandir la capacidad, conectar las líneas altas a los chips.** Van al
   decodificador, no a los chips.
4. **Unir los buses de datos sin tri-state.** Contención y chips quemados.
5. **Olvidar que solo un CS' puede estar activo a la vez.**
6. **Escribir en EEPROM/Flash dentro de un bucle rápido.** La destruyes.
7. **Confundir OE' con CS'.** `CS'` habilita el chip completo; `OE'` solo las salidas.
8. **Olvidar el tiempo de acceso.** Si la CPU lee antes de `tAA`, obtiene basura.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Decodificación de direcciones | Arquitectura de Computadoras, sistemas embebidos |
| Tri-state en buses | 06 (ya lo viste), diseño de buses reales |
| ROM como tabla de búsqueda | 11 (LUT de FPGA es exactamente esto), microcontroladores |
| EEPROM | Guardar calibración de sensores, parámetros de un PLC |
| Flash | Programar cualquier microcontrolador |
| Setup/hold de escritura | Interfaz de memoria a alta velocidad |

---

## 📝 Ejercicios

**Nivel 1 — Organización**

1. Una memoria de 4096 × 8: (a) ¿cuántas líneas de dirección? (b) ¿cuántas de datos?
   (c) ¿capacidad en KByte? (d) ¿última dirección en hex?
2. ¿Cuántos bits tiene una memoria de 32 K × 16? Exprésalo en KByte.
3. Una memoria tiene 18 líneas de dirección y 4 de datos. Da su organización N × M y
   su capacidad total.

**Nivel 2 — Tipos de memoria**

4. Explica por qué la DRAM necesita refresco y la SRAM no, en términos de su celda.
5. ¿Por qué una Flash NAND es más barata por bit que una SRAM? Compara transistores
   por bit.
6. Un microcontrolador tiene 2 KB de EEPROM con 100 000 ciclos de escritura. Si tu
   programa escribe una variable cada segundo en la misma dirección, ¿en cuánto tiempo
   se agota? ¿Cómo lo evitarías?

**Nivel 3 — Expansión**

7. Con chips de 1K × 4, construye una memoria de 1K × 8. Dibuja el diagrama.
8. Con chips de 4K × 8, construye una memoria de 16K × 8. Indica qué líneas van al
   decodificador y da el mapa de direcciones.
9. Con chips de 2K × 4, construye una memoria de 8K × 8. ¿Cuántos chips necesitas?
   (Pista: hay que expandir en ambas dimensiones.)

**Nivel 4 — Decodificación**

10. Un sistema con 16 líneas de dirección necesita: ROM 16K en 0000H, RAM 16K en
    4000H, y 4 puertos de E/S en E000H, E001H, E002H, E003H. Diseña la decodificación
    completa con 74138 y compuertas. Da el mapa de memoria.
11. Determina el rango de direcciones que ocupa un chip de 4K × 8 cuyo CS' se activa
    con `A15·A14'·A13·A12'`.
12. Un puerto se decodifica solo con `A15'·A14`. Con 16 líneas de dirección, ¿en
    cuántas direcciones distintas responde? ¿Cuál es el rango?

**Nivel 5 — ROM como lógica**

13. Diseña con una ROM el convertidor de código Gray de 4 bits a binario. Escribe la
    tabla completa de contenido.
14. Implementa con una sola ROM las cuatro funciones:
    `F1 = Σm(0,2,5,7)`, `F2 = Σm(1,3,4,6)`, `F3 = Σm(0,1,2,3)`, `F4 = Σm(4,5,6,7)`
    de 3 variables. ¿Qué tamaño de ROM necesitas? Escribe su contenido en hexadecimal.
15. Diseña con ROM un multiplicador de 3 bits × 3 bits. ¿Qué tamaño de ROM necesitas?
16. Compara: implementar el decodificador BCD a 7 segmentos con (a) compuertas y
    Karnaugh, (b) un 7447, (c) una ROM de 16×8. Discute costo, velocidad y facilidad
    de modificación.

---

## ✅ Checklist del módulo 10

- [ ] Calcular localidades, capacidad y última dirección de cualquier memoria
- [ ] Clasificar memorias por volatilidad y capacidad de escritura
- [ ] Explicar la celda SRAM de 6T y la DRAM de 1T1C
- [ ] Explicar por qué la DRAM necesita refresco
- [ ] Explicar el transistor de compuerta flotante y por qué la Flash se desgasta
- [ ] Describir las señales CS', OE', WE' y la tabla de operación
- [ ] Dibujar los ciclos de lectura y escritura con sus tiempos
- [ ] Expandir memoria en ancho de palabra y en capacidad
- [ ] Diseñar la decodificación de direcciones con un 74138
- [ ] Construir un mapa de memoria completo
- [ ] Implementar funciones lógicas con ROM

**Siguiente:** [`11-pld-fpga-vhdl.md`](11-pld-fpga-vhdl.md)
