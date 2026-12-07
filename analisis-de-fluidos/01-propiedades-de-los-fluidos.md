# Unidad 1 · Propiedades de los fluidos

[⬅ Índice](./README.md) · [⬅ Prerrequisitos](./00-prerrequisitos.md) · [Siguiente: U2 Estática ➡](./02-estatica-de-fluidos.md)

> **Objetivo de la unidad:** entender qué es un fluido, con qué números se le
> describe y cómo esos números cambian con la temperatura y la presión. Todo el
> resto del curso usa estas propiedades como dato de entrada.

---

## Contenido

1. [¿Qué es un fluido? La definición que importa](#1-qué-es-un-fluido-la-definición-que-importa)
2. [Hipótesis del continuo](#2-hipótesis-del-continuo)
3. [Densidad, peso específico y densidad relativa](#3-densidad-peso-específico-y-densidad-relativa)
4. [Presión: la propiedad central](#4-presión-la-propiedad-central)
5. [Compresibilidad y velocidad del sonido](#5-compresibilidad-y-velocidad-del-sonido)
6. [Viscosidad](#6-viscosidad--la-propiedad-más-importante-del-curso)
7. [Fluidos newtonianos y no newtonianos](#7-fluidos-newtonianos-y-no-newtonianos)
8. [Tensión superficial y capilaridad](#8-tensión-superficial-y-capilaridad)
9. [Presión de vapor y cavitación](#9-presión-de-vapor-y-cavitación)
10. [Gases ideales](#10-gases-ideales)
11. [Resumen y checklist](#11-resumen-de-la-unidad)

---

## 1. ¿Qué es un fluido? La definición que importa

La definición de diccionario ("algo que fluye") no sirve para ingeniería. La
definición **operativa** es:

> **Un fluido es una sustancia que se deforma continuamente cuando se le aplica
> un esfuerzo cortante, por muy pequeño que este sea.**

Desármala pedazo por pedazo:

**"Esfuerzo cortante"** = fuerza **paralela** a una superficie, dividida entre
el área. Símbolo `τ` (tau), unidades Pa.

```
        F  ────────────►
    ┌─────────────────────┐
    │                     │       τ = F / A
    └─────────────────────┘
    ═══════════════════════  ← superficie de área A
```

**"Se deforma continuamente"** = no llega a un equilibrio; mientras exista `τ`,
sigue moviéndose. Aquí está el contraste con Mecánica de materiales:

| | Sólido (acero, hule) | Fluido (agua, aceite, aire) |
|---|---|---|
| Aplicas `τ` | Se deforma un ángulo `γ` **finito** y se queda ahí | Se deforma **sin parar** |
| Ley | `τ = G·γ` (Hooke en cortante) | `τ = μ·dγ/dt` (Newton) |
| Si quitas `τ` | Regresa (si es elástico) | Se queda donde quedó |
| Constante | Módulo de rigidez `G` [Pa] | Viscosidad `μ` [Pa·s] |

```
   SÓLIDO                              FLUIDO
   ┌───────┐  τ   ┌──────╱             ┌───────┐  τ   ┌────╱  ┌──╱   ┌╱
   │       │ ───► │     ╱   ← se       │       │ ───► │   ╱   │ ╱    │╱
   └───────┘      └────╱      DETIENE  └───────┘      └──╱    └╱     ╱  ← NUNCA para
                    γ finito                          t=1s   t=2s  t=3s
```

**"Por pequeño que sea"** = no hay un umbral. Una gota de miel bajo un esfuerzo
de 0.0001 Pa se mueve; lentísimo, pero se mueve. (Excepción: los *plásticos de
Bingham* como la pasta de dientes, ver §7.)

### Corolarios inmediatos

1. **Un fluido en reposo no puede soportar esfuerzo cortante.** Si hubiera `τ`,
   se movería, y ya no estaría en reposo. Por eso en la Unidad 2 (estática) solo
   existen fuerzas **normales** (presión).
2. **Un fluido en reposo no tiene forma propia:** adopta la del recipiente.
3. **Líquidos vs gases:** ambos son fluidos. El líquido tiene volumen definido y
   superficie libre; el gas se expande hasta llenar el recipiente. La diferencia
   práctica: los líquidos son casi incompresibles, los gases no.

> ⚠️ **TRAMPA:** "un fluido no resiste esfuerzos cortantes" es **falso** dicho
> así. Un fluido **en movimiento** sí desarrolla esfuerzos cortantes (por eso
> hay pérdidas por fricción). Lo correcto: *no puede permanecer en reposo bajo
> esfuerzo cortante*.

---

## 2. Hipótesis del continuo

El agua está hecha de moléculas con espacios vacíos entre ellas. Si hiciéramos
zoom infinito, la "densidad" saltaría entre 0 y un valor enorme.

**La hipótesis del continuo dice:** vamos a ignorar la naturaleza molecular y
tratar al fluido como una sustancia continua, donde cada propiedad (`ρ`, `P`,
`V`, `T`) está definida en **cada punto** del espacio.

**¿Cuándo es válida?** Cuando el volumen más pequeño que nos interesa contiene
tantas moléculas que el promedio es estadísticamente estable. El criterio formal
es el **número de Knudsen**:

```
Kn = λ / L
```

- `λ` = trayectoria libre media (distancia promedio entre choques de moléculas)
  - Aire a condiciones normales: `λ ≈ 6.7 × 10⁻⁸ m` (67 nanómetros)
- `L` = longitud característica del problema (diámetro del tubo, cuerda del ala…)

| `Kn` | Régimen | ¿Continuo? |
|---|---|---|
| `< 0.01` | Continuo | ✅ Sí — el 99.9 % de la ingeniería |
| `0.01 – 0.1` | Deslizamiento | Parcial (condiciones de frontera modificadas) |
| `0.1 – 10` | Transición | ❌ No |
| `> 10` | Molecular libre | ❌ No — se usa teoría cinética |

**Ejemplo:** en un tubo de 1 cm, `Kn = 6.7×10⁻⁸/0.01 = 6.7×10⁻⁶` ✅ continuo.
En un canal de MEMS de 100 nm, `Kn = 0.67` ❌ no aplica.

> 🔗 **Mecatrónica:** esto importa si diseñas microfluídica (lab-on-chip),
> micro-boquillas de impresión 3D o sensores MEMS. En un microcanal de 1 µm con
> aire, la mecánica de fluidos clásica **falla**.

---

## 3. Densidad, peso específico y densidad relativa

Tres formas de decir "qué tan pesado es este fluido". Confundirlas es el error
#2 del curso.

### 3.1 Densidad `ρ` (rho)

```
ρ = m / V          [kg/m³]
```

Cuánta **masa** hay por metro cúbico.

### 3.2 Peso específico `γ` (gamma)

```
γ = ρ · g          [N/m³]
```

Cuánto **peso** hay por metro cúbico. Depende de `g`, así que en la Luna cambia
(`ρ` no cambia).

### 3.3 Volumen específico `v`

```
v = 1/ρ = V/m      [m³/kg]
```

Es el que usaste en Termodinámica. Aquí casi no se usa, salvo en gases.

### 3.4 Densidad relativa o gravedad específica `SG` (o `DR`, o `s`)

```
SG = ρ_sustancia / ρ_agua@4°C          [adimensional]

ρ_agua@4°C = 1000 kg/m³   (exacto por definición histórica)
```

**Es un número sin unidades.** Por eso es cómodo: "el aceite tiene SG = 0.88"
funciona en cualquier sistema de unidades.

```
ρ = SG × 1000  [kg/m³]           γ = SG × 9810  [N/m³]
```

### 3.5 Tabla de referencia (20 °C, 1 atm)

| Sustancia | `ρ` [kg/m³] | `γ` [N/m³] | `SG` |
|---|---|---|---|
| Agua | 998 | 9790 | 0.998 |
| Agua de mar | 1025 | 10 055 | 1.025 |
| Mercurio | 13 560 | 133 000 | 13.56 |
| Aceite SAE 30 | 891 | 8740 | 0.891 |
| Gasolina | 680 | 6670 | 0.68 |
| Etanol | 789 | 7740 | 0.789 |
| Glicerina | 1260 | 12 360 | 1.26 |
| Aire (1 atm) | 1.204 | 11.8 | 0.0012 |
| Refrigerante R-134a (líq. sat.) | 1226 | 12 030 | 1.226 |

> ⚠️ **TRAMPA:** `γ` (peso específico, N/m³) y `SG` (densidad relativa,
> adimensional) se confunden todo el tiempo, sobre todo porque muchos libros en
> español llaman "peso específico relativo" al `SG`. **Revisa siempre las
> unidades.** Si el número no tiene unidades → es `SG`. Si está en N/m³ → es `γ`.

### 3.6 Cómo varía la densidad

- **Líquidos:** varían poco. El agua pasa de 1000 a 958 kg/m³ entre 4 °C y 100 °C
  (−4 %). En la mayoría de problemas se toma constante.
- **Gases:** varían muchísimo. `ρ = P/(RT)`, así que duplicar la presión
  duplica la densidad.

**Anomalía del agua:** el agua alcanza su máxima densidad a **4 °C**, no a 0 °C.
Por eso los lagos se congelan de arriba hacia abajo y los peces sobreviven.

---

## 4. Presión: la propiedad central

```
P = F_normal / A          [Pa = N/m²]
```

### 4.1 Propiedades de la presión en un fluido en reposo

**(a) La presión actúa perpendicular a toda superficie.** (Consecuencia directa
de la definición de fluido: si tuviera componente tangencial habría `τ` y se
movería.)

**(b) Ley de Pascal — la presión en un punto es la misma en todas direcciones.**

Esto se demuestra con el "elemento de cuña" de Pascal: tomas un prisma
triangular infinitesimal de fluido, aplicas `ΣF = 0` en `x` y en `z`, y sale que
`P_x = P_z = P_n`, independientemente del ángulo.

```
         Superficie libre
    ══════════════════════════
              │
              ▼  (a 5 m de profundidad)
              ●  ←── En este punto P = 149 kPa abs
             ╱│╲       ...midas como la midas:
            ╱ │ ╲      desde arriba, desde abajo, de lado, en diagonal.
```

**(c) La presión es un escalar.** No tiene dirección. Lo que tiene dirección es
la **fuerza** que produce (`dF = −P·n dA`).

### 4.2 Escalas de presión — el punto que más cuesta

Existen **tres** referencias y hay que tenerlas clarísimas:

```
   P
   ▲
   │ ┄┄┄┄┄┄┄┄┄┄┄┄┄┄●  P absoluta = 250 kPa
   │               │   ↑
   │               │   │ P manométrica = +149 kPa  (lo que marca el manómetro)
   │               │   ↓
   ├───────────────┴──────────  P_atm = 101 kPa  ← CERO MANOMÉTRICO
   │               ↑
   │               │ P de vacío = 51 kPa
   │       ●───────┘
   │       P absoluta = 50 kPa
   │
   └────────────────────────────  CERO ABSOLUTO (vacío perfecto)
```

```
P_abs = P_atm + P_man               (si P_man es positiva)
P_abs = P_atm − P_vacío             (si está por debajo de la atmosférica)
```

**Reglas prácticas:**

- Los **manómetros** (Bourdon, transductores comunes) miden **presión
  manométrica**: marcan 0 cuando están abiertos al ambiente.
- Un neumático "a 32 psi" tiene 32 psi **manométricos** → `32 + 14.7 = 46.7 psi`
  absolutos.
- **Cuándo debes usar la ABSOLUTA obligatoriamente:**
  - Gas ideal `P = ρRT`
  - Cálculos de cavitación / NPSH / presión de vapor
  - Cualquier proceso termodinámico
- **Cuándo puedes usar la manométrica:**
  - Fuerzas sobre compuertas y superficies (porque la atmósfera empuja de los
    dos lados y se cancela)
  - Bernoulli y ecuación de energía (aparecen **diferencias** de presión)

> ⚠️ **TRAMPA #1 DEL CURSO:** meter presión manométrica en `ρ = P/RT`. Da
> densidades absurdas. Si te sale una densidad del aire negativa o rarísima,
> revisa esto primero.

### 4.3 Unidades de presión

```
1 Pa = 1 N/m²                              (unidad SI, muy pequeña)
1 kPa = 1000 Pa
1 bar = 100 kPa                            (la más usada en industria)
1 atm = 101.325 kPa = 1.01325 bar
1 psi = 6.895 kPa                          (lb/in², sistema inglés)
1 kgf/cm² = 98.07 kPa ≈ 1 bar              ("un kilo" en talleres mexicanos)
1 mmHg = 1 torr = 133.3 Pa
1 m.c.a. = 9.81 kPa                        (metro de columna de agua)
```

**Truco mental:** `1 bar ≈ 1 atm ≈ 1 kgf/cm² ≈ 14.5 psi ≈ 10 m de agua`.
Sirve para verificar órdenes de magnitud en segundos.

---

## 5. Compresibilidad y velocidad del sonido

### 5.1 Módulo de elasticidad volumétrica `E_v` (bulk modulus)

Mide **qué tanta presión necesitas para reducir el volumen un porcentaje dado**.

```
E_v = −dP / (dV/V)  =  dP / (dρ/ρ)        [Pa]
```

El signo menos hace que `E_v` sea positivo (subir `P` reduce `V`).

| Sustancia | `E_v` |
|---|---|
| Agua | 2.2 GPa (2.2 × 10⁹ Pa) |
| Aceite hidráulico | ~1.5 GPa |
| Mercurio | 28.5 GPa |
| Acero (comparación) | 160 GPa |
| Aire (isotérmico) | `E_v = P` ≈ 101 kPa |

**Interpreta el número:** para comprimir el agua **1 %** necesitas
`ΔP = 0.01 × 2.2 GPa = 22 MPa = 220 bar`. Por eso decimos que el agua es
incompresible: en la práctica, a las presiones normales no cambia de volumen.

Y para el aire: `E_v ≈ P`, o sea que a 1 atm, comprimirlo 1 % requiere solo
1 kPa. Cuatro órdenes de magnitud más fácil. **Por eso los gases son compresibles.**

> 🔗 **Mecatrónica — por qué esto decide entre hidráulica y neumática:**
> - Un cilindro **hidráulico** es "rígido": puedes posicionarlo con precisión de
>   décimas de milímetro porque el aceite casi no se comprime.
> - Un cilindro **neumático** es "esponjoso": el aire actúa como resorte. Genial
>   para pinzas y amortiguación, malo para posicionamiento preciso sin
>   servoválvula.
>
> Ese comportamiento de resorte se cuantifica: `k_equivalente = E_v · A²/V`.

### 5.2 Velocidad del sonido

El sonido es una onda de presión. Su velocidad depende de qué tan "rígido" es
el medio:

```
c = √(E_v/ρ)              (general)

c = √(k R T)              (gas ideal, k = c_p/c_v)
```

**Ejemplos:**
```
Agua:  c = √(2.2×10⁹ / 998) = 1484 m/s
Aire a 20 °C:  c = √(1.4 × 287 × 293.15) = 343 m/s
Aire a 0 °C:   c = √(1.4 × 287 × 273.15) = 331 m/s
```

Nota que en el aire `c` depende **solo de la temperatura**, no de la presión.

### 5.3 Número de Mach y el criterio de incompresibilidad

```
Ma = V / c
```

| `Ma` | Régimen | Tratamiento |
|---|---|---|
| `< 0.3` | Incompresible | `ρ = cte` ✅ (error de densidad < 5 %) |
| `0.3 – 0.8` | Subsónico compresible | Hay que considerar `ρ(P)` |
| `0.8 – 1.2` | Transónico | Ondas de choque locales |
| `> 1.2` | Supersónico | Ondas de choque |
| `> 5` | Hipersónico | Efectos químicos, alta temperatura |

**En números:** `Ma = 0.3` en aire son `0.3 × 343 = 103 m/s = 370 km/h`.

> ⭐ **Conclusión práctica:** todo el flujo de aire de ventiladores, ductos de
> aire acondicionado, sopladores, drones y automóviles se puede tratar como
> **incompresible**. Solo turbinas de avión, boquillas y neumática de alta
> presión necesitan flujo compresible.

---

## 6. Viscosidad — la propiedad más importante del curso

### 6.1 Definición: el experimento de las dos placas

Imagina dos placas paralelas separadas por una película de fluido de espesor
`h`. La de abajo fija, la de arriba se mueve con velocidad `U` por una fuerza `F`.

```
   F ────────►  ┌──────────────────────────────┐  Placa móvil, velocidad U
                └──────────────────────────────┘
                 →→→→→→→→→→→→→→→→→→→→→→→→→→→→   u = U
                  →→→→→→→→→→→→→→→→→→→→→→→→
     h  {          →→→→→→→→→→→→→→→→→→                Perfil LINEAL de velocidad
                    →→→→→→→→→→→→
                     →→→→→→                          u(y) = U·y/h
                ┌──────────────────────────────┐  u = 0
                ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱  Placa fija
```

**Observación experimental clave — condición de no deslizamiento (*no-slip*):**
el fluido en contacto con una pared tiene **exactamente la velocidad de la
pared**. Pegado a la placa fija, `u = 0`. Pegado a la placa móvil, `u = U`.

> Es un hecho experimental, no una deducción. Se cumple para todo fluido
> ordinario. Es la razón por la que las aspas de un ventilador se llenan de
> polvo: justo en la superficie el aire no se mueve.

**Resultado experimental de Newton:**

```
F  ∝  U · A / h          →          τ = F/A = μ · U/h
```

Y en forma general (perfil no lineal):

```
     ┌──────────────────────┐
     │   τ  =  μ · du/dy    │     ← LEY DE VISCOSIDAD DE NEWTON
     └──────────────────────┘
```

- `τ` = esfuerzo cortante [Pa]
- `du/dy` = **gradiente de velocidad** o **rapidez de deformación** [1/s]
- `μ` = **viscosidad dinámica** o absoluta [Pa·s]

### 6.2 Interpretación física de la viscosidad

La viscosidad es **fricción interna**: mide cuánta cantidad de movimiento se
transfiere entre capas de fluido que se mueven a distinta velocidad.

- **En líquidos** viene de las fuerzas de **cohesión** entre moléculas.
  Al subir `T`, las moléculas se agitan y se sueltan → **`μ` BAJA**.
  (El aceite del motor frío es espeso; caliente, fluye.)
- **En gases** viene del **intercambio molecular** entre capas. Al subir `T`,
  las moléculas se mueven más rápido y hay más intercambio → **`μ` SUBE**.

> ⭐ **Memoriza esto:** la temperatura afecta a líquidos y gases **en direcciones
> opuestas**. Es pregunta de examen garantizada.

```
        μ
        │╲                                    μ
        │ ╲                                   │           ╱
        │  ╲___                               │       ╱
        │      ╲______                        │   ╱
        └──────────────── T                   └──────────── T
             LÍQUIDOS                            GASES
        (μ baja con T)                       (μ sube con T)
```

**Correlaciones (por si tu maestro las pide):**

```
Líquidos (Andrade):     μ = A · e^(B/T)
Gases (Sutherland):     μ = a·T^(1/2) / (1 + b/T)
   Aire: a = 1.458×10⁻⁶ kg/(m·s·K^½),  b = 110.4 K
```

**La presión casi no afecta a `μ`** (salvo en hidráulica de altísima presión,
>300 bar, donde el aceite sí se espesa notablemente).

### 6.3 Viscosidad cinemática `ν` (nu)

```
ν = μ / ρ          [m²/s]
```

Aparece constantemente porque en las ecuaciones de movimiento la viscosidad
siempre viene dividida entre la densidad. Físicamente: **qué tan rápido se
difunde la cantidad de movimiento** en el fluido (mismas unidades que la
difusividad térmica y la difusividad de masa).

### 6.4 Unidades — cuadro completo

| | SI | CGS | Inglés |
|---|---|---|---|
| `μ` dinámica | Pa·s = kg/(m·s) = N·s/m² | poise (P) = 0.1 Pa·s | lb·s/ft² |
| | | centipoise (cP) = 10⁻³ Pa·s | |
| `ν` cinemática | m²/s | stoke (St) = 10⁻⁴ m²/s | ft²/s |
| | | centistoke (cSt) = 10⁻⁶ m²/s | |

**Referencia mental:** el agua a 20 °C tiene `μ = 1 cP` y `ν = 1 cSt` (casi
exactamente). Por eso el centipoise y el centistoke son tan populares: el agua
vale 1.

### 6.5 Valores típicos (20 °C)

| Fluido | `μ` [Pa·s] | `ν` [m²/s] | `μ` relativa al agua |
|---|---|---|---|
| Aire | 1.82×10⁻⁵ | 1.51×10⁻⁵ | 0.018× |
| Agua | 1.00×10⁻³ | 1.00×10⁻⁶ | 1× |
| Gasolina | 2.9×10⁻⁴ | 4.3×10⁻⁷ | 0.29× |
| Aceite SAE 10W | 0.10 | 1.1×10⁻⁴ | 100× |
| Aceite SAE 30 | 0.29 | 3.3×10⁻⁴ | 290× |
| Glicerina | 1.49 | 1.18×10⁻³ | 1490× |
| Miel | ~10 | ~7×10⁻³ | 10 000× |

> ⚠️ **TRAMPA CRÍTICA — `μ` del aire vs del agua:**
> - En **dinámica**: `μ_aire = 0.018 × μ_agua` → el aire es 55 veces **menos** viscoso.
> - En **cinemática**: `ν_aire = 15 × ν_agua` → el aire es 15 veces **más** "difusivo".
>
> Ambas son ciertas. La razón: `ρ_aire` es 830 veces menor. **Nunca digas "el
> aire es menos viscoso" sin especificar cuál viscosidad.**

### 6.6 Aplicación: par y potencia en cojinetes (problema clásico de examen)

Un eje de radio `R` y longitud `L` gira a `ω` dentro de un cojinete, separado
por una película de aceite de espesor `h` (con `h << R`).

```
Velocidad del eje:     U = ω R
Gradiente:             du/dy ≈ U/h = ωR/h     (h pequeño → perfil lineal)
Esfuerzo:              τ = μ ω R / h
Área de contacto:      A = 2πRL
Fuerza:                F = τ A = 2πμωR²L/h
Par (torque):          T = F·R = 2πμωR³L/h
Potencia disipada:     Ẇ = T·ω = 2πμω²R³L/h
```

> 🔗 **Mecatrónica:** con esto calculas las pérdidas viscosas de un motor con
> chumaceras, el par de arranque de un servo y por qué un motor frío consume más.

**Para un disco que gira sobre una película** (embragues viscosos,
viscosímetros de disco), hay que integrar porque la velocidad varía con el radio:

```
T = ∫₀^R (μ ω r/h)(2πr dr)(r) = π μ ω R⁴ / (2h)
```

---

## 7. Fluidos newtonianos y no newtonianos

Un fluido es **newtoniano** si `μ` es constante — es decir, si la gráfica
`τ` vs `du/dy` es una **recta que pasa por el origen**.

```
   τ  ▲
      │      Plástico de Bingham        ╱ Dilatante (shear-thickening)
      │      ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄╱ ╱
      │  τ₀ ●┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄╱  ╱     ╱
      │     ╱          ╱  ╱      ╱ ╱  NEWTONIANO (recta, pendiente = μ)
      │    ╱      ╱ ╱      ╱  ╱
      │   ╱  ╱ ╱      ╱ ╱  ╭─────── Pseudoplástico (shear-thinning)
      │  ╱╱      ╱ ╱ ╭─────╯
      │ ╱╱  ╭────────╯
      │╱╭───╯
      └──────────────────────────────►  du/dy
```

| Tipo | Comportamiento | Ejemplos | Modelo |
|---|---|---|---|
| **Newtoniano** | `μ` constante | Agua, aire, aceites minerales, gasolina, glicerina | `τ = μ (du/dy)` |
| **Pseudoplástico** (shear-thinning) | Se **adelgaza** al agitarlo | Sangre, pintura, shampoo, salsa cátsup, polímeros fundidos | `τ = K(du/dy)ⁿ`, `n<1` |
| **Dilatante** (shear-thickening) | Se **espesa** al agitarlo | Almidón de maíz + agua, arenas movedizas, chaleco antibalas líquido | `τ = K(du/dy)ⁿ`, `n>1` |
| **Plástico de Bingham** | No fluye hasta rebasar `τ₀` | Pasta de dientes, mayonesa, lodo de perforación, chocolate | `τ = τ₀ + μ_p(du/dy)` |
| **Tixotrópico** | `μ` baja con el **tiempo** de agitación | Pintura, gel, yogurt, tinta | Depende del tiempo |
| **Reopéctico** | `μ` sube con el tiempo | Yeso, algunas suspensiones | Depende del tiempo |

**Ley de potencia (Ostwald–de Waele)** — el modelo más usado:

```
τ = K (du/dy)ⁿ

n < 1  → pseudoplástico
n = 1  → newtoniano (K = μ)
n > 1  → dilatante
```

> 🔗 **Mecatrónica:** los no newtonianos aparecen en impresión 3D (el filamento
> fundido es pseudoplástico — por eso fluye por la boquilla pero se queda
> quieto al depositarse), en amortiguadores magnetorreológicos (fluido cuya
> viscosidad se controla con un campo magnético) y en sistemas de dosificación
> de pastas y adhesivos.

**Todo el curso asume fluidos newtonianos** salvo mención explícita.

---

## 8. Tensión superficial y capilaridad

### 8.1 Tensión superficial `σ` (sigma)

Las moléculas en el interior de un líquido son jaladas por igual en todas
direcciones. Las de la **superficie** solo tienen vecinas abajo y a los lados →
hay una fuerza neta hacia adentro → la superficie se comporta como una **membrana
elástica en tensión**.

```
σ = fuerza / longitud       [N/m]         (equivalentemente: energía/área, J/m²)
```

**Valores (20 °C, contra aire):**

| Líquido | `σ` [N/m] |
|---|---|
| Agua | 0.0728 |
| Agua a 100 °C | 0.0589 |
| Mercurio | 0.484 |
| Etanol | 0.0223 |
| Aceite SAE 30 | 0.035 |
| Agua + jabón | ~0.025 |

`σ` **baja** al subir la temperatura (por eso el agua caliente limpia mejor:
moja más). Se anula en el punto crítico.

### 8.2 Sobrepresión dentro de gotas y burbujas

Haciendo `ΣF = 0` en media gota (la fuerza de presión contra la de tensión):

```
Gota de líquido (1 superficie):        ΔP = 2σ / R
Burbuja de gas dentro de líquido:      ΔP = 2σ / R
Pompa de jabón (2 superficies):        ΔP = 4σ / R
Chorro cilíndrico (1 superficie):      ΔP = σ / R
```

**Consecuencia importante:** `ΔP ∝ 1/R`. **Entre más pequeña la gota, mayor la
presión interna.** Una gota de 1 µm de agua tiene `ΔP = 2(0.0728)/(0.5×10⁻⁶) =
291 kPa` — ¡casi 3 atmósferas!

> 🔗 **Mecatrónica:** por esto los inyectores diesel y los cabezales de
> impresoras de inyección de tinta necesitan presiones altísimas: hay que vencer
> la tensión superficial para romper el líquido en gotas micrométricas.

### 8.3 Capilaridad

Cuando un líquido toca un sólido compiten dos fuerzas:

- **Cohesión** (líquido–líquido)
- **Adhesión** (líquido–sólido)

El resultado se mide con el **ángulo de contacto `θ`**:

```
   θ < 90°  → MOJA (adhesión gana)         θ > 90°  → NO MOJA (cohesión gana)
   Agua/vidrio: θ ≈ 0°                     Mercurio/vidrio: θ ≈ 130°

        ║   ╲___╱   ║   ← menisco cóncavo      ║  ╱‾‾‾╲  ║  ← menisco convexo
        ║           ║      (sube)              ║         ║     (baja)
        ║           ║                          ║         ║
   ═════╩═══════════╩═════                ═════╩═════════╩═════
```

**Altura de ascenso capilar** (equilibrio entre tensión superficial y peso):

```
     ┌───────────────────────────┐
     │  h = 2σ cos θ / (ρ g R)   │      R = radio del tubo
     │    = 4σ cos θ / (ρ g D)   │      D = diámetro
     └───────────────────────────┘
```

**Ejemplo — agua en tubo de vidrio de 1 mm de diámetro:**
```
h = 4(0.0728)(cos 0°) / (998 × 9.81 × 0.001) = 0.0297 m ≈ 3 cm
```

Si el tubo fuera de 1 cm: `h = 3 mm`. Si fuera de 0.1 mm: `h = 30 cm`.

> ⚠️ **Regla práctica de laboratorio:** para que el error capilar en un
> manómetro sea despreciable, el tubo debe tener **D > 10 mm**. Es una pregunta
> típica de "¿por qué los manómetros de laboratorio usan tubos gruesos?".

> 🔗 Se conecta con **Metrología** (1er sem): el error de lectura por menisco
> es una fuente de incertidumbre sistemática. Se lee siempre en la **base** del
> menisco cóncavo.

**Cuándo la tensión superficial es despreciable:** casi siempre en ingeniería
macroscópica. Importa cuando `L < 1 cm`: microfluídica, gotas, spray, medios
porosos, tubos capilares, formación de burbujas.

---

## 9. Presión de vapor y cavitación

### 9.1 Presión de vapor `P_v`

Es la presión a la que un líquido **hierve** a una temperatura dada.

Normalmente piensas "el agua hierve a 100 °C". Eso es cierto **a 1 atm**. La
afirmación general es: *el agua hierve cuando la presión a su alrededor baja
hasta `P_v(T)`*.

| T [°C] | `P_v` agua [kPa] |
|---|---|
| 0 | 0.611 |
| 10 | 1.23 |
| 20 | **2.34** |
| 30 | 4.25 |
| 40 | 7.38 |
| 50 | 12.35 |
| 60 | 19.94 |
| 80 | 47.39 |
| 100 | **101.3** |

**Lectura de la tabla:** agua a 20 °C hierve si la presión baja a 2.34 kPa
absolutos. En la Ciudad de México (2240 m, `P_atm ≈ 78 kPa`) el agua hierve a
93 °C — por eso los frijoles tardan más.

### 9.2 Cavitación

> **Cavitación:** formación de burbujas de vapor en zonas de baja presión de un
> sistema de flujo, y su **colapso violento** al regresar a zonas de mayor presión.

```
   Zona de alta velocidad        Zona de recuperación
   (baja presión, P < Pv)        (alta presión)
        ●  ●  ●                        │
      ● ● ● ● ●     ──────────►        ▼   💥💥💥
        ●  ●  ●                     COLAPSO
   Se forman burbujas               Implosión: picos locales de
   de vapor                         hasta 1 GPa y 5000 K
```

**Consecuencias:**
1. **Erosión del material** — se pica el metal como si lo carcomieran. Destruye
   impulsores de bomba y hélices de barco.
2. **Ruido** — suena como si bombeara grava.
3. **Vibración** — daña rodamientos y sellos.
4. **Caída de rendimiento** — la bomba "pierde" carga porque bombea vapor.

**Dónde ocurre:**
- **Succión de bombas** (el punto de menor presión de todo el sistema) ← el caso
  #1 en la práctica. Se controla con el **NPSH** (Unidad 7).
- **Garganta de venturis** y orificios
- **Hélices** de barco y bombas
- **Válvulas** muy estranguladas
- **Codos** cerrados a alta velocidad

**Cómo evitarla:** subir la presión en la succión (bajar la bomba, acortar la
tubería de succión, usar tubo más grande), bajar la temperatura del líquido,
reducir la velocidad de giro.

> ⭐ **Regla de diseño:** en cualquier punto del sistema debe cumplirse
> `P_absoluta > P_v(T)`, con un margen de seguridad. La cavitación **no** depende
> de la presión manométrica: siempre trabaja en absolutas.

---

## 10. Gases ideales

```
     ┌──────────────────────────┐
     │   P = ρ R T              │       P absoluta [Pa], T absoluta [K]
     │   P·v = R·T              │       v = volumen específico [m³/kg]
     │   P·V = m·R·T            │
     └──────────────────────────┘

R = R_universal / M       R_u = 8314 J/(kmol·K)
```

| Gas | `M` [kg/kmol] | `R` [J/(kg·K)] | `k = c_p/c_v` |
|---|---|---|---|
| Aire | 28.97 | 287.0 | 1.400 |
| Nitrógeno N₂ | 28.01 | 296.8 | 1.400 |
| Oxígeno O₂ | 32.00 | 259.8 | 1.395 |
| Dióxido de carbono CO₂ | 44.01 | 188.9 | 1.289 |
| Helio He | 4.003 | 2077 | 1.667 |
| Hidrógeno H₂ | 2.016 | 4124 | 1.405 |
| Vapor de agua | 18.02 | 461.5 | 1.327 |
| Metano CH₄ | 16.04 | 518.3 | 1.299 |

**Uso típico:** hallar la densidad del aire en condiciones reales.

*Ejemplo:* aire a 3 bar manométricos y 45 °C en un tanque de compresor:
```
P_abs = 300 + 101.3 = 401.3 kPa
T = 45 + 273.15 = 318.15 K
ρ = P/(RT) = 401300 / (287 × 318.15) = 4.40 kg/m³
```
(contra 1.204 kg/m³ del aire ambiente → 3.65 veces más denso ✅ tiene sentido)

**¿Cuándo falla el modelo de gas ideal?** Cuando el gas está cerca de
condensarse: alta presión y/o baja temperatura. Regla: es válido si
`T > 2 T_crítica` o `P < 0.1 P_crítica`. Para aire a condiciones ambientales el
error es < 1 %.

---

## 11. Resumen de la unidad

### Mapa de propiedades

```
PROPIEDAD              SÍMBOLO   UNIDAD SI    ¿PARA QUÉ SIRVE?
─────────────────────────────────────────────────────────────────────────
Densidad                 ρ        kg/m³       Base de TODO (masa, presión, inercia)
Peso específico          γ = ρg   N/m³        Hidrostática, cargas en metros
Densidad relativa        SG       —           Comparar fluidos rápido
Presión                  P        Pa          Fuerzas, energía, todo
Módulo volumétrico       E_v      Pa          ¿Es compresible? Velocidad del sonido
Viscosidad dinámica      μ        Pa·s        Esfuerzo cortante, pérdidas, Reynolds
Viscosidad cinemática    ν = μ/ρ  m²/s        Reynolds, difusión de momentum
Tensión superficial      σ        N/m         Gotas, capilaridad, microfluídica
Presión de vapor         P_v      Pa          Cavitación, NPSH
Constante del gas        R        J/(kg·K)    Densidad de gases, neumática
```

### Checklist de dominio ✅

Antes de pasar a la Unidad 2, deberías poder:

- [ ] Definir "fluido" en términos de esfuerzo cortante y explicar la diferencia
      con un sólido usando `τ = Gγ` vs `τ = μ du/dy`
- [ ] Convertir entre `ρ`, `γ` y `SG` sin dudar
- [ ] Convertir presión entre Pa, kPa, bar, psi, atm, mmHg y m.c.a.
- [ ] Explicar la diferencia entre presión absoluta, manométrica y de vacío, y
      saber cuál usar en cada tipo de problema
- [ ] Calcular el esfuerzo cortante en una película de aceite y el par de un
      cojinete
- [ ] Explicar por qué `μ` sube con `T` en gases y baja en líquidos
- [ ] Distinguir `μ` de `ν` y saber cuál es mayor en aire vs agua
- [ ] Identificar un fluido no newtoniano por su gráfica `τ` vs `du/dy`
- [ ] Calcular el ascenso capilar y saber cuándo la tensión superficial importa
- [ ] Explicar qué es la cavitación, dónde ocurre y cómo evitarla
- [ ] Calcular la densidad de un gas con `P = ρRT` usando **absolutas**

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Usar presión manométrica en `P = ρRT` | **Siempre absoluta** en gas ideal |
| 2 | Confundir `γ` (N/m³) con `SG` (adimensional) | Revisa unidades |
| 3 | Confundir `μ` con `ν` | `ν = μ/ρ`, unidades m²/s |
| 4 | Decir "el aire es menos viscoso que el agua" sin más | Cierto para `μ`, **falso** para `ν` |
| 5 | Olvidar convertir °C a K | `K = °C + 273.15` |
| 6 | Poner `μ` de líquido subiendo con la temperatura | En líquidos **baja** |
| 7 | Usar `ΔP = 4σ/R` para una gota | `4σ/R` es para **pompa de jabón** (2 superficies); gota es `2σ/R` |
| 8 | Pensar que la cavitación es "el agua hirviendo por calor" | Hierve por **caída de presión** a temperatura constante |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md#unidad-1--propiedades-de-los-fluidos) — problemas 1 al 5.

### 🧮 Herramienta

Abre [`herramientas/simulador-fluidos.html`](./herramientas/simulador-fluidos.html):
pestañas **Unidades** y **Propiedades** para practicar conversiones y ver cómo
cambian `ρ`, `μ` y `ν` del agua y del aire con la temperatura.

---

[⬅ Índice](./README.md) · [Siguiente: U2 Estática de fluidos ➡](./02-estatica-de-fluidos.md)
