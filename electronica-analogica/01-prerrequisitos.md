# 01 · Prerrequisitos explicados desde cero

> **Por qué existe este archivo.** Los libros de electrónica asumen que
> recuerdas perfectamente Análisis de Circuitos, Cálculo y Ecuaciones
> Diferenciales. Aquí no se asume nada: cada herramienta que usarás en el curso
> está reconstruida desde el principio, con la razón de por qué la necesitas.
> Si algo ya lo dominas, sáltalo — pero **no te saltes las secciones 1, 8, 9 y
> 11**, que son las que tumban gente en el primer parcial.

**Contenido**
1. [La notación de mayúsculas y minúsculas](#1-la-notación-que-tumba-gente-mayúsculas-y-minúsculas)
2. [Unidades, prefijos y valores comerciales](#2-unidades-prefijos-y-valores-comerciales)
3. [Ohm, Kirchhoff y divisores](#3-ohm-kirchhoff-y-divisores)
4. [Thévenin y Norton](#4-thévenin-y-norton)
5. [Superposición (y por qué se rompe aquí)](#5-superposición-y-por-qué-se-rompe-aquí)
6. [Señales: pico, pico-pico, promedio y RMS](#6-señales-pico-pico-pico-promedio-y-rms)
7. [Capacitor e inductor: DC vs AC](#7-capacitor-e-inductor-el-truco-más-usado-del-curso)
8. [Fasores e impedancia](#8-fasores-e-impedancia-compleja)
9. [Decibeles, frecuencia de corte y Bode](#9-decibeles-frecuencia-de-corte-y-diagramas-de-bode)
10. [Transitorios RC](#10-transitorios-rc-la-ed-de-primer-orden)
11. [Linealización: el corazón del curso](#11-linealización-el-corazón-de-toda-la-materia)
12. [Impedancia de entrada, de salida y efecto de carga](#12-impedancia-de-entrada-de-salida-y-efecto-de-carga)
13. [Fuentes dependientes](#13-fuentes-dependientes-controladas)

---

## 1. La notación que tumba gente: mayúsculas y minúsculas

En Análisis de Circuitos, $V$ era simplemente "voltaje". En Electrónica
Analógica hay **tres voltajes distintos conviviendo en el mismo nodo**, y la
convención de mayúsculas/minúsculas es la única forma de distinguirlos. Esto **no
es un detalle de estilo**: si te equivocas, mezclas el análisis DC con el AC y el
resultado no significa nada.

| Símbolo | Letra | Subíndice | Significa | Ejemplo |
|---|---|---|---|---|
| $V_{CE}$ | Mayúscula | Mayúscula | Valor **DC** (de polarización, el punto Q) | 6.2 V |
| $v_{ce}$ | minúscula | minúscula | Sólo la **señal AC** (varía, promedio cero) | $0.5\sin\omega t$ V |
| $v_{CE}$ | minúscula | Mayúscula | Valor **instantáneo total** = DC + AC | $6.2 + 0.5\sin\omega t$ V |
| $V_{ce}$ | Mayúscula | minúscula | Valor **eficaz (RMS) de la señal AC** | 0.354 V |

**Relación fundamental:**

$$v_{CE}(t) = V_{CE} + v_{ce}(t)$$

Léelo como: *"lo que mediría un osciloscopio en acoplamiento DC = lo que mide un
multímetro en DC + lo que mediría el osciloscopio en acoplamiento AC."*

Y una segunda convención, de subíndices:

- **Dos letras distintas** = voltaje **entre dos terminales del dispositivo**:
  $V_{CE}$ = del colector al emisor, $V_{BE}$ = de la base al emisor,
  $V_{GS}$ = de compuerta a fuente.
- **Letra repetida** = voltaje de **la fuente de alimentación** referido a
  tierra: $V_{CC}$ (alimentación del colector), $V_{EE}$ (del emisor),
  $V_{DD}$ (del drenaje, en FET), $V_{SS}$.

> **Mini-ejercicio de calentamiento.** Un multímetro en DC marca 6.2 V en el
> colector respecto al emisor, y el osciloscopio en AC muestra una senoidal de
> 1.4 V pico a pico. Escribe $V_{CE}$, $v_{ce}(t)$ y $v_{CE}(t)$.
>
> <details><summary>Respuesta</summary>
>
> $V_{CE} = 6.2$ V. $v_{ce}(t) = 0.7\sin(\omega t)$ V (la mitad del pico a pico
> es el pico). $v_{CE}(t) = 6.2 + 0.7\sin(\omega t)$ V, que oscila entre 5.5 V y
> 6.9 V.
> </details>

---

## 2. Unidades, prefijos y valores comerciales

**Prefijos que usarás todo el semestre:**

| Prefijo | Símbolo | Factor | Se usa para |
|---|---|---|---|
| mega | M | $10^{6}$ | Resistencias ($1\,\text{M}\Omega$), frecuencia (MHz) |
| kilo | k | $10^{3}$ | Resistencias ($4.7\,\text{k}\Omega$), frecuencia (kHz) |
| mili | m | $10^{-3}$ | Corriente (mA), voltaje (mV) |
| micro | µ | $10^{-6}$ | Capacitores (µF), corriente (µA), tiempo (µs) |
| nano | n | $10^{-9}$ | Capacitores (nF), tiempo (ns) |
| pico | p | $10^{-12}$ | Capacitores (pF), capacitancias parásitas |

**Truco de cálculo que te ahorra errores:** volts sobre kiloohms da
**miliamperes** directamente.

$$\frac{\text{V}}{\text{k}\Omega} = \text{mA} \qquad
\frac{\text{V}}{\text{M}\Omega} = \mu\text{A} \qquad
\text{mA} \times \text{k}\Omega = \text{V}$$

Ejemplo: $\dfrac{10\ \text{V}}{4.7\ \text{k}\Omega} = 2.13$ mA. Sin convertir a
ohms ni a amperes. Úsalo siempre.

**Valores comerciales.** No existe una resistencia de 3 174 Ω. Las resistencias
vienen en la serie **E12** (tolerancia ±10 %) o **E24** (±5 %):

> **E12:** 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 (× potencias de 10)

Si tu diseño pide 3.17 kΩ, usas 3.3 kΩ y **recalculas** con ese valor. Ese
recálculo es parte del diseño, no un descuido. (Aquí es donde entra lo que viste
en **Estadística y control de calidad**: una resistencia de 3.3 kΩ ±5 % está
realmente entre 3.135 y 3.465 kΩ, y tu circuito debe funcionar en todo ese rango.)

**Código de colores (4 bandas):** banda 1 = primer dígito, banda 2 = segundo
dígito, banda 3 = multiplicador (número de ceros), banda 4 = tolerancia.

| Color | Dígito | Color | Dígito |
|---|---|---|---|
| Negro | 0 | Verde | 5 |
| Café | 1 | Azul | 6 |
| Rojo | 2 | Violeta | 7 |
| Naranja | 3 | Gris | 8 |
| Amarillo | 4 | Blanco | 9 |

Tolerancia: dorado = ±5 %, plateado = ±10 %, café = ±1 %.
Ejemplo: café-negro-naranja-dorado = 1, 0, ×10³ = **10 kΩ ±5 %**.

**Capacitores cerámicos** usan código de 3 cifras en pF:
`104` = 10 × 10⁴ pF = 100 000 pF = 100 nF = 0.1 µF.

---

## 3. Ohm, Kirchhoff y divisores

### Ley de Ohm
$$V = IR \qquad I = \frac{V}{R} \qquad R = \frac{V}{I} \qquad P = VI = I^2R = \frac{V^2}{R}$$

La potencia importa **físicamente**: una resistencia de 1/4 W que disipa 0.4 W se
quema. Siempre verifica $P$ al terminar un diseño.

### Ley de corrientes de Kirchhoff (LCK)
> La suma de corrientes que entran a un nodo es igual a la suma de las que salen.

$$\sum I_\text{entra} = \sum I_\text{sale}$$

Esta ley te da directamente la relación más importante del BJT:
$I_E = I_C + I_B$.

### Ley de voltajes de Kirchhoff (LVK)
> La suma algebraica de voltajes en una malla cerrada es cero.

$$\sum V = 0$$

De aquí sale toda la polarización: recorres la malla base-emisor y obtienes
$V_{CC} = I_B R_B + V_{BE} + I_E R_E$.

### Divisor de voltaje

Para dos resistencias **en serie** (y sólo si no hay corriente saliendo por el
punto medio):

$$V_2 = V_\text{ent}\,\frac{R_2}{R_1 + R_2}$$

```
 V_ent ──[ R1 ]──┬──[ R2 ]── GND
                 │
                 └── V_2
```

> **La trampa.** Si conectas una carga $R_L$ en el punto medio, la fórmula deja
> de valer: ahora es $R_2 \parallel R_L$ en lugar de $R_2$. Por eso en la
> polarización por divisor de voltaje del BJT hay que analizar con Thévenin
> cuando $\beta R_E$ **no** es mucho mayor que $R_2$.

### Divisor de corriente

Para dos resistencias **en paralelo**:

$$I_1 = I_\text{total}\,\frac{R_2}{R_1 + R_2}$$

(Ojo: la corriente en $R_1$ lleva $R_2$ arriba. Es "cruzado" respecto al divisor
de voltaje.)

### Paralelo
$$R_\text{eq} = \frac{R_1 R_2}{R_1 + R_2} \qquad\text{(dos resistencias)}$$
$$\frac{1}{R_\text{eq}} = \frac{1}{R_1}+\frac{1}{R_2}+\dots \qquad\text{(n resistencias)}$$

Notación abreviada: $R_1 \parallel R_2$. Se lee "$R_1$ en paralelo con $R_2$".

**Atajos mentales:** $R \parallel R = R/2$. $R \parallel 10R \approx 0.91R$.
Si una resistencia es 10 veces mayor que la otra, el paralelo es
aproximadamente la menor (error < 10 %).

---

## 4. Thévenin y Norton

**Teorema de Thévenin:** cualquier red lineal de dos terminales se puede
sustituir por **una fuente de voltaje $V_{TH}$ en serie con una resistencia
$R_{TH}$**, sin que la carga note la diferencia.

**Cómo se calcula:**
1. $V_{TH}$ = voltaje entre las dos terminales **con la carga desconectada**
   (voltaje de circuito abierto).
2. $R_{TH}$ = resistencia vista desde las terminales **apagando todas las fuentes
   independientes**: fuentes de voltaje → cortocircuito; fuentes de corriente →
   circuito abierto.

**Teorema de Norton:** lo mismo pero con **fuente de corriente $I_N$ en paralelo
con $R_N$**, donde $I_N = V_{TH}/R_{TH}$ y $R_N = R_{TH}$.

### Por qué te importa AHORA

El uso número uno de Thévenin en este curso es la **polarización por divisor de
voltaje del BJT**:

```
      V_CC
       │
      [R1]
       │
       ├────── a la base del transistor
       │
      [R2]
       │
      GND
```

Thévenizando lo que ve la base:

$$V_{TH} = V_{CC}\,\frac{R_2}{R_1+R_2} \qquad\qquad R_{TH} = R_1 \parallel R_2 = \frac{R_1R_2}{R_1+R_2}$$

($R_{TH}$ es el paralelo porque, al apagar $V_{CC}$, su terminal queda a tierra y
$R_1$ queda en paralelo con $R_2$.)

Con eso, el circuito de base se reduce a una sola malla y sale $I_B$ de
inmediato. **Este cálculo lo vas a hacer decenas de veces en el semestre.**

> **Ejemplo numérico.** $V_{CC} = 12$ V, $R_1 = 47$ kΩ, $R_2 = 10$ kΩ.
> $$V_{TH} = 12\cdot\frac{10}{57} = 2.105\ \text{V}, \qquad R_{TH} = \frac{47\cdot10}{57} = 8.246\ \text{k}\Omega$$

---

## 5. Superposición (y por qué se rompe aquí)

**Principio de superposición (circuitos lineales):** con varias fuentes
independientes, la respuesta total es la suma de las respuestas a cada fuente
actuando sola (las demás apagadas).

**Aquí está el matiz que cambia todo:** un diodo o un transistor **no es lineal**,
así que superposición **no aplica** al dispositivo. Sin embargo, sí usamos algo
que se le parece mucho y que es la técnica maestra del curso:

> **Superposición DC/AC:** analizamos el circuito dos veces —una con sólo las
> fuentes de DC (apagando la señal) y otra con sólo la señal (apagando las
> fuentes de DC)— y sumamos. Esto **es legítimo** no por linealidad del
> dispositivo, sino porque en el segundo paso sustituimos el dispositivo por un
> **modelo lineal equivalente válido alrededor del punto Q** (ver §11).

Las dos reglas prácticas que salen de ahí, y que usarás en cada amplificador:

**Circuito equivalente DC:**
- Capacitores → **circuito abierto** (un capacitor no deja pasar DC en régimen
  permanente).
- Inductores → cortocircuito.
- Fuentes de señal AC → cortocircuito (se apagan).

**Circuito equivalente AC:**
- Capacitores de acoplamiento y de derivación (bypass) → **cortocircuito** (se
  eligen suficientemente grandes para que su reactancia sea despreciable a la
  frecuencia de trabajo).
- Fuentes de DC ($V_{CC}$) → **cortocircuito a tierra**. Esto sorprende, pero es
  correcto: una fuente ideal de DC tiene voltaje constante, es decir **variación
  cero**, y para la señal "variación cero" es exactamente lo mismo que tierra.
  Consecuencia práctica: $R_C$, que en DC va a $V_{CC}$, en AC queda conectada a
  tierra, así que aparece **en paralelo** con $R_L$.

> **Este último punto es el error #1 en el examen de la Unidad 3.** En AC,
> $R_C \parallel R_L$, siempre.

---

## 6. Señales: pico, pico-pico, promedio y RMS

Para una senoidal $v(t) = V_m \sin(\omega t)$, con $\omega = 2\pi f$:

| Medida | Fórmula | Qué significa |
|---|---|---|
| Pico | $V_m$ | Máximo valor |
| Pico a pico | $V_{pp} = 2V_m$ | Lo que ves en el osciloscopio de cresta a valle |
| Promedio | $V_{prom} = 0$ | Componente DC de una senoidal pura |
| **Eficaz (RMS)** | $V_{rms} = \dfrac{V_m}{\sqrt2} \approx 0.707\,V_m$ | El DC equivalente en calentamiento |

### De dónde salen (con el Cálculo Integral que ya cursaste)

**Valor promedio** = valor medio de la función en un periodo:
$$V_{prom} = \frac{1}{T}\int_0^T v(t)\,dt$$

**Valor eficaz (RMS = Root Mean Square)** = raíz de la media del cuadrado:
$$V_{rms} = \sqrt{\frac{1}{T}\int_0^T v^2(t)\,dt}$$

Para la senoidal: $\frac{1}{T}\int_0^T V_m^2\sin^2(\omega t)dt = \frac{V_m^2}{2}$
(porque el promedio de $\sin^2$ es $\tfrac12$), y la raíz da $V_m/\sqrt2$.

**Por qué RMS y no promedio:** la potencia disipada es $P = v^2/R$. El valor RMS
está *definido* para que $P_{prom} = V_{rms}^2/R$. Un multímetro en AC te da RMS.

### Tabla que necesitarás en la Unidad 2

| Forma de onda | $V_{prom}$ (= $V_{DC}$) | $V_{rms}$ |
|---|---|---|
| Senoidal completa | $0$ | $V_m/\sqrt2 = 0.707V_m$ |
| Senoidal rectificada **media onda** | $V_m/\pi = 0.318V_m$ | $V_m/2 = 0.5V_m$ |
| Senoidal rectificada **onda completa** | $2V_m/\pi = 0.636V_m$ | $V_m/\sqrt2 = 0.707V_m$ |
| Cuadrada simétrica | $0$ | $V_m$ |
| Triangular | $0$ | $V_m/\sqrt3 = 0.577V_m$ |

**Deducción del $2V_m/\pi$** (la vas a necesitar): en onda completa la señal es
$|V_m\sin\theta|$ con periodo $\pi$:
$$V_{prom} = \frac{1}{\pi}\int_0^{\pi}V_m\sin\theta\,d\theta = \frac{V_m}{\pi}\big[-\cos\theta\big]_0^{\pi} = \frac{V_m}{\pi}(1+1) = \frac{2V_m}{\pi}$$

> **Ojo con la línea eléctrica.** El tomacorriente de tu casa da **127 V RMS**,
> no 127 V pico. El pico real es $127\sqrt2 = 179.6$ V. Este dato te va a
> importar al calcular el PIV de los diodos de tu fuente.

---

## 7. Capacitor e inductor: el truco más usado del curso

| | Capacitor | Inductor |
|---|---|---|
| Relación $i$–$v$ | $i = C\dfrac{dv}{dt}$ | $v = L\dfrac{di}{dt}$ |
| **En DC** (régimen permanente) | $dv/dt = 0 \Rightarrow i = 0$ → **circuito ABIERTO** | $di/dt = 0 \Rightarrow v = 0$ → **cortocircuito** |
| Reactancia | $X_C = \dfrac{1}{2\pi fC}$ | $X_L = 2\pi fL$ |
| A frecuencia alta | $X_C \to 0$ → **cortocircuito** | $X_L\to\infty$ → abierto |
| A frecuencia baja | $X_C\to\infty$ → abierto | $X_L\to 0$ → corto |
| Energía | $E = \tfrac12 CV^2$ | $E = \tfrac12 LI^2$ |

**Consecuencia directa que usarás cada semana:**

> Un **capacitor de acoplamiento** entre etapas bloquea el DC (impide que la
> polarización de una etapa se meta a la otra) y deja pasar la señal. Por eso en
> el análisis DC lo abres y en el AC lo cortocircuitas.

**Cómo se elige el capacitor de acoplamiento.** Se pide que su reactancia sea
despreciable frente a la resistencia que ve, típicamente $X_C \le R/10$ a la
frecuencia mínima de trabajo:

$$C \ge \frac{10}{2\pi f_{min}R}$$

Ejemplo: si $f_{min} = 20$ Hz y $R = 2\ \text{k}\Omega$:
$C \ge \frac{10}{2\pi(20)(2000)} = 39.8\ \mu\text{F}$ → usas 47 µF.

> **Los electrolíticos tienen polaridad.** Si lo conectas al revés, explota
> (literalmente). La banda marcada es el negativo. En acoplamiento, el positivo
> va del lado con mayor voltaje DC.

---

## 8. Fasores e impedancia compleja

Cuando todas las señales son senoidales de la **misma frecuencia**, resolver
ecuaciones diferenciales es innecesario: se sustituyen por álgebra de números
complejos.

**Fasor:** $v(t) = V_m\cos(\omega t + \phi) \;\longleftrightarrow\; \mathbf{V} = V_m\angle\phi$

**Impedancia:** el equivalente complejo de la resistencia, $\mathbf{Z} = \mathbf{V}/\mathbf{I}$, en ohms.

| Elemento | Impedancia | Forma polar | Interpretación |
|---|---|---|---|
| Resistencia | $Z_R = R$ | $R\angle 0°$ | $v$ e $i$ en fase |
| Capacitor | $Z_C = \dfrac{1}{j\omega C} = -j\dfrac{1}{\omega C}$ | $X_C\angle{-90°}$ | la corriente **adelanta** 90° |
| Inductor | $Z_L = j\omega L$ | $X_L\angle{+90°}$ | la corriente **atrasa** 90° |

Con impedancias valen **exactamente las mismas reglas** que con resistencias:
serie se suman, paralelo es producto sobre suma, Thévenin funciona, y el divisor
de voltaje es:

$$\mathbf{V}_\text{sal} = \mathbf{V}_\text{ent}\frac{\mathbf{Z}_2}{\mathbf{Z}_1+\mathbf{Z}_2}$$

**Regla mnemotécnica:** ELI the ICE man. En el **L** (inductor), **E** (voltaje)
va antes que **I**. En el **C**, la **I** va antes que la **E**.

---

## 9. Decibeles, frecuencia de corte y diagramas de Bode

### Ganancia

$$A_v = \frac{v_\text{salida}}{v_\text{entrada}} \qquad A_i = \frac{i_\text{sal}}{i_\text{ent}} \qquad A_p = \frac{P_\text{sal}}{P_\text{ent}}$$

Un signo negativo en $A_v$ significa **inversión de fase** (180°), no que la
señal se haga pequeña. El amplificador emisor común y el AO inversor la invierten.

### Decibeles

$$A_v(\text{dB}) = 20\log_{10}|A_v| \qquad\qquad A_p(\text{dB}) = 10\log_{10}A_p$$

> **¿Por qué 20 para voltaje y 10 para potencia?** El dB se define sobre
> potencia. Como $P\propto V^2$, al meter el cuadrado dentro del logaritmo sale
> el factor 2: $10\log(V^2) = 20\log V$. No son dos definiciones, es una.

| Ganancia | dB | | Ganancia | dB |
|---|---|---|---|---|
| 1 | 0 | | 100 | 40 |
| $\sqrt2 = 1.414$ | +3 | | 1000 | 60 |
| 2 | +6 | | 0.707 | **−3** |
| 10 | 20 | | 0.5 | −6 |

**Ventaja:** en cascada, las ganancias se **multiplican**, pero en dB se
**suman**. $A_\text{total} = A_1 \cdot A_2 \cdot A_3$ ⟺ $A_\text{dB} = A_{1\text{dB}} + A_{2\text{dB}} + A_{3\text{dB}}$.

### Frecuencia de corte

Es la frecuencia a la que la ganancia cae a **0.707** de su valor máximo, o
equivalentemente **−3 dB**. ¿Por qué 0.707? Porque ahí la **potencia** cae a la
mitad ($0.707^2 = 0.5$). Por eso también se llama *frecuencia de media potencia*.

Para un filtro RC de primer orden:

$$\boxed{f_c = \frac{1}{2\pi RC}}$$

**Pasa bajas RC** (salida en el capacitor): deja pasar lo lento, atenúa lo rápido.
**Pasa altas RC** (salida en la resistencia): lo contrario.

```
 PASA BAJAS               PASA ALTAS
 in ─[R]─┬─ out           in ─||─┬─ out
        ===C                 C  [R]
         │                       │
        GND                     GND
```

### Ancho de banda

$$BW = f_H - f_L$$

donde $f_L$ es la frecuencia de corte inferior (la fijan los capacitores de
acoplamiento) y $f_H$ la superior (la fijan las capacitancias parásitas del
dispositivo).

### Diagrama de Bode

Es la gráfica de ganancia en dB contra frecuencia en escala logarítmica. La
aproximación asintótica es lo único que necesitas dibujar a mano:

- Antes de $f_c$: línea horizontal en la ganancia de banda media.
- Después de $f_c$: recta con pendiente **−20 dB/década** (por cada polo).
- En $f_c$ exactamente: la curva real está 3 dB abajo de la esquina.

```
 |A| dB
  40 ├────────────────╮
     │                 ╲   −20 dB/década
  20 │                  ╲
     │                   ╲
   0 └────────┴───────────┴──────── log f
             f_L          f_H
```

Una **década** es un factor de 10 en frecuencia; una **octava** es un factor de 2
(−6 dB/octava = −20 dB/década).

---

## 10. Transitorios RC (la ED de primer orden)

De **Ecuaciones Diferenciales** ya sabes resolver esto; aquí está la versión que
usarás.

Un capacitor $C$ cargándose a través de $R$ desde una fuente $V_f$, partiendo de
un valor inicial $V_0$:

$$RC\frac{dv_C}{dt} + v_C = V_f \;\Longrightarrow\; v_C(t) = V_f + (V_0 - V_f)e^{-t/\tau}, \qquad \tau = RC$$

| $t$ | $v_C$ alcanza |
|---|---|
| $1\tau$ | 63.2 % del cambio |
| $2\tau$ | 86.5 % |
| $3\tau$ | 95.0 % |
| $5\tau$ | **99.3 %** ≈ "ya llegó" |

**Dónde lo usas en este curso:**
- **Filtro de la fuente (U2):** entre picos de la onda rectificada, el capacitor
  se descarga a través de la carga con $\tau = R_L C$. Si $\tau \gg T$, la
  descarga es casi lineal, y de esa aproximación sale la fórmula de rizo.
- **Multivibrador con 555 (U4 extra):** los tiempos alto y bajo son cargas y
  descargas RC entre $\tfrac13 V_{CC}$ y $\tfrac23 V_{CC}$.
- **Circuito sujetador (clamper, U1):** el capacitor se carga al pico y sostiene
  ese nivel DC.

---

## 11. Linealización: el corazón de toda la materia

**Esta sección es la más importante del archivo.** Si la entiendes, el resto del
curso es aritmética.

### El problema

El diodo obedece $i_D = I_S\left(e^{v_D/nV_T}-1\right)$. Eso es una exponencial.
No puedes aplicarle Thévenin, ni superposición, ni fasores. Ninguna herramienta
de Análisis de Circuitos sirve con una exponencial.

### La solución: serie de Taylor

De **Cálculo Diferencial**: cerca de un punto $x_0$, cualquier función suave se
aproxima por su recta tangente:

$$f(x) \approx f(x_0) + f'(x_0)\,(x-x_0) + \underbrace{\frac{f''(x_0)}{2}(x-x_0)^2 + \cdots}_{\text{despreciable si } (x-x_0) \text{ es pequeño}}$$

Aplicado a un dispositivo, con $x_0$ = punto Q:

$$i_D \approx \underbrace{I_D}_{\text{DC (punto Q)}} + \underbrace{\left.\frac{di_D}{dv_D}\right|_Q \cdot v_d}_{\text{AC (lineal!)}}$$

El segundo término **es lineal en $v_d$**. Ese factor $\left.\frac{di}{dv}\right|_Q$
tiene unidades de siemens (1/ohm) y es una **conductancia**: la pendiente de la
curva en el punto Q.

### De ahí salen TODOS los parámetros de pequeña señal del curso

**Para el diodo** — deriva la ecuación de Shockley:
$$\frac{di_D}{dv_D} = \frac{I_S}{nV_T}e^{v_D/nV_T} = \frac{i_D}{nV_T} \approx \frac{I_D}{V_T}$$
Invirtiendo, la **resistencia dinámica**:
$$\boxed{r_d = \frac{V_T}{I_D} \approx \frac{26\ \text{mV}}{I_D}}$$

**Para el BJT** — misma idea en la unión base-emisor:
$$\boxed{r_e = \frac{26\ \text{mV}}{I_E}}$$

**Para el FET** — la curva es cuadrática, $I_D = k(V_{GS}-V_{th})^2$:
$$g_m = \frac{dI_D}{dV_{GS}} = 2k(V_{GS}-V_{th})$$

**Este es el motivo de que el punto Q lo sea todo.** $r_e$, $r_d$ y $g_m$
dependen del punto Q. Cambia la polarización y cambia la ganancia. **Sin DC no
hay AC.**

### La condición de validez: "pequeña señal"

La aproximación sólo vale si la señal es lo bastante pequeña para no salirse del
tramo donde la curva parece recta. Criterio práctico para el BJT:

$$v_{be(pico)} \lesssim 10\ \text{mV}$$

Si la excedes, aparece **distorsión** (la salida ya no es una senoidal limpia:
aparecen armónicos). Eso es exactamente lo que oyes como saturación en un
amplificador de guitarra.

```
   i_D                          Si la señal es GRANDE, la
    │        ╱ curva real       curva se aparta de la recta
    │      ╱                    → distorsión
    │    ╱ ╱ recta tangente
    │   ╱╱   (modelo lineal)
 I_D├──●  ← punto Q
    │ ╱│
    │╱ │
    └──┴──────────── v_D
      V_D
```

---

## 12. Impedancia de entrada, de salida y efecto de carga

Todo bloque de un sistema electrónico se modela como una caja con tres números:

```
        ┌───────────────┐
  ───┬──┤ Z_in          │
     │  │        Z_out  ├──┬───
  v_in  │   A_v·v_in ───┘  │
     │  └───────────────┘ v_out
```

- **$Z_{in}$**: la resistencia que el bloque le presenta a lo que lo alimenta.
- **$Z_{out}$**: la resistencia en serie que la fuente equivalente de salida
  (Thévenin) tiene.
- **$A_v$**: la ganancia **sin carga** (en vacío).

**Efecto de carga.** Cuando conectas una carga $R_L$, un divisor de voltaje
aparece automáticamente y la ganancia real baja:

$$A_{v,\text{real}} = A_v \cdot \frac{R_L}{R_L + Z_{out}}$$

Y del lado de la entrada, si la fuente tiene resistencia interna $R_S$:

$$v_{in} = v_S \cdot \frac{Z_{in}}{Z_{in}+R_S}$$

**Las dos reglas prácticas que resumen todo:**

| Objetivo | Requisito |
|---|---|
| Transferir **voltaje** (lo normal en señal) | $Z_{in}$ grande, $Z_{out}$ chica |
| Transferir **potencia máxima** (RF, audio de potencia) | $Z_{out} = Z_{in}$ (acoplamiento de impedancias) |

> **Por eso existen el seguidor emisor y el seguidor de voltaje con AO.** Tienen
> ganancia 1 (aparentemente inútil), pero $Z_{in}$ altísima y $Z_{out}$ bajísima:
> son **adaptadores de impedancia** (buffers). Su trabajo es evitar que la etapa
> siguiente "cargue" a la anterior.

---

## 13. Fuentes dependientes (controladas)

En Análisis de Circuitos veías fuentes **independientes** (una batería da 12 V
pase lo que pase). Los modelos de transistores usan fuentes **dependientes**: su
valor depende de otra variable del circuito. Se dibujan con **rombo**.

| Tipo | Símbolo | Ejemplo en el curso |
|---|---|---|
| Fuente de **corriente** controlada por **corriente** (CCCS) | $i = \beta i_b$ | Modelo del BJT con parámetros $h$ |
| Fuente de **corriente** controlada por **voltaje** (VCCS) | $i = g_m v_{gs}$ | Modelo del FET y del BJT ($g_m$) |
| Fuente de **voltaje** controlada por **voltaje** (VCVS) | $v = A_v v_{in}$ | Modelo del amplificador operacional |
| Fuente de **voltaje** controlada por **corriente** (CCVS) | $v = r_m i$ | Amplificador de transresistencia |

**Cómo se manejan al analizar:**
- LVK y LCK se aplican **igual** que siempre.
- **Al calcular $R_{TH}$ NO se apagan.** Sólo se apagan las fuentes
  independientes. Para hallar $R_{TH}$ con fuentes dependientes presentes, se
  usa el método de la **fuente de prueba**: inyectas $v_x$ en las terminales,
  calculas $i_x$, y $R_{TH} = v_x/i_x$.

Un transistor, en pequeña señal, **es literalmente una fuente dependiente con
unas resistencias alrededor**. Eso es todo lo que es. Cuando llegues al modelo
$\pi$ híbrido, recuerda esta frase.

---

## Autoevaluación de prerrequisitos

Si contestas estas 10 sin buscar, estás listo para la Unidad 1.

1. Escribe la diferencia entre $V_{CE}$, $v_{ce}$ y $v_{CE}$.
2. $V_{CC}=15$ V, $R_1=68$ kΩ, $R_2=12$ kΩ. Calcula $V_{TH}$ y $R_{TH}$.
3. Una senoidal de 12 V RMS: ¿cuál es su pico y su pico a pico?
4. Rectificada en onda completa, ¿cuánto marca un multímetro en DC?
5. En el equivalente **AC** de un amplificador, ¿a dónde va $V_{CC}$? ¿Y los
   capacitores de acoplamiento?
6. Una ganancia de 250, ¿cuántos dB son?
7. $R = 10$ kΩ, $C = 0.01$ µF. ¿Cuál es $f_c$? ¿Y $\tau$?
8. ¿Por qué la frecuencia de corte se define en 0.707 y no en 0.5?
9. Un amplificador con $A_v = 100$ (en vacío) y $Z_{out} = 2$ kΩ alimenta
   $R_L = 2$ kΩ. ¿Cuál es la ganancia real?
10. ¿Por qué NO se apagan las fuentes dependientes al calcular $R_{TH}$?

<details><summary><b>Respuestas</b></summary>

1. DC / sólo AC / instantáneo total (= DC + AC).
2. $V_{TH} = 15(12/80) = 2.25$ V; $R_{TH} = (68)(12)/80 = 10.2$ kΩ.
3. $V_m = 12\sqrt2 = 16.97$ V; $V_{pp} = 33.94$ V.
4. $V_{DC} = 2V_m/\pi = 0.636(16.97) = 10.79$ V.
5. $V_{CC}$ → cortocircuito a tierra. Capacitores → cortocircuito.
6. $20\log(250) = 47.96$ dB.
7. $f_c = 1/(2\pi\cdot10^4\cdot10^{-8}) = 1591.5$ Hz; $\tau = 100$ µs.
8. Porque en 0.707 de voltaje la **potencia** cae a la mitad ($0.707^2=0.5$), y
   el dB se define sobre potencia.
9. $100 \cdot \frac{2}{2+2} = 50$.
10. Porque su valor depende de una variable interna del circuito, no es una
    excitación externa; apagarla cambiaría la red que estás caracterizando.
</details>

---

**Anterior:** [← 00 · Plan de estudio](00-como-usar-y-plan.md) ·
**Siguiente:** [02 · Unidad 1 — Semiconductores y diodos →](02-u1-semiconductores-y-diodos.md)
