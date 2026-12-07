# Módulo 12 — Interfaz con el mundo analógico: ADC y DAC

> El mundo real es analógico: temperatura, presión, posición, fuerza. Tu circuito
> digital solo entiende ceros y unos. **Este módulo es el puente**, y es probablemente
> el más directamente aplicable a tu carrera.

---

## Índice
1. [Por qué necesitas convertir](#1-por-qué-necesitas-convertir)
2. [Muestreo y teorema de Nyquist](#2-muestreo-y-teorema-de-nyquist)
3. [Cuantización y resolución](#3-cuantización-y-resolución)
4. [Convertidor D/A: escalera R-2R](#4-convertidor-da-escalera-r-2r)
5. [Convertidor D/A por PWM](#5-convertidor-da-por-pwm)
6. [Convertidor A/D: arquitecturas](#6-convertidor-ad-arquitecturas)
7. [Circuitos de acondicionamiento](#7-circuitos-de-acondicionamiento)
8. [Parámetros y errores reales](#8-parámetros-y-errores-reales)
9. [Aplicación completa: termómetro digital](#9-aplicación-completa-termómetro-digital)
10. [Ejercicios](#-ejercicios)

---

## 1. Por qué necesitas convertir

```
   MUNDO REAL              INTERFAZ              MUNDO DIGITAL
   
   Temperatura ──→ [Sensor] ──→ [ADC] ──→ 0110 1011 ──→ [Microcontrolador]
   Presión                                                      │
   Posición                                                     │ procesa
   Velocidad                                                    ▼
                                                          [Algoritmo de control]
                                                                 │
   Motor      ←── [Driver] ←── [DAC] ←── 1001 0110 ←────────────┘
   Válvula
   Calefactor
```

**Todo sistema mecatrónico tiene esta forma.** El ADC lee los sensores, el
microcontrolador decide, el DAC (o PWM) acciona.

---

## 2. Muestreo y teorema de Nyquist

### Qué es muestrear

```
Señal analógica continua:
        ╱‾╲        ╱‾╲
      ╱     ╲    ╱     ╲
    ╱         ╲╱         ╲

Muestreada (se toman valores en instantes discretos):
      •   •       •   •
    •       •   •       •
  •           •           •
  │ │ │ │ │ │ │ │ │ │ │ │ │
  ←Ts→
  
  Ts = periodo de muestreo
  fs = 1/Ts = FRECUENCIA DE MUESTREO
```

### El teorema de Nyquist-Shannon

```
   fs  >  2 · f_max
   
   La frecuencia de muestreo debe ser MAYOR AL DOBLE de la frecuencia
   más alta presente en la señal.
   
   f_max se llama FRECUENCIA DE NYQUIST cuando fs = 2·f_max.
```

### Qué pasa si no lo cumples: ALIASING

```
Señal real de 900 Hz, muestreada a 1000 Hz (fs < 2·900 = 1800 Hz):

  Real (900 Hz):   ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲
  
  Muestras:        •      •      •      •
  
  Lo que reconstruyes: ‾‾‾╲___╱‾‾‾╲___╱     ← ¡una señal de 100 Hz!
  
  La señal de 900 Hz APARECIÓ como una de 100 Hz.  ✘
  Es imposible distinguirlas después. La información se perdió.
```

**Ejemplo cotidiano:** en las películas, las ruedas de los carros parecen girar hacia
atrás. La cámara muestrea a 24 cuadros/s y la rueda gira más rápido. Es aliasing.

### La solución: filtro anti-aliasing

```
   Señal ──→ [FILTRO PASA-BAJAS] ──→ [ADC] ──→ dato digital
                  ↑
             Elimina TODO lo que esté por encima de fs/2
             ANTES de muestrear.
             
   Es un filtro ANALÓGICO (RC o activo). Tiene que ir antes del ADC,
   porque después ya no hay forma de deshacer el aliasing.
```

### Ejemplo resuelto

```
Quieres digitalizar audio de voz (rango de 300 Hz a 3400 Hz).

(a) ¿Frecuencia mínima de muestreo?
    fs > 2 × 3400 = 6800 Hz
    En telefonía se usa fs = 8000 Hz (con margen)  ✔

(b) ¿Cuánto dura cada muestra?
    Ts = 1/8000 = 125 µs
    → el ADC debe convertir en menos de 125 µs
    
(c) ¿Qué filtro anti-aliasing?
    Pasa-bajas con corte en 3400 Hz (o hasta 4000 Hz = fs/2)
```

### Ejemplo aplicado a Mecatrónica

```
Un encoder en un motor gira a 3000 RPM y da 500 pulsos por vuelta.

Frecuencia de los pulsos:
   3000 RPM = 50 rev/s
   50 × 500 = 25 000 pulsos/s = 25 kHz
   
Para NO perder pulsos, el sistema digital debe muestrear a:
   fs > 2 × 25 kHz = 50 kHz
   
   (En la práctica, para contar pulsos se usa un contador por hardware
    en vez de muestreo, precisamente para no tener este problema.)
```

---

## 3. Cuantización y resolución

### Qué es cuantizar
Muestrear discretiza el **tiempo**. Cuantizar discretiza la **amplitud**: se asigna
cada valor analógico al nivel digital más cercano.

```
   5.00 V ┼── 111  (7)
   4.29 V ┼── 110  (6)
   3.57 V ┼── 101  (5)
   2.86 V ┼── 100  (4)
   2.14 V ┼── 011  (3)
   1.43 V ┼── 010  (2)
   0.71 V ┼── 001  (1)
   0.00 V ┼── 000  (0)
   
   Con 3 bits solo hay 8 niveles. Un valor de 3.2 V se convierte a "100"
   (2.86 V) o "101" (3.57 V), el más cercano. La diferencia es el
   ERROR DE CUANTIZACIÓN.
```

### Fórmulas fundamentales (memorízalas)

```
   Número de niveles  =  2ⁿ           (n = número de bits)

                        V_ref
   RESOLUCIÓN  =  ──────────────      (también llamada LSB o "paso")
                     2ⁿ − 1
                     
   (Algunos fabricantes usan V_ref / 2ⁿ. Verifica en la hoja de datos.
    La diferencia es despreciable para n grande.)

   Error máximo de cuantización = ± resolución / 2  =  ± ½ LSB
```

### Ejemplo resuelto

```
Un ADC de 10 bits con V_ref = 5 V.

(a) Número de niveles:
    2¹⁰ = 1024 niveles (de 0 a 1023)

(b) Resolución:
    5 V / (1024 − 1) = 5 / 1023 = 4.888 mV por paso
    
    (Aproximación común: 5/1024 = 4.883 mV)

(c) Si entran 2.5 V, ¿qué código sale?
    código = (2.5 / 5) × 1023 = 511.5  →  511 o 512
    Redondeando: 512 = 0b1000000000 = 0x200

(d) Error máximo:
    ± 4.888/2 = ± 2.44 mV
```

### Tabla de resoluciones típicas

| Bits | Niveles | Resolución con V_ref=5V | Uso típico |
|---|---|---|---|
| 8 | 256 | 19.6 mV | Control básico, sensores simples |
| 10 | 1024 | 4.89 mV | **Arduino, PIC, la mayoría de MCU** |
| 12 | 4096 | 1.22 mV | STM32, instrumentación |
| 16 | 65 536 | 76.3 µV | Balanzas, instrumentación de precisión |
| 24 | 16.7 M | 0.3 µV | Sismógrafos, celdas de carga |

### La relación señal a ruido (SNR)

```
   SNR ≈ 6.02 · n + 1.76    [dB]
   
   Cada bit adicional agrega ~6 dB de SNR.
   
   8 bits:  SNR = 6.02(8) + 1.76 = 49.9 dB
   16 bits: SNR = 6.02(16) + 1.76 = 98.1 dB   ← calidad de CD de audio
```

### Ejemplo aplicado — Elegir la resolución

```
Necesitas medir temperatura de 0 a 100 °C con precisión de 0.1 °C.

Paso 1 — Número de niveles necesarios:
    100 °C / 0.1 °C = 1000 niveles

Paso 2 — Bits necesarios:
    2ⁿ ≥ 1000
    2⁹ = 512   ✘ no alcanza
    2¹⁰ = 1024 ✔ alcanza
    
    → 10 bits mínimo

Paso 3 — Verificación de resolución real:
    Si el sensor entrega 0-5 V para 0-100 °C:
    resolución en temperatura = 100 / 1023 = 0.0978 °C  ✔ mejor que 0.1

Paso 4 — Consideración práctica: usa 12 bits para tener margen frente
    al ruido y a los errores del propio sensor.
```

---

## 4. Convertidor D/A: escalera R-2R

### El principio: suma ponderada

```
Un DAC de n bits produce:

   V_out  =  V_ref · ( b_{n-1}/2 + b_{n-2}/4 + ... + b_0/2ⁿ )
   
   o de forma equivalente:
   
                     valor_decimal
   V_out  =  V_ref · ──────────────
                          2ⁿ
```

### La red R-2R (la arquitectura estándar)

```
        b3        b2        b1        b0
        │         │         │         │
       [2R]      [2R]      [2R]      [2R]
        │         │         │         │
   ─────┼───[R]───┼───[R]───┼───[R]───┼────[2R]──── GND
        │                                 
      V_out
      
   Cada bit conecta su 2R a V_ref (si el bit es 1) o a GND (si es 0).
```

### Por qué funciona (el análisis clave)

```
La magia de R-2R: en cada nodo, la resistencia vista hacia la derecha
es SIEMPRE 2R.

   Empezando desde el extremo:  2R
   
   Nodo siguiente: 2R en paralelo con 2R = R
                   más R en serie = 2R          ← ¡otra vez 2R!
                   
   Se repite en cada nodo.
   
Consecuencia: cada bit contribuye EXACTAMENTE LA MITAD que el
              siguiente más significativo. Eso es la ponderación binaria. ✔
```

### Ventaja sobre el DAC de resistencias ponderadas

```
DAC de resistencias ponderadas (R, 2R, 4R, 8R, 16R...):
   Para 8 bits necesitas resistencias de R a 128R.
   Si R = 1 kΩ → necesitas 128 kΩ con la misma precisión relativa.
   ✘ Imposible de fabricar con precisión en un chip.

DAC R-2R:
   Solo DOS valores: R y 2R.
   ✔ Fácil de fabricar con alta precisión (lo que importa es la RELACIÓN
     entre resistencias, no su valor absoluto)
   → Por eso es el que se usa.
```

### Ejemplo resuelto

```
DAC R-2R de 4 bits con V_ref = 5 V.

(a) ¿Qué voltaje sale con la entrada 1010?
    valor decimal = 10
    V_out = 5 × (10/16) = 3.125 V     ✔

(b) ¿Cuál es la resolución?
    5 / 16 = 0.3125 V por paso
    (o 5/15 = 0.333 V si el fabricante usa 2ⁿ−1)

(c) ¿Cuál es el máximo?
    entrada 1111 = 15
    V_out = 5 × (15/16) = 4.6875 V
    
    Nota: NUNCA llega a V_ref exacto. El máximo es V_ref − 1 LSB.
```

### DAC con amplificador operacional (la implementación real)

```
                                  R_f
                            ┌────[███]────┐
                            │             │
        red R-2R            │   │╲        │
   ──────────────────┬──────┴───┤ ╲       │
                     │          │  ╲______┴──── V_out
                     │       ┌──┤  ╱
                    GND      │  │ ╱
                             │  │╱
                            GND
                            
   El amplificador operacional:
     ✔ Aísla la red R-2R de la carga (evita que la carga altere la escalera)
     ✔ Permite amplificar el rango de salida
     ✔ Da baja impedancia de salida
     
   (El opamp lo estudias a fondo en Electrónica Analógica, tu otra
    materia de este semestre. Aquí basta saber que es un "seguidor
    amplificado" que no carga a la escalera.)
```

**Chips DAC comerciales:** `DAC0808` (8 bits, paralelo), `MCP4725` (12 bits, I²C),
`TLC5615` (10 bits, SPI).

---

## 5. Convertidor D/A por PWM

### Idea central
En vez de generar el voltaje directamente, se genera una **onda cuadrada de ciclo de
trabajo variable** y se **filtra** para obtener su valor promedio. Es la forma más
barata de hacer un DAC y la que usa todo microcontrolador.

```
   Ciclo de trabajo = 25 %          Promedio = 0.25 × 5 V = 1.25 V
   ┌─┐   ┌─┐   ┌─┐
   │ │   │ │   │ │
   ┘ └───┘ └───┘ └───
   
   Ciclo de trabajo = 75 %          Promedio = 0.75 × 5 V = 3.75 V
   ┌───┐ ┌───┐ ┌───┐
   │   │ │   │ │   │
   ┘   └─┘   └─┘   └─
```

### La fórmula

```
   D (ciclo de trabajo) = t_alto / T  × 100 %
   
   V_promedio = D × V_alto
```

### El filtro pasa-bajas (indispensable)

```
   PWM ──[R]──┬──── V_out (analógico suave)
              │
             ═╪═ C
              │
             GND
             
   Frecuencia de corte:   f_c = 1 / (2π·R·C)
   
   REGLA DE DISEÑO:  f_c debe ser MUCHO menor que f_PWM
                     (típicamente f_PWM / 100)
                     
   Si f_c es muy alta → queda rizado (ripple) en la salida
   Si f_c es muy baja → la salida responde muy lento a los cambios
```

### Ejemplo resuelto

```
Un microcontrolador genera PWM a 1 kHz con 8 bits de resolución (0-255).
Quieres un DAC de 0 a 5 V.

(a) Diseña el filtro:
    f_c = f_PWM / 100 = 1000/100 = 10 Hz
    
    f_c = 1/(2πRC)  →  RC = 1/(2π × 10) = 0.0159 s
    
    Eligiendo C = 10 µF:
    R = 0.0159 / 10×10⁻⁶ = 1590 Ω  →  usa 1.6 kΩ o 1.5 kΩ  ✔

(b) ¿Qué voltaje sale con el valor 128?
    D = 128/255 = 50.2 %
    V_out = 0.502 × 5 = 2.51 V  ✔
    
(c) ¿Cuál es el tiempo de respuesta?
    5τ = 5 × RC = 5 × 0.0159 = 79.5 ms
    → tarda ~80 ms en estabilizarse ante un cambio.
      Aceptable para control de temperatura, lento para audio.
```

### PWM sin filtro: control de potencia

**Para cargas inerciales, el filtro no hace falta**: la propia carga promedia.

```
   MOTOR DC:      la inercia mecánica promedia → la velocidad es proporcional a D
   CALEFACTOR:    la inercia térmica promedia → la temperatura sigue a D
   LED:           el ojo humano promedia (>100 Hz) → el brillo es proporcional a D
   SERVOMOTOR:    interpreta el ANCHO del pulso, no el promedio
                  (1 ms = 0°, 1.5 ms = 90°, 2 ms = 180°, con T = 20 ms)
```

**Ventaja gigantesca del PWM para potencia:** el transistor está **totalmente
encendido o totalmente apagado**, nunca en la zona lineal.
```
   Transistor saturado:  V_CE ≈ 0.2 V  →  P = 0.2 × I     (poca pérdida)
   Transistor en corte:  I ≈ 0         →  P ≈ 0
   Transistor lineal:    V_CE = 2.5 V  →  P = 2.5 × I     (¡mucho calor!)
   
   → El PWM tiene eficiencia >90 %, el control lineal ~50 %.
```

---

## 6. Convertidor A/D: arquitecturas

### 6.1 Flash (paralelo) — el más rápido

```
   V_ref
     │
    [R]      ┌──╲
     ├───────┤   ├── comparador 7
    [R]      └──╱
     ├───────┤   ├── comparador 6         ┌──────────────┐
    [R]      └──╱                         │ CODIFICADOR  │
     ├───────┤   ├── comparador 5   ────→ │ DE PRIORIDAD │──→ salida digital
    [R]      └──╱                         │  (módulo 04) │
     ├─── ...                             └──────────────┘
    [R]
     │
    GND        ↑
               │
          V_entrada (a todos los comparadores)

   Para n bits se necesitan 2ⁿ − 1 comparadores.
```

| | Flash |
|---|---|
| Velocidad | **Extremadamente rápido** (una sola comparación, ~1 ns) |
| Comparadores | 2ⁿ−1 → **255 para 8 bits, 4095 para 12 bits** |
| Costo | Muy alto |
| Consumo | Alto |
| Uso | Osciloscopios, video, radio definida por software |

---

### 6.2 Aproximaciones sucesivas (SAR) — el más usado

**Es el que tiene tu Arduino, tu PIC y tu STM32.**

```
   ┌────────────┐
   │  Registro  │───→ [DAC] ───┐
   │    SAR     │              │  ┌──╲
   └─────▲──────┘              └──┤   ├── comparador
         │                        │  ╱
         │       V_entrada ───────┴─╱
         │                     │
         └─────────────────────┘
              realimentación
```

**Algoritmo (es una búsqueda binaria):**

```
1. Pon el MSB en 1, todos los demás en 0.
2. El DAC genera ese voltaje. Compara con la entrada.
3. Si V_DAC > V_entrada  →  ese bit era demasiado, ponlo en 0.
   Si V_DAC ≤ V_entrada  →  ese bit se queda en 1.
4. Repite con el siguiente bit.
5. Después de n pasos, tienes el resultado.
```

### Ejemplo resuelto — Conversión SAR de 4 bits

```
V_ref = 5 V, V_entrada = 3.3 V, ADC de 4 bits (resolución 5/16 = 0.3125 V)

Paso 1 — Prueba bit 3 (MSB):  código 1000
   V_DAC = 5 × 8/16 = 2.50 V
   ¿2.50 ≤ 3.3?  SÍ  →  el bit 3 se QUEDA en 1
   Código parcial: 1000
   
Paso 2 — Prueba bit 2:  código 1100
   V_DAC = 5 × 12/16 = 3.75 V
   ¿3.75 ≤ 3.3?  NO  →  el bit 2 se pone en 0
   Código parcial: 1000
   
Paso 3 — Prueba bit 1:  código 1010
   V_DAC = 5 × 10/16 = 3.125 V
   ¿3.125 ≤ 3.3?  SÍ  →  el bit 1 se QUEDA en 1
   Código parcial: 1010
   
Paso 4 — Prueba bit 0:  código 1011
   V_DAC = 5 × 11/16 = 3.4375 V
   ¿3.4375 ≤ 3.3?  NO  →  el bit 0 se pone en 0
   
RESULTADO: 1010 = 10  →  representa 10 × 0.3125 = 3.125 V
           Error: 3.3 − 3.125 = 0.175 V  (menor que 1 LSB) ✔
```

| | SAR |
|---|---|
| Velocidad | Media (n ciclos de reloj) |
| Comparadores | **1 solo** |
| Costo | Bajo |
| Resolución típica | 8 a 18 bits |
| Uso | **El estándar en microcontroladores y adquisición de datos** |

---

### 6.3 Rampa / doble rampa (integración) — el más preciso

```
Se carga un capacitor con corriente constante durante un tiempo fijo
proporcional a V_entrada, luego se descarga con una referencia y se
mide cuánto tarda.

   ✔ Extremadamente preciso y lineal
   ✔ RECHAZA EL RUIDO de 60 Hz (si el tiempo de integración es múltiplo
     de 1/60 s, el ruido de la línea se cancela por completo)
   ✘ Muy lento (milisegundos por conversión)
   
   → Es lo que tiene tu MULTÍMETRO. Por eso es preciso pero tarda en
     estabilizar la lectura.
```

---

### 6.4 Sigma-Delta (Σ-Δ)

```
Muestrea a una frecuencia MUCHÍSIMO mayor de la necesaria
(sobremuestreo) con solo 1 bit, y luego filtra digitalmente para
obtener alta resolución.

   ✔ Resolución altísima (16 a 32 bits)
   ✔ Barato de fabricar (poca electrónica analógica de precisión)
   ✘ Lento
   
   → Audio digital, celdas de carga (básculas), termopares
```

### Tabla comparativa de arquitecturas

| Arquitectura | Velocidad | Resolución | Costo | Aplicación |
|---|---|---|---|---|
| **Flash** | 1 Gsps+ | 6–8 bits | Muy alto | Video, osciloscopio |
| **SAR** | 100 ksps–10 Msps | 8–18 bits | Bajo | **Microcontroladores** |
| **Doble rampa** | 10–100 sps | 12–22 bits | Medio | Multímetros |
| **Sigma-Delta** | 1 ksps–1 Msps | 16–32 bits | Bajo | Audio, básculas |

---

## 7. Circuitos de acondicionamiento

> Entre el sensor y el ADC casi siempre hace falta electrónica intermedia.

### 7.1 Sample & Hold (muestreo y retención)

**Problema:** si la señal cambia mientras el ADC convierte (los n ciclos del SAR), el
resultado es incorrecto.

```
                ┌───┤├───┬──────→ al ADC
   V_in ────────┘  (SW)  │
                        ═╪═ C_hold
                         │
                        GND
                        
   Fase MUESTREO: el interruptor se cierra, el capacitor se carga a V_in
   Fase RETENCIÓN: se abre, el capacitor mantiene el valor mientras el
                   ADC hace su trabajo
```

**En los microcontroladores modernos el S&H está integrado en el ADC.** Pero hay que
respetar el **tiempo de adquisición**: el capacitor interno necesita tiempo para
cargarse. Si la fuente tiene alta impedancia (>10 kΩ), la lectura sale mal.

> **Esto explica un problema común de Arduino:** si conectas un divisor de voltaje con
> resistencias de 1 MΩ al pin analógico, las lecturas salen erráticas. Solución: usar
> resistencias menores a 10 kΩ, o poner un seguidor de voltaje (buffer con opamp).

### 7.2 Amplificador de instrumentación

Los sensores dan señales pequeñas (mV) y con ruido en modo común.

```
   Termopar:      ~40 µV/°C     → necesita ganancia de ~100
   Celda de carga: ~2 mV/V      → necesita ganancia de ~500
   
   El amplificador de instrumentación:
     ✔ Alta ganancia ajustable
     ✔ Alta impedancia de entrada (no carga al sensor)
     ✔ Rechaza el ruido de modo común (CMRR alto)
     
   Chips: INA126, AD620, INA333
```

### 7.3 Escalamiento al rango del ADC

```
Sensor da 0–100 mV, el ADC espera 0–5 V.

Ganancia necesaria = 5 V / 0.1 V = 50

Si no amplificas, con un ADC de 10 bits solo usarías:
   100 mV / 4.89 mV = 20 niveles de los 1024 disponibles  ✘
   → desperdicias 98 % de la resolución
   
Amplificando ×50, usas los 1024 niveles.  ✔
```

**Regla:** siempre acondiciona la señal para que ocupe **todo** el rango del ADC.

### 7.4 Protección de entrada

```
                    5V
                     │
                    ─┴─  diodo
                    ╱ ╲
   entrada ──[1kΩ]──┬──┴────→ al ADC
                    │
                   ─┴─  diodo
                   ╱ ╲
                    │
                   GND
                   
   Los diodos recortan la señal si sale del rango 0-5 V.
   La resistencia limita la corriente.
   
   Sin esto, un pico de voltaje del sensor destruye el ADC.
```

---

## 8. Parámetros y errores reales

### Los errores estáticos

```
1. ERROR DE OFFSET
   Toda la curva está desplazada verticalmente.
   Con entrada 0 V, la salida no es 0.
   → Se corrige restando una constante en software.

2. ERROR DE GANANCIA
   La pendiente de la curva no es la ideal.
   → Se corrige multiplicando por un factor en software.

3. NO LINEALIDAD DIFERENCIAL (DNL)
   Los pasos no son todos del mismo tamaño.
   Si DNL < −1 LSB, hay CÓDIGOS FALTANTES (algunos valores nunca salen).
   
4. NO LINEALIDAD INTEGRAL (INL)
   Desviación máxima de la curva real respecto a la línea recta ideal.
   → No se corrige fácil; es la calidad intrínseca del ADC.
```

```
   Salida
   digital        ideal ╱
      │               ╱ ╱ real
      │             ╱ ╱
      │           ╱ ╱
      │         ╱ ╱
      │       ╱ ╱      ← error de ganancia (pendiente distinta)
      │     ╱ ╱
      │   ╱ ╱
      │ ╱ ╱
      │╱↕  ← error de offset
      └──────────────── Entrada analógica
```

### Calibración en dos puntos (lo que harás en la práctica)

```
Mides dos puntos conocidos y ajustas:

   V_real = m · código + b
   
   Con dos mediciones (código₁, V₁) y (código₂, V₂):
   
        V₂ − V₁
   m = ──────────           b = V₁ − m · código₁
       cód₂ − cód₁
       
Ejemplo:
   Con 0.000 V mides el código 3
   Con 4.500 V mides el código 920
   
   m = (4.5 − 0)/(920 − 3) = 0.004907 V/código
   b = 0 − 0.004907 × 3 = −0.01472 V
   
   V_real = 0.004907 × código − 0.01472
```

### Parámetros de velocidad

```
   TIEMPO DE CONVERSIÓN:  cuánto tarda una conversión completa
   TASA DE MUESTREO (sps): conversiones por segundo
   TIEMPO DE ADQUISICIÓN:  cuánto tarda el S&H en cargarse
   
   Tiempo total por muestra = adquisición + conversión
```

---

## 9. Aplicación completa: termómetro digital

> **Este es el proyecto típico de fin de semestre.** Integra prácticamente todo el
> curso.

### Diagrama de bloques

```
  [LM35]──→[Filtro RC]──→[Amp]──→[ADC 10bit]──→[Lógica]──→[BCD]──→[7 seg]
  sensor    anti-alias   ganancia   SAR         binario a  decod.   display
                                                  BCD
```

### PASO 1 — El sensor

```
LM35: sensor de temperatura lineal
   Salida: 10 mV/°C
   Rango: 0 a 100 °C  →  0 a 1000 mV = 0 a 1 V
   Alimentación: 4 a 30 V
   
   ┌─────────┐
   │  LM35   │
   │ 1  2  3 │
   └─┬──┬──┬─┘
     │  │  └── GND
     │  └───── salida (10 mV/°C)
     └──────── VCC (5V)
```

### PASO 2 — Filtro anti-aliasing

```
La temperatura cambia muy lento (fracciones de Hz). Un filtro con
f_c = 10 Hz sobra y elimina el ruido de 60 Hz de la red eléctrica.

   f_c = 1/(2πRC) = 10 Hz
   Con C = 1 µF:  R = 1/(2π × 10 × 1×10⁻⁶) = 15.9 kΩ  →  usa 15 kΩ
```

### PASO 3 — Amplificación

```
Señal: 0 a 1 V.  ADC: 0 a 5 V.
Ganancia necesaria = 5

Sin amplificar, usarías solo 1/5 del rango:
   1 V / 4.89 mV = 204 niveles de 1024   ← desperdicias 80 % de resolución
   
Amplificando ×5:
   5 V / 4.89 mV = 1023 niveles          ✔ usas todo
   
   Resolución en temperatura: 100 °C / 1023 = 0.0978 °C  ✔
```

### PASO 4 — El ADC

```
ADC0804 (8 bits) o el ADC interno de un microcontrolador (10 bits).

Con el ADC0804 (8 bits):
   Resolución = 100 °C / 255 = 0.392 °C
   
Con un ADC de 10 bits:
   Resolución = 100 °C / 1023 = 0.098 °C   ✔ mejor
```

### PASO 5 — Conversión de binario a BCD

```
El ADC da un número binario (0-1023). El display necesita BCD.

Algoritmo "shift and add 3" (double dabble) — implementable en hardware:

   Repetir n veces:
     - Si algún dígito BCD ≥ 5, súmale 3
     - Desplaza todo a la izquierda un bit

También se puede hacer con una ROM (módulo 10) o en un microcontrolador
con divisiones sucesivas entre 10.
```

### PASO 6 — Display

```
   3 dígitos BCD ──→ 3× 7447 ──→ 3× display ánodo común
   
   O multiplexado (módulo 04): 1× 7447 + 74138 para habilitar + contador
   de barrido a >60 Hz por display.
```

### Cálculo del error total del sistema

```
Fuentes de error:
   LM35:            ± 0.5 °C  (precisión típica del sensor)
   Amplificador:    ± 0.1 °C  (error de ganancia, ±1 % de resistencias)
   ADC (10 bits):   ± 0.05 °C (½ LSB)
   
Error total (peor caso, suma directa): ± 0.65 °C
Error total (RSS, raíz de suma de cuadrados, más realista):
   √(0.5² + 0.1² + 0.05²) = √(0.25 + 0.01 + 0.0025) = ± 0.51 °C
   
CONCLUSIÓN: el sensor domina el error. No tiene sentido usar un ADC de
            16 bits con un LM35 de ±0.5 °C.   ← lección de ingeniería
```

---

## ⚠️ Errores típicos del módulo 12

1. **Muestrear por debajo de Nyquist.** Aliasing irreversible.
2. **Omitir el filtro anti-aliasing.** No se puede corregir después.
3. **No amplificar la señal al rango completo del ADC.** Desperdicias resolución.
4. **Conectar una fuente de alta impedancia al ADC.** El S&H no alcanza a cargarse.
5. **Confundir resolución con precisión.** Un ADC de 16 bits con un sensor malo sigue
   dando mediciones malas.
6. **Usar `V_ref/2ⁿ` cuando el fabricante usa `V_ref/(2ⁿ−1)`** (o al revés).
7. **Filtrar mal el PWM.** Queda rizado o responde demasiado lento.
8. **Olvidar la protección de entrada.** Un pico destruye el ADC.
9. **No calibrar.** Todos los ADC tienen offset y error de ganancia.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| ADC/DAC | Instrumentación, Control, Sistemas Embebidos, Robótica |
| Nyquist | Procesamiento Digital de Señales, Control Digital |
| PWM | Control de motores, drivers, fuentes conmutadas |
| Acondicionamiento | Instrumentación Virtual, sensores industriales |
| Calibración | Metrología (ya lo viste), cualquier medición real |
| SAR | Es el ADC de cualquier microcontrolador que uses |

---

## 📝 Ejercicios

**Nivel 1 — Muestreo**

1. Una señal tiene componentes hasta 15 kHz. ¿Cuál es la frecuencia mínima de
   muestreo? ¿Qué filtro anti-aliasing necesitas?
2. Una señal de 7 kHz se muestrea a 10 kHz. ¿A qué frecuencia aparecerá el alias?
3. Un CD de audio usa 44.1 kHz. ¿Cuál es la frecuencia máxima que puede reproducir?
   ¿Por qué se eligió ese valor?

**Nivel 2 — Cuantización**

4. Un ADC de 12 bits con V_ref = 3.3 V. Calcula: (a) niveles, (b) resolución,
   (c) código para 1.65 V, (d) error máximo.
5. ¿Cuántos bits necesitas para medir presión de 0 a 200 kPa con resolución de
   0.05 kPa?
6. Un ADC de 8 bits mide 0-10 V. Si el sensor solo entrega 0-2 V, ¿cuántos niveles
   estás usando realmente? ¿Cuánta resolución efectiva pierdes en bits?
7. Calcula el SNR teórico de un ADC de 12 bits y de uno de 14 bits.

**Nivel 3 — DAC**

8. Un DAC R-2R de 8 bits con V_ref = 5 V. Calcula V_out para las entradas:
   (a) 00000000 (b) 10000000 (c) 11111111 (d) 10101010
9. Demuestra que en una red R-2R la resistencia vista desde cualquier nodo hacia el
   extremo es siempre 2R.
10. Diseña un filtro para un PWM de 5 kHz que dé un DAC con menos de 1 % de rizado.
    Calcula R y C, y el tiempo de respuesta.
11. Un servomotor necesita pulsos de 1 a 2 ms cada 20 ms. Si generas el PWM con un
    contador de 16 bits y reloj de 1 MHz, ¿qué valores de comparación corresponden a
    0°, 90° y 180°?

**Nivel 4 — ADC**

12. Simula paso a paso una conversión SAR de 6 bits con V_ref = 5 V y V_in = 1.8 V.
    Muestra cada prueba de bit.
13. ¿Cuántos comparadores necesita un ADC flash de 10 bits? ¿Por qué no se fabrican
    ADC flash de 16 bits?
14. Un ADC SAR de 12 bits opera con un reloj de 1 MHz. ¿Cuánto tarda una conversión?
    ¿Cuál es su tasa máxima de muestreo?
15. Explica por qué un multímetro tarda ~0.5 s en estabilizar la lectura y por qué eso
    en realidad es una ventaja.

**Nivel 5 — Sistema completo**

16. Diseña el acondicionamiento para una celda de carga que entrega 2 mV/V con
    excitación de 5 V y capacidad de 50 kg, para leerla con un ADC de 5 V y 16 bits.
    Calcula la ganancia necesaria y la resolución resultante en gramos.
17. Diseña un sistema de adquisición de 4 canales analógicos usando un solo ADC y un
    multiplexor analógico (CD4051). ¿Cuál es la tasa efectiva por canal si el ADC
    convierte a 100 ksps?
18. Calcula el error total de un sistema de medición de temperatura con: termopar tipo
    K (±1.5 °C), amplificador (±0.3 %), ADC de 12 bits en rango 0-1200 °C. Determina
    cuál es el eslabón débil.
19. Diseña un voltímetro digital de 0-20 V con display de 3½ dígitos usando el ICL7107
    o un ADC + lógica digital. Incluye el divisor de entrada y la protección.

---

## ✅ Checklist del módulo 12

- [ ] Enunciar el teorema de Nyquist y explicar el aliasing con un ejemplo
- [ ] Explicar por qué el filtro anti-aliasing debe ir ANTES del ADC
- [ ] Calcular niveles, resolución y error de cuantización de cualquier ADC
- [ ] Determinar cuántos bits se necesitan para una precisión dada
- [ ] Explicar cómo funciona la red R-2R y por qué solo usa dos valores
- [ ] Calcular la salida de un DAC dado su código de entrada
- [ ] Diseñar un DAC por PWM con su filtro
- [ ] Explicar y simular el algoritmo SAR paso a paso
- [ ] Comparar las 4 arquitecturas de ADC y decir cuándo usar cada una
- [ ] Explicar por qué hay que amplificar la señal al rango completo del ADC
- [ ] Distinguir resolución de precisión
- [ ] Calibrar un ADC con dos puntos
- [ ] Calcular el error total de una cadena de medición

**Siguiente:** [`13-practicas-laboratorio.md`](13-practicas-laboratorio.md)
