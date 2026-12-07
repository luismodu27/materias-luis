# Unidad 6 · Flujo externo — capa límite, arrastre y sustentación

[⬅ Índice](./README.md) · [⬅ U5 Flujo en tuberías](./05-flujo-en-tuberias.md) · [Siguiente: U7 Turbomaquinaria ➡](./07-turbomaquinaria.md)

> **Objetivo:** calcular las fuerzas que un fluido ejerce sobre un cuerpo
> sumergido en él: arrastre (`F_D`) y sustentación (`F_L`). Es lo que necesitas
> para drones, vehículos, ventiladores, disipadores de calor y aerodinámica en
> general.

---

## Contenido

1. [Flujo interno vs externo](#1-flujo-interno-vs-externo)
2. [La capa límite](#2-la-capa-límite--la-idea-de-prandtl)
3. [Capa límite laminar y turbulenta sobre placa plana](#3-capa-límite-sobre-una-placa-plana)
4. [Separación de la capa límite](#4-separación-de-la-capa-límite)
5. [Arrastre](#5-arrastre-drag)
6. [Coeficientes de arrastre de cuerpos comunes](#6-coeficientes-de-arrastre-de-cuerpos-comunes)
7. [La crisis del arrastre](#7-la-crisis-del-arrastre-por-qué-las-pelotas-de-golf-tienen-hoyuelos)
8. [Sustentación](#8-sustentación-lift)
9. [Aplicaciones mecatrónicas](#9-aplicaciones-mecatrónicas)
10. [Resumen y checklist](#10-resumen-de-la-unidad)

---

## 1. Flujo interno vs externo

| | **Interno** (Unidad 5) | **Externo** (esta unidad) |
|---|---|---|
| Geometría | El fluido está confinado por paredes | El fluido rodea un cuerpo, sin frontera lejana |
| Ejemplo | Tubería, ducto, canal | Ala, auto, pelota, edificio, dron |
| Interés principal | Caída de presión, caudal | **Fuerza sobre el cuerpo** |
| Longitud característica | Diámetro `D` | Longitud del cuerpo `L`, `D`, o cuerda `c` |
| Transición | `Re_D ≈ 2300` | `Re_x ≈ 5×10⁵` (placa plana) |
| Región viscosa | Ocupa **todo** el tubo (desarrollado) | **Solo** la capa límite, delgada |

---

## 2. La capa límite — la idea de Prandtl

Antes de 1904, la mecánica de fluidos tenía un problema vergonzoso: la teoría de
flujo ideal (sin viscosidad) predecía que **el arrastre sobre cualquier cuerpo es
cero** (la "paradoja de D'Alembert"), lo cual obviamente es falso.

**Ludwig Prandtl (1904)** resolvió esto con una sola idea:

> Los efectos viscosos están **confinados a una capa delgadísima pegada a la
> superficie** (la *capa límite*). Fuera de ella, el flujo se comporta como si no
> hubiera viscosidad.

```
        V∞ ────────────────────────────────────────────────►
        V∞ ────────────────────────────────────────────────►
        V∞ ─────────────────────────────────────────────►        FLUJO LIBRE
        V∞ ────────────────────────────────────────►             (no viscoso,
        V∞ ────────────────────────────────►                      Bernoulli vale)
             ╭─────────────────────────────
        ────╱ ────────►      δ(x)             ← ESPESOR de capa límite
        ──╱ ─────►                               (crece con x)
        ─╱ ──►
        ╱─►
   ═══════════════════════════════════════════════════════  PLACA
    x=0                                                x
```

**Definición del espesor `δ`:** la distancia desde la pared donde
`u = 0.99 V∞`. Es convencional (el 99 %), porque el perfil se acerca
asintóticamente.

**Órdenes de magnitud:** sobre el ala de un avión, `δ` es de milímetros; sobre un
auto, de centímetros. **Es delgadísima comparada con el cuerpo**, y en ella pasa
toda la física interesante.

### 2.1 Otras definiciones de espesor

| Espesor | Símbolo | Significado |
|---|---|---|
| **Espesor de capa límite** | `δ` | Donde `u = 0.99 V∞` |
| **Espesor de desplazamiento** | `δ*` | Cuánto se "desplaza" hacia afuera el flujo libre por el déficit de masa. `δ* = ∫(1 − u/V∞) dy` |
| **Espesor de cantidad de movimiento** | `θ` | Déficit de momentum. `θ = ∫(u/V∞)(1 − u/V∞) dy`. **`F_D = ρ V∞² θ b`** |

`δ*` es el que se usa para corregir la geometría en diseño aerodinámico:
efectivamente el cuerpo "se ve" más grueso de lo que es.

---

## 3. Capa límite sobre una placa plana

### 3.1 Número de Reynolds local

```
Re_x = ρ V∞ x / μ = V∞ x / ν
```

Nota que se usa `x` = distancia desde el **borde de ataque**, no una dimensión
fija. Por eso la capa límite empieza laminar y se vuelve turbulenta más adelante.

```
     Transición:   Re_x,crítico ≈ 5 × 10⁵
```

(Puede ir de `10⁵` a `3×10⁶` según la rugosidad y la turbulencia de la corriente
libre; se usa `5×10⁵` como valor estándar.)

```
   |←── LAMINAR ──→|← TRANS →|←──── TURBULENTA ────→|
                             ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
           ╭───────╮      ╭──╯                       ← δ crece MÁS RÁPIDO
      ╭────╯        ╰─────╯                            en la turbulenta
   ══════════════════════════════════════════════════
   x=0        Re_x = 5×10⁵
```

### 3.2 Fórmulas — capa límite LAMINAR (solución de Blasius)

```
     ┌────────────────────────────────────────────────┐
     │  δ/x   = 4.91 / √Re_x       (algunos: 5.0)     │
     │  δ*/x  = 1.72 / √Re_x                          │
     │  θ/x   = 0.664 / √Re_x                         │
     │  C_f,x = 0.664 / √Re_x       (local)           │
     │  C_D   = 1.328 / √Re_L       (promedio)        │
     └────────────────────────────────────────────────┘
```

### 3.3 Fórmulas — capa límite TURBULENTA

```
     ┌────────────────────────────────────────────────┐
     │  δ/x   = 0.38 / Re_x^(1/5)                     │
     │  δ*/x  = 0.048 / Re_x^(1/5)                    │
     │  C_f,x = 0.059 / Re_x^(1/5)     (local)        │
     │  C_D   = 0.074 / Re_L^(1/5)     (promedio,     │
     │                        5×10⁵ < Re_L < 10⁷)     │
     └────────────────────────────────────────────────┘
```

**Placa con transición (laminar al inicio, turbulenta después):**
```
C_D = 0.074/Re_L^(1/5) − 1742/Re_L        (5×10⁵ < Re_L < 10⁷)
```

### 3.4 Esfuerzo cortante y fuerza

```
τ_w = C_f,x · (½ ρ V∞²)                        [Pa]  local
F_D = C_D · (½ ρ V∞²) · A                      [N]   total, A = área de la superficie
```

> ⚠️ En placa plana, `A` es el **área de la superficie mojada** (largo × ancho, y
> ×2 si el flujo pasa por ambas caras). En cuerpos romos (esfera, auto) `A` es el
> **área frontal proyectada**. **Es un cambio de convención que confunde mucho.**

### 3.5 Ejemplo resuelto

> Aire a 20 °C fluye a 10 m/s sobre una placa plana de 2 m de largo y 1 m de
> ancho. Calcula: (a) dónde ocurre la transición, (b) `δ` al final de la placa,
> (c) la fuerza de arrastre sobre una cara.

```
DATOS: ρ = 1.204 kg/m³, ν = 1.516×10⁻⁵ m²/s, V∞ = 10 m/s, L = 2 m, b = 1 m

(a) TRANSICIÓN
    Re_x,cr = 5×10⁵ = V∞ x_cr/ν
    x_cr = 5×10⁵ × 1.516×10⁻⁵/10 = 0.758 m
    → la capa es laminar los primeros 76 cm, luego turbulenta.

(b) ESPESOR AL FINAL (x = 2 m)
    Re_L = (10)(2)/1.516×10⁻⁵ = 1.319×10⁶     → turbulenta
    δ = 0.38 L/Re_L^(1/5) = 0.38(2)/(1.319×10⁶)^0.2
      (1.319×10⁶)^0.2 = e^(0.2 ln 1.319e6) = e^(0.2 × 14.093) = e^2.8186 = 16.76
    δ = 0.76/16.76 = 0.0453 m = 4.5 cm

    Comparación: si fuera laminar todo el camino,
    δ = 4.91(2)/√(1.319×10⁶) = 9.82/1148.5 = 0.0085 m = 0.85 cm
    → la capa turbulenta es 5 veces más gruesa. ✅ Coherente.

(c) ARRASTRE (con transición)
    C_D = 0.074/Re_L^0.2 − 1742/Re_L = 0.074/16.76 − 1742/1.319×10⁶
        = 0.004415 − 0.001321 = 0.003094
    A = 2 × 1 = 2 m²
    F_D = C_D (½ρV∞²) A = 0.003094 × ½(1.204)(10²) × 2
        = 0.003094 × 60.2 × 2 = 0.373 N
```

**0.37 N sobre 2 m² a 36 km/h.** El arrastre de fricción es pequeño — por eso los
cuerpos aerodinámicos (que solo tienen fricción) tienen tan poco arrastre.

---

## 4. Separación de la capa límite

### 4.1 Qué es

La capa límite puede **desprenderse** de la superficie cuando el fluido tiene que
avanzar contra una presión creciente (**gradiente de presión adverso**).

```
   GRADIENTE FAVORABLE (dP/dx < 0)      GRADIENTE ADVERSO (dP/dx > 0)
   El fluido acelera → capa pegada      El fluido frena → puede SEPARARSE

        ────►────►────►                    ────►──►─►  ↺ ↺ ↺
       ╱                                            ╲  ESTELA
      ╱                                              ╲ (recirculación)
   ══╱══════════════                         ═════════╲═══════
```

**Física:** el fluido cerca de la pared ya viene frenado por la viscosidad. Si
además le pides subir "cuesta arriba" de presión, se queda sin energía, se detiene
y **se invierte** el flujo. Ahí se despega la capa límite.

### 4.2 Consecuencias

1. Se forma una **estela** ancha de baja presión detrás del cuerpo.
2. La presión en la parte trasera **no se recupera** → aparece una diferencia de
   presión frente-atrás → **arrastre de presión (o de forma)**, que puede ser
   mucho mayor que el de fricción.
3. La estela es inestable → vibración, ruido, desprendimiento de vórtices.

### 4.3 Cómo se retrasa la separación

| Técnica | Cómo funciona |
|---|---|
| **Hacer el cuerpo aerodinámico** (streamlining) | El gradiente adverso se reparte a lo largo, es más suave |
| **Provocar turbulencia** en la capa límite | La capa turbulenta tiene más energía cerca de la pared y aguanta más antes de separarse (**hoyuelos de la pelota de golf**, generadores de vórtices en alas) |
| **Succión** de la capa límite | Se aspira el fluido lento por ranuras |
| **Soplado** | Se inyecta fluido rápido |
| **Álabes directores** | En codos y difusores |

> ⭐ **Idea contraintuitiva pero clave:** una capa límite **turbulenta** tiene
> MÁS fricción, pero se separa MÁS TARDE. En cuerpos romos, retrasar la
> separación reduce tanto el arrastre de presión que el arrastre **total baja**,
> aunque suba la fricción. Ese es el truco de los hoyuelos.

---

## 5. Arrastre (drag)

### 5.1 Definiciones

```
     ┌────────────────────────────────────────────────┐
     │   F_D = C_D · (½ ρ V² ) · A                    │
     │   F_L = C_L · (½ ρ V² ) · A                    │
     └────────────────────────────────────────────────┘
```

- `F_D` = **arrastre**: componente de la fuerza **PARALELA** al flujo
- `F_L` = **sustentación**: componente **PERPENDICULAR** al flujo
- `A` = área de referencia (¡ver abajo!)
- `½ρV²` = **presión dinámica** `q`

### 5.2 ⚠️ Qué área usar

| Tipo de cuerpo | Área de referencia `A` |
|---|---|
| **Cuerpos romos** (auto, esfera, cilindro, edificio) | **Área frontal proyectada** (la sombra vista de frente) |
| **Cuerpos aerodinámicos delgados** (placa plana, casco de barco) | **Área de superficie mojada** |
| **Alas y perfiles** | **Área en planta** = cuerda × envergadura |

**Siempre di qué área usaste.** Un `C_D` sin su área de referencia no significa nada.

### 5.3 Los dos tipos de arrastre

```
ARRASTRE TOTAL = ARRASTRE DE FRICCIÓN + ARRASTRE DE PRESIÓN (o de forma)
                        ↑                        ↑
              esfuerzos cortantes        distribución de presión
              tangenciales               desigual frente/atrás
```

| Cuerpo | Fricción | Presión |
|---|---|---|
| Placa plana **paralela** al flujo | **100 %** | 0 % |
| Perfil aerodinámico delgado | ~90 % | ~10 % |
| Auto moderno | ~10 % | ~90 % |
| Esfera | ~5 % | ~95 % |
| Placa plana **perpendicular** al flujo | 0 % | **100 %** |

> ⭐ **Regla:** entre más romo el cuerpo, más domina el arrastre de presión. Y el
> arrastre de presión se combate **con la forma** (aerodinámica), no puliendo la
> superficie. Pulir un ladrillo no lo hace aerodinámico.

### 5.4 Efecto de la forma — el caso ilustrativo

```
   Cilindro          Perfil aerodinámico       Perfil grueso
   C_D = 1.2         de igual arrastre         de igual espesor
                     C_D = 0.12                C_D ≈ 0.06
      ●              ◄══════════════════▶      ◄════════▶
     D=1             10 veces más largo        mismo D
                     PERO mismo arrastre       10× MENOS arrastre
```

Un perfil aerodinámico **10 veces más largo** que el cilindro tiene el **mismo**
arrastre. O visto al revés: con el mismo espesor, el perfil tiene **10 veces
menos** arrastre.

---

## 6. Coeficientes de arrastre de cuerpos comunes

### 6.1 Cuerpos 2D y 3D (`Re > 10⁴`, con área frontal)

| Cuerpo | `C_D` |
|---|---|
| **Placa plana perpendicular al flujo** | 1.98 (2D infinita) / 1.10 (cuadrada) |
| **Cilindro circular** (2D, `10⁴ < Re < 10⁵`) | 1.2 |
| **Cilindro circular** (`Re > 4×10⁵`, capa turbulenta) | 0.3 |
| **Esfera** (`10³ < Re < 2×10⁵`) | 0.5 |
| **Esfera** (`Re > 4×10⁵`) | 0.2 |
| **Semiesfera hueca, cara plana al flujo** | 1.17 |
| **Semiesfera hueca, cara curva al flujo** | 0.42 |
| Cubo, cara al flujo | 1.05 |
| Cubo, arista al flujo | 0.80 |
| Cono 60° (vértice al flujo) | 0.50 |
| Cuerpo aerodinámico (gota, relación 4:1) | 0.04 |
| Paracaídas | 1.3 |
| Persona de pie | 1.0 – 1.3 |
| Ciclista erguido / agazapado | 1.1 / 0.88 |

### 6.2 Vehículos (área frontal)

| Vehículo | `C_D` |
|---|---|
| Auto deportivo moderno | 0.28 – 0.32 |
| Sedán moderno | 0.28 – 0.35 |
| Auto de los años 20 | 0.70 – 0.90 |
| SUV / camioneta | 0.35 – 0.45 |
| Tráiler | 0.60 – 0.80 |
| Tráiler con deflectores | 0.55 – 0.65 |
| Autobús | 0.50 |
| Motocicleta con piloto | 0.50 – 0.90 |
| Tesla Model S / Mercedes EQS | 0.208 / **0.20** (récord de producción) |

### 6.3 Régimen de Stokes (esfera, `Re < 1`)

Para partículas muy pequeñas o fluidos muy viscosos:

```
     C_D = 24/Re          →          F_D = 3 π μ V D     (LEY DE STOKES)
```

**Velocidad terminal de una partícula esférica** (sedimentación):

```
     V_t = g D² (ρ_s − ρ_f) / (18 μ)
```

> 🔗 **Aplicaciones:** sedimentación en tratamiento de aguas, separación de
> partículas, viscosímetro de bola descendente, comportamiento de gotas de niebla
> y aerosoles. **También** es la base para calcular el tiempo de asentamiento de
> partículas en un tanque de aceite hidráulico (filtrado por gravedad).

### 6.4 Velocidad terminal (caso general)

Cuando el peso iguala al arrastre más la flotación:

```
W = F_D + F_B
ρ_s g V_cuerpo = C_D (½ρ_f V_t²) A + ρ_f g V_cuerpo

Para una esfera:   V_t = √( 4 g D (ρ_s − ρ_f) / (3 C_D ρ_f) )
```

Como `C_D` depende de `Re` que depende de `V_t`, **hay que iterar**.

**Ejemplo — paracaidista:** `m = 80 kg`, `A = 0.7 m²` (posición de caída libre),
`C_D = 1.2`, `ρ_aire = 1.2`:
```
V_t = √(2mg/(C_D ρ A)) = √(2(80)(9.81)/(1.2 × 1.2 × 0.7)) = √(1569.6/1.008) = 39.5 m/s = 142 km/h ✅
```
Con paracaídas abierto (`A = 30 m²`, `C_D = 1.3`):
```
V_t = √(1569.6/(1.3 × 1.2 × 30)) = √(33.5) = 5.8 m/s = 21 km/h ✅
```

---

## 7. La crisis del arrastre (por qué las pelotas de golf tienen hoyuelos)

Para una esfera lisa, `C_D` cae **abruptamente** de 0.5 a 0.2 alrededor de
`Re ≈ 3×10⁵`.

```
   C_D
   500┤╲
      │ ╲  C_D = 24/Re (Stokes)
    10┤   ╲
      │     ╲___
     1┤          ╲______
   0.5┤                 ‾‾‾‾‾‾‾‾‾‾‾‾╮        ← CRISIS DEL ARRASTRE
      │                              │╲
   0.2┤                              │ ╰────────────
   0.1┤                              │
      └──┬────┬────┬────┬────┬────┬──┼─┬────┬───► Re
        10⁻¹  10⁰  10¹  10²  10³  10⁴ │ 10⁵ 10⁶
                                    3×10⁵
```

**¿Por qué?** Al llegar a ese `Re`, la capa límite se vuelve **turbulenta antes de
separarse**. La capa turbulenta tiene más energía cinética cerca de la pared, así
que **aguanta más** el gradiente adverso y se separa **más atrás**. La estela se
angosta → menos arrastre de presión.

```
   CAPA LAMINAR (Re < 3×10⁵)          CAPA TURBULENTA (Re > 3×10⁵)
                                       
      ────►    ╱‾‾╲                       ────►    ╱‾‾╲
      ────►   │    │ ↺↺↺↺↺↺                ────►   │    │ ↺↺
      ────►    ╲__╱   ESTELA               ────►    ╲__╱  estela
              separa a 80°     ANCHA               separa a 120°  ANGOSTA
              C_D = 0.5                            C_D = 0.2
```

### La pelota de golf

Una pelota de golf viaja a `Re ≈ 10⁵`, **por debajo** de la crisis natural. Los
**hoyuelos** disparan artificialmente la turbulencia en la capa límite y adelantan
la crisis a `Re ≈ 4×10⁴`.

```
Pelota lisa a 10⁵:        C_D ≈ 0.5     → alcance ~ 60 m
Pelota con hoyuelos:      C_D ≈ 0.25    → alcance ~ 250 m
```

**Los hoyuelos duplican o triplican el alcance.** Además, junto con el efecto
Magnus del backspin, generan sustentación.

Lo mismo explica: las costuras de la pelota de beisbol, la superficie rugosa de
la pelota de cricket, y los generadores de vórtices en las alas de los aviones.

---

## 8. Sustentación (lift)

### 8.1 De dónde viene

La sustentación aparece cuando el flujo es **asimétrico** arriba y abajo del
cuerpo: el aire pasa más rápido por arriba → por Bernoulli, la presión arriba es
menor → hay una fuerza neta hacia arriba.

```
             ─────►  V rápida, P BAJA
        ╭─────────────────────╮
    ───►     PERFIL (airfoil)   ╲──────►
        ╰──────────────────────╯
             ─────►  V lenta, P ALTA
                    ↑↑↑↑↑↑
                  SUSTENTACIÓN
```

> ⚠️ **La explicación de "los dos caminos" es INCORRECTA.** No es cierto que las
> partículas que se separan en el borde de ataque tengan que reencontrarse atrás.
> La explicación rigurosa es la **circulación** (teorema de Kutta–Joukowski):
> `F_L' = ρ V Γ` por unidad de envergadura, donde `Γ = ∮V·ds` es la circulación
> alrededor del perfil. Bernoulli sigue siendo válido para calcular la presión
> **una vez conocido** el campo de velocidad.

### 8.2 Geometría de un perfil

```
                    ← cuerda c →
            Extradós (arriba)
        ╭───────────────────────╮
    ●  ╱                          ╲──────●
   BORDE                          BORDE
   DE ATAQUE      Intradós      DE SALIDA
   (leading edge)              (trailing edge)

   Ángulo de ataque α = ángulo entre la cuerda y la velocidad relativa
```

### 8.3 Curva `C_L` vs ángulo de ataque

```
   C_L
   1.6┤              ╭──╮  ← C_L,max
      │            ╱     ╲___  PÉRDIDA (STALL)
   1.2┤          ╱          ╲╲╲
      │        ╱                ╲
   0.8┤      ╱                    ╲
      │    ╱   ← zona LINEAL
   0.4┤  ╱      dC_L/dα ≈ 0.11/grado (2π por radián)
      │╱
     0┼────┬────┬────┬────┬────┬────► α [°]
      0    4    8   12   16   20
                        ↑
                   α_stall ≈ 15°
```

- **Zona lineal:** `C_L ≈ 2π α` (α en radianes) para perfiles delgados. Es
  resultado de la teoría de perfiles delgados.
- **Pérdida (stall):** a partir de ~15°, la capa límite **se separa** del extradós.
  `C_L` cae abruptamente y `C_D` se dispara. **El avión deja de volar.**
- Con **flaps y slats**, `C_L,max` sube de ~1.5 a ~3.0. Por eso se despliegan en
  despegue y aterrizaje.

### 8.4 Arrastre inducido (alas finitas)

En un ala real (envergadura finita), el aire de alta presión de abajo se escapa
por las puntas hacia arriba, creando **vórtices de punta de ala**. Esto genera
arrastre adicional:

```
     C_D,inducido = C_L² / (π · AR · e)

     AR = relación de aspecto = b²/A = envergadura²/área en planta
     e  = factor de eficiencia de Oswald (0.7 – 0.95)
```

> ⭐ **Por eso los planeadores tienen alas larguísimas y angostas** (`AR` alto →
> menos arrastre inducido) y los cazas las tienen cortas (maniobrabilidad).
> Los **winglets** (aletas verticales en la punta) reducen los vórtices y ahorran
> 3–5 % de combustible.

### 8.5 Efecto Magnus

Un cilindro o esfera que **gira** mientras avanza genera sustentación:

```
            ↻ giro
       ───►  ●  ───►    la superficie que gira EN CONTRA del flujo lo frena (P alta)
                        la que gira A FAVOR lo acelera (P baja)
                        → fuerza perpendicular
```

Explica el efecto de "chanfle" en el futbol, el topspin del tenis, la curva del
beisbol, y los **rotores Flettner** (barcos con cilindros giratorios en vez de
velas).

---

## 9. Aplicaciones mecatrónicas

### 9.1 Drones y multirrotores

**Empuje de una hélice (teoría del disco actuador):**
```
T = 2 ρ A v_i²         A = área del disco de la hélice
Potencia inducida:  P = T v_i = T^(3/2)/√(2ρA)
```

**Relaciones prácticas para control:**
```
T = k_T ρ n² D⁴        n = revoluciones por segundo
P = k_P ρ n³ D⁵
```

> ⭐ `T ∝ n²` es la relación que se linealiza alrededor del punto de operación
> para el controlador PID de altitud de un cuadricóptero. Y `P ∝ n³` explica por
> qué la autonomía cae tanto al cargar peso.

**Arrastre del fuselaje en vuelo horizontal:** `F_D = C_D ½ρV²A`. Es lo que
determina la velocidad máxima y el ángulo de inclinación necesario.

### 9.2 Disipadores de calor y ventiladores

- La transferencia de calor por convección forzada depende del `Re` y del
  espesor de la capa límite: `Nu = f(Re, Pr)`.
- Un disipador con **aletas** aumenta el área pero también la caída de presión.
  Hay un óptimo.
- El **punto de operación** de un ventilador de gabinete se calcula igual que el
  de una bomba: curva del ventilador ∩ curva de resistencia del gabinete
  (Unidad 7).

### 9.3 Vibración inducida por vórtices

Detrás de un cilindro se desprenden vórtices alternados (**calle de vórtices de
von Kármán**) a frecuencia:

```
f = St · V/D          St ≈ 0.21   (para 300 < Re < 2×10⁵)
```

Si `f` coincide con la frecuencia natural de la estructura → **resonancia**.

> 🔗 Causó el colapso del puente de **Tacoma Narrows** (1940) y hace "cantar" a
> los cables de alta tensión. También es el principio del **medidor de flujo tipo
> vórtice**.
>
> 🔗 **Mecanismos + Mecánica de materiales:** este es un caso donde tienes que
> calcular la frecuencia natural de una estructura (`ω_n = √(k/m)`) y compararla
> con la frecuencia de excitación fluida.

### 9.4 Robótica y vehículos autónomos

- El **arrastre aerodinámico** domina el consumo de un vehículo eléctrico arriba
  de ~60 km/h (`P = F_D V = C_D ½ρV³A` → **la potencia crece con `V³`**).
- Los **AUV** (vehículos submarinos autónomos) se diseñan con forma de gota
  (`C_D ≈ 0.1`) para maximizar autonomía.

**Ejemplo:** un auto con `C_D = 0.30`, `A = 2.2 m²`:
```
A 60 km/h (16.7 m/s):  F_D = 0.3(½)(1.2)(16.7²)(2.2) = 110 N → P = 1.84 kW
A 120 km/h (33.3 m/s): F_D = 0.3(½)(1.2)(33.3²)(2.2) = 440 N → P = 14.6 kW
```
**Duplicar la velocidad multiplica la potencia por 8.**

---

## 10. Resumen de la unidad

### Fórmulas maestras

```
CAPA LÍMITE — PLACA PLANA
  Re_x = V∞ x/ν             Transición en Re_x ≈ 5×10⁵

  Laminar:     δ/x = 4.91/√Re_x      C_D = 1.328/√Re_L
  Turbulenta:  δ/x = 0.38/Re_x^0.2   C_D = 0.074/Re_L^0.2
  Con transición: C_D = 0.074/Re_L^0.2 − 1742/Re_L

FUERZAS
  F_D = C_D (½ρV²) A            F_L = C_L (½ρV²) A
  τ_w = C_f (½ρV²)
  A = frontal (cuerpos romos) / mojada (placas) / en planta (alas)

ESFERA
  Stokes (Re<1):  C_D = 24/Re,  F_D = 3πμVD
  10³<Re<2×10⁵:   C_D ≈ 0.5
  Re>4×10⁵:       C_D ≈ 0.2    (crisis del arrastre)
  V_terminal = √(4gD(ρ_s−ρ_f)/(3C_D ρ_f))

PERFILES
  C_L ≈ 2π α  (α en rad, zona lineal)
  Stall en α ≈ 15°
  C_D,inducido = C_L²/(π AR e)         AR = b²/A

VÓRTICES
  f = St V/D,   St ≈ 0.21 para cilindro

POTENCIA
  P = F_D V = C_D (½ρV³) A     ← ¡crece con V³!
```

### Checklist de dominio ✅

- [ ] Explicar la idea de capa límite de Prandtl y por qué resolvió la paradoja
      de D'Alembert
- [ ] Distinguir `δ`, `δ*` y `θ`
- [ ] Calcular el punto de transición sobre una placa plana
- [ ] Calcular `δ` y `C_D` en régimen laminar y turbulento
- [ ] Explicar qué es la separación de capa límite y qué gradiente la causa
- [ ] Distinguir arrastre de fricción y de presión, y decir cuál domina en cada
      cuerpo
- [ ] Saber qué área de referencia usar en cada tipo de cuerpo
- [ ] Explicar la crisis del arrastre y los hoyuelos de la pelota de golf
- [ ] Calcular la velocidad terminal (con iteración si hace falta)
- [ ] Aplicar la ley de Stokes
- [ ] Explicar la curva `C_L` vs `α` y qué es el stall
- [ ] Explicar el arrastre inducido y por qué los planeadores tienen alas largas
- [ ] Calcular la frecuencia de desprendimiento de vórtices con Strouhal

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Usar `Re > 2300` como criterio de turbulencia en flujo externo | En placa plana es `Re_x > 5×10⁵` |
| 2 | Usar área mojada en un cuerpo romo | Cuerpos romos → **área frontal** |
| 3 | Creer que capa turbulenta = más arrastre siempre | En cuerpos romos, **reduce** el arrastre total |
| 4 | Explicar la sustentación con "los dos caminos" | Usa circulación / Kutta–Joukowski |
| 5 | Olvidar el arrastre inducido en alas finitas | `C_D,i = C_L²/(πARe)` |
| 6 | Usar `C_D` de esfera sin verificar el `Re` | Cambia de 24/Re a 0.5 a 0.2 |
| 7 | Olvidar iterar en velocidad terminal | `C_D` depende de `Re(V_t)` |
| 8 | Pensar que la potencia crece con `V²` | La **fuerza** con `V²`; la **potencia** con `V³` |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md) — sección de flujo externo.

### 🧮 Herramienta

Simulador → pestaña **Flujo externo**: calcula arrastre, sustentación, velocidad
terminal y capa límite sobre placa plana.

---

[⬅ Índice](./README.md) · [Siguiente: U7 Turbomaquinaria ➡](./07-turbomaquinaria.md)
