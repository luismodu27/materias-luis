# Problemas resueltos paso a paso

[⬅ Índice](./README.md)

> **Cómo usar este archivo:** las soluciones están **plegadas**. Lee el enunciado,
> resuélvelo en papel, y solo entonces haz clic en *"Ver solución"*. Si abres la
> solución antes de intentarlo, no estás estudiando: estás leyendo.
>
> Cada solución incluye: datos → estrategia → cálculo → **verificación** →
> interpretación física. La verificación es lo que más se te va a olvidar en el
> examen y lo que más puntos salva.

---

## Índice

- [Unidad 1 — Propiedades de los fluidos](#unidad-1--propiedades-de-los-fluidos) (1–5)
- [Unidad 2 — Estática de fluidos](#unidad-2--estática-de-fluidos) (6–11)
- [Unidad 3 — Ecuaciones fundamentales](#unidad-3--ecuaciones-fundamentales) (12–18)
- [Unidad 4 — Análisis dimensional y semejanza](#unidad-4--análisis-dimensional-y-semejanza) (19–20)
- [Unidad 5 — Flujo en tuberías](#unidad-5--flujo-en-tuberías) (21–24)
- [Unidad 6 — Flujo externo](#unidad-6--flujo-externo) (25–26)
- [Unidad 7 — Turbomaquinaria](#unidad-7--turbomaquinaria) (27–30)

---

# Unidad 1 — Propiedades de los fluidos

## Problema 1 — Densidad, peso específico y gas ideal

**(a)** Un recipiente contiene 0.6 m³ de glicerina con una masa de 756 kg.
Determina `ρ`, `γ` y `SG`.

**(b)** Un tanque de 2 m³ contiene aire a 500 kPa manométricos y 25 °C.
Determina la masa de aire. La presión atmosférica local es 101.325 kPa.

<details>
<summary><b>Ver solución</b></summary>

**(a) Glicerina**
```
ρ = m/V = 756/0.6 = 1260 kg/m³
γ = ρg = 1260 × 9.81 = 12 360.6 N/m³ ≈ 12.36 kN/m³
SG = ρ/1000 = 1.26                        (adimensional)
```

**(b) Aire — ⚠️ ABSOLUTA y KELVIN**
```
P_abs = 500 + 101.325 = 601.325 kPa = 601 325 Pa
T = 25 + 273.15 = 298.15 K
R_aire = 287 J/(kg·K)

ρ = P/(RT) = 601 325/(287 × 298.15) = 601 325/85 568 = 7.028 kg/m³
m = ρV = 7.028 × 2 = 14.06 kg
```

**Verificación:** el aire ambiente tiene 1.204 kg/m³. Aquí la presión absoluta es
`601/101 = 5.93` veces mayor y la temperatura casi igual, así que la densidad
debe ser ~5.9 veces mayor: `1.204 × 5.93 = 7.14 kg/m³`. ✅ (la pequeña diferencia
es por los 5 °C extra).

**Trampa evitada:** si hubieras usado 500 kPa manométricos habrías obtenido
5.84 kg/m³ (17 % de error). Y con `T = 25` en vez de 298 K, un valor absurdo.

</details>

---

## Problema 2 — Par y potencia en un cojinete

Un eje de 60 mm de diámetro y 120 mm de longitud gira a 1500 rpm dentro de un
cojinete. La holgura radial es de 0.15 mm y está llena de aceite con
`μ = 0.15 Pa·s`. Determina el par resistente y la potencia disipada por
fricción viscosa.

<details>
<summary><b>Ver solución</b></summary>

**Estrategia:** la holgura es diminuta comparada con el radio (`h/R = 0.005`), así
que el perfil de velocidad en la película es **lineal**.

```
DATOS
  R = 0.030 m,  L = 0.120 m,  h = 0.00015 m,  μ = 0.15 Pa·s
  ω = 1500 × 2π/60 = 157.08 rad/s

1) VELOCIDAD DE LA SUPERFICIE DEL EJE
   U = ωR = 157.08 × 0.030 = 4.712 m/s

2) GRADIENTE DE VELOCIDAD (perfil lineal)
   du/dy = U/h = 4.712/0.00015 = 31 416 s⁻¹

3) ESFUERZO CORTANTE
   τ = μ (du/dy) = 0.15 × 31 416 = 4712.4 Pa

4) ÁREA DE CONTACTO (superficie lateral del eje)
   A = 2πRL = 2π(0.030)(0.120) = 0.022619 m²

5) FUERZA Y PAR
   F = τA = 4712.4 × 0.022619 = 106.59 N
   T = F·R = 106.59 × 0.030 = 3.198 N·m

6) POTENCIA
   Ẇ = T·ω = 3.198 × 157.08 = 502.3 W
```

**Verificación con la fórmula directa:**
```
T = 2πμωR³L/h = 2π(0.15)(157.08)(0.030)³(0.120)/0.00015 = 3.198 N·m  ✅
```

**Interpretación:** medio kilowatt disipado en calor en un solo cojinete. Si el
aceite estuviera frío (`μ` mayor), el par de arranque sería mucho más alto — por
eso un motor frío consume más y por eso existen los aceites multigrado.

</details>

---

## Problema 3 — Placa deslizando sobre película de aceite

Una placa cuadrada de 0.5 m × 0.5 m y 25 N de peso desliza hacia abajo por un
plano inclinado 20° respecto a la horizontal, sobre una película de aceite de
0.4 mm de espesor con `μ = 0.8 Pa·s`. Determina la velocidad terminal de la placa.

<details>
<summary><b>Ver solución</b></summary>

**Estrategia:** a velocidad terminal la placa está en equilibrio: la componente
del peso paralela al plano se equilibra con la fuerza viscosa.

```
1) COMPONENTE DEL PESO A LO LARGO DEL PLANO
   F = W sen 20° = 25 × 0.34202 = 8.551 N

2) ESFUERZO CORTANTE NECESARIO
   A = 0.5 × 0.5 = 0.25 m²
   τ = F/A = 8.551/0.25 = 34.20 Pa

3) VELOCIDAD (perfil lineal en la película)
   τ = μ V/h    →    V = τh/μ = 34.20 × 0.0004/0.8

   V = 0.0171 m/s = 1.71 cm/s
```

**Verificación dimensional:** `[Pa][m]/[Pa·s] = [m/s]` ✅

**Interpretación:** velocidad muy baja porque el aceite es 800 veces más viscoso
que el agua. Si fuera agua (`μ = 0.001`), `V = 13.7 m/s` — la placa saldría
disparada. Este es exactamente el principio de un **amortiguador viscoso**.

</details>

---

## Problema 4 — Capilaridad

Un tubo de vidrio limpio de 0.8 mm de diámetro se introduce en (a) agua a 20 °C
(`σ = 0.0728 N/m`, `θ ≈ 0°`) y (b) mercurio (`σ = 0.484 N/m`, `θ = 130°`,
`ρ = 13 560 kg/m³`). Determina el ascenso o descenso capilar en cada caso.

<details>
<summary><b>Ver solución</b></summary>

```
     h = 4σ cos θ/(ρ g D)

(a) AGUA
    h = 4(0.0728)(cos 0°)/(998 × 9.81 × 0.0008)
      = 0.29120/(9790.4 × 0.0008)
      = 0.29120/7.8323
      = 0.03718 m = 3.72 cm    (ASCIENDE, menisco cóncavo)

(b) MERCURIO
    cos 130° = −0.64279
    h = 4(0.484)(−0.64279)/(13560 × 9.81 × 0.0008)
      = −1.24445/(133 023.6 × 0.0008)
      = −1.24445/106.419
      = −0.01169 m = −1.17 cm  (DESCIENDE, menisco convexo)
```

**Interpretación:**
- El agua **moja** el vidrio (adhesión > cohesión) → asciende.
- El mercurio **no moja** el vidrio (cohesión > adhesión) → desciende.

**Aplicación práctica:** un error de 3.7 cm en un manómetro es enorme. Por eso
los manómetros de laboratorio usan tubos de **más de 10 mm** de diámetro: con
`D = 10 mm`, `h = 0.30 cm`; con `D = 20 mm`, `h = 0.15 cm`. **El error capilar es
inversamente proporcional al diámetro.**

</details>

---

## Problema 5 — Compresibilidad y cavitación

**(a)** ¿Qué presión hay que aplicar al agua (`E_v = 2.2 GPa`) para reducir su
volumen un 0.5 %?

**(b)** En un punto de una tubería la presión absoluta es de 15 kPa y el agua
está a 30 °C (`P_v = 4.25 kPa`). ¿Cavita? ¿Y si el agua se calentara a 70 °C
(`P_v = 31.2 kPa`)?

<details>
<summary><b>Ver solución</b></summary>

**(a)**
```
E_v = −ΔP/(ΔV/V)   →   ΔP = E_v × |ΔV/V| = 2.2×10⁹ × 0.005
ΔP = 11×10⁶ Pa = 11 MPa = 110 bar ≈ 1596 psi
```
**Interpretación:** hacen falta **110 atmósferas** para comprimir el agua medio
por ciento. Por eso decimos que es incompresible.

**(b)**
```
A 30 °C:  P_abs = 15 kPa  >  P_v = 4.25 kPa      →  NO cavita ✅
A 70 °C:  P_abs = 15 kPa  <  P_v = 31.2 kPa      →  SÍ CAVITA ❌
```

**Interpretación clave:** la cavitación **no es "hervir por calor"**: es hervir
por **caída de presión**. Y la temperatura es determinante: el mismo punto de la
misma tubería, a la misma presión, cavita o no dependiendo de la temperatura del
líquido. **Bombear agua caliente es mucho más difícil.**

</details>

---

# Unidad 2 — Estática de fluidos

## Problema 6 — Manómetro en U con mercurio

Un manómetro en U conectado a una tubería de agua tiene mercurio como fluido
manométrico. Desde el punto A en el eje de la tubería, la columna de agua baja
0.40 m hasta la interfaz con el mercurio; desde ahí, el mercurio sube 0.25 m en
la rama abierta a la atmósfera. Determina la presión manométrica en A.

<details>
<summary><b>Ver solución</b></summary>

**Estrategia:** camina desde A hasta la atmósfera. **Bajas → sumas. Subes → restas.**

```
Recorrido:  A → (bajo 0.40 m de agua) → interfaz → (subo 0.25 m de Hg) → atmósfera

P_A + ρ_agua·g·(0.40) − ρ_Hg·g·(0.25) = P_atm = 0  (manométrica)

P_A = ρ_Hg·g·(0.25) − ρ_agua·g·(0.40)
    = 13 560(9.81)(0.25) − 998(9.81)(0.40)
    = 33 255.9 − 3916.2
    = 29 339.7 Pa

P_A = 29.34 kPa (manométrica) = 130.7 kPa (absoluta)
```

**Verificación de orden de magnitud:** 25 cm de mercurio ≈ 3.4 m de columna de
agua ≈ 33 kPa. Al restar los 40 cm de agua (≈ 4 kPa) quedan ≈ 29 kPa. ✅

**Trampa evitada:** el error más común es sumar los dos términos o invertir los
signos. **Dibuja el recorrido con una flecha antes de escribir la ecuación.**

</details>

---

## Problema 7 — Gato hidráulico

Un gato hidráulico tiene un pistón de entrada de 15 mm de diámetro y uno de
salida de 150 mm. Se aplica una fuerza de 200 N al pistón pequeño.
**(a)** ¿Qué peso puede levantar? **(b)** Si el pistón pequeño baja 300 mm,
¿cuánto sube el grande? **(c)** Verifica la conservación del trabajo.

<details>
<summary><b>Ver solución</b></summary>

```
ÁREAS
  A₁ = π(0.015)²/4 = 1.7671×10⁻⁴ m²
  A₂ = π(0.150)²/4 = 1.7671×10⁻² m²
  A₂/A₁ = (150/15)² = 100

(a) FUERZA (Pascal: P₁ = P₂)
  F₂ = F₁ (A₂/A₁) = 200 × 100 = 20 000 N = 20 kN ≈ 2039 kgf ≈ 2 toneladas

  Presión de trabajo:  P = F₁/A₁ = 200/1.7671×10⁻⁴ = 1.132×10⁶ Pa = 11.3 bar

(b) DESPLAZAMIENTO (volumen desplazado igual)
  A₁ d₁ = A₂ d₂   →   d₂ = d₁ (A₁/A₂) = 300 × (1/100) = 3 mm

(c) TRABAJO
  W₁ = F₁ d₁ = 200 × 0.300 = 60 J
  W₂ = F₂ d₂ = 20 000 × 0.003 = 60 J        ✅ SE CONSERVA
```

**Interpretación:** ganas 100× de fuerza y pierdes 100× de desplazamiento. Para
levantar el coche 10 cm necesitas bombear `100 × 100 mm = 10 m` de carrera
acumulada — por eso los gatos tienen palanca y hay que bombear muchas veces.

</details>

---

## Problema 8 — Compuerta rectangular vertical

Una compuerta rectangular vertical de 2 m de ancho y 3 m de alto está sumergida
en agua; su borde superior está 1 m por debajo de la superficie libre. Determina
**(a)** la fuerza hidrostática resultante, **(b)** su punto de aplicación, y
**(c)** la fuerza horizontal necesaria en el borde inferior para mantenerla
cerrada si está articulada en el borde superior.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: b = 2 m, H = 3 m, borde superior a 1 m, ρ = 998 kg/m³, γ = 9790.4 N/m³

(a) FUERZA RESULTANTE
  A = 2 × 3 = 6 m²
  h_C = 1 + 3/2 = 2.5 m           (profundidad del centroide)
  F_R = γ h_C A = 9790.4 × 2.5 × 6 = 146 856 N = 146.9 kN

(b) CENTRO DE PRESIÓN
  La compuerta es VERTICAL → y = h (θ = 90°, sen θ = 1)
  y_C = 2.5 m
  I_xx,C = b H³/12 = 2(3)³/12 = 54/12 = 4.5 m⁴

  y_CP = y_C + I_xx,C/(y_C A) = 2.5 + 4.5/(2.5 × 6) = 2.5 + 0.30 = 2.80 m

  → 2.80 m bajo la superficie = 1.80 m bajo el borde superior de la compuerta
    (o sea al 60 % de su altura, medido desde arriba)

(c) FUERZA EN EL BORDE INFERIOR
  Momentos respecto a la bisagra (borde superior de la compuerta):
  ΣM_bisagra = 0:      F_R × 1.80 = F × 3.0

  F = 146 856 × 1.80/3.0 = 88 114 N = 88.1 kN
```

**Verificación por el prisma de presiones:**
```
F_R = ∫₁⁴ γ h b dh = γ b [h²/2]₁⁴ = 9790.4 × 2 × (16 − 1)/2 = 9790.4 × 15 = 146 856 N ✅
```

**Verificación conceptual:** el CP (2.80 m) está por debajo del centroide (2.5 m).
✅ Siempre debe ser así.

**Interpretación:** 147 kN son **15 toneladas** de empuje sobre una compuerta de
6 m². Por eso las compuertas llevan refuerzos y bisagras robustas.

</details>

---

## Problema 9 — Compuerta circular inclinada

Una compuerta circular de 1 m de diámetro está montada en una pared inclinada 45°
respecto a la horizontal. Su centroide está a 3 m de profundidad. Determina la
fuerza resultante y la profundidad del centro de presión.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: D = 1 m, θ = 45°, h_C = 3 m, γ = 9790.4 N/m³

1) GEOMETRÍA
  A = πD²/4 = π(1)²/4 = 0.7854 m²
  I_xx,C = πR⁴/4 = π(0.5)⁴/4 = π(0.0625)/4 = 0.049087 m⁴
  sen 45° = 0.70711
  y_C = h_C/sen θ = 3/0.70711 = 4.2426 m     ← distancia SOBRE EL PLANO

2) FUERZA RESULTANTE  (usa h_C, la profundidad VERTICAL)
  F_R = γ h_C A = 9790.4 × 3 × 0.7854 = 23 069 N = 23.07 kN

3) CENTRO DE PRESIÓN  (usa y_C, la distancia SOBRE EL PLANO)
  y_CP = y_C + I_xx,C/(y_C A)
       = 4.2426 + 0.049087/(4.2426 × 0.7854)
       = 4.2426 + 0.049087/3.3321
       = 4.2426 + 0.014732 = 4.2573 m

4) CONVERSIÓN A PROFUNDIDAD VERTICAL
  h_CP = y_CP sen θ = 4.2573 × 0.70711 = 3.0104 m
```

**Resultado:** `F_R = 23.07 kN`, aplicada a **3.010 m** de profundidad, es decir,
**1.04 cm** más profunda que el centroide.

**Interpretación:** la corrección es diminuta porque a 3 m de profundidad la
presión ya es casi uniforme sobre una compuerta de 1 m. **Regla:** entre más
profunda la compuerta, más se acerca el CP al centroide.

**Trampa evitada:** usar `y_C = 4.24 m` en `F_R = γ h_C A` daría 32.6 kN — un
41 % de error. **`h_C` es VERTICAL; `y_C` va sobre el plano.**

</details>

---

## Problema 10 — Superficie curva

El fondo de un tanque de 4 m de ancho tiene una transición curva en forma de
cuarto de círculo de radio `R = 1.5 m`, que va desde la pared vertical (a 3 m de
profundidad) hasta el fondo horizontal (a 4.5 m de profundidad), abriéndose hacia
afuera. Determina las componentes horizontal y vertical de la fuerza hidrostática
sobre la superficie curva, y la resultante.

```
   superficie ═══════════════════
               │
        3 m    │  pared vertical
               │
               ╰──╮      ← inicia la curva (tangente vertical)
        1.5 m      ╲___
                       ╰────  fondo (tangente horizontal)
               |←── 1.5 m ──→|
```

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: R = 1.5 m, b = 4 m, profundidad al inicio de la curva = 3 m,
       profundidad al fondo = 4.5 m, γ = 9790.4 N/m³

(a) COMPONENTE HORIZONTAL
  = fuerza sobre la PROYECCIÓN VERTICAL de la superficie curva
  La proyección es un rectángulo de 1.5 m de alto × 4 m de ancho,
  entre las profundidades 3.0 y 4.5 m.

  h_C,proy = (3.0 + 4.5)/2 = 3.75 m
  A_proy = 1.5 × 4 = 6 m²

  F_H = γ h_C,proy A_proy = 9790.4 × 3.75 × 6 = 220 284 N = 220.3 kN

  Punto de aplicación (dentro de la proyección):
    y_C = 3.75 m,  I_xx,C = 4(1.5)³/12 = 1.125 m⁴
    y_CP = 3.75 + 1.125/(3.75 × 6) = 3.75 + 0.05 = 3.80 m de profundidad

(b) COMPONENTE VERTICAL
  = PESO del volumen de agua que está encima de la superficie curva.

  Área de la sección transversal encima de la curva:
    - Rectángulo de 1.5 m de ancho × 3.0 m de alto (desde la superficie
      libre hasta el nivel donde empieza la curva)........ 1.5 × 3.0 = 4.500 m²
    - Área entre la línea horizontal a 3 m y el arco
      (= área de un cuarto de círculo)................. πR²/4 = 1.767 m²
                                                       ─────────────────
                                              TOTAL:            6.267 m²

  V = 6.267 × 4 = 25.068 m³
  F_V = γ V = 9790.4 × 25.068 = 245 419 N = 245.4 kN   (hacia ABAJO)

(c) RESULTANTE
  F_R = √(220.3² + 245.4²) = √(48 532 + 60 221) = √108 753 = 329.8 kN
  α = arctan(245.4/220.3) = arctan(1.1139) = 48.1° por debajo de la horizontal
```

**Verificación conceptual:** el agua está **encima** de la superficie curva, así
que `F_V` apunta hacia **abajo**. ✅ (Si la curva fuera cóncava hacia arriba con
agua debajo, `F_V` apuntaría hacia arriba y sería el peso de un volumen
*imaginario*.)

**Verificación del `F_V`:** el peso total de agua sobre esa franja de 1.5 m ×
4 m, si la pared fuera recta hasta 4.5 m, sería `9790.4 × (1.5 × 4.5 × 4) =
264 340 N`. Nuestro resultado (245 kN) es menor porque el cuarto de círculo
"recorta" volumen. ✅ Coherente.

</details>

---

## Problema 11 — Flotación y estabilidad

Un bloque de madera de 0.4 m × 0.4 m × 0.3 m con `SG = 0.6` flota en agua.
**(a)** ¿Cuánto se sumerge si flota con la dimensión de 0.3 m vertical?
**(b)** ¿Es estable en esa posición?
**(c)** ¿Y si flotara con una dimensión de 0.4 m vertical (cara de 0.4 × 0.3 en
el agua)?

<details>
<summary><b>Ver solución</b></summary>

**(a) Calado (con 0.3 m vertical)**
```
V_sum/V_tot = ρ_c/ρ_f = SG = 0.6
Como la sección horizontal es constante:  d = 0.6 × 0.3 = 0.18 m
→ se sumerge 18 cm; asoman 12 cm.
```

**(b) Estabilidad con 0.3 m vertical**
```
Área de flotación (la "huella" en el agua): 0.4 × 0.4 m
I₀ = (0.4)(0.4)³/12 = 0.4 × 0.064/12 = 2.1333×10⁻³ m⁴
V_sum = 0.4 × 0.4 × 0.18 = 0.0288 m³

I₀/V_sum = 2.1333×10⁻³/0.0288 = 0.07407 m

B (centro de flotación) está a d/2 = 0.09 m del fondo
G (centro de gravedad) está a 0.30/2 = 0.15 m del fondo
BG = 0.15 − 0.09 = 0.06 m       (G arriba de B → positivo)

GM = I₀/V_sum − BG = 0.07407 − 0.06 = +0.0141 m

GM > 0  →  ESTABLE  (pero apenas: solo 1.4 cm de margen)
```

**(c) Con 0.4 m vertical**
```
Calado: d = 0.6 × 0.4 = 0.24 m
Área de flotación: 0.4 × 0.3 m
Eje débil de balanceo → I₀ = (0.4)(0.3)³/12 = 0.4 × 0.027/12 = 9.0×10⁻⁴ m⁴
V_sum = 0.4 × 0.3 × 0.24 = 0.0288 m³

I₀/V_sum = 9.0×10⁻⁴/0.0288 = 0.03125 m

B a 0.24/2 = 0.12 m del fondo;  G a 0.40/2 = 0.20 m del fondo
BG = 0.08 m

GM = 0.03125 − 0.08 = −0.0488 m

GM < 0  →  INESTABLE:  se voltea hasta acostarse.
```

**Interpretación:** el mismo bloque es estable "acostado" e inestable "parado".
Las dos razones son:
1. Al pararlo, `G` sube y `B` no sube tanto → `BG` crece.
2. Al pararlo, la huella en el agua se hace más angosta → `I₀` cae drásticamente
   (¡al cubo del ancho!).

**Es el mismo principio que hace que una canoa sea inestable y una balsa no.**

</details>

---

# Unidad 3 — Ecuaciones fundamentales

## Problema 12 — Continuidad con cambio de densidad

Entra aire a un compresor por un ducto de 20 cm de diámetro a 100 kPa, 20 °C y
30 m/s. Sale por un ducto de 10 cm a 800 kPa y 200 °C (ambas presiones absolutas).
Determina el flujo másico y la velocidad de salida.

<details>
<summary><b>Ver solución</b></summary>

```
1) DENSIDADES (gas ideal)
  ρ₁ = P₁/(RT₁) = 100 000/(287 × 293.15) = 100 000/84 134 = 1.1886 kg/m³
  ρ₂ = P₂/(RT₂) = 800 000/(287 × 473.15) = 800 000/135 794 = 5.8912 kg/m³

2) ÁREAS
  A₁ = π(0.20)²/4 = 0.031416 m²
  A₂ = π(0.10)²/4 = 0.0078540 m²

3) FLUJO MÁSICO (se conserva)
  ṁ = ρ₁ A₁ V₁ = 1.1886 × 0.031416 × 30 = 1.1203 kg/s

4) VELOCIDAD DE SALIDA
  V₂ = ṁ/(ρ₂ A₂) = 1.1203/(5.8912 × 0.0078540)
     = 1.1203/0.046270 = 24.21 m/s
```

**⭐ Resultado sorprendente:** el área se redujo a la **cuarta parte**, pero la
velocidad **BAJÓ** de 30 a 24 m/s.

**¿Por qué?** Porque el flujo es **compresible**. La densidad se multiplicó por
`5.8912/1.1886 = 4.96`. Como `ṁ = ρAV = cte`:
```
V₂/V₁ = (ρ₁/ρ₂)(A₁/A₂) = (1/4.96)(4) = 0.807   →  V₂ = 24.2 m/s ✅
```

**Trampa evitada:** si hubieras usado `A₁V₁ = A₂V₂` (válida solo para
incompresible) habrías obtenido `V₂ = 120 m/s`, un error del 400 %.
**Verifica siempre si el flujo es incompresible antes de usar `A₁V₁ = A₂V₂`.**

</details>

---

## Problema 13 — Vaciado de un tanque

Un tanque cilíndrico de 2 m de diámetro contiene agua hasta 3 m de altura. Se
abre en el fondo un orificio de borde agudo de 5 cm de diámetro (`C_d = 0.61`).
Determina **(a)** el caudal inicial y **(b)** el tiempo para vaciarlo por completo.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: D_tanque = 2 m, D_orificio = 0.05 m, h₁ = 3 m, C_d = 0.61

ÁREAS
  A_t = π(2)²/4 = 3.1416 m²
  A_o = π(0.05)²/4 = 1.9635×10⁻³ m²

(a) CAUDAL INICIAL (Torricelli)
  V = √(2gh) = √(2 × 9.81 × 3) = √58.86 = 7.672 m/s
  Q = C_d A_o V = 0.61 × 1.9635×10⁻³ × 7.672 = 9.189×10⁻³ m³/s

  Q = 9.19 L/s

(b) TIEMPO DE VACIADO
  Balance de masa (NO permanente):
     A_t (dh/dt) = −C_d A_o √(2gh)

  Separando variables (EDO separable):
     dh/√h = −(C_d A_o √(2g)/A_t) dt

  Integrando de h₁ a h₂ = 0:

     t = (A_t/(C_d A_o)) · (2/√(2g)) · (√h₁ − √h₂)

     t = (3.1416/(0.61 × 1.9635×10⁻³)) × (2/√19.62) × (√3 − 0)
       = (3.1416/1.19773×10⁻³) × 0.45152 × 1.73205
       = 2623.0 × 0.78206
       = 2051 s

     t = 2051 s = 34.2 minutos
```

**Verificación por orden de magnitud:** el volumen total es
`3.1416 × 3 = 9.42 m³ = 9425 L`. Si el caudal fuera constante en su valor
inicial (9.19 L/s), tardaría `9425/9.19 = 1026 s`. Como el caudal **disminuye**
conforme baja el nivel, el tiempo real debe ser **mayor**. Y en efecto es
`2051 s ≈ 2 × 1026 s`. ✅

De hecho, el factor 2 es exacto: el caudal promedio es `(2/3)` del inicial…
integrando bien resulta el factor 2 que se ve en la fórmula.

</details>

---

## Problema 14 — Medidor de Venturi

En una tubería horizontal de 10 cm de diámetro que transporta agua a 20 °C hay un
venturi con garganta de 5 cm. Un manómetro diferencial de mercurio conectado
entre la entrada y la garganta marca 25 cm. Con `C_d = 0.98`, determina el caudal.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: D₁ = 0.10 m, D₂ = 0.05 m, h_Hg = 0.25 m, C_d = 0.98
       ρ_agua = 998, ρ_Hg = 13 560 kg/m³

1) RELACIÓN DE DIÁMETROS
  β = D₂/D₁ = 0.05/0.10 = 0.5
  β⁴ = 0.0625

2) CAÍDA DE PRESIÓN (manómetro diferencial)
  ΔP = (ρ_Hg − ρ_agua) g h = (13 560 − 998)(9.81)(0.25)
     = 12 562 × 2.4525 = 30 808 Pa = 30.8 kPa

3) ÁREA DE LA GARGANTA
  A₂ = π(0.05)²/4 = 1.9635×10⁻³ m²

4) CAUDAL
  Q = C_d A₂ √( 2ΔP/(ρ(1 − β⁴)) )
    = 0.98 × 1.9635×10⁻³ × √( 2 × 30 808/(998 × 0.9375) )
    = 0.98 × 1.9635×10⁻³ × √( 61 616/935.63 )
    = 0.98 × 1.9635×10⁻³ × √65.856
    = 0.98 × 1.9635×10⁻³ × 8.1152

  Q = 0.015616 m³/s = 15.6 L/s = 56.2 m³/h
```

**Verificación de velocidades:**
```
V₁ = Q/A₁ = 0.015616/7.854×10⁻³ = 1.99 m/s   (razonable para una tubería) ✅
V₂ = Q/A₂ = 0.015616/1.9635×10⁻³ = 7.95 m/s  (4× más rápido: (D₁/D₂)² = 4) ✅
```

**Verificación con Bernoulli directo:**
```
ΔP = ½ρ(V₂² − V₁²) = 0.5(998)(63.2 − 3.96) = 499 × 59.24 = 29 561 Pa
Comparado con 30 808 Pa medidos: la diferencia (4 %) es justamente la pérdida
que el coeficiente C_d = 0.98 contabiliza.  ✅
```

</details>

---

## Problema 15 — Sifón y límite de cavitación

Un sifón extrae agua a 20 °C de un depósito. El punto más alto del sifón está
4 m **arriba** de la superficie libre, y la descarga está 3 m **abajo** de ella.
Desprecia la fricción. Determina **(a)** la velocidad de descarga, **(b)** la
presión absoluta en el punto más alto y **(c)** la altura máxima teórica del
sifón antes de que cavite.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: z_alto = +4 m, z_salida = −3 m (respecto a la superficie libre)
       γ = 9790.4 N/m³, P_atm = 101 325 Pa, P_v(20 °C) = 2340 Pa

(a) VELOCIDAD DE DESCARGA
  Bernoulli entre la superficie libre (①) y la salida (②):
    P₁/γ + V₁²/2g + z₁ = P₂/γ + V₂²/2g + z₂
    0 + 0 + 0 = 0 + V₂²/2g + (−3)

  V₂ = √(2 × 9.81 × 3) = √58.86 = 7.672 m/s

  (Nota: la altura del sifón NO afecta la velocidad de salida, solo la
   diferencia de nivel entre la superficie libre y la descarga.)

(b) PRESIÓN EN EL PUNTO MÁS ALTO
  El diámetro es constante → V = 7.672 m/s en todo el sifón
  V²/2g = 58.86/19.62 = 3.00 m

  Bernoulli entre ① y el punto alto (③):
    0 + 0 + 0 = P₃/γ + 3.00 + 4
    P₃/γ = −7.00 m

  P₃ = −7.00 × 9790.4 = −68 533 Pa (manométrica)
  P₃,abs = 101 325 − 68 533 = 32 792 Pa = 32.8 kPa absolutos

  ¿Cavita?  32.8 kPa > P_v = 2.34 kPa   →   NO ✅

(c) ALTURA MÁXIMA TEÓRICA
  Cavita cuando P₃,abs = P_v:
    P₃,man = 2340 − 101 325 = −98 985 Pa
    P₃/γ = −98 985/9790.4 = −10.11 m

  De Bernoulli:  P₃/γ = −(z₃) − V²/2g
    −10.11 = −z₃ − 3.00
    z₃ = 7.11 m
```

**Resultado:** la altura máxima teórica del sifón es **7.11 m**.

**Interpretación:** la altura máxima **no** es la barométrica de 10.33 m, porque
parte de esa carga se gasta en darle velocidad al agua (`V²/2g = 3 m`). Y en la
práctica, con fricción y en una ciudad alta como CDMX (`P_atm/γ = 7.9 m`), el
límite real baja a **~4 m**. Por eso los sifones largos no funcionan.

</details>

---

## Problema 16 — Sistema de bombeo completo

Una bomba debe llevar 25 L/s de agua a 20 °C desde un cárcamo hasta un tanque
elevado 18 m arriba. La tubería es de acero comercial (`ε = 0.045 mm`) de 100 mm
de diámetro y 120 m de longitud. Accesorios: entrada de borde agudo (`K = 0.5`),
4 codos de 90° (`K = 0.9` c/u), una válvula de compuerta abierta (`K = 0.2`) y
salida al tanque (`K = 1.0`). La eficiencia de la bomba es 70 % y la del motor
90 %. Determina **(a)** la carga de la bomba, **(b)** la potencia eléctrica
consumida, **(c)** el costo anual operando 12 h/día a $3.00 MXN/kWh.

<details>
<summary><b>Ver solución</b></summary>

```
1) VELOCIDAD
  A = π(0.10)²/4 = 7.854×10⁻³ m²
  V = Q/A = 0.025/7.854×10⁻³ = 3.183 m/s          ✅ (dentro de 1.5–3 m/s, ok)

2) RÉGIMEN
  Re = VD/ν = 3.183 × 0.10/1.004×10⁻⁶ = 317 000    → TURBULENTO
  ε/D = 0.045/100 = 4.5×10⁻⁴

3) FACTOR DE FRICCIÓN (Colebrook, iteración de punto fijo)
  ε/(3.7D) = 4.5×10⁻⁴/3.7 = 1.2162×10⁻⁴

  Iter 1 (f₀ = 0.02, √f = 0.1414):
    2.51/(317 000 × 0.1414) = 5.600×10⁻⁵
    suma = 1.7762×10⁻⁴ ; log₁₀ = −3.7506 ; −2(−3.7506) = 7.5012
    f = 1/7.5012² = 0.017772

  Iter 2 (√f = 0.13331):
    2.51/(317 000 × 0.13331) = 5.939×10⁻⁵
    suma = 1.8101×10⁻⁴ ; log₁₀ = −3.7423 ; 7.4846
    f = 0.017851

  Iter 3 → f = 0.01785      ✅ CONVERGE

  (Verificación con Haaland: f = 0.01778 — diferencia 0.4 % ✅)

4) PÉRDIDAS
  V²/2g = 3.183²/19.62 = 10.131/19.62 = 0.5164 m
  f L/D = 0.01785 × 120/0.10 = 0.01785 × 1200 = 21.42
  ΣK_L = 0.5 + 4(0.9) + 0.2 + 1.0 = 5.30

  h_L = (21.42 + 5.30) × 0.5164 = 26.72 × 0.5164 = 13.80 m
     ├─ mayores: 21.42 × 0.5164 = 11.06 m  (80 %)
     └─ menores:  5.30 × 0.5164 =  2.74 m  (20 %)

5) (a) CARGA DE LA BOMBA
  Ecuación de energía (superficie del cárcamo → superficie del tanque):
    0 + 0 + 0 + h_b = 0 + 0 + 18 + 0 + 13.80

  h_b = 31.80 m

6) (b) POTENCIAS
  Ẇ_hidráulica = γ Q h_b = 9790.4 × 0.025 × 31.80 = 7783 W = 7.78 kW
  Ẇ_eje        = 7.783/0.70 = 11.12 kW = 14.9 HP  → motor comercial de 15 HP
  Ẇ_eléctrica  = 11.12/0.90 = 12.35 kW

7) (c) COSTO ANUAL
  Horas/año = 12 × 365 = 4380 h
  Energía = 12.35 × 4380 = 54 093 kWh/año
  Costo = 54 093 × 3.00 = $162 279 MXN/año
```

**Análisis de diseño:** las pérdidas (13.8 m) son el **43 %** de la carga total.
Si se usara tubería de 125 mm en vez de 100 mm:
```
A = 0.012272 m² ;  V = 0.025/0.012272 = 2.037 m/s
Re = 2.037 × 0.125/1.004×10⁻⁶ = 253 600 ;  ε/D = 3.6×10⁻⁴  →  f = 0.01764
V²/2g = 0.2115 m ;  f L/D = 0.01764 × (120/0.125) = 16.93
h_L = (16.93 + 5.30)(0.2115) = 4.70 m
h_b = 18 + 4.70 = 22.70 m
Ẇ_elec = 9790.4 × 0.025 × 22.70/(0.70 × 0.90) = 5556/0.63 = 8.82 kW
```
**Ahorro: 12.35 − 8.82 = 3.53 kW ≈ $46 400 MXN/año.** El sobrecosto del tubo más
grande se paga en poco más de un año. ⭐ **Este análisis es exactamente lo que se
pide en un proyecto integrador.**

</details>

---

## Problema 17 — Fuerza sobre un codo reductor (momentum)

Por un codo reductor de 90° fluyen 0.05 m³/s de agua. El diámetro de entrada es
15 cm y el de salida 8 cm. La presión manométrica a la entrada es 250 kPa. El
codo está en un plano horizontal. Despreciando el peso y las pérdidas, determina
la fuerza de anclaje necesaria.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: Q = 0.05 m³/s, D₁ = 0.15 m, D₂ = 0.08 m, P₁ = 250 kPa (man), ρ = 998

1) ÁREAS Y VELOCIDADES
  A₁ = π(0.15)²/4 = 0.0176715 m²  →  V₁ = 0.05/0.0176715 = 2.830 m/s
  A₂ = π(0.08)²/4 = 5.0265×10⁻³ m² →  V₂ = 0.05/5.0265×10⁻³ = 9.947 m/s

2) FLUJO MÁSICO
  ṁ = ρQ = 998 × 0.05 = 49.9 kg/s

3) PRESIÓN DE SALIDA (Bernoulli, misma elevación, sin pérdidas)
  P₂ = P₁ + ½ρ(V₁² − V₂²) = 250 000 + 0.5(998)(8.009 − 98.943)
     = 250 000 + 499(−90.934) = 250 000 − 45 376
  P₂ = 204 624 Pa (man) = 204.6 kPa

4) VOLUMEN DE CONTROL Y EJES
  Entrada en dirección +x ; salida en dirección +y
  R_x, R_y = fuerzas que el anclaje ejerce SOBRE el volumen de control

5) MOMENTUM EN x
  ΣF_x = ṁ(V₂ₓ − V₁ₓ) = 49.9(0 − 2.830) = −141.2 N
  ΣF_x = P₁A₁ + R_x                      (P₁ empuja el VC hacia +x)
  250 000(0.0176715) + R_x = −141.2
  4417.9 + R_x = −141.2
  R_x = −4559 N                          (apunta hacia −x)

6) MOMENTUM EN y
  ΣF_y = ṁ(V₂ᵧ − V₁ᵧ) = 49.9(9.947 − 0) = +496.4 N
  ΣF_y = −P₂A₂ + R_y                     (P₂ empuja el VC hacia −y)
  −204 624(5.0265×10⁻³) + R_y = 496.4
  −1028.5 + R_y = 496.4
  R_y = +1525 N                          (apunta hacia +y)

7) RESULTANTE
  R = √(4559² + 1525²) = √(20 784 500 + 2 325 600) = √23 110 100 = 4808 N
  θ = arctan(1525/4559) = 18.5° respecto al eje −x
```

**Resultado:** el anclaje debe soportar **4.81 kN ≈ 490 kgf**.

**Interpretación:** casi media tonelada de fuerza en un codo de 6 pulgadas. La
mayor parte (4418 N) viene de la **presión**, no del cambio de cantidad de
movimiento (141 N). **Por eso las fuerzas de anclaje están dominadas por la
presión en sistemas de baja velocidad y alta presión.**

**Trampa evitada:** usar presión **absoluta** habría dado fuerzas mucho mayores e
incorrectas. Se usa **manométrica** porque la atmósfera empuja el codo por fuera
y se cancela.

</details>

---

## Problema 18 — Chorro sobre un álabe

Un chorro de agua de 3 cm de diámetro y 25 m/s incide sobre un álabe que lo
desvía 150°. Determina **(a)** la fuerza si el álabe está fijo, **(b)** la fuerza
y la potencia si el álabe se mueve a 10 m/s en la dirección del chorro, y
**(c)** la potencia máxima alcanzable y a qué velocidad del álabe.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: D = 0.03 m, V = 25 m/s, θ = 150°, ρ = 998 kg/m³
  A = π(0.03)²/4 = 7.0686×10⁻⁴ m²
  1 − cos 150° = 1 − (−0.86603) = 1.86603

(a) ÁLABE FIJO
  ṁ = ρAV = 998 × 7.0686×10⁻⁴ × 25 = 17.636 kg/s
  F_x = ṁ V (1 − cos θ) = 17.636 × 25 × 1.86603 = 822.7 N

(b) ÁLABE MÓVIL a u = 10 m/s
  Velocidad RELATIVA:  V_r = V − u = 25 − 10 = 15 m/s
  Flujo másico que "alcanza" al álabe:  ṁ = ρA(V − u) = 998 × 7.0686×10⁻⁴ × 15
                                          = 10.582 kg/s
  F_x = ṁ V_r (1 − cos θ) = 10.582 × 15 × 1.86603 = 296.2 N
  Ẇ = F_x · u = 296.2 × 10 = 2962 W = 2.96 kW

(c) POTENCIA MÁXIMA
  Ẇ(u) = ρA(V − u)²(1 − cos θ) u
  dẆ/du = 0  →  u_óptima = V/3 = 25/3 = 8.333 m/s

  F = 998 × 7.0686×10⁻⁴ × (25 − 8.333)² × 1.86603
    = 0.70545 × 277.78 × 1.86603 = 365.7 N
  Ẇ_max = 365.7 × 8.333 = 3048 W = 3.05 kW
```

**Verificación:** `2.96 kW < 3.05 kW` ✅ — el punto de operación en (b) está cerca
del óptimo, por eso la diferencia es pequeña.

**Interpretación:**
- Con el álabe **fijo** la fuerza es máxima (822 N) pero la potencia es **CERO**
  (no hay desplazamiento). ⭐ Es el caso de una turbina frenada.
- Con el álabe **moviéndose a `V`** (25 m/s) la fuerza sería cero (el chorro no
  lo alcanza) y la potencia también cero.
- **El óptimo está en medio: `u = V/3`.**
- Si el álabe desviara 180° (`1 − cos 180° = 2`), la fuerza sería 10 % mayor. Por
  eso los cangilones Pelton usan ~165° (no 180°, para que el agua saliente no
  golpee al siguiente cangilón).

</details>

---

# Unidad 4 — Análisis dimensional y semejanza

## Problema 19 — Teorema Pi de Buckingham

La potencia `Ẇ` requerida por un agitador de tanque depende del diámetro del
impulsor `D`, la velocidad de rotación `N`, la densidad `ρ` y la viscosidad `μ`
del fluido. Determina los grupos adimensionales que gobiernan el fenómeno.

<details>
<summary><b>Ver solución</b></summary>

```
PASO 1 — VARIABLES
  Ẇ, D, N, ρ, μ          →  n = 5

PASO 2 — DIMENSIONES
  Ẇ  →  M L² T⁻³
  D  →  L
  N  →  T⁻¹                (revoluciones por segundo; "rev" es adimensional)
  ρ  →  M L⁻³
  μ  →  M L⁻¹ T⁻¹
                           →  k = 3  (M, L, T)

PASO 3 — NÚMERO DE GRUPOS
  j = n − k = 5 − 3 = 2

PASO 4 — VARIABLES REPETIDAS
  Elegimos: D (geometría), N (cinemática), ρ (propiedad)
  ✔ Contienen M, L y T entre las tres
  ✔ No forman un adimensional entre ellas
  ✔ No incluyen la incógnita (Ẇ)
  Restantes: Ẇ y μ

PASO 5 — FORMAR LOS GRUPOS

  Π₁ = D^a N^b ρ^c Ẇ
     L^a (T⁻¹)^b (M L⁻³)^c (M L² T⁻³) = M⁰ L⁰ T⁰
     M:  c + 1 = 0            →  c = −1
     T:  −b − 3 = 0           →  b = −3
     L:  a − 3c + 2 = 0  →  a + 3 + 2 = 0   →  a = −5

     Π₁ = Ẇ/(ρ N³ D⁵)     ← NÚMERO DE POTENCIA (Po)

  Π₂ = D^a N^b ρ^c μ
     L^a (T⁻¹)^b (M L⁻³)^c (M L⁻¹ T⁻¹) = M⁰ L⁰ T⁰
     M:  c + 1 = 0            →  c = −1
     T:  −b − 1 = 0           →  b = −1
     L:  a − 3c − 1 = 0  →  a + 3 − 1 = 0   →  a = −2

     Π₂ = μ/(ρ N D²)      → invertimos:  ρ N D²/μ = Re  (Reynolds del agitador)

RESULTADO:
     Po = Ẇ/(ρN³D⁵) = f( Re ) = f( ρND²/μ )
```

**Interpretación:** de **5 variables** a **una sola curva** `Po` vs `Re`. Esa
curva, medida una vez para cada tipo de impulsor (turbina Rushton, hélice
marina, ancla), se publica en manuales y sirve para **cualquier tanque, fluido y
velocidad**.

**Verificación dimensional de `Po`:**
```
[Ẇ]/([ρ][N³][D⁵]) = (M L²T⁻³)/((ML⁻³)(T⁻³)(L⁵)) = (M L²T⁻³)/(M L² T⁻³) = 1 ✅
```

**Consecuencia práctica:** para `Re` alto (turbulento), `Po` es **constante**.
Entonces `Ẇ ∝ N³D⁵`: duplicar la velocidad del agitador multiplica la potencia
por **8**; duplicar el diámetro, por **32**.

</details>

---

## Problema 20 — Semejanza con Froude (modelo de vertedor)

Se construye un modelo a escala 1:25 de un vertedor de una presa. El prototipo
descargará 400 m³/s.
**(a)** ¿Qué caudal debe circular por el modelo?
**(b)** Si la fuerza medida sobre una compuerta del modelo es de 90 N, ¿cuál será
la fuerza en el prototipo?
**(c)** ¿Por qué no se usa semejanza de Reynolds?

<details>
<summary><b>Ver solución</b></summary>

```
Escala:  L_r = L_m/L_p = 1/25
Mismo fluido (agua) en modelo y prototipo:  ρ_m = ρ_p

(a) CAUDAL
  Como hay SUPERFICIE LIBRE, domina la GRAVEDAD → semejanza de FROUDE:
     Fr_m = Fr_p    →    V_m/√(g L_m) = V_p/√(g L_p)
     V_r = V_m/V_p = √(L_r) = √(1/25) = 1/5

  Q = V·A ∝ V L²:
     Q_r = V_r · L_r² = (1/5)(1/625) = 1/3125

     [equivalente:  Q_r = L_r^(5/2) = (1/25)^2.5 = 1/3125]

  Q_m = 400/3125 = 0.128 m³/s = 128 L/s          ✅ perfectamente manejable

(b) FUERZA
  F ∝ ρ V² L²:
     F_r = ρ_r · V_r² · L_r² = 1 × (1/25) × (1/625) = 1/15 625

     [equivalente, con Froude y mismo fluido:  F_r = L_r³]

  F_p = 90 × 15 625 = 1 406 250 N = 1406 kN ≈ 143 toneladas

(c) ¿POR QUÉ NO REYNOLDS?
  Con Reynolds:  V_m = V_p (L_p/L_m)(ν_m/ν_p) = 25 V_p       (mismo fluido)
  Con Froude:    V_m = V_p/5

  Son INCOMPATIBLES (difieren por un factor de 125).

  Se elige FROUDE porque en un vertedor el fenómeno dominante es la
  interacción entre INERCIA y GRAVEDAD (formación de la lámina vertiente,
  resalto hidráulico, altura de la superficie libre). Los efectos viscosos
  son secundarios porque el Re es muy alto en ambos casos (flujo
  completamente turbulento), donde los coeficientes ya no dependen de Re.
```

**⚠️ Precaución del modelista:** hay que verificar que el modelo tenga
`Re > 10⁴` y `We > 120`; si el modelo es demasiado pequeño, la **tensión
superficial** y la **viscosidad** empiezan a distorsionar la lámina de agua y
los resultados dejan de escalar. Por eso los modelos hidráulicos de presas son
grandes (a veces ocupan naves de 50 m).

</details>

---

# Unidad 5 — Flujo en tuberías

## Problema 21 — Tipo 1: hallar la pérdida de carga (flujo laminar)

Aceite SAE 10 (`ρ = 870 kg/m³`, `ν = 1.0×10⁻⁴ m²/s`) fluye a 0.008 m³/s por una
tubería de 5 cm de diámetro y 50 m de longitud. Determina la pérdida de carga y
la caída de presión.

<details>
<summary><b>Ver solución</b></summary>

```
1) VELOCIDAD
  A = π(0.05)²/4 = 1.9635×10⁻³ m²
  V = Q/A = 0.008/1.9635×10⁻³ = 4.074 m/s

2) RÉGIMEN
  Re = VD/ν = 4.074 × 0.05/1.0×10⁻⁴ = 2037

  Re = 2037 < 2300   →   ⭐ FLUJO LAMINAR

3) FACTOR DE FRICCIÓN (exacto en laminar; la rugosidad NO importa)
  f = 64/Re = 64/2037 = 0.03142

4) PÉRDIDA DE CARGA (Darcy–Weisbach)
  V²/2g = 4.074²/19.62 = 16.598/19.62 = 0.8460 m
  h_L = f (L/D)(V²/2g) = 0.03142 × (50/0.05) × 0.8460
      = 0.03142 × 1000 × 0.8460
  h_L = 26.58 m de columna de aceite

5) CAÍDA DE PRESIÓN
  ΔP = ρ g h_L = 870 × 9.81 × 26.58 = 8534.7 × 26.58 = 226 861 Pa

  ΔP = 226.9 kPa = 2.27 bar = 32.9 psi
```

**Verificación con Hagen–Poiseuille** (independiente de Darcy–Weisbach):
```
μ = ρν = 870 × 1.0×10⁻⁴ = 0.087 Pa·s
ΔP = 128 μ L Q/(π D⁴) = 128(0.087)(50)(0.008)/(π × 0.05⁴)
   = 4.4544/(1.9635×10⁻⁵) = 226 858 Pa      ✅ COINCIDE
```

**Interpretación:** 227 kPa perdidos en solo 50 m. El aceite viscoso es caro de
bombear. Con agua a la misma velocidad, en tubo de acero comercial
(`Re = 202 900`, `ε/D = 9×10⁻⁴`, `f = 0.0206`):
```
h_L = 0.0206 × 1000 × 0.846 = 17.4 m  →  ΔP = 998 × 9.81 × 17.4 = 171 kPa
```
Menos caída de presión **aun teniendo mayor densidad**, porque el régimen
turbulento con `f = 0.021` disipa menos que el laminar con `f = 0.031`.
**La viscosidad importa muchísimo.**

**Ojo:** el `Re = 2037` está peligrosamente cerca de 2300. Un ligero aumento de
caudal o de temperatura del aceite lo pasaría a transición, donde el
comportamiento es impredecible. **En diseño hay que evitar operar cerca de 2300.**

</details>

---

## Problema 22 — Tipo 2: hallar el caudal (tuberías en serie)

Agua a 20 °C fluye desde un depósito A hasta otro B situado 15 m más abajo. La
línea consta de 30 m de tubería de 5 cm seguidos de 60 m de tubería de 8 cm,
ambas de acero comercial (`ε = 0.045 mm`). Hay entrada de borde agudo
(`K = 0.5`), una expansión brusca y salida al depósito (`K = 1.0`). Determina el
caudal.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: Δz = 15 m, L₁ = 30 m, D₁ = 0.05 m, L₂ = 60 m, D₂ = 0.08 m
       ν = 1.004×10⁻⁶ m²/s

1) ÁREAS Y RELACIÓN DE VELOCIDADES
  A₁ = 1.9635×10⁻³ m² ;  A₂ = 5.0265×10⁻³ m²
  A₁/A₂ = 0.39063
  Continuidad:  V₂ = V₁ (A₁/A₂) = 0.39063 V₁       →  V₂² = 0.15259 V₁²

2) COEFICIENTE DE LA EXPANSIÓN BRUSCA (referido a V₁)
  K_exp = (1 − A₁/A₂)² = (1 − 0.39063)² = (0.60937)² = 0.37133

3) ECUACIÓN DE ENERGÍA (superficie A → superficie B)
  Δz = [f₁(L₁/D₁) + K_ent + K_exp](V₁²/2g) + [f₂(L₂/D₂) + K_sal](V₂²/2g)

  15 = [600 f₁ + 0.5 + 0.37133](V₁²/2g) + [750 f₂ + 1.0](0.15259 V₁²/2g)
  15 = [600 f₁ + 114.44 f₂ + 1.0239](V₁²/2g)

4) ITERACIÓN 1 — suponemos f₁ = f₂ = 0.02
  corchete = 12 + 2.289 + 1.024 = 15.313
  V₁² = 15 × 19.62/15.313 = 294.3/15.313 = 19.22   →  V₁ = 4.384 m/s

  Re₁ = 4.384 × 0.05/1.004×10⁻⁶ = 218 300 ;  ε/D₁ = 9.0×10⁻⁴
  V₂ = 1.713 m/s ; Re₂ = 136 500 ;  ε/D₂ = 5.625×10⁻⁴

  Colebrook:  f₁ = 0.02053 ;  f₂ = 0.01985

5) ITERACIÓN 2
  corchete = 600(0.02053) + 114.44(0.01985) + 1.0239
           = 12.318 + 2.272 + 1.024 = 15.614
  V₁² = 294.3/15.614 = 18.849   →  V₁ = 4.342 m/s

  Re₁ = 216 200 → f₁ = 0.02054 ;  Re₂ = 135 100 → f₂ = 0.01986
                                                    ✅ CONVERGIÓ

6) CAUDAL
  Q = V₁ A₁ = 4.342 × 1.9635×10⁻³ = 8.525×10⁻³ m³/s

  Q = 8.53 L/s = 30.7 m³/h
```

**Verificación del balance de energía:**
```
V₁²/2g = 18.849/19.62 = 0.9607 m ;  V₂²/2g = 0.1466 m

h_fricción₁ = 600(0.02054)(0.9607) = 11.84 m
h_entrada   = 0.5(0.9607)          =  0.48 m
h_expansión = 0.37133(0.9607)      =  0.36 m
h_fricción₂ = 750(0.01986)(0.1466) =  2.18 m
h_salida    = 1.0(0.1466)          =  0.15 m
                                     ───────
                             TOTAL:  15.01 m  ≈ 15 m  ✅
```

**Interpretación:** el tramo angosto de 30 m consume **11.8 m** de los 15 m
disponibles (79 %), mientras que el tramo ancho de 60 m —el doble de largo—
consume solo 2.2 m. **El diámetro domina sobre la longitud.** Si todo el tramo
fuera de 8 cm, el caudal sería mucho mayor.

</details>

---

## Problema 23 — Tuberías en paralelo

Dos tuberías de acero comercial conectan los mismos dos puntos. La tubería A mide
100 m de longitud y 10 cm de diámetro; la B, 150 m y 15 cm. El caudal total de
agua a 20 °C es de 60 L/s. Determina cómo se reparte el caudal y la pérdida de
carga entre los dos puntos.

<details>
<summary><b>Ver solución</b></summary>

```
CONCEPTO CLAVE: en paralelo,  h_L,A = h_L,B  (ambas van del mismo nodo al mismo
nodo) y  Q_A + Q_B = Q_total.

RESISTENCIA HIDRÁULICA:   h_L = K Q²   con   K = 8 f L/(π² g D⁵)
  π² g = 9.8696 × 9.81 = 96.82

  K_A = 8 f_A (100)/(96.82 × 0.10⁵) = 800 f_A/(9.682×10⁻⁴) = 826 273 f_A
  K_B = 8 f_B (150)/(96.82 × 0.15⁵) = 1200 f_B/(7.3524×10⁻³) = 163 213 f_B

ITERACIÓN 1 — suponemos f_A = f_B = 0.02
  K_A = 16 525 ;  K_B = 3264
  h_L igual:  K_A Q_A² = K_B Q_B²   →   Q_A/Q_B = √(K_B/K_A) = √0.1975 = 0.4445
  Con Q_A + Q_B = 0.060:
     Q_B = 0.060/1.4445 = 0.04154 m³/s ;  Q_A = 0.01846 m³/s

  V_A = 0.01846/7.854×10⁻³ = 2.351 m/s → Re_A = 234 100 ; ε/D_A = 4.5×10⁻⁴
  V_B = 0.04154/0.0176715 = 2.351 m/s → Re_B = 351 200 ; ε/D_B = 3.0×10⁻⁴

  Colebrook:  f_A = 0.01829 ;  f_B = 0.01673

ITERACIÓN 2
  K_A = 826 273 × 0.018344 = 15 157
  K_B = 163 213 × 0.016712 =  2728
  Q_A/Q_B = √(2728/15 157) = √0.17995 = 0.42421
  Q_B = 0.060/1.42421 = 0.042129 m³/s ;  Q_A = 0.017871 m³/s

  V_A = 2.275 m/s → Re_A = 226 640 → f_A = 0.018344
  V_B = 2.384 m/s → Re_B = 356 170 → f_B = 0.016712     ✅ CONVERGIÓ

RESULTADOS
  Q_A = 17.9 L/s   (30 % del total)
  Q_B = 42.1 L/s   (70 % del total)

  h_L = K_A Q_A² = 15 157 × (0.017871)² = 15 157 × 3.1938×10⁻⁴ = 4.84 m
  h_L = K_B Q_B² =  2728 × (0.042129)² =  2728 × 1.77485×10⁻³ = 4.84 m   ✅
```

**Interpretación:**
- La tubería B, aunque es **50 % más larga**, lleva **2.35 veces más caudal**,
  porque su diámetro es 50 % mayor y `h_L ∝ 1/D⁵`.
- Ambas tienen prácticamente la **misma velocidad** (2.3 m/s). No es coincidencia:
  cuando `f` es parecido, la condición de igual `h_L` con `L/D` similar tiende a
  igualar velocidades.
- **Verificación clave:** las dos ramas dan `h_L = 4.84 m`. Si no coinciden, hay
  un error. ✅

**Trampa evitada:** el error más común es sumar las pérdidas de las dos ramas.
**En paralelo la pérdida NO se suma: es la MISMA.**

</details>

---

## Problema 24 — Tipo 3: hallar el diámetro

Se requiere transportar 40 L/s de agua a 20 °C a través de 500 m de tubería de
acero comercial, con una pérdida de carga máxima de 10 m. Determina el diámetro
requerido y selecciona el diámetro comercial.

<details>
<summary><b>Ver solución</b></summary>

**Método 1 — Fórmula explícita de Swamee–Jain**

```
D = 0.66 [ ε^1.25 (L Q²/(g h_L))^4.75 + ν Q^9.4 (L/(g h_L))^5.2 ]^0.04

DATOS: ε = 4.5×10⁻⁵ m, L = 500 m, Q = 0.040 m³/s, h_L = 10 m,
       ν = 1.004×10⁻⁶ m²/s, g h_L = 98.1

TÉRMINO 1:
  ε^1.25 = (4.5×10⁻⁵)^1.25 = 3.679×10⁻⁶
  L Q²/(g h_L) = 500(0.0016)/98.1 = 8.1549×10⁻³
  (8.1549×10⁻³)^4.75 = 1.1938×10⁻¹⁰
  T₁ = 3.679×10⁻⁶ × 1.1938×10⁻¹⁰ = 4.392×10⁻¹⁶

TÉRMINO 2:
  Q^9.4 = 0.04^9.4 = 7.222×10⁻¹⁴
  (L/(g h_L))^5.2 = (5.0968)^5.2 = 4770
  T₂ = 1.004×10⁻⁶ × 7.222×10⁻¹⁴ × 4770 = 3.459×10⁻¹⁶

SUMA = 7.851×10⁻¹⁶
(7.851×10⁻¹⁶)^0.04 = 0.24875

D = 0.66 × 0.24875 = 0.1642 m = 164 mm
```

**Método 2 — Verificación por iteración**

```
Con D = 0.164 m:
  A = π(0.164)²/4 = 0.021124 m²
  V = 0.040/0.021124 = 1.894 m/s
  Re = 1.894 × 0.164/1.004×10⁻⁶ = 309 300
  ε/D = 4.5×10⁻⁵/0.164 = 2.744×10⁻⁴
  Colebrook → f = 0.01675
  h_L = 0.01675 × (500/0.1642) × (1.889²/19.62)
      = 0.01675 × 3045.1 × 0.18185 = 9.27 m   ✅ < 10 m
```

**SELECCIÓN DEL DIÁMETRO COMERCIAL (acero cédula 40)**

```
6" → D_int = 154.1 mm    (menor que 164 → hay que verificar)
8" → D_int = 202.7 mm

VERIFICACIÓN CON 6" (154.1 mm):
  A = 0.018653 m² ; V = 2.144 m/s ; Re = 329 100 ; ε/D = 2.920×10⁻⁴
  f = 0.01677
  h_L = 0.01677 × (500/0.1541) × (2.144²/19.62)
      = 0.01677 × 3244.6 × 0.23438 = 12.75 m     ❌ EXCEDE los 10 m

VERIFICACIÓN CON 8" (202.7 mm):
  A = 0.032271 m² ; V = 1.239 m/s ; Re = 250 200 ; ε/D = 2.220×10⁻⁴
  f = 0.01676
  h_L = 0.01676 × (500/0.2027) × (1.239²/19.62)
      = 0.01676 × 2466.7 × 0.07826 = 3.24 m      ✅ CUMPLE con holgura
```

**RESULTADO: tubería de 8" (DN 200).**

**Discusión de ingeniería** (esto es lo que distingue una buena respuesta):

Los diámetros comerciales dan un salto grande entre 6" y 8". Las opciones son:

| Opción | `h_L` | `V` | Comentario |
|---|---|---|---|
| **6"** | 12.75 m | 2.14 m/s | Excede la especificación en 27 %. Viable **solo** si los 10 m eran una meta blanda. Tubería más barata; bomba más cara de operar. |
| **8"** | 3.24 m | 1.24 m/s | Cumple sobradamente. Tubo más caro, pero **ahorra 9.5 m de carga de bomba durante toda la vida útil**. |

**Análisis económico rápido:** los 9.5 m de diferencia, con `Q = 40 L/s` y
`η_total = 0.63`, representan `9790.4 × 0.040 × 9.5/0.63 = 5905 W ≈ 5.9 kW`.
Operando 8 h/día × 300 días a $3/kWh: **$42 500 MXN/año de ahorro** con el tubo
de 8". El sobrecosto del tubo se recupera en 1–2 años. ⭐ **Se elige 8".**

</details>

---

# Unidad 6 — Flujo externo

## Problema 25 — Capa límite sobre placa plana

Una placa plana de 1.5 m de largo y 0.8 m de ancho está sumergida en una
corriente de agua a 20 °C con velocidad de 2 m/s, paralela a la placa. Determina
**(a)** dónde ocurre la transición a turbulento, **(b)** el espesor de la capa
límite al final de la placa y **(c)** la fuerza de arrastre total (ambas caras).

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: L = 1.5 m, b = 0.8 m, V∞ = 2 m/s, ρ = 998 kg/m³, ν = 1.004×10⁻⁶ m²/s

(a) PUNTO DE TRANSICIÓN
  Re_x,crítico = 5×10⁵
  x_cr = Re_cr · ν/V∞ = 5×10⁵ × 1.004×10⁻⁶/2 = 0.251 m

  → laminar los primeros 25.1 cm, turbulenta el resto (83 % de la placa)

(b) ESPESOR AL FINAL (x = L = 1.5 m)
  Re_L = V∞ L/ν = 2 × 1.5/1.004×10⁻⁶ = 2.988×10⁶     → turbulenta
  Re_L^(1/5) = (2.988×10⁶)^0.2 = 19.73

  δ = 0.38 L/Re_L^(1/5) = 0.38 × 1.5/19.73 = 0.0289 m = 2.89 cm

  Comparación (si fuera laminar en toda la placa):
    δ = 4.91 L/√Re_L = 4.91(1.5)/1728.6 = 0.00426 m = 0.43 cm
  → la capa turbulenta es casi 7 veces más gruesa. ✅ Coherente.

(c) ARRASTRE (con transición)
  C_D = 0.074/Re_L^(1/5) − 1742/Re_L
      = 0.074/19.73 − 1742/2.988×10⁶
      = 0.0037506 − 0.00058299
      = 0.0031676

  A = 2 caras × 1.5 × 0.8 = 2.4 m²
  q = ½ρV∞² = 0.5 × 998 × 4 = 1996 Pa

  F_D = C_D · q · A = 0.0031676 × 1996 × 2.4 = 15.17 N
```

**Verificación de órdenes de magnitud:** el esfuerzo cortante promedio es
`F_D/A = 15.17/2.4 = 6.32 Pa`. Comparado con la presión dinámica (1996 Pa), es
el **0.32 %** — coherente con `C_D ≈ 0.0032`. ✅

**Interpretación:** 15 N de arrastre sobre 2.4 m². Muy poco, porque es
**arrastre puramente de fricción** (la placa es paralela al flujo, no obstruye
nada). Si la misma placa se pusiera **perpendicular** al flujo (`C_D ≈ 1.1`,
área frontal `1.5 × 0.8 = 1.2 m²`):
```
F_D = 1.1 × 1996 × 1.2 = 2635 N
```
**¡174 veces más!** Ahí está toda la diferencia entre arrastre de fricción y de
presión.

</details>

---

## Problema 26 — Arrastre de un vehículo y velocidad terminal

**(a)** Un automóvil con `C_D = 0.32` y área frontal 2.1 m² circula a 100 km/h en
aire a 25 °C (`ρ = 1.184 kg/m³`). Determina la fuerza de arrastre y la potencia
necesaria para vencerla. Repite a 140 km/h.

**(b)** Determina la velocidad terminal de una esfera de acero
(`ρ_s = 7850 kg/m³`) de 5 mm de diámetro cayendo en glicerina
(`ρ_f = 1260 kg/m³`, `μ = 1.49 Pa·s`).

<details>
<summary><b>Ver solución</b></summary>

**(a) Automóvil**

```
A 100 km/h = 27.778 m/s:
  q = ½ρV² = 0.5 × 1.184 × 27.778² = 0.592 × 771.62 = 456.80 Pa
  F_D = C_D q A = 0.32 × 456.80 × 2.1 = 306.97 N
  Ẇ = F_D V = 306.97 × 27.778 = 8527 W = 8.53 kW = 11.4 HP

A 140 km/h = 38.889 m/s:
  q = 0.592 × 1512.35 = 895.31 Pa
  F_D = 0.32 × 895.31 × 2.1 = 601.65 N
  Ẇ = 601.65 × 38.889 = 23 397 W = 23.40 kW = 31.4 HP
```

**Verificación de la ley de escalamiento:**
```
Fuerza:   (140/100)² = 1.96  →  306.97 × 1.96 = 601.7 N   ✅
Potencia: (140/100)³ = 2.744 →  8.527 × 2.744 = 23.40 kW  ✅
```

**⭐ Interpretación:** aumentar la velocidad **40 %** casi **triplica** la
potencia aerodinámica. Por eso el consumo de combustible se dispara en carretera
a alta velocidad, y por eso los límites de velocidad ahorran combustible.

**(b) Velocidad terminal en glicerina**

```
Suponemos régimen de Stokes (Re < 1) y verificamos después:

  V_t = g D²(ρ_s − ρ_f)/(18 μ)
      = 9.81 × (0.005)² × (7850 − 1260)/(18 × 1.49)
      = 9.81 × 2.5×10⁻⁵ × 6590/26.82
      = 2.4525×10⁻⁴ × 6590/26.82
      = 1.6162/26.82
  V_t = 0.06026 m/s = 6.03 cm/s

VERIFICACIÓN DE LA HIPÓTESIS:
  Re = ρ_f V_t D/μ = 1260 × 0.06026 × 0.005/1.49 = 0.37964/1.49 = 0.255

  Re = 0.255 < 1     ✅ el régimen de Stokes es válido
```

**Interpretación:** la esfera cae a solo 6 cm/s. **Este es exactamente el
principio del viscosímetro de caída de bola:** midiendo el tiempo que tarda una
esfera en recorrer una distancia conocida se obtiene `μ`:
```
μ = g D²(ρ_s − ρ_f)/(18 V_t)
```

</details>

---

# Unidad 7 — Turbomaquinaria

## Problema 27 — Punto de operación y estrangulamiento vs VFD

Una bomba tiene la curva `H = 45 − 3500 Q²` (con `H` en metros y `Q` en m³/s). El
sistema tiene una carga estática de 20 m y una curva de pérdidas `h_L = 1200 Q²`.
La eficiencia de la bomba es 75 %.

**(a)** Determina el punto de operación y la potencia al eje.
**(b)** Se cierra parcialmente una válvula, subiendo la constante del sistema a
`K = 3000`. Determina el nuevo punto de operación y la potencia.
**(c)** Para obtener ese mismo caudal reducido, ¿cuánta potencia se necesitaría
usando un variador de frecuencia en vez de estrangular? ¿Cuál es el ahorro?

<details>
<summary><b>Ver solución</b></summary>

**(a) Punto de operación original**
```
Curva de la bomba:    H = 45 − 3500 Q²
Curva del sistema:    H = 20 + 1200 Q²

Igualando:
  45 − 3500 Q² = 20 + 1200 Q²
  25 = 4700 Q²
  Q² = 5.3191×10⁻³   →   Q = 0.07293 m³/s = 72.9 L/s

  H = 20 + 1200(5.3191×10⁻³) = 20 + 6.38 = 26.38 m
  Verificación:  45 − 3500(5.3191×10⁻³) = 45 − 18.62 = 26.38 m   ✅

POTENCIA
  Ẇ_hidr = γ Q H = 9790.4 × 0.07293 × 26.38 = 18 835 W = 18.84 kW
  Ẇ_eje  = 18.84/0.75 = 25.12 kW  = 33.7 HP   → motor de 40 HP
```

**(b) Estrangulando la válvula (K = 3000)**
```
  45 − 3500 Q² = 20 + 3000 Q²
  25 = 6500 Q²
  Q = 0.06202 m³/s = 62.0 L/s          (−15 % de caudal)

  H = 45 − 3500(3.8462×10⁻³) = 45 − 13.46 = 31.54 m    (¡SUBIÓ!)

  Ẇ_hidr = 9790.4 × 0.06202 × 31.54 = 19 151 W = 19.15 kW
  Ẇ_eje  = 19.15/0.75 = 25.53 kW
```

> ⚠️ **¡La potencia SUBIÓ!** (de 25.12 a 25.53 kW) a pesar de que el caudal bajó
> 15 %. La bomba trabaja a mayor carga, y toda la carga extra la **quema la
> válvula como calor**. Estrangular NO ahorra energía.

**(c) Con variador de frecuencia (VFD)**
```
Al reducir la velocidad al factor s = N₂/N₁, la curva de la bomba se transforma:
   H = 45 s² − 3500 Q²        (porque H ∝ N² y Q ∝ N)

Sistema ORIGINAL (válvula abierta, K = 1200), buscamos Q = 0.06202 m³/s:

  45 s² − 3500(0.06202)² = 20 + 1200(0.06202)²
  45 s² − 13.46 = 20 + 4.615
  45 s² = 38.08   →   s² = 0.84613   →   s = 0.9199

  N₂ = 0.9199 × N₁     (por ejemplo, de 1750 rpm a 1610 rpm)
  H = 24.62 m          (mucho menor que 31.54 m: no hay válvula quemando carga)

  Ẇ_hidr = 9790.4 × 0.06202 × 24.62 = 14 947 W = 14.95 kW
  Ẇ_eje  = 14.95/0.75 = 19.93 kW
```

**COMPARACIÓN**

| Método | `Q` [L/s] | `H` [m] | `Ẇ_eje` [kW] |
|---|---|---|---|
| Original (sin regular) | 72.9 | 26.38 | 25.12 |
| **Estrangulando** | 62.0 | 31.54 | **25.53** |
| **VFD** | 62.0 | 24.62 | **19.93** |

```
AHORRO CON VFD: 25.53 − 19.93 = 5.60 kW  =  22 % menos energía

Operando 16 h/día × 350 días a $3.00 MXN/kWh:
  Ahorro = 5.60 × 16 × 350 × 3.00 = $94 080 MXN/año
```

> ⭐ **Esta es la conclusión más rentable de todo el curso.** Un VFD de 40 HP
> cuesta del orden de $60 000–90 000 MXN. **Se paga en menos de un año.**
>
> 🔗 Y es un tema perfecto de proyecto integrador combinando *Análisis de
> Fluidos*, *Máquinas eléctricas* y *Electrónica de potencia*.

</details>

---

## Problema 28 — NPSH y altura máxima de succión

Una bomba maneja agua a 40 °C (`ρ = 992.1 kg/m³`, `P_v = 7.38 kPa`). Su
`NPSH_requerido` es de 4.0 m y las pérdidas en la línea de succión son 1.5 m.
Determina la altura máxima a la que se puede colocar la bomba **por encima** del
nivel del líquido, con un margen de seguridad de 0.5 m, **(a)** a nivel del mar y
**(b)** en Ciudad de México (`P_atm = 77.5 kPa`).

<details>
<summary><b>Ver solución</b></summary>

```
γ = ρg = 992.1 × 9.81 = 9732.5 N/m³

CARGA DE PRESIÓN DE VAPOR
  P_v/γ = 7380/9732.5 = 0.758 m

ECUACIÓN:
  NPSH_a = P_atm/γ − z_s − h_L,succión − P_v/γ        (z_s: bomba ARRIBA → resta)
  Condición:  NPSH_a ≥ NPSH_r + margen = 4.0 + 0.5 = 4.5 m

(a) NIVEL DEL MAR (P_atm = 101.325 kPa)
  P_atm/γ = 101 325/9732.5 = 10.411 m

  10.411 − z_s − 1.5 − 0.758 ≥ 4.5
  8.153 − z_s ≥ 4.5
  z_s ≤ 3.65 m

  → La bomba puede estar hasta 3.65 m por encima del nivel del agua.

(b) CIUDAD DE MÉXICO (P_atm = 77.5 kPa)
  P_atm/γ = 77 500/9732.5 = 7.963 m

  7.963 − z_s − 1.5 − 0.758 ≥ 4.5
  5.705 − z_s ≥ 4.5
  z_s ≤ 1.21 m

  → En CDMX la bomba solo puede estar 1.21 m por encima del nivel.
```

**⭐ Conclusión crítica:** la misma bomba, con la misma tubería y el mismo
líquido, tiene una altura de succión **3 veces menor** en CDMX que en la costa.
Un instalador que copia un diseño de Veracruz a la Ciudad de México **provoca
cavitación**. Este es un error real y frecuente en México.

**¿Y si el agua estuviera a 70 °C** (`P_v = 31.2 kPa`, `ρ = 977.5`,
`γ = 9589.3`)?
```
P_v/γ = 31 200/9589.3 = 3.254 m
A nivel del mar:  P_atm/γ = 101 325/9589.3 = 10.566 m
  10.566 − z_s − 1.5 − 3.254 ≥ 4.5   →   z_s ≤ 1.31 m
En CDMX:          P_atm/γ = 77 500/9589.3 = 8.082 m
  8.082 − z_s − 1.5 − 3.254 ≥ 4.5    →   z_s ≤ −1.17 m
```
**En CDMX con agua a 70 °C, la bomba tendría que estar 1.17 m POR DEBAJO del
nivel del líquido** (succión inundada). Por eso las bombas de agua caliente y de
condensado siempre se instalan bajo el tanque.

</details>

---

## Problema 29 — Velocidad específica y leyes de afinidad

Una bomba centrífuga entrega 120 m³/h de agua a 35 m de carga, girando a
1750 rpm con una eficiencia del 78 %.
**(a)** Calcula su velocidad específica y clasifica el tipo de impulsor.
**(b)** Si se opera con un variador a 1450 rpm, determina el nuevo caudal, carga
y potencia.
**(c)** Cuantifica el ahorro de potencia.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: Q = 120 m³/h = 0.033333 m³/s, H = 35 m, N = 1750 rpm, η = 0.78

(a) VELOCIDAD ESPECÍFICA (forma adimensional)
  ω = 1750 × 2π/60 = 183.26 rad/s
  √Q = √0.033333 = 0.18257
  (gH)^0.75 = (9.81 × 35)^0.75 = (343.35)^0.75 = 79.72

  N_s = ω √Q/(gH)^0.75 = 183.26 × 0.18257/79.72 = 33.46/79.72 = 0.420

  N_s = 0.42  →  ⭐ BOMBA RADIAL (CENTRÍFUGA PURA)
                 rango radial: 0.2 – 1.0
                 Coherente: mucha carga (35 m) con caudal moderado.

(b) OPERACIÓN A 1450 rpm
  s = N₂/N₁ = 1450/1750 = 0.82857

  Q₂ = Q₁ · s        = 120 × 0.82857     =  99.4 m³/h     (−17 %)
  H₂ = H₁ · s²       = 35 × 0.68653      =  24.0 m        (−31 %)

  Potencia original:
    Ẇ₁ = γQH/η = 9790.4 × 0.033333 × 35/0.78 = 11 422/0.78 = 14.64 kW
  Potencia a 1450 rpm:
    Ẇ₂ = Ẇ₁ · s³ = 14.64 × 0.56884 = 8.33 kW              (−43 %)

  También NPSH_r₂ = NPSH_r₁ × s² = NPSH_r₁ × 0.687   (¡mejora la succión!)

(c) AHORRO
  ΔẆ = 14.64 − 8.33 = 6.31 kW      →      43 % menos consumo
```

**Verificación de las leyes de afinidad:**
```
Ẇ ∝ Q·H ∝ (s)(s²) = s³   ✅ consistente
```

**⚠️ Precaución importante:** las leyes de afinidad describen cómo se mueve la
**curva de la bomba**, siguiendo una parábola `H ∝ Q²` que pasa por el origen.
**El punto de operación real** se obtiene intersectando la nueva curva con la
**curva del sistema**, que tiene carga estática (`H = H_est + KQ²`) y **no** pasa
por el origen. Solo cuando `H_est = 0` (sistema puramente de fricción, como un
circuito cerrado de enfriamiento) las leyes de afinidad predicen el punto real
directamente.

</details>

---

## Problema 30 — Turbina Pelton

Una turbina Pelton opera con una carga neta de 300 m. La tobera tiene 10 cm de
diámetro con `C_v = 0.98`, los cangilones desvían el chorro 165°, y el diámetro
de la rueda es de 1.8 m. Determina la velocidad del chorro, la velocidad de giro
óptima, el caudal, la potencia generada y la eficiencia hidráulica.

<details>
<summary><b>Ver solución</b></summary>

```
DATOS: H = 300 m, D_tobera = 0.10 m, C_v = 0.98, β = 165°, D_rueda = 1.8 m

1) VELOCIDAD DEL CHORRO
  V_j = C_v √(2gH) = 0.98 × √(2 × 9.81 × 300) = 0.98 × √5886 = 0.98 × 76.72

  V_j = 75.19 m/s    (¡271 km/h!)

2) CAUDAL
  A_j = π(0.10)²/4 = 7.854×10⁻³ m²
  Q = A_j V_j = 7.854×10⁻³ × 75.19 = 0.5905 m³/s = 590.5 L/s

3) VELOCIDAD ÓPTIMA DEL RODETE
  U_óptima = V_j/2 = 37.60 m/s

  N = U/(π D_rueda) × 60 = 37.60/(π × 1.8) × 60 = 37.60/5.6549 × 60

  N = 398.8 rpm       (típicamente se acopla a un generador de 400 rpm,
                       15 pares de polos a 50 Hz o 9 pares a 60 Hz)

4) POTENCIA GENERADA
  1 − cos 165° = 1 − (−0.96593) = 1.96593

  Ẇ = ρ Q (V_j − U)(1 − cos β) U
    = 998 × 0.5905 × (75.19 − 37.60) × 1.96593 × 37.60
    = 589.4 × 37.59 × 1.96593 × 37.60
    = 22 155 × 1.96593 × 37.60
    = 43 555 × 37.60

  Ẇ = 1 637 700 W ≈ 1.64 MW

5) EFICIENCIA HIDRÁULICA
  Potencia disponible:  Ẇ_disp = γ Q H = 9790.4 × 0.5905 × 300 = 1 734 300 W

  η_h = 1 637 700/1 734 300 = 0.944   →   94.4 %
```

**Verificación:** 94.4 % es un valor **realista** para una Pelton bien diseñada
(85–92 % en operación real, incluyendo pérdidas mecánicas y de generador). ✅

**Interpretación de los detalles de diseño:**

- **¿Por qué 165° y no 180°?** Con 180° la fuerza sería `2ρQV_r` (máxima), pero
  el agua saliente golpearía la parte trasera del **siguiente cangilón**,
  frenando la rueda. Con 165° el agua sale ligeramente hacia los lados. El costo
  es solo `1.96593/2 = 98.3 %` de la fuerza máxima. **Buen intercambio.**

- **¿Por qué `U = V_j/2`?** Derivando `Ẇ = ρQ(V_j − U)(1 − cosβ)U` respecto a `U`
  e igualando a cero:
  ```
  d/dU [(V_j − U)U] = V_j − 2U = 0   →   U = V_j/2
  ```

- **Relación de velocidad:** `U/V_j = 0.5` es el valor teórico; en la práctica se
  usa **0.45–0.47** por las pérdidas.

</details>

---

## 📊 Tabla resumen de resultados (para verificación rápida)

| # | Tema | Resultado clave |
|---|---|---|
| 1 | Densidad, gas ideal | `ρ = 1260 kg/m³`, `SG = 1.26`; `m_aire = 14.06 kg` |
| 2 | Cojinete | `T = 3.20 N·m`, `Ẇ = 502 W` |
| 3 | Placa sobre aceite | `V = 1.71 cm/s` |
| 4 | Capilaridad | agua `+3.72 cm`; mercurio `−1.17 cm` |
| 5 | Compresibilidad / cavitación | `ΔP = 110 bar`; cavita a 70 °C |
| 6 | Manómetro | `P_A = 29.3 kPa (man)` |
| 7 | Gato hidráulico | `F₂ = 20 kN`, `d₂ = 3 mm`, `W = 60 J` |
| 8 | Compuerta rectangular | `F = 146.9 kN` a 2.80 m; `F_apoyo = 88.1 kN` |
| 9 | Compuerta circular 45° | `F = 23.07 kN` a `h = 3.010 m` |
| 10 | Superficie curva | `F_H = 220.3 kN`, `F_V = 245.4 kN`, `F_R = 329.8 kN` |
| 11 | Flotación / estabilidad | calado 0.18 m; `GM = +0.014 m` (estable) / `−0.049 m` (inestable) |
| 12 | Continuidad compresible | `ṁ = 1.12 kg/s`, `V₂ = 24.2 m/s` |
| 13 | Vaciado de tanque | `Q₀ = 9.19 L/s`, `t = 34.2 min` |
| 14 | Venturi | `Q = 15.6 L/s` |
| 15 | Sifón | `V = 7.67 m/s`, `P_abs = 32.8 kPa`, `h_max = 7.11 m` |
| 16 | Sistema de bombeo | `h_b = 31.8 m`, `12.35 kW`, `$162 279/año` |
| 17 | Codo reductor | `R = 4.81 kN` a 18.5° |
| 18 | Chorro sobre álabe | `F_fijo = 823 N`; `Ẇ = 2.96 kW`; `Ẇ_max = 3.05 kW` |
| 19 | Buckingham | `Po = Ẇ/(ρN³D⁵) = f(Re)` |
| 20 | Semejanza Froude | `Q_m = 128 L/s`, `F_p = 1406 kN` |
| 21 | Tubería laminar | `Re = 2037`, `h_L = 26.6 m`, `ΔP = 227 kPa` |
| 22 | Tuberías en serie | `Q = 8.53 L/s` |
| 23 | Tuberías en paralelo | `Q_A = 17.9`, `Q_B = 42.1 L/s`, `h_L = 4.84 m` |
| 24 | Diámetro requerido | `D = 164 mm` → comercial **8"** |
| 25 | Capa límite | `x_cr = 0.251 m`, `δ = 2.89 cm`, `F_D = 15.2 N` |
| 26 | Arrastre / terminal | `306.97 N` y `8.53 kW`; `V_t = 6.03 cm/s` |
| 27 | Punto de operación | `72.9 L/s @ 26.4 m`; ahorro VFD **5.60 kW** |
| 28 | NPSH | `z_max = 3.65 m` (mar) / `1.21 m` (CDMX) |
| 29 | Afinidad | `N_s = 0.42` radial; ahorro **6.31 kW (43 %)** |
| 30 | Pelton | `V_j = 75.2 m/s`, `398.8 rpm`, `1.64 MW`, `η = 94.4 %` |

---

[⬅ Índice](./README.md) · [Formulario ➡](./10-formulario.md) · [Tablas ➡](./12-tablas-de-propiedades.md)
