# 05 · Unidad 3b — Transistor de efecto de campo (FET)

**Competencia oficial:** *Analizar circuitos con transistores para evaluar su
funcionamiento; diseñar redes de polarización; seleccionar los transistores
considerando sus valores nominales.* (subtemas 3.2.1 a 3.2.3)

**Contenido**
1. [La diferencia fundamental con el BJT](#1-la-diferencia-fundamental-con-el-bjt)
2. [JFET: construcción y funcionamiento](#2-jfet-construcción-y-funcionamiento-tema-321)
3. [La ecuación de Shockley del FET](#3-la-ecuación-de-shockley-del-fet)
4. [MOSFET de deplexión](#4-mosfet-de-deplexión-tipo-d)
5. [MOSFET de enriquecimiento](#5-mosfet-de-enriquecimiento-tipo-e--el-más-importante)
6. [Circuitos de polarización](#6-circuitos-de-polarización-tema-322)
7. [Pequeña señal: la transconductancia](#7-pequeña-señal-la-transconductancia-g_m)
8. [Configuraciones de amplificador](#8-configuraciones-de-amplificador)
9. [MOSFET de potencia como interruptor](#9-mosfet-de-potencia-como-interruptor)
10. [CMOS: puente con Electrónica Digital](#10-cmos-el-puente-con-electrónica-digital)
11. [Hojas de datos y pruebas](#11-hojas-de-datos-y-pruebas-tema-323)
12. [Resumen y autoevaluación](#12-resumen-de-la-unidad-3b)

---

## 1. La diferencia fundamental con el BJT

| | **BJT** | **FET** |
|---|---|---|
| Se controla con | **Corriente** ($I_B$) | **Voltaje** ($V_{GS}$) |
| Corriente de control | µA a mA | **Prácticamente cero** (pA) |
| Impedancia de entrada | Media (kΩ) | **Altísima** ($10^{9}$–$10^{15}\ \Omega$) |
| Portadores | Electrones **y** huecos (**bi**polar) | Sólo mayoritarios (**uni**polar) |
| Ecuación de transferencia | Exponencial | **Cuadrática** |
| Ganancia de voltaje | Alta | **Menor** |
| Ruido | Mayor | **Menor** |
| Coef. térmico de la corriente | **Positivo** (peligro de embalamiento) | **Negativo** ⟹ se autoprotege y se puede paralelizar |
| Área en un chip | Mayor | **Menor** ⟹ por eso los CI son CMOS |
| Simetría D-S | No aplica | Casi simétrico |

**En una frase:** el BJT es una **fuente de corriente controlada por corriente**;
el FET es una **fuente de corriente controlada por voltaje**. Y como la compuerta
está aislada (o polarizada en inversa), **no consume corriente de la señal**.

> **Por qué importa en Mecatrónica.** El coeficiente térmico negativo (si sube la
> temperatura, $R_{DS(on)}$ sube e $I_D$ baja) permite conectar MOSFETs en
> paralelo sin resistencias de balanceo, y hace prácticamente imposible el
> embalamiento térmico. Por eso **todos** los drivers de motor, puentes H e
> inversores modernos usan MOSFET o IGBT, no BJT.

---

## 2. JFET: construcción y funcionamiento (tema 3.2.1)

### 2.1 Estructura

```
   JFET canal N
                    D (drenaje / drain)
                    │
              ┌─────┴─────┐
              │     N     │
       ┌──────┤           ├──────┐
   G ──┤  P+  │  CANAL    │  P+  ├── G   (las dos compuertas
       └──────┤           ├──────┘        están unidas)
              │     N     │
              └─────┬─────┘
                    │
                    S (fuente / source)
```

Un canal de material tipo N conecta el drenaje con la fuente. A los lados, dos
regiones P+ forman la **compuerta** (*gate*).

**Terminales:**
| Terminal | Nombre | Función |
|---|---|---|
| D | Drenaje (*Drain*) | Por donde salen los portadores |
| S | Fuente (*Source*) | Por donde entran |
| G | Compuerta (*Gate*) | Controla el ancho del canal |

### 2.2 Cómo funciona

**Con $V_{GS}=0$:** el canal está completamente abierto. Al aplicar $V_{DS}$,
circula la corriente máxima: **$I_{DSS}$** (*Drain to Source current with gate
Shorted*).

**Con $V_{GS}$ negativo:** la unión compuerta-canal queda en **polarización
inversa**, su zona de deplexión se ensancha, **invade el canal y lo estrangula**.
Menos canal ⟹ menos corriente.

```
   V_GS = 0                V_GS = −2 V              V_GS = V_P (= −4 V)
   ┌────────────┐          ┌────────────┐           ┌────────────┐
   │▒▒▒▒▒▒▒▒▒▒▒▒│          │▒▒▒▒▒▒▒▒▒▒▒▒│           │▒▒▒▒▒▒▒▒▒▒▒▒│
   │            │          │▒▒        ▒▒│           │▒▒▒▒▒▒▒▒▒▒▒▒│
   │   CANAL    │          │  CANAL     │           │  CANAL     │
   │   ancho    │          │  estrecho  │           │  CERRADO   │
   │            │          │▒▒        ▒▒│           │▒▒▒▒▒▒▒▒▒▒▒▒│
   │▒▒▒▒▒▒▒▒▒▒▒▒│          │▒▒▒▒▒▒▒▒▒▒▒▒│           │▒▒▒▒▒▒▒▒▒▒▒▒│
   └────────────┘          └────────────┘           └────────────┘
     I_D = I_DSS            I_D intermedia            I_D = 0
   ▒ = zona de deplexión
```

**El punto crítico:** la compuerta **siempre trabaja en inversa**, por eso
$I_G \approx 0$ y la impedancia de entrada es enorme ($10^9\ \Omega$).

> ⚠️ **Nunca polarices la compuerta de un JFET en directa** ($V_{GS} > 0$ en
> canal N). Se convertiría en un diodo conduciendo y perderías toda la ventaja
> de impedancia (además de poder dañarlo).

### 2.3 Los dos parámetros que definen a un JFET

| Parámetro | Nombre | Significado |
|---|---|---|
| $I_{DSS}$ | Corriente de saturación de drenaje | $I_D$ máxima, cuando $V_{GS}=0$ |
| $V_P$ o $V_{GS(off)}$ | **Voltaje de estrangulamiento** (*pinch-off*) | $V_{GS}$ al que el canal se cierra e $I_D\approx0$ |

Para canal N, $V_P$ es **negativo** (típico −2 a −8 V). Para canal P, positivo.

### 2.4 Curva característica de salida

```
   I_D
    │  ┌───────────────────────  V_GS = 0     (I_DSS)
 I_DSS ╱
    │ │  ┌────────────────────  V_GS = −1 V
    │╱  ╱
    ││ │   ┌──────────────────  V_GS = −2 V
    ││╱  ╱
    │││ │    ┌────────────────  V_GS = −3 V
    └┴┴─┴────┴──────────────────────► V_DS
     │←→│
     región    REGIÓN DE SATURACIÓN (o de corriente constante)
     óhmica     ← aquí se amplifica
```

**Dos regiones, y hay que tenerlas clarísimas:**

| Región | Condición | Comportamiento | Uso |
|---|---|---|---|
| **Óhmica** (o de triodo) | $V_{DS} < \lvert V_P\rvert - \lvert V_{GS}\rvert$ | Se comporta como una **resistencia controlada por voltaje** | Interruptor, AGC, atenuador |
| **Saturación** (o activa) | $V_{DS} \ge \lvert V_P\rvert - \lvert V_{GS}\rvert$ | **Fuente de corriente** controlada por $V_{GS}$ | **Amplificador** |

> ### ⚠️ Trampa de vocabulario que confunde a todos
>
> **"Saturación" significa cosas OPUESTAS en BJT y en FET:**
> - En **BJT**, saturación = interruptor **cerrado**, $V_{CE}$ mínimo.
> - En **FET**, saturación = región **activa de amplificación**, corriente
>   constante.
>
> El equivalente del BJT saturado es el FET en región **óhmica**.

### 2.5 Curva de transferencia

Es la gráfica de $I_D$ contra $V_{GS}$, y es una **parábola**:

```
    I_D
     │
 I_DSS ●
     │  ╲
     │   ╲
     │     ╲
 I_DSS/4    ●  ← en V_GS = V_P/2
     │        ╲
     │          ╲
   0 └────────────●────────► V_GS
      V_P    V_P/2    0
```

**Tres puntos que memorizas y trazas la curva completa:**

| $V_{GS}$ | $I_D$ |
|---|---|
| 0 | $I_{DSS}$ |
| $V_P/2$ | $I_{DSS}/4$ |
| $V_P$ | 0 |

---

## 3. La ecuación de Shockley del FET

$$\boxed{\;I_D = I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2\;}$$

Válida en la **región de saturación** (activa).

> **Cuidado con los signos.** Para canal N, $V_{GS}$ y $V_P$ son **ambos
> negativos**, así que el cociente $V_{GS}/V_P$ es **positivo** y menor que 1.
> Sustituye los valores **con su signo**.

**Despejada para $V_{GS}$** (útil en diseño):

$$V_{GS} = V_P\left(1-\sqrt{\frac{I_D}{I_{DSS}}}\right)$$

> **Ejemplo.** $I_{DSS}=10$ mA, $V_P=-4$ V. ¿Cuánto vale $I_D$ con $V_{GS}=-1.5$ V?
> $$I_D = 10\left(1-\frac{-1.5}{-4}\right)^2 = 10(1-0.375)^2 = 10(0.625)^2 = 10(0.3906) = \mathbf{3.91\ mA}$$

**Comparación con el BJT:** el BJT es exponencial, el FET es cuadrático. La
cuadrática es más "suave", lo que se traduce en **menos ganancia** pero también en
**distorsión de segundo armónico**, que suena más agradable al oído. Es la razón
técnica de que los amplificadores de audio a válvulas y a FET tengan fama de
"sonido cálido".

---

## 4. MOSFET de deplexión (tipo D)

**MOSFET** = *Metal-Oxide-Semiconductor FET*. La diferencia clave con el JFET:
la compuerta está **aislada del canal por una capa de SiO₂** (dióxido de silicio,
el vidrio que crece solo sobre el silicio — ver [Unidad 1 §1.1](02-u1-semiconductores-y-diodos.md)).

```
              G
              │
        ┌─────┴─────┐
        │  METAL    │
        ├───────────┤
        │  SiO₂     │  ← aislante (¡corriente de compuerta = 0 absoluto!)
   ┌────┼───────────┼────┐
   │ N+ │  CANAL N  │ N+ │  ← el canal EXISTE físicamente (tipo D)
   │    └───────────┘    │
   │       SUSTRATO P    │
   └──────────┬──────────┘
        S     │      D            SS = sustrato (normalmente unido a S)
```

**Como el canal ya está fabricado, el MOSFET-D funciona en DOS modos:**

| $V_{GS}$ | Modo | Qué pasa |
|---|---|---|
| **Negativo** | **Deplexión** | Repele electrones del canal ⟹ lo empobrece ⟹ $I_D < I_{DSS}$ |
| $=0$ | — | $I_D = I_{DSS}$ |
| **Positivo** | **Enriquecimiento** | Atrae más electrones ⟹ $I_D > I_{DSS}$ |

**Ésta es su ventaja única:** es el **único FET que puede trabajar con
$V_{GS}=0$**, lo que permite polarizarlo con la compuerta simplemente conectada a
tierra (*polarización cero*), sin ningún divisor.

**Usa la misma ecuación de Shockley** que el JFET, pero ahora $V_{GS}$ puede ser
positivo:
$$I_D = I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2$$

---

## 5. MOSFET de enriquecimiento (tipo E) — **el más importante**

```
              G
              │
        ┌─────┴─────┐
        │  METAL    │
        ├───────────┤
        │  SiO₂     │
   ┌────┼───────────┼────┐
   │ N+ │           │ N+ │  ← NO hay canal; hay que CREARLO
   │    │  (nada)   │    │
   │       SUSTRATO P    │
   └──────────┬──────────┘
        S            D
```

**No hay canal de fábrica.** Con $V_{GS}=0$, entre D y S hay dos uniones PN
opuestas: **no conduce nada**.

**Cómo se crea el canal:** al aplicar $V_{GS}$ **positivo**, el campo eléctrico a
través del óxido repele huecos y **atrae electrones** del sustrato P hacia la
superficie. Cuando $V_{GS}$ supera el **voltaje de umbral $V_{GS(th)}$** (o
$V_T$, o $V_{th}$), se acumulan suficientes electrones para formar una **capa de
inversión**: un canal N inducido.

$$\boxed{\;I_D = k\,(V_{GS}-V_{GS(th)})^2\;} \qquad\text{para } V_{GS} > V_{GS(th)}$$

$$k = \frac{I_{D(on)}}{\left(V_{GS(on)}-V_{GS(th)}\right)^2} \qquad [\text{A/V}^2]$$

$k$ se calcula a partir de un punto de operación que el datasheet siempre da
(típicamente $I_{D(on)}$ a un $V_{GS(on)}$ dado).

> **Ejemplo.** Un 2N7000 especifica $I_{D(on)} = 75$ mA a $V_{GS}=4.5$ V, con
> $V_{GS(th)}=2.1$ V.
> $$k = \frac{0.075}{(4.5-2.1)^2} = \frac{0.075}{5.76} = 0.013\ \text{A/V}^2 = 13\ \text{mA/V}^2$$

### Símbolos (aprende a distinguirlos)

```
   MOSFET-E canal N        MOSFET-D canal N         JFET canal N
        D                        D                       D
        │                        │                       │
     ┌──┤                     ┌──┤                       │
  G ─┤  ├─ (SS)            G ─┤  ├─ (SS)          G ──┤◄─┤
     └──┤                     └──┤                       │
        │                        │                       │
        S                        S                       S
   línea del canal          línea del canal         línea continua,
   SEGMENTADA               CONTINUA                 flecha en la
   (canal inducido)         (canal fabricado)        compuerta
```

**Regla:** línea del canal **segmentada** = enriquecimiento (hay que crear el
canal). **Continua** = deplexión o JFET (el canal ya existe). La **flecha del
sustrato** apunta hacia adentro en canal N.

### Comparativa de curvas de transferencia

```
   I_D              I_D                  I_D
    │   JFET         │  MOSFET-D          │   MOSFET-E
I_DSS●╲              │      ╲│╱           │        ╱
    │  ╲          I_DSS ●───●             │       ╱
    │   ╲            │    ╲ │ ╲           │      ╱
    │    ╲           │     ╲│  ╲          │     ╱
  0 └──────●───► V_GS└──────●───►V_GS   0 └────●──────► V_GS
    V_P    0         V_P    0             V_GS(th)
   sólo V_GS<0     ambos signos          sólo V_GS>V_th
```

### Tabla maestra de los cinco FET

| Tipo | Canal existe sin $V_{GS}$ | $V_{GS}$ de trabajo | Ecuación | Uso principal |
|---|---|---|---|---|
| JFET canal N | Sí | $V_P < V_{GS} \le 0$ | Shockley | Amplificadores de bajo ruido, alta $Z_{in}$ |
| JFET canal P | Sí | $0 \le V_{GS} < V_P$ | Shockley | Complementario |
| MOSFET-D canal N | Sí | Cualquier signo | Shockley | Poco común |
| **MOSFET-E canal N** | **No** | $V_{GS} > V_{th} > 0$ | $k(V_{GS}-V_{th})^2$ | **Interruptores de potencia, CMOS, PWM** |
| MOSFET-E canal P | No | $V_{GS} < V_{th} < 0$ | Idem | Conmutación del lado alto |

---

## 6. Circuitos de polarización (tema 3.2.2)

El problema es el mismo que con el BJT: hallar el punto Q ($I_{DQ}$, $V_{GSQ}$,
$V_{DSQ}$). Pero ahora hay que resolver un **sistema de una ecuación cuadrática y
una recta**, lo que se puede hacer de dos formas: **gráfica** o **algebraica**
(ecuación de segundo grado).

### 6.1 Polarización fija (JFET)

```
        V_DD
         │
        [R_D]
         │
         ├──── V_D
         │D
    ┌────┤ G
   [R_G] │S
    │    │
   [−V_GG] ── GND
```

$$V_{GS} = -V_{GG} \qquad\text{(porque } I_G=0 \Rightarrow \text{no hay caída en } R_G)$$

Simple, pero **muy sensible a la dispersión de $I_{DSS}$ y $V_P$** entre unidades
(que en JFET es enorme, hasta 3:1). Casi no se usa.

### 6.2 Autopolarización (*self-bias*) — la típica del JFET

```
        V_DD
         │
        [R_D]
         │
         ├──── V_D
         │D
    ┌────┤ G
   [R_G] │S
   (1MΩ) ├────┬──── V_S
    │   [R_S] │
    │    │   ===C_S
   GND  GND  GND
```

$I_G = 0$ ⟹ no hay caída en $R_G$ ⟹ $V_G = 0$. Y como $V_S = I_DR_S$:

$$\boxed{V_{GS} = -I_D R_S}$$

**Elegantísimo:** el propio $I_D$ genera la polarización negativa que necesita.
Y **se autoestabiliza**: si $I_D$ sube, $V_{GS}$ se hace más negativo, y eso
reduce $I_D$. Realimentación negativa otra vez.

**Solución (dos métodos):**

**(a) Algebraico** — sustituye $V_{GS}=-I_DR_S$ en Shockley:
$$I_D = I_{DSS}\left(1+\frac{I_DR_S}{V_P}\right)^2$$
Desarrolla y resuelve la cuadrática. **Salen dos raíces: descarta la que dé
$V_{GS}$ fuera del rango $[V_P, 0]$ o $I_D > I_{DSS}$.**

**(b) Gráfico** — dibuja la curva de transferencia y encima la recta
$V_{GS}=-I_DR_S$ (que pasa por el origen). La intersección es el punto Q.

> ### Ejemplo resuelto completo
>
> **Datos:** $I_{DSS}=10$ mA, $V_P=-4$ V, $R_S=470\ \Omega$, $R_D=2.2$ kΩ,
> $R_G = 1$ MΩ, $V_{DD}=20$ V.
>
> **Sustituyendo:** $I_D = 0.01\left(1 - \frac{-470I_D}{-4}\right)^2 = 0.01(1-117.5\,I_D)^2$
>
> Desarrollando: $138.06\,I_D^2 - 3.35\,I_D + 0.01 = 0$
>
> $$I_D = \frac{3.35\pm\sqrt{11.2225-5.5225}}{276.13} = \frac{3.35\pm2.3875}{276.13}$$
>
> | Raíz | $I_D$ | $V_{GS}=-I_DR_S$ | ¿Válida? |
> |---|---|---|---|
> | 1 | 20.78 mA | −9.77 V | ✖ ($I_D>I_{DSS}$ y $V_{GS}<V_P$) |
> | 2 | **3.486 mA** | **−1.638 V** | ✔ |
>
> **Punto Q:** $I_{DQ}=3.49$ mA, $V_{GSQ}=-1.64$ V.
> $$V_S = 1.638\ \text{V}, \quad V_D = 20-3.486(2.2) = 12.33\ \text{V}, \quad \mathbf{V_{DS}=10.69\ V}$$
>
> **Verificación de región:** ¿$V_{DS} \ge |V_P|-|V_{GS}| = 4-1.64=2.36$ V?
> Sí, 10.69 > 2.36 ⟹ **región de saturación** ✔ (sirve para amplificar).

### 6.3 Polarización por divisor de voltaje — la mejor (y la única para MOSFET-E)

```
        V_DD
         │
    ┌────┴────┐
   [R1]      [R_D]
    │         │
    ├─────────┼── V_D
    │  G  D   │
    ├─────────┤
   [R2]      │S
    │         ├────┬── V_S
    │        [R_S]===C_S
   GND        │    │
             GND  GND
```

$$V_G = V_{DD}\frac{R_2}{R_1+R_2} \qquad\qquad \boxed{V_{GS} = V_G - I_DR_S}$$

**Ventaja:** $V_G$ es fijo, así que la recta de polarización ya no pasa por el
origen y **corta la curva en una zona más plana** ⟹ el punto Q depende mucho
menos de la dispersión del dispositivo.

**En MOSFET-E es obligatorio**, porque necesita $V_{GS}>V_{th}>0$: la
autopolarización (que da $V_{GS}$ negativo) es imposible.

> **Nota práctica:** como $I_G=0$, $R_1$ y $R_2$ pueden ser de **megaohms** sin
> afectar la polarización, lo que mantiene la impedancia de entrada altísima.
> Eso es imposible con un BJT.

> ### Ejemplo resuelto: MOSFET-E con divisor
>
> **Datos:** $V_{DD}=20$ V, $R_1=10$ MΩ, $R_2=2.2$ MΩ, $R_D=1$ kΩ,
> $R_S=330\ \Omega$, $V_{th}=2$ V, $k=10$ mA/V².
>
> $$V_G = 20\frac{2.2}{12.2} = 3.607\ \text{V}$$
> $$I_D = k(V_G - I_DR_S - V_{th})^2 = 0.01(1.607-330I_D)^2$$
> $$1089\,I_D^2 - 11.606\,I_D + 0.025824 = 0$$
>
> | Raíz | $I_D$ | $V_{GS}$ | ¿Válida? |
> |---|---|---|---|
> | 1 | 7.49 mA | 1.13 V | ✖ ($V_{GS}<V_{th}$: estaría en corte) |
> | 2 | **3.164 mA** | **2.563 V** | ✔ |
>
> $$V_S = 1.044\ \text{V},\quad V_D = 16.84\ \text{V},\quad \mathbf{V_{DS}=15.79\ V}$$
> **Verificación:** $V_{DS} \ge V_{GS}-V_{th} = 0.563$ V ✔ saturación.

### 6.4 Polarización por fuente de corriente (la mejor de todas)

Se sustituye $R_S$ por una **fuente de corriente** (típicamente un BJT). Entonces
$I_D$ queda fijada por el BJT y **no depende en absoluto** de $I_{DSS}$ ni de
$V_P$. Es lo que se usa dentro de los circuitos integrados.

### 6.5 Resumen de polarizaciones

| Método | $V_{GS}$ | Estabilidad | Válida para |
|---|---|---|---|
| Fija | $-V_{GG}$ | Mala | JFET, MOSFET-D |
| **Autopolarización** | $-I_DR_S$ | Buena | **JFET, MOSFET-D** |
| **Divisor de voltaje** | $V_G-I_DR_S$ | Muy buena | **Todos** (obligatoria en MOSFET-E) |
| Polarización cero | 0 | — | Sólo MOSFET-D |
| Fuente de corriente | — | Excelente | Todos (circuitos integrados) |

---

## 7. Pequeña señal: la transconductancia $g_m$

Igual que con el BJT, se linealiza en el punto Q ([01 §11](01-prerrequisitos.md)).
Aquí la derivada relevante es la de $I_D$ respecto a $V_{GS}$:

$$\boxed{g_m = \left.\frac{\partial I_D}{\partial V_{GS}}\right|_Q}\qquad [\text{siemens, S}]$$

**Se llama transconductancia** porque relaciona una corriente de salida con un
voltaje de entrada (de ahí "trans"). Es el parámetro central del FET, el
análogo del $\beta/r_e$ del BJT.

### Para JFET y MOSFET-D (derivando Shockley)

$$g_{m0} = \frac{2I_{DSS}}{|V_P|} \qquad\text{(valor máximo, en } V_{GS}=0)$$

$$\boxed{g_m = g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)} \qquad\text{o bien}\qquad g_m = \frac{2}{|V_P|}\sqrt{I_{DSS}\,I_D}$$

### Para MOSFET-E (derivando la cuadrática)

$$\boxed{g_m = 2k\,(V_{GS}-V_{th}) = 2\sqrt{k\,I_D}}$$

> **Lección de diseño:** $g_m \propto \sqrt{I_D}$ en el FET, mientras que en el
> BJT $g_m = I_C/26\text{mV} \propto I_D$ (lineal). **Por eso el BJT da mucha más
> ganancia a la misma corriente**, y por eso los amplificadores de precisión
> siguen usando BJT en las etapas críticas.

### Modelo de pequeña señal

```
   G ●───────────────────────● D
     │                       │
   (abierto:              ( ↓ g_m·v_gs )    [ r_d ]
    I_G = 0)                 │              (a menudo despreciable)
     │                       │
   S ●───────────────────────● S
```

Es aún más simple que el del BJT: **la entrada es un circuito abierto**.

$r_d$ (o $r_{ds}$, o $1/y_{os}$) es la resistencia de salida; se desprecia si
$r_d \ge 10R_D$.

---

## 8. Configuraciones de amplificador

### 8.1 Fuente común (SC) — el análogo del emisor común

```
        V_DD
         │
    ┌────┴────┐
   [R1]      [R_D]
    │         │
    │  ┌──────┼── C2 ──[R_L]── v_out
 C1 │  │D     │
v_in─||─┤G    │
    │  │S     │
   [R2]├───┬──┘
    │ [R_S]===C_S
   GND  │   │
        GND GND
```

$$\boxed{A_v = -g_m\,(R_D\parallel R_L)} \qquad Z_i = R_1\parallel R_2 \qquad Z_o \approx R_D$$

Sin desacoplar $R_S$:
$$A_v = \frac{-g_m(R_D\parallel R_L)}{1+g_mR_S}$$

**Invierte la fase (180°)**, igual que el EC.

> **Ejemplo (JFET del §6.2):** $g_{m0}=2(10\text{mA})/4 = 5$ mS;
> $$g_m = 5\left(1-\frac{-1.638}{-4}\right) = 5(0.5905) = \mathbf{2.95\ mS}$$
> Con $R_D=2.2$ kΩ y $R_L=10$ kΩ ⟹ $R_D\parallel R_L = 1.80$ kΩ:
> $$A_v = -(2.95\ \text{mS})(1803\ \Omega) = \mathbf{-5.32}$$
>
> **¡Sólo 5.3!** Compáralo con el −70 del emisor común de la
> [Unidad 3a §9.4](04-u3-bjt.md) con corriente similar. **Ésta es la desventaja
> real del FET: poca ganancia.** Lo que ofrece a cambio es $Z_i = 1\ \text{M}\Omega$
> en vez de 2.4 kΩ.

> **Ejemplo (MOSFET-E del §6.3):** $g_m = 2(10\text{mA/V}^2)(0.563) = 11.25$ mS;
> $R_D\parallel R_L = 1\text{k}\parallel10\text{k} = 909\ \Omega$:
> $$A_v = -(11.25\ \text{mS})(909\ \Omega) = \mathbf{-10.2}$$

### 8.2 Drenaje común (seguidor de fuente, DC)

$$\boxed{A_v = \frac{g_m(R_S\parallel R_L)}{1+g_m(R_S\parallel R_L)} < 1} \qquad Z_i = R_G \qquad Z_o = R_S\parallel\frac{1}{g_m}$$

El análogo del seguidor emisor: ganancia < 1, no invierte, $Z_i$ altísima,
$Z_o$ baja. **Buffer de impedancia extrema.**

Su ganancia es más baja que la del seguidor emisor (0.79 vs 0.98 en nuestros
ejemplos) porque $1/g_m$ (unos 340 Ω) es mucho mayor que $r_e$ (unos 17 Ω).

### 8.3 Compuerta común (GC)

$$A_v = +g_m(R_D\parallel R_L) \qquad Z_i = \frac{1}{g_m} \qquad Z_o \approx R_D$$

Baja impedancia de entrada, sin inversión, excelente en alta frecuencia (no sufre
efecto Miller). Se usa en RF y en la etapa superior del **cascode**.

### 8.4 Comparativa FET

| | Fuente común | Drenaje común | Compuerta común |
|---|---|---|---|
| $A_v$ | $-g_mR_D'$ (media) | < 1 | $+g_mR_D'$ |
| $Z_i$ | **Altísima** ($R_1\parallel R_2$, MΩ) | **Altísima** | Baja ($1/g_m$) |
| $Z_o$ | $R_D$ | $\approx1/g_m$ (baja) | $R_D$ |
| Fase | 180° | 0° | 0° |
| Uso | Amplificar | Buffer | RF |

---

## 9. MOSFET de potencia como interruptor

**Ésta es LA aplicación del MOSFET en Mecatrónica**: control de motores, PWM,
puentes H, fuentes conmutadas, calentadores, electroválvulas.

### 9.1 Estructura vertical

Un MOSFET de potencia no es lateral como el de señal: es **vertical** (VDMOS o
Trench). La corriente va de la superficie al sustrato, lo que permite miles de
celdas en paralelo en el mismo chip y corrientes de decenas de amperes.

**Consecuencia importantísima:** esa estructura crea un **diodo parásito
intrínseco** (*body diode*) entre fuente y drenaje, que:
- **Impide usar el MOSFET como interruptor bidireccional** (conduce siempre en
  un sentido aunque esté apagado).
- **Es una ventaja en puentes H e inversores**, donde sirve de diodo volante
  gratuito.

```
        D
        │
     ┌──┤
  G ─┤  ├──┐          El diodo intrínseco va de S a D
     └──┤  ▲          (cátodo al drenaje) en canal N
        │  │ diodo
        └──┴─ S       intrínseco
```

### 9.2 Los dos estados

| Estado | Condición | Modelo | Pérdida |
|---|---|---|---|
| **OFF** | $V_{GS} < V_{th}$ | Circuito abierto (fuga de µA) | ~0 |
| **ON** | $V_{GS} \gg V_{th}$ (típico 10 V) | **Resistencia $R_{DS(on)}$** | $P = I_D^2 R_{DS(on)}$ |

$$\boxed{P_{conducción} = I_D^2\,R_{DS(on)}}$$

> **Ésta es la ventaja decisiva sobre el BJT.** El BJT saturado tiene un
> **voltaje** fijo ($V_{CE(sat)}\approx0.3$ V) ⟹ $P = 0.3\,I$, que crece
> **linealmente**. El MOSFET tiene una **resistencia** ⟹ a corriente baja
> disipa muchísimo menos.
>
> | Corriente | BJT ($V_{CE(sat)}=0.3$ V) | IRF540N ($R_{DS(on)}=44$ mΩ) |
> |---|---|---|
> | 2 A | 0.60 W | **0.18 W** |
> | 5 A | 1.50 W | **1.10 W** |
> | 10 A | 3.00 W | 4.40 W |
>
> A corrientes muy altas el BJT vuelve a ganar, y por eso existen los **IGBT**,
> que combinan compuerta MOS con salida bipolar.

### 9.3 Lo que hay que cuidar

**(a) Voltaje de compuerta.** Un MOSFET "de 10 V" ($V_{GS}$ especificado a 10 V)
**no conduce bien con 5 V y mucho menos con 3.3 V**. Con $V_{GS}$ insuficiente,
$R_{DS(on)}$ sube muchísimo y el MOSFET se quema por disipación.

- **Solución 1:** usa un **MOSFET de nivel lógico** (*logic level*), especificado
  a $V_{GS}=4.5$ V: IRLZ44N, IRL540N, AO3400. **La `L` en el nombre suele
  indicarlo.**
- **Solución 2:** usa un **driver de compuerta** (TC4420, IR2104) que eleve el
  voltaje.

> **Error clásico:** conectar un IRF540N (no logic-level) directo a un Arduino de
> 5 V. "Funciona" con corrientes pequeñas y se quema con las grandes.

**(b) Carga de compuerta ($Q_g$).** La compuerta es un capacitor de nF. Para
conmutar rápido hay que **cargarlo y descargarlo rápido**, lo que exige picos de
corriente de amperes durante nanosegundos. Un pin de microcontrolador no puede.
Durante la transición, el MOSFET pasa por la región activa y disipa:

$$P_{conmutación} \approx \tfrac12 V_{DS}I_D(t_{on}+t_{off})\,f_{sw}$$

**A alta frecuencia de PWM, esta pérdida puede superar a la de conducción.**

**(c) Resistencias obligatorias en la compuerta:**
- **En serie (10–100 Ω):** limita el pico de corriente, amortigua oscilaciones
  con la inductancia parásita y frena el EMI.
- **A tierra (10 kΩ):** garantiza el apagado si el pin de control queda flotando
  (por ejemplo, durante el arranque del micro). **Sin ella, el motor puede
  arrancar solo al energizar.**

**(d) ESD.** La compuerta está aislada por unos nanómetros de óxido. Una
descarga estática de tu dedo (miles de volts) lo perfora **permanentemente**.
Manipula con pulsera antiestática o al menos tocando tierra antes.

### 9.4 Circuito estándar de control de motor con PWM

```
                        +12 V
                          │
                   ┌──────┴──────┐
                   │   MOTOR DC  │
                   └──────┬──────┘
       D_flyback  ▲       │            D = 1N5822 (Schottky) o
       (cátodo    │       │                MBR1045 para corrientes altas
        arriba)   └───────┤
                          │ D
   PWM ──[R_g 100Ω]───────┤ G   IRLZ44N (logic level)
   (5V)          │        │ S
                [R 10k]   │
                  │       │
                 GND     GND
```

**Checklist de diseño:**
1. ¿$V_{DS(max)}$ del MOSFET ≥ 2× el voltaje de alimentación? (picos inductivos)
2. ¿$I_D$ continua ≥ **corriente de arranque del motor** (5–8× la nominal)?
3. ¿$R_{DS(on)}$ especificado al $V_{GS}$ que realmente vas a aplicar?
4. ¿$P = I^2R_{DS(on)}$ requiere disipador? (calcula $T_J$ con el modelo térmico
   de la [Unidad 2 §8](03-u2-fuentes-lineales.md))
5. ¿Diodo volante presente y suficientemente rápido?
6. ¿Resistencias de compuerta (serie y pull-down) presentes?
7. ¿Capacitor de 100 nF cerámico + electrolítico cerca del motor y del MOSFET?

---

## 10. CMOS: el puente con Electrónica Digital

**CMOS** = *Complementary MOS*: un MOSFET-E canal P **arriba** y uno canal N
**abajo**, con las compuertas unidas.

```
             V_DD
              │
          ┌───┴───┐
       ┌──┤ P-MOS │     entrada BAJA → P conduce, N no → salida ALTA
       │  └───┬───┘
  in ──┤      ├──── out
       │  ┌───┴───┐
       └──┤ N-MOS │     entrada ALTA → N conduce, P no → salida BAJA
          └───┬───┘
             GND
```

Eso es un **inversor lógico**, y es la celda base de **todos** los circuitos
digitales modernos.

**La propiedad que hizo posible la computación moderna:** en cualquiera de los
dos estados estables, **uno de los dos transistores está en corte**, así que
**no circula corriente de $V_{DD}$ a tierra**. El consumo estático es
prácticamente cero; sólo consume **durante las transiciones** (cargar y descargar
las capacitancias):

$$P \approx C_L V_{DD}^2 f$$

**Por eso el consumo de un procesador depende de la frecuencia de reloj**, y por
eso bajar $V_{DD}$ ahorra energía cuadráticamente.

> **Cuando en Electrónica Digital veas familias lógicas, niveles $V_{IH}$/$V_{IL}$,
> *fan-out* y tiempos de propagación, todo eso sale de esta estructura.** Éste es
> el punto exacto donde las dos materias del semestre se tocan.

---

## 11. Hojas de datos y pruebas (tema 3.2.3)

### 11.1 FETs que debes conocer

| Modelo | Tipo | Parámetros clave | Uso |
|---|---|---|---|
| **2N5457** | JFET N | $I_{DSS}$=1–5 mA, $V_P$=−0.5 a −6 V | Amplificador de señal |
| J310 / MPF102 | JFET N | $I_{DSS}$=24–60 mA | RF |
| **2N7000** | MOSFET-E N (señal) | 60 V, 200 mA, $V_{th}$=2.1 V | Conmutación pequeña |
| **IRF540N** | MOSFET-E N (potencia) | 100 V, 33 A, $R_{DS(on)}$=44 mΩ @ $V_{GS}$=10 V | Potencia (NO logic level) |
| **IRLZ44N** | MOSFET-E N (potencia, **logic level**) | 55 V, 47 A, $R_{DS(on)}$=22 mΩ @ $V_{GS}$=**4.5 V** | **PWM desde micro de 5 V** |
| IRF9540 | MOSFET-E P | −100 V, −23 A | Conmutación lado alto |
| AO3400 | MOSFET-E N (SMD) | 30 V, 5.7 A, logic level | Proyectos compactos |

### 11.2 Parámetros del datasheet (tema 3.2.3.1)

| Símbolo | Significa | Ojo con |
|---|---|---|
| $V_{DSS}$ | Voltaje drenaje-fuente máximo | Deja 2× de margen con cargas inductivas |
| $V_{GS}$ máx | Típico ±20 V | **Se viola con facilidad y perfora el óxido** |
| $V_{GS(th)}$ | Voltaje de umbral | Rango enorme (ej. 2–4 V): **no es un valor exacto** |
| $R_{DS(on)}$ | Resistencia en conducción | **Siempre viene con su $V_{GS}$**: si aplicas menos, no vale |
| $I_D$ | Corriente continua | Especificada a $T_C=25$ °C, ¡irreal! Aplica *derating* |
| $Q_g$ | Carga total de compuerta | Determina la corriente del driver y las pérdidas de conmutación |
| $C_{iss}$, $C_{oss}$, $C_{rss}$ | Capacitancias | $C_{rss}$ es la que causa el efecto Miller |
| $t_{d(on)},t_r,t_{d(off)},t_f$ | Tiempos de conmutación | Definen la frecuencia máxima de PWM |
| $R_{\theta JC}$ | Resistencia térmica | Para el cálculo de disipador |
| $I_S$, $V_{SD}$ | Diodo intrínseco | Sirve como diodo volante |

> **Trampa clásica:** el IRF540N dice "33 A". Ese número es a $T_C = 25$ °C con
> disipador infinito. En un montaje real con disipador normal, **10–15 A es lo
> realista**. Siempre calcula la temperatura de unión.

### 11.3 Pruebas con el multímetro (tema 3.2.3.2)

**MOSFET canal N (en modo prueba de diodo):**

1. **Descarga la compuerta primero:** toca G con S (cortocircuítalas un momento
   con el dedo o un cable). El capacitor de compuerta guarda carga y falsea todo.
2. **Punta roja en S, negra en D:** debe leer **0.4–0.7 V** ⟹ es el **diodo
   intrínseco**. ✔
3. **Punta roja en D, negra en S:** debe leer `OL` (está apagado). ✔
4. **Prueba de encendido:** toca momentáneamente la punta **roja** en **G**
   (esto carga la compuerta). Ahora repite el paso 3: debe leer **bajo** (~0 V),
   porque el MOSFET **quedó encendido** por la carga almacenada. ✔ **Ésta es la
   prueba definitiva de que el MOSFET funciona.**
5. Descarga G contra S: vuelve a leer `OL`. ✔

**Diagnóstico:**
| Resultado | Significa |
|---|---|
| D-S conduce en ambos sentidos | MOSFET en corto (lo más común al quemarse) |
| No se "enciende" en el paso 4 | Compuerta dañada o transistor abierto |
| G-S conduce en cualquier sentido | **Óxido perforado** (falla por ESD o sobre-voltaje) |

**JFET:** la compuerta forma una unión PN con el canal, así que se comporta como
un diodo G→canal (canal N). Además, entre D y S mide una resistencia baja
(cientos de Ω) **en ambos sentidos**, porque el canal existe y es resistivo.

⚠️ **Manejo de MOSFETs:** guárdalos con las patas en espuma conductora, usa
pulsera antiestática, y no los saques de la bolsa antiestática hasta el momento
de soldar.

---

## 12. Resumen de la Unidad 3b

### Fórmulas indispensables

$$\text{JFET y MOSFET-D:}\quad I_D = I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2 \qquad
g_{m0}=\frac{2I_{DSS}}{|V_P|} \qquad g_m = g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)$$

$$\text{MOSFET-E:}\quad I_D = k(V_{GS}-V_{th})^2 \qquad k=\frac{I_{D(on)}}{(V_{GS(on)}-V_{th})^2} \qquad g_m = 2k(V_{GS}-V_{th}) = 2\sqrt{kI_D}$$

$$\text{Autopolarización: } V_{GS}=-I_DR_S \qquad \text{Divisor: } V_{GS}=V_G-I_DR_S$$

$$V_{DS} = V_{DD}-I_D(R_D+R_S) \qquad \text{Saturación si } V_{DS}\ge V_{GS}-V_{th}\ \text{(o } |V_P|-|V_{GS}|)$$

$$\text{SC: } A_v=-g_m(R_D\parallel R_L) \qquad
\text{DC: } A_v=\frac{g_mR_S'}{1+g_mR_S'} \qquad
\text{GC: } A_v=+g_m(R_D\parallel R_L)$$

$$P_{conducción} = I_D^2R_{DS(on)} \qquad P_{conmutación}\approx\tfrac12V_{DS}I_D(t_{on}+t_{off})f_{sw}$$

### Comparativa final BJT vs FET

| Necesitas… | Usa |
|---|---|
| Máxima ganancia de voltaje | **BJT** |
| Impedancia de entrada altísima | **FET** |
| Bajo ruido en la primera etapa | **JFET** |
| Interruptor de potencia con PWM | **MOSFET** |
| Conmutar corrientes muy altas (>50 A) a baja frecuencia | BJT / IGBT |
| Dispositivos en paralelo | **MOSFET** (coef. térmico negativo) |
| Circuito integrado digital | **CMOS** |
| Precisión analógica (offset, deriva) | **BJT** |

### Autoevaluación

1. ¿Por qué el JFET tiene impedancia de entrada tan alta si su compuerta no está
   aislada?
2. Un JFET tiene $I_{DSS}=8$ mA y $V_P=-3$ V. Calcula $I_D$ para $V_{GS}=-1$ V y
   para $V_{GS}=-1.5$ V.
3. ¿Qué diferencia hay entre "saturación" en un BJT y en un FET?
4. Autopolarización: $I_{DSS}=12$ mA, $V_P=-5$ V, $R_S=680\ \Omega$. Halla el
   punto Q ($I_D$, $V_{GS}$).
5. ¿Por qué la autopolarización NO sirve para un MOSFET de enriquecimiento?
6. Un 2N7000 tiene $I_{D(on)}=75$ mA a $V_{GS}=4.5$ V con $V_{th}=2.1$ V.
   Calcula $k$ y luego $I_D$ para $V_{GS}=3.5$ V.
7. Compara la disipación de un BJT ($V_{CE(sat)}=0.25$ V) y un MOSFET
   ($R_{DS(on)}=30$ mΩ) conmutando 3 A.
8. ¿Por qué un IRF540N no debe manejarse directamente con un pin de 5 V?
9. ¿Para qué sirve la resistencia de 10 kΩ entre compuerta y fuente?
10. ¿Por qué un inversor CMOS casi no consume corriente en reposo?

<details><summary><b>Respuestas</b></summary>

1. Porque la unión compuerta-canal siempre trabaja en **polarización inversa**,
   y en inversa una unión PN sólo deja pasar la corriente de fuga (nA o pA).
2. $V_{GS}=-1$: $I_D = 8(1-(-1)/(-3))^2 = 8(1-0.3333)^2 = 8(0.4444) = \mathbf{3.56}$ mA.
   $V_{GS}=-1.5$: $I_D = 8(1-0.5)^2 = 8(0.25) = \mathbf{2.00}$ mA.
3. En BJT, saturación = interruptor cerrado ($V_{CE}$ mínimo, se pierde el
   control). En FET, saturación = **región activa de amplificación**, corriente
   constante controlada por $V_{GS}$. El equivalente al BJT saturado es el FET en
   **región óhmica**.
4. $I_D = 0.012(1-136\,I_D)^2$ ⟹ $221.9I_D^2 - 4.264I_D + 0.012 = 0$ ⟹
   $I_D = \dfrac{4.264\pm\sqrt{18.18-10.65}}{443.8} = \dfrac{4.264\pm2.744}{443.8}$.
   Raíces: 15.8 mA (✖, > $I_{DSS}$) y **3.425 mA** ✔.
   $V_{GS} = -3.425\ \text{mA}\times680\ \Omega = \mathbf{-2.33\ V}$ ✔ (dentro de
   $[-5,0]$).
5. Porque la autopolarización sólo puede generar $V_{GS}$ **negativo**
   ($-I_DR_S$), y el MOSFET-E necesita $V_{GS} > V_{th} > 0$ para siquiera crear
   el canal. Con $V_{GS}$ negativo estaría en corte permanente.
6. $k = 0.075/(4.5-2.1)^2 = 0.075/5.76 = \mathbf{13.02\ mA/V^2}$.
   $I_D = 13.02(3.5-2.1)^2 = 13.02(1.96) = \mathbf{25.5\ mA}$.
7. BJT: $P = 0.25\times3 = \mathbf{0.75}$ W. MOSFET: $P = 3^2\times0.03 =
   \mathbf{0.27}$ W. El MOSFET disipa **2.8 veces menos**.
8. Porque el IRF540N especifica su $R_{DS(on)}$ de 44 mΩ a $V_{GS}=10$ V. Con
   5 V queda en conducción parcial: $R_{DS(on)}$ sube muchísimo, disipa
   $I^2R$ enorme y se destruye. Se necesita un MOSFET **logic level** (IRLZ44N)
   o un driver de compuerta.
9. Es un **pull-down**: garantiza $V_{GS}=0$ (MOSFET apagado) cuando el pin de
   control está en alta impedancia — por ejemplo mientras el microcontrolador
   arranca o se resetea. Sin ella, la carga de la compuerta puede quedar
   flotando y encender el motor sola.
10. Porque en cualquiera de los dos estados lógicos estables **uno de los dos
    transistores está en corte**, así que no hay camino de $V_{DD}$ a GND. Sólo
    consume durante la conmutación, para cargar y descargar las capacitancias
    ($P \approx C_LV_{DD}^2f$).
</details>

---

**Anterior:** [← 04 · Unidad 3a — BJT](04-u3-bjt.md) ·
**Siguiente:** [06 · Unidad 3c — Multietapa, diferencial y optoacopladores →](06-u3-multietapa-diferencial-opto.md)
