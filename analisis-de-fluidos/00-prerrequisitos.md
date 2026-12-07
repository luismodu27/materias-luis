# 00 · Prerrequisitos — todo lo que necesitas, re-explicado desde cero

[⬅ Volver al índice](./README.md)

> **Cómo usar este archivo:** no lo leas de corrido como novela. Léelo una vez
> completo (≈40 min) para saber qué hay adentro, y después regresa a la sección
> específica cada vez que un tema de fluidos te mande aquí con un `> 🔗 CONEXIÓN`.
>
> **Nada se da por hecho.** Aunque ya cursaste estas materias, aquí está la
> versión "solo lo que se usa en fluidos", con el significado físico explícito.

---

## Índice

- [A. Matemáticas](#a-matemáticas)
  - [A.1 Derivada parcial](#a1-derivada-parcial--qué-significa-realmente)
  - [A.2 Gradiente ∇](#a2-gradiente--el-vector-que-apunta-a-la-subida-más-rápida)
  - [A.3 Divergencia ∇·](#a3-divergencia--cuánto-sale-de-un-punto)
  - [A.4 Rotacional ∇×](#a4-rotacional--cuánto-gira-en-un-punto)
  - [A.5 Integrales de línea, superficie y volumen](#a5-integrales-de-línea-superficie-y-volumen)
  - [A.6 Teorema de la divergencia (Gauss)](#a6-teorema-de-la-divergencia-gauss)
  - [A.7 Producto punto y flujo a través de una superficie](#a7-producto-punto-y-flujo-a-través-de-una-superficie)
  - [A.8 Ecuaciones diferenciales que vas a usar](#a8-ecuaciones-diferenciales-que-vas-a-usar)
  - [A.9 Álgebra lineal: sistemas de ecuaciones](#a9-álgebra-lineal-sistemas-de-ecuaciones)
  - [A.10 Métodos numéricos: raíces de ecuaciones implícitas](#a10-métodos-numéricos-raíces-de-ecuaciones-implícitas)
  - [A.11 Logaritmos y escalas log-log](#a11-logaritmos-y-escalas-log-log)
- [B. Estática](#b-estática)
  - [B.1 Equilibrio](#b1-equilibrio-el-punto-de-partida-de-la-hidrostática)
  - [B.2 Centroide de un área](#b2-centroide-de-un-área)
  - [B.3 Momento de inercia de área](#b3-momento-de-inercia-de-área-y-teorema-de-ejes-paralelos)
  - [B.4 Fuerzas distribuidas y resultante](#b4-fuerzas-distribuidas--resultante)
- [C. Dinámica](#c-dinámica)
  - [C.1 Segunda ley de Newton](#c1-segunda-ley-de-newton-en-fluidos)
  - [C.2 Impulso y cantidad de movimiento](#c2-impulso-y-cantidad-de-movimiento)
  - [C.3 Trabajo y energía](#c3-trabajo-energía-y-potencia)
  - [C.4 Sistema vs volumen de control](#c4-sistema-vs-volumen-de-control-la-idea-más-importante-del-curso)
  - [C.5 Movimiento relativo](#c5-movimiento-relativo)
- [D. Termodinámica](#d-termodinámica)
- [E. Mecánica de materiales](#e-mecánica-de-materiales)
- [F. Unidades y análisis dimensional básico](#f-unidades-y-análisis-dimensional-básico)
- [G. Autodiagnóstico](#g-autodiagnóstico-15-preguntas)

---

# A. Matemáticas

## A.1 Derivada parcial — qué significa realmente

En Cálculo diferencial derivabas `f(x)`: una entrada, una salida. En fluidos,
casi todo depende de **cuatro** variables: `P(x, y, z, t)`, `V(x, y, z, t)`.

La **derivada parcial** `∂P/∂x` significa:

> "Cómo cambia la presión si me muevo un poquito en `x`, **congelando** `y`,
> `z` y `t`."

Ejemplo concreto. En una alberca la presión es `P = 101325 + 9810·h`, donde `h`
es la profundidad. Si defino `z` hacia arriba con `z = 0` en el fondo y la
alberca tiene 3 m:

```
P(x, y, z, t) = 101325 + 9810·(3 − z)

∂P/∂z = −9810 Pa/m      ← baja 9810 Pa por cada metro que subo
∂P/∂x = 0               ← moverme horizontalmente no cambia nada
∂P/∂y = 0
∂P/∂t = 0               ← el agua está quieta, no cambia con el tiempo
```

Ese `∂P/∂z = −ρg` **es literalmente la ecuación fundamental de la hidrostática**.
Ya la sabes; solo faltaba llamarla así.

**Regla mecánica:** para derivar parcialmente respecto a `x`, trata a todas las
demás letras como si fueran números.

```
f = 3x²y + 5yz − 7t
∂f/∂x = 6xy        (y, z, t son constantes)
∂f/∂y = 3x² + 5z
∂f/∂z = 5y
∂f/∂t = −7
```

---

## A.2 Gradiente ∇ — el vector que apunta a la subida más rápida

El operador **nabla** es solo una notación compacta:

```
∇ = ( ∂/∂x , ∂/∂y , ∂/∂z )
```

Aplicado a un **escalar** (un número por punto, como la presión) da un **vector**:

```
∇P = ( ∂P/∂x , ∂P/∂y , ∂P/∂z )
```

**Significado físico:** `∇P` apunta hacia donde la presión **crece más rápido**,
y su magnitud dice qué tan rápido crece.

**Por qué importa aquí:** la fuerza neta de presión sobre un elemento de fluido
por unidad de volumen es `−∇P`. El signo menos dice: *el fluido es empujado de
la presión alta hacia la presión baja*. Esa sola frase explica por qué el agua
sale de la manguera, por qué sube por una pajilla y por qué gira un ventilador.

En la alberca del ejemplo: `∇P = (0, 0, −9810)` N/m³ → apunta hacia abajo (la
presión crece hacia abajo), y la fuerza `−∇P = (0, 0, +9810)` N/m³ apunta hacia
arriba. **Eso es la flotación (Arquímedes) escrita en cálculo vectorial.**

---

## A.3 Divergencia ∇· — cuánto "sale" de un punto

Aplicado con producto punto a un **vector** (como la velocidad) da un **escalar**:

```
∇·V = ∂u/∂x + ∂v/∂y + ∂w/∂z        donde V = (u, v, w)
```

**Significado físico:** imagina una cajita diminuta alrededor de un punto.

- `∇·V > 0` → sale más fluido del que entra → el fluido se **expande** (fuente)
- `∇·V < 0` → entra más del que sale → se **comprime** (sumidero)
- `∇·V = 0` → entra exactamente lo mismo que sale → **incompresible**

> ⭐ **Esta es la ecuación de continuidad para flujo incompresible: `∇·V = 0`.**
> Si el agua no se puede comprimir, todo lo que entra a un tubo tiene que salir.

**Ejemplo:** `V = (2x, −2y, 0)`. Entonces `∇·V = 2 + (−2) + 0 = 0`. ✅ Es un
campo de velocidad físicamente válido para agua.

`V = (2x, 2y, 0)` → `∇·V = 4 ≠ 0`. ❌ Ese flujo crearía masa de la nada.

---

## A.4 Rotacional ∇× — cuánto "gira" en un punto

```
        | i      j      k    |
∇×V =   | ∂/∂x  ∂/∂y  ∂/∂z  |  = ( ∂w/∂y − ∂v/∂z ,  ∂u/∂z − ∂w/∂x ,  ∂v/∂x − ∂u/∂y )
        | u      v      w    |
```

**Significado físico:** si pusieras una ruedita de molino microscópica en ese
punto, `∇×V` dice qué tan rápido y alrededor de qué eje giraría.

En fluidos a `∇×V` se le llama **vorticidad** `ω`, y `ω = 2 × (velocidad angular local)`.

- `∇×V = 0` → flujo **irrotacional** → las partículas se trasladan sin girar
  sobre sí mismas → **aquí Bernoulli funciona entre dos puntos cualesquiera**,
  no solo sobre la misma línea de corriente.
- `∇×V ≠ 0` → flujo **rotacional** (todo lo que está cerca de una pared lo es,
  por la viscosidad).

> ⚠️ Un flujo puede ser curvo y ser irrotacional (vórtice libre, como el
> desagüe), y puede ser recto y ser rotacional (flujo entre placas). "Rotacional"
> se refiere al giro de la partícula **sobre sí misma**, no a la trayectoria.

---

## A.5 Integrales de línea, superficie y volumen

Las tres aparecen en las ecuaciones de volumen de control. Lo único que
necesitas saber es qué **suma** cada una:

| Integral | Símbolo | Suma… | En fluidos se usa para… |
|---|---|---|---|
| De volumen | `∫∫∫_V f dV` o `∫_VC f dV` | Una cantidad repartida en un espacio 3D | Masa total: `∫ρ dV`. Energía almacenada. |
| De superficie | `∫∫_A f dA` o `∫_SC f dA` | Una cantidad repartida sobre una superficie | Fuerza sobre una compuerta: `∫P dA`. Flujo que cruza: `∫ρ(V·n) dA`. |
| De línea | `∫_C f ds` | Una cantidad a lo largo de una curva | Circulación `∮V·ds` (sustentación) |

**Truco práctico:** en el 95 % de los problemas del curso, las propiedades son
uniformes sobre la sección transversal, así que:

```
∫_A ρ V dA  →  ρ V A          (¡la integral se vuelve una multiplicación!)
```

Solo cuando el perfil de velocidad **no** es uniforme (flujo laminar en tubo)
hay que integrar de verdad, y ahí entran los factores de corrección `α` y `β`
que verás en la Unidad 3.

---

## A.6 Teorema de la divergencia (Gauss)

```
∫_V (∇·F) dV  =  ∮_A F·n dA
```

**En palabras:** "lo que se genera adentro = lo que atraviesa la frontera".

Es el puente entre la forma **diferencial** (en un punto) y la forma **integral**
(en un volumen completo) de las ecuaciones. Tu maestro lo usará una vez para
deducir la ecuación de continuidad diferencial a partir de la integral, y luego
casi no vuelve a aparecer. No lo memorices; entiende la frase.

> 🔗 Es exactamente el mismo teorema que usaste en **Electromagnetismo** para
> pasar de la ley de Gauss integral (`∮E·dA = Q/ε₀`) a la diferencial (`∇·E = ρ/ε₀`).
> Misma matemática, distinto campo.

---

## A.7 Producto punto y flujo a través de una superficie

Esta es la operación que más vas a usar y la que más se equivoca la gente.

```
V·n = |V| |n| cos θ = |V| cos θ        (n es unitario, |n| = 1)
```

Donde `n` es el **vector normal unitario que apunta hacia AFUERA** del volumen
de control (esto es una convención universal, no la cambies).

| Situación | `θ` | `V·n` | Interpretación |
|---|---|---|---|
| El fluido **sale** perpendicular | 0° | `+V` | Flujo saliente → **positivo** |
| El fluido **entra** perpendicular | 180° | `−V` | Flujo entrante → **negativo** |
| El fluido **resbala** paralelo a la superficie | 90° | `0` | No cruza → no cuenta |

> ⭐ **Regla de oro del curso:** *entradas negativas, salidas positivas.*
> Por eso la continuidad se escribe `Σṁ_sale − Σṁ_entra = 0`.

**Caudal (gasto volumétrico):**
```
Q = ∫_A (V·n) dA  =  V_prom · A       [m³/s]
```
**Flujo másico:**
```
ṁ = ∫_A ρ(V·n) dA  =  ρ V_prom A  =  ρQ     [kg/s]
```

---

## A.8 Ecuaciones diferenciales que vas a usar

De todo el curso de EDO, en fluidos usarás básicamente **dos tipos**:

### (a) Separables de primer orden

```
dP/dz = −ρg      →      dP = −ρg dz      →      ∫dP = −∫ρg dz      →      P = −ρgz + C
```

Eso es *toda* la hidrostática. Si `ρ` es constante, sale directo. Si `ρ` varía
(atmósfera, gas), separas variables usando `ρ = P/(RT)`:

```
dP/dz = −(P/RT)·g   →   dP/P = −(g/RT) dz   →   ln P = −gz/(RT) + C   →   P = P₀ e^(−gz/RT)
```

Esa es la **atmósfera isotérmica**. Nada más avanzado que eso.

### (b) EDO lineales de primer orden (vaciado de tanques)

```
A_tanque · dh/dt = −C_d A_orificio √(2gh)
```

Separable también:
```
dh/√h = −(C_d A_o √(2g) / A_t) dt   →   2√h = −k t + C
```
Da el tiempo de vaciado de un tanque. Aparece siempre en un problema de examen.

> 🔗 **Ecuaciones diferenciales (4° sem):** solo necesitas *separación de
> variables*. No hay Laplace, no hay series, no hay EDO de segundo orden en un
> curso normal de Análisis de Fluidos.

---

## A.9 Álgebra lineal: sistemas de ecuaciones

Aparece en **redes de tuberías**: varias tuberías conectadas en nodos.

- En cada **nodo**: `Σ Q_entra = Σ Q_sale` (continuidad) → ecuaciones lineales
- En cada **lazo cerrado**: `Σ h_L = 0` (la energía vuelve al mismo punto) →
  ecuaciones **no lineales** porque `h_L ∝ Q²`

Se resuelven con el **método de Hardy Cross** (iterativo) o metiendo el sistema
a MATLAB/Python/Excel Solver.

> 🔗 **Análisis de circuitos eléctricos (4° sem):** ¡es literalmente lo mismo!
>
> | Circuito eléctrico | Red de tuberías |
> |---|---|
> | Corriente `I` | Caudal `Q` |
> | Voltaje `V` | Carga de presión `h` |
> | Resistencia `R` | Resistencia hidráulica `K` |
> | Ley de nodos de Kirchhoff `ΣI = 0` | Continuidad en nodo `ΣQ = 0` |
> | Ley de mallas `ΣV = 0` | `Σh_L = 0` en el lazo |
> | Ohm `V = IR` (lineal) | `h_L = K Q²` (**cuadrática**, ojo) |
> | Fuente de voltaje | Bomba |
>
> La única diferencia importante: en hidráulica la "ley de Ohm" es cuadrática,
> por eso hay que iterar.

---

## A.10 Métodos numéricos: raíces de ecuaciones implícitas

Aquí sí vas a usar Métodos numéricos de verdad, por una razón concreta: la
**ecuación de Colebrook** para el factor de fricción es implícita.

```
1/√f = −2 log₁₀( ε/(3.7D) + 2.51/(Re·√f) )
```

`f` aparece de los dos lados. No se puede despejar. Tienes tres opciones:

### Opción 1 — Iteración de punto fijo (la más fácil a mano)

Reescribe como `f = g(f)` y repite hasta que no cambie:

```
f_{n+1} = [ −2 log₁₀( ε/(3.7D) + 2.51/(Re·√f_n) ) ]^(−2)
```

Empieza con `f₀ = 0.02`. Converge en 3–4 iteraciones. **Este es el método que
debes usar en un examen con calculadora.**

### Opción 2 — Newton–Raphson (el más rápido, para programar)

Define `F(f) = 1/√f + 2 log₁₀( ε/(3.7D) + 2.51/(Re√f) ) = 0` y aplica
`f_{n+1} = f_n − F(f_n)/F'(f_n)`. Converge en 2–3 iteraciones.

### Opción 3 — Fórmulas explícitas (aproximaciones, error < 2 %)

```
Haaland:      1/√f = −1.8 log₁₀[ (ε/(3.7D))^1.11 + 6.9/Re ]

Swamee-Jain:  f = 0.25 / [ log₁₀( ε/(3.7D) + 5.74/Re^0.9 ) ]²
```

> 💡 **Consejo de examen:** pregúntale a tu maestro si permite Swamee–Jain o
> Haaland. Muchos sí, y te ahorra 5 minutos por problema. Si no, usa el
> diagrama de Moody (leer con 2 cifras significativas es suficiente).

También necesitarás **interpolación lineal** para leer tablas de propiedades:

```
y = y₁ + (y₂ − y₁)·(x − x₁)/(x₂ − x₁)
```

Ejemplo: densidad del agua a 27 °C sabiendo que a 25 °C es 997.0 y a 30 °C es 996.0:
`ρ = 997.0 + (996.0 − 997.0)(27 − 25)/(30 − 25) = 997.0 − 0.4 = 996.6 kg/m³`

---

## A.11 Logaritmos y escalas log-log

El **diagrama de Moody** está en escala log-log. Necesitas saber leerlo:

- En una escala logarítmica, la distancia entre 1 y 2 es la misma que entre 10
  y 20, o entre 100 y 200. **Cada "década" (×10) ocupa el mismo ancho.**
- Las divisiones dentro de una década **no** están equiespaciadas: se van
  apretando (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Para localizar `Re = 3.5 × 10⁵`: busca la década que va de `10⁵` a `10⁶`, y
  dentro de ella el punto marcado "3" y avanza medio espacio hacia el "4".

Una relación de potencias `y = a·xⁿ` se ve como **línea recta** en log-log, con
pendiente `n`. Por eso muchas correlaciones de fluidos se grafican así.

---

# B. Estática

## B.1 Equilibrio: el punto de partida de la hidrostática

```
ΣF = 0        ΣM = 0
```

Un fluido en reposo cumple esto en **cada elemento infinitesimal**. Si tomas un
cubito de fluido de lados `dx, dy, dz` y sumas las fuerzas de presión en sus
caras más su peso, obtienes directamente `dP/dz = −ρg`. Es Estática pura,
solo que aplicada a un elemento diferencial en lugar de a una viga.

---

## B.2 Centroide de un área

El centroide es el "punto promedio" de un área:

```
x̄ = (∫x dA)/A          ȳ = (∫y dA)/A
```

Para figuras compuestas: `ȳ = Σ(A_i · ȳ_i)/ΣA_i`

**Centroides que vas a usar constantemente:**

| Figura | Área | Centroide (desde la base) |
|---|---|---|
| Rectángulo `b × h` | `bh` | `h/2` |
| Triángulo base `b`, altura `h` | `bh/2` | `h/3` |
| Círculo diámetro `D` | `πD²/4` | centro |
| Semicírculo radio `R` | `πR²/2` | `4R/(3π)` desde el diámetro |

> ⭐ **Por qué importa:** la fuerza hidrostática resultante sobre una superficie
> plana sumergida es `F_R = P_C · A`, donde `P_C` es la presión **en el
> centroide**. Sin centroides no hay Unidad 2.

---

## B.3 Momento de inercia de área y teorema de ejes paralelos

El **segundo momento de área** mide qué tan "repartida" está el área respecto a
un eje:

```
I_xx = ∫ y² dA
```

**Teorema de ejes paralelos** (lo vas a usar en cada problema de compuertas):

```
I_xx (eje cualquiera) = I_xx,C (eje por el centroide) + A·d²
```

**Momentos de inercia centroidales que necesitas:**

| Figura | `I_xx,C` |
|---|---|
| Rectángulo `b` (ancho) × `h` (alto) | `b h³/12` |
| Círculo radio `R` | `πR⁴/4` |
| Triángulo base `b`, altura `h` | `b h³/36` |
| Semicírculo radio `R` | `0.1098 R⁴` |
| Elipse semiejes `a` (horiz.), `b` (vert.) | `π a b³/4` |

> ⭐ **Por qué importa:** el **centro de presión** (dónde actúa realmente la
> fuerza resultante) está *debajo* del centroide, y esa distancia extra vale
> exactamente `I_xx,C/(y_C·A)`. Es la fórmula estrella de la Unidad 2.

> 🔗 **Mecánica de materiales (4° sem):** es el mismo `I` de `σ = My/I` en flexión
> de vigas. Misma integral, distinto uso.

---

## B.4 Fuerzas distribuidas → resultante

En Estática cambiabas una carga distribuida `w(x)` [N/m] por una fuerza puntual:

- **Magnitud** de la resultante = **área** bajo el diagrama de carga
- **Ubicación** de la resultante = **centroide** del diagrama de carga

En fluidos es idéntico, solo que la "carga" es la presión `P(h) = ρgh` [N/m²],
que crece **linealmente** con la profundidad → el diagrama de presión es un
**triángulo** (si la superficie llega hasta la superficie libre) o un
**trapecio** (si empieza sumergida).

```
    Superficie libre  ═══════════════
                      │╲
                      │  ╲              ← diagrama de presión triangular
                      │    ╲               P = ρgh
                      │      ╲
             Fondo    │________╲
                                P_max = ρgH
```

Resultante = área del triángulo = `½ · H · (ρgH) · b = ρgH²b/2`, aplicada a
`H/3` del fondo (centroide del triángulo). **Este resultado tiene que coincidir
con la fórmula del centro de presión** — es un excelente autoexamen.

---

# C. Dinámica

## C.1 Segunda ley de Newton en fluidos

```
ΣF = m·a
```

Aplicada a un elemento de fluido que se mueve, con `a` expresada en coordenadas
del campo (Eulerianas), produce la **ecuación de Euler**, y si le sumas la
viscosidad, las **ecuaciones de Navier–Stokes**. Bernoulli sale de integrar
Euler a lo largo de una línea de corriente. Todo el capítulo 3 es Newton.

**La aceleración de una partícula de fluido** (concepto nuevo, ver §C.4):

```
a = DV/Dt = ∂V/∂t  +  (V·∇)V
             ↑           ↑
          local      convectiva
     (cambia con   (cambia porque la partícula
      el tiempo)    se movió a otro lugar)
```

**Ejemplo que aclara todo:** una boquilla en régimen permanente. `∂V/∂t = 0`
(el flujo no cambia con el tiempo), pero una gota **sí** acelera al pasar por la
boquilla porque se mueve a una zona donde la velocidad es mayor. Esa aceleración
es 100 % convectiva: `u ∂u/∂x`.

---

## C.2 Impulso y cantidad de movimiento

```
Σ F · Δt = Δ(m·V)            →           ΣF = d(mV)/dt
```

En fluidos, en lugar de "una masa que cambia de velocidad", tienes "un chorro
constante de masa que entra con una velocidad y sale con otra":

```
ΣF = Σ(ṁV)_sale − Σ(ṁV)_entra
```

**Este es el resultado más útil del curso para un mecatrónico:** te da la fuerza
que un chorro le pega a un álabe, la fuerza que un codo le transmite a su
soporte, el empuje de un cohete o de una turbina, y la reacción de una boquilla
de bombero.

> ⚠️ **Es una ecuación VECTORIAL.** Hay que descomponer en `x` y `y` con signos.
> El error #1 del curso es olvidar que la velocidad de entrada lleva signo
> según su dirección, no según sea entrada.

---

## C.3 Trabajo, energía y potencia

```
Trabajo de una fuerza:      W = F·d
Energía cinética:           EC = ½mV²
Energía potencial:          EP = mgz
Potencia:                   Ẇ = dW/dt = F·V
```

En fluidos se dividen entre el peso (`mg`) para expresarlas como **cargas**
(alturas en metros), que es como trabaja toda la industria de bombeo:

```
½mV²/(mg) = V²/2g        →   carga de velocidad   [m]
mgz/(mg)  = z            →   carga de elevación   [m]
PV/(mg)   = P/(ρg)       →   carga de presión     [m]
```

**Sumar tres cosas en metros** es la razón de ser de Bernoulli. Un manómetro que
marca 200 kPa "equivale" a `200000/(998·9.81) = 20.4 m` de columna de agua.

**Potencia hidráulica:**
```
Ẇ = ρ g Q h        [W]        con Q en m³/s y h en m
```

---

## C.4 Sistema vs volumen de control (la idea más importante del curso)

En **Dinámica** siempre analizaste un **sistema**: una masa identificada que
sigues a donde vaya. Se llama descripción **Lagrangiana**.

```
Sistema (Lagrangiano):    "sigo ESTA pelota"
```

Con fluidos eso es inviable: no puedes seguir cada molécula de agua del río.
Entonces cambiamos de estrategia: fijamos una **región del espacio** (el
volumen de control) y contamos qué entra y qué sale. Se llama descripción
**Euleriana**.

```
Volumen de control (Euleriano):  "me paro en el puente y cuento cuánta agua pasa"
```

| | Sistema | Volumen de control |
|---|---|---|
| Qué es | Masa fija identificada | Región del espacio fija (o móvil) |
| La masa | Siempre la misma | Entra y sale |
| Descripción | Lagrangiana | Euleriana |
| Se usa en | Dinámica, Termo de sistemas cerrados | **Todo Análisis de Fluidos** |

El **Teorema de Transporte de Reynolds (RTT)** es la fórmula de traducción entre
los dos. Se ve intimidante pero dice algo obvio:

```
 dB_sist/dt   =   d/dt ∫_VC (βρ) dV   +   ∫_SC (βρ)(V_r·n) dA
      ↑                    ↑                        ↑
 lo que le pasa      lo que se acumula        lo que se lleva
 a la masa que        dentro de la caja        el flujo que
 estoy siguiendo                               cruza la frontera
```

**En español:** *cambio para la masa = acumulación dentro + neto que sale*.

Si `B` = masa → continuidad. Si `B` = cantidad de movimiento → ecuación de
momentum. Si `B` = energía → ecuación de energía. **Una sola herramienta, tres
ecuaciones.**

> 🔗 **Termodinámica (4° sem):** cuando viste "volumen de control" y "sistema
> cerrado", y la ecuación de energía de flujo estacionario, ya estabas usando el
> RTT sin que te lo dijeran así.

---

## C.5 Movimiento relativo

Cuando el volumen de control se mueve (un álabe de turbina, un carrito
impulsado por un chorro), usas la **velocidad relativa**:

```
V_r = V_fluido − V_VC
```

Toda la ecuación de momentum se escribe con `V_r` en los términos de flujo.

> 🔗 **Dinámica (4° sem):** es exactamente `v_A/B = v_A − v_B`, el movimiento
> relativo que usaste en mecanismos y en cinemática de cuerpo rígido. Y lo vas a
> volver a usar en **Mecanismos**, este mismo semestre, con los triángulos de
> velocidades.

---

# D. Termodinámica

De todo el curso de Fundamentos de Termodinámica, lo que se usa aquí es:

### D.1 Gas ideal

```
P V = m R T            o            P = ρ R T
```

- `P` = presión **ABSOLUTA** en Pa (nunca manométrica)
- `T` = temperatura **ABSOLUTA** en K (`K = °C + 273.15`)
- `R` = constante **específica** del gas = `R_universal / M`
  - `R_u = 8.314 J/(mol·K)` = `8314 J/(kmol·K)`
  - Aire (`M = 28.97 kg/kmol`) → `R_aire = 287 J/(kg·K)`
  - Agua vapor (`M = 18.02`) → `R = 461.5 J/(kg·K)`

**Se usa para:** calcular la densidad del aire a cualquier presión y temperatura
(`ρ = P/RT`), y para todo lo de neumática.

### D.2 Primera ley y energía de flujo

```
Q̇ − Ẇ = Σ ṁ_sale (h + V²/2 + gz) − Σ ṁ_entra (h + V²/2 + gz)
```

Donde `h = u + P/ρ` es la **entalpía específica**. El término `P/ρ` se llama
**trabajo de flujo**: es la energía que se necesita para empujar el fluido hacia
adentro del volumen de control.

> ⭐ Cuando el flujo es incompresible y adiabático, esta ecuación se convierte
> exactamente en la **ecuación general de la energía** de fluidos:
> `P₁/γ + V₁²/2g + z₁ + h_bomba = P₂/γ + V₂²/2g + z₂ + h_turbina + h_L`
>
> Y si además no hay fricción ni máquinas, se reduce a **Bernoulli**.
> Bernoulli **no es** una ley aparte: es la primera ley de la termodinámica sin
> pérdidas.

### D.3 Propiedades y cambio de fase

- **Presión de vapor `P_v`**: la presión a la que un líquido hierve a una
  temperatura dada. El agua a 20 °C hierve si la presión baja a 2.34 kPa.
  → Es la causa de la **cavitación** en bombas.
- **Proceso isotérmico / adiabático** en gases: aparece en compresibilidad y en
  neumática.

### D.4 Calor específico y relación de calores específicos

```
k = c_p/c_v          Aire: k = 1.4
```
Se usa para la velocidad del sonido `c = √(kRT)` y flujo compresible.

---

# E. Mecánica de materiales

### E.1 Esfuerzo normal y cortante

```
σ = F_perpendicular / A          τ = F_paralela / A
```

**La definición de fluido está en el esfuerzo cortante:**

| | Sólido | Fluido |
|---|---|---|
| Ante `τ` | Se deforma un ángulo **finito** `γ = τ/G` y se detiene | Se deforma **indefinidamente**, con rapidez `dγ/dt` |
| Ley constitutiva | Hooke: `τ = G·γ` | Newton: `τ = μ·(dγ/dt) = μ·(du/dy)` |
| La constante | `G` = módulo de rigidez [Pa] | `μ` = viscosidad [Pa·s] |

> ⭐ **Compara las dos leyes.** Son la misma forma: esfuerzo = constante ×
> deformación. La única diferencia es que en el sólido es deformación, y en el
> fluido es **rapidez** de deformación. Ahí está toda la esencia de la materia.

### E.2 Recipientes a presión de pared delgada

Cuando calcules la presión dentro de un tubo o tanque, el espesor que necesita
la pared sale de:

```
Esfuerzo circunferencial (hoop):     σ_h = P·D / (2t)
Esfuerzo longitudinal:               σ_L = P·D / (4t)
```

(`D` = diámetro interior, `t` = espesor). El circunferencial es el doble —por
eso las salchichas se revientan a lo largo, no a lo ancho.

**Se usa en:** seleccionar la cédula (schedule) de una tubería, dimensionar un
acumulador hidráulico, verificar un cilindro neumático.

---

# F. Unidades y análisis dimensional básico

### F.1 Dimensiones fundamentales

| Dimensión | Símbolo | Unidad SI |
|---|---|---|
| Masa | M | kg |
| Longitud | L | m |
| Tiempo | T | s |
| Temperatura | Θ | K |

Toda cantidad física es un producto de potencias de estas. Ejemplos:

```
Velocidad      V = L/T          =  L T⁻¹
Aceleración    a = L/T²         =  L T⁻²
Fuerza         F = ma           =  M L T⁻²      (1 N = 1 kg·m/s²)
Presión        P = F/A          =  M L⁻¹ T⁻²    (1 Pa = 1 N/m²)
Densidad       ρ = m/V          =  M L⁻³
Viscosidad     μ = τ/(du/dy)    =  M L⁻¹ T⁻¹    (1 Pa·s)
Energía        E = F·d          =  M L² T⁻²     (1 J)
Potencia       Ẇ = E/t          =  M L² T⁻³     (1 W)
Caudal         Q = V/t          =  L³ T⁻¹
```

### F.2 Principio de homogeneidad dimensional

**Todos los términos de una ecuación física válida tienen las mismas dimensiones.**

Esto es tu red de seguridad: si en un examen llegas a `P = ρ g h²`, las
dimensiones no cuadran (`M L⁻¹T⁻² ≠ M L⁻¹T⁻² · L`) y sabes que te equivocaste
antes de gastar 10 minutos. **Verifica dimensiones siempre.**

### F.3 Conversiones que debes tener memorizadas

```
PRESIÓN
1 atm  = 101.325 kPa = 1.01325 bar = 760 mmHg = 14.696 psi = 10.33 m.c.a.
1 bar  = 100 kPa
1 psi  = 6.895 kPa
1 kgf/cm² = 98.07 kPa ≈ 1 bar        (el "kilo" de los talleres mexicanos)
1 m.c.a. (metro de columna de agua) = 9.81 kPa

CAUDAL
1 m³/s = 1000 L/s = 3600 m³/h = 15850 gpm (US)
1 L/s  = 3.6 m³/h = 15.85 gpm
1 gpm  = 6.309×10⁻⁵ m³/s = 0.06309 L/s

VISCOSIDAD
1 Pa·s   = 10 poise (P) = 1000 cP (centipoise)
1 m²/s   = 10⁴ stokes (St) = 10⁶ cSt         (agua a 20 °C ≈ 1 cSt)

POTENCIA
1 HP = 745.7 W        1 CV = 735.5 W        1 kW = 1.341 HP

FUERZA / MASA
1 kgf = 9.81 N        1 lbf = 4.448 N       1 slug = 14.59 kg
```

### F.4 Valores de referencia que debes traer en la cabeza

```
g = 9.81 m/s²
Agua a 20 °C:   ρ = 998 kg/m³   γ = 9790 N/m³   μ = 1.00×10⁻³ Pa·s   ν = 1.00×10⁻⁶ m²/s
Agua (aprox.):  ρ ≈ 1000 kg/m³  γ ≈ 9810 N/m³   (úsalos si no dan temperatura)
Aire a 20 °C, 1 atm:  ρ = 1.204 kg/m³   μ = 1.82×10⁻⁵ Pa·s   ν = 1.51×10⁻⁵ m²/s
Mercurio:  ρ = 13 560 kg/m³  (SG = 13.6)
P_atm estándar = 101.325 kPa
```

> ⚠️ **TRAMPA CLÁSICA:** la viscosidad del aire es **mil veces menor** que la
> del agua, pero la viscosidad **cinemática** del aire es **quince veces MAYOR**
> que la del agua (porque `ν = μ/ρ` y el aire es 830 veces menos denso).
> Confundir `μ` con `ν` es el error más caro del curso.

---

# G. Autodiagnóstico (15 preguntas)

Respóndelas antes de empezar. Si fallas más de 4, regresa a las secciones
correspondientes. Las respuestas están al final.

1. ¿Qué significa físicamente que `∇·V = 0`?
2. Si `n` apunta hacia afuera del volumen de control y el fluido entra
   perpendicularmente, ¿`V·n` es positivo o negativo?
3. ¿Cuál es el centroide de un triángulo de base `b` y altura `h`, medido desde
   la base?
4. ¿Cuánto vale `I_xx,C` de un rectángulo de ancho `b` y alto `h`?
5. Escribe la segunda ley de Newton en forma de flujo (para un volumen de control).
6. ¿Qué diferencia hay entre un **sistema** y un **volumen de control**?
7. ¿Cuánto vale `R` para el aire y en qué unidades?
8. Convierte 150 psi a kPa y a bar.
9. Convierte 300 gpm a L/s.
10. ¿Cuál es la diferencia entre `μ` y `ν`, y cuáles son sus unidades?
11. Escribe la ley de Hooke en cortante y la ley de viscosidad de Newton, y di
    en qué se parecen.
12. ¿Cuánto es 2.5 bar en metros de columna de agua?
13. La densidad del agua a 40 °C es 992.1 y a 50 °C es 988.1 kg/m³.
    Interpola para 45 °C.
14. Resuelve `f = [−2 log₁₀(0.0002/3.7 + 2.51/(10⁵·√f))]⁻²` empezando en `f = 0.02`.
    (2 iteraciones bastan.)
15. ¿Por qué `dP/dz = −ρg` lleva signo negativo?

<details>
<summary><b>Respuestas</b></summary>

1. Que el fluido es **incompresible**: en cualquier punto entra exactamente el
   mismo volumen que sale; no se crea ni se destruye volumen.
2. **Negativo** (`cos 180° = −1`). Convención: entradas negativas, salidas positivas.
3. `h/3` desde la base (`2h/3` desde el vértice).
4. `I_xx,C = b·h³/12`.
5. `ΣF = Σ(ṁV)_sale − Σ(ṁV)_entra` (ecuación vectorial). Forma completa:
   `ΣF = d/dt∫_VC ρV dV + ∫_SC ρV(V_r·n)dA`.
6. El sistema es una **masa fija** que sigues a donde vaya (Lagrangiano); el
   volumen de control es una **región del espacio fija** por la que el fluido
   entra y sale (Euleriano).
7. `R_aire = 287 J/(kg·K)`.
8. `150 psi × 6.895 = 1034 kPa = 10.34 bar`.
9. `300 gpm × 0.06309 = 18.9 L/s`.
10. `μ` = viscosidad **dinámica** o absoluta [Pa·s = kg/(m·s)]; `ν = μ/ρ` =
    viscosidad **cinemática** [m²/s]. `μ` mide la fuerza cortante; `ν` mide la
    difusión de cantidad de movimiento.
11. `τ = G·γ` (sólido, deformación finita) y `τ = μ·du/dy` (fluido, rapidez de
    deformación). Ambas son "esfuerzo = constante × deformación"; el fluido
    responde a la **rapidez** de deformación, el sólido a la deformación misma.
12. `2.5 bar = 250 kPa`; `h = P/(ρg) = 250000/(1000×9.81) = 25.5 m.c.a.`
13. `992.1 + (988.1 − 992.1)(45 − 40)/(50 − 40) = 992.1 − 2.0 = 990.1 kg/m³`.
14. `f₀ = 0.02` → `√f = 0.1414`; `2.51/(10⁵ × 0.1414) = 1.775×10⁻⁴`;
    `0.0002/3.7 = 5.405×10⁻⁵`; suma `= 2.316×10⁻⁴`;
    `log₁₀ = −3.6355`; `−2(−3.6355) = 7.271` → `f = 1/7.271² = 0.01891`.
    Segunda iteración: `√f = 0.13752`; `2.51/(10⁵×0.13752) = 1.825×10⁻⁴`;
    suma `= 2.366×10⁻⁴`; `log₁₀ = −3.6262`; `7.2524` → **`f = 0.01901`**. Convergió.
15. Porque `z` se mide hacia **arriba** y la presión **disminuye** al subir. El
    signo menos dice "subir = menos presión".

</details>

---

[⬅ Volver al índice](./README.md) · [Siguiente: U1 Propiedades de los fluidos ➡](./01-propiedades-de-los-fluidos.md)
