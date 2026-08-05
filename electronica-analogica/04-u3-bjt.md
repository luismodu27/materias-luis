# 04 · Unidad 3a — Transistor bipolar de unión (BJT)

**Competencias oficiales:** *Analizar circuitos con transistores para evaluar su
funcionamiento. Diseñar las redes de polarización de acuerdo a las necesidades de
aplicación. Seleccionar los transistores considerando sus valores nominales.*

> **Ésta es la unidad más larga y la que más se reprueba.** No es difícil: es
> repetitiva. Todo se reduce a *"haz DC, encuentra el punto Q, calcula $r_e$,
> haz AC"*. Si haces 30 problemas de polarización, la unidad se vuelve mecánica.

**Contenido**
1. [Construcción interna y funcionamiento](#1-construcción-interna-y-funcionamiento-tema-311)
2. [α, β y las relaciones de corriente](#2-α-β-y-las-relaciones-de-corriente)
3. [Curvas características y regiones de operación](#3-curvas-características-y-regiones-de-operación)
4. [Las tres configuraciones](#4-las-tres-configuraciones-tema-312)
5. [Circuitos de polarización](#5-circuitos-de-polarización-tema-313)
6. [Recta de carga DC y punto Q](#6-recta-de-carga-dc-y-punto-q)
7. [El transistor como interruptor](#7-el-transistor-como-interruptor-tema-315)
8. [El transistor como amplificador: pequeña señal](#8-el-transistor-como-amplificador-tema-314)
9. [Amplificador emisor común](#9-amplificador-emisor-común-ec)
10. [Seguidor emisor (colector común)](#10-seguidor-emisor-colector-común-cc)
11. [Base común](#11-base-común-bc)
12. [Recta de carga AC y excursión máxima](#12-recta-de-carga-ac-y-excursión-máxima)
13. [Respuesta en frecuencia](#13-respuesta-en-frecuencia-extra)
14. [Hojas de datos y pruebas](#14-hojas-de-datos-y-pruebas-tema-316)
15. [Resumen y autoevaluación](#15-resumen-de-la-unidad-3a)

---

## 1. Construcción interna y funcionamiento (tema 3.1.1)

### 1.1 Estructura

Un BJT son **dos uniones PN compartiendo una capa central**. Hay dos tipos:

```
        NPN                          PNP
   ┌────┬────┬────┐            ┌────┬────┬────┐
   │ N  │ P  │ N  │            │ P  │ N  │ P  │
   └────┴────┴────┘            └────┴────┴────┘
     E    B    C                  E    B    C

     C                             C
     │                             │
   ──┤ ↙                         ──┤ ↖
  B  │                          B  │
   ──┤                           ──┤
     │↓ (flecha SALE)              │↑ (flecha ENTRA)
     E                             E
```

**Mnemotecnia de la flecha:** en el símbolo, la flecha va **siempre en el
emisor** y apunta en el sentido de la corriente convencional a través de la unión
base-emisor. **NPN = No aPuNta a la base** (la flecha sale). **PNP = aPuNta a la
base** (entra).

Las tres regiones **no son simétricas** —y esto es lo que hace que el transistor
funcione:

| Región | Dopado | Ancho | Función |
|---|---|---|---|
| **Emisor** | Muy alto | Medio | *Emite* portadores hacia la base |
| **Base** | **Bajo** | **Muy delgada** (< 1 µm) | Controla el flujo |
| **Colector** | Medio | Ancho | *Colecta* los portadores; disipa el calor |

> **Por eso NO puedes hacer un transistor uniendo dos diodos.** La base tiene
> que ser común, delgadísima y poco dopada. Dos diodos separados tienen bases
> gruesas e independientes: no hay efecto transistor.

### 1.2 Cómo funciona (NPN en región activa)

La condición para amplificar es:

> **Unión base-emisor en DIRECTA** ($V_{BE} \approx +0.7$ V) y
> **unión base-colector en INVERSA** ($V_{BC} < 0$, es decir $V_C > V_B$).

Con esa polarización pasa lo siguiente:

1. La unión BE en directa **inyecta muchísimos electrones** del emisor (muy
   dopado) hacia la base.
2. La base es **delgadísima y poco dopada**, así que casi ningún electrón
   encuentra un hueco con quien recombinarse.
3. Esos electrones llegan por difusión hasta el borde de la unión BC, y ahí el
   campo eléctrico de la unión inversa **los barre hacia el colector**.
4. **Sólo el 1 % o menos se recombina en la base** y sale por la terminal de base.

```
      E                    B                        C
   ┌──────┐          ┌───────────┐            ┌──────────┐
   │  N++ │          │     P     │            │    N     │
   │      │ ══════▶  │  (delgada)│  ══════▶   │          │
   │      │ 100 e⁻   │           │   99 e⁻    │          │
   └──────┘          └─────┬─────┘            └──────────┘
                        1 e⁻ ↓  ← se recombinan
                        I_B (pequeñísima)

   V_BE = +0.7 V (directa)      V_BC < 0 (inversa)
```

**La idea clave, en una frase:** *una corriente pequeña en la base controla una
corriente grande entre colector y emisor.* El transistor es una **fuente de
corriente controlada por corriente**.

> **Analogía útil (y sus límites).** Es como una llave de agua: el esfuerzo
> pequeño de tu mano (corriente de base) controla un caudal grande (corriente de
> colector). Pero el agua **ya estaba ahí**: el transistor no genera energía, la
> toma de $V_{CC}$. Un amplificador **modula** la energía de la fuente de
> alimentación con la forma de la señal de entrada.

### 1.3 PNP: exactamente lo mismo, todo invertido

| | NPN | PNP |
|---|---|---|
| Portadores que cruzan la base | Electrones | Huecos |
| $V_{BE}$ | **+**0.7 V | **−**0.7 V |
| $V_{CE}$ | Positivo | Negativo |
| $V_{CC}$ | Positivo respecto a tierra | Negativo (o el emisor va a $+V_{CC}$) |
| Corriente de colector | **Entra** al colector | **Sale** del colector |

**Truco práctico:** analiza el PNP con todas las polaridades y corrientes
invertidas respecto al NPN, y las mismas fórmulas valen en magnitud. En
Mecatrónica los PNP se usan sobre todo como **conmutadores del lado alto**
(*high-side switch*), donde el emisor va a $+V_{CC}$ y la carga cuelga del
colector hacia tierra.

---

## 2. α, β y las relaciones de corriente

### La ecuación fundamental (es sólo LCK)

$$\boxed{I_E = I_C + I_B}$$

### Alfa ($\alpha$) — ganancia en base común

$$\alpha = \frac{I_C}{I_E} \qquad\qquad \alpha \approx 0.95 - 0.998$$

Es la fracción de portadores emitidos que **sí** llegan al colector. Siempre es
menor que 1.

### Beta ($\beta$ o $h_{FE}$) — ganancia en emisor común

$$\boxed{\beta = \frac{I_C}{I_B}} \qquad\qquad \beta \approx 20 - 800$$

Es **la** ganancia de corriente del transistor. De aquí sale todo:

$$I_C = \beta I_B \qquad\qquad I_E = (\beta+1)I_B \qquad\qquad I_E = \frac{I_C}{\alpha}$$

### Relación entre α y β

$$\beta = \frac{\alpha}{1-\alpha} \qquad\qquad \alpha = \frac{\beta}{\beta+1}$$

| $\alpha$ | $\beta$ |
|---|---|
| 0.95 | 19 |
| 0.98 | 49 |
| 0.99 | 99 |
| 0.995 | 199 |
| 0.998 | 499 |

> **Aproximación que se usa siempre:** como $\beta \gg 1$, se toma
> $I_C \approx I_E$ (error < 1 % con $\beta$ = 100). Úsala sin culpa en el
> análisis AC; en DC conviene mantener el $(\beta+1)$ cuando resuelves la malla
> de base.

### ⚠️ El problema de β (esto define todo el diseño de polarización)

$\beta$ **no es un dato confiable**:

1. **Varía enormemente entre unidades del mismo modelo.** El 2N2222A especifica
   $h_{FE}$ de **35 a 300**: ¡un factor de casi 9! Aquí es donde aplica lo de
   **Estadística y control de calidad**: es una variable aleatoria, no una
   constante.
2. **Varía con $I_C$.** Tiene un máximo a corriente media y cae en los extremos.
3. **Varía con la temperatura.** Aumenta aproximadamente 0.5–1 %/°C.

**Consecuencia de ingeniería:** *un buen circuito de polarización es aquel cuyo
punto Q casi no depende de $\beta$.* Esa es la razón de ser de la §5.

### $\beta_{DC}$ vs $\beta_{AC}$

- $\beta_{DC} = h_{FE} = I_C/I_B$: cociente en el punto Q (para el análisis DC).
- $\beta_{AC} = h_{fe} = \Delta I_C/\Delta I_B$: la **derivada** en el punto Q
  (para el análisis AC).

Son numéricamente parecidos y en este curso normalmente se usan indistintamente,
pero conceptualmente son cosas distintas (uno es un cociente, otro una pendiente).

---

## 3. Curvas características y regiones de operación

### 3.1 Característica de entrada (base-emisor)

Es simplemente **la curva de un diodo**: $I_B$ vs $V_{BE}$, exponencial, con codo
en 0.7 V. Por eso en todos los cálculos usamos $V_{BE} = 0.7$ V.

También hereda su comportamiento térmico: **$V_{BE}$ baja 2 mV por cada °C**.

### 3.2 Característica de salida (colector-emisor)

Familia de curvas de $I_C$ contra $V_{CE}$, una por cada valor de $I_B$:

```
   I_C (mA)
     │        ┌──────────────────── I_B = 50 µA
   6 │       ╱
     │      │   ┌───────────────── I_B = 40 µA
   5 │     ╱   ╱
     │    │   │  ┌──────────────── I_B = 30 µA
   4 │   ╱   ╱  ╱
     │  │   │  │   ┌────────────── I_B = 20 µA
   3 │ ╱   ╱  ╱   ╱
     ││   │  │   │    ┌─────────── I_B = 10 µA
   2 │╱  ╱  ╱   ╱    ╱
     ││ │  │   │    │
   1 ││╱  ╱   ╱    ╱
     │││ │  ╱    ╱
   0 └┴┴─┴──┴───┴──────────────────────► V_CE (V)
      │←→│         REGIÓN ACTIVA
      SAT  0.2V         (útil para amplificar)
     ──────────────────────────────────  I_B = 0 → CORTE
```

**Lo que hay que leer en esa gráfica:**
- En la región activa las curvas son **casi horizontales**: $I_C$ depende de
  $I_B$ y **casi nada** de $V_{CE}$. Eso es exactamente el comportamiento de una
  **fuente de corriente**.
- La ligera pendiente hacia arriba se llama **efecto Early** (modulación del
  ancho de base) y se cuantifica con el **voltaje Early** $V_A$ (50–150 V). De
  ahí sale la resistencia de salida $r_o = V_A/I_C$.

### 3.3 Las cuatro regiones (tabla imprescindible)

| Región | Unión B-E | Unión B-C | Comportamiento | Uso |
|---|---|---|---|---|
| **Corte** | Inversa | Inversa | $I_C \approx 0$, $V_{CE}\approx V_{CC}$ | Interruptor **abierto** |
| **Activa** | **Directa** | **Inversa** | $I_C = \beta I_B$ | **Amplificador** |
| **Saturación** | Directa | **Directa** | $V_{CE}\approx0.2$ V, $I_C < \beta I_B$ | Interruptor **cerrado** |
| Activa inversa | Inversa | Directa | Ganancia pésima | Casi nunca |

### 3.4 Cómo verificar en qué región estás (protocolo de examen)

Al terminar cualquier análisis DC, **verifica siempre**:

```
   ¿V_BE ≈ 0.7 V?  ─── NO ──► CORTE:  I_B = I_C = 0, V_CE = V_CC
        │ SÍ
        ▼
   Calcula I_C = β·I_B  y  V_CE
        │
   ¿V_CE > V_CE(sat) ≈ 0.2 V?  ─── NO ──► SATURACIÓN:
        │ SÍ                              V_CE = 0.2 V
        ▼                                 I_C(sat) = (V_CC − 0.2)/(R_C + R_E)
   REGIÓN ACTIVA ✔                        (y OJO: I_C ≠ β·I_B aquí)
```

> **Si te da $V_{CE}$ negativo, el transistor está saturado y tu resultado no
> vale.** Rehaz el problema como saturación. Es el error más común del parcial.

---

## 4. Las tres configuraciones (tema 3.1.2)

La configuración se define por **cuál terminal es común a la entrada y a la
salida** (o, en AC, cuál está conectada a tierra).

```
 EMISOR COMÚN (EC)        COLECTOR COMÚN (CC)      BASE COMÚN (BC)
                            = seguidor emisor
      V_CC                     V_CC                    V_CC
       │                        │                       │
      [R_C]                     │                      [R_C]
       │                       ─┤                       ├── salida
       ├── salida          entrada                     ─┤
      ─┤                       ─┤                       │
 entrada │                      │                    entrada
      ─┤                       [R_E]                    │
       │                        ├── salida             [R_E]
      GND                      GND                      │
                                                       GND
```

### Tabla comparativa (memorízala: cae en el examen)

| Característica | **Emisor común** | **Colector común** | **Base común** |
|---|---|---|---|
| Ganancia de voltaje $A_v$ | **Alta** (−50 a −500) | ≈ **1** (0.98) | **Alta** (+50 a +500) |
| Ganancia de corriente $A_i$ | **Alta** ($\beta$) | **Alta** ($\beta+1$) | ≈ **1** ($\alpha$) |
| Ganancia de potencia | **La más alta** | Media | Media |
| Impedancia de entrada $Z_i$ | Media (1–3 kΩ) | **Muy alta** (10–500 kΩ) | **Muy baja** (10–50 Ω) |
| Impedancia de salida $Z_o$ | Alta ($\approx R_C$) | **Muy baja** (10–50 Ω) | Alta ($\approx R_C$) |
| Desfase entrada-salida | **180°** (invierte) | 0° | 0° |
| Respuesta en frecuencia | Limitada (efecto Miller) | Buena | **La mejor** |
| **Se usa para** | Amplificar en general | **Adaptar impedancias** (buffer), etapa de salida | **RF y alta frecuencia** |

**Regla mnemotécnica:** *la terminal común es la que NO gana nada.*
- Base común: la corriente entra por el emisor y sale por el colector, y como
  $I_C\approx I_E$, no hay ganancia de corriente.
- Colector común: el emisor "sigue" a la base, así que no hay ganancia de voltaje.
- Emisor común: no es común ni la entrada ni la salida ⟹ gana en ambas.

---

## 5. Circuitos de polarización (tema 3.1.3)

**Objetivo de la polarización:** colocar el puntoQ en la región activa, en un
lugar **estable** que permita la máxima excursión de señal sin distorsión.

### 5.1 Polarización fija (base resistor) — la peor, pero la más simple

```
        V_CC
         │
    ┌────┼──────┐
   [R_B] │     [R_C]
    │    │      │
    ├────┘      ├──── V_C
    │           │
    └───────────┤ C
              B ┤
                │ E
               GND
```

**Malla de base:** $V_{CC} = I_BR_B + V_{BE}$

$$\boxed{I_B = \frac{V_{CC}-V_{BE}}{R_B}} \qquad I_C = \beta I_B \qquad \boxed{V_{CE} = V_{CC} - I_CR_C}$$

> **Ejemplo.** $V_{CC}=12$ V, $R_B=470$ kΩ, $R_C=2.2$ kΩ.
>
> | $\beta$ | $I_B$ | $I_C$ | $V_{CE}$ |
> |---|---|---|---|
> | 100 | 24.04 µA | 2.404 mA | **6.71 V** ✔ activa |
> | 200 | 24.04 µA | 4.809 mA | **1.42 V** ✖ casi saturado |
>
> **Al duplicarse $\beta$, $I_C$ se duplicó y el punto Q se fue a la orilla.**
> Con $\beta = 250$ el transistor entraría en saturación y el amplificador
> dejaría de funcionar.

**Veredicto:** $I_B$ es fija, así que $I_C = \beta I_B$ hereda **toda** la
variabilidad de $\beta$. **No se usa en amplificadores.** Sí es común en
circuitos de conmutación, donde la saturación es lo que se busca.

### 5.2 Polarización con realimentación de emisor

Se agrega $R_E$. Ahora la malla de base incluye la caída del emisor:

$$V_{CC} = I_BR_B + V_{BE} + I_ER_E = I_BR_B + V_{BE} + (\beta+1)I_BR_E$$

$$\boxed{I_B = \frac{V_{CC}-V_{BE}}{R_B + (\beta+1)R_E}}$$

**Por qué estabiliza (mecanismo de realimentación negativa — entiéndelo, no lo
memorices):**

$$\beta\uparrow \;\Rightarrow\; I_C\uparrow \;\Rightarrow\; I_E\uparrow \;\Rightarrow\; V_E = I_ER_E\uparrow \;\Rightarrow\; V_{BE}=V_B-V_E\downarrow \;\Rightarrow\; I_B\downarrow \;\Rightarrow\; I_C\downarrow$$

El circuito **se corrige solo**. Ésta es tu primera realimentación negativa del
curso, y es la misma idea que gobierna el amplificador operacional de la Unidad 4.

### 5.3 Polarización por divisor de voltaje — **la estándar**

Es la que se usa en el 90 % de los amplificadores reales. Apréndetela bien.

```
         V_CC
          │
     ┌────┴────┐
    [R1]      [R_C]
     │         │
     ├─────────┼─── V_C (salida)
     │       C │
    [R2]  B ───┤
     │         │ E
     ├─────────┤
     │        [R_E]
     │         │
    GND       GND
```

#### Método exacto (con Thévenin)

**Paso 1 — Theveniza el divisor** (ver [01 §4](01-prerrequisitos.md)):
$$V_{TH} = V_{CC}\frac{R_2}{R_1+R_2} \qquad\qquad R_{TH} = R_1\parallel R_2$$

**Paso 2 — Malla de base:**
$$V_{TH} = I_BR_{TH} + V_{BE} + (\beta+1)I_BR_E$$
$$\boxed{I_B = \frac{V_{TH}-V_{BE}}{R_{TH}+(\beta+1)R_E}}$$

**Paso 3 — Corrientes y voltajes:**
$$I_C = \beta I_B \qquad I_E = (\beta+1)I_B$$
$$V_E = I_ER_E \qquad V_C = V_{CC}-I_CR_C \qquad \boxed{V_{CE} = V_{CC}-I_C R_C - I_E R_E}$$

#### Método aproximado (rápido)

Si la corriente de base es despreciable frente a la del divisor, el divisor
"no se entera" del transistor:

$$V_B \approx V_{TH} \qquad V_E = V_B - 0.7 \qquad I_E = \frac{V_E}{R_E} \qquad I_C\approx I_E$$

**Condición de validez:**
$$\boxed{\beta R_E \ge 10\,R_2}$$
(equivalente a $R_{TH} \le 0.1\beta R_E$). Si se cumple, el error es < 5 %.

#### Ejemplo comparativo completo

$V_{CC}=12$ V, $R_1=68$ kΩ, $R_2=12$ kΩ, $R_C=2.2$ kΩ, $R_E=1$ kΩ.
$V_{TH}=1.80$ V, $R_{TH}=10.2$ kΩ.

| $\beta$ | $I_B$ | $I_C$ (exacto) | $V_{CE}$ | Cambio en $I_C$ |
|---|---|---|---|---|
| 100 | 9.89 µA | **0.989 mA** | 8.83 V | — |
| 200 | 5.21 µA | **1.042 mA** | 8.66 V | +5.3 % |
| 300 | 3.54 µA | **1.060 mA** | 8.60 V | **+7.2 %** |

**¡$\beta$ se triplicó y $I_C$ sólo cambió 7 %!** Compáralo con la polarización
fija, donde triplicar $\beta$ triplica $I_C$. **Ésa es la razón de que esta
topología sea el estándar.**

*Método aproximado en este ejemplo:* $V_E = 1.80-0.7 = 1.10$ V,
$I_E = 1.10$ mA. Verificación de la regla: $\beta R_E = 100$ kΩ contra
$10R_2 = 120$ kΩ ⟹ **no se cumple** con $\beta=100$, y efectivamente el error es
del 11 %. Con $\beta = 300$: $\beta R_E = 300$ kΩ > 120 kΩ ✔ y el error baja
a 3.7 %. **La regla funciona: te avisa cuándo no confiar en la aproximación.**

#### Criterios de diseño (para cuando TÚ eliges los valores)

Regla clásica de diseño, cómoda y robusta:

| Criterio | Valor | Razón |
|---|---|---|
| $V_E$ | $\approx 0.1\,V_{CC}$ (o 1–2 V) | Suficiente para estabilizar sin desperdiciar excursión |
| $V_{CE}$ | $\approx 0.5\,V_{CC}$ | Punto Q centrado ⟹ máxima excursión simétrica |
| $V_{R_C}$ | $\approx 0.4\,V_{CC}$ | Lo que sobra |
| $I_{R_2}$ (corriente del divisor) | $\ge 10\,I_B$ | Para que el divisor sea "rígido" |
| $R_2$ | $\le 0.1\,\beta R_E$ | Es la misma condición, en otra forma |

### 5.4 Polarización con realimentación de colector

$R_B$ se conecta al **colector** en vez de a $V_{CC}$:

```
        V_CC
         │
        [R_C]
         │
    ┌────┼──── V_C
    │    │
   [R_B] │
    │    │
    └────┤ C
       B ┤
         │ E
        GND
```

$$V_{CC} = (I_C+I_B)R_C + I_BR_B + V_{BE} \;\Longrightarrow\;
\boxed{I_B = \frac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_C}}$$

**Estabiliza porque:** si $I_C$ sube, $V_C$ baja, y como $R_B$ se alimenta de
$V_C$, $I_B$ baja. Realimentación negativa otra vez.

Estabilidad **intermedia** entre la fija y el divisor. Ventaja: pocos componentes.
Desventaja: la realimentación también reduce la ganancia AC (a menos que
partas $R_B$ en dos y desacoples el punto medio con un capacitor).

### 5.5 Comparativa de las cuatro polarizaciones

| Topología | Componentes | Estabilidad ante $\beta$ | Ganancia AC | Uso |
|---|---|---|---|---|
| Fija | $R_B$, $R_C$ | **Pésima** | Alta | Conmutación |
| Emisor | $R_B$, $R_C$, $R_E$ | Buena | Alta (con bypass) | Ocasional |
| **Divisor de voltaje** | $R_1$, $R_2$, $R_C$, $R_E$ | **Excelente** | Alta (con bypass) | **La estándar** |
| Realimentación de colector | $R_B$, $R_C$ | Media | Reducida | Compacta |

---

## 6. Recta de carga DC y punto Q

Exactamente el mismo concepto que con el diodo ([02 §7](02-u1-semiconductores-y-diodos.md)),
pero sobre la característica de salida.

**Ecuación de la malla de salida:**
$$V_{CC} = I_C R_C + V_{CE} + I_E R_E \approx I_C(R_C+R_E) + V_{CE}$$

$$\boxed{I_C = \frac{V_{CC}-V_{CE}}{R_C+R_E}}$$

**Dos puntos para trazarla:**

| Condición | Punto |
|---|---|
| $V_{CE}=0$ (saturación ideal) | $I_{C(sat)} = \dfrac{V_{CC}}{R_C+R_E}$ ← eje vertical |
| $I_C=0$ (corte) | $V_{CE(corte)} = V_{CC}$ ← eje horizontal |

```
   I_C
    │╲
 I_C(sat)  ← saturación
    │  ╲
    │    ╲
    │      ●Q  ← punto Q (I_CQ, V_CEQ)
    │        ╲
    │          ╲
    │            ╲
  0 └──────────────╲──────► V_CE
                  V_CC   ← corte
```

**Dónde poner el punto Q:**

| Posición | Consecuencia |
|---|---|
| Centro ($V_{CE}\approx V_{CC}/2$) | **Máxima excursión simétrica** ⟹ amplificador de propósito general |
| Cerca de saturación | Se recorta el semiciclo **negativo** de $V_{CE}$ (positivo de $I_C$) |
| Cerca de corte | Se recorta el semiciclo **positivo** de $V_{CE}$ |
| Muy abajo (clase B) | Mayor eficiencia, distorsión de cruce |

### Estabilidad térmica y embalamiento

El punto Q se corre con la temperatura por tres causas simultáneas:
1. $V_{BE}$ baja 2 mV/°C ⟹ $I_C$ tiende a subir.
2. $\beta$ sube con $T$ ⟹ $I_C$ sube.
3. $I_{CBO}$ (fuga) se duplica cada 10 °C ⟹ $I_C$ sube.

Si $I_C$ sube, $P_D = V_{CE}I_C$ sube, el transistor se calienta más, $I_C$ sube
más… Ése es el **embalamiento térmico** (*thermal runaway*), y termina en un
transistor destruido. **$R_E$ es la defensa principal**, junto con un disipador
adecuado.

---

## 7. El transistor como interruptor (tema 3.1.5)

Aquí el transistor sólo tiene dos estados: **corte** y **saturación**. Nunca
activa. Es la aplicación más frecuente en Mecatrónica: encender LEDs, relevadores,
motores, electroválvulas desde un microcontrolador.

```
   ENTRADA        ESTADO         V_CE        I_C          Analogía
   V_in = 0 V     CORTE          V_CC        0          Interruptor abierto
   V_in = alto    SATURACIÓN     0.2 V       I_C(sat)   Interruptor cerrado
```

### 7.1 Por qué se usa "saturación forzada"

En saturación **ya no vale** $I_C = \beta I_B$: la corriente la fija el circuito
externo. Como no puedes confiar en $\beta$, se **sobreexcita** la base
deliberadamente:

$$\boxed{I_B = \frac{I_{C(sat)}}{\beta_{forzada}}}\qquad\text{con } \beta_{forzada} = 10\ \text{(típico)}$$

Es decir: inyectas **10 veces más corriente de base de la estrictamente
necesaria**, para garantizar la saturación aunque el transistor tenga la $\beta$
más baja del lote y aunque la carga varíe. Eso baja $V_{CE(sat)}$ a ~0.1–0.2 V y
minimiza la disipación.

### 7.2 Diseño paso a paso: driver de LED

**Datos:** LED rojo ($V_F=2$ V) a 20 mA, alimentado de 5 V, controlado desde un
pin de microcontrolador de 3.3 V. Transistor 2N2222 ($\beta_{min}=50$).

**Paso 1 — Resistencia de colector:**
$$R_C = \frac{V_{CC}-V_F-V_{CE(sat)}}{I_C} = \frac{5-2-0.2}{0.02} = 140\ \Omega \;\to\; \mathbf{150\ \Omega}$$

**Paso 2 — Corriente de base con saturación forzada:**
$$I_B = \frac{20\ \text{mA}}{10} = 2\ \text{mA}$$

**Paso 3 — Resistencia de base:**
$$R_B = \frac{V_{in}-V_{BE}}{I_B} = \frac{3.3-0.7}{0.002} = 1300\ \Omega \;\to\; \mathbf{1.2\ k}\Omega$$

**Paso 4 — Verificación:** ¿el micro puede dar 2 mA? Sí (típico 20 mA por pin).
$P_{transistor} = 0.2\times0.02 = 4$ mW. Nada. ✔

### 7.3 Diseño paso a paso: driver de relevador (el clásico)

**Datos:** relevador de 12 V con bobina de 120 Ω (100 mA), controlado desde un
pin de 5 V.

$$I_C = \frac{12}{120} = 100\ \text{mA} \qquad I_B = \frac{100}{10} = 10\ \text{mA} \qquad R_B = \frac{5-0.7}{0.01} = 430\ \Omega \to \mathbf{390\ \Omega}$$

```
                  +12 V
                    │
              ┌─────┴─────┐
              │  BOBINA   │
              │  RELEVADOR│
              └─────┬─────┘
              ┌─────┴─────┐
   D1 ▲       │           │      D1 = 1N4007
   (cátodo    │           │      EN ANTIPARALELO
    arriba)   │           │
              └─────┬─────┘
                    │ C
   5V ──[390Ω]──────┤ 2N2222
              B     │ E
                   GND
```

> ### ⚠️ El diodo volante (*freewheeling*) NO es opcional
>
> Una bobina es un inductor: $v_L = L\,\frac{di}{dt}$. Cuando el transistor
> **corta**, la corriente intenta caer a cero en microsegundos, y ese $di/dt$
> enorme genera un pico inverso de **cientos de volts** que destruye el
> transistor instantáneamente.
>
> El diodo en antiparalelo con la bobina (cátodo al positivo) le da a esa
> corriente un camino por donde circular hasta extinguirse. **Sin él, el
> transistor dura minutos.** Lo mismo aplica a motores, electroválvulas y
> cualquier carga inductiva.

**Otras protecciones que conviene añadir:**
- Resistencia de 10 kΩ de base a emisor: garantiza el corte si el pin del micro
  queda flotando (por ejemplo, durante el arranque del sistema).
- Si la carga es grande, usa **Darlington** (TIP120), **MOSFET** (ver
  [05 · FET](05-u3-fet.md)) o un **optoacoplador** para aislar
  (ver [06 §4](06-u3-multietapa-diferencial-opto.md)).

### 7.4 Tiempos de conmutación

| Tiempo | Símbolo | Qué es |
|---|---|---|
| Retardo | $t_d$ | Desde la entrada hasta que $I_C$ llega al 10 % |
| Subida | $t_r$ | De 10 % a 90 % de $I_C$ |
| Almacenamiento | $t_s$ | **El más lento**: hay que evacuar la carga acumulada en la base saturada |
| Bajada | $t_f$ | De 90 % a 10 % |

$t_s$ es el que limita la frecuencia de conmutación de un BJT. Por eso, para
PWM rápido, se prefiere el **MOSFET** (que no tiene portadores minoritarios
almacenados) o un BJT con **diodo Schottky anti-saturación**.

---

## 8. El transistor como amplificador (tema 3.1.4)

### 8.1 La idea

Con el punto Q en la región activa, se **inyecta una señal pequeña** en la base
a través de un capacitor de acoplamiento. Esa señal hace variar $I_B$, lo cual
hace variar $I_C$ **$\beta$ veces más**, y esa variación de $I_C$ produce una
variación de voltaje $\beta$ veces amplificada en $R_C$.

```
   v_be pequeño ──► i_b pequeño ──► i_c = β·i_b ──► v_ce = −i_c·R_C  GRANDE
```

### 8.2 El parámetro clave: $r_e$

La unión base-emisor es un diodo. Su resistencia dinámica en el punto Q, según
la linealización de [01 §11](01-prerrequisitos.md):

$$\boxed{r_e = \frac{26\ \text{mV}}{I_E}} \qquad (I_E \text{ en mA} \Rightarrow r_e \text{ en } \Omega)$$

> **Ésta es la fórmula que conecta el DC con el AC.** Sin punto Q no hay $r_e$;
> sin $r_e$ no hay ganancia.

Valores típicos: $I_E = 1$ mA ⟹ $r_e = 26\ \Omega$. $I_E = 10$ mA ⟹ $r_e = 2.6\ \Omega$.

### 8.3 El modelo de pequeña señal

**Modelo $r_e$ (el que usa Boylestad y el que más se usa en el curso):**

```
     B ●─────┬───────────────● C
             │               │
          [β·r_e]        ( ↓ β·i_b )   ← fuente de corriente
             │  ↓i_b          │           controlada por corriente
     E ●─────┴───────────────● E
```

- Entre base y emisor: una resistencia $\beta r_e$ (también llamada $h_{ie}$).
- Entre colector y emisor: una **fuente de corriente** de valor $\beta i_b$.
- Opcionalmente, $r_o = V_A/I_C$ en paralelo con la fuente (suele despreciarse
  si $r_o \ge 10R_C$).

**Modelo de parámetros híbridos ($h$)** — es el mismo modelo con otros nombres
(y aquí es donde aparece el **álgebra lineal**: es una matriz de dos puertos):

$$\begin{bmatrix}v_{be}\\ i_c\end{bmatrix} =
\begin{bmatrix}h_{ie} & h_{re}\\ h_{fe} & h_{oe}\end{bmatrix}
\begin{bmatrix}i_b\\ v_{ce}\end{bmatrix}$$

| Parámetro $h$ | Equivalente | Valor típico |
|---|---|---|
| $h_{ie}$ | $\beta r_e$ | 1–5 kΩ |
| $h_{fe}$ | $\beta_{AC}$ | 50–300 |
| $h_{oe}$ | $1/r_o$ | 10–50 µS |
| $h_{re}$ | Realimentación interna | $\approx10^{-4}$ ⟹ **se desprecia** |

**Modelo $\pi$ híbrido** (el de Sedra & Smith, y el que usa SPICE): igual pero la
fuente se controla por voltaje, $i_c = g_m v_{be}$, con

$$g_m = \frac{I_C}{V_T} = \frac{I_C\text{[mA]}}{26\ \text{mV}} \qquad\qquad r_\pi = \frac{\beta}{g_m} = \beta r_e$$

Los tres modelos son equivalentes. Usa el que use tu profesor.

### 8.4 Procedimiento universal de análisis AC

> 1. **Análisis DC:** encuentra $I_E$ (capacitores abiertos, señal apagada).
> 2. **Calcula $r_e = 26\,\text{mV}/I_E$.**
> 3. **Dibuja el equivalente AC:** capacitores en **corto**, $V_{CC}$ a
>    **tierra**.
> 4. **Sustituye el transistor por su modelo.**
> 5. **Aplica Kirchhoff** como en cualquier circuito lineal.

---

## 9. Amplificador emisor común (EC)

```
                   V_CC
                    │
          ┌─────────┼─────────┐
         [R1]      [R_C]      │
          │         │         │
   C1     ├─────────┼── C2 ───┴──[R_L]── v_out
 v_in ─||─┤       C │
          │  B ─────┤
         [R2]       │ E
          │         ├──────┐
          │        [R_E]  ===C_E  ← capacitor de derivación (bypass)
          │         │      │
         GND       GND    GND
```

### 9.1 Equivalente AC

Con $C_E$ presente, el emisor queda **a tierra en AC** (el capacitor
cortocircuita $R_E$). $V_{CC}$ va a tierra, así que $R_C$ queda en paralelo con
$R_L$.

$$R_C' = R_C\parallel R_L$$

### 9.2 Fórmulas (con $R_E$ desacoplado por $C_E$)

$$\boxed{A_v = -\frac{R_C\parallel R_L}{r_e}}$$

$$Z_i = R_1\parallel R_2\parallel \beta r_e \qquad\qquad Z_o \approx R_C$$

$$A_i = -A_v\frac{Z_i}{R_C\parallel R_L}$$

**El signo negativo = 180° de desfase.** Cuando la señal de entrada sube, $I_C$
sube, la caída en $R_C$ crece y $V_C$ **baja**.

### 9.3 Sin desacoplar ($C_E$ ausente): degeneración de emisor

$$\boxed{A_v = -\frac{R_C\parallel R_L}{r_e + R_E}} \qquad\qquad Z_i = R_1\parallel R_2\parallel \beta(r_e+R_E)$$

**Se pierde muchísima ganancia** ($R_E$ suele ser 40 veces $r_e$), pero se ganan
tres cosas valiosísimas:
- La ganancia **ya no depende de $r_e$** (que varía con la temperatura y con el
  punto Q): $A_v \approx -R_C'/R_E$, fijada sólo por resistencias.
- **Menos distorsión.**
- **Mayor $Z_i$** y mayor ancho de banda.

**Solución de compromiso (la que usan los diseños reales):** partir $R_E$ en dos,
$R_{E1}$ pequeña sin desacoplar y $R_{E2}$ con capacitor:

$$A_v = -\frac{R_C\parallel R_L}{r_e + R_{E1}}$$

Con $R_{E1} = 100\ \Omega$ tienes buena estabilidad de DC (por la $R_E$ total)
y ganancia razonable.

### 9.4 Ejemplo numérico completo (resuélvelo tú y compara)

**Datos:** $V_{CC}=12$ V, $R_1=68$ kΩ, $R_2=12$ kΩ, $R_C=2.2$ kΩ, $R_E=1$ kΩ
(desacoplada), $R_L=10$ kΩ, $\beta=120$.

**DC:**
$$V_{TH}=1.80\ \text{V},\quad R_{TH}=10.2\ \text{k}\Omega$$
$$I_B = \frac{1.80-0.7}{10200+121(1000)} = 8.38\ \mu\text{A}$$
$$I_C = 1.006\ \text{mA},\quad I_E = 1.014\ \text{mA}$$
$$V_E = 1.014\ \text{V},\quad V_C = 9.787\ \text{V},\quad \mathbf{V_{CE} = 8.77\ V}\ ✔\text{ activa}$$

**Pequeña señal:**
$$r_e = \frac{26\ \text{mV}}{1.014\ \text{mA}} = \mathbf{25.6\ \Omega}$$
$$R_C\parallel R_L = \frac{2.2\times10}{12.2} = 1.803\ \text{k}\Omega$$
$$\mathbf{A_v = -\frac{1803}{25.6} = -70.4} \qquad (37\ \text{dB})$$
$$\beta r_e = 120(25.6) = 3.08\ \text{k}\Omega$$
$$Z_i = 10.2\ \text{k}\parallel 3.08\ \text{k} = \mathbf{2.36\ k\Omega} \qquad Z_o \approx \mathbf{2.2\ k\Omega}$$

**Verificación de "pequeña señal":** para no distorsionar, $v_{be} \le 10$ mV
pico ⟹ la salida máxima sin distorsión es $70.4\times10\ \text{mV} = 704$ mV pico.

**Comparación:** sin $C_E$ la ganancia caería a
$-1803/(25.6+1000) = \mathbf{-1.76}$. **El capacitor de derivación multiplica la
ganancia por 40.**

---

## 10. Seguidor emisor (colector común, CC)

```
                V_CC
                 │
        ┌────────┤
       [R1]      │ C
        │      B │
  v_in ─||───────┤
        │        │ E
       [R2]      ├───┬── C2 ──[R_L]── v_out
        │       [R_E]│
        │        │   │
       GND      GND
```

La salida se toma del **emisor**, y la resistencia de colector no existe.

### Fórmulas

Con $R_E' = R_E\parallel R_L$:

$$\boxed{A_v = \frac{R_E'}{r_e+R_E'} \approx 1} \qquad (\text{sin inversión})$$

$$Z_b = \beta(r_e+R_E') \qquad Z_i = R_1\parallel R_2\parallel Z_b$$

$$\boxed{Z_o = R_E \parallel \left(r_e + \frac{R_S\parallel R_1\parallel R_2}{\beta}\right)}$$

### Por qué es utilísimo aunque no amplifique voltaje

Sí amplifica **corriente** ($A_i \approx \beta+1$) y por tanto **potencia**. Y su
verdadero valor es la **transformación de impedancias**:

- Mira hacia adentro desde la base: ve $\beta$ veces la resistencia del emisor.
- Mira hacia atrás desde el emisor: ve la resistencia de la fuente **dividida
  entre $\beta$**.

Es un **adaptador de impedancias (buffer)**.

### Ejemplo numérico

$V_{CC}=12$ V, $R_1=R_2=47$ kΩ, $R_E=3.3$ kΩ, $R_L=1$ kΩ, $\beta=120$,
$R_S = 600\ \Omega$.

$$V_{TH}=6\ \text{V},\ R_{TH}=23.5\ \text{k}\Omega \Rightarrow I_E = 1.517\ \text{mA},\ V_E = 5.0\ \text{V},\ V_{CE}=7.0\ \text{V}$$
$$r_e = 26/1.517 = 17.1\ \Omega \qquad R_E' = 3.3\text{k}\parallel1\text{k} = 767\ \Omega$$
$$A_v = \frac{767}{17.1+767} = \mathbf{0.978}$$
$$Z_b = 120(784) = 94.1\ \text{k}\Omega \Rightarrow Z_i = 23.5\text{k}\parallel94.1\text{k} = \mathbf{18.8\ k\Omega}$$
$$Z_o = 3.3\text{k}\parallel\left(17.1+\frac{585}{120}\right) = \mathbf{21.9\ \Omega}$$

**Lee esos números:** entrada de 18.8 kΩ, salida de 21.9 Ω. Convirtió una fuente
de alta impedancia en una de baja impedancia **sin perder voltaje**. Eso es
exactamente lo que hace el seguidor de voltaje con AO de la Unidad 4.

**Usos:** etapa de entrada de alta impedancia, etapa de salida para manejar
cargas de baja impedancia (bocinas, cables largos), aislamiento entre etapas,
reguladores de voltaje serie.

---

## 11. Base común (BC)

La señal entra por el **emisor** y sale por el **colector**; la base va a tierra
en AC.

$$\boxed{A_v = +\frac{R_C\parallel R_L}{r_e}} \qquad (\text{sin inversión})$$

$$Z_i = R_E\parallel r_e \approx r_e \qquad (\text{muy baja}) \qquad Z_o \approx R_C$$

$$A_i = -\alpha \approx -1$$

**Ejemplo:** $I_E = 2$ mA ⟹ $r_e = 13\ \Omega$; $R_C=3.3$ kΩ, $R_L=10$ kΩ ⟹
$R_C' = 2.48$ kΩ.
$$A_v = +\frac{2481}{13} = \mathbf{+191} \qquad Z_i = \mathbf{13\ \Omega}$$

**¿Para qué sirve una impedancia de entrada de 13 Ω?** Para **RF**: los cables
coaxiales y las antenas tienen impedancias de 50 o 75 Ω, y el BC acopla
naturalmente. Y sobre todo, **no sufre efecto Miller**, así que es la
configuración con mejor respuesta en alta frecuencia. Por eso se usa en el
**cascode** (ver [06 §2](06-u3-multietapa-diferencial-opto.md)).

---

## 12. Recta de carga AC y excursión máxima

**Aquí hay una sutileza que casi todos pasan por alto.** En DC la carga es
$R_C+R_E$; en AC es $R_C\parallel R_L$ (y $R_E$ desaparece si está desacoplada).
Como son distintas, **hay dos rectas de carga**, y se cruzan en el punto Q.

$$\text{Pendiente DC} = -\frac{1}{R_C+R_E} \qquad\qquad \text{Pendiente AC} = -\frac{1}{R_C\parallel R_L}$$

Como $R_C\parallel R_L < R_C+R_E$, **la recta de carga AC es más empinada**.

```
   I_C
    │╲
    │ ╲╲  ← recta AC (más empinada)
    │  ╲ ╲
    │   ╲  ╲
    │    ●Q ╲       ← se cruzan en Q
    │   ╱ ╲   ╲
    │      ╲    ╲
    │  recta DC   ╲
  0 └───────────────╲──► V_CE
                   V_CC
```

**Extremos de la recta AC:**
$$i_{C(max)} = I_{CQ} + \frac{V_{CEQ}}{R_C\parallel R_L} \qquad\qquad
v_{CE(max)} = V_{CEQ} + I_{CQ}(R_C\parallel R_L)$$

**Excursión máxima de salida sin recorte** (esto sí cae en el examen):

$$\boxed{V_{o(pico,max)} = \min\left[\,V_{CEQ},\ \; I_{CQ}\,(R_C\parallel R_L)\,\right]}$$

> **Ejemplo (el amplificador del §9.4):** $V_{CEQ}=8.77$ V,
> $I_{CQ}=1.006$ mA, $R_C\parallel R_L = 1.803$ kΩ.
> $$I_{CQ}R_C' = 1.006\ \text{mA}\times1.803\ \text{k}\Omega = 1.81\ \text{V}$$
> $$V_{o(pico,max)} = \min(8.77,\ 1.81) = \mathbf{1.81\ V\ pico}$$
>
> **Interpretación:** el punto Q **no** está optimizado para excursión. Está
> demasiado cerca del corte en el eje de corriente. Si necesitaras más
> excursión, tendrías que subir $I_{CQ}$ (bajando $R_1$ o $R_2$) o subir $R_C$.
> **Un punto Q "centrado" en la recta DC no garantiza estar centrado en la AC.**

**Para máxima excursión simétrica:** el punto Q óptimo cumple
$V_{CEQ} = I_{CQ}(R_C\parallel R_L)$.

---

## 13. Respuesta en frecuencia [Extra]

Un amplificador no amplifica igual a todas las frecuencias.

```
  |A_v| dB
    │      ┌──────────────────┐
    │     ╱  banda media       ╲
    │    ╱   (ganancia plana)   ╲
 −3dB ──●─────────────────────────●──
    │  ╱                           ╲
    └─┴──────────────────────────────┴──── log f
      f_L          BW              f_H
```

### Frecuencia de corte inferior $f_L$

La fijan los **capacitores de acoplamiento y de derivación**. Cada uno aporta una
frecuencia de corte; la mayor de las tres domina:

$$f_{L(C1)} = \frac{1}{2\pi(R_S+Z_i)C_1} \qquad
f_{L(C2)} = \frac{1}{2\pi(R_C+R_L)C_2} \qquad
f_{L(C_E)} = \frac{1}{2\pi R_e'C_E}$$

donde $R_e' = R_E\parallel\left(r_e + \frac{R_S\parallel R_1\parallel R_2}{\beta}\right)$.

> **$C_E$ casi siempre es el que manda**, porque $R_e'$ es pequeñísima (decenas
> de ohms). Por eso $C_E$ debe ser grande (100 µF típico).

### Frecuencia de corte superior $f_H$ y el efecto Miller

Las capacitancias parásitas del transistor ($C_{be}$, $C_{bc}$, de pocos pF)
cortocircuitan la señal a alta frecuencia.

**Efecto Miller:** una capacitancia $C_{bc}$ conectada entre entrada y salida de
una etapa **inversora** de ganancia $|A_v|$ se ve, desde la entrada, multiplicada:

$$\boxed{C_{Mi} = C_{bc}\,(1+|A_v|)}$$

> **Ejemplo.** $C_{bc}=4$ pF, $A_v=-70$:
> $$C_{Mi} = 4(1+70) = \mathbf{284\ pF}$$
> ¡71 veces más grande! Con $R_{th}$ de entrada $= 600\ \Omega\parallel2.36$ kΩ
> $= 479\ \Omega$ y sumando $C_{be}\approx15$ pF:
> $$f_H = \frac{1}{2\pi(479)(299\ \text{pF})} \approx \mathbf{1.1\ MHz}$$

**Ésta es la razón de que el emisor común sea malo en alta frecuencia**, y de que
existan el base común y el cascode, que no tienen ganancia de voltaje en la etapa
de entrada y por tanto no sufren Miller.

### Producto ganancia-ancho de banda

$$GBW = |A_v| \times BW \approx \text{constante} = f_T$$

$f_T$ (frecuencia de transición) es la frecuencia a la que $\beta$ cae a 1, y
viene en el datasheet (2N2222: $f_T = 300$ MHz). **Más ganancia ⟹ menos ancho de
banda.** Esta idea reaparece idéntica en el amplificador operacional.

---

## 14. Hojas de datos y pruebas (tema 3.1.6)

### 14.1 Cómo leer un datasheet de BJT (tema 3.1.6.1)

**Transistores que debes conocer:**

| Modelo | Tipo | $V_{CEO}$ | $I_C$ máx | $P_D$ | $h_{FE}$ | $f_T$ | Uso |
|---|---|---|---|---|---|---|---|
| **2N2222A** | NPN | 40 V | 800 mA | 0.5 W (TO-92) | 35–300 | 300 MHz | Propósito general |
| **2N3904** | NPN | 40 V | 200 mA | 0.625 W | 100–300 | 300 MHz | Señal pequeña |
| **2N3906** | PNP | −40 V | −200 mA | 0.625 W | 100–300 | 250 MHz | Complemento del 3904 |
| BC547 | NPN | 45 V | 100 mA | 0.5 W | 110–800 | 300 MHz | Señal, bajo ruido |
| **TIP41C** | NPN | 100 V | 6 A | 65 W (TO-220) | 15–75 | 3 MHz | Potencia |
| TIP42C | PNP | −100 V | −6 A | 65 W | 15–75 | 3 MHz | Complemento |
| **TIP120** | NPN Darlington | 60 V | 5 A | 65 W | **1000 mín** | — | Cargas grandes |

**Bloques del datasheet:**

**(a) Maximum Ratings** — *no rebasar nunca*:

| Símbolo | Significado |
|---|---|
| $V_{CEO}$ | Voltaje colector-emisor con base abierta ← **el límite práctico** |
| $V_{CBO}$ | Colector-base con emisor abierto (mayor que $V_{CEO}$) |
| $V_{EBO}$ | **Emisor-base inverso: sólo ~5–6 V.** Se viola con facilidad y degrada el $\beta$ permanentemente |
| $I_C$ | Corriente de colector continua |
| $P_D$ | Disipación (con su *derating* en mW/°C) |
| $T_J$ | Temperatura de unión |

**(b) Electrical Characteristics:**

| Símbolo | Significado |
|---|---|
| $h_{FE}$ | Ganancia DC, **especificada a varias corrientes** — mira la tabla completa, no un solo número |
| $V_{CE(sat)}$ | Voltaje de saturación (típico 0.2–0.4 V) a $I_C$ e $I_B$ dados |
| $V_{BE(sat)}$ | ~0.9–1.2 V en saturación fuerte (¡no 0.7!) |
| $I_{CBO}$ / $I_{CEO}$ | Corrientes de fuga |
| $C_{ob}$ ($C_{bc}$) | Capacitancia de salida → efecto Miller |
| $f_T$ | Producto ganancia-ancho de banda |

> **Advertencia sobre $V_{CE(sat)}$:** se especifica para una relación
> $I_C/I_B$ concreta (típicamente 10). Si excitas menos la base, $V_{CE(sat)}$
> sube y el transistor se calienta más.

**(c) Encapsulados y pinout — verifícalo SIEMPRE:**

```
   TO-92 (2N2222A, vista frontal      TO-92 (BC547, vista frontal
   con la cara plana hacia ti)         con la cara plana hacia ti)
        ┌─────┐                             ┌─────┐
        │  ▔  │                             │  ▔  │
        └┬─┬─┬┘                             └┬─┬─┬┘
         E B C                                C B E
   ⚠️ ¡El 2N2222 y el BC547 tienen el pinout INVERTIDO!
```

**Ésta es la causa número uno de "mi circuito no funciona".** Los TO-92 no tienen
un pinout estándar: cada familia es distinta. **Consulta el datasheet cada vez.**

### 14.2 Pruebas con el multímetro (tema 3.1.6.2)

**Un BJT se comporta como dos diodos espalda con espalda:**

```
   NPN:  B ──►|── E    y    B ──►|── C     (ánodo común en la base)
   PNP:  E ──►|── B    y    C ──►|── B     (cátodo común en la base)
```

**Procedimiento en modo "prueba de diodo":**

| Punta roja | Punta negra | NPN sano | PNP sano |
|---|---|---|---|
| B | E | 0.6–0.8 V | `OL` |
| B | C | 0.6–0.8 V | `OL` |
| E | B | `OL` | 0.6–0.8 V |
| C | B | `OL` | 0.6–0.8 V |
| C | E | `OL` | `OL` |
| E | C | `OL` | `OL` |

**Cómo identificar las terminales de un transistor desconocido:**
1. Busca la terminal que da lectura con las otras dos en el mismo sentido: **ésa
   es la base**.
2. Si con la punta **roja** en la base obtienes las lecturas ⟹ **NPN**;
   si con la **negra** ⟹ **PNP**.
3. Para distinguir C de E: la lectura B-E es típicamente **20–50 mV mayor** que
   la B-C. Más confiable: usa el modo **hFE** del multímetro; si mide un valor
   alto y razonable, están bien puestas.

**Diagnóstico de fallas:**

| Síntoma | Diagnóstico |
|---|---|
| Lectura ~0 V en algún par | Unión en corto |
| `OL` en todos los pares | Transistor abierto |
| C-E conduce en ambos sentidos | Perforado |

### 14.3 Trazado de curvas por tabulación (práctica oficial)

*"Obtener las curvas características del BJT por medio de tabulación"*:

```
       V_BB (variable)          V_CC (variable)
          │                        │
         [R_B 100k]               [R_C 100Ω]
          │                        │
          └──── B ───┤C ───────────┘
                     │E
                    GND
```
1. Fija $V_{BB}$ para obtener $I_B = 10$ µA (mide $I_B$ o calcúlala de la caída
   en $R_B$).
2. Barre $V_{CC}$ de 0 a 15 V en pasos, midiendo $V_{CE}$ e $I_C$ en cada punto.
3. Tabula y grafica $I_C$ vs $V_{CE}$: obtienes **una curva**.
4. Repite con $I_B$ = 20, 30, 40, 50 µA ⟹ obtienes **la familia**.
5. Sobre esa familia dibuja tu recta de carga y ubica el punto Q. Calcula
   $\beta = I_C/I_B$ en la zona plana y compáralo con el datasheet.

Es tedioso pero es la práctica que más te hace entender las regiones.

---

## 15. Resumen de la Unidad 3a

### Las 12 fórmulas que debes tener en la cabeza

$$I_E = I_C+I_B \qquad \beta=\frac{I_C}{I_B} \qquad \alpha=\frac{I_C}{I_E}=\frac{\beta}{\beta+1}$$

$$\text{Fija: } I_B=\frac{V_{CC}-V_{BE}}{R_B} \qquad
\text{Divisor: } I_B = \frac{V_{TH}-V_{BE}}{R_{TH}+(\beta+1)R_E}$$

$$V_{TH}=V_{CC}\frac{R_2}{R_1+R_2},\quad R_{TH}=R_1\parallel R_2 \qquad
V_{CE}=V_{CC}-I_CR_C-I_ER_E$$

$$\boxed{r_e = \frac{26\ \text{mV}}{I_E}}$$

$$\text{EC: } A_v=-\frac{R_C\parallel R_L}{r_e},\quad Z_i=R_1\parallel R_2\parallel\beta r_e,\quad Z_o\approx R_C$$

$$\text{EC sin bypass: } A_v = -\frac{R_C\parallel R_L}{r_e+R_E}$$

$$\text{CC: } A_v\approx1,\quad Z_i=R_1\parallel R_2\parallel\beta(r_e+R_E'),\quad Z_o=R_E\parallel\left(r_e+\frac{R_S'}{\beta}\right)$$

$$\text{BC: } A_v=+\frac{R_C\parallel R_L}{r_e},\quad Z_i\approx r_e$$

$$\text{Interruptor: } I_B = \frac{I_{C(sat)}}{10},\quad I_{C(sat)}=\frac{V_{CC}-V_{CE(sat)}}{R_C}$$

$$V_{o(pico,max)}=\min\left[V_{CEQ},\ I_{CQ}(R_C\parallel R_L)\right] \qquad C_{Mi}=C_{bc}(1+|A_v|)$$

### Autoevaluación

1. ¿Por qué la base debe ser delgada y poco dopada?
2. Un transistor tiene $\alpha = 0.992$. ¿Cuánto vale $\beta$?
3. $V_{CC}=15$ V, $R_B=330$ kΩ, $R_C=3.3$ kΩ, polarización fija, $\beta=150$.
   Halla $I_B$, $I_C$, $V_{CE}$ y di en qué región está.
4. Con los mismos datos pero $\beta=300$: ¿qué pasa?
5. Divisor de voltaje: $V_{CC}=20$ V, $R_1=39$ kΩ, $R_2=8.2$ kΩ, $R_C=3.9$ kΩ,
   $R_E=1.5$ kΩ, $\beta=180$. Halla el punto Q por el método exacto y por el
   aproximado, y verifica la regla $\beta R_E \ge 10R_2$.
6. Para el circuito anterior con $C_E$ y $R_L=15$ kΩ: calcula $r_e$, $A_v$,
   $Z_i$ y $Z_o$.
7. ¿Qué pasa con $A_v$ si quitas $C_E$? ¿Por qué a veces conviene quitarlo?
8. Diseña un driver para un motor de 12 V / 300 mA desde un pin de 5 V con un
   TIP41C ($\beta_{min}=30$ a 300 mA). Incluye protección.
9. ¿Por qué el efecto Miller no afecta a la configuración base común?
10. Un amplificador EC tiene $V_{CEQ}=6$ V, $I_{CQ}=2$ mA, $R_C\parallel R_L =
    1.5$ kΩ. ¿Cuál es la máxima excursión de salida sin recorte, y qué se
    recorta primero?

<details><summary><b>Respuestas</b></summary>

1. Delgada, para que los portadores inyectados por el emisor la crucen por
   difusión antes de recombinarse; poco dopada, para que haya pocos huecos con
   quien recombinarse. Ambas cosas maximizan $\alpha$ (y por tanto $\beta$).
2. $\beta = 0.992/(1-0.992) = 0.992/0.008 = \mathbf{124}$.
3. $I_B = (15-0.7)/330\text{k} = 43.3\ \mu$A; $I_C = 6.50$ mA;
   $V_{CE} = 15 - 6.50(3.3) = \mathbf{-6.45}$ V ⟹ **imposible**, así que está
   **saturado**: $V_{CE}=0.2$ V, $I_C = (15-0.2)/3.3\text{k} = 4.48$ mA.
4. Sigue saturado, y más profundamente. La polarización fija ni siquiera
   funcionaba con $\beta=150$: mal diseño.
5. **Exacto:** $V_{TH}=20(8.2/47.2)=3.475$ V, $R_{TH}=6.775$ kΩ.
   $I_B = (3.475-0.7)/(6775+181\cdot1500) = 2.775/278275 = 9.97\ \mu$A;
   $I_C = 1.795$ mA; $I_E=1.805$ mA; $V_E=2.707$ V; $V_C = 20-7.00=13.00$ V;
   $V_{CE}=\mathbf{10.29}$ V ✔ activa.
   **Aproximado:** $V_E = 3.475-0.7=2.775$ V, $I_E = 1.850$ mA (error 2.5 %).
   **Regla:** $\beta R_E = 270$ kΩ ≥ $10R_2 = 82$ kΩ ✔ — por eso el aproximado
   funciona bien.
6. $r_e = 26/1.805 = 14.4\ \Omega$; $R_C\parallel R_L = 3.9\parallel15 = 3.10$ kΩ;
   $A_v = -3100/14.4 = \mathbf{-215}$; $\beta r_e = 180(14.4)=2.59$ kΩ;
   $Z_i = 6.775\text{k}\parallel2.59\text{k} = \mathbf{1.87\ k\Omega}$;
   $Z_o \approx \mathbf{3.9\ k\Omega}$.
7. $A_v = -3100/(14.4+1500) = \mathbf{-2.05}$: cae 105 veces. Conviene quitarlo
   cuando quieres ganancia predecible (fijada por resistencias, no por $r_e$),
   menos distorsión, mayor $Z_i$ y más ancho de banda.
8. $I_C = 300$ mA; $I_B = 300/10 = 30$ mA (o mínimo $300/30 = 10$ mA; usa 30 mA
   por seguridad). $R_B = (5-0.7)/0.03 = 143\ \Omega \to \mathbf{130\ \Omega}$.
   ⚠️ **30 mA excede lo que da un pin de micro**: hay que manejar la base con
   otro transistor pequeño, usar un **Darlington TIP120** ($\beta\ge1000$ ⟹
   $I_B = 0.3$ mA) o un MOSFET. Protección: **1N4007 en antiparalelo con el
   motor**, capacitor de 100 nF en las terminales del motor, resistencia de
   10 kΩ de base a emisor, y disipador si $V_{CE(sat)}I_C$ lo amerita.
9. Porque en base común la señal entra por el emisor y $C_{bc}$ queda entre el
   colector (salida) y la base, **que está a tierra en AC**. No hay una
   capacitancia puenteando entrada y salida, así que no se multiplica.
10. $I_{CQ}R_C' = 2\ \text{mA}\times1.5\ \text{k}\Omega = 3$ V;
    $V_{CEQ}=6$ V. $V_{o(max)} = \min(6,3) = \mathbf{3\ V}$ pico. Se recorta
    primero por **saturación** (el límite lo impone la corriente: $I_C$ no puede
    crecer más de 2 mA por encima del punto Q antes de que $V_{CE}$ llegue a
    cero).
</details>

---

**Anterior:** [← 03 · Unidad 2](03-u2-fuentes-lineales.md) ·
**Siguiente:** [05 · Unidad 3b — Transistor de efecto de campo (FET) →](05-u3-fet.md)
