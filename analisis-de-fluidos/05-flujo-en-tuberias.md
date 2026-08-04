# Unidad 5 · Flujo viscoso en tuberías (flujo interno)

[⬅ Índice](./README.md) · [⬅ U4 Análisis dimensional](./04-analisis-dimensional-y-semejanza.md) · [Siguiente: U6 Flujo externo ➡](./06-flujo-externo.md)

> ⭐ **La unidad más aplicada del curso.** Aquí calculas de verdad: qué diámetro
> de tubo necesitas, cuánta presión pierdes, qué bomba comprar. Es lo que un
> ingeniero mecatrónico usa a diario en instalaciones, sistemas de enfriamiento,
> circuitos hidráulicos y neumáticos.

---

## Contenido

1. [Régimen laminar y turbulento — Reynolds](#1-régimen-laminar-y-turbulento--el-experimento-de-reynolds)
2. [Región de entrada](#2-región-de-entrada)
3. [Flujo laminar completamente desarrollado](#3-flujo-laminar-completamente-desarrollado)
4. [Flujo turbulento](#4-flujo-turbulento)
5. [Ecuación de Darcy–Weisbach](#5-ecuación-de-darcyweisbach--pérdidas-mayores)
6. [Diagrama de Moody y ecuación de Colebrook](#6-diagrama-de-moody-y-ecuación-de-colebrook)
7. [Pérdidas menores](#7-pérdidas-menores-accesorios)
8. [Los tres tipos de problema](#8-los-tres-tipos-de-problema)
9. [Secciones no circulares](#9-secciones-no-circulares--diámetro-hidráulico)
10. [Sistemas de tuberías](#10-sistemas-de-tuberías)
11. [Redes y método de Hardy Cross](#11-redes-de-tuberías--método-de-hardy-cross)
12. [Golpe de ariete](#12-golpe-de-ariete-un-vistazo)
13. [Resumen y checklist](#13-resumen-de-la-unidad)

---

## 1. Régimen laminar y turbulento — el experimento de Reynolds

### 1.1 El experimento (1883)

Osborne Reynolds inyectó un filamento de tinta en un tubo de vidrio con agua y
fue subiendo la velocidad:

```
BAJA VELOCIDAD (laminar)
  ────────────────────────────────  ← el filamento de tinta va RECTO
  ═══════════════════════════════
  ────────────────────────────────

VELOCIDAD MEDIA (transición)
  ──────────╱╲──╱╲───────────────  ← empieza a ondularse
  ═══════════════════════════════

ALTA VELOCIDAD (turbulento)
  ────╱╲╱╲░░░░░░░░░░░░░░░░░░░░░░░  ← se rompe y se MEZCLA por completo
  ═══════════════════════════════
```

### 1.2 El número de Reynolds

```
     ┌───────────────────────────────────────────────────┐
     │   Re = ρ V D / μ  =  V D / ν                      │
     │                                                    │
     │      = (fuerzas de INERCIA)/(fuerzas VISCOSAS)     │
     └───────────────────────────────────────────────────┘
```

**Interpretación física:**
- `Re` **bajo**: las fuerzas viscosas dominan y **amortiguan** cualquier
  perturbación. El flujo se mantiene ordenado → **laminar**.
- `Re` **alto**: la inercia domina; las perturbaciones **crecen** en vez de
  amortiguarse → **turbulento**.

### 1.3 Los valores críticos (para tubería circular)

```
     Re < 2300           →  LAMINAR
     2300 < Re < 4000    →  TRANSICIÓN (impredecible)
     Re > 4000           →  TURBULENTO
```

> ⚠️ **Estos números son solo para tubería circular con el diámetro como
> longitud característica.** Para placa plana la transición es `Re_x ≈ 5×10⁵`;
> para canal abierto, `Re ≈ 500` con radio hidráulico. **Nunca uses 2300 para
> flujo externo.**

> 💡 **En la práctica:** el 99 % del flujo de agua en tuberías de instalaciones
> es **turbulento**. El laminar solo aparece con aceites viscosos, tubos muy
> delgados o velocidades muy bajas (lubricación, microfluídica, jarabe, sangre en
> capilares).

**Ejemplo rápido:** agua a 20 °C en tubo de 1 pulgada (25.4 mm) a 1 m/s:
```
Re = (1)(0.0254)/(1.0×10⁻⁶) = 25 400   →  turbulento (muy)
```
Para que fuera laminar necesitarías `V < 0.09 m/s`. Casi imposible en la práctica.

Con aceite SAE 30 (`ν = 3.3×10⁻⁴`) en el mismo tubo a 1 m/s:
```
Re = (1)(0.0254)/(3.3×10⁻⁴) = 77   →  laminar
```

### 1.4 Diferencias prácticas entre regímenes

| | Laminar | Turbulento |
|---|---|---|
| Perfil de velocidad | Parábola muy puntiaguda | Casi plano ("tapón") |
| `V_max/V_prom` | **2.0** | ≈ 1.2 |
| Pérdida de carga | `h_L ∝ V` (lineal) | `h_L ∝ V^1.75...2` (casi cuadrática) |
| Factor de fricción | `f = 64/Re` (exacto) | Colebrook / Moody |
| Rugosidad | **No importa** | **Sí importa** mucho |
| Mezclado | Muy pobre | Excelente |
| Transferencia de calor | Baja | Alta |
| `α` (energía cinética) | 2.0 | ≈ 1.05 |
| `β` (momentum) | 1.33 | ≈ 1.02 |

> 🔗 **Mecatrónica:** en un intercambiador de calor quieres flujo **turbulento**
> (transfiere mejor). En un cojinete hidrodinámico quieres **laminar** (menos
> pérdidas). En un mezclador, turbulento. En microfluídica siempre es laminar,
> lo cual es un problema porque no puedes mezclar (se usan micromezcladores
> caóticos).

---

## 2. Región de entrada

Cuando el fluido entra a un tubo, el perfil de velocidad **no** está desarrollado
todavía. Va cambiando hasta que se estabiliza.

```
   Perfil uniforme        Capa límite creciendo        Perfil desarrollado
        ────►             ──►╲                              ─►╲
        ────►             ────►╲          ╱                ───►│
   ═════────►══════════════────►│════════│═══════════════════─►│═══════════
        ────►             ────►╱          ╲                ───►│
        ────►             ──►╱                                ─►╱
   |←───── LONGITUD DE ENTRADA L_e ────────→|←── DESARROLLADO ──→
```

En la región de entrada, la capa límite crece desde las paredes hasta que se
juntan en el centro. A partir de ahí el perfil ya no cambia.

```
     ┌─────────────────────────────────────────────┐
     │  Laminar:      L_e / D  =  0.05 · Re        │
     │  Turbulento:   L_e / D  =  1.359 · Re^(1/4) │
     │                L_e ≈ 10 D  (regla práctica) │
     └─────────────────────────────────────────────┘
```

**Ejemplos:**
```
Laminar, Re = 1000, D = 20 mm:   L_e = 0.05(1000)(0.02) = 1.0 m   (¡50 diámetros!)
Turbulento, Re = 10⁵, D = 20 mm: L_e = 1.359(10⁵)^0.25 (0.02) = 0.48 m (24 D)
```

> ⭐ **En la práctica:** para tuberías largas (`L > 50D`) se ignora la región de
> entrada. Pero es **crítica** para instalar instrumentos: un medidor de flujo
> necesita **10–20 diámetros de tubo recto aguas arriba** para leer bien. Si lo
> pones justo después de un codo, la lectura es basura.
>
> 🔗 **Unidad 8 (Instrumentación):** las normas ISO 5167 y AGA especifican
> exactamente cuántos diámetros rectos se requieren antes y después de cada
> medidor. Es un error de instalación clásico.

---

## 3. Flujo laminar completamente desarrollado

Este es el único caso donde se puede resolver **analíticamente**, sin
experimentos. Vale la pena entender la deducción porque es corta y bonita.

### 3.1 Deducción

Toma un cilindro de fluido de radio `r` y longitud `L` dentro del tubo. En estado
estacionario, `ΣF = 0`:

```
Fuerza de presión:   (P₁ − P₂)(πr²)
Fuerza cortante:     τ (2πrL)          ← se opone al movimiento

(P₁ − P₂)πr² = τ (2πrL)     →     τ = ΔP·r/(2L)
```

Sustituyendo la ley de Newton `τ = −μ du/dr` (negativo porque `u` decrece al
crecer `r`):

```
−μ du/dr = ΔP r/(2L)     →     du = −(ΔP/(2μL)) r dr
```

Integrando con la condición de no deslizamiento `u(R) = 0`:

```
     ┌────────────────────────────────────────────┐
     │   u(r) = (ΔP R²/(4μL)) · [1 − (r/R)²]      │  ← PERFIL PARABÓLICO
     └────────────────────────────────────────────┘
```

### 3.2 Resultados del flujo laminar

```
Velocidad máxima (en el centro):    u_max = ΔP R²/(4μL)

Velocidad promedio:                  V = u_max/2      ⭐

Perfil normalizado:                  u(r) = 2V [1 − (r/R)²]

Caudal (ley de HAGEN–POISEUILLE):
     ┌──────────────────────────────────────────┐
     │   Q = π D⁴ ΔP / (128 μ L)                │
     └──────────────────────────────────────────┘

Caída de presión:      ΔP = 128 μ L Q/(π D⁴) = 32 μ L V/D²

Pérdida de carga:      h_L = 32 μ L V/(ρ g D²)

Factor de fricción:
     ┌──────────────────┐
     │   f = 64 / Re    │   ← EXACTO, no aproximado
     └──────────────────┘

Esfuerzo en la pared:  τ_w = 8μV/D = f ρV²/8
```

### 3.3 La consecuencia más importante: `Q ∝ D⁴`

```
     ┌──────────────────────────────────────────────────────────┐
     │  Duplicar el diámetro multiplica el caudal por 16 (2⁴)   │
     └──────────────────────────────────────────────────────────┘
```

> 🔗 **Aplicaciones que esto explica:**
> - **Medicina:** una arteria obstruida al 50 % de su diámetro deja pasar solo
>   el 6 % del flujo. Por eso la arterioesclerosis es tan grave.
> - **Hidráulica:** una manguera de 1/4" vs una de 1/2" — la segunda pasa **16
>   veces** más aceite a la misma presión.
> - **Impresión 3D:** duplicar el diámetro de la boquilla cuadruplica... no, ¡16
>   veces el flujo de filamento a la misma presión de extrusión!
>
> ⚠️ **Ojo:** esto es exacto solo en **laminar**. En turbulento la dependencia es
> más cercana a `Q ∝ D^2.5`, que sigue siendo fuerte pero menos dramática.

### 3.4 Efecto de la inclinación

Si el tubo está inclinado un ángulo `θ`:

```
Q = π D⁴ (ΔP − ρ g L sen θ) / (128 μ L)
```

Es decir: la gravedad **ayuda** si el flujo baja y **estorba** si sube.

### 3.5 Flujo laminar entre placas paralelas

Caso adicional que a veces se pide (lubricación, microcanales):

```
u(y) = (ΔP/(2μL))(h² /4 − y²)          h = separación, y desde el centro
Q = ΔP h³ b/(12 μ L)                    b = ancho
V = 2 u_max/3
f = 96/Re                               con Re = ρV D_h/μ, D_h = 2h
```

Nota: `f = 96/Re`, **no** 64/Re. La constante depende de la geometría.

---

## 4. Flujo turbulento

### 4.1 Qué es la turbulencia

No hay solución analítica. La turbulencia es un flujo **caótico, tridimensional,
rotacional y no permanente**, con remolinos (*eddies*) de todos los tamaños.

Se describe estadísticamente: se separa cada variable en un promedio más una
fluctuación (**descomposición de Reynolds**):

```
u = ū + u'          donde  ū = promedio temporal,  u' = fluctuación
```

Al meter esto en Navier–Stokes aparecen unos términos extra, los **esfuerzos de
Reynolds** `−ρ u'v'`, que representan el transporte de cantidad de movimiento por
los remolinos:

```
τ_total = μ (dū/dy)  −  ρ u'v'
           ↑              ↑
       laminar       TURBULENTO (mucho mayor lejos de la pared)
```

> ⭐ **Idea clave:** en flujo turbulento los remolinos mezclan el fluido y
> transportan cantidad de movimiento mucho más eficientemente que la viscosidad
> molecular. Por eso el perfil es tan plano y las pérdidas tan grandes.

### 4.2 Estructura de la capa cerca de la pared

```
   Centro del tubo
        ┊
        ┊  CAPA EXTERNA (turbulenta, mezcla intensa)
        ┊
        ┊  CAPA DE TRASLAPE (logarítmica)
   ─────┊─  CAPA AMORTIGUADORA
   ▓▓▓▓▓▓▓  SUBCAPA VISCOSA (laminar, delgadísima)
   ╱╱╱╱╱╱╱  PARED
```

La **subcapa viscosa** es delgadísima (fracciones de milímetro) pero determina
todo: si las rugosidades de la pared son **más pequeñas** que ella, quedan
"sumergidas" y el tubo se comporta como **liso**. Si sobresalen, generan
remolinos extra y aumentan la fricción → **tubo rugoso**.

### 4.3 Perfil de velocidad turbulento

**Ley de potencia (aproximación práctica):**
```
u/u_max = (1 − r/R)^(1/n)          n ≈ 7 para Re ~ 10⁵
V/u_max = 2n²/((n+1)(2n+1)) ≈ 0.82   para n = 7
```

**Ley logarítmica (más precisa, capa de traslape):**
```
u⁺ = (1/κ) ln(y⁺) + B        κ ≈ 0.41,  B ≈ 5.0
```

Comparación de perfiles:

```
   LAMINAR                          TURBULENTO
     │    ╱‾‾╲                        │  ┌────────┐
     │   ╱     ╲                      │  │        │
     │  ╱       ╲                     │  │        │
     │ ╱         ╲                    │ ╱          ╲
     └─────────────                   └──────────────
   V_max/V = 2.0                    V_max/V ≈ 1.2
   (muy puntiagudo)                 (casi tapón)
```

---

## 5. Ecuación de Darcy–Weisbach — pérdidas mayores

```
     ┌────────────────────────────────────────────────────────┐
     │                                                         │
     │      h_L  =  f · (L/D) · (V²/2g)          [m]          │
     │                                                         │
     │      ΔP   =  f · (L/D) · (ρV²/2)          [Pa]         │
     │                                                         │
     └────────────────────────────────────────────────────────┘
```

- `h_L` = pérdida de carga por fricción ("pérdida mayor" o "primaria")
- `f` = **factor de fricción de Darcy** (adimensional)
- `L` = longitud del tubo, `D` = diámetro interior
- `V` = velocidad promedio

> ⚠️ **CUIDADO — dos factores de fricción distintos:**
>
> | | Símbolo | Relación |
> |---|---|---|
> | **Darcy** (el de esta ecuación, el del diagrama de Moody) | `f` | `f = 64/Re` laminar |
> | **Fanning** (usado en ingeniería química) | `f_F` o `C_f` | `f_F = f/4 = 16/Re` laminar |
>
> Si un dato te sale 4 veces mayor o menor de lo esperado, **es esto**. En este
> curso siempre usamos **Darcy**.

**Verificación rápida:** para laminar, `f = 64/Re` metido en Darcy–Weisbach debe
dar el resultado de Hagen–Poiseuille:
```
h_L = (64/Re)(L/D)(V²/2g) = (64μ/(ρVD))(L/D)(V²/2g) = 32μLV/(ρgD²)  ✅
```

### Fórmula alternativa: Hazen–Williams (solo agua)

En instalaciones hidráulicas de agua es común (especialmente en normas de
plomería mexicanas):

```
h_L = 10.67 L Q^1.852 / (C^1.852 · D^4.87)      [SI: Q en m³/s, D y L en m]
```
`C` = coeficiente de Hazen–Williams: 150 (PVC), 130 (hierro nuevo), 100 (hierro
viejo), 140 (cobre).

> ⚠️ **Limitación:** solo para agua a temperatura ambiente y `V` entre 0.6 y
> 3 m/s. **Darcy–Weisbach es universal**; Hazen–Williams es un atajo.

---

## 6. Diagrama de Moody y ecuación de Colebrook

### 6.1 De qué depende `f`

Del análisis dimensional (Unidad 4):

```
     f = f( Re , ε/D )
```

- `Re` = número de Reynolds
- `ε/D` = **rugosidad relativa** (adimensional)
- `ε` = altura promedio de las rugosidades de la pared [m]

### 6.2 Rugosidad absoluta `ε` de materiales comunes

| Material | `ε` [mm] | `ε` [ft] |
|---|---|---|
| Vidrio, plástico (PVC, PE), cobre estirado | 0 (liso) | 0 |
| Tubería de acero comercial / hierro forjado | 0.045 | 1.5×10⁻⁴ |
| Acero galvanizado | 0.15 | 5×10⁻⁴ |
| Hierro fundido (nuevo) | 0.26 | 8.5×10⁻⁴ |
| Hierro fundido (asfaltado) | 0.12 | 4×10⁻⁴ |
| Hierro forjado | 0.046 | 1.5×10⁻⁴ |
| Acero inoxidable | 0.002 | 7×10⁻⁶ |
| Concreto (acabado liso → rugoso) | 0.3 – 3.0 | 10⁻³ – 10⁻² |
| Madera cepillada | 0.18 – 0.9 | — |
| Hule flexible | 0.01 | — |
| Tubo corrugado | 3 – 10 | — |

> ⚠️ **`ε` NO es constante en el tiempo.** Una tubería de acero se corroe e
> incrusta: `ε` puede crecer 10 veces en 20 años. Para diseño se usa un `ε` de
> "tubería envejecida" o se aplica un factor de seguridad del 15–20 % en `h_L`.

### 6.3 Ecuación de Colebrook (1939)

```
     ┌────────────────────────────────────────────────────────────┐
     │   1/√f  =  −2 log₁₀ [ ε/(3.7 D)  +  2.51/(Re √f) ]         │
     └────────────────────────────────────────────────────────────┘
```

**Es implícita** (`f` está de los dos lados). El **diagrama de Moody** es
simplemente esta ecuación graficada.

### 6.4 Cómo resolver Colebrook

**(a) Iteración de punto fijo — para examen con calculadora**

```
f_{n+1} = [ −2 log₁₀( ε/(3.7D) + 2.51/(Re·√f_n) ) ]^(−2)
```
Empieza con `f₀ = 0.02`. Converge en 3–4 iteraciones.

**(b) Fórmulas explícitas — más rápidas, error < 2 %**

```
HAALAND (1983)   ← la más fácil de teclear
     1/√f = −1.8 log₁₀ [ (ε/(3.7D))^1.11 + 6.9/Re ]

SWAMEE–JAIN (1976)
     f = 0.25 / { log₁₀[ ε/(3.7D) + 5.74/Re^0.9 ] }²
     Válida para 10⁻⁶ < ε/D < 10⁻² y 5000 < Re < 10⁸
```

**(c) Leer el diagrama de Moody** — suficiente para 2 cifras significativas.

### 6.5 Las cuatro zonas del diagrama de Moody

```
  f
0.1 ┤▓▓
    │ ▓▓  ZONA                                              ZONA DE TURBULENCIA
0.05┤  ▓▓ LAMINAR                                           COMPLETAMENTE RUGOSA
    │   ▓▓ f=64/Re            ╭─────────────────────────  ε/D = 0.05
0.03┤    ▓▓                 ╱                ─────────────  ε/D = 0.01
    │     ▓▓   ╱╲         ╱     ─────────────────────────  ε/D = 0.002
0.02┤      ▓▓ ╱  ╲──────╱  ──────────────────────────────  ε/D = 0.0005
    │       ▓╱    ╲   ────────────────────────────────────  ε/D = 0.0001
0.01┤        ╲ TRANS-  ╲──────___________________________  LISO
    │         ╲ICIÓN     ────────────────___________
    └────┬────┬────┬────┬────┬────┬────┬────┬────┬────► Re
       10²  10³ 2300 10⁴  10⁵  10⁶  10⁷  10⁸
```

| Zona | Rango | Comportamiento de `f` |
|---|---|---|
| **1. Laminar** | `Re < 2300` | `f = 64/Re`. **La rugosidad NO importa.** Línea recta en log-log. |
| **2. Crítica/transición** | `2300 < Re < 4000` | Zona indefinida (sombreada). Evítala en diseño. |
| **3. Turbulenta lisa / transición** | `Re > 4000`, curvas descendentes | `f` depende de **`Re` y `ε/D`** |
| **4. Turbulencia completamente rugosa** | Curvas horizontales (`Re` alto) | `f` depende **solo de `ε/D`**. No cambia con `Re`. |

**Frontera de la zona completamente rugosa:**
```
Re > 3500/(ε/D)          →   f = [−2 log₁₀(ε/(3.7D))]⁻²   (fórmula de von Kármán)
```

> ⭐ **Zona completamente rugosa:** cuando las rugosidades sobresalen tanto de la
> subcapa viscosa que dominan por completo. Aquí `f` es **constante** y
> `h_L ∝ V²` exactamente. Es donde opera la mayoría de las tuberías industriales
> grandes.

### 6.6 Ejemplo resuelto

> Agua a 20 °C fluye a 2 m/s por un tubo de acero comercial de 5 cm de diámetro
> y 100 m de longitud. Calcula `h_L` y `ΔP`.

```
PASO 1 — Reynolds
  ν = 1.004×10⁻⁶ m²/s
  Re = VD/ν = (2)(0.05)/(1.004×10⁻⁶) = 99 600     → TURBULENTO

PASO 2 — Rugosidad relativa
  ε = 0.045 mm  →  ε/D = 0.045/50 = 0.0009

PASO 3 — Factor de fricción (Colebrook por punto fijo, f₀ = 0.02)

  Iteración 1:  √f = 0.1414
    ε/(3.7D) = 0.0009/3.7 = 2.432×10⁻⁴
    2.51/(Re√f) = 2.51/(99600 × 0.1414) = 1.783×10⁻⁴
    suma = 4.215×10⁻⁴  ;  log₁₀ = −3.3754  ;  −2(−3.3754) = 6.7508
    f = 1/6.7508² = 0.02194

  Iteración 2:  √f = 0.1481
    2.51/(99600 × 0.1481) = 1.702×10⁻⁴
    suma = 4.134×10⁻⁴  ;  log₁₀ = −3.3839  ;  6.7677
    f = 1/6.7677² = 0.02184

  Iteración 3:  converge → f = 0.0218

  Verificación con Haaland:
    1/√f = −1.8 log₁₀[(0.0009/3.7)^1.11 + 6.9/99600]
         = −1.8 log₁₀[(2.432×10⁻⁴)^1.11 + 6.928×10⁻⁵]
         = −1.8 log₁₀[9.72×10⁻⁵ + 6.928×10⁻⁵] = −1.8 log₁₀(1.665×10⁻⁴)
         = −1.8(−3.7785) = 6.801  →  f = 0.0216   ✅ (0.9 % de diferencia)

PASO 4 — Pérdida de carga
  h_L = f (L/D)(V²/2g) = 0.0218 × (100/0.05) × (2²/(2×9.81))
      = 0.0218 × 2000 × 0.2039 = 8.89 m de columna de agua

PASO 5 — Caída de presión
  ΔP = ρ g h_L = 998 × 9.81 × 8.89 = 87 030 Pa = 87.0 kPa  (≈ 12.6 psi)
```

**Interpretación:** para vencer solo la fricción de 100 m de tubo hacen falta
8.9 m de carga. Si además hay que subir el agua 20 m, la bomba debe dar 29 m.

---

## 7. Pérdidas menores (accesorios)

Cada codo, válvula, expansión o contracción genera turbulencia extra y disipa
energía.

```
     ┌─────────────────────────────────────────┐
     │   h_L,menor  =  K_L · V²/2g             │
     └─────────────────────────────────────────┘
```

`K_L` = **coeficiente de pérdida** (adimensional), determinado experimentalmente.

> ⚠️ **El nombre "menores" engaña.** En una instalación compacta —un tablero
> hidráulico, un sistema de enfriamiento de un gabinete, una máquina— las
> pérdidas en accesorios pueden ser **el 80 % del total**. Solo son "menores" en
> acueductos de kilómetros.

### 7.1 Tabla de coeficientes `K_L`

| Accesorio | `K_L` |
|---|---|
| **ENTRADAS** | |
| Entrada reentrante (tubo que se mete al tanque) | 0.8 |
| Entrada de borde agudo | **0.5** |
| Entrada ligeramente redondeada (`r/D = 0.1`) | 0.12 |
| Entrada bien redondeada (`r/D ≥ 0.2`) | **0.03** |
| **SALIDAS** | |
| Salida a un depósito (cualquier geometría) | **1.0** |
| **CODOS** | |
| Codo 90° roscado, radio corto | 0.9 |
| Codo 90° bridado, radio largo | 0.3 |
| Codo 90° de radio largo (`R/D = 4`) | 0.2 |
| Codo 45° | 0.4 |
| Codo 180° (retorno) | 0.2 – 1.5 |
| Codo a inglete 90° sin álabes | 1.1 |
| Codo a inglete 90° con álabes directores | 0.2 |
| **TES** | |
| Te, flujo directo (paso recto) | 0.2 |
| Te, flujo por la rama (a 90°) | 1.0 |
| **VÁLVULAS** | |
| Válvula de globo, totalmente abierta | **10** |
| Válvula de compuerta, totalmente abierta | **0.2** |
| Válvula de compuerta, 1/2 abierta | 2.1 |
| Válvula de compuerta, 1/4 abierta | 17 |
| Válvula de bola, totalmente abierta | 0.05 |
| Válvula de ángulo, abierta | 5 |
| Válvula check (retención) tipo columpio | 2 |
| Válvula de pie con filtro | 15 |
| Válvula de mariposa, abierta | 0.3 |
| **CAMBIOS DE SECCIÓN** | |
| Expansión brusca | `(1 − A₁/A₂)²` — ver §7.2 |
| Contracción brusca | 0.5(1 − A₂/A₁) aprox. |
| Expansión gradual (difusor, 20°) | 0.3 |
| Contracción gradual (boquilla) | 0.05 |

> ⚠️ **¿Cuál `V` uso?** Casi siempre la del **tubo de menor diámetro** (mayor
> velocidad). Para expansiones se usa la velocidad **aguas arriba** (`V₁`); para
> contracciones, la de **aguas abajo** (`V₂`). Verifica siempre la convención de
> la tabla que uses.

### 7.2 Expansión brusca — el único caso con solución teórica

Aplicando momentum + energía a una expansión súbita se obtiene exactamente:

```
h_L = (V₁ − V₂)²/2g = (1 − A₁/A₂)² · V₁²/2g     →     K_L = (1 − A₁/A₂)²
```

**Caso extremo — salida a un depósito grande** (`A₂ → ∞`):
```
K_L = 1.0      →     h_L = V²/2g
```

> ⭐ **Significa que TODA la energía cinética se pierde al descargar en un
> depósito.** Es la razón por la que las descargas de bomba a tanques abiertos
> usan difusores: para recuperar parte de esa energía.

### 7.3 Longitud equivalente

Otra forma (muy usada en catálogos y en hidráulica industrial) es expresar cada
accesorio como una longitud de tubo recto que produciría la misma pérdida:

```
     L_eq = K_L · D / f
```

Entonces:
```
h_L,total = f · ((L + ΣL_eq)/D) · V²/2g
```

**Ejemplo:** una válvula de globo (`K = 10`) en un tubo de 2" (`D = 0.0525 m`)
con `f = 0.022`:
```
L_eq = 10 × 0.0525/0.022 = 23.9 m
```
**¡Una sola válvula de globo equivale a 24 metros de tubo!** Por eso en sistemas
de bombeo se prefieren válvulas de compuerta o de bola para el paso normal, y las
de globo solo donde se necesita regular.

### 7.4 Coeficiente de flujo `C_v` / `K_v` (válvulas comerciales)

Los catálogos de válvulas no dan `K_L`, dan `C_v`:

```
Sistema inglés:  Q [gpm] = C_v √(ΔP [psi] / SG)
Sistema métrico: Q [m³/h] = K_v √(ΔP [bar] / SG)

Conversión:  C_v = 1.156 K_v
Relación con K_L:  C_v = 29.9 D²/√K_L   (D en pulgadas)
```

> 🔗 **Mecatrónica:** para dimensionar una servoválvula proporcional o una
> electroválvula, el fabricante da `C_v`. Con eso calculas la caída de presión a
> tu caudal de trabajo y verificas que el actuador reciba la presión necesaria.
> Este cálculo lo harás mucho en *Sistemas hidráulicos y neumáticos*.

---

## 8. Los tres tipos de problema

Todo problema de tubería simple cae en una de estas tres categorías:

```
╔══════════════════════════════════════════════════════════════════════════╗
║ TIPO 1: DADOS Q (o V), D, L, ε  →  HALLAR h_L o ΔP        [DIRECTO]      ║
║                                                                           ║
║   1. V = Q/A                                                              ║
║   2. Re = VD/ν                                                            ║
║   3. f  (Colebrook / Moody / Haaland)                                     ║
║   4. h_L = f(L/D)(V²/2g) + ΣK_L V²/2g                                     ║
╠══════════════════════════════════════════════════════════════════════════╣
║ TIPO 2: DADOS h_L, D, L, ε  →  HALLAR Q                   [ITERATIVO]    ║
║                                                                           ║
║   Método A (iteración):                                                   ║
║     1. Supón f (ej. 0.02, o el de la zona rugosa)                        ║
║     2. Despeja V de h_L = f(L/D)(V²/2g) + ΣK V²/2g                       ║
║     3. Calcula Re, recalcula f                                            ║
║     4. Repite hasta convergencia (2–3 vueltas)                            ║
║                                                                           ║
║   Método B (Swamee–Jain explícito, sin iterar):                           ║
║     Q = −0.965 D²√(gD h_L/L) · ln[ ε/(3.7D) + 1.784ν√(L/(gD³h_L)) ]      ║
╠══════════════════════════════════════════════════════════════════════════╣
║ TIPO 3: DADOS Q, h_L, L, ε  →  HALLAR D                   [ITERATIVO]    ║
║                                                                           ║
║   Método A (iteración):                                                   ║
║     1. Supón D (o supón V razonable: 1–3 m/s para agua)                  ║
║     2. Calcula h_L y compara con el permitido                             ║
║     3. Ajusta D y repite                                                  ║
║     4. Redondea al diámetro COMERCIAL inmediato superior                  ║
║                                                                           ║
║   Método B (Swamee–Jain explícito):                                       ║
║     D = 0.66 [ ε^1.25 (LQ²/(g h_L))^4.75 + νQ^9.4 (L/(g h_L))^5.2 ]^0.04 ║
╚══════════════════════════════════════════════════════════════════════════╝
```

> 💡 **Velocidades recomendadas de diseño** (memorízalas, sirven para arrancar
> cualquier iteración y para "sanity check"):
>
> | Servicio | Velocidad recomendada |
> |---|---|
> | Succión de bomba (agua) | 0.6 – 1.5 m/s |
> | Descarga de bomba (agua) | 1.5 – 3.0 m/s |
> | Líneas de agua en general | 1.0 – 3.0 m/s |
> | Aceite hidráulico — succión | 0.6 – 1.2 m/s |
> | Aceite hidráulico — presión | 3 – 6 m/s |
> | Aceite hidráulico — retorno | 1.5 – 3 m/s |
> | Aire comprimido | 6 – 15 m/s |
> | Vapor | 25 – 60 m/s |
> | Ductos de aire acondicionado | 5 – 10 m/s |
>
> Velocidades mayores → ruido, erosión, golpe de ariete y pérdidas excesivas.
> Velocidades menores → tubería innecesariamente cara y sedimentación.

### 8.1 Ejemplo Tipo 2 resuelto

> Un tanque descarga por un tubo de PVC de 40 mm y 60 m de longitud, con una
> diferencia de nivel de 12 m. Hay entrada de borde agudo (`K = 0.5`), 3 codos de
> 90° (`K = 0.9` c/u) y una válvula de compuerta abierta (`K = 0.2`). Halla `Q`.

```
DATOS:  D = 0.04 m,  L = 60 m,  ε ≈ 0 (PVC liso),  Δz = 12 m
        ΣK = 0.5 + 3(0.9) + 0.2 + 1.0 (salida) = 4.4
        A = π(0.04)²/4 = 1.2566×10⁻³ m²,  ν = 1.004×10⁻⁶ m²/s

ECUACIÓN DE ENERGÍA (tanque → salida):
  Δz = [f(L/D) + ΣK] V²/2g
  12 = [f(1500) + 4.4] V²/19.62
  V² = 235.4/(1500 f + 4.4)

ITERACIÓN 1:  f = 0.02
  V² = 235.4/(30 + 4.4) = 6.843  →  V = 2.616 m/s
  Re = 2.616(0.04)/1.004e−6 = 104 200
  Colebrook liso: 1/√f = −2 log₁₀(2.51/(Re√f))
     con √f=0.1414: 2.51/(104200×0.1414)=1.704e−4; log=−3.7684; ×(−2)=7.5368
     f = 1/7.5368² = 0.01761

ITERACIÓN 2:  f = 0.01761
  V² = 235.4/(26.42 + 4.4) = 7.638  →  V = 2.764 m/s
  Re = 110 100
     √f = 0.1327: 2.51/(110100×0.1327)=1.718e−4; log=−3.7649; 7.5298
     f = 0.01764   ✅ convergió

RESULTADO:
  V = 2.76 m/s
  Q = V A = 2.764 × 1.2566e−3 = 3.474×10⁻³ m³/s = 3.47 L/s = 12.5 m³/h

VERIFICACIÓN de la repartición de pérdidas:
  h_fricción = f(L/D)V²/2g = 0.01764(1500)(0.3893) = 10.30 m   (86 %)
  h_menores  = 4.4 × 0.3893 = 1.71 m                            (14 %)
  Total = 12.01 m ≈ 12 m ✅
```

---

## 9. Secciones no circulares — diámetro hidráulico

Para ductos rectangulares, anulares o de cualquier forma:

```
     ┌────────────────────────────────────────────────┐
     │   D_h = 4 A / P                                │
     │                                                 │
     │   A = área de la sección transversal            │
     │   P = perímetro MOJADO (donde toca el fluido)   │
     └────────────────────────────────────────────────┘
```

Se sustituye `D` por `D_h` en `Re`, en `ε/D` y en Darcy–Weisbach.

**Verificación:** para un círculo, `D_h = 4(πD²/4)/(πD) = D` ✅

| Sección | `D_h` |
|---|---|
| Círculo, diámetro `D` | `D` |
| Cuadrado, lado `a` | `a` |
| Rectángulo `a × b` | `2ab/(a+b)` |
| Placas paralelas, separación `h` (ancho ∞) | `2h` |
| Anular, `D_ext` y `D_int` | `D_ext − D_int` |
| Triángulo equilátero, lado `a` | `a/√3` |
| Canal abierto rectangular `b` ancho, `y` tirante | `4by/(b+2y)` |

> ⚠️ **En flujo LAMINAR** el diámetro hidráulico **no** funciona bien: la
> constante de `f = C/Re` cambia con la geometría (64 círculo, 56.9 cuadrado,
> 96 placas paralelas, 96 anular). Hay tablas para cada forma.
>
> **En flujo TURBULENTO sí funciona bien** (error < 10 %), que es el caso normal.

> 🔗 **Canales abiertos:** para flujo con superficie libre se usa el **radio
> hidráulico** `R_h = A/P = D_h/4` y la **ecuación de Manning**:
> `V = (1/n) R_h^(2/3) S^(1/2)`, con `n` = coeficiente de Manning y `S` =
> pendiente. No siempre se ve en este curso; pregunta a tu maestro.

---

## 10. Sistemas de tuberías

### 10.1 Tuberías en SERIE

```
   ────[ D₁, L₁ ]────[ D₂, L₂ ]────[ D₃, L₃ ]────
```

```
     Q₁ = Q₂ = Q₃ = Q             (el mismo caudal por todas)
     h_L,total = h_L1 + h_L2 + h_L3   (las pérdidas se SUMAN)
```

> 🔗 Como **resistencias en serie** en un circuito eléctrico: misma corriente,
> los voltajes se suman.

### 10.2 Tuberías en PARALELO

```
              ┌──[ D₁, L₁ ]──┐
   ───────────┤              ├───────────
              └──[ D₂, L₂ ]──┘
```

```
     Q_total = Q₁ + Q₂              (los caudales se SUMAN)
     h_L1 = h_L2 = h_L               (¡LA MISMA pérdida en cada rama!)
```

> ⭐ **Este es el concepto clave y el más contraintuitivo:** aunque una rama sea
> larga y angosta y la otra corta y ancha, **la pérdida de carga es la misma en
> ambas** (van del mismo nodo al mismo nodo). Lo que cambia es el caudal: la rama
> "fácil" se lleva más flujo.

**Procedimiento:**
```
1. Escribe h_L = K₁Q₁² = K₂Q₂²   con K_i = 8 f_i L_i /(π² g D_i⁵)  [+ menores]
2. De ahí: Q₁/Q₂ = √(K₂/K₁)
3. Con Q₁ + Q₂ = Q_total, resuelve.
4. Verifica los f (dependen de Re, que depende de Q) e itera si hace falta.
```

**Forma compacta de la resistencia hidráulica:**
```
h_L = K Q²        con      K = [f L/D + ΣK_L] · 8/(π² g D⁴)
```

### 10.3 Sistema de tres depósitos (problema clásico)

```
        A ▽ (alto)
          ╲
           ╲
            ●  J (nodo de unión)
           ╱ ╲
          ╱   ╲
     B ▽       ▽ C
```

**Incógnita clave: la carga piezométrica en el nodo `H_J`.**

```
1. Supón H_J.
2. Para cada tubo: h_L,i = |H_i − H_J|, calcula Q_i (problema Tipo 2).
   El flujo va del depósito de mayor carga hacia J si H_i > H_J, y al revés si no.
3. Verifica continuidad en J: ΣQ_entra − ΣQ_sale = 0.
4. Si no cierra, ajusta H_J y repite.
   - Si sobra flujo entrando → sube H_J.
   - Si falta → baja H_J.
```

**Truco para arrancar:** supón primero `H_J = H_B` (la del depósito intermedio).
Si el balance da flujo neto entrante, entonces `H_J > H_B` y B recibe agua. Si da
saliente, `H_J < H_B` y B aporta agua.

---

## 11. Redes de tuberías — método de Hardy Cross

Para redes malladas (una red de distribución de agua potable, un circuito de
enfriamiento).

**Las dos leyes:**
```
1. En cada NODO:      Σ Q = 0            (continuidad)   ← LINEAL
2. En cada LAZO:      Σ h_L = 0          (energía)       ← NO LINEAL (h_L ∝ Q²)
```

**Algoritmo de Hardy Cross:**

```
1. Supón un caudal Q en cada tubo que cumpla la continuidad en TODOS los nodos.
   (Solo importa que cierren los nodos; los valores pueden ser malos.)

2. Para cada lazo, calcula la corrección:

        ΔQ = − Σ(h_L) / ( n · Σ|h_L/Q| )

   con   n = 2    si usas Darcy–Weisbach  (h_L = K Q²)
         n = 1.85 si usas Hazen–Williams

   (Los h_L llevan signo: + si el flujo va en el sentido horario del lazo, − si no.)

3. Suma ΔQ a todos los tubos del lazo (respetando el sentido).
   Los tubos compartidos entre dos lazos reciben ambas correcciones.

4. Repite hasta que |ΔQ| < tolerancia (típicamente 1 % del caudal).
```

> 🔗 **Métodos numéricos + Álgebra lineal + Programación básica:** Hardy Cross es
> básicamente Newton–Raphson aplicado a un sistema no lineal. Hoy se resuelve con
> EPANET (gratuito, del EPA), con Excel Solver, o programándolo en Python/MATLAB.
> **Excelente idea de proyecto integrador:** programar Hardy Cross en Python y
> validarlo contra EPANET.

---

## 12. Golpe de ariete (un vistazo)

Cuando cierras una válvula bruscamente, la columna de agua en movimiento se
detiene de golpe y su energía cinética se convierte en un **pico de presión** que
viaja como onda por la tubería.

**Sobrepresión máxima (cierre instantáneo, fórmula de Joukowsky):**
```
ΔP = ρ c ΔV          →      Δh = c ΔV/g
```
Donde `c` es la celeridad de la onda (≈ 1200–1400 m/s en tubo de acero con agua;
300–500 m/s en PVC, que es más elástico).

**Ejemplo:** agua a 2 m/s en tubo de acero, cierre instantáneo:
```
ΔP = 998 × 1200 × 2 = 2 395 200 Pa = 2 395 kPa ≈ 24 bar (¡347 psi!)
```
Sobre una presión de trabajo de tal vez 3 bar. **Revienta tuberías.**

**Tiempo crítico de cierre:**
```
t_c = 2L/c
```
Si cierras en **menos** de `t_c`, sufres el golpe completo. Si cierras más lento,
la sobrepresión se reduce proporcionalmente:
```
ΔP_lento ≈ ΔP_max · (t_c/t_cierre)
```

**Mitigación:** cierre lento (>10× `t_c`), tanques de oscilación, cámaras de
aire, válvulas de alivio, acumuladores, o tubería más elástica (PVC/PE).

> 🔗 **Mecatrónica:** este es el fenómeno que hay que considerar al programar la
> rampa de cierre de una **electroválvula**. Cerrar una solenoide de golpe en un
> sistema hidráulico puede destruir sellos y mangueras. Por eso las
> servoválvulas proporcionales llevan perfiles de rampa en el PLC.

---

## 13. Resumen de la unidad

### Fórmulas maestras

```
RÉGIMEN
  Re = ρVD/μ = VD/ν            Re<2300 laminar,  Re>4000 turbulento
  L_e/D = 0.05Re (lam)         L_e/D = 1.359 Re^0.25 (turb) ≈ 10D

LAMINAR (exacto)
  u(r) = 2V[1 − (r/R)²]        V = u_max/2
  Q = πD⁴ΔP/(128μL)            (Hagen–Poiseuille)
  f = 64/Re                     τ_w = 8μV/D

PÉRDIDAS
  h_L,mayor = f (L/D) V²/2g                     (Darcy–Weisbach)
  h_L,menor = K_L V²/2g                          L_eq = K_L D/f
  h_L,total = [f L/D + ΣK_L] V²/2g

FACTOR DE FRICCIÓN
  Colebrook:  1/√f = −2 log₁₀[ε/(3.7D) + 2.51/(Re√f)]
  Haaland:    1/√f = −1.8 log₁₀[(ε/(3.7D))^1.11 + 6.9/Re]
  Swamee–Jain: f = 0.25/{log₁₀[ε/(3.7D) + 5.74/Re^0.9]}²
  Zona rugosa: f = [−2 log₁₀(ε/(3.7D))]⁻²

NO CIRCULAR
  D_h = 4A/P

SISTEMAS
  Serie:    Q igual,   h_L se suman
  Paralelo: h_L igual, Q se suman
  Resistencia: h_L = K Q²,  K = [fL/D + ΣK_L]·8/(π²gD⁴)

HARDY CROSS
  ΔQ = −Σh_L / (n Σ|h_L/Q|)      n = 2 (Darcy)

GOLPE DE ARIETE
  ΔP = ρ c ΔV          t_c = 2L/c
```

### Checklist de dominio ✅

- [ ] Calcular `Re` y clasificar el régimen
- [ ] Explicar por qué la rugosidad no importa en laminar
- [ ] Deducir el perfil parabólico y `f = 64/Re`
- [ ] Recordar que `Q ∝ D⁴` en laminar y explicar su impacto
- [ ] Usar Darcy–Weisbach y distinguir factor de Darcy de Fanning
- [ ] Leer el diagrama de Moody e identificar las 4 zonas
- [ ] Resolver Colebrook por iteración **y** con Haaland/Swamee–Jain
- [ ] Calcular pérdidas menores y convertir `K_L` a longitud equivalente
- [ ] Resolver los tres tipos de problema (`h_L`, `Q`, `D`)
- [ ] Usar `D_h` en ductos no circulares
- [ ] Resolver tuberías en serie y en paralelo
- [ ] Plantear el problema de tres depósitos
- [ ] Explicar el método de Hardy Cross
- [ ] Estimar la sobrepresión por golpe de ariete

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Usar `f = 64/Re` en flujo turbulento | Solo vale para `Re < 2300` |
| 2 | Confundir factor de Darcy con Fanning (factor 4) | En este curso: **Darcy** |
| 3 | Olvidar la pérdida de salida `K = 1.0` | Toda descarga a depósito la tiene |
| 4 | En paralelo, sumar las pérdidas | En paralelo `h_L` es **igual**; se suman los **caudales** |
| 5 | En serie, promediar velocidades | Cada tramo tiene su propia `V = Q/A_i` |
| 6 | Usar `ε` en metros donde la fórmula pide `ε/D` adimensional | Ambos en la misma unidad |
| 7 | No convertir mm a m en `ε` | `0.045 mm = 4.5×10⁻⁵ m` |
| 8 | Usar `D_h` en flujo laminar sin corregir la constante | En laminar `f = C/Re` con `C` según geometría |
| 9 | Elegir un diámetro no comercial | Redondea al comercial superior |
| 10 | Olvidar iterar en problemas Tipo 2 y 3 | `f` depende de `V`, que es la incógnita |
| 11 | Usar la velocidad equivocada en pérdidas menores | Normalmente la del tubo **menor** |

### Tabla de diámetros comerciales (acero cédula 40)

| Nominal | DN | D interior [mm] | D interior [in] |
|---|---|---|---|
| 1/2" | 15 | 15.8 | 0.622 |
| 3/4" | 20 | 20.9 | 0.824 |
| 1" | 25 | 26.6 | 1.049 |
| 1 1/4" | 32 | 35.1 | 1.380 |
| 1 1/2" | 40 | 40.9 | 1.610 |
| 2" | 50 | 52.5 | 2.067 |
| 2 1/2" | 65 | 62.7 | 2.469 |
| 3" | 80 | 77.9 | 3.068 |
| 4" | 100 | 102.3 | 4.026 |
| 6" | 150 | 154.1 | 6.065 |
| 8" | 200 | 202.7 | 7.981 |

> ⚠️ **El diámetro nominal NO es el diámetro real.** Un tubo de "2 pulgadas"
> tiene 52.5 mm interiores (2.067"), no 50.8 mm. Usa siempre el **diámetro
> interior** en los cálculos.

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md#unidad-5--flujo-en-tuberías) — problemas 21 al 24.

### 🧮 Herramienta

Simulador → pestañas **Reynolds**, **Moody** y **Tuberías**. El diagrama de
Moody es interactivo: mueve `Re` y `ε/D` y ve el punto moverse sobre las curvas,
con `f` resuelto por Newton–Raphson.

---

[⬅ Índice](./README.md) · [Siguiente: U6 Flujo externo ➡](./06-flujo-externo.md)
