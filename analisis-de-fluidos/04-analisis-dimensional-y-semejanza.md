# Unidad 4 · Análisis dimensional y semejanza

[⬅ Índice](./README.md) · [⬅ U3 Ecuaciones fundamentales](./03-cinematica-y-ecuaciones-fundamentales.md) · [Siguiente: U5 Flujo en tuberías ➡](./05-flujo-en-tuberias.md)

> **Objetivo:** reducir un problema con muchas variables a uno con pocos grupos
> adimensionales, y usar eso para (a) diseñar experimentos inteligentes y
> (b) predecir el comportamiento de un prototipo a partir de un modelo a escala.
>
> Es la unidad más "abstracta" del curso, pero la más poderosa: es lo que
> convierte 100 experimentos en 5.

---

## Contenido

1. [Por qué existe esta unidad](#1-por-qué-existe-esta-unidad)
2. [Homogeneidad dimensional](#2-homogeneidad-dimensional)
3. [Teorema Pi de Buckingham](#3-teorema-pi-de-buckingham)
4. [Ejemplo completo paso a paso](#4-ejemplo-completo-paso-a-paso-fuerza-de-arrastre)
5. [Segundo ejemplo: caída de presión en tubería](#5-segundo-ejemplo-caída-de-presión-en-una-tubería)
6. [Los números adimensionales que debes conocer](#6-los-números-adimensionales-que-debes-conocer)
7. [Semejanza: modelos y prototipos](#7-semejanza-modelos-y-prototipos)
8. [El problema de la incompatibilidad de escalas](#8-el-problema-de-la-incompatibilidad-de-escalas)
9. [Aplicaciones](#9-aplicaciones-prácticas)
10. [Resumen y checklist](#10-resumen-de-la-unidad)

---

## 1. Por qué existe esta unidad

Supón que quieres saber de qué depende la fuerza de arrastre `F_D` sobre una
esfera. Físicamente depende de:

```
F_D = f(D, V, ρ, μ)
```

Cuatro variables. Para caracterizarla experimentalmente necesitarías, digamos,
10 valores de cada una:

```
10 × 10 × 10 × 10 = 10 000 experimentos
```

Y aún así, tendrías que graficar en 4 dimensiones. Imposible.

**El análisis dimensional reduce esto a:**

```
C_D = f(Re)
```

**Dos** variables. **10 experimentos** y **una sola curva**. Y esa curva sirve
para **cualquier** esfera, en **cualquier** fluido, a **cualquier** velocidad.

> ⭐ Ese es el poder del análisis dimensional: no te dice la física, pero te dice
> **cuál es la mínima cantidad de información que necesitas medir**.

**Los tres usos:**
1. **Reducir variables** experimentales
2. **Escalar** de un modelo a un prototipo (túnel de viento, canal de pruebas)
3. **Verificar ecuaciones** (si las dimensiones no cuadran, está mal)

---

## 2. Homogeneidad dimensional

### 2.1 El principio

> **Todos los términos que se suman o se igualan en una ecuación física deben
> tener las mismas dimensiones.**

Ejemplo — Bernoulli en forma de presión:

```
P    +    ½ρV²    +    ρgz
```
```
M L⁻¹T⁻²   (M L⁻³)(L T⁻¹)²   (M L⁻³)(L T⁻²)(L)
M L⁻¹T⁻²    M L⁻¹ T⁻²         M L⁻¹ T⁻²        ✅ todos iguales
```

### 2.2 Las dimensiones fundamentales

| Dimensión | Símbolo | SI |
|---|---|---|
| Masa | **M** | kg |
| Longitud | **L** | m |
| Tiempo | **T** | s |
| Temperatura | **Θ** | K |

*(Existen también corriente eléctrica I, cantidad de sustancia N e intensidad
luminosa J, pero en fluidos casi nunca aparecen.)*

**Sistema alternativo (F, L, T):** algunos libros usan Fuerza en vez de Masa.
Se relacionan por `F = M L T⁻²`. Usa **MLT**, es lo estándar en el TecNM.

### 2.3 Tabla de dimensiones (memoriza las de la izquierda)

| Cantidad | Símbolo | Dimensión | SI |
|---|---|---|---|
| Longitud | `L, D, h` | `L` | m |
| Área | `A` | `L²` | m² |
| Volumen | `V` | `L³` | m³ |
| Tiempo | `t` | `T` | s |
| Velocidad | `V, u` | `L T⁻¹` | m/s |
| Aceleración | `a, g` | `L T⁻²` | m/s² |
| Velocidad angular | `ω, N` | `T⁻¹` | rad/s |
| Masa | `m` | `M` | kg |
| Flujo másico | `ṁ` | `M T⁻¹` | kg/s |
| Caudal | `Q` | `L³ T⁻¹` | m³/s |
| Densidad | `ρ` | `M L⁻³` | kg/m³ |
| Peso específico | `γ` | `M L⁻² T⁻²` | N/m³ |
| Fuerza | `F` | `M L T⁻²` | N |
| Presión, esfuerzo | `P, τ, E_v` | `M L⁻¹ T⁻²` | Pa |
| Momento, par | `M, T` | `M L² T⁻²` | N·m |
| Energía, trabajo | `E, W` | `M L² T⁻²` | J |
| Potencia | `Ẇ` | `M L² T⁻³` | W |
| Viscosidad dinámica | `μ` | `M L⁻¹ T⁻¹` | Pa·s |
| Viscosidad cinemática | `ν` | `L² T⁻¹` | m²/s |
| Tensión superficial | `σ` | `M T⁻²` | N/m |
| Rugosidad | `ε` | `L` | m |

**Truco:** cualquier dimensión sale de las básicas usando su definición.
`Presión = Fuerza/Área = (M L T⁻²)/L² = M L⁻¹ T⁻²`. No memorices; deduce.

---

## 3. Teorema Pi de Buckingham

### 3.1 Enunciado

> Si un fenómeno físico involucra **`n`** variables dimensionales, y esas
> variables se pueden expresar con **`k`** dimensiones fundamentales
> independientes, entonces el fenómeno se puede describir con
>
> ```
>              j = n − k     grupos adimensionales Π
> ```
>
> y la relación se escribe `Π₁ = f(Π₂, Π₃, ..., Π_j)`.

### 3.2 El procedimiento (5 pasos, síguelos al pie de la letra)

```
PASO 1 — Lista todas las variables relevantes. Cuenta n.
         (Aquí está el 90 % del riesgo: si olvidas una variable relevante,
          el resultado es incorrecto. Si metes una irrelevante, sale un Π
          espurio.)

PASO 2 — Escribe la dimensión de cada variable. Cuenta k = número de
         dimensiones fundamentales que aparecen.

PASO 3 — Calcula j = n − k. Ese es el número de grupos Π que vas a obtener.

PASO 4 — Elige k VARIABLES REPETIDAS. Reglas:
         (a) Deben contener entre todas las k dimensiones fundamentales.
         (b) NO deben poder formar un adimensional entre ellas solas.
         (c) NO incluyas la variable que quieres despejar (la incógnita).
         (d) Receta que casi siempre funciona: elige una de GEOMETRÍA (L, D),
             una de CINEMÁTICA (V, ω) y una de PROPIEDADES (ρ, μ).

PASO 5 — Forma cada Π multiplicando las repetidas elevadas a exponentes
         desconocidos por UNA de las variables restantes. Iguala los
         exponentes de M, L, T a cero y resuelve.
```

### 3.3 La forma de cada Π

```
Π_i = (repetida₁)^a · (repetida₂)^b · (repetida₃)^c · (variable restante_i)
```

y exiges que `Π_i` sea adimensional (`M⁰ L⁰ T⁰`).

### 3.4 Reglas de manipulación (¡muy útiles!)

Un grupo Π sigue siendo válido si:

- Lo **inviertes**: `Π` ↔ `1/Π`
- Lo **elevas a una potencia**: `Π` ↔ `Π²`, `√Π`
- Lo **multiplicas por una constante**: `Π` ↔ `2Π`, `Π/2`
- Lo **multiplicas o divides por otro Π**: `Π₁` ↔ `Π₁·Π₂`

**Por eso el factor de arrastre lleva un `½`:** `C_D = F_D/(½ρV²A)`. El `½` es
puramente cosmético (para que se parezca a la energía cinética), pero se volvió
convención universal.

> 💡 **En examen:** si tu grupo Π sale invertido respecto al del libro, **está
> bien**. Solo di "que es equivalente a Re" o inviértelo.

---

## 4. Ejemplo completo paso a paso: fuerza de arrastre

> Determina los grupos adimensionales que gobiernan la fuerza de arrastre `F_D`
> sobre una esfera lisa que se mueve en un fluido.

### PASO 1 — Variables

| Variable | Símbolo | ¿Por qué es relevante? |
|---|---|---|
| Fuerza de arrastre | `F_D` | Es lo que queremos |
| Diámetro | `D` | Tamaño del cuerpo |
| Velocidad | `V` | Qué tan rápido se mueve |
| Densidad | `ρ` | Inercia del fluido |
| Viscosidad | `μ` | Fricción del fluido |

```
n = 5
```

### PASO 2 — Dimensiones

```
F_D  →  M L T⁻²
D    →  L
V    →  L T⁻¹
ρ    →  M L⁻³
μ    →  M L⁻¹ T⁻¹
```

Aparecen M, L, T → `k = 3`

### PASO 3 — Número de grupos

```
j = n − k = 5 − 3 = 2       → habrá 2 grupos Π
```

### PASO 4 — Variables repetidas

Elegimos: **`D`** (geometría), **`V`** (cinemática), **`ρ`** (propiedad).

Verificación de la regla (b): ¿pueden `D`, `V`, `ρ` formar un adimensional entre
ellas? `D^a V^b ρ^c = L^a (LT⁻¹)^b (ML⁻³)^c`. Para que M desaparezca, `c = 0`;
para T, `b = 0`; para L, `a = 0`. Solo la solución trivial ✅ son independientes.

Las **restantes** son `F_D` y `μ` → una por cada Π.

### PASO 5 — Formar los grupos

#### Π₁ (con `F_D`)

```
Π₁ = D^a V^b ρ^c F_D

Dimensiones:  L^a · (L T⁻¹)^b · (M L⁻³)^c · (M L T⁻²)  =  M⁰ L⁰ T⁰

M:   c + 1 = 0                    →  c = −1
T:  −b − 2 = 0                    →  b = −2
L:   a + b − 3c + 1 = 0
     a − 2 + 3 + 1 = 0            →  a = −2
```

```
Π₁ = D⁻² V⁻² ρ⁻¹ F_D = F_D / (ρ V² D²)
```

Como `D² ∝ A` (área frontal), y por convención se agrega `½`:

```
     ┌─────────────────────────────────┐
     │   C_D = F_D / (½ ρ V² A)        │   ← COEFICIENTE DE ARRASTRE
     └─────────────────────────────────┘
```

#### Π₂ (con `μ`)

```
Π₂ = D^a V^b ρ^c μ

L^a · (L T⁻¹)^b · (M L⁻³)^c · (M L⁻¹ T⁻¹) = M⁰ L⁰ T⁰

M:   c + 1 = 0                    →  c = −1
T:  −b − 1 = 0                    →  b = −1
L:   a + b − 3c − 1 = 0
     a − 1 + 3 − 1 = 0            →  a = −1
```

```
Π₂ = μ / (ρ V D)
```

Invertimos (permitido):

```
     ┌─────────────────────────────┐
     │   Re = ρ V D / μ = V D / ν  │   ← NÚMERO DE REYNOLDS
     └─────────────────────────────┘
```

### RESULTADO

```
     C_D = f(Re)
```

**De 5 variables a 2.** Una sola curva `C_D` vs `Re` describe el arrastre de
**toda esfera lisa en todo fluido newtoniano a toda velocidad subsónica**. Esa
curva se midió una vez, hace 100 años, y se sigue usando.

---

## 5. Segundo ejemplo: caída de presión en una tubería

> Encuentra los grupos adimensionales para `ΔP` en un tramo de tubería.

**PASO 1 — Variables:**

| `ΔP` | `D` | `L` | `V` | `ρ` | `μ` | `ε` |
|---|---|---|---|---|---|---|
| caída de presión | diámetro | longitud | velocidad | densidad | viscosidad | rugosidad |

```
n = 7,  k = 3  (M, L, T)  →  j = 4 grupos
```

**PASO 4 — Repetidas:** `D`, `V`, `ρ`. Restantes: `ΔP`, `L`, `μ`, `ε`.

**PASO 5 — Resultados** (mismo procedimiento):

```
Π₁ = ΔP/(ρV²)        →  Número de EULER (Eu)  [o coeficiente de presión]
Π₂ = L/D             →  relación de esbeltez (geométrica)
Π₃ = μ/(ρVD)         →  1/Re
Π₄ = ε/D             →  RUGOSIDAD RELATIVA (geométrica)
```

Por lo tanto:

```
ΔP/(ρV²) = f( L/D , Re , ε/D )
```

**Y ahora viene la parte experimental.** Se sabe (y se comprueba) que `ΔP` es
**directamente proporcional a `L`** (el doble de tubo → el doble de pérdida).
Entonces se puede separar:

```
ΔP/(ρV²) = (L/D) · φ(Re, ε/D)
```

Se define `f = 2φ` (el "2" es cosmético) y queda:

```
     ┌──────────────────────────────────────────────────┐
     │   ΔP = f · (L/D) · (ρV²/2)                       │
     │                                                   │
     │   h_L = f · (L/D) · (V²/2g)    ← DARCY-WEISBACH  │
     │                                                   │
     │   con  f = f(Re, ε/D)          ← DIAGRAMA DE MOODY│
     └──────────────────────────────────────────────────┘
```

> ⭐ **Acabas de deducir toda la Unidad 5 usando solo análisis dimensional.**
> El diagrama de Moody no es más que la gráfica experimental de `f = f(Re, ε/D)`.
> Por eso esta unidad va **antes** que tuberías: explica por qué el diagrama tiene
> exactamente esos dos ejes y no otros.

---

## 6. Los números adimensionales que debes conocer

Todos tienen la misma estructura: **una fuerza dividida entre otra**.

### 6.1 Tabla maestra

| Número | Fórmula | Cociente de fuerzas | ¿Cuándo domina? |
|---|---|---|---|
| **Reynolds** `Re` | `ρVL/μ = VL/ν` | Inercia / Viscosas | **Siempre** en flujo interno y externo |
| **Euler** `Eu` | `ΔP/(ρV²)` | Presión / Inercia | Cavitación, medidores, caída de presión |
| **Froude** `Fr` | `V/√(gL)` | Inercia / Gravedad | Superficie libre: canales, barcos, vertedores |
| **Weber** `We` | `ρV²L/σ` | Inercia / Tensión superficial | Gotas, spray, microfluídica, burbujas |
| **Mach** `Ma` | `V/c` | Inercia / Elásticas | Flujo compresible, `Ma > 0.3` |
| **Strouhal** `St` | `fL/V` | Inercia local / Convectiva | Vórtices, vibración inducida, flujo oscilante |
| **Cauchy** `Ca` | `ρV²/E_v` | Inercia / Elásticas | `Ca = Ma²` |
| **Coef. de arrastre** `C_D` | `F_D/(½ρV²A)` | Arrastre / Inercia | Flujo externo |
| **Coef. de sustentación** `C_L` | `F_L/(½ρV²A)` | Sustentación / Inercia | Perfiles, alas |
| **Coef. de fricción** `C_f` | `τ_w/(½ρV²)` | Cortante en pared / Inercia | Capa límite |
| **Factor de fricción** `f` | `8τ_w/(ρV²)` | — | Tuberías (Darcy) |
| **Número de potencia** `Po` | `Ẇ/(ρN³D⁵)` | — | Bombas, agitadores, ventiladores |
| **Coef. de caudal** `C_Q` | `Q/(ND³)` | — | Turbomaquinaria |
| **Coef. de carga** `C_H` | `gH/(N²D²)` | — | Turbomaquinaria |
| **Número de cavitación** `σ_c` | `(P − P_v)/(½ρV²)` | — | Cavitación en bombas y hélices |

### 6.2 Los cinco que sí tienes que dominar

#### **Reynolds** — el rey

```
Re = ρVL/μ = VL/ν = (fuerzas de inercia)/(fuerzas viscosas)
```

- `Re` bajo → dominan las viscosas → **flujo laminar**, ordenado, capas
- `Re` alto → domina la inercia → **flujo turbulento**, caótico, mezclado

| Aplicación | Longitud característica | Transición |
|---|---|---|
| Tubería | Diámetro `D` | `Re ≈ 2300` |
| Placa plana | Distancia desde el borde `x` | `Re_x ≈ 5×10⁵` |
| Esfera / cilindro | Diámetro `D` | Crisis de arrastre en `Re ≈ 3×10⁵` |
| Canal abierto | Radio hidráulico `R_h` | `Re ≈ 500` |

> ⚠️ **La longitud característica IMPORTA.** `Re = 5000` en un tubo es
> turbulento; `Re = 5000` sobre una placa plana es laminarísimo. Siempre di
> respecto a qué longitud lo calculaste.

#### **Froude** — cuando hay superficie libre

```
Fr = V/√(gL)
```

- `Fr < 1` → **flujo subcrítico** (lento, tranquilo). Las ondas pueden viajar
  contra corriente.
- `Fr = 1` → **flujo crítico**
- `Fr > 1` → **flujo supercrítico** (rápido, rasante). Las ondas no pueden subir.

Es el "Mach de los canales". El **salto hidráulico** (ese escalón de agua que ves
al abrir la llave sobre el fregadero) es la transición de supercrítico a
subcrítico.

#### **Mach**

```
Ma = V/c,     c = √(kRT)
```
`Ma < 0.3` → puedes ignorar la compresibilidad. (Ver Unidad 1.)

#### **Weber**

```
We = ρV²L/σ
```
Importa cuando `L` es pequeño: gotas, inyección de combustible, impresión de
inyección de tinta, microfluídica. Si `We` es grande, la gota se rompe.

#### **Strouhal**

```
St = f L/V
```
Donde `f` es la **frecuencia** de desprendimiento de vórtices. Para un cilindro,
`St ≈ 0.21` en un rango enorme de `Re` (300 a 200 000).

> ⭐ **De aquí sale el medidor de flujo tipo vórtice** (Unidad 8): pones un
> obstáculo, mides la frecuencia de los vórtices con un piezoeléctrico, y como
> `St` es constante, `V = f D/St`. **Un sensor de flujo sin partes móviles.**
>
> También explica el **canto de los cables** con viento y el colapso del puente
> de Tacoma Narrows: cuando la frecuencia de vórtices coincide con la frecuencia
> natural de la estructura → resonancia.

---

## 7. Semejanza: modelos y prototipos

### 7.1 Los tres niveles de semejanza

Para que un modelo prediga correctamente el comportamiento del prototipo:

```
1. SEMEJANZA GEOMÉTRICA
   Todas las dimensiones lineales guardan la misma escala.
   L_m/L_p = escala,  y también la RUGOSIDAD y los DETALLES.
   ⚠️ Es la más fácil de olvidar en detalles: remaches, aletas, rugosidad.

2. SEMEJANZA CINEMÁTICA
   Los campos de velocidad son proporcionales: las líneas de corriente
   tienen la misma forma.  V_m/V_p = constante en todos los puntos homólogos.

3. SEMEJANZA DINÁMICA
   Las razones entre todas las fuerzas son iguales.
   ⭐ Se logra igualando los NÚMEROS ADIMENSIONALES relevantes.
```

**Jerarquía:** geométrica → cinemática → dinámica. La dinámica implica las otras
dos. Si tienes semejanza dinámica, todos los coeficientes adimensionales del
modelo y del prototipo son iguales.

### 7.2 La regla de oro

```
     ┌──────────────────────────────────────────────────────────┐
     │  Si   Π₂,modelo = Π₂,prototipo  (todos los Π "de entrada")│
     │  Entonces Π₁,modelo = Π₁,prototipo (el Π "de salida")    │
     └──────────────────────────────────────────────────────────┘
```

### 7.3 Ejemplo — túnel de viento

> Se probará un modelo de auto a escala 1:5 en un túnel de viento. El auto real
> circulará a 100 km/h en aire a 20 °C. El túnel usa aire a las mismas
> condiciones. a) ¿A qué velocidad debe soplar el túnel? b) Si el arrastre medido
> en el modelo es 40 N, ¿cuál será el del auto real?

**a) Igualar Reynolds** (es el Π relevante: flujo externo, sin superficie libre,
`Ma < 0.3`):

```
Re_m = Re_p
(V D/ν)_m = (V D/ν)_p

Como el fluido es el mismo (ν_m = ν_p):
V_m D_m = V_p D_p
V_m = V_p (D_p/D_m) = 100 × 5 = 500 km/h = 139 m/s
```

> ⚠️ **Problema:** 139 m/s son `Ma = 139/343 = 0.40 > 0.3`. **El aire ya no es
> incompresible en el túnel**, pero sí lo era en el auto real (`Ma = 0.08`).
> Perdimos la semejanza. Esto es rutinario en la práctica y hay dos salidas:
> (1) usar un túnel presurizado (subir `ρ` baja `ν`), o (2) aceptar el error y
> corregirlo, ya que `C_D` es casi constante en el rango de `Re` de autos.

**b) Igualar `C_D`:**

```
C_D,m = C_D,p

F_D/(½ρV²A) es igual en ambos

F_p = F_m · (ρ_p/ρ_m)(V_p/V_m)²(A_p/A_m)
    = 40 × 1 × (100/500)² × 5²
    = 40 × 0.04 × 25 = 40 N
```

**¡La misma fuerza!** No es coincidencia: cuando se igualan Reynolds con el mismo
fluido, la fuerza de arrastre resulta igual en modelo y prototipo. Es un buen
resultado para verificar tus cálculos.

### 7.4 Ejemplo — modelo de barco

Un barco tiene **superficie libre**, así que domina **Froude**, no Reynolds.

```
Fr_m = Fr_p
V_m/√(g L_m) = V_p/√(g L_p)

     ┌────────────────────────────┐
     │   V_m = V_p √(L_m/L_p)     │
     └────────────────────────────┘
```

**Escala 1:25, barco a 30 nudos:**
```
V_m = 30 × √(1/25) = 30/5 = 6 nudos
```

**Escalamiento de fuerzas con Froude:**
```
F_p/F_m = (ρ_p/ρ_m)(L_p/L_m)³      (para el arrastre de ola)
```

---

## 8. El problema de la incompatibilidad de escalas

Aquí está la limitación real del análisis dimensional, y es pregunta clásica de
examen.

**El barco tiene DOS fuentes de arrastre:**
- **Arrastre de ola** (gravitacional) → gobernado por **Froude**
- **Arrastre viscoso** (fricción del casco) → gobernado por **Reynolds**

Para semejanza completa habría que igualar **ambos**:

```
Froude:   V_m = V_p √(L_m/L_p)          →  V_m = V_p/5    (escala 1:25)
Reynolds: V_m = V_p (L_p/L_m)(ν_m/ν_p)  →  V_m = 25 V_p   (mismo fluido)
```

**Contradicción total.** No se puede cumplir con el mismo fluido.

**Para cumplir ambos** necesitarías un fluido con:
```
ν_m/ν_p = (L_m/L_p)^(3/2) = (1/25)^1.5 = 1/125
```
Un fluido **125 veces menos viscoso** que el agua. **No existe.**

### La solución de la ingeniería naval (método de Froude, 1868)

```
1. Se hace el modelo con semejanza de FROUDE (se respeta el arrastre de ola).
2. Se mide el arrastre TOTAL del modelo.
3. Se CALCULA el arrastre viscoso del modelo con correlaciones (placa plana).
4. Se RESTA → queda el arrastre de ola del modelo.
5. Se ESCALA el arrastre de ola al prototipo con Froude.
6. Se CALCULA el arrastre viscoso del prototipo con correlaciones.
7. Se SUMAN.
```

> ⭐ **Moraleja general:** cuando no puedes lograr semejanza completa, se logra
> **semejanza parcial** con el número dominante, y los demás efectos se corrigen
> analíticamente. Esto pasa constantemente en la ingeniería real.

### Otros casos de incompatibilidad

| Situación | Conflicto | Solución práctica |
|---|---|---|
| Barcos | Fr vs Re | Método de Froude (arriba) |
| Aviones a alta velocidad | Ma vs Re | Túnel criogénico o presurizado |
| Vertedores y presas | Fr vs We | Modelo suficientemente grande (`We > 120`) |
| Bombas | Re vs semejanza geométrica | Se usa `Re` alto para que `f` sea independiente de `Re` |

---

## 9. Aplicaciones prácticas

### 9.1 Leyes de afinidad de bombas (adelanto de la Unidad 7)

Aplicando semejanza a turbomáquinas con `C_Q`, `C_H`, `C_P` constantes:

```
     ┌──────────────────────────────────────────────────────┐
     │   Q₂/Q₁ = (N₂/N₁)(D₂/D₁)³                            │
     │   H₂/H₁ = (N₂/N₁)²(D₂/D₁)²                           │
     │   Ẇ₂/Ẇ₁ = (ρ₂/ρ₁)(N₂/N₁)³(D₂/D₁)⁵                   │
     └──────────────────────────────────────────────────────┘
```

**Para la misma bomba (`D` constante), cambiando la velocidad:**
```
Q ∝ N          H ∝ N²          Ẇ ∝ N³
```

> ⭐ **Consecuencia enorme:** si reduces la velocidad de la bomba al **80 %**,
> la potencia baja a `0.8³ = 51 %`. **Ahorras la mitad de la energía** reduciendo
> solo 20 % la velocidad.
>
> 🔗 **Mecatrónica:** esta es la justificación económica de los **variadores de
> frecuencia (VFD)** en bombas y ventiladores. Es probablemente la aplicación
> mecatrónica más rentable de toda la mecánica de fluidos. Lo vas a volver a ver
> en *Máquinas eléctricas* (este mismo semestre) y en *Control*.

### 9.2 Velocidad específica

Un adimensional que combina `Q`, `H` y `N` eliminando `D`. Sirve para **elegir
el tipo de máquina** sin saber su tamaño:

```
N_s = N √Q / (g H)^(3/4)        (forma adimensional, N en rad/s)
```

| `N_s` (adim.) | Tipo de bomba |
|---|---|
| 0.2 – 1.0 | Centrífuga (radial) — mucha carga, poco caudal |
| 1.0 – 3.0 | Flujo mixto |
| 3.0 – 6.0 | Axial (propela) — mucho caudal, poca carga |

> ⚠️ **Cuidado:** existe una versión "dimensional" de `N_s` con RPM, gpm y pies,
> muy usada en catálogos americanos, con valores de 500 a 15 000. **No son
> comparables.** Verifica siempre las unidades del `N_s` que te den.

### 9.3 Otras aplicaciones típicas

- **Modelos de ríos y presas** (Froude) — CFE y la UNAM tienen laboratorios de
  hidráulica con modelos físicos de presas mexicanas.
- **Modelos de edificios** en túnel de viento (Reynolds) — cargas de viento.
- **Escalamiento de reactores y mezcladores** (número de potencia `Po`).
- **Diseño de hélices de drone** (`C_T`, `C_P` en función de la relación de
  avance `J = V/(nD)`).

---

## 10. Resumen de la unidad

### Procedimiento Pi de Buckingham (tarjeta de examen)

```
1. Lista n variables
2. Escribe dimensiones → cuenta k
3. j = n − k grupos
4. Elige k repetidas (geometría + cinemática + propiedad; NO la incógnita)
5. Π_i = (rep₁)^a (rep₂)^b (rep₃)^c (var_i)  →  iguala exponentes a cero
6. Manipula (invierte, eleva, multiplica) para llegar a números conocidos
```

### Los números clave

```
Re = ρVL/μ        Inercia/Viscosa      Todo flujo
Fr = V/√(gL)      Inercia/Gravedad     Superficie libre
Ma = V/c          Inercia/Elástica     Compresible
We = ρV²L/σ       Inercia/Tensión sup. Gotas, micro
Eu = ΔP/(ρV²)     Presión/Inercia      Cavitación, medidores
St = fL/V         Frecuencia           Vórtices
C_D = F_D/(½ρV²A) Arrastre             Flujo externo
```

### Checklist de dominio ✅

- [ ] Escribir la dimensión MLT de cualquier variable de fluidos
- [ ] Verificar la homogeneidad dimensional de una ecuación
- [ ] Aplicar el teorema Pi completo con 5–7 variables sin ayuda
- [ ] Elegir correctamente las variables repetidas y justificarlo
- [ ] Reconocer `Re`, `Fr`, `Ma`, `We`, `Eu`, `St`, `C_D` cuando aparecen
- [ ] Explicar qué cociente de fuerzas representa cada uno
- [ ] Distinguir semejanza geométrica, cinemática y dinámica
- [ ] Escalar velocidad y fuerza de un modelo a un prototipo con `Re` y con `Fr`
- [ ] Explicar por qué no se puede tener `Re` y `Fr` simultáneos, y qué se hace
- [ ] Aplicar las leyes de afinidad de bombas y explicar el ahorro `Ẇ ∝ N³`

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Olvidar una variable relevante en el paso 1 | Piensa en fuerzas: ¿gravedad? ¿tensión superficial? ¿compresibilidad? |
| 2 | Incluir la incógnita entre las repetidas | Prohibido: quedaría escondida en todos los Π |
| 3 | Elegir repetidas que forman un adimensional entre sí | Verifica que solo la solución trivial funcione |
| 4 | Pensar que un Π invertido está mal | `Π` y `1/Π` son igual de válidos |
| 5 | Usar la longitud característica equivocada en `Re` | Tubo → `D`; placa → `x`; canal → `R_h` |
| 6 | Igualar `Re` en un problema con superficie libre | Ahí manda **Froude** |
| 7 | Creer que la semejanza geométrica solo es la forma general | Incluye **rugosidad** y detalles |
| 8 | Escalar fuerzas sin escalar densidades | La razón de fuerzas lleva `ρ_p/ρ_m` |
| 9 | Confundir `N_s` adimensional con el de catálogo | Revisa unidades: uno vale ~1, el otro ~2000 |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md#unidad-4--análisis-dimensional-y-semejanza) — problemas 19 y 20.

### 🧮 Herramienta

Simulador → pestaña **Adimensionales**: calcula `Re`, `Fr`, `Ma`, `We` y aplica
leyes de afinidad y escalamiento modelo↔prototipo.

---

[⬅ Índice](./README.md) · [Siguiente: U5 Flujo viscoso en tuberías ➡](./05-flujo-en-tuberias.md)
