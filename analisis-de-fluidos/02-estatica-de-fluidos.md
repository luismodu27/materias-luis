# Unidad 2 · Estática de fluidos (Hidrostática)

[⬅ Índice](./README.md) · [⬅ U1 Propiedades](./01-propiedades-de-los-fluidos.md) · [Siguiente: U3 Ecuaciones fundamentales ➡](./03-cinematica-y-ecuaciones-fundamentales.md)

> **Objetivo:** calcular presiones y fuerzas cuando el fluido **no se mueve**
> (o se mueve como cuerpo rígido, sin deformarse). Es la unidad más "de
> Estática" del curso: si dominaste centroides y momentos de inercia, aquí la
> sacas fácil.

---

## Contenido

1. [La ecuación fundamental de la hidrostática](#1-la-ecuación-fundamental-de-la-hidrostática)
2. [Principio de Pascal y prensa hidráulica](#2-principio-de-pascal-y-prensa-hidráulica)
3. [Manometría](#3-manometría--cómo-leer-cualquier-manómetro)
4. [Presión atmosférica y barómetro](#4-presión-atmosférica-barómetro-y-atmósfera-estándar)
5. [Fuerza sobre superficies planas sumergidas](#5-fuerza-hidrostática-sobre-superficies-planas)
6. [Fuerza sobre superficies curvas](#6-fuerza-hidrostática-sobre-superficies-curvas)
7. [Flotación y principio de Arquímedes](#7-flotación--principio-de-arquímedes)
8. [Estabilidad de cuerpos flotantes](#8-estabilidad-de-cuerpos-flotantes)
9. [Fluidos en movimiento de cuerpo rígido](#9-fluidos-en-movimiento-de-cuerpo-rígido)
10. [Resumen y checklist](#10-resumen-de-la-unidad)

---

## 1. La ecuación fundamental de la hidrostática

### 1.1 Deducción (Estática pura)

Toma un cubito de fluido en reposo, de lados `dx`, `dy`, `dz`.

```
                    ▲ z
                    │
              ┌─────┴─────┐  ← Cara superior: presión (P + dP), fuerza hacia ABAJO
              │           │
         dz   │    dW     │  ← Peso: dW = ρ g (dx dy dz), hacia ABAJO
              │     ↓     │
              └───────────┘  ← Cara inferior: presión P, fuerza hacia ARRIBA
                   dx·dy
```

Suma de fuerzas verticales = 0 (está en reposo):

```
P·(dx dy)  −  (P + dP)·(dx dy)  −  ρ g (dx dy dz)  =  0
     ↑ empuje abajo    ↑ empuje arriba      ↑ peso

−dP·(dx dy) − ρ g (dx dy dz) = 0

                dP/dz = −ρ g
```

En las direcciones horizontales no hay peso, así que `∂P/∂x = ∂P/∂y = 0`.

```
     ┌──────────────────────────────────────────────────────────┐
     │   dP/dz = −ρg          (z positivo hacia ARRIBA)         │
     │   ∂P/∂x = ∂P/∂y = 0                                      │
     └──────────────────────────────────────────────────────────┘
```

### 1.2 Las tres consecuencias que usarás siempre

**(1) La presión solo depende de la profundidad, no de la forma del recipiente.**

```
     ═══════╤═══════════╤════════════╤═══════════  ← misma superficie libre
       ╱    │     ┌─────┤            │
      ╱     │     │     │     ╱╲     │
     ╱      │     │     │    ╱  ╲    │
    ╱       │     │     │   │    │   │
   └────────┴─────┴─────┴───┴────┴───┘
     A         B      C        D

   P_A = P_B = P_C = P_D  ← ¡todas iguales, a la misma profundidad!
```

Esto es la **"paradoja hidrostática"**: cuatro recipientes con cantidades de
agua muy distintas ejercen la misma presión en el fondo.

**(2) Integrando para `ρ` constante:**

```
     ┌────────────────────────────────────┐
     │   P = P₀ + ρ g h  =  P₀ + γ h      │      h = profundidad HACIA ABAJO
     └────────────────────────────────────┘
```

**(3) Superficies de igual presión son horizontales** — siempre que sea el
**mismo fluido continuo y en reposo**.

> ⚠️ **TRAMPA:** "el mismo fluido continuo". Si entre dos puntos hay una capa de
> otro fluido, o el fluido está interrumpido por una burbuja de aire, la regla
> **no** aplica directamente. Hay que ir capa por capa.

### 1.3 Carga de presión (presión expresada en metros)

Despejando `h`:

```
     h = P / (ρ g) = P / γ          [m]        ← "carga de presión" o "altura piezométrica"
```

Esto convierte una presión en **una altura de columna de ese fluido**. Es como
habla toda la industria de bombeo: "esta bomba da 40 metros de carga".

**Ejemplo:** 200 kPa manométricos.
```
En agua:      h = 200000/9790  = 20.4 m de columna de agua
En mercurio:  h = 200000/133000 = 1.50 m de columna de mercurio
En gasolina:  h = 200000/6670  = 30.0 m de columna de gasolina
```
La misma presión, distinta altura. **Siempre di de qué fluido es la columna.**

### 1.4 Presión en gases

Para un gas, `ρ` es tan pequeña que en distancias normales `ρgh ≈ 0`.

*Ejemplo:* 10 m de aire → `ΔP = 1.204 × 9.81 × 10 = 118 Pa = 0.118 kPa`.
Comparado con 101 kPa atmosféricos, es 0.1 %.

> ⭐ **Regla:** en manometría, **la presión en una columna de gas se considera
> constante** (a menos que la altura sea de cientos de metros).

---

## 2. Principio de Pascal y prensa hidráulica

> **Principio de Pascal:** un cambio de presión aplicado a un fluido confinado
> se transmite **íntegramente** a todos los puntos del fluido y a las paredes
> del recipiente.

### 2.1 La prensa / gato hidráulico

```
      F₁ ↓                                    F₂ ↓↓↓↓↓
      ┌──┐                              ┌──────────────┐
      │  │ A₁ (pequeña)                 │      A₂      │ (grande)
      ├──┤                              ├──────────────┤
      │▓▓│                              │▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
      │▓▓└──────────────────────────────┘▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
      │▓▓▓▓▓▓▓▓▓▓▓ aceite a presión P ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
      └───────────────────────────────────────────────────┘
```

Si ambos pistones están a la misma altura, `P₁ = P₂`:

```
     F₁/A₁ = F₂/A₂        →        F₂ = F₁ · (A₂/A₁) = F₁ · (D₂/D₁)²
```

**Ventaja mecánica** = `A₂/A₁`. Con `D₂/D₁ = 10` obtienes **100×** de fuerza.

### 2.2 Lo que NO se multiplica: el trabajo

El volumen desplazado es el mismo (líquido incompresible):

```
A₁ d₁ = A₂ d₂        →        d₂ = d₁ (A₁/A₂)
```

Verifica la energía:
```
W₁ = F₁ d₁          W₂ = F₂ d₂ = [F₁(A₂/A₁)] · [d₁(A₁/A₂)] = F₁ d₁ = W₁  ✅
```

**Ganas fuerza, pierdes desplazamiento.** El trabajo se conserva — es una
palanca hecha con líquido.

> 🔗 **Mecatrónica:** esto es la base de gatos hidráulicos, frenos de auto
> (pedal pequeño → caliper grande), prensas industriales, excavadoras y del
> circuito hidráulico de cualquier robot pesado. Lo verás formalizado en
> *Sistemas hidráulicos y neumáticos* (6° sem).

### 2.3 Si los pistones NO están a la misma altura

Hay que corregir por la diferencia de altura:

```
P₁ + ρ g (z₁ − z₂) = P₂
```

En problemas de examen suelen estar al mismo nivel, pero **lee bien el dibujo**.

---

## 3. Manometría — cómo leer cualquier manómetro

### 3.1 El método infalible (úsalo siempre)

Un manómetro es un tubo con varios fluidos. Para resolverlo, **camina** desde un
punto conocido hasta el punto que buscas, sumando y restando:

```
     ┌───────────────────────────────────────────────────┐
     │  BAJAS  →  SUMAS   (+ ρ g h)                      │
     │  SUBES  →  RESTAS  (− ρ g h)                      │
     │  Cambias de fluido → cambias de ρ                 │
     │  Al cruzar una interfaz horizontal, P no cambia   │
     └───────────────────────────────────────────────────┘
```

Escribe la ecuación completa antes de meter números:

```
P_inicio  ±  ρ₁ g h₁  ±  ρ₂ g h₂  ±  ...  =  P_final
```

### 3.2 Manómetro en U simple

```
        Aire (P_A = ?)
    ┌───────────┐
    │           │            ║
    │  Tanque   ├────────────╢
    │           │            ║      ▲
    └───────────┘            ║      │ h = 30 cm
                             ║══════╧═══ ← nivel de referencia
                          Mercurio
                             ║
```

**Solución:**
```
P_A + ρ_aire g h_aire − ρ_Hg g h = P_atm
```
`ρ_aire` es despreciable →
```
P_A = P_atm + ρ_Hg g h = 101325 + 13560(9.81)(0.30) = 101325 + 39 907 = 141 232 Pa abs
P_A,man = 39.9 kPa
```

### 3.3 Manómetro diferencial (mide `P₁ − P₂`)

Es el más común en la práctica: mide la caída de presión a través de una placa
de orificio, un filtro o un tramo de tubería.

```
     P₁ ──┐                             ┌── P₂
          │  Fluido de trabajo (ρ_f)    │
          │                             │
          ╚══════╗               ╔══════╝
                 ║               ║   ▲
                 ║               ║   │ h
                 ║═══════════════╣   ▼
                    Fluido manométrico (ρ_m, más denso)
```

**Resultado (con las dos ramas al mismo nivel de conexión):**

```
     P₁ − P₂ = (ρ_m − ρ_f) g h
```

> ⭐ Observa la **resta de densidades**: si el fluido manométrico fuera casi igual
> de denso que el de trabajo, `h` sería enorme para una `ΔP` pequeña → **más
> sensibilidad**. Ese es el principio de los manómetros de alta precisión.

### 3.4 Manómetro inclinado (para presiones muy pequeñas)

```
                              ╱  ← tubo inclinado un ángulo θ
                        L ╱
                     ╱
    ┌─────────┐  ╱  θ
    │Depósito ├─────────────────
    └─────────┘
```

```
h = L sen θ        →        P = ρ g L sen θ
```

Si `θ = 15°`, `sen θ = 0.259`, así que una `h` de 1 mm se estira a `L = 3.9 mm`.
**Amplificación de 3.9×** en la lectura. Se usan para medir presiones de aire en
ductos de HVAC (del orden de pascales).

### 3.5 Manómetro de pozo / de cubeta

Un depósito grande de área `A` conectado a un tubo delgado de área `a`. Como
`A >> a`, el nivel del depósito casi no baja y solo lees el tubo:

```
P = ρ g h (1 + a/A) ≈ ρ g h        si a/A < 0.001
```

### 3.6 Ejemplo resuelto — manómetro multi-fluido

```
   Aire     ┌─────────────┐
   P_A = ?  │             │
            │   Agua      │  ← nivel 1
            │             │
            └──┬──────────┘
               │  h₁ = 0.4 m (agua)
               │
        ╔══════╧═══╗
        ║          ║  h₂ = 0.15 m (aceite, SG = 0.85)
        ║   ┌──────╢
        ║   │      ║  h₃ = 0.25 m (mercurio)
        ╚═══╧══════╝ ─── abierto a la atmósfera
```

Caminando desde `A` hasta la atmósfera:

```
P_A + ρ_agua g h₁ + ρ_aceite g h₂ − ρ_Hg g h₃ = P_atm = 0 (manométrica)

P_A = ρ_Hg g h₃ − ρ_agua g h₁ − ρ_aceite g h₂
P_A = 13560(9.81)(0.25) − 998(9.81)(0.40) − 850(9.81)(0.15)
P_A = 33 256 − 3916 − 1251 = 28 089 Pa = 28.1 kPa (manométrica)
```

> ⚠️ **TRAMPA:** el signo. Fíjate que `h₁` y `h₂` se **suman** (vas bajando) y
> `h₃` se **resta** (vas subiendo hacia la salida). Dibuja el recorrido con una
> flecha antes de escribir la ecuación.

---

## 4. Presión atmosférica, barómetro y atmósfera estándar

### 4.1 Barómetro de Torricelli

```
              ┌─┐  ← vacío (en realidad, vapor de Hg a P_v ≈ 0.16 Pa)
              │ │
              │ │
              │ │  h = 760 mm a nivel del mar
              │ │
         ═════╧═╧═════
         ▓▓▓▓▓▓▓▓▓▓▓▓▓  ← cubeta con mercurio
```

```
P_atm = ρ_Hg g h = 13 560 × 9.81 × 0.760 = 101 100 Pa ≈ 101.3 kPa ✅
```

**¿Por qué mercurio y no agua?** Con agua:
`h = 101325/(998 × 9.81) = 10.34 m`. Un barómetro de 10 metros de alto.

> ⭐ **Ese número — 10.34 m — es fundamental:** es la **máxima altura teórica a
> la que se puede succionar agua** con vacío perfecto. En la práctica el límite
> real es ~7 m por pérdidas y cavitación. Por eso las bombas de pozo profundo son
> **sumergibles** en lugar de estar arriba succionando.

### 4.2 Variación de la presión con la altitud

**(a) Atmósfera isotérmica** (T constante, aproximación simple):
```
dP/dz = −ρg = −(P/RT) g     →     P = P₀ · e^(−g z/(R T))
```

**(b) Atmósfera estándar (ISA)** — la que se usa de verdad. La troposfera
(0–11 km) tiene un gradiente lineal de temperatura:

```
T = T₀ − a·z        con  T₀ = 288.15 K (15 °C),  a = 0.0065 K/m

P = P₀ (1 − a z/T₀)^(g/(a R)) = 101.325 · (1 − 2.2557×10⁻⁵ z)^5.2559   [kPa]
```

**Tabla útil para México:**

| Ciudad | Altitud [m] | `P_atm` [kPa] | `P_atm` [% del nivel del mar] |
|---|---|---|---|
| Veracruz / Cancún | 0 | 101.3 | 100 % |
| Guadalajara | 1566 | 84.0 | 83 % |
| Ciudad de México | 2240 | 77.5 | 76 % |
| Toluca | 2660 | 73.6 | 73 % |
| Puebla | 2135 | 78.5 | 77 % |

> 🔗 **Aplicación real de mecatrónica:** un compresor, un ventilador o un motor
> de combustión pierden ~24 % de capacidad en CDMX vs Veracruz porque el aire es
> menos denso. Los datos de placa de un equipo son a nivel del mar; hay que
> aplicar factor de corrección por altitud.

---

## 5. Fuerza hidrostática sobre superficies planas

Este es **el** tema de la unidad, y aparece en todos los exámenes.

### 5.1 El problema

Una compuerta plana está sumergida e inclinada un ángulo `θ`. Queremos:
1. La **magnitud** de la fuerza resultante `F_R`
2. **Dónde** actúa (el centro de presión)

```
   Superficie libre  ═══════════════════════════════════════
                    ╲ θ                    │
                      ╲                    │ h_C
                        ╲                  │
                          ╲     y_C        ▼
                            ╲──────────►  ● C  (centroide del área)
                              ╲            ↓ el CP siempre queda MÁS ABAJO
                                ╲───────► ⊗ CP (centro de presión)
                                  ╲
                                    ╲  ← la compuerta
```

**Notación:**
- `y` se mide **a lo largo del plano de la compuerta**, desde la línea donde ese
  plano corta a la superficie libre.
- `h` se mide **verticalmente hacia abajo** desde la superficie libre.
- Relación: `h = y · sen θ`
- `C` = centroide del área; `CP` = centro de presión.

### 5.2 Magnitud de la fuerza

```
F_R = ∫ P dA = ∫ ρ g h dA = ρ g sen θ ∫ y dA = ρ g sen θ · y_C · A
```

Y como `h_C = y_C sen θ`:

```
     ┌─────────────────────────────────────────────┐
     │   F_R  =  P_C · A  =  ρ g h_C · A  =  γ h_C A │
     └─────────────────────────────────────────────┘
```

> ⭐ **En palabras:** *la fuerza resultante es la presión en el CENTROIDE
> multiplicada por el área*. Sencillísimo. Sin importar la inclinación ni la forma.

> ⚠️ **TRAMPA:** `h_C` es la profundidad **vertical** del centroide, no la
> distancia a lo largo de la placa. Si la placa está inclinada, `h_C ≠ y_C`.

### 5.3 Ubicación: el centro de presión

La fuerza **no** actúa en el centroide, porque la presión crece con la
profundidad y la parte de abajo "pesa" más. Tomando momentos:

```
     ┌────────────────────────────────────────┐
     │   y_CP  =  y_C  +  I_xx,C / (y_C · A)  │
     └────────────────────────────────────────┘
```

Y si la figura no es simétrica respecto al eje vertical:

```
     x_CP = x_C + I_xy,C / (y_C · A)
```

Donde:
- `I_xx,C` = momento de inercia del área respecto a un eje horizontal **por el
  centroide** [m⁴]
- `I_xy,C` = producto de inercia (vale **0** si la figura tiene un eje de
  simetría vertical → casi siempre)

**Lo importante conceptualmente:**

```
y_CP − y_C = I_xx,C / (y_C A)  >  0   siempre
```

- El CP **siempre** está por debajo del centroide.
- Entre **más profunda** esté la compuerta (mayor `y_C`), **más pequeña** es esa
  diferencia → el CP se acerca al centroide. Tiene sentido: a mucha profundidad
  la presión es casi uniforme sobre la placa.

### 5.4 Momentos de inercia que necesitas

| Figura | `A` | `I_xx,C` |
|---|---|---|
| Rectángulo, ancho `b`, alto `a` | `ba` | `b a³/12` |
| Círculo, radio `R` | `πR²` | `πR⁴/4` |
| Triángulo, base `b`, altura `a` | `ba/2` | `b a³/36` |
| Semicírculo, radio `R` | `πR²/2` | `0.10976 R⁴` |
| Cuarto de círculo, radio `R` | `πR²/4` | `0.05488 R⁴` |
| Elipse, semiejes `a` (horiz.), `b` (vert.) | `πab` | `πa b³/4` |

### 5.5 Caso especial: compuerta rectangular vertical que llega a la superficie

Es el caso más común. Compuerta de ancho `b`, alto `H`, borde superior en la
superficie libre.

```
h_C = H/2                  →   F_R = ρ g (H/2)(bH) = ρ g b H²/2
I_xx,C = bH³/12
y_C = H/2
y_CP = H/2 + (bH³/12)/((H/2)(bH)) = H/2 + H/6 = 2H/3
```

```
     ┌──────────────────────────────────────────────────┐
     │   F_R = ρ g b H² / 2                             │
     │   Actúa a 2H/3 de la superficie = H/3 del fondo  │
     └──────────────────────────────────────────────────┘
```

**Verificación por el método del prisma de presiones** (§B.4 de prerrequisitos):
el diagrama de presión es un triángulo de base `ρgH` y altura `H`; su área es
`½ρgH²` por metro de ancho, y su centroide está a `H/3` del fondo. ✅ Coincide.

### 5.6 Método alternativo: prisma de presiones

Para figuras rectangulares es más rápido:

```
F_R = (volumen del prisma de presiones)
Punto de aplicación = centroide del prisma
```

- **Compuerta que llega a la superficie** → prisma **triangular** → CP a `H/3`
  del fondo.
- **Compuerta sumergida que empieza a profundidad `h₁`** → prisma **trapezoidal**
  → hay que descomponerlo en rectángulo + triángulo:

```
  Superficie ══════════════
              │
        h₁    │
              ▼
         ┌────┬──────╲            F₁ = (ρg h₁)(H·b)    ← rectángulo, actúa a H/2
         │    │        ╲          F₂ = ½(ρg H)(H·b)    ← triángulo, actúa a 2H/3
      H  │    │          ╲
         │    │            ╲      F_R = F₁ + F₂
         └────┴──────────────╲    y_R = (F₁·H/2 + F₂·2H/3)/F_R   (desde arriba de la compuerta)
```

Este método es **excelente para verificar** tu respuesta de la fórmula del
centro de presión. Si no coinciden, algo falló.

### 5.7 Efecto de la presión atmosférica

Si la compuerta tiene atmósfera del otro lado (lo normal), la `P_atm` empuja
igual por ambas caras y **se cancela**. → **Usa presión manométrica.**

Si del otro lado hay vacío, o hay gas a otra presión, entonces sí hay que
sumarla: `F_R = (P_gas + ρ g h_C) A`.

### 5.8 Ejemplo completo resuelto

> Una compuerta circular de 1.2 m de diámetro está en la pared inclinada 60°
> respecto a la horizontal de un depósito de agua. El centro de la compuerta está
> a 4 m de profundidad. Calcula la fuerza resultante y su punto de aplicación.

**Datos:** `D = 1.2 m`, `θ = 60°`, `h_C = 4 m`, `ρ = 998 kg/m³`

**Paso 1 — Geometría**
```
A = πD²/4 = π(1.2)²/4 = 1.131 m²
I_xx,C = πR⁴/4 = π(0.6)⁴/4 = 0.1018 m⁴
y_C = h_C/sen θ = 4/sen 60° = 4/0.8660 = 4.619 m
```

**Paso 2 — Fuerza resultante**
```
F_R = ρ g h_C A = 998 × 9.81 × 4 × 1.131 = 44 302 N ≈ 44.3 kN
```

**Paso 3 — Centro de presión**
```
y_CP = y_C + I_xx,C/(y_C A) = 4.619 + 0.1018/(4.619 × 1.131)
     = 4.619 + 0.01949 = 4.638 m

h_CP = y_CP sen θ = 4.638 × 0.866 = 4.017 m de profundidad
```

**Interpretación:** el centro de presión está solo **1.7 cm** por debajo del
centroide (medido sobre el plano), o **1.7 cm** más profundo. A 4 m de
profundidad la presión ya es casi uniforme sobre una compuerta de 1.2 m — por
eso la diferencia es tan chica. ✅ Físicamente coherente.

---

## 6. Fuerza hidrostática sobre superficies curvas

Aquí no puedes usar `F_R = P_C A` porque la dirección de `dF` cambia punto a
punto. **La estrategia es descomponer en componentes.**

### 6.1 Componente horizontal `F_H`

> **`F_H` = la fuerza sobre la PROYECCIÓN VERTICAL de la superficie curva.**

Es decir: proyecta la superficie curva sobre un plano vertical y aplica la
fórmula de superficie plana a esa proyección.

```
F_H = ρ g h_C,proy · A_proy_vertical
```
Y actúa en el centro de presión de esa proyección.

### 6.2 Componente vertical `F_V`

> **`F_V` = el PESO del volumen de fluido que está (real o imaginariamente)
> directamente encima de la superficie, hasta la superficie libre.**

```
F_V = ρ g · V_encima
```

Actúa en el **centroide de ese volumen**.

**Los dos casos:**

```
CASO A: fluido ARRIBA de la superficie      CASO B: fluido ABAJO de la superficie
                                             (volumen "imaginario")
     ════════════════════                        ════════════════════
       ░░░░░░░░░░░░                                ┊┊┊┊┊┊┊┊┊┊┊┊
       ░░ Agua ░░░░                                ┊ Volumen  ┊
       ░░░░░░░░╲                                   ┊ imaginario╲
       ░░░░░░░░░╲                                  ┊┊┊┊┊┊┊┊┊┊┊┊╲
    ───────────── ╲                              ─────────────── ╲
                                                   ░░░ Agua ░░░░░░
     F_V = peso real del agua                    F_V = peso del volumen imaginario
     → apunta HACIA ABAJO                        → apunta HACIA ARRIBA
```

> ⭐ **Truco:** `F_V` siempre apunta **desde el fluido hacia la superficie**. Si
> el agua está arriba, empuja hacia abajo. Si el agua está abajo, empuja hacia
> arriba. Dibuja el volumen y no te equivocas.

### 6.3 Resultante

```
F_R = √(F_H² + F_V²)              α = arctan(F_V/F_H)
```

**Propiedad útil:** si la superficie es un arco de **circunferencia**, la
resultante pasa **necesariamente por el centro del círculo** (porque toda
presión es normal a la superficie, y toda normal a un círculo pasa por su
centro). Esto simplifica muchísimo los momentos: `ΣM_centro` de las fuerzas de
presión = 0.

### 6.4 Ejemplo — compuerta Tainter (sector circular)

> Una compuerta de sector de radio `R = 3 m` y ancho `b = 5 m` retiene agua de
> 3 m de profundidad. El pivote está en el centro del arco, a nivel de la
> superficie libre. Calcula `F_H`, `F_V` y `F_R`.

```
    Superficie ═══════════●  ← pivote O (centro del arco)
                          │╲
                          │  ╲
                    3 m   │    ╲  R = 3 m
                          │      ╲
                          ▼        ╲
                 ─────────────────────
```

**Horizontal:** la proyección vertical es un rectángulo de 3 m × 5 m
```
h_C,proy = 1.5 m
F_H = 998 × 9.81 × 1.5 × (3 × 5) = 220 309 N = 220.3 kN
```

**Vertical:** el volumen encima de la compuerta es un cuarto de círculo (el área
entre el arco y la vertical):
```
A = R² − πR²/4 = 9 − 7.069 = 1.931 m²   ← área entre la cuerda vertical y el arco
V = 1.931 × 5 = 9.65 m³
F_V = 998 × 9.81 × 9.65 = 94 500 N = 94.5 kN  (hacia arriba, el agua está abajo del arco)
```
*(La geometría exacta depende del dibujo del problema — dibuja SIEMPRE el
volumen antes de calcular.)*

**Resultante:**
```
F_R = √(220.3² + 94.5²) = 239.7 kN
α = arctan(94.5/220.3) = 23.2° sobre la horizontal
```

Y como es un arco circular, **`F_R` pasa por el pivote O** → el momento
necesario para abrir la compuerta es **cero** (solo hay que vencer el peso y la
fricción). *Ese es todo el chiste de la compuerta Tainter*: se abre con un motor
pequeñito a pesar de retener toneladas de agua.

---

## 7. Flotación — Principio de Arquímedes

### 7.1 El principio

> **La fuerza de flotación (empuje) sobre un cuerpo sumergido es igual al peso
> del fluido desplazado, y actúa hacia arriba en el centroide del volumen
> desplazado.**

```
     ┌──────────────────────────────────────┐
     │   F_B = ρ_fluido · g · V_desplazado  │
     └──────────────────────────────────────┘
```

**Demostración rápida:** la presión en la cara inferior es mayor que en la
superior (está más profunda). La diferencia neta, integrada, da exactamente
`ρgV`. Es hidrostática, no un principio aparte.

**Punto de aplicación:** el **centro de flotación** o **centro de carena** `B`,
que es el **centroide del volumen sumergido** (no del cuerpo).

> ⚠️ **TRAMPA:** `ρ` en la fórmula es la del **fluido**, no la del cuerpo. Y `V`
> es el volumen **sumergido**, no el volumen total del cuerpo (a menos que esté
> completamente sumergido).

### 7.2 Los tres casos

```
Sea  ρ_c = densidad del cuerpo,  ρ_f = densidad del fluido

ρ_c > ρ_f   →  se HUNDE       (W > F_B)
ρ_c = ρ_f   →  FLOTA SUMERGIDO a cualquier profundidad (equilibrio neutro)
ρ_c < ρ_f   →  FLOTA en la superficie, parcialmente sumergido
```

### 7.3 Fracción sumergida de un cuerpo que flota

En equilibrio: `W = F_B`
```
ρ_c g V_total = ρ_f g V_sumergido

     ┌─────────────────────────────┐
     │  V_sum / V_total = ρ_c / ρ_f │
     └─────────────────────────────┘
```

**Ejemplo del iceberg:** `ρ_hielo = 917`, `ρ_agua de mar = 1025`
```
V_sum/V_tot = 917/1025 = 0.895 → 89.5 % sumergido, solo 10.5 % asoma. ✅
```

### 7.4 Peso aparente

Un cuerpo sumergido pesa menos en la báscula:
```
W_aparente = W_real − F_B = ρ_c g V − ρ_f g V = (ρ_c − ρ_f) g V
```

**Aplicación — determinar la densidad de un objeto irregular:**
```
ρ_c = ρ_f · W_real / (W_real − W_aparente)
```
Es el método con el que Arquímedes descubrió el fraude de la corona.

### 7.5 Hidrómetro (densímetro)

Un tubo lastrado que flota más o menos según la densidad del líquido:
```
En agua:      W = ρ_agua g A h₀
En el líquido: W = ρ_x g A h
→  ρ_x = ρ_agua h₀/h
```
Se usa para medir el estado de carga de una batería de plomo-ácido (la densidad
del electrolito baja al descargarse) y la graduación de bebidas.

---

## 8. Estabilidad de cuerpos flotantes

Que un cuerpo flote no significa que flote **derecho**. La estabilidad depende
de la posición relativa de tres puntos:

- **G** = centro de gravedad del cuerpo (fijo respecto al cuerpo)
- **B** = centro de flotación = centroide del volumen sumergido (**se mueve** al
  inclinarse el cuerpo)
- **M** = **metacentro** = intersección de la línea de acción de `F_B` (después
  de inclinarse) con el eje de simetría original

```
        ESTABLE (M arriba de G)                INESTABLE (M abajo de G)
              │ M ●                                    │ G ●
              │   ╲                                    │   ╲
              │ G ●  ← momento restaurador             │ M ●  ← momento vuelca
              │   ╱     lo endereza                    │   ╱     lo voltea
              │ B ●                                    │ B ●
```

```
     ┌────────────────────────────────────────────────────┐
     │   GM  =  I₀ / V_sumergido  −  BG                   │
     │                                                     │
     │   GM > 0  →  ESTABLE      GM < 0  →  INESTABLE     │
     └────────────────────────────────────────────────────┘
```

- `I₀` = momento de inercia del **área de la línea de flotación** (la "huella"
  del cuerpo en la superficie del agua) respecto al eje de balanceo
- `V_sumergido` = volumen desplazado
- `BG` = distancia de `B` a `G` (**positiva si G está arriba de B**)

**Momento restaurador:**
```
M_restaurador = W · GM · sen φ        (φ = ángulo de escora)
```

**Lecciones de diseño que salen de la fórmula:**

1. **Bajar `G`** (lastre en el fondo) aumenta `GM` → más estable. Por eso los
   barcos llevan lastre y los veleros una quilla pesada.
2. **Aumentar `I₀`** (hacerlo más ancho) aumenta `GM` → más estable. Por eso una
   balsa ancha es estabilísima y una canoa angosta no.
3. Un `GM` **demasiado grande** hace el barco "rígido": se endereza tan rápido
   que el balanceo es violento e incómodo. Hay un óptimo.

**Cuerpo completamente sumergido** (submarino, globo): no hay línea de
flotación, `I₀ = 0`, así que:
```
Estable  ⟺  G está DEBAJO de B
```
Por eso los submarinos llevan la maquinaria pesada abajo.

---

## 9. Fluidos en movimiento de cuerpo rígido

Un fluido que acelera **sin deformarse** (todo el fluido se mueve junto, como un
sólido) no tiene esfuerzos cortantes → se puede analizar con hidrostática
modificada. Dos casos clásicos.

### 9.1 Aceleración lineal uniforme

Un tanque acelerando en un camión, o un depósito en un elevador.

```
    ──────►  a_x
    ╔════════════════════╗
    ║  ╲                 ║      La superficie libre se INCLINA
    ║    ╲ θ             ║
    ║      ╲░░░░░░░░░░░░ ║
    ║░░░░░░░░░░░░░░░░░░░ ║
    ╚════════════════════╝
```

```
     ┌──────────────────────────────────┐
     │   tan θ = a_x / (g + a_z)        │
     └──────────────────────────────────┘

     dP/dx = −ρ a_x            dP/dz = −ρ(g + a_z)
```

**Presión en cualquier punto:**
```
P₂ − P₁ = −ρ a_x (x₂ − x₁) − ρ(g + a_z)(z₂ − z₁)
```

**Casos particulares:**
- **Solo horizontal** (`a_z = 0`): `tan θ = a_x/g`. La superficie se inclina
  hacia atrás; sube en la pared trasera y baja en la delantera.
- **Solo vertical** hacia arriba: la superficie sigue horizontal, pero la presión
  en el fondo aumenta: `P = ρ(g + a_z)h`.
- **Caída libre** (`a_z = −g`): `P = 0` en todo el fluido. ¡No hay presión!
  (Por eso los astronautas no pueden servirse agua de un vaso.)

**Ejemplo:** una pipa de agua frena a `3 m/s²`. `tan θ = 3/9.81 = 0.3058`,
`θ = 17.0°`. Si el tanque mide 4 m de largo, la diferencia de nivel entre los
extremos es `4 × 0.3058 = 1.22 m`. Por eso las pipas llevan **mamparas
rompeolas** por dentro.

### 9.2 Rotación de cuerpo rígido

Un recipiente cilíndrico girando a velocidad angular `ω` constante. Después de
un rato, todo el líquido gira con él.

```
         ω ↻
    ╔═══════════════════╗
    ║╲                 ╱║       La superficie libre se vuelve un
    ║  ╲___         ___╱║       PARABOLOIDE DE REVOLUCIÓN
    ║      ‾‾‾───‾‾‾    ║
    ║░░░░░░░░░░░░░░░░░░░║
    ╚═══════════════════╝
             │
             r = 0
```

```
     ┌───────────────────────────────────────────────┐
     │   z_superficie = z₀ + ω² r² / (2g)            │
     │                                                │
     │   P = P₀ − ρ g (z − z₀) + ρ ω² r² / 2         │
     └───────────────────────────────────────────────┘
```

**Propiedades geométricas del paraboloide** (para un cilindro de radio `R`):
```
Altura total del paraboloide:      h_p = ω² R²/(2g)
El centro BAJA:                     h_p/2  respecto al nivel original
El borde SUBE:                      h_p/2  respecto al nivel original
```
(Porque el volumen de un paraboloide es exactamente la mitad del cilindro que
lo contiene → el volumen se conserva repartiéndose mitad y mitad.)

**Presión máxima:** en el fondo, en el borde exterior (`r = R`).

> 🔗 **Aplicaciones de mecatrónica:**
> - **Separadoras centrífugas** (leche, sangre, aceite–agua): la fuerza
>   centrífuga separa fases por densidad. `ΔP = ρω²R²/2` puede ser miles de veces
>   la gravedad.
> - **Fundición centrífuga** y moldeo rotacional.
> - **Bombas centrífugas:** el término `ρω²r²/2` es literalmente la carga que
>   genera el impulsor. Lo verás otra vez en la Unidad 7.
> - Verificar si un líquido en un contenedor giratorio **se derrama** o **descubre
>   el fondo** (dos preguntas clásicas de examen).

---

## 10. Resumen de la unidad

### Fórmulas maestras

```
HIDROSTÁTICA BÁSICA
  dP/dz = −ρg                            P = P₀ + ρgh
  h = P/(ρg)                             carga de presión [m]

MANOMETRÍA
  P_inicio ± Σρᵢ g hᵢ = P_final          (bajas SUMAS, subes RESTAS)
  Diferencial:  P₁ − P₂ = (ρ_m − ρ_f) g h
  Inclinado:    P = ρ g L sen θ

PRENSA HIDRÁULICA
  F₂ = F₁ (A₂/A₁)                        d₂ = d₁ (A₁/A₂)

SUPERFICIE PLANA
  F_R = ρ g h_C A                        (h_C = profundidad VERTICAL del centroide)
  y_CP = y_C + I_xx,C/(y_C A)            (y medido a lo largo del plano)
  Rectángulo vertical desde la superficie: F = ρgbH²/2 a 2H/3 de arriba

SUPERFICIE CURVA
  F_H = fuerza sobre la proyección VERTICAL
  F_V = peso del volumen (real o imaginario) encima
  F_R = √(F_H² + F_V²)

FLOTACIÓN
  F_B = ρ_fluido g V_desplazado          V_sum/V_tot = ρ_cuerpo/ρ_fluido
  GM = I₀/V_sum − BG                     GM > 0 → estable

CUERPO RÍGIDO
  Lineal:    tan θ = a_x/(g + a_z)
  Rotación:  z = z₀ + ω²r²/(2g)          P = P₀ − ρg(z−z₀) + ρω²r²/2
```

### Checklist de dominio ✅

- [ ] Deducir `dP/dz = −ρg` a partir de `ΣF = 0` en un elemento
- [ ] Resolver un manómetro de 3 o más fluidos sin equivocarme de signo
- [ ] Explicar la paradoja hidrostática
- [ ] Calcular `F_R` y el centro de presión de una compuerta plana inclinada
- [ ] Verificar el resultado anterior con el método del prisma de presiones
- [ ] Descomponer la fuerza sobre una superficie curva en `F_H` y `F_V`
- [ ] Saber si `F_V` va hacia arriba o hacia abajo mirando el dibujo
- [ ] Calcular la fracción sumergida de un cuerpo flotante
- [ ] Evaluar `GM` y decir si un cuerpo flotante es estable
- [ ] Calcular el ángulo de la superficie de un tanque acelerado
- [ ] Calcular la forma del paraboloide en un recipiente giratorio

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Signos invertidos en manometría | Dibuja el recorrido con flecha; **bajas +, subes −** |
| 2 | Usar `y_C` (a lo largo del plano) donde va `h_C` (vertical) | `h_C = y_C sen θ` |
| 3 | Usar `I_xx` respecto al eje de la superficie en vez del centroidal | La fórmula pide `I_xx,C` |
| 4 | Poner el centro de presión **arriba** del centroide | Siempre está **abajo** |
| 5 | En superficie curva, usar `F = P_C A` | No aplica: descompón en `F_H` y `F_V` |
| 6 | Confundir el volumen total con el sumergido en Arquímedes | Solo cuenta el **sumergido** |
| 7 | Usar `ρ` del cuerpo en `F_B = ρgV` | Es `ρ` del **fluido** |
| 8 | Olvidar que la atmósfera se cancela | Usa manométrica cuando hay aire de ambos lados |
| 9 | En `GM`, usar `I` del cuerpo en vez del área de flotación | `I₀` es de la **huella en el agua** |
| 10 | En rotación, olvidar que el centro baja `h_p/2` y el borde sube `h_p/2` | El volumen se conserva |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md#unidad-2--estática-de-fluidos) — problemas 6 al 11.

### 🧮 Herramienta

En el simulador, pestaña **Hidrostática**: calcula presiones a profundidad,
manómetros en U y fuerza + centro de presión sobre compuertas rectangulares y
circulares.

---

[⬅ Índice](./README.md) · [Siguiente: U3 Cinemática y ecuaciones fundamentales ➡](./03-cinematica-y-ecuaciones-fundamentales.md)
