# Unidad 9 · Puente hacia potencia fluida (hidráulica y neumática)

[⬅ Índice](./README.md) · [⬅ U8 Medición](./08-medicion-e-instrumentacion.md) · [Siguiente: Formulario ➡](./10-formulario.md)

> **Esta unidad no siempre viene en el temario oficial**, pero es el puente
> natural entre *Análisis de Fluidos* (5° sem) y *Sistemas hidráulicos y
> neumáticos* (6° sem). Léela al final del curso: te va a hacer ver para qué
> sirvió todo lo anterior, y llegarás con ventaja al siguiente semestre.

---

## Contenido

1. [Análisis de fluidos vs potencia fluida](#1-análisis-de-fluidos-vs-potencia-fluida)
2. [El circuito hidráulico básico](#2-el-circuito-hidráulico-básico)
3. [Cilindros (actuadores lineales)](#3-cilindros-actuadores-lineales)
4. [Motores hidráulicos (actuadores rotatorios)](#4-motores-hidráulicos)
5. [Válvulas](#5-válvulas)
6. [El fluido hidráulico](#6-el-fluido-hidráulico)
7. [Neumática](#7-neumática)
8. [Comparación hidráulica / neumática / eléctrica](#8-comparación-hidráulica--neumática--eléctrica)
9. [Simbología ISO 1219](#9-simbología-iso-1219-lo-mínimo)
10. [Qué llevarte al siguiente semestre](#10-qué-llevarte-al-siguiente-semestre)

---

## 1. Análisis de fluidos vs potencia fluida

| | **Análisis de fluidos** (este curso) | **Potencia fluida** (6° sem) |
|---|---|---|
| Objetivo | Transportar fluido, entender el flujo | **Transmitir POTENCIA y CONTROL** |
| Variable dominante | Caudal, carga en metros | **Presión** (bar, psi) |
| Presiones típicas | 1 – 10 bar | **100 – 350 bar** (hidráulica) |
| Fluido | Agua, aire | Aceite mineral, aire comprimido |
| Ecuación central | Bernoulli / energía | `F = P·A` y `Q = A·v` |
| Máquina típica | Bomba centrífuga | Bomba de desplazamiento positivo |
| Se preocupa por | Pérdidas, cavitación, `NPSH` | Fuerza, velocidad, posición, secuencia |

> ⭐ **El cambio mental clave:** en este curso la presión es una **consecuencia**
> del flujo. En potencia fluida, la presión es una **consecuencia de la carga
> (resistencia)**: la bomba entrega caudal, y la presión sube hasta lo que haga
> falta para vencer la carga.
>
> **"El caudal determina la VELOCIDAD; la carga determina la PRESIÓN."**
> Grábate esa frase; es el mantra de la hidráulica.

---

## 2. El circuito hidráulico básico

```
                                      ┌──────────────┐
                                      │   CILINDRO   │
                                 ┌───►│▓▓▓▓▓▓│═══════│═══► carga
                                 │    └──────────────┘
                                 │
                          ┌──────┴──────┐
                          │   VÁLVULA   │  ← direccional 4/3
                          │ DIRECCIONAL │
                          └──┬───────┬──┘
                             │       │
              ┌──────────────┘       └────────────┐
              │                                    │
        ┌─────┴─────┐  ┌────────┐                 │
        │  BOMBA    │  │VÁLVULA │  ← alivio       │
        │ (desplaz. ├──┤DE      │                 │
        │ positivo) │  │ALIVIO  │                 │
        └─────┬─────┘  └───┬────┘                 │
              │            │                       │
        ┌─────┴────────────┴───────────────────────┴──┐
        │  ░░░░░░░░  TANQUE (reservorio) ░░░░░░░░░░░  │
        │  + filtro + intercambiador de calor          │
        └───────────────────────────────────────────────┘
              ▲
              │
         MOTOR ELÉCTRICO
```

**Los 5 elementos de todo circuito:**

| # | Elemento | Función | Analogía eléctrica |
|---|---|---|---|
| 1 | **Motor eléctrico** | Aporta energía mecánica | Fuente de energía |
| 2 | **Bomba** | Convierte par en caudal | Fuente de corriente |
| 3 | **Válvulas** | Controlan dirección, presión y caudal | Interruptores, resistencias, reguladores |
| 4 | **Actuadores** (cilindro/motor) | Convierten energía fluida en trabajo | Carga (motor, foco) |
| 5 | **Tanque, filtro, mangueras** | Acondicionamiento y conducción | Cables, tierra |

> ⚠️ **La válvula de alivio no es opcional.** Como la bomba es de desplazamiento
> positivo, si todas las salidas se cierran la presión sube sin límite hasta
> reventar algo. La válvula de alivio fija la **presión máxima del sistema**.

---

## 3. Cilindros (actuadores lineales)

### 3.1 Las dos ecuaciones fundamentales

```
     ┌──────────────────────────────────────────┐
     │   FUERZA:     F = P · A                  │
     │   VELOCIDAD:  v = Q / A                  │
     └──────────────────────────────────────────┘
```

**De aquí sale todo.** Y nota que multiplicándolas:
```
F · v = P · Q     →     Potencia mecánica = Potencia hidráulica    ✅
```

### 3.2 Cilindro de doble efecto — las dos áreas

```
        VÁSTAGO (diámetro d)
             ║
   ┌─────────╫──────────────┐
   │         ║              │
   │  ┌──────╫──┐           │
   │  │      ║  │           │  ← PISTÓN (diámetro D)
   │  └──────╫──┘           │
   │         ║              │
   └─────────╫──────────────┘
      ▲            ▲
   Cámara      Cámara
   ANULAR      COMPLETA
   (retracción) (extensión)
```

```
Área completa (empuje/extensión):     A_p = π D²/4
Área anular (tracción/retracción):    A_a = π(D² − d²)/4
Relación de áreas:                    φ = A_p/A_a       (típico 1.4 a 2)
```

**Consecuencias:**

| | Extensión (empuje) | Retracción (jala) |
|---|---|---|
| Área activa | `A_p` (completa) | `A_a` (anular, menor) |
| Fuerza a igual presión | **Mayor** | Menor (`F/φ`) |
| Velocidad a igual caudal | Menor | **Mayor** (`v·φ`) |

> ⭐ **Un cilindro empuja más fuerte de lo que jala, y se retrae más rápido de lo
> que se extiende.** Es geometría pura, y hay que tenerlo en cuenta al diseñar
> cualquier secuencia.

### 3.3 Ejemplo resuelto

> Cilindro de `D = 63 mm`, vástago `d = 36 mm`, presión de trabajo 160 bar,
> caudal de la bomba 20 L/min. Calcula fuerzas y velocidades.

```
ÁREAS
  A_p = π(0.063)²/4 = 3.117×10⁻³ m² = 31.17 cm²
  A_a = π(0.063² − 0.036²)/4 = π(0.003969 − 0.001296)/4 = 2.099×10⁻³ m² = 20.99 cm²
  φ = 31.17/20.99 = 1.485

FUERZAS (P = 160 bar = 16×10⁶ Pa)
  F_extensión  = 16×10⁶ × 3.117×10⁻³ = 49 872 N = 49.9 kN  (≈ 5.1 toneladas)
  F_retracción = 16×10⁶ × 2.099×10⁻³ = 33 584 N = 33.6 kN  (≈ 3.4 toneladas)

VELOCIDADES (Q = 20 L/min = 3.333×10⁻⁴ m³/s)
  v_extensión  = 3.333×10⁻⁴/3.117×10⁻³ = 0.1069 m/s = 10.7 cm/s
  v_retracción = 3.333×10⁻⁴/2.099×10⁻³ = 0.1588 m/s = 15.9 cm/s

VERIFICACIÓN DE POTENCIA
  Extensión:  49872 × 0.1069 = 5331 W
  Hidráulica: 16×10⁶ × 3.333×10⁻⁴ = 5333 W    ✅ coinciden
```

**Caudal de retorno en extensión:**
```
Q_retorno = v × A_a = 0.1069 × 2.099×10⁻³ = 2.244×10⁻⁴ m³/s = 13.5 L/min
```
Menor que el de entrada. **En retracción pasa al revés**: entran 20 L/min por la
cámara anular y salen `20 × 1.485 = 29.7 L/min` por la completa. **Hay que
dimensionar la línea de retorno y la válvula para ese caudal mayor**, error muy
común.

### 3.4 Circuito regenerativo

Si conectas ambas cámaras a presión simultáneamente, la fuerza neta es
`P·(A_p − A_a) = P·A_vástago` (pequeña) pero la velocidad es
`Q/(A_p − A_a)` (¡muy alta!). Se usa para avance rápido en vacío.

### 3.5 Pandeo del vástago

> 🔗 **Mecánica de materiales (4° sem):** el vástago es una **columna a
> compresión** y puede pandearse. Fórmula de Euler:
>
> ```
> P_crítica = π² E I/(K L)²        con I = πd⁴/64 para sección circular
> ```
>
> `K` depende del tipo de montaje (1.0 empotrado-articulado, 2.0 empotrado-libre).
> Los catálogos de cilindros incluyen tablas de carrera máxima vs diámetro de
> vástago **por esta razón**.

---

## 4. Motores hidráulicos

Son bombas funcionando al revés.

```
     Velocidad:  N = Q η_vol / V_desp             [rev/s]
     Par:        T = ΔP V_desp η_mec/(2π)         [N·m]
     Potencia:   Ẇ = 2π N T = ΔP Q η_total
```

**`V_desp`** = desplazamiento [m³/rev o cm³/rev] — el dato de placa.

**Ejemplo:** motor de `V_desp = 80 cm³/rev`, `ΔP = 180 bar`, `Q = 40 L/min`,
`η_vol = 0.95`, `η_mec = 0.92`:
```
N = (40/60000 m³/s × 0.95)/(80×10⁻⁶) = (6.333×10⁻⁴ × 0.95)/(8×10⁻⁵) = 7.52 rev/s = 451 rpm
T = (18×10⁶ × 80×10⁻⁶ × 0.92)/(2π) = (1440 × 0.92)/6.2832 = 210.9 N·m
Ẇ = 2π(7.52)(210.9) = 9964 W ≈ 10 kW
```

> ⭐ **Compara con un motor eléctrico:** para 210 N·m a 450 rpm necesitarías un
> motor eléctrico enorme y pesado. Un motor hidráulico de ese par cabe en tu mano.
> **La densidad de potencia de la hidráulica es ~10 veces la de los motores
> eléctricos.** Por eso las excavadoras son hidráulicas.

---

## 5. Válvulas

### 5.1 Las tres familias

| Familia | Qué controla | Ejemplos |
|---|---|---|
| **Direccionales** | Hacia dónde va el fluido | 2/2, 3/2, 4/2, 4/3 (vías/posiciones) |
| **De presión** | Cuánta presión hay | Alivio, reductora, secuencia, contrabalance |
| **De caudal** | Qué tan rápido | Estranguladora, reguladora con compensación |

**Nomenclatura direccional `n/m`:** `n` = número de **vías** (conexiones),
`m` = número de **posiciones**.

```
   4/3 = 4 vías (P, T, A, B), 3 posiciones (extender, neutro, retraer)

        A   B                A   B                A   B
        │   │                │   │                │   │
      ┌─┴───┴─┬───────┬──────┴───┴──┐          ╱╲   ╱╲
      │ ╲   ╱ │       │  ╱     ╲    │         │      │
      │  ╳    │  ═══  │ ╱       ╲   │
      └─┬───┬─┴───────┴──┬───┬──────┘
        P   T            P   T
     EXTENDER          NEUTRO         RETRAER
```

### 5.2 Caída de presión en válvulas

> 🔗 **Aquí se usa directamente la Unidad 5.** Una válvula es un accesorio con su
> `K_L`, o mejor, con su coeficiente de flujo:

```
     Q = C_v √(ΔP/SG)        [gpm, psi]
     Q = K_v √(ΔP/SG)        [m³/h, bar]

     ΔP = SG (Q/K_v)²
```

**Ejemplo:** una válvula con `K_v = 12 m³/h/√bar` pasando 20 L/min (1.2 m³/h) de
aceite (`SG = 0.87`):
```
ΔP = 0.87 (1.2/12)² = 0.87 × 0.01 = 0.0087 bar
```
Despreciable. Pero a 200 L/min (12 m³/h):
```
ΔP = 0.87 (12/12)² = 0.87 bar
```
Ya cuenta. **Y toda esa `ΔP` se convierte en CALOR.**

### 5.3 Calor generado

```
     Q̇_calor [W] = ΔP [Pa] × Q [m³/s]
```

**Ejemplo:** una válvula de alivio que descarga 30 L/min a 200 bar:
```
Q̇ = 20×10⁶ × 5×10⁻⁴ = 10 000 W = 10 kW de CALOR
```

> ⚠️ **10 kW de calor** en el tanque de aceite. Esto explica por qué los sistemas
> hidráulicos necesitan intercambiadores de calor y por qué se prefieren bombas de
> desplazamiento variable (que solo entregan el caudal necesario) sobre el control
> por estrangulamiento.

---

## 6. El fluido hidráulico

### 6.1 Funciones

1. **Transmitir potencia** (la principal)
2. **Lubricar** las partes móviles
3. **Disipar calor**
4. **Sellar** holguras
5. **Transportar contaminantes** al filtro

### 6.2 Propiedades — todo lo de la Unidad 1

| Propiedad | Por qué importa |
|---|---|
| **Viscosidad `ν`** | Muy alta → pérdidas y cavitación en succión. Muy baja → fugas internas y desgaste. **Óptimo: 20–40 cSt a temperatura de trabajo** |
| **Índice de viscosidad (IV)** | Qué tan poco cambia `ν` con la temperatura. IV alto = mejor. Aceites multigrado tienen IV > 150 |
| **Módulo volumétrico `E_v`** | ~1.5 GPa. Determina la **rigidez** del sistema y la frecuencia natural |
| **Punto de inflamación** | Seguridad contra incendio |
| **Demulsibilidad** | Capacidad de separar el agua |
| **Compatibilidad con sellos** | Los ésteres atacan al NBR; los minerales, al EPDM |

### 6.3 Grados ISO VG

```
ISO VG 32 → 32 cSt a 40 °C
ISO VG 46 → 46 cSt a 40 °C          ← el más común en México
ISO VG 68 → 68 cSt a 40 °C          ← clima cálido / alta carga
```

### 6.4 Rigidez hidráulica (¡conecta con Control!)

Un cilindro con aceite atrapado se comporta como un **resorte**:

```
     k = E_v A²/V          [N/m]

     ω_n = √(k/m)          frecuencia natural del actuador
```

> 🔗 **Esto es CRÍTICO para el control de posición.** La frecuencia natural
> hidráulica limita el ancho de banda de tu controlador: no puedes hacer un lazo
> más rápido que `ω_n/3`, o el sistema oscilará. Es la razón física de por qué un
> servohidráulico grande no puede ser tan rápido como uno chico.
>
> **Consecuencia práctica:** menos volumen de aceite atrapado (mangueras cortas,
> cilindro cerca de la válvula) = sistema más rígido = mejor control.

---

## 7. Neumática

### 7.1 Diferencias fundamentales

| | Hidráulica | Neumática |
|---|---|---|
| Fluido | Aceite (incompresible) | Aire (**compresible**) |
| Presión típica | 100 – 350 bar | **6 – 10 bar** |
| `E_v` | 1.5 GPa | ~ `P` (0.6 MPa) → **2500 veces menor** |
| Rigidez | Alta → posicionamiento preciso | Baja → "esponjoso" |
| Velocidad | Moderada | **Muy alta** |
| Fuerza por tamaño | Muy alta | Baja |
| Retorno del fluido | Necesita línea de retorno | **Se descarga a la atmósfera** ✅ |
| Fugas | Contaminan | Inocuas (solo ruido y costo) |
| Costo de energía | Menor | **Mayor** (comprimir aire es ineficiente: ~10–15 %) |
| Limpieza | Sucio | **Limpio** → alimentos, farmacéutica, electrónica |

### 7.2 Cálculos neumáticos

**Fuerza de un cilindro neumático:**
```
F_teórica = P × A
F_real = F_teórica × η          η ≈ 0.85 – 0.95 (fricción de sellos)
```

**Consumo de aire — hay que usar el gas ideal:**

```
     Volumen NORMAL consumido por ciclo:

     V_N = (A_p + A_a) × carrera × (P_abs/P_atm)

     Caudal:  Q_N = V_N × ciclos/min          [Nl/min]
```

> ⚠️ **"Nl" = litros NORMALES** (a 1 atm y 0 °C o 20 °C, según norma). Los
> compresores se especifican en Nl/min o Nm³/h, **no** en litros a presión. **Es
> el error de dimensionamiento más común en neumática.**

**Ejemplo:** cilindro `D = 40 mm`, `d = 16 mm`, carrera 200 mm, 6 bar
manométricos, 20 ciclos/min.
```
A_p = π(0.04)²/4 = 1.2566×10⁻³ m² = 12.57 cm²
A_a = π(0.04² − 0.016²)/4 = π(0.0016 − 0.000256)/4 = 1.0556×10⁻³ m² = 10.56 cm²

Volumen geométrico por ciclo = (12.57 + 10.56) cm² × 20 cm = 462.6 cm³ = 0.4626 L

Relación de compresión = P_abs/P_atm = (6 + 1.013)/1.013 = 6.92

V_N por ciclo = 0.4626 × 6.92 = 3.20 Nl
Q_N = 3.20 × 20 = 64 Nl/min
```

**Fuerza disponible:**
```
F = 6×10⁵ × 1.2566×10⁻³ × 0.9 = 679 N ≈ 69 kgf
```
Compara con el cilindro hidráulico de 63 mm: **49 900 N**. La hidráulica da
**73 veces más fuerza** con solo 1.6 veces el diámetro.

### 7.3 Tratamiento del aire — la unidad FRL

```
   Compresor → Tanque → Secador → [ FILTRO → REGULADOR → LUBRICADOR ] → Actuadores
                                        (unidad de mantenimiento FRL)
```

- **Filtro:** quita partículas y condensado (el aire comprimido siempre trae agua)
- **Regulador:** fija la presión de trabajo (y con ella la fuerza)
- **Lubricador:** añade una neblina de aceite (opcional; muchos sistemas modernos
  son *non-lube*)

> ⭐ **El agua es el enemigo #1 de la neumática.** Comprimir aire de 1 a 7 bar
> condensa la mayor parte de su humedad. Sin secador y purgas, esa agua oxida
> tuberías, arrastra el lubricante y congela válvulas en invierno.

### 7.4 Velocidad de un cilindro neumático

**No** se calcula con `v = Q/A` como en hidráulica, porque el aire se expande. La
velocidad depende del **estrangulamiento de escape** y de la carga. Se controla
con **válvulas reguladoras de caudal unidireccionales** en el escape (nunca en la
entrada — con estrangulamiento en la entrada el movimiento es a saltos).

---

## 8. Comparación hidráulica / neumática / eléctrica

| Criterio | Hidráulica | Neumática | Eléctrica (servo) |
|---|---|---|---|
| Fuerza / tamaño | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| Velocidad | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Precisión de posición | ⭐⭐⭐⭐ | ⭐ | ⭐⭐⭐⭐⭐ |
| Rigidez | ⭐⭐⭐⭐⭐ | ⭐ | ⭐⭐⭐⭐ |
| Costo inicial | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| Costo energético | ⭐⭐⭐ | ⭐ | ⭐⭐⭐⭐⭐ |
| Limpieza | ⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Mantener carga sin energía | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐ (necesita freno) |
| Seguridad (chispa) | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Facilidad de control | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |

**Regla de selección práctica:**
- **Mucha fuerza, carga sostenida** → hidráulica (prensas, excavadoras, elevadores)
- **Movimiento rápido punto a punto, dos posiciones, ambiente limpio** → neumática
  (líneas de empaque, pick and place simple)
- **Precisión, perfiles de movimiento complejos, eficiencia** → servo eléctrico
  (robots, máquinas CNC, impresoras 3D)

> ⭐ **Como mecatrónico, tu valor está en saber cuál elegir y en integrar las
> tres.** Muchas máquinas modernas combinan: servo eléctrico para el
> posicionamiento y neumática para las pinzas.

---

## 9. Simbología ISO 1219 (lo mínimo)

```
BOMBAS Y MOTORES                    CILINDROS
  ○ con triángulo saliente = bomba    ┌──┬───┐
  ○ con triángulo entrante = motor    │  │   ├──  simple efecto
  flecha diagonal = desplazamiento    └──┴───┘
  variable                            ┌──┬───┐
                                      │  │   ├══  doble efecto
LÍNEAS                                └──┴───┘
  ───── línea de trabajo (presión)    ┌──┬───┐
  ┄┄┄┄┄ línea de pilotaje/drenaje     ═══│   ├══  doble vástago
                                      └──┴───┘
VÁLVULAS
  Cada CUADRO = una POSICIÓN          ACONDICIONAMIENTO
  Las flechas dentro = trayectorias     ◇ con línea punteada = filtro
  T = vía bloqueada                     ◇ con flecha = regulador de presión
  Accionamientos a los lados:           ◇ = lubricador
    ▭ botón   ⌇ resorte                 ▽ = tanque
    ⊡ solenoide  ▷ piloto neumático     ⊙ = manómetro
```

**Regla de lectura:** imagina que el cuadro se **desliza** hasta alinearse con las
líneas fijas. La posición que quede conectada es la activa.

---

## 10. Qué llevarte al siguiente semestre

### 10.1 Lo de este curso que vas a usar tal cual

| De *Análisis de Fluidos* | Se usa en potencia fluida para… |
|---|---|
| Viscosidad y su variación con `T` | Elegir el grado ISO VG del aceite |
| Módulo volumétrico `E_v` | Calcular la rigidez del actuador y `ω_n` |
| Presión de vapor y cavitación | Diseñar la succión de la bomba (¡la falla #1!) |
| Reynolds y régimen | Verificar que la succión sea laminar-tranquila |
| Darcy–Weisbach y `K_L` | Calcular la `ΔP` de mangueras y accesorios |
| Diámetro y velocidades recomendadas | Dimensionar mangueras (succión, presión, retorno) |
| Bombas de desplazamiento positivo | Es **la** bomba de la hidráulica |
| Ecuación de continuidad `Q = Av` | Velocidad del cilindro y caudal de retorno |
| Gas ideal `P = ρRT` | Todo el consumo neumático |
| Coeficiente `C_v`/`K_v` | Selección de válvulas |
| `Q̇ = ΔP·Q` | Calor generado, dimensionar el enfriador |

### 10.2 Las tres ecuaciones que resumen la potencia fluida

```
     ┌──────────────────────────────────────────────────────┐
     │                                                       │
     │   F = P · A          la CARGA determina la PRESIÓN    │
     │                                                       │
     │   v = Q / A          el CAUDAL determina la VELOCIDAD │
     │                                                       │
     │   Ẇ = P · Q          potencia hidráulica = F · v      │
     │                                                       │
     └──────────────────────────────────────────────────────┘
```

### 10.3 Ideas de proyecto puente

| Proyecto | Qué integra |
|---|---|
| **Banco didáctico neumático** con 3 cilindros, válvulas 5/2 con solenoide y secuencia programada en PLC/Arduino | Fluidos + Electrónica digital + Programación |
| **Prensa hidráulica pequeña** instrumentada (celda de carga + manómetro digital) | Fluidos + Mecánica de materiales + Electrónica |
| **Brazo robótico hidráulico** con jeringas (versión didáctica, baja presión) | Fluidos + Mecanismos + Control |
| **Control PID de posición** de un cilindro neumático con servoválvula proporcional | Fluidos + Control + Electrónica |
| **Cálculo y simulación** de un circuito hidráulico en FluidSIM o Automation Studio | Fluidos + Diseño asistido |

---

[⬅ Índice](./README.md) · [Siguiente: Formulario completo ➡](./10-formulario.md)
