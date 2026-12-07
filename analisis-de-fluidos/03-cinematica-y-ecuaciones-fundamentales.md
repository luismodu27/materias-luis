# Unidad 3 · Cinemática y ecuaciones fundamentales del flujo

[⬅ Índice](./README.md) · [⬅ U2 Estática](./02-estatica-de-fluidos.md) · [Siguiente: U4 Análisis dimensional ➡](./04-analisis-dimensional-y-semejanza.md)

> ⭐ **Esta es LA unidad del curso.** Todo lo que sigue (tuberías, bombas, flujo
> externo) son aplicaciones de las tres ecuaciones que se deducen aquí:
> **continuidad**, **energía** y **cantidad de movimiento**.
>
> Si solo tuvieras tiempo de estudiar una unidad, estudia esta.

---

## Contenido

1. [Cómo describir un fluido en movimiento](#1-cómo-describir-un-fluido-en-movimiento)
2. [Líneas de corriente, trayectoria y traza](#2-líneas-de-corriente-trayectoria-y-traza)
3. [La derivada material y la aceleración](#3-la-derivada-material--por-qué-un-flujo-permanente-sí-acelera)
4. [Clasificación de los flujos](#4-clasificación-de-los-flujos)
5. [Rotación, vorticidad y deformación](#5-rotación-vorticidad-y-deformación)
6. [Sistema, volumen de control y el Teorema de Transporte de Reynolds](#6-sistema-volumen-de-control-y-el-teorema-de-transporte-de-reynolds)
7. [Conservación de la masa (continuidad)](#7-conservación-de-la-masa--ecuación-de-continuidad)
8. [Ecuación de Bernoulli](#8-ecuación-de-bernoulli)
9. [Líneas de energía y de gradiente hidráulico](#9-línea-de-energía-le-y-línea-de-gradiente-hidráulico-lgh)
10. [Aplicaciones clásicas de Bernoulli](#10-aplicaciones-clásicas-de-bernoulli)
11. [Ecuación general de la energía](#11-ecuación-general-de-la-energía-la-que-de-verdad-se-usa)
12. [Ecuación de cantidad de movimiento](#12-ecuación-de-cantidad-de-movimiento-momentum)
13. [Momento de la cantidad de movimiento](#13-momento-de-la-cantidad-de-movimiento)
14. [Resumen y checklist](#14-resumen-de-la-unidad)

---

## 1. Cómo describir un fluido en movimiento

Hay exactamente **dos** formas, y elegir bien es medio curso.

### 1.1 Descripción Lagrangiana — "sigo la partícula"

Le pones nombre a cada partícula de fluido y describes su posición en el tiempo:
`r = r(partícula, t)`.

Es lo que hiciste toda la carrera en Dinámica: seguiste **esta** pelota, **este**
bloque.

**Problema:** un vaso de agua tiene ~10²⁵ moléculas. Es inviable.

**Sí se usa en:** simulación de partículas (SPH), seguimiento de contaminantes,
PIV (velocimetría por imágenes de partículas), y en las hipótesis de deducción.

### 1.2 Descripción Euleriana — "me paro en un punto y observo"

En vez de seguir partículas, defino **campos**: funciones que dan el valor de una
propiedad en cada punto del espacio y cada instante.

```
Campo de velocidad:     V(x, y, z, t) = u(x,y,z,t) î + v(x,y,z,t) ĵ + w(x,y,z,t) k̂
Campo de presión:       P(x, y, z, t)
Campo de densidad:      ρ(x, y, z, t)
```

**Analogía:** para saber cómo va el tráfico no sigues cada coche (Lagrangiano);
pones cámaras en puntos fijos y mides velocidad promedio en cada punto
(Euleriano).

> ⭐ **Toda la mecánica de fluidos de ingeniería es Euleriana.** Cuando pongas un
> volumen de control, estás siendo Euleriano.

### 1.3 Ejemplo de campo de velocidad

```
V = (0.5 + 0.8x) î + (1.5 − 0.8y) ĵ        [m/s, con x,y en m]
```

- En el punto (0, 0): `V = 0.5î + 1.5ĵ` → `|V| = 1.58 m/s`
- En el punto (2, 1): `V = 2.1î + 0.7ĵ` → `|V| = 2.21 m/s`
- **Punto de estancamiento** (donde `V = 0`): `0.5 + 0.8x = 0 → x = −0.625`;
  `1.5 − 0.8y = 0 → y = 1.875`. Está en `(−0.625, 1.875)`.

**Verificación de incompresibilidad:** `∇·V = 0.8 + (−0.8) = 0` ✅

---

## 2. Líneas de corriente, trayectoria y traza

Tres curvas distintas que **coinciden solo si el flujo es permanente**.

### 2.1 Línea de corriente (streamline)

Curva **tangente al vector velocidad en todos sus puntos, en un instante dado**.
Es una "foto" del flujo.

```
Ecuación:      dx/u = dy/v = dz/w
```

**Propiedad clave:** el fluido **nunca cruza** una línea de corriente (si la
cruzara, tendría velocidad perpendicular a ella, contradiciendo la definición).

**Tubo de corriente:** un haz de líneas de corriente forma un "tubo" imaginario.
El fluido no puede escapar de él. **Una tubería real es un tubo de corriente con
paredes.**

### 2.2 Trayectoria (pathline)

El camino que **realmente recorre una partícula** a lo largo del tiempo. Es una
exposición larga de una sola partícula.

### 2.3 Línea de traza (streakline)

Lugar geométrico de todas las partículas que **pasaron por un mismo punto**. Es
lo que ves cuando inyectas humo o tinta en un punto fijo.

### 2.4 Comparación

| | Línea de corriente | Trayectoria | Traza |
|---|---|---|---|
| Qué es | Tangente a `V` en un instante | Camino de UNA partícula | Partículas que pasaron por UN punto |
| Cómo se visualiza | Cálculo/simulación | Foto de larga exposición de 1 partícula | Inyección continua de humo/tinta |
| Tiempo | Instantánea | Histórico de 1 partícula | Histórico de muchas |

> ⭐ **En flujo permanente (`∂/∂t = 0`) las tres coinciden.** Casi todos los
> problemas del curso son permanentes, así que en la práctica hablarás solo de
> líneas de corriente. Pero la diferencia es pregunta teórica de examen.

---

## 3. La derivada material — por qué un flujo permanente SÍ acelera

Este concepto confunde a todos, así que vamos despacio.

**La pregunta:** si el flujo es permanente (`∂V/∂t = 0`, nada cambia con el
tiempo en ningún punto fijo), ¿puede una partícula de fluido acelerar?

**Respuesta: SÍ.** Ejemplo: una boquilla de manguera con flujo constante.

```
   V = 2 m/s              V = 20 m/s
   ═══════════╗
              ╲___________
   →  ●  →  →  →  ● → → → →  ●
              ___________
   ═══════════╝
```

Si te paras en un punto fijo, la velocidad ahí **nunca cambia** (`∂V/∂t = 0`).
Pero una gota **sí** se acelera de 2 a 20 m/s al atravesar la boquilla: acelera
porque **se movió a un lugar donde la velocidad es mayor**.

### 3.1 La fórmula

```
     ┌────────────────────────────────────────────────────────────┐
     │   a = DV/Dt = ∂V/∂t  +  (V·∇)V                            │
     │                 ↑            ↑                             │
     │            aceleración   aceleración                       │
     │              LOCAL       CONVECTIVA                        │
     └────────────────────────────────────────────────────────────┘
```

Componente por componente:

```
a_x = ∂u/∂t + u ∂u/∂x + v ∂u/∂y + w ∂u/∂z
a_y = ∂v/∂t + u ∂v/∂x + v ∂v/∂y + w ∂v/∂z
a_z = ∂w/∂t + u ∂w/∂x + v ∂w/∂y + w ∂w/∂z
```

- **`∂V/∂t` (local):** la velocidad en ese punto cambia con el tiempo. Ejemplo:
  abrir una llave (flujo no permanente).
- **`(V·∇)V` (convectiva):** la partícula se movió a otro punto donde la
  velocidad es distinta. Ejemplo: una boquilla, un codo, una expansión.

> ⭐ **El operador `D/Dt` se llama derivada material, sustancial o total.** Se
> aplica a cualquier propiedad: `DT/Dt` es cómo cambia la temperatura *de la
> partícula*, `Dρ/Dt` cómo cambia su densidad.

### 3.2 Ejemplo resuelto

> Flujo permanente en una boquilla, modelado como `u = u₀(1 + x/L)`, con
> `u₀ = 2 m/s` y `L = 0.1 m`. Halla la aceleración en `x = 0` y en `x = L`.

```
∂u/∂t = 0 (permanente)
∂u/∂x = u₀/L = 2/0.1 = 20 s⁻¹

a_x = u ∂u/∂x = u₀(1 + x/L) · (u₀/L)

En x = 0:    a_x = 2 × 20 = 40 m/s²      (≈ 4 g)
En x = L:    a_x = 4 × 20 = 80 m/s²      (≈ 8 g)
```

El flujo es permanente y aun así la partícula sufre **8 g** de aceleración.
**Toda esa aceleración es convectiva.**

> ⚠️ **TRAMPA de examen:** "en flujo permanente la aceleración es cero". **FALSO.**
> Lo que es cero es la aceleración **local**. La total puede ser enorme.

---

## 4. Clasificación de los flujos

Vas a tener que clasificar un flujo en cada problema. Estos son los ejes:

| Criterio | Tipos | Cómo decidir |
|---|---|---|
| **Tiempo** | Permanente (*steady*) / No permanente | ¿`∂/∂t = 0`? ¿Cambia algo con el tiempo en un punto fijo? |
| **Espacio** | Uniforme / No uniforme | ¿La velocidad es igual en toda la sección? |
| **Dimensiones** | 1D / 2D / 3D | ¿De cuántas coordenadas depende `V`? |
| **Viscosidad** | Viscoso / No viscoso (ideal) | ¿Importa la fricción? Cerca de paredes: sí. Lejos: se puede ignorar. |
| **Densidad** | Incompresible / Compresible | `Ma < 0.3` → incompresible |
| **Régimen** | Laminar / Transitorio / Turbulento | Número de Reynolds (Unidad 5) |
| **Rotación** | Rotacional / Irrotacional | ¿`∇×V = 0`? |
| **Ubicación** | Interno (confinado) / Externo (alrededor de un cuerpo) | ¿Hay paredes que lo encierran? |
| **Superficie** | A presión / De canal abierto | ¿Hay superficie libre? |

### 4.1 Las simplificaciones más útiles

```
FLUJO PERMANENTE:      ∂/∂t = 0    → desaparece toda derivada temporal
FLUJO INCOMPRESIBLE:   ρ = cte     → ρ sale de las integrales
FLUJO UNIFORME EN LA SECCIÓN:  ∫V dA = V·A   → las integrales se vuelven productos
FLUJO NO VISCOSO:      μ = 0       → no hay pérdidas → Bernoulli
FLUJO IRROTACIONAL:    ∇×V = 0     → Bernoulli vale entre CUALQUIER par de puntos
```

**El 90 % de los problemas del curso son:** *permanente, incompresible,
unidimensional en la sección, con propiedades uniformes en cada sección.* Eso
convierte las ecuaciones integrales en algebraicas.

### 4.2 Regiones viscosas y no viscosas

Una idea de Prandtl (1904) que revolucionó la disciplina:

```
        ┌────────────────────────────────────────────┐
        │                                            │
        │   REGIÓN NO VISCOSA (flujo "ideal")        │
        │   Aquí Bernoulli funciona muy bien         │
        │                                            │
        │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│  ← CAPA LÍMITE (delgadísima)
        ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱   Aquí SÍ importa μ
                        PARED
```

Los efectos viscosos están **concentrados en una capa delgadísima pegada a la
pared** (la capa límite). Fuera de ella, el fluido se comporta como si no tuviera
viscosidad. Esto justifica usar Bernoulli en el "núcleo" del flujo y meter la
fricción como un término de pérdidas.

---

## 5. Rotación, vorticidad y deformación

Una partícula de fluido puede hacer cuatro cosas simultáneamente:

```
1. TRASLACIÓN         2. ROTACIÓN          3. DEFORMACIÓN     4. DEFORMACIÓN
                                              LINEAL             ANGULAR
   ┌──┐  →  ┌──┐      ┌──┐  ↻  ◇           ┌──┐  →  ┌────┐    ┌──┐  →  ╱──╱
   └──┘     └──┘      └──┘                  └──┘     └────┘    └──┘    ╱──╱
```

### 5.1 Vorticidad

```
ω = ∇ × V = 2 × (velocidad angular local)
```

```
ω_z = ∂v/∂x − ∂u/∂y        (componente en z, la única en flujo 2D)
```

- `ω = 0` → **flujo irrotacional**
- `ω ≠ 0` → **flujo rotacional**

### 5.2 Los dos ejemplos que hay que entender

**Vórtice FORZADO (rotacional):** el fluido gira como un sólido, `V_θ = ωr`.
Es lo que pasa dentro de una licuadora o en el impulsor de una bomba.
`∇×V = 2ω ≠ 0` → **rotacional**. La superficie es un paraboloide.

**Vórtice LIBRE (irrotacional):** `V_θ = C/r` — la velocidad **disminuye** con
el radio. Es el desagüe de una tina, un tornado lejos del ojo, el flujo alrededor
de un ala. `∇×V = 0` en todos lados **excepto en el centro** → **irrotacional**.

```
   VÓRTICE FORZADO (sólido)          VÓRTICE LIBRE
   V_θ = ω r  ← crece con r          V_θ = C/r  ← decrece con r
   ROTACIONAL                        IRROTACIONAL
   Una hojita flotando GIRA          Una hojita flotando NO gira sobre sí misma,
   sobre sí misma                    solo se traslada en círculo
```

> ⭐ **La prueba de la hojita:** pon un palito flotando. Si el palito apunta
> siempre en la misma dirección mientras da la vuelta → **irrotacional**. Si el
> palito gira con el flujo → **rotacional**.

### 5.3 ¿Por qué importa?

**Si el flujo es irrotacional, Bernoulli vale entre CUALQUIER par de puntos del
campo, no solo sobre la misma línea de corriente.** Eso simplifica muchísimo.

Regla práctica: el flujo que **viene de reposo o de una corriente uniforme**, en
la región no viscosa, **es irrotacional**. Solo se vuelve rotacional al pasar
por una capa límite, una estela o una onda de choque.

---

## 6. Sistema, volumen de control y el Teorema de Transporte de Reynolds

### 6.1 El problema

Las leyes de la física (Newton, conservación de masa, primera ley) están escritas
para **sistemas** (masa fija). Pero en fluidos queremos analizar **volúmenes de
control** (región fija del espacio). Necesitamos un traductor.

### 6.2 Cómo elegir un volumen de control (VC)

Esta es una **habilidad**, no una fórmula. Reglas:

1. **Corta perpendicular al flujo** en entradas y salidas → así `V·n = ±V` y las
   integrales se simplifican.
2. **Corta donde conozcas o busques información** (donde hay un manómetro, donde
   quieres la fuerza).
3. **Corta a través de los soportes** si buscas la fuerza de anclaje.
4. **Incluye toda la máquina** si buscas potencia neta.
5. Dibuja el VC con **línea punteada** y marca todas las fuerzas externas y todos
   los flujos que cruzan.

```
   ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
   │                          │  ← VC (línea punteada)
 ══╪══►  ①                ② ══╪══►
   │      Entrada    Salida   │
   │            ↓ R_x, R_y    │  ← fuerzas de anclaje que cruzan el VC
   └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘
```

### 6.3 El Teorema de Transporte de Reynolds (RTT)

```
     ┌──────────────────────────────────────────────────────────────────┐
     │   dB_sist/dt  =  d/dt ∫_VC β ρ dV  +  ∫_SC β ρ (V_r · n) dA     │
     └──────────────────────────────────────────────────────────────────┘
```

- `B` = propiedad **extensiva** (depende de la cantidad de masa): masa, momentum,
  energía…
- `β = B/m` = la misma propiedad por unidad de masa (**intensiva**)
- `V_r = V − V_VC` = velocidad relativa al volumen de control
- `n` = normal exterior unitaria

**En español:**

> *Lo que le pasa a la masa que estoy siguiendo* **=** *lo que se acumula dentro
> de la caja* **+** *lo neto que se lleva el flujo al cruzar la frontera*.

**Para flujo permanente**, el primer término del lado derecho es cero:

```
dB_sist/dt = Σ(ṁ β)_sale − Σ(ṁ β)_entra
```

### 6.4 La tabla que genera las tres ecuaciones

| Ley física | `B` | `β = B/m` | Resultado |
|---|---|---|---|
| Conservación de masa | `m` | `1` | **Continuidad** |
| 2ª ley de Newton | `mV` | `V` | **Cantidad de movimiento** |
| 1ª ley de la termodinámica | `E` | `e = u + V²/2 + gz` | **Energía** |
| Momento angular | `H = r×mV` | `r×V` | **Momento de momentum** |

**Una sola herramienta → cuatro ecuaciones.** Eso es lo elegante del RTT.

---

## 7. Conservación de la masa — Ecuación de continuidad

### 7.1 Forma general

Con `B = m`, `β = 1`:

```
     d/dt ∫_VC ρ dV  +  ∫_SC ρ (V_r·n) dA  =  0
```

**En palabras:** *la masa que se acumula dentro + la masa neta que sale = 0*.

### 7.2 Flujo permanente

```
     ┌────────────────────────────────────┐
     │   Σ ṁ_entra  =  Σ ṁ_sale           │
     └────────────────────────────────────┘

     ṁ = ρ V_prom A          [kg/s]
```

### 7.3 Flujo permanente e incompresible (el caso del 95 % de los problemas)

`ρ` se cancela:

```
     ┌────────────────────────────────────┐
     │   Σ Q_entra  =  Σ Q_sale           │
     │                                     │
     │   Un tubo:  A₁V₁ = A₂V₂            │
     └────────────────────────────────────┘

     Q = V_prom · A          [m³/s]
```

**Consecuencia inmediata:**
```
V₂/V₁ = A₁/A₂ = (D₁/D₂)²
```

**Si el diámetro se reduce a la mitad, la velocidad se CUADRUPLICA.** Es la
razón de que tapar parcialmente una manguera con el dedo dispare el chorro.

### 7.4 Velocidad promedio

```
V_prom = (1/A) ∫_A u dA        →        Q = V_prom A
```

En este curso "V" significa siempre `V_prom` a menos que se diga otra cosa.

### 7.5 Forma diferencial

```
∂ρ/∂t + ∇·(ρV) = 0             (general)

∇·V = 0                        (incompresible)
∂u/∂x + ∂v/∂y + ∂w/∂z = 0
```

### 7.6 Ejemplo — tubería con ramificación

> Entra agua por un tubo de 10 cm a 3 m/s. Se divide en dos: uno de 6 cm que
> lleva 40 % del caudal, y otro de 8 cm. Halla las velocidades de salida.

```
Q_entra = A₁V₁ = (π×0.10²/4)(3) = 0.007854 × 3 = 0.02356 m³/s = 23.6 L/s

Rama 1 (6 cm, 40 %):
  Q₂ = 0.4 × 0.02356 = 0.009425 m³/s
  A₂ = π(0.06)²/4 = 0.002827 m²
  V₂ = 0.009425/0.002827 = 3.33 m/s

Rama 2 (8 cm, 60 %):
  Q₃ = 0.6 × 0.02356 = 0.014137 m³/s
  A₃ = π(0.08)²/4 = 0.005027 m²
  V₃ = 0.014137/0.005027 = 2.81 m/s

Verificación: Q₂ + Q₃ = 0.009425 + 0.014137 = 0.02356 ✅
```

### 7.7 Vaciado de un tanque (flujo NO permanente)

Aquí el término de acumulación **no** es cero:

```
d/dt(ρ A_t h) = −ρ Q_salida        →        A_t dh/dt = −A_o √(2gh)
```

Separando variables (Ecuaciones Diferenciales, 4° sem):

```
     ┌──────────────────────────────────────────────┐
     │   t = (A_t/A_o) · (2/√(2g)) · (√h₁ − √h₂)    │
     └──────────────────────────────────────────────┘
```

Con coeficiente de descarga real: divide entre `C_d` (≈ 0.61 para orificio de
borde agudo).

---

## 8. Ecuación de Bernoulli

### 8.1 De dónde sale

Aplica `ΣF = ma` a una partícula que se mueve **a lo largo de una línea de
corriente**, considerando solo presión y gravedad (sin viscosidad):

```
−dP/ds − ρ g dz/ds = ρ V dV/ds        ← ecuación de Euler a lo largo de s
```

Multiplica por `ds` e integra (con `ρ` constante):

```
∫dP/ρ + ∫V dV + ∫g dz = 0        →        P/ρ + V²/2 + g z = constante
```

### 8.2 Las tres formas de escribirla

```
FORMA DE PRESIÓN [Pa]:
     P  +  ½ρV²  +  ρgz  =  constante
     ↑      ↑        ↑
  presión  presión  presión
 estática dinámica hidrostática

FORMA DE ENERGÍA [J/kg]:
     P/ρ  +  V²/2  +  gz  =  constante

FORMA DE CARGA [m]  ← LA MÁS USADA EN INGENIERÍA:
     P/(ρg)  +  V²/(2g)  +  z  =  H = constante
       ↑          ↑          ↑
    carga de   carga de   carga de
    presión   velocidad  elevación
```

Y entre dos puntos:

```
     ┌──────────────────────────────────────────────────────┐
     │   P₁/γ + V₁²/2g + z₁  =  P₂/γ + V₂²/2g + z₂         │
     └──────────────────────────────────────────────────────┘
```

### 8.3 ⚠️ LAS 6 RESTRICCIONES (memorízalas — son pregunta segura de examen)

Bernoulli **solo** es válido si:

| # | Restricción | Qué pasa si falla |
|---|---|---|
| 1 | **Flujo permanente** (`∂/∂t = 0`) | Hay que agregar un término temporal |
| 2 | **Incompresible** (`ρ = cte`) | Para gases `Ma>0.3`, hay que integrar `∫dP/ρ` |
| 3 | **Sin fricción** (no viscoso) | Aparece `h_L` → usar ecuación de energía |
| 4 | **Sin trabajo de eje** (no hay bomba ni turbina) | Aparece `h_bomba`/`h_turbina` |
| 5 | **Sin transferencia de calor significativa** | Hay que usar la 1ª ley completa |
| 6 | **A lo largo de UNA misma línea de corriente**† | Puntos en líneas distintas no comparan |

† **Excepción importante:** si el flujo es **irrotacional**, la constante es la
misma en todo el campo y puedes aplicar Bernoulli entre **cualquier** par de
puntos.

> ⭐ **Cuándo Bernoulli falla en la práctica:** tramos largos de tubería (fricción),
> a través de una bomba o turbina, en flujo turbulento muy desarrollado, después
> de una expansión brusca, y en zonas de separación/estela.
>
> **Cuándo funciona muy bien:** boquillas, contracciones cortas, orificios,
> venturis, chorros libres, sifones cortos, tubo de Pitot, flujo de salida de
> tanques. Es decir, **tramos cortos y acelerando**.

### 8.4 Interpretación física

Bernoulli es **conservación de la energía mecánica por unidad de peso**. La
suma de las tres cargas es constante: si una sube, otra baja.

```
   Estrechamiento:    A ↓  →  V ↑  →  V²/2g ↑  →  P/γ ↓     ¡La presión BAJA!
   Ensanchamiento:    A ↑  →  V ↓  →  V²/2g ↓  →  P/γ ↑     La presión SUBE
```

> ⚠️ **Contraintuitivo pero cierto:** donde el fluido va **más rápido**, la
> presión es **menor**. Es el efecto que sustenta un avión, mueve un atomizador,
> y hace que dos barcos paralelos se atraigan.

### 8.5 Presión de estancamiento

Si detienes el flujo sin pérdidas (`V₂ = 0`) a la misma altura:

```
P_estancamiento = P_estática + ½ρV²
```

`P₀ = P + ½ρV²` — es la máxima presión que puede alcanzar el flujo. Con esto se
mide la velocidad (tubo de Pitot).

---

## 9. Línea de energía (LE) y línea de gradiente hidráulico (LGH)

Son la representación **gráfica** de Bernoulli. Sirven muchísimo para ver de un
vistazo si va a haber cavitación.

```
Línea de Energía (LE):              H = P/γ + V²/2g + z      ← energía TOTAL
Línea de Gradiente Hidráulico (LGH): P/γ + z                  ← lo que mediría un piezómetro

Separación entre LE y LGH = V²/2g   ← carga de velocidad
```

```
    LE  ────────────────╲────────────╲___________________
         ↕ V²/2g          ╲ pérdidas   ╲     ↕ V²/2g
    LGH ────────────────╲──────────────╲──────────────────
         ↕ P/γ
        ┌────────────────╮      ╭──────────────────┐
    ════╡    Tubo ancho  ╰──────╯  Tubo angosto    ╞═════
        └────────────────────────────────────────── ┘
         ↕ z
    ═════════════════════════════════════════════════ datum
```

**Reglas de dibujo:**

1. **Sin fricción y sin máquinas:** la LE es **horizontal**.
2. **Con fricción:** la LE **siempre baja** en el sentido del flujo (la energía
   se pierde, nunca se recupera).
3. La LE **sube bruscamente** al pasar por una **bomba**; **baja bruscamente** en
   una **turbina**.
4. En un **chorro libre a la atmósfera**, la LGH pasa por el propio chorro
   (porque `P = 0` manométrica ahí).
5. En un **depósito grande y quieto**, LE y LGH coinciden con la superficie libre.
6. Si el tubo se **angosta**, `V` sube, `V²/2g` sube → la LGH baja más rápido.
7. **⭐ Si la LGH queda POR DEBAJO de la tubería, la presión ahí es NEGATIVA
   (vacío)** → riesgo de cavitación o de colapso del tubo. Es la forma más rápida
   de detectar un mal diseño.

---

## 10. Aplicaciones clásicas de Bernoulli

### 10.1 Teorema de Torricelli (salida por un orificio)

```
      ═══════════ ①  ← superficie libre, V₁ ≈ 0, P₁ = 0 (man)
          ░░░░░░
          ░░░░░░  h
          ░░░░░░
          ░░░░░░ ②───► chorro, P₂ = 0 (man)
```

```
0 + 0 + h = 0 + V₂²/2g + 0        →        V = √(2gh)
```

**Es la misma velocidad que tendría un cuerpo en caída libre desde `h`.**

**Caudal real:** hay contracción del chorro (*vena contracta*) y fricción:
```
Q_real = C_d A₀ √(2gh)

C_d ≈ 0.61   orificio de borde agudo
C_d ≈ 0.98   boquilla bien perfilada
C_d ≈ 0.80   tubo corto (boquilla de Borda invertida)
```

### 10.2 Tubo de Pitot y Pitot estático

```
                         ┌── al transductor de ΔP
      ─────►  V     ┌────┴────┐
      ─────►      ══╡ ●       │  ← orificio de ESTANCAMIENTO (frente): mide P₀
      ─────►        │   ┊ ┊   │
                    │  ○   ○  │  ← orificios ESTÁTICOS (laterales): miden P
```

```
P₀ = P + ½ρV²        →        V = √( 2(P₀ − P)/ρ )
```

Si se lee con un manómetro de líquido de altura `h` del mismo fluido:
`V = √(2gh)`.

> 🔗 **Mecatrónica:** es el sensor de velocidad de todos los aviones (el tubo
> pitot). Si se congela o se tapa, el avión "pierde" la velocidad — ha causado
> accidentes graves. En laboratorio se combina con un transductor diferencial y
> un ADC para medir perfiles de velocidad.

### 10.3 Medidor de Venturi

```
        ──────╲                     ╱──────
   ①  ──────── ╲ ─────── ② ─────── ╱ ──────── ③
        ──────╱   garganta          ╲──────
              │← convergente →│← divergente (recuperación) →│
```

Continuidad + Bernoulli entre 1 y 2:

```
     ┌─────────────────────────────────────────────────┐
     │   Q = C_d · A₂ · √( 2ΔP / (ρ(1 − β⁴)) )        │
     │                                                  │
     │   β = D₂/D₁    (relación de diámetros)          │
     └─────────────────────────────────────────────────┘
```

`C_d ≈ 0.98` para venturi (¡muy alto, casi no pierde energía!)
`C_d ≈ 0.61` para placa de orificio (pierde mucho, pero es barata)

El cono divergente lento (7–15°) es lo que permite **recuperar** casi toda la
presión — por eso el venturi es el medidor de menor pérdida permanente.

### 10.4 Sifón

```
                  ╭────╮
                 ╱      ╲
      ═════════ ╱        ╲
        ░░░░░░ │          │
        ░░░░░░ │          │
        ░░░░░░ │          ▼
        ░░░░░░              chorro
```

```
V_salida = √(2g·Δz)      (Δz entre la superficie libre y la salida)
```

**Presión en el punto más alto:**
```
P_alto/γ = −(altura sobre la superficie libre) − V²/2g
```

> ⭐ **Límite del sifón:** si `P_alto` cae por debajo de la presión de vapor, el
> agua hierve y el sifón se rompe. En la práctica, la altura máxima del sifón es
> **~7 m** (teóricamente 10.3 m). Este es un problema típico de examen: "¿cuál es
> la altura máxima del sifón antes de que cavite?"

### 10.5 Tubo de Venturi como bomba (efecto Venturi / eyector)

Al bajar la presión en la garganta, se puede **succionar** otro fluido. Es el
principio de:
- Carburadores y atomizadores de pintura
- Bombas de vacío de chorro (eyectores)
- Trompas de vacío de laboratorio
- Aspiradores de agua

---

## 11. Ecuación general de la energía (la que de verdad se usa)

Bernoulli ignora la fricción y las máquinas — es decir, ignora **exactamente lo
que hay en un sistema real**. La versión completa sale del RTT con `B = E`:

```
     ┌───────────────────────────────────────────────────────────────────────┐
     │   P₁/γ + α₁V₁²/2g + z₁ + h_bomba = P₂/γ + α₂V₂²/2g + z₂ + h_turb + h_L│
     └───────────────────────────────────────────────────────────────────────┘
```

Todos los términos en **metros de columna del fluido**.

| Término | Significado |
|---|---|
| `P/γ` | carga de presión |
| `αV²/2g` | carga de velocidad (con factor de corrección) |
| `z` | carga de elevación |
| `h_bomba` | carga **añadida** por una bomba (energía que ENTRA) |
| `h_turbina` | carga **extraída** por una turbina (energía que SALE) |
| `h_L` | pérdidas por fricción y accesorios (energía DISIPADA, siempre ≥ 0) |

### 11.1 Factor de corrección de energía cinética `α`

La carga de velocidad real usa el promedio de `V³`, no el cubo del promedio:

```
α = (1/A) ∫ (u/V_prom)³ dA
```

| Régimen | `α` |
|---|---|
| Laminar en tubo circular | **2.0** (exacto) |
| Turbulento | 1.04 – 1.11 (**se usa 1.05**, o simplemente 1) |
| Flujo uniforme ideal | 1.0 |

> ⚠️ En flujo turbulento se toma `α ≈ 1` casi siempre. Pero en **laminar** `α = 2`
> y **duplica** la carga de velocidad. Si tu problema es laminar y el maestro pide
> rigor, no lo olvides.

### 11.2 Potencia de bombas y turbinas

```
Potencia HIDRÁULICA (al fluido):      Ẇ_hidr = ρ g Q h_bomba = γ Q h_bomba   [W]

Potencia al EJE (lo que pide el motor):  Ẇ_eje = ρ g Q h_bomba / η_bomba

Potencia ELÉCTRICA de entrada:            Ẇ_elec = Ẇ_eje / η_motor

Turbina (al revés):   Ẇ_eje = η_turbina · ρ g Q h_turbina
```

**Eficiencia global:** `η_total = η_bomba × η_motor` (típicamente 0.6–0.8 en
bombas centrífugas comerciales).

### 11.3 Ejemplo resuelto

> Una bomba eleva 40 L/s de agua desde un cárcamo hasta un tanque 25 m arriba.
> Las pérdidas totales en la tubería son 8 m. La eficiencia de la bomba es 72 %
> y la del motor 92 %. Ambas superficies están abiertas a la atmósfera y quietas.
> a) ¿Qué carga debe dar la bomba? b) ¿Qué potencia eléctrica consume?

**a) Carga de la bomba**

Puntos: ① superficie del cárcamo, ② superficie del tanque.
`P₁ = P₂ = 0` (man), `V₁ ≈ V₂ ≈ 0` (depósitos grandes).

```
0 + 0 + 0 + h_b = 0 + 0 + 25 + 0 + 8
h_b = 33 m
```

**b) Potencia**

```
Q = 0.040 m³/s
Ẇ_hidr = γ Q h_b = 9790 × 0.040 × 33 = 12 923 W = 12.9 kW
Ẇ_eje  = 12 923 / 0.72 = 17 949 W = 17.9 kW  (≈ 24 HP → se elige motor de 25 HP)
Ẇ_elec = 17 949 / 0.92 = 19 510 W = 19.5 kW
```

> 💡 **Costo de operación:** operando 8 h/día, 300 días/año, a $3.00 MXN/kWh:
> `19.5 kW × 8 × 300 × 3 = $140 400 MXN/año`. Por eso reducir `h_L` (tubería más
> gruesa) se paga solo. Este tipo de análisis es lo que se pide en el proyecto
> integrador.

---

## 12. Ecuación de cantidad de movimiento (momentum)

### 12.1 La ecuación

Con `B = mV`, `β = V` en el RTT:

```
     ┌─────────────────────────────────────────────────────────────────┐
     │   Σ F  =  d/dt ∫_VC ρV dV  +  ∫_SC ρ V (V_r·n) dA              │
     └─────────────────────────────────────────────────────────────────┘
```

**Flujo permanente con entradas y salidas uniformes:**

```
     ┌───────────────────────────────────────────────────┐
     │   Σ F  =  Σ β ṁ V |_sale  −  Σ β ṁ V |_entra      │
     └───────────────────────────────────────────────────┘
```

`β` (factor de corrección de momentum): 1.33 laminar, ~1.02 turbulento. **Se
toma 1** casi siempre.

### 12.2 ⚠️ ES VECTORIAL — el error #1 del curso

Hay que escribir **una ecuación por cada dirección**:

```
Σ F_x = Σ (ṁ V_x)_sale − Σ (ṁ V_x)_entra
Σ F_y = Σ (ṁ V_y)_sale − Σ (ṁ V_y)_entra
```

Y `V_x`, `V_y` llevan **signo según su dirección**, no según sea entrada o salida.

### 12.3 Qué fuerzas incluir en `ΣF`

1. **Fuerzas de presión** en las superficies de entrada y salida:
   `F = P_manométrica × A` (¡usa **manométrica** para que la atmósfera se cancele!)
2. **Peso** del fluido dentro del VC (a veces despreciable)
3. **Fuerzas de reacción** de los soportes / anclajes (`R_x`, `R_y`) ← normalmente
   es la incógnita
4. **Fuerza cortante** en las paredes (casi siempre despreciable en tramos cortos)

### 12.4 Procedimiento sistemático (síguelo SIEMPRE)

```
1. Dibuja el VC con línea punteada.
2. Define ejes x, y con sentido positivo explícito.
3. Marca TODAS las fuerzas externas (presión, peso, reacciones).
4. Marca todos los flujos con su velocidad y su signo en cada eje.
5. Calcula ṁ = ρAV para cada entrada y salida.
6. Escribe ΣF_x = ... y ΣF_y = ...
7. Despeja. Si sale negativo, la fuerza va al revés de como la dibujaste (¡y está bien!).
8. La fuerza SOBRE el objeto es la reacción: F_objeto = −R.
```

### 12.5 Aplicación A — fuerza sobre un codo de 90°

```
              ② V₂ = 8 m/s
              ▲
              │  P₂ = 180 kPa
         ┌────┤
         │    │
    ═════╡    │        VC (punteado)
     ①   └────┘
  V₁ = 8 m/s
  P₁ = 200 kPa
```

> Codo de 90° en un tubo de 10 cm. `Q = 0.0628 m³/s` → `V = 8 m/s`.
> `P₁ = 200 kPa`, `P₂ = 180 kPa` (manométricas). Halla la fuerza de anclaje.

```
A = π(0.10)²/4 = 0.007854 m²
ṁ = ρ A V = 998 × 0.007854 × 8 = 62.7 kg/s

DIRECCIÓN X (entrada horizontal, salida NO tiene componente x):
  ΣF_x = ṁ(V_2x − V_1x) = 62.7(0 − 8) = −501.6 N
  ΣF_x = P₁A + R_x       (la presión en 1 empuja hacia +x)
  200000(0.007854) + R_x = −501.6
  1570.8 + R_x = −501.6   →   R_x = −2072 N

DIRECCIÓN Y (salida hacia +y):
  ΣF_y = ṁ(V_2y − V_1y) = 62.7(8 − 0) = 501.6 N
  ΣF_y = −P₂A + R_y      (la presión en 2 empuja hacia −y sobre el VC)
  −180000(0.007854) + R_y = 501.6
  −1413.7 + R_y = 501.6   →   R_y = 1915 N

RESULTANTE:  R = √(2072² + 1915²) = 2822 N   ≈ 288 kgf
```

> ⭐ **Interpretación:** el ancla debe aguantar casi **300 kg de fuerza** en un
> codo de un tubo de 10 cm. Por eso los codos llevan atraques de concreto en
> acueductos y soportes reforzados en instalaciones industriales.
>
> 🔗 Esa fuerza se transmite a la estructura → **Mecánica de materiales** (4° sem)
> para dimensionar el soporte.

### 12.6 Aplicación B — chorro contra una placa

**Placa plana fija, perpendicular al chorro:**
```
F = ρ A V² = ṁ V
```

**Placa plana móvil** (velocidad `u` en la dirección del chorro):
```
F = ρ A (V − u)²
Potencia entregada:  Ẇ = F·u = ρA(V−u)² u
Máxima potencia en:  u = V/3    →    Ẇ_max = 4ρAV³/27
```

**Álabe curvo fijo que desvía el chorro un ángulo `θ`:**
```
F_x = ρ A V² (1 − cos θ)
```
Si `θ = 180°` (el chorro regresa): `F_x = 2ρAV²` — **el doble** que la placa
plana. Por eso los cangilones de una **turbina Pelton** tienen forma de doble
cuchara.

### 12.7 Aplicación C — fuerza en una boquilla

```
   ①  ══════════╲          ②
   D₁, P₁, V₁    ╲──────  D₂, P₂ = 0, V₂
   ══════════════╱
```

```
ΣF_x = P₁A₁ + R_x = ṁ(V₂ − V₁)
R_x = ṁ(V₂ − V₁) − P₁A₁
```

`R_x` sale **negativa** = la boquilla jala hacia atrás. **La fuerza que la
manguera le hace al bombero apunta hacia atrás** — por eso se necesitan dos
personas para sostener una manguera de incendios.

### 12.8 Aplicación D — propulsión

```
Empuje de un cohete:      F = ṁ V_salida
Empuje de un turborreactor: F = ṁ(V_salida − V_entrada)
Empuje de una hélice:      F = ṁ ΔV = ρ A V_disco ΔV
```

> 🔗 **Mecatrónica — drones:** el empuje de una hélice de cuadricóptero es
> `T = 2ρA v_i²` (teoría de momentum del disco actuador), donde `v_i` es la
> velocidad inducida. De ahí sale la relación empuje ∝ (RPM)², que necesitas para
> el control PID de altitud.

---

## 13. Momento de la cantidad de movimiento

Para máquinas rotatorias, se toma momento respecto al eje:

```
     Σ M  =  Σ (ṁ r V_t)_sale  −  Σ (ṁ r V_t)_entra
```

Donde `V_t` es la componente **tangencial** de la velocidad y `r` el radio.

**Ecuación de Euler de las turbomáquinas** (la base de la Unidad 7):

```
     ┌────────────────────────────────────────────┐
     │   T_eje = ṁ (r₂ V_t2 − r₁ V_t1)            │
     │                                             │
     │   Ẇ = ω T = ṁ (u₂ V_t2 − u₁ V_t1)          │   u = ωr
     │                                             │
     │   H = (u₂ V_t2 − u₁ V_t1) / g              │   carga teórica [m]
     └────────────────────────────────────────────┘
```

**Aplicaciones:** bombas centrífugas, ventiladores, turbinas, aspersores
rotatorios de riego.

**Ejemplo — aspersor rotatorio:** un aspersor con dos brazos de radio `r`, cada
uno descargando `Q/2` a velocidad relativa `V_r`. En estado estable sin fricción:

```
Velocidad angular libre:  ω = V_r / r
Si se frena (ω = 0):      T = ṁ r V_r
```

---

## 14. Resumen de la unidad

### Las tres ecuaciones maestras

```
╔═══════════════════════════════════════════════════════════════════════════╗
║ 1) CONTINUIDAD (masa)                                                     ║
║    Σ ṁ_entra = Σ ṁ_sale                    ṁ = ρAV                        ║
║    Incompresible:  A₁V₁ = A₂V₂             Q = AV                         ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ 2) ENERGÍA                                                                ║
║    P₁/γ + α₁V₁²/2g + z₁ + h_b = P₂/γ + α₂V₂²/2g + z₂ + h_t + h_L         ║
║    Sin pérdidas ni máquinas → BERNOULLI                                   ║
║    Potencia:  Ẇ = γ Q h / η                                              ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ 3) CANTIDAD DE MOVIMIENTO (¡VECTORIAL!)                                   ║
║    ΣF_x = Σ(ṁV_x)_sale − Σ(ṁV_x)_entra                                   ║
║    ΣF_y = Σ(ṁV_y)_sale − Σ(ṁV_y)_entra                                   ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

### ¿Cuál ecuación uso? — árbol de decisión

```
¿Qué me piden?
│
├─ Velocidad o caudal en otra sección  ────────► CONTINUIDAD
│
├─ Presión, altura, potencia de bomba  ────────► ENERGÍA (o Bernoulli si no hay pérdidas)
│
├─ FUERZA (sobre un codo, álabe, soporte) ─────► CANTIDAD DE MOVIMIENTO
│
├─ Par o potencia de una máquina rotatoria ────► MOMENTO DE MOMENTUM
│
└─ Casi siempre necesitas DOS: continuidad + (energía o momentum)
```

### Checklist de dominio ✅

- [ ] Explicar la diferencia entre descripción Lagrangiana y Euleriana
- [ ] Distinguir línea de corriente, trayectoria y traza, y decir cuándo coinciden
- [ ] Calcular la aceleración con `DV/Dt` y explicar por qué un flujo permanente
      puede acelerar
- [ ] Determinar si un campo de velocidad es incompresible (`∇·V = 0`) e
      irrotacional (`∇×V = 0`)
- [ ] Enunciar el RTT y decir qué ecuación sale con cada `β`
- [ ] Elegir bien un volumen de control
- [ ] Aplicar continuidad en tuberías con ramificaciones
- [ ] Enunciar **las 6 restricciones de Bernoulli** de memoria
- [ ] Resolver Torricelli, Pitot, Venturi y sifón
- [ ] Dibujar LE y LGH e identificar zonas de presión negativa
- [ ] Usar la ecuación general de la energía con `h_bomba`, `h_turbina` y `h_L`
- [ ] Calcular la potencia eléctrica de un motor de bomba con eficiencias
- [ ] Resolver la fuerza sobre un codo, un álabe y una boquilla con momentum
- [ ] Saber cuándo usar `α` y cuándo `β`

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Usar Bernoulli donde hay pérdidas o bombas | Usa la ecuación **general de la energía** |
| 2 | Tratar momentum como escalar | Es **vectorial**: una ecuación por eje |
| 3 | Signos de velocidad en momentum según entrada/salida | El signo es por la **dirección**, no por ser entrada |
| 4 | Usar presión absoluta en las fuerzas de presión del VC | Usa **manométrica** (la atmósfera se cancela) |
| 5 | Olvidar `α = 2` en flujo laminar | Duplica la carga de velocidad |
| 6 | Poner `h_L` en el lado equivocado | Va **siempre** del lado de la **salida** (punto 2), positiva |
| 7 | Confundir `h_bomba` (entra energía) con `h_turbina` (sale) | Bomba a la izquierda (con `P₁`), turbina a la derecha |
| 8 | Decir "en flujo permanente `a = 0`" | Solo `∂V/∂t = 0`; la convectiva puede ser enorme |
| 9 | Elegir un VC que corta por donde no hay datos | Corta perpendicular al flujo y donde conozcas `P` y `V` |
| 10 | Olvidar que en un chorro libre `P = 0` manométrica | El chorro está rodeado de atmósfera |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md#unidad-3--ecuaciones-fundamentales) — problemas 12 al 18.

### 🧮 Herramienta

Simulador → pestañas **Bernoulli/Venturi** y **Energía**: resuelve Torricelli,
Venturi, Pitot y la carga de bomba con eficiencias.

---

[⬅ Índice](./README.md) · [Siguiente: U4 Análisis dimensional y semejanza ➡](./04-analisis-dimensional-y-semejanza.md)
