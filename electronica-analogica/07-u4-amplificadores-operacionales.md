# 07 · Unidad 4 — Amplificadores operacionales

**Competencias oficiales:** *Polarizar los amplificadores para su correcto
funcionamiento. Seleccionar el amplificador operacional considerando sus
características nominales. Utilizar los amplificadores operacionales en
aplicaciones básicas.*

> **Ésta es la unidad que más vas a usar el resto de tu carrera.** Instrumentación,
> Control, Sistemas embebidos, Robótica: todas se apoyan en poder acondicionar
> una señal con un AO. Si tuvieras que dominar sólo una unidad del semestre,
> sería ésta.

**Contenido**
1. [El AO ideal](#1-el-amplificador-operacional-ideal-tema-41)
2. [Esquema interno](#2-esquema-interno-tema-42)
3. [Realimentación negativa y tierra virtual](#3-realimentación-negativa-y-tierra-virtual-tema-434)
4. [Parámetros reales](#4-parámetros-y-características-eléctricas-tema-43)
5. [Circuitos básicos](#5-circuitos-básicos-tema-44)
6. [Comparadores y Schmitt trigger](#6-comparador-y-schmitt-trigger-tema-443)
7. [Integrador y derivador](#7-integrador-y-derivador-tema-446)
8. [Circuitos convertidores](#8-circuitos-convertidores-tema-45)
9. [Amplificador de instrumentación](#9-amplificador-de-instrumentación-extra-pero-imprescindible)
10. [Filtros activos](#10-filtros-activos-extra)
11. [Osciladores y generadores](#11-osciladores-y-generadores-de-señal-extra)
12. [Aplicaciones y el convertidor A/D](#12-conversión-ad-práctica-oficial)
13. [Práctica: qué AO elegir](#13-cómo-elegir-un-ao-en-la-vida-real)
14. [Resumen y autoevaluación](#14-resumen-de-la-unidad-4)

---

## 1. El amplificador operacional ideal (tema 4.1)

### 1.1 Qué es

Un AO es un **amplificador diferencial de ganancia enorme, acoplado en DC**, con
dos entradas y una salida:

```
              V+  (alimentación positiva)
              │
   v−  ──────┐│
             │▔╲
             │  ╲──── v_out       v_out = A_OL (v⁺ − v⁻)
             │  ╱
   v+  ──────┘_╱
              │
              V−  (alimentación negativa)
```

| Terminal | Nombre | Símbolo |
|---|---|---|
| Entrada **inversora** | Invierte la señal | **−** |
| Entrada **no inversora** | No la invierte | **+** |
| Salida | | $v_o$ |
| $V_{CC}$ / $V_{EE}$ | Alimentación (dual ±15 V, o simple) | Casi nunca se dibujan |

> **El nombre viene de su origen histórico:** se llamó "operacional" porque se
> usaba en las **computadoras analógicas** de los años 40–60 para realizar
> **operaciones matemáticas** —sumar, restar, integrar, derivar, multiplicar por
> una constante— y resolver ecuaciones diferenciales de sistemas físicos.
> Literalmente es un elemento de cómputo analógico. Cuando llegues al integrador
> del §7 verás que resuelve $\dot{y}=f$ de forma física.

### 1.2 Las cinco características ideales

| Parámetro | Ideal | Consecuencia práctica |
|---|---|---|
| Ganancia en lazo abierto $A_{OL}$ | $\infty$ | La ganancia real la fija la realimentación, no el chip |
| Impedancia de entrada $Z_{in}$ | $\infty$ | **No consume corriente de la señal** |
| Impedancia de salida $Z_{out}$ | 0 | Entrega el voltaje que sea, sin importar la carga |
| Ancho de banda | $\infty$ | Amplifica igual a todas las frecuencias |
| CMRR | $\infty$ | Rechaza perfectamente el ruido común |
| Offset, deriva, ruido | 0 | Con entradas iguales, salida exactamente 0 |

### 1.3 Las DOS REGLAS DE ORO

Con realimentación negativa, todo el análisis se reduce a estas dos reglas:

> ## Regla 1 — **No entra corriente por las entradas**
> $$i_+ = i_- = 0$$
> (porque $Z_{in}=\infty$)
>
> ## Regla 2 — **El AO hace lo necesario para que sus dos entradas queden al mismo voltaje**
> $$v_+ = v_-$$
> (porque $A_{OL}=\infty$: para tener una salida finita, la diferencia de entrada
> debe ser cero)

**Con estas dos reglas y la ley de Ohm resuelves TODOS los circuitos lineales de
esta unidad.** No necesitas nada más.

> ⚠️ **La Regla 2 SÓLO vale con realimentación negativa** (una conexión de la
> salida a la entrada **inversora**). En un comparador (sin realimentación) o con
> realimentación positiva, **no aplica**, y ahí la salida se va a saturación. Es
> el error conceptual más frecuente de la unidad.

---

## 2. Esquema interno (tema 4.2)

**Aquí es donde se cierra el círculo con la Unidad 3.**

```
  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
  │ 1. ETAPA     │  │ 2. ETAPA DE  │  │ 3. DESPLAZA- │  │ 4. ETAPA DE  │
  │ DIFERENCIAL  │─►│ GANANCIA     │─►│ DOR DE NIVEL │─►│ SALIDA       │─► v_o
  │              │  │              │  │              │  │              │
  │ par BJT/FET  │  │ EC con carga │  │ para que la  │  │ push-pull    │
  │ + fuente de  │  │ activa       │  │ salida repose│  │ clase AB     │
  │ corriente en │  │ + capacitor  │  │ en 0 V       │  │ + limitación │
  │ la cola      │  │ de compens.  │  │              │  │ de corriente │
  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘
      A ≈ 100          A ≈ 1000            A ≈ 1            A ≈ 1
      CMRR alto       (es donde vive     (acoplamiento    Z_out ≈ 75 Ω
      Z_in alta        el polo dominante)  directo)        I_out ≈ ±25 mA

                    A_OL total ≈ 100 000  (100 dB)
```

| Etapa | Qué es | Dónde lo viste |
|---|---|---|
| 1 | **Par diferencial** con fuente de corriente en la cola | [06 §3](06-u3-multietapa-diferencial-opto.md) |
| 2 | Emisor común con carga activa (espejo de corriente) | [04 §9](04-u3-bjt.md) |
| 3 | Desplazador de nivel (acoplamiento directo) | [06 §1.3](06-u3-multietapa-diferencial-opto.md) |
| 4 | Seguidor emisor complementario (push-pull clase AB) | [04 §10](04-u3-bjt.md) |

**El capacitor de compensación** (30 pF en el 741) crea deliberadamente un polo a
baja frecuencia (~10 Hz) para que el AO sea **incondicionalmente estable** con
cualquier realimentación. Es el precio de la estabilidad, y es la causa de que el
GBW sea de sólo 1 MHz.

**Encapsulados que usarás:**

```
    LM741 / TL081 (DIP-8)             LM324 / TL084 (DIP-14)
   ┌───────∪───────┐                 Cuatro AO en un chip.
 1 │ OFFSET   NC   │ 8               LM358 (DIP-8) = dos AO.
 2 │ IN−      V+   │ 7
 3 │ IN+      OUT  │ 6               ⚠️ V+ = pin 7, V− = pin 4
 4 │ V−     OFFSET │ 5                  ¡No están donde uno espera!
   └───────────────┘
```

---

## 3. Realimentación negativa y tierra virtual (tema 4.3.4)

### 3.1 Qué es la realimentación negativa

Se toma una parte de la salida y se **resta** de la entrada. El circuito se
autocorrige: si la salida se pasa, la entrada efectiva se reduce y la salida
regresa.

$$A_{CL} = \frac{A_{OL}}{1+A_{OL}\beta_f} \qquad\xrightarrow{A_{OL}\to\infty}\qquad A_{CL} = \frac{1}{\beta_f}$$

donde $\beta_f$ es la **fracción realimentada** (no confundir con la $\beta$ del
transistor).

> **La consecuencia más importante:** si $A_{OL}$ es enorme, la ganancia de lazo
> cerrado **ya no depende de $A_{OL}$** —depende sólo de $\beta_f$, es decir, de
> **dos resistencias**. Y las resistencias son estables, baratas y precisas,
> mientras que $A_{OL}$ varía ±50 % entre chips y con la temperatura.
>
> **Esto es lo que hace útil al AO:** cambias un dispositivo impredecible por
> uno cuyo comportamiento fijas tú con dos resistencias.

**Lo que la realimentación negativa mejora, además de la ganancia:**

| Aspecto | Efecto |
|---|---|
| Estabilidad de la ganancia | Depende sólo de resistencias |
| Distorsión | Se reduce por el factor $(1+A_{OL}\beta_f)$ |
| Ancho de banda | **Se multiplica** por el mismo factor |
| $Z_{in}$ (serie) | Aumenta |
| $Z_{out}$ | Disminuye |

### 3.2 Tierra virtual (tema 4.3.4) — el concepto estrella

Cuando la entrada **no inversora está a tierra** y hay realimentación negativa,
la Regla 2 obliga a que $v_- = v_+ = 0$ V.

```
        R_1        R_f
  v_i ──[▭]──┬────[▭]────┐
             │           │
             │  ╲▔│      │
             └──│−╲     │
                │  ╲────┴──── v_o
                │  ╱
             ┌──│+╱
             │  ╱_│
            GND
             ↑
      ESTE NODO ESTÁ A 0 V
      pero NO está conectado a tierra
```

**Se llama "virtual" porque:**
- Su **voltaje es 0 V**, como el de una tierra real.
- Pero **no hay conexión física** a tierra: no puede absorber corriente hacia
  tierra. Toda la corriente que llega por $R_1$ **tiene que irse por $R_f$**
  (porque la Regla 1 prohíbe que entre al AO).

Ese razonamiento —"toda la corriente de entrada pasa a la realimentación"— es
literalmente el análisis de **todos** los circuitos con entrada inversora.

---

## 4. Parámetros y características eléctricas (tema 4.3)

El AO real no cumple los ideales. Éstos son los desvíos que importan:

### 4.1 Tabla comparativa de AO comunes

| Parámetro | **LM741** | **TL081** (JFET) | **LM358** | **OP07** (precisión) |
|---|---|---|---|---|
| $A_{OL}$ | 200 000 (106 dB) | 200 000 | 100 000 | 400 000 |
| **GBW** | **1 MHz** | 3 MHz | 1 MHz | 0.6 MHz |
| **Slew rate** | **0.5 V/µs** | **13 V/µs** | 0.3 V/µs | 0.3 V/µs |
| $V_{OS}$ (offset) | 2 mV (6 máx) | 3 mV (15 máx) | 2 mV | **25 µV** |
| $I_B$ | 80 nA | **30 pA** | 45 nA | 1.2 nA |
| $Z_{in}$ | 2 MΩ | $10^{12}\ \Omega$ | — | 30 MΩ |
| **CMRR** | 90 dB | 86 dB | 85 dB | 120 dB |
| PSRR | 96 dB | 86 dB | 100 dB | 110 dB |
| Alimentación | ±5 a ±18 V | ±3.5 a ±18 V | **+3 a +32 V (simple)** | ±3 a ±18 V |
| Salida rail-to-rail | No (±13 V con ±15) | No | Llega hasta GND | No |

### 4.2 Los parámetros del temario, uno por uno

#### (a) CMRR — Razón de rechazo en modo común (tema 4.3.1)

$$CMRR = 20\log_{10}\left|\frac{A_d}{A_{cm}}\right| \qquad [\text{dB}]$$

Mide qué tanto rechaza una señal **igual en ambas entradas**. Viene directamente
del par diferencial de la [Unidad 3c §3](06-u3-multietapa-diferencial-opto.md).

**Por qué te importa:** si mides un sensor con cables largos, ambos conductores
captan la misma interferencia de 60 Hz. Un CMRR de 90 dB la atenúa **31 623
veces**. Sin él, tu señal de mV quedaría enterrada en el ruido.

#### (b) Voltaje de offset de entrada $V_{OS}$ (tema 4.3.2)

Es el pequeño voltaje DC que hay que aplicar entre las entradas para que la
salida sea **exactamente** cero. Causa: los dos transistores del par diferencial
nunca son idénticos.

**Efecto en el circuito:** aparece en la salida multiplicado por la ganancia de
ruido:
$$V_{o(error)} = V_{OS}\left(1+\frac{R_f}{R_1}\right)$$

> **Ejemplo.** Amplificador no inversor de ganancia 100 con un 741
> ($V_{OS}=6$ mV máx): la salida tiene **0.6 V de error DC** aunque la entrada
> sea cero. Si estás midiendo un sensor de 0–1 V, eso es un 60 % de error.
> **Solución:** ajuste de offset (pines 1 y 5 del 741 con un potenciómetro de
> 10 kΩ a $V-$), o usar un AO de precisión (OP07: 25 µV ⟹ 2.5 mV de error).

**Deriva de offset:** $V_{OS}$ además **cambia con la temperatura**
($\mu$V/°C). En medición de precisión esto es peor que el offset mismo, porque
no se puede calibrar de una vez.

#### (c) Corrientes de polarización (tema 4.3.3)

**$I_B$ (bias current):** las bases (o compuertas) del par diferencial necesitan
algo de corriente. Promedio de las dos: $I_B = (I_{B+}+I_{B-})/2$.

**$I_{OS}$ (offset current):** la **diferencia** entre ellas,
$I_{OS} = |I_{B+}-I_{B-}|$.

**Efecto:** $I_B$ circulando por las resistencias externas produce caídas de
voltaje que se amplifican como si fueran señal.

**Solución clásica:** poner una **resistencia de compensación** en la entrada no
inversora, de valor igual al paralelo de las que ve la inversora:

$$R_{comp} = R_1 \parallel R_f$$

Así ambas entradas ven la misma resistencia y las caídas por $I_B$ se cancelan
(queda sólo el efecto de $I_{OS}$, mucho menor).

> **Cuándo importa mucho:** con resistencias grandes. Con $R_f=1$ MΩ y
> $I_B=80$ nA (741), el error es $80\ \text{nA}\times1\ \text{M}\Omega = 80$ mV.
> **Con un TL081 ($I_B=30$ pA) el mismo error es de 30 µV.** Por eso, para
> resistencias grandes o para leer fotodiodos, **usa AO de entrada JFET o CMOS**.

#### (d) Slew rate (SR) — velocidad de cambio máxima

$$SR = \left.\frac{dv_o}{dt}\right|_{max} \qquad [\text{V/}\mu\text{s}]$$

Es una limitación **de gran señal**: por más ganancia que tenga, la salida no
puede cambiar más rápido que eso (el capacitor de compensación interno tarda en
cargarse).

**Frecuencia máxima sin distorsión por slew rate (*full-power bandwidth*):**

$$\boxed{f_{max} = \frac{SR}{2\pi V_{p}}}$$

> **Ejemplo (crítico).** Un LM741 ($SR=0.5$ V/µs) con salida de 10 V pico:
> $$f_{max} = \frac{0.5\times10^6}{2\pi(10)} = \mathbf{7.96\ kHz}$$
> **¡Sólo 8 kHz!** Arriba de eso la senoidal se convierte en triangular. Con la
> misma señal, un TL081 ($SR=13$ V/µs) llega a **207 kHz**.
>
> Nota que si reduces la amplitud a 1 V pico, el 741 llega a 79.6 kHz: **el
> límite depende de la amplitud**, no sólo de la frecuencia.

#### (e) Producto ganancia-ancho de banda (GBW)

$$\boxed{BW = \frac{GBW}{A_{CL}}}$$

Limitación **de pequeña señal**. Con un 741 (GBW = 1 MHz):

| Ganancia de lazo cerrado | Ancho de banda |
|---|---|
| 1 (seguidor) | 1 MHz |
| 10 | 100 kHz |
| 100 | 10 kHz |
| 1000 | 1 kHz |

**Más ganancia ⟹ menos ancho de banda.** Es la misma idea que el $f_T$ del BJT.

> **Consecuencia de diseño:** si necesitas ganancia 1000 con 20 kHz de ancho de
> banda, **no lo hagas en una etapa**. Usa dos etapas de ganancia 31.6 cada una
> ($31.6^2 = 1000$): cada una tendrá 31.6 kHz de ancho de banda. ✔

#### (f) Saturación de salida

La salida **no puede llegar a las alimentaciones**. Con ±15 V, un 741 satura en
±13 V aproximadamente. Los AO **rail-to-rail** (MCP6002, TLV2372) llegan a
milivolts de los rieles: son los que necesitas cuando alimentas con 3.3 V.

### 4.3 Alimentación: dual vs simple

**Alimentación dual (±15 V, ±12 V):** la salida puede ir arriba y abajo de 0 V.
Es la configuración natural. **Aquí se usa la fuente dual que construiste en la
[Unidad 2](03-u2-fuentes-lineales.md).**

**Alimentación simple (+5 V, +12 V):** más cómoda en sistemas digitales, pero la
salida no puede ser negativa. Se resuelve creando una **tierra virtual a
$V_{CC}/2$** con un divisor y un capacitor:

```
   +5 V ──┬──[10k]──┬── "tierra de señal" = 2.5 V
          │         │
          │        [10k]  y en paralelo un capacitor de 10 µF
          │         │      (para que sea de baja impedancia en AC)
         GND       GND
```

Y se referencian todas las señales a esos 2.5 V. **El LM358 y el TLV2372 están
diseñados para alimentación simple.**

---

## 5. Circuitos básicos (tema 4.4)

En todos, la deducción es la misma: **aplica las dos reglas de oro**.

### 5.1 Amplificador inversor (tema 4.4.1)

```
        R_1        R_f
  v_i ──[▭]──┬────[▭]────┐
             │           │
             │  ╲▔│      │
             ●──│−╲     │       ● = tierra virtual (0 V)
             │  │  ╲────┴──── v_o
                │  ╱
      R_comp ┌──│+╱
      ───────┤  ╱_│
            GND
```

**Deducción (hazla tú una vez y ya no la olvidas):**
1. Regla 2: $v_- = v_+ = 0$ V (tierra virtual).
2. Corriente por $R_1$: $i_1 = \dfrac{v_i - 0}{R_1} = \dfrac{v_i}{R_1}$
3. Regla 1: no entra corriente al AO, así que $i_f = i_1$.
4. Corriente por $R_f$: $i_f = \dfrac{0 - v_o}{R_f}$
5. Igualando: $\dfrac{v_i}{R_1} = -\dfrac{v_o}{R_f}$

$$\boxed{A_v = \frac{v_o}{v_i} = -\frac{R_f}{R_1}}$$

$$Z_{in} = R_1 \qquad Z_{out}\approx 0 \qquad R_{comp}=R_1\parallel R_f$$

> **Ejemplo.** $R_1=10$ kΩ, $R_f=100$ kΩ ⟹ $A_v = -10$. $Z_{in} = 10$ kΩ.
> $R_{comp} = 10\text{k}\parallel100\text{k} = 9.09\ \text{k}\Omega \to 9.1$ kΩ.

**Punto débil:** $Z_{in}=R_1$, que es relativamente baja. Si tu fuente tiene
impedancia alta, la carga.

### 5.2 Amplificador no inversor (tema 4.4.2)

```
                    R_f
             ┌─────[▭]─────┐
             │             │
             │  ╲▔│        │
             ●──│−╲       │
            [R_1] │  ╲─────┴──── v_o
             │  │  ╱
            GND ┌│+╱
                ││╱_│
  v_i ──────────┘
```

**Deducción:**
1. Regla 2: $v_- = v_+ = v_i$.
2. $R_1$ y $R_f$ forman un divisor desde $v_o$ hacia tierra, y su punto medio es
   $v_-$:
   $$v_- = v_o\frac{R_1}{R_1+R_f} = v_i$$

$$\boxed{A_v = 1 + \frac{R_f}{R_1}}$$

$$Z_{in} = \infty\ (\text{en la práctica, } >10^9\ \Omega) \qquad Z_{out}\approx0$$

**Ventajas sobre el inversor:** $Z_{in}$ altísima y **no invierte la fase**.
**Limitación:** la ganancia mínima es **1** (no puede atenuar).

### 5.3 Seguidor de voltaje (buffer)

Caso particular con $R_f = 0$ y $R_1 = \infty$:

```
             ┌─────────────┐
             │  ╲▔│        │
             └──│−╲       │
                │  ╲───────┴──── v_o = v_i
             ┌──│  ╱
   v_i ──────┤  ╱_│
```

$$A_v = 1 \qquad Z_{in}\to\infty \qquad Z_{out}\to0$$

**Es el seguidor emisor perfecto** (compáralo con [04 §10](04-u3-bjt.md): allí
$A_v=0.978$ y $Z_{out}=22\ \Omega$; aquí $A_v=1.000$ y $Z_{out}\approx0.01\ \Omega$).

**Para qué sirve** (es la pregunta obligada): para que una etapa no cargue a la
anterior. Ejemplo típico: mides un divisor de voltaje de 1 MΩ con un ADC de
10 kΩ de impedancia. Sin buffer, el ADC "roba" corriente y la lectura se
desploma. Con buffer, no.

### 5.4 Sumador (tema 4.4.4)

```
   v_1 ──[R_1]──┐
                │      R_f
   v_2 ──[R_2]──●─────[▭]────┐
                │            │
   v_3 ──[R_3]──┘  ╲▔│       │
                ●──│−╲      │
                   │  ╲─────┴──── v_o
                ┌──│  ╱
               GND ╱_│
```

**Deducción:** en la tierra virtual, la Regla 1 obliga a que **todas** las
corrientes de entrada se sumen y pasen por $R_f$:

$$\frac{v_1}{R_1}+\frac{v_2}{R_2}+\frac{v_3}{R_3} = -\frac{v_o}{R_f}$$

$$\boxed{v_o = -R_f\left(\frac{v_1}{R_1}+\frac{v_2}{R_2}+\frac{v_3}{R_3}\right)}$$

**Caso especial (todas iguales, $R_1=R_2=R_3=R_f=R$):**
$$v_o = -(v_1+v_2+v_3)$$

**Ventaja enorme:** gracias a la tierra virtual, **las entradas no interactúan
entre sí**. Cada canal tiene su propia ganancia independiente. Por eso ésta es la
topología de **todas las consolas mezcladoras de audio**.

**Aplicaciones:** mezclador de audio, suma de una señal con un nivel DC (*offset*),
**convertidor D/A por resistencias ponderadas** (ver §12).

### 5.5 Restador / amplificador diferencial (tema 4.4.5)

```
   v_1 ──[R_1]──┬────[R_f]────┐
                │             │
                │  ╲▔│        │
                ●──│−╲       │
                   │  ╲───────┴──── v_o
   v_2 ──[R_2]──●──│  ╱
                │  ╱_│
               [R_3]
                │
               GND
```

**Deducción:** por superposición (aquí sí vale, el circuito es lineal).
Con $R_1=R_2$ y $R_f=R_3$:

$$\boxed{v_o = \frac{R_f}{R_1}\,(v_2-v_1)}$$

Con todas iguales: $v_o = v_2 - v_1$.

> ### ⚠️ La limitación que hay que conocer
>
> El CMRR de este circuito **depende críticamente del apareamiento de las cuatro
> resistencias**, no del AO. Con resistencias de ±1 % el CMRR es de apenas ~46 dB,
> aunque el AO tenga 90 dB. Además, $Z_{in}$ es **baja y distinta** en cada
> entrada, lo que carga la fuente de forma desbalanceada.
>
> **La solución a ambos problemas es el amplificador de instrumentación (§9).**

### 5.6 Tabla resumen de configuraciones lineales

| Circuito | Fórmula | $Z_{in}$ | Invierte |
|---|---|---|---|
| Inversor | $-\dfrac{R_f}{R_1}v_i$ | $R_1$ | Sí |
| No inversor | $\left(1+\dfrac{R_f}{R_1}\right)v_i$ | ∞ | No |
| Seguidor | $v_i$ | ∞ | No |
| Sumador | $-R_f\sum\dfrac{v_k}{R_k}$ | $R_k$ c/u | Sí |
| Restador | $\dfrac{R_f}{R_1}(v_2-v_1)$ | Baja, desbalanceada | — |
| Integrador | $-\dfrac{1}{RC}\displaystyle\int v_i\,dt$ | $R$ | Sí |
| Derivador | $-RC\dfrac{dv_i}{dt}$ | Variable | Sí |

---

## 6. Comparador y Schmitt trigger (tema 4.4.3)

### 6.1 Comparador simple (lazo abierto)

**SIN realimentación.** Aquí la Regla 2 **no aplica**: el AO amplifica la
diferencia por 200 000, así que basta 1 mV de diferencia para saturarlo.

$$v_o = \begin{cases} +V_{sat} & \text{si } v_+ > v_- \\ -V_{sat} & \text{si } v_+ < v_-\end{cases}$$

```
   COMPARADOR NO INVERSOR         DETECTOR DE CRUCE POR CERO
                                   (V_ref = 0)
   v_in ──│+╲                      v_in ──│+╲
          │  ╲──── v_o                    │  ╲──── v_o
  V_ref ──│− ╱                       GND ──│− ╱
```

**Es un convertidor analógico → digital de 1 bit.** Y aquí empieza el puente con
**Electrónica Digital**.

### 6.2 El problema: ruido en el umbral

Si $v_{in}$ cruza lentamente el umbral y tiene un poco de ruido, la salida
**oscila** múltiples veces (*chattering*). En un contador de piezas eso significa
contar 7 en vez de 1.

```
   v_in  ─────╱╲╱‾╲╱‾╲──────  ← señal ruidosa cruzando el umbral
   ─────────────────────── V_ref
   v_o   ────┐│┐│┐│┐│┌─────  ← ¡salida oscilando!
```

### 6.3 La solución: Schmitt trigger (histéresis)

Se añade **realimentación POSITIVA** (a la entrada **+**). Ahora el umbral
**cambia según el estado de la salida**: una vez que conmuta, el umbral se aleja,
así que el ruido ya no puede volver a cruzarlo.

```
   SCHMITT TRIGGER NO INVERSOR

               R_2
        ┌─────[▭]─────┐
        │             │
   v_in─┴─[R_1]──●──│+╲     │
                 │  │  ╲────┴── v_o
                GND─│− ╱
```

$$\boxed{V_{UTP} = +V_{sat}\frac{R_1}{R_2}} \qquad \boxed{V_{LTP} = -V_{sat}\frac{R_1}{R_2}}$$

**Versión inversora** (entrada por "−", realimentación por "+" con divisor
$R_1$–$R_2$ desde la salida):

$$V_{UTP} = +V_{sat}\frac{R_2}{R_1+R_2} \qquad V_{LTP} = -V_{sat}\frac{R_2}{R_1+R_2}$$

**Ancho de histéresis:** $V_H = V_{UTP}-V_{LTP}$

```
   v_o
   +V_sat │        ┌────────────
          │        │
          │   ◄────┤
          │        │
          ├────┬───┼───────► v_in
          │    │   │
          │    ├───►
          │    │
   −V_sat │────┘
             V_LTP  V_UTP
             └─ V_H ─┘   ← ciclo de histéresis
```

**Aplicaciones directas en Mecatrónica:**
- **Limpiar la señal de un sensor** antes de meterla al micro (CNY70 de un
  seguidor de línea, sensor de proximidad, encoder).
- Control **ON/OFF con banda muerta**: un termostato que enciende a 24 °C y apaga
  a 26 °C. Sin histéresis, el relevador vibraría alrededor de 25 °C.
- Generar ondas cuadradas limpias a partir de senoidales.
- Antirrebote (*debounce*) de botones.

> **Nota práctica:** para comparar, es mejor usar un **comparador dedicado**
> (LM311, LM339) que un AO. Los comparadores tienen salida de colector abierto,
> son mucho más rápidos y están diseñados para saturarse. Un AO usado como
> comparador es lento (limitado por el slew rate) y puede tardar en salir de
> saturación.

---

## 7. Integrador y derivador (tema 4.4.6)

**Aquí es donde el AO conecta directamente con Ecuaciones Diferenciales.**

### 7.1 Integrador

Se sustituye $R_f$ del inversor por un **capacitor**:

```
        R          C
  v_i ──[▭]──┬────||────┐
             │          │
             ●──│−╲    │
                │  ╲───┴──── v_o
             ┌──│+╱
            GND ╱_│
```

**Deducción:**
- Corriente por $R$: $i = v_i/R$ (por tierra virtual).
- Toda esa corriente carga el capacitor: $i = -C\dfrac{dv_o}{dt}$
- Igualando e integrando:

$$\boxed{v_o(t) = -\frac{1}{RC}\int_0^t v_i(\tau)\,d\tau + v_o(0)}$$

**Interpretación física:** el capacitor **acumula carga**, y la carga acumulada
es la integral de la corriente. La integración no es una metáfora: es lo que hace
el capacitor.

**Respuestas típicas:**

| Entrada | Salida |
|---|---|
| Escalón (constante) | **Rampa** de pendiente $-v_i/RC$ |
| Onda cuadrada | **Onda triangular** |
| Onda triangular | Parabólica (casi senoidal) |
| Senoidal | Cosenoidal (atrasada 90°) y atenuada según $1/\omega$ |

> **Ejemplo.** $R=100$ kΩ, $C=10$ nF ⟹ $1/RC = 1000\ \text{s}^{-1}$.
> Con una entrada escalón de +1 V, la salida es una rampa que baja a
> **1 V por milisegundo**. Con ±13 V de saturación, se satura en 13 ms.

> ### ⚠️ El integrador ideal NO funciona en la práctica
>
> A DC ($\omega=0$), el capacitor es un circuito abierto ⟹ ganancia infinita.
> Cualquier **offset** o **corriente de polarización**, por pequeña que sea, se
> integra sin parar y **satura la salida en segundos**, aunque la entrada sea 0.
>
> **Solución:** una resistencia $R_f$ grande **en paralelo con el capacitor**,
> que limita la ganancia DC a $-R_f/R$ y crea una frecuencia de corte:
> $$f_c = \frac{1}{2\pi R_f C}$$
> El circuito integra bien **para $f \gg f_c$**. Con $R_f=1$ MΩ y $C=10$ nF,
> $f_c = 15.9$ Hz: integra correctamente arriba de ~160 Hz.
>
> Se recomienda $R_f \ge 10R$. También conviene un interruptor (relevador o
> analógico) en paralelo con $C$ para **reiniciar** el integrador.

**Aplicaciones:** generadores de rampa y de onda triangular, controladores **PID**
(¡la acción **I** es literalmente este circuito!), integración de la señal de un
acelerómetro para obtener velocidad, convertidores A/D de doble rampa,
demoduladores.

### 7.2 Derivador

El capacitor va **a la entrada**:

```
        C          R
  v_i ──||───┬────[▭]────┐
             │           │
             ●──│−╲     │
                │  ╲────┴──── v_o
             ┌──│+╱
            GND ╱_│
```

$$\boxed{v_o(t) = -RC\,\frac{dv_i(t)}{dt}}$$

| Entrada | Salida |
|---|---|
| Rampa | Constante |
| Onda triangular | **Onda cuadrada** |
| Onda cuadrada | **Picos (impulsos)** en los flancos |

> ### ⚠️ El derivador es aún más problemático
>
> Su ganancia **crece con la frecuencia** ($|A| = \omega RC$), así que amplifica
> el **ruido de alta frecuencia** muchísimo más que la señal. Además, esa
> ganancia creciente puede volver inestable al lazo y hacerlo **oscilar**.
>
> **Solución:** una resistencia $R_1$ **en serie con el capacitor**, que limita
> la ganancia máxima a $-R/R_1$ y pone un tope arriba de la frecuencia útil.
> Opcionalmente, un capacitor pequeño en paralelo con $R$.
>
> **En la práctica se evita derivar.** Si necesitas una derivada, casi siempre es
> mejor filtrar y derivar numéricamente en el microcontrolador, o rediseñar para
> integrar en lugar de derivar (integrar promedia el ruido; derivar lo amplifica).
> Ésta es también la razón de que la acción **D** de un PID casi siempre lleve un
> filtro.

**Aplicaciones:** detección de flancos, acción derivativa de un PID (con filtro),
detección de cambios bruscos.

---

## 8. Circuitos convertidores (tema 4.5)

### 8.1 Convertidor voltaje → corriente (tema 4.5.1)

**Objetivo:** producir una corriente proporcional al voltaje de entrada,
**independiente de la carga**. Es una **fuente de corriente controlada por
voltaje**.

**Versión con carga flotante (la más simple):**

```
                  ┌── carga (flotante) ──┐
                  │                      │
             ●────┴──│−╲                │
             │        │  ╲───────────────┴── v_o
            [R_1]  ┌──│+╱
             │     │  ╱_│
            GND    │
   v_in ───────────┘
```

Por la Regla 2, $v_- = v_{in}$, así que en $R_1$ hay exactamente $v_{in}$ volts:

$$\boxed{I_L = \frac{v_{in}}{R_1}}$$

Y como la corriente por $R_1$ es la misma que por la carga (Regla 1), **$I_L$ no
depende de la carga**. El AO ajusta $v_o$ para lograrlo.

**Limitación:** la carga debe ser flotante (ninguna terminal a tierra), y el AO
tiene que poder entregar esa corriente y ese voltaje (*compliance*).

**Para carga referida a tierra** se usa la **fuente de Howland** (con cuatro
resistencias apareadas).

**Aplicación estrella en Mecatrónica: el lazo de corriente 4–20 mA.** En la
industria, los sensores transmiten en corriente y no en voltaje, porque:
- La corriente **no se atenúa** por la resistencia del cable (a diferencia del
  voltaje).
- Es inmune al ruido inducido.
- El "cero vivo" de 4 mA permite detectar un cable roto (0 mA = falla, no
  medición de cero).

### 8.2 Convertidor corriente → voltaje / transimpedancia (tema 4.5.2)

**Objetivo:** convertir una corriente pequeña en un voltaje medible.

```
              R_f
        ┌────[▭]────┐
        │           │
   i_in─●──│−╲     │
           │  ╲────┴──── v_o
        ┌──│+╱
       GND ╱_│
```

Toda la corriente de entrada pasa por $R_f$ (tierra virtual + Regla 1):

$$\boxed{v_o = -i_{in}\,R_f}$$

**$Z_{in} \approx 0$** (tierra virtual), que es justo lo que necesita una fuente
de corriente: no le desarrolla voltaje.

> **La aplicación clásica: leer un fotodiodo.** Un fotodiodo entrega nA o µA.
> Con $R_f=1$ MΩ, 1 µA ⟹ 1 V. **Usa un AO de entrada JFET o CMOS** (TL081,
> OPA2340), porque con un 741 la $I_B$ de 80 nA sería comparable a la señal.
>
> **Truco:** un capacitor pequeño (pF) en paralelo con $R_f$ evita que el
> circuito oscile por la capacitancia del fotodiodo.

**Otras aplicaciones:** lectura de sensores de corriente, receptores de fibra
óptica, salida de un DAC de corriente, medición de corrientes de fuga.

### 8.3 Convertidor voltaje → frecuencia (VFC) (tema 4.5.3)

**Objetivo:** producir una onda cuya **frecuencia** sea proporcional al voltaje
de entrada. Es un **VCO** (*Voltage Controlled Oscillator*).

**Principio:** integrador + Schmitt trigger realimentado.

```
              ┌─────────────────────────────────────┐
              │                                     │
              ▼        C                            │
   v_in ──[R]─●──||──┐                              │
              │      │                              │
              ●──│−╲│                              │
                 │  ╲┴──► rampa ──► │+╲            │
              ┌──│+╱                │  ╲──── f_out ─┘
             GND ╱_│           ┌────│− ╱  (Schmitt)
                               │
                          (histéresis)
```

**Cómo funciona:** el integrador genera una rampa cuya **pendiente** es
proporcional a $v_{in}$. Cuando la rampa alcanza el umbral del Schmitt, éste
conmuta e invierte el sentido de la rampa. **Más voltaje ⟹ rampa más rápida ⟹
más frecuencia.**

$$f_{out} \propto \frac{v_{in}}{RC\,V_H}$$

**Alternativas prácticas:** el **LM331** (VFC dedicado, muy lineal), o un **555**
con la entrada de control (pin 5) modulada.

**Para qué sirve:**
- **Transmitir una medida analógica por un canal digital**: la frecuencia no se
  degrada con el ruido ni con la longitud del cable, a diferencia del voltaje.
- **Aislar una medida** con un optoacoplador (que es digital, no lineal): se
  convierte a frecuencia, se pasa por el opto y se reconvierte.
- Convertidor A/D barato: se cuenta la frecuencia con un temporizador del
  microcontrolador.
- Modulación FM, sintetizadores.

### 8.4 Convertidor frecuencia → voltaje (FVC) (tema 4.5.4)

**Objetivo:** lo inverso. Voltaje proporcional a la frecuencia de entrada.

**Principio:** un **monoestable** genera, por cada flanco de entrada, un pulso de
**área fija** ($V\times t$ constante). Al pasar ese tren de pulsos por un
**filtro pasa bajas**, se obtiene su valor promedio, que es proporcional al
número de pulsos por segundo:

$$V_{out} = V_{pulso}\times t_{pulso}\times f_{in} = K\,f_{in}$$

```
   f_in ──► [ MONOESTABLE ] ──► pulsos ──► [ FILTRO PASA BAJAS ] ──► V_out
             (555 o LM331)     de área      (RC o Sallen-Key)
                               constante
```

**Compromiso fundamental:** más filtrado ⟹ menos rizo pero **más lento**. Es el
mismo dilema del filtro de la fuente de la Unidad 2.

**Para qué sirve en Mecatrónica:**
- **Tacómetro:** convertir los pulsos de un encoder en un voltaje proporcional a
  la **velocidad de giro**, para cerrar un lazo de control analógico.
- Medidores de flujo de turbina.
- Demodulación FM.
- Interfaz de sensores de efecto Hall.

> **Nota moderna:** hoy esto se hace casi siempre midiendo el periodo con el
> **timer del microcontrolador**, que es más preciso y flexible. Pero el circuito
> analógico sigue apareciendo en equipos industriales y en el temario.

---

## 9. Amplificador de instrumentación [Extra, pero imprescindible]

**El circuito más útil de toda la unidad para Mecatrónica.**

```
        ┌──────│+╲
   v_1 ─┤       │  ╲──┬──[R_2]──┬─────[R_3]────┐
        │  ┌────│− ╱  │         │              │
        │  │         │         ●──│−╲         │
        │ [R_1]       │            │  ╲────────┴─── v_o
        │  │          │       ┌────│+ ╱
        │  ●──────────┘       │    ╱_│
        │  │                  │
        │ [R_G] ← ganancia    │
        │  │                  │
        │  ●──────────┐       │
        │  │          │       │
        │ [R_1]       │       │
        │  │          │       │
        │  └────│+╲  │      [R_3]
        │        │  ╲──┴──[R_2]──┤
   v_2 ─┴───────│− ╱             │
                 ╱_│            GND
```

**Estructura:** dos seguidores/amplificadores no inversores (etapa de entrada) +
un restador (etapa de salida).

$$\boxed{v_o = \left(1+\frac{2R_1}{R_G}\right)\frac{R_3}{R_2}\,(v_2-v_1)}$$

**Por qué es superior al restador simple del §5.5:**

| | Restador simple | **Amp. de instrumentación** |
|---|---|---|
| $Z_{in}$ | Baja y desbalanceada | **Altísima en ambas entradas** |
| CMRR | Depende de 4 resistencias externas | **Depende sólo de la etapa de salida**, y viene ajustado de fábrica |
| Ajuste de ganancia | Hay que cambiar 2 resistencias apareadas | **Una sola resistencia $R_G$** |
| CMRR típico | 46 dB (con 1 %) | **100–130 dB** |

**Chips integrados:** **INA128/INA126**, **AD620**, AD8221, LM363.
En el AD620: $G = 1 + \dfrac{49.4\ \text{k}\Omega}{R_G}$ (con $R_G=499\ \Omega$
⟹ $G=100$).

### Aplicación: puente de Wheatstone con galga extensométrica

**Aquí se cierra el círculo con Mecánica de Materiales (4º semestre).**

Una **galga extensométrica** (*strain gauge*) es una resistencia pegada a una
pieza; al deformarse la pieza, cambia su resistencia:

$$\frac{\Delta R}{R} = GF\cdot\varepsilon$$

donde $GF$ es el factor de galga (≈2.0) y $\varepsilon$ la deformación unitaria.

```
        V_ex = 5 V
            │
      ┌─────┴─────┐
     [R]         [R]
      │           │
   v_1├───────────┤v_2  ──► al amplificador de instrumentación
      │           │
     [R]      [R+ΔR] ← GALGA pegada a la pieza
      │           │
      └─────┬─────┘
           GND
```

$$v_2-v_1 = \frac{V_{ex}}{4}\cdot\frac{\Delta R}{R} = \frac{V_{ex}\cdot GF\cdot\varepsilon}{4}$$

> **Ejemplo numérico.** $V_{ex}=5$ V, $GF=2.0$, $\varepsilon = 1000\ \mu\varepsilon$
> (una deformación grande):
> $$v_2-v_1 = \frac{5\times2.0\times0.001}{4} = 2.5\ \text{mV}$$
>
> **¡2.5 milivolts!** Y montados sobre un modo común de 2.5 V. Sin un
> amplificador de instrumentación con CMRR alto, esa señal es imposible de leer.
> Con $G=500$: $v_o = \mathbf{1.25\ V}$, perfecto para un ADC de 0–3.3 V.

**Esta es literalmente la cadena de medición de una celda de carga** (báscula,
sensor de fuerza de un robot, torquímetro).

---

## 10. Filtros activos [Extra]

Un filtro **activo** usa un AO además de R y C. Ventajas sobre el pasivo:
ganancia > 1, no hay efecto de carga entre etapas, y se puede lograr un factor de
calidad $Q$ alto **sin inductores** (que son caros, grandes y no ideales).

### 10.1 Tipos

| Tipo | Deja pasar | Uso típico |
|---|---|---|
| **Pasa bajas (LP)** | $f < f_c$ | **Antialiasing** antes de un ADC, quitar ruido |
| **Pasa altas (HP)** | $f > f_c$ | Quitar offset DC y deriva |
| **Pasa banda (BP)** | $f_1<f<f_2$ | Sintonizar una frecuencia (sensores, comunicación) |
| **Rechaza banda / Notch** | Elimina una banda | **Eliminar el zumbido de 60 Hz** |

### 10.2 Sallen-Key pasa bajas de 2º orden (la topología estándar)

```
              C_1
        ┌─────||─────┐
        │            │
  v_i──[R_1]──┬─[R_2]┴─┬──│+╲
              │        │  │  ╲──┬── v_o
             GND      ===C_2 ╱  │
                       │  ┌│− ╱ │
                      GND └──────┘  (seguidor: ganancia 1)
```

Con $R_1=R_2=R$ y $C_1=C_2=C$:

$$\boxed{f_c = \frac{1}{2\pi RC}}$$

Pendiente: **−40 dB/década** (2º orden = dos polos). Encadenando dos secciones se
llega a 4º orden (−80 dB/déc).

> **Ejemplo.** $R=10$ kΩ, $C=16$ nF ⟹ $f_c = 995$ Hz ≈ **1 kHz**.

**Respuestas normalizadas** (según cómo repartas los valores):

| Respuesta | Característica | Cuándo usarla |
|---|---|---|
| **Butterworth** ($Q=0.707$) | Banda de paso **máximamente plana** | La opción por defecto |
| Chebyshev | Corte más abrupto, pero con rizo | Cuando necesitas selectividad |
| **Bessel** | **Fase lineal**, sin sobreimpulso | Cuando importa la forma de onda (pulsos, control) |

### 10.3 Filtro antialiasing (la aplicación que sí vas a usar)

Antes de digitalizar con un ADC, **hay que** filtrar. El teorema de muestreo de
Nyquist exige que no haya contenido arriba de $f_s/2$, o esas frecuencias
aparecerán **disfrazadas** de frecuencias bajas (*aliasing*) y ya no se pueden
quitar.

$$f_c \le \frac{f_s}{2} \qquad\text{(en la práctica, } f_c \approx f_s/5 \text{ con filtro de 2º orden)}$$

> **Ejemplo.** Muestreas un sensor a 1 kHz con el ADC de un micro. Pon un
> Sallen-Key pasa bajas con $f_c \approx 200$ Hz. Sin él, un ruido de 950 Hz
> aparecerá en tus datos como una señal falsa de 50 Hz, indistinguible de la
> real.

**Esto es un requisito, no una recomendación.** Es de los errores más caros en
instrumentación.

---

## 11. Osciladores y generadores de señal [Extra]

### 11.1 Criterio de Barkhausen

Un circuito realimentado oscila cuando, a una frecuencia $f_0$:

$$|A\beta_f| = 1 \qquad\text{y}\qquad \angle A\beta_f = 0°\ (\text{o } 360°)$$

Es decir: **ganancia de lazo unitaria y fase total de cero grados**. En la
práctica se diseña con $|A\beta_f|$ ligeramente **mayor** que 1 para que arranque,
y se añade un mecanismo que reduzca la ganancia al crecer la amplitud (una
lámpara, un JFET, o diodos), o la onda se distorsionaría hasta ser cuadrada.

### 11.2 Oscilador de puente de Wien (senoidal)

$$\boxed{f_0 = \frac{1}{2\pi RC}} \qquad\text{con ganancia exacta de } A_v = 3$$

Es decir, $R_f = 2R_1$ en la rama de realimentación negativa.

> **Ejemplo.** $R=10$ kΩ, $C=10$ nF ⟹ $f_0 = 1592$ Hz.

**Es el generador de senoidales de baja distorsión estándar** en el laboratorio.

### 11.3 Oscilador de desplazamiento de fase

Tres redes RC de 60° cada una (180° totales) + un inversor (otros 180°):

$$f_0 = \frac{1}{2\pi RC\sqrt6} \qquad\text{con ganancia } |A_v| \ge 29$$

> $R=10$ kΩ, $C=10$ nF ⟹ $f_0 = 650$ Hz.

### 11.4 Generador de funciones (triangular + cuadrada)

**Integrador + Schmitt trigger en lazo** (el mismo circuito del VFC del §8.3):
el integrador da la **triangular** y el Schmitt la **cuadrada**. Añadiendo un
conformador de onda con diodos se obtiene una senoidal aproximada. **Así funciona
un generador de funciones de laboratorio.**

### 11.5 El temporizador 555

No es un AO, pero es **dos comparadores + un flip-flop + un transistor de
descarga**, y es el circuito integrado más vendido de la historia. Va en el
mismo capítulo conceptual.

**Modo astable (oscilador):**

$$t_{alto} = 0.693(R_A+R_B)C \qquad t_{bajo} = 0.693\,R_B\,C$$

$$\boxed{f = \frac{1.44}{(R_A+2R_B)C}} \qquad D = \frac{R_A+R_B}{R_A+2R_B}$$

> **Ejemplo.** $R_A=10$ kΩ, $R_B=47$ kΩ, $C=1$ µF ⟹ $f = 13.9$ Hz, $D = 54.8$ %.
>
> Nota que **$D$ siempre es > 50 %** en la configuración clásica. Para bajar de
> 50 % hace falta un diodo en paralelo con $R_B$.

**Modo monoestable (temporizador de un disparo):**

$$\boxed{T = 1.1\,R\,C}$$

> $R=100$ kΩ, $C=10$ µF ⟹ $T = 1.1$ s.

**Aplicaciones:** PWM (variando el ciclo de trabajo), generación de reloj,
antirrebote, temporizadores, y **el FVC del §8.4** (como monoestable).

---

## 12. Conversión A/D (práctica oficial)

La práctica sugerida del programa dice: *"Operar un Convertidor Analógico/Digital
con amplificadores operacionales y resistencias"*. Hay dos circuitos que cumplen
eso, y conviene entender los dos.

### 12.1 ADC tipo flash (paralelo) — con comparadores

```
        V_ref
          │
         [R]
          ├───│+╲
          │   │  ╲── b_3       Escalera de resistencias que
         [R]  │− ╱             genera N umbrales igualmente
          ├───│+╲   ┌───────┐  espaciados, y N comparadores
          │   │  ╲──┤       │  que comparan la entrada con
         [R]  │− ╱  │CODIFI-│  cada uno.
          ├───│+╲   │ CADOR │──► salida
          │   │  ╲──┤       │   binaria
         [R]  │− ╱  │       │
          ├───│+╲   └───────┘
          │   │  ╲── b_0
         [R]  │− ╱
          │     ▲
         GND    └──── v_in (a todos los comparadores)
```

- Para $n$ bits se necesitan $2^n - 1$ comparadores. Para 3 bits: **7
  comparadores y 8 resistencias**.
- **Es el ADC más rápido que existe** (una sola comparación, en paralelo) y por
  eso se usa en osciloscopios digitales.
- **Es el más caro:** 8 bits requerirían 255 comparadores.
- Con un **LM339** (4 comparadores por chip) armas uno de 2 bits; con dos chips,
  uno de 3 bits.

### 12.2 DAC de escalera R-2R — con AO sumador

El camino inverso (digital → analógico), y es más fácil de armar:

```
   b_3 ──[2R]──┬──[R]──┬──[R]──┬──[R]──┬── a la tierra virtual
               │       │       │       │      del AO sumador
   b_2 ──[2R]──┘       │       │       │
                       │       │      [2R]
   b_1 ──[2R]──────────┘       │       │
                               │      GND
   b_0 ──[2R]──────────────────┘
```

$$V_{out} = -V_{ref}\left(\frac{b_{n-1}}{2}+\frac{b_{n-2}}{4}+\cdots+\frac{b_0}{2^n}\right)$$

**Ventaja de R-2R sobre resistencias ponderadas:** sólo se necesitan **dos
valores** de resistencia (R y 2R), fáciles de aparear con precisión. Con
resistencias ponderadas necesitarías R, 2R, 4R, 8R, 16R… hasta 128R para 8 bits,
y la de 128R tendría que tener una precisión imposible.

> **Resolución.** DAC de 8 bits con $V_{ref}=5$ V:
> $$LSB = \frac{5}{2^8} = \frac{5}{256} = \mathbf{19.5\ mV}$$

### 12.3 La cadena completa de acondicionamiento (el proyecto integrador)

```
  SENSOR ──► AMP. INSTRUM. ──► FILTRO ──► OFFSET/ESCALA ──► PROTECCIÓN ──► ADC
   mV        G alto,          antialias   ajusta a         diodos de       del
   ruidoso   CMRR alto        Sallen-Key  0–3.3 V          sujeción        micro
             (§9)             (§10)       (sumador, §5.4)  (U1 §10)
```

**Este diagrama es el resumen práctico de todo el curso.** Cada bloque es un tema
que ya viste:

| Bloque | Unidad |
|---|---|
| Alimentación de todo el sistema | **U2** (fuente dual) |
| Protección de entradas | **U1** (recortadores con diodos) |
| Amplificación diferencial | **U3c** (par diferencial) + **U4 §9** |
| Filtrado | **U4 §10** |
| Ajuste de nivel | **U4 §5.4** (sumador) |
| Conversión | **U4 §12** |
| Manejo de actuadores de salida | **U3a §7** (BJT) / **U3b §9** (MOSFET) |
| Aislamiento | **U3c §5** (optoacopladores) |

---

## 13. Cómo elegir un AO en la vida real

| Si necesitas… | Usa | Por qué |
|---|---|---|
| Propósito general, aprender | **LM741** | Barato, universal, el del temario |
| Alimentación **simple** de 5 V | **LM358** / LM324 | Entrada y salida llegan hasta 0 V |
| **Rapidez** (audio, señal) | **TL081 / TL084** | SR = 13 V/µs, entrada JFET |
| Leer un **fotodiodo** o sensor de alta impedancia | TL081, OPA2340 | $I_B$ de pA |
| **Precisión** (celda de carga, termopar) | **OP07**, OPA2188 | $V_{OS}$ de µV, deriva mínima |
| Medir señales **diferenciales pequeñas** | **INA128 / AD620** | CMRR de 120 dB |
| Alimentación de **3.3 V** | MCP6002, TLV2372 | **Rail-to-rail** entrada y salida |
| **Comparar** (no amplificar) | **LM311 / LM339** | Rápidos, salida de colector abierto |
| Cuatro AO en un chip, barato | LM324 / TL084 | Economía de espacio |

**Reglas de montaje que evitan el 90 % de los problemas:**
1. **Capacitor de desacoplo de 100 nF entre $V+$ y $V-$ (o GND), pegado al
   chip.** Siempre. Sin excepción.
2. Resistencias de realimentación entre 1 kΩ y 1 MΩ. Menos, y sobrecargas la
   salida; más, y el ruido y la $I_B$ dominan.
3. Resistencia de compensación $R_1\parallel R_f$ en la entrada no inversora
   (si usas AO bipolar).
4. **Nunca dejes una entrada flotando.** Un AO no usado del chip debe conectarse
   como seguidor con la entrada a tierra, o oscila y ensucia a los demás.
5. Verifica que la señal esté dentro del **rango de modo común** de entrada del
   AO (un 741 no acepta entradas cerca de los rieles).
6. Cuidado con el **efecto de carga**: la salida del 741 sólo da ±25 mA.

---

## 14. Resumen de la Unidad 4

### Las dos reglas y las fórmulas

> **Regla 1:** $i_+ = i_- = 0$ · **Regla 2:** $v_+ = v_-$ (sólo con realimentación negativa)

$$\text{Inversor: } v_o=-\frac{R_f}{R_1}v_i \qquad
\text{No inversor: } v_o=\left(1+\frac{R_f}{R_1}\right)v_i \qquad
\text{Seguidor: } v_o=v_i$$

$$\text{Sumador: } v_o=-R_f\sum\frac{v_k}{R_k} \qquad
\text{Restador: } v_o=\frac{R_f}{R_1}(v_2-v_1)$$

$$\text{Integrador: } v_o=-\frac{1}{RC}\int v_i\,dt \qquad
\text{Derivador: } v_o=-RC\frac{dv_i}{dt}$$

$$\text{V}\to\text{I: } I_L=\frac{v_{in}}{R_1} \qquad
\text{I}\to\text{V: } v_o=-i_{in}R_f$$

$$\text{Schmitt no inv.: } V_{UTP,LTP}=\pm V_{sat}\frac{R_1}{R_2} \qquad
\text{Schmitt inv.: } \pm V_{sat}\frac{R_2}{R_1+R_2}$$

$$\text{Instrumentación: } v_o=\left(1+\frac{2R_1}{R_G}\right)\frac{R_3}{R_2}(v_2-v_1)$$

$$\text{Sallen-Key: } f_c=\frac{1}{2\pi RC} \qquad
\text{Wien: } f_0=\frac{1}{2\pi RC},\ A_v=3$$

$$\text{555 astable: } f=\frac{1.44}{(R_A+2R_B)C} \qquad
\text{monoestable: } T=1.1RC$$

$$\boxed{BW=\frac{GBW}{A_{CL}}} \qquad \boxed{f_{max}=\frac{SR}{2\pi V_p}} \qquad
V_{o(error)}=V_{OS}\left(1+\frac{R_f}{R_1}\right)$$

### Autoevaluación

1. Enuncia las dos reglas de oro y di cuándo NO aplica la segunda.
2. ¿Por qué se llama "virtual" a la tierra virtual?
3. Inversor con $R_1=4.7$ kΩ y $R_f=68$ kΩ: ganancia, $Z_{in}$ y $R_{comp}$.
4. Diseña un no inversor de ganancia exacta 25 con $R_1=2$ kΩ.
5. Sumador con $R_f=100$ kΩ, $R_1=10$ kΩ, $R_2=20$ kΩ, $R_3=50$ kΩ y entradas de
   0.5 V, 1 V y 2 V: ¿cuál es $v_o$?
6. Un 741 (GBW = 1 MHz, SR = 0.5 V/µs) en un no inversor de ganancia 50. (a)
   ¿Cuál es el ancho de banda de pequeña señal? (b) Con salida de 8 V pico, ¿cuál
   es la frecuencia máxima sin distorsión por slew rate? (c) ¿Cuál manda?
7. ¿Por qué el integrador ideal se satura y cómo se arregla?
8. Un Schmitt trigger inversor con $V_{sat}=\pm13$ V, $R_1=100$ kΩ, $R_2=10$ kΩ.
   Calcula $V_{UTP}$, $V_{LTP}$ y la histéresis.
9. ¿Por qué un amplificador de instrumentación es mejor que un restador simple
   para leer una galga extensométrica?
10. Tienes un fotodiodo que da 500 nA a plena luz y quieres 2.5 V de salida.
    Diseña el circuito y di qué AO usarías y por qué.
11. Un no inversor de ganancia 200 con un LM741 ($V_{OS}$ máx = 6 mV): ¿cuánto
    error DC hay en la salida con entrada cero? ¿Es aceptable si mides 0–5 V?
12. Muestreas un sensor a 500 Hz con el ADC de un micro. ¿Qué filtro pones y por
    qué?

<details><summary><b>Respuestas</b></summary>

1. **R1:** no entra corriente por las entradas ($i_+=i_-=0$). **R2:** las dos
   entradas quedan al mismo voltaje ($v_+=v_-$). La R2 **no aplica** sin
   realimentación negativa: comparadores, Schmitt trigger (realimentación
   positiva) y cualquier circuito saturado.
2. Porque está a **0 V** como una tierra, pero **no hay conexión física** a
   tierra: no puede absorber corriente hacia ella. Toda la corriente que llega
   debe irse por la realimentación.
3. $A_v = -68/4.7 = \mathbf{-14.47}$. $Z_{in}=\mathbf{4.7\ k\Omega}$.
   $R_{comp}=4.7\text{k}\parallel68\text{k} = \mathbf{4.40\ k\Omega}$ → 4.3 kΩ.
4. $1+R_f/2\text{k} = 25 \Rightarrow R_f = 24\times2\text{k} = \mathbf{48\ k\Omega}$
   (comercial: 47 kΩ, que da $A_v=24.5$; o 47 kΩ + 1 kΩ en serie).
5. $v_o = -100\left(\frac{0.5}{10}+\frac{1}{20}+\frac{2}{50}\right) =
   -100(0.05+0.05+0.04) = \mathbf{-14\ V}$. ⚠️ **Con ±15 V de alimentación, el AO
   satura en ~±13 V: la salida se recorta.** Hay que bajar $R_f$ o las entradas.
6. (a) $BW = 1\ \text{MHz}/50 = \mathbf{20\ kHz}$.
   (b) $f_{max} = 0.5\times10^6/(2\pi\times8) = \mathbf{9.95\ kHz}$.
   (c) **Manda el slew rate** (9.95 kHz < 20 kHz): a 15 kHz con 8 V de salida
   verías una onda triangular, no una senoidal. Con un TL081 el límite subiría a
   259 kHz y entonces mandaría el GBW.
7. Porque a DC el capacitor es un circuito abierto ⟹ ganancia infinita, y el
   offset ($V_{OS}$) y las corrientes de polarización se integran indefinidamente
   hasta saturar. **Se arregla** con una resistencia $R_f \ge 10R$ en paralelo
   con $C$, que limita la ganancia DC a $-R_f/R$ y fija $f_c = 1/(2\pi R_fC)$.
8. $V_{UTP} = +13\dfrac{10}{110} = \mathbf{+1.18\ V}$;
   $V_{LTP} = \mathbf{-1.18\ V}$; histéresis $V_H = \mathbf{2.36\ V}$.
9. Porque (a) tiene $Z_{in}$ altísima y **balanceada** en ambas entradas, así que
   no carga el puente ni lo desbalancea; (b) su CMRR de 100–130 dB no depende del
   apareamiento de resistencias externas, mientras que el restador con
   resistencias al ±1 % apenas alcanza ~46 dB; (c) la ganancia se ajusta con
   **una sola** resistencia. Con una señal de 2.5 mV sobre un modo común de
   2.5 V, el restador simple sería inservible.
10. **Convertidor I→V (transimpedancia):**
    $R_f = 2.5\ \text{V}/500\ \text{nA} = \mathbf{5\ M\Omega}$.
    **AO de entrada JFET o CMOS** (TL081, OPA2340, LMC6482): con un 741, la
    $I_B$ de 80 nA sería el **16 %** de la señal de 500 nA — un error inaceptable.
    Con $I_B$ de 30 pA, el error es del 0.006 %. Añade un capacitor de ~1 pF en
    paralelo con $R_f$ para evitar oscilación.
11. $V_{o(error)} = 6\ \text{mV}\times200 = \mathbf{1.2\ V}$. Sobre un rango de
    0–5 V eso es un **24 % de error**: **inaceptable**. Soluciones: ajustar el
    offset con el potenciómetro de los pines 1-5, usar un OP07
    ($25\ \mu\text{V}\times200 = 5$ mV, 0.1 %), o repartir la ganancia y quitar
    el DC entre etapas con un acoplamiento capacitivo (si la señal no es DC).
12. Un **pasa bajas antialiasing** (Sallen-Key de 2º orden) con
    $f_c\approx100$ Hz ($\approx f_s/5$). **Por qué:** el teorema de Nyquist
    exige que no haya contenido arriba de $f_s/2 = 250$ Hz; si lo hay, esas
    frecuencias se "doblan" y aparecen como señales falsas de baja frecuencia
    (*aliasing*) que **ya no se pueden eliminar por software**. Un ejemplo:
    ruido de 480 Hz aparecería como una señal falsa de 20 Hz.
</details>

---

**Anterior:** [← 06 · Unidad 3c](06-u3-multietapa-diferencial-opto.md) ·
**Siguiente:** [08 · Formulario completo →](08-formulario.md)
