# 03 · Unidad 2 — Fuentes lineales de alimentación

**Competencia oficial:** *Diseñar una fuente de alimentación lineal dual
considerando la carga a alimentar.*

Esta unidad **termina en un proyecto físico**: el subtema 2.5 pide *"diseño y
construcción, en circuito impreso, de una fuente de poder"*, y la práctica
sugerida es *"implementar una fuente de poder lineal de 5 y 12 Vcc en
baquelita"*. Todo lo demás de la unidad son las cuatro etapas de esa fuente.

```
   127 V AC        ┌──────────┐   ┌──────────┐   ┌───────┐   ┌───────────┐
   60 Hz ──────────┤TRANSFOR- ├───┤RECTIFICA-├───┤FILTRO ├───┤REGULACIÓN ├──► DC
                   │ MADOR    │   │  DOR     │   │       │   │           │   limpio
                   └──────────┘   └──────────┘   └───────┘   └───────────┘
    reduce el       AC bajo        DC pulsante    DC con      DC constante
    voltaje         voltaje                       rizo        e inmune a
    y aísla                                                   la carga
     §1              §2             §3             §4-5        §7 proyecto
```

**Contenido**
1. [Transformador reductor](#1-transformador-reductor-tema-21)
2. [Rectificadores](#2-rectificadores-tema-22)
3. [Filtro capacitivo y voltaje de rizo](#3-filtro-capacitivo-y-voltaje-de-rizo-tema-23)
4. [Regulación: el concepto](#4-regulación-por-qué-el-filtro-no-basta)
5. [Regulación con diodo Zener](#5-regulación-con-diodo-zener-tema-241)
6. [Regulación con circuitos integrados](#6-regulación-con-circuitos-integrados-tema-242)
7. [Diseño completo de la fuente dual + PCB](#7-proyecto-diseño-completo-de-la-fuente-dual-tema-25)
8. [Diseño térmico](#8-diseño-térmico-el-paso-que-todos-olvidan)
9. [Protecciones y errores clásicos](#9-protecciones-y-errores-clásicos)
10. [Resumen y autoevaluación](#10-resumen-de-la-unidad-2)

---

## 1. Transformador reductor (tema 2.1)

### Qué hace y por qué

Tres funciones, y la tercera es de seguridad:

1. **Reduce el voltaje** de 127 V RMS a algo manejable (12 V, 24 V…).
2. **Aísla galvánicamente** el circuito de la red eléctrica. No hay conexión
   metálica entre primario y secundario: sólo campo magnético. Sin esto,
   tocar tu circuito con los pies en el suelo podría electrocutarte.
3. Adapta impedancias (menos relevante aquí).

### Cómo funciona (Electromagnetismo, 3º)

Ley de Faraday: un flujo magnético variable induce una fem.
La corriente alterna del primario crea un flujo variable en el núcleo de hierro
laminado, y ese flujo atraviesa el secundario induciendo voltaje.

$$\frac{V_1}{V_2} = \frac{N_1}{N_2} = a \qquad\qquad \frac{I_1}{I_2} = \frac{N_2}{N_1} = \frac{1}{a}$$

Y, en el ideal, la potencia se conserva: $V_1I_1 = V_2I_2$.

> **Si baja el voltaje, sube la corriente.** Un transformador de 127 V a 12 V
> con 1 A en el secundario consume sólo ~95 mA en el primario. Por eso el
> fusible del primario es de valor bajo.

### Lo que dice la etiqueta

Un transformador se especifica como **12-0-12 V, 1 A** o **24 V CT, 24 VA**:

| Dato | Significa |
|---|---|
| **12-0-12** | Secundario con **toma central** (*center tap*): 12 V RMS de cada extremo al centro, 24 V RMS entre extremos |
| **1 A** | Corriente RMS continua máxima del secundario |
| **VA** | Potencia aparente: $VA = V_{sec}\times I_{sec}$ |

**El transformador con toma central es obligatorio para la fuente dual**, porque
la toma central será tu **tierra (0 V)** y de ahí salen el riel positivo y el
negativo.

### Tres advertencias prácticas

1. **El voltaje de la etiqueta es RMS a plena carga.** Sin carga puede dar
   10–15 % más. Un "12 V" sin carga puede medir 13.5 V RMS.
2. **Lo que le importa a tu circuito es el PICO, no el RMS**, porque el capacitor
   de filtro se carga al pico:
   $$V_m = V_{RMS}\sqrt2 = 12\times1.414 = 16.97\ \text{V}$$
3. **Dimensiona con margen.** Por la forma de onda de corriente (pulsos angostos
   de alta amplitud cuando el capacitor se recarga), el valor RMS de la corriente
   del secundario es **1.6 a 2 veces** la corriente DC de salida. Para una fuente
   de 500 mA DC, pide un transformador de al menos 1 A.

---

## 2. Rectificadores (tema 2.2)

Convierten AC (que va y viene) en DC pulsante (que siempre va en un sentido).

### 2.1 Rectificador de media onda (tema 2.2.1)

```
        ┌──►|──┬────────┐
   ~ ───┤  D   │        │
  V_m   │     [R_L]   v_out
   ~ ───┴──────┴────────┘
```

- Semiciclo positivo: D conduce ⟹ $v_{out} = V_m\sin\theta - 0.7$
- Semiciclo negativo: D bloquea ⟹ $v_{out} = 0$

```
  entrada:  ╱╲    ╱╲    ╱╲       salida:  ╱╲    ╱╲    ╱╲
           ╱  ╲  ╱  ╲  ╱  ╲              ╱  ╲  ╱  ╲  ╱  ╲
          ────╲╱────╲╱────╲          ───────────────────────
              (mitad negativa)         (la mitad negativa se elimina)
```

| Parámetro | Valor |
|---|---|
| $V_{DC}$ (promedio) | $\dfrac{V_m}{\pi} = 0.318\,V_m$ |
| $V_{rms}$ de salida | $V_m/2$ |
| Frecuencia del rizo | $f_{línea} = 60$ Hz |
| **PIV del diodo** | $V_m$ (sin filtro) · **$2V_m$ (con filtro capacitivo)** |
| Eficiencia máxima | 40.6 % |

**Casi nunca se usa** en fuentes: desperdicia medio ciclo, tiene rizo enorme y
frecuencia de rizo baja (necesita capacitores gigantes). Sirve para cargadores
muy pequeños y para entender el concepto.

### 2.2 Rectificador de onda completa con toma central (tema 2.2.2a)

```
              D1
        ┌────►|────┬──── + salida
   ~ ───┤          │
        │         [R_L]
   CT ──┴──────────┤   ← toma central = referencia (0 V)
        │          │
   ~ ───┤          │
        └────►|────┘
              D2
```

- Semiciclo positivo: D1 conduce (D2 bloqueado).
- Semiciclo negativo: D2 conduce (D1 bloqueado).
- **Resultado:** ambos semiciclos salen positivos.

| Parámetro | Valor |
|---|---|
| $V_{DC}$ | $\dfrac{2V_m}{\pi} = 0.636\,V_m$ |
| $V_{rms}$ | $V_m/\sqrt2 = 0.707\,V_m$ |
| Frecuencia del rizo | **120 Hz** (el doble) |
| Caída de diodos | **1 diodo** = 0.7 V |
| **PIV** | **$2V_m$** ← el más alto |
| Eficiencia máxima | 81.2 % |

> **De dónde sale el PIV $= 2V_m$:** cuando D1 conduce, el cátodo de D2 está a
> $+V_m$ y su ánodo está a $-V_m$ (el otro extremo del devanado). La diferencia
> es $2V_m$.

**Ventaja:** sólo una caída de diodo (mejor para voltajes bajos, 5 V).
**Desventaja:** requiere transformador con toma central (más caro) y sólo usas la
mitad del devanado a la vez.

### 2.3 Rectificador de onda completa tipo puente (tema 2.2.2b)

El más usado. **Cuatro diodos**, sin toma central.

```
              D1     D2
        ┌────►|──┬───|◄────┐
        │        │         │
   ~ ───┤        ├─ + ─────┼─── salida +
   V_m  │       [R_L]      │
   ~ ───┤        ├─ − ─────┤
        │        │         │
        └────|◄──┴───►|────┘
              D3     D4
```

- Semiciclo positivo: conducen **D1 y D4** (dos diodos en el camino).
- Semiciclo negativo: conducen **D2 y D3**.
- La corriente por $R_L$ siempre va en el mismo sentido.

| Parámetro | Valor |
|---|---|
| $V_{DC}$ | $\dfrac{2V_m}{\pi} = 0.636\,V_m$ |
| Frecuencia del rizo | **120 Hz** |
| Caída de diodos | **2 diodos** = 1.4 V |
| **PIV** | **$V_m$** ← el más bajo |
| Eficiencia máxima | 81.2 % |

**Ventajas:** transformador más simple y barato, PIV bajo, aprovecha todo el
devanado. **Desventaja:** 1.4 V de caída (importa si trabajas con 5 V).

Vienen encapsulados listos: **W04M, KBU4J, KBPC** (4 patas: `~`, `~`, `+`, `−`).

### 2.4 Comparativa de los tres

| | Media onda | Onda completa CT | Puente |
|---|---|---|---|
| Diodos | 1 | 2 | 4 |
| $V_{DC}$ (sin filtro) | $0.318V_m$ | $0.636V_m$ | $0.636V_m$ |
| $f_{rizo}$ | 60 Hz | 120 Hz | 120 Hz |
| PIV | $V_m$ ($2V_m$ c/filtro) | $2V_m$ | $V_m$ |
| Caída total | 0.7 V | 0.7 V | 1.4 V |
| Transformador | Simple | **Con toma central** | Simple |
| Uso típico | Cargadores mínimos | Fuentes de bajo voltaje | **El estándar** |

> **Para la fuente DUAL usas una combinación:** puente de 4 diodos **más**
> transformador con toma central puesta a tierra. Así obtienes +V y −V
> simultáneamente y cada riel sólo cruza **un** diodo. Ver §7.

---

## 3. Filtro capacitivo y voltaje de rizo (tema 2.3)

### Cómo funciona

Un capacitor grande en paralelo con la carga:

- Cuando la onda rectificada **sube**, el diodo conduce y el capacitor **se carga
  al pico** muy rápido.
- Cuando la onda **baja**, el diodo se **corta** (el capacitor tiene más voltaje
  que la entrada) y el capacitor **alimenta a la carga**, descargándose
  lentamente con $\tau = R_LC$.

```
   V
   │  ╭╮ ╭╮ ╭╮      ← sin filtro (DC pulsante)
   │ ╱  ╲╱  ╲╱ ╲
   │
   │  ▁▁▁▁▁▁▁▁▁     ← con filtro: apenas baja entre picos
   │ ╱╲╱╲╱╲╱╲╱╲     ← esa oscilación residual es el RIZO (V_r)
   │
   └───────────────► t
      ├─T/2─┤       (T/2 = 8.33 ms para onda completa a 60 Hz)
```

Lo que queda de oscilación se llama **voltaje de rizo** ($V_r$, *ripple*).

### Fórmulas de diseño

Aproximando la descarga como lineal (válido cuando $R_LC \gg T$, que es siempre
el caso en un diseño correcto), el capacitor entrega $I_L$ durante casi todo el
periodo del rizo $T_r = 1/f_r$:

$$Q = C\,\Delta V = I_L\,T_r \;\Longrightarrow\; \boxed{V_{r(pp)} = \frac{I_L}{f_r\,C}}$$

donde:
- $I_L$ = corriente DC de la carga (A)
- $f_r$ = **frecuencia del rizo**: 60 Hz (media onda) o **120 Hz** (onda completa)
- $C$ = capacitancia (F)

Otras cantidades derivadas:

$$V_{DC} \approx V_m - \frac{V_{r(pp)}}{2} \qquad\qquad V_{min} = V_m - V_{r(pp)}$$

$$V_{r(rms)} \approx \frac{V_{r(pp)}}{2\sqrt3} \qquad\qquad
\boxed{r = \frac{V_{r(rms)}}{V_{DC}}\times100\ \%}$$

$r$ es el **factor de rizo**. Y para despejar el capacitor que necesitas:

$$\boxed{C = \frac{I_L}{f_r\,V_{r(pp)}}}$$

> **Ejemplo de diseño.** Quiero $V_{r(pp)} \le 2$ V con $I_L = 500$ mA y
> rectificador de onda completa (120 Hz):
> $$C \ge \frac{0.5}{120\times2} = 2083\ \mu\text{F} \;\longrightarrow\; \textbf{2200 µF comercial}$$
> Verificación: $V_{r(pp)} = 0.5/(120\times2200\times10^{-6}) = 1.89$ V ✔

### Los tres precios que pagas por el filtro

1. **El PIV se duplica en media onda.** Con el capacitor cargado a $+V_m$ y la
   entrada en $-V_m$, el diodo ve $2V_m$.
2. **Corriente de pico enorme en los diodos.** El diodo sólo conduce en un
   ángulo estrecho cerca del pico, pero durante ese instante entrega toda la
   carga. El pico puede ser 5–10 veces $I_L$. Por eso los datasheets especifican
   $I_{FSM}$.
3. **Corriente de irrupción (*inrush*) al encender.** En $t=0$ el capacitor está
   descargado: se ve como un cortocircuito. La corriente sólo la limita la
   resistencia del devanado. Puede ser de decenas de amperes durante unos
   milisegundos, y es lo que hace parpadear la luz de la casa y hace saltar
   fusibles rápidos. **Solución:** un termistor **NTC limitador de irrupción**
   en serie con el primario, o un fusible tipo **lento (T)**.

### Elección del capacitor

- **Tipo:** electrolítico de aluminio, **polarizado** (respeta la polaridad o
  explota).
- **Voltaje nominal:** al menos **1.5×** el voltaje de pico. Para 17 V pico, usa
  25 V o 35 V.
- **Cerámico de 100 nF en paralelo:** siempre. El electrolítico tiene inductancia
  parásita (ESL) y responde mal a alta frecuencia; el cerámico se encarga del
  ruido rápido.

---

## 4. Regulación: por qué el filtro no basta

Después del filtro tienes DC "con rizo". Eso todavía no sirve para alimentar un
microcontrolador, un AO o un sensor, por tres razones:

1. **Rizo residual.** 1.9 V de rizo sobre 15 V es 12 %: cualquier medición
   analógica quedaría contaminada.
2. **Depende de la carga.** Si conectas más carga, $I_L$ sube y $V_{r}$ crece,
   así que el voltaje baja. Se mide con la **regulación de carga**:
   $$\%VR = \frac{V_{NL} - V_{FL}}{V_{FL}}\times100$$
   ($NL$ = *no load*, sin carga; $FL$ = *full load*, a plena carga).
3. **Depende de la línea.** Si el voltaje de la casa fluctúa de 110 a 130 V,
   tu salida fluctúa proporcionalmente. Se mide con la **regulación de línea**.

**El regulador resuelve las tres.** Su trabajo es entregar un voltaje fijo pase
lo que pase, **a costa de disipar como calor la diferencia**. Eso es lo que
significa "lineal": el elemento de paso trabaja en su región lineal, como una
resistencia variable automática.

$$P_{disipada} = (V_{entrada} - V_{salida})\times I_{carga}$$

Ésta es la desventaja fundamental de las fuentes lineales, y es la razón de que
existan las conmutadas.

---

## 5. Regulación con diodo Zener (tema 2.4.1)

### El circuito

```
          R_S
  V_in ──[▭▭]──┬─────┬──── V_out = V_Z
  (sin regular) │     │
               ►|    [R_L]
              Zener   │
                │     │
               GND   GND
```

**Cómo funciona:** el Zener trabaja en ruptura, donde su voltaje es casi
constante. Si la carga pide menos corriente, el Zener toma más (y viceversa),
de modo que la corriente total por $R_S$ —y por lo tanto la caída en $R_S$— se
mantiene casi igual. El Zener actúa como una "válvula de escape" de corriente.

$$I_{R_S} = I_Z + I_L = \frac{V_{in}-V_Z}{R_S} \qquad \text{(constante)}$$

### Condiciones que hay que cumplir SIEMPRE

$$I_{ZK} \le I_Z \le I_{ZM} = \frac{P_{Z(max)}}{V_Z}$$

- Si $I_Z < I_{ZK}$ (corriente de rodilla, ~5 mA típico): **deja de regular**.
- Si $I_Z > I_{ZM}$: **se quema**.

### Los dos casos de peor caso (así se diseña)

**Peor caso A — máxima corriente por el Zener:** ocurre cuando la entrada es
máxima y **la carga está desconectada** ($I_L = 0$), porque entonces toda la
corriente se va por el Zener.

$$I_{Z(max)} = \frac{V_{in(max)} - V_Z}{R_S} \le I_{ZM}$$

**Peor caso B — mínima corriente por el Zener:** entrada mínima y carga máxima.

$$I_{Z(min)} = \frac{V_{in(min)} - V_Z}{R_S} - I_{L(max)} \ge I_{ZK}$$

De B se despeja el valor máximo permitido de $R_S$:

$$\boxed{R_{S(max)} = \frac{V_{in(min)} - V_Z}{I_{ZK} + I_{L(max)}}}$$

Y con ese $R_S$ se verifica A. **Si las dos condiciones son incompatibles, el
Zener no alcanza y necesitas otra solución** (un Zener de más potencia, o un
regulador integrado, o añadir un transistor de paso).

### Ejemplo de diseño completo

**Datos:** $V_{in} = 18$ V ±10 % (16.2 a 19.8 V), $V_Z = 12$ V,
$I_L$ = 0 a 30 mA, $I_{ZK} = 5$ mA.

**Paso 1 — $R_S$ máxima (peor caso B):**
$$R_{S(max)} = \frac{16.2 - 12}{0.005+0.030} = \frac{4.2}{0.035} = 120\ \Omega$$

**Paso 2 — elige $R_S = 120\ \Omega$ (comercial) y verifica peor caso A:**
$$I_{Z(max)} = \frac{19.8-12}{120} = 65\ \text{mA} \quad\Rightarrow\quad P_Z = 12\times0.065 = \mathbf{0.78\ W}$$
Necesitas un Zener de **1 W** (1N4742A). Uno de 0.5 W se quemaría. ✔

**Paso 3 — potencia en $R_S$:**
$$P_{R_S} = \frac{(19.8-12)^2}{120} = 0.51\ \text{W} \quad\Rightarrow\quad \text{resistencia de \textbf{1 W}}$$

**Paso 4 — verificación del peor caso B con el valor elegido:**
$$I_{Z(min)} = \frac{16.2-12}{120} - 0.030 = 35 - 30 = 5\ \text{mA} \ge I_{ZK}\ ✔$$

### Rendimiento y límites

| Aspecto | Regulador Zener |
|---|---|
| Corriente de salida | Baja (< 100 mA práctico) |
| Eficiencia | Muy mala: consume lo mismo con o sin carga |
| Regulación de carga | Regular ($Z_Z$ típica de 5–30 Ω) |
| Rechazo de rizo | Modesto: $\dfrac{V_{r,out}}{V_{r,in}} = \dfrac{Z_Z}{Z_Z+R_S}$ |
| Costo | Mínimo |

**Mejora: Zener + transistor de paso (regulador serie discreto).** El Zener sólo
fija la referencia en la base y el transistor entrega la corriente, multiplicada
por $\beta$:

```
   V_in ──────┬──────────[C]───┐   (BJT en colector común,
              │              B │    = seguidor emisor)
             [R_S]         ────┤
              │              E │
              ├──────────────┬─┴──── V_out = V_Z − 0.7
             ►|              │
            Zener          [R_L]
              │              │
             GND           GND
```
$$V_{out} = V_Z - V_{BE} \approx V_Z - 0.7\ \text{V} \qquad I_{out(max)} \approx \beta\, I_{R_S}$$

Este circuito es el ancestro directo del 78xx y lo entenderás mejor después de
la [Unidad 3](04-u3-bjt.md).

---

## 6. Regulación con circuitos integrados (tema 2.4.2)

Un regulador integrado mete en un chip de 3 patas: referencia de voltaje,
amplificador de error, transistor de paso, limitación de corriente y apagado
térmico. **Siempre que puedas, úsalo en vez del Zener.**

### 6.1 Serie 78xx (positivos) y 79xx (negativos)

```
     7812 (TO-220)                    7912 (TO-220)
      ┌──────┐                         ┌──────┐
      │ 7812 │                         │ 7912 │
      └┬─┬─┬─┘                         └┬─┬─┬─┘
       1 2 3                            1 2 3
       │ │ └── OUT (+12 V)              │ │ └── OUT (−12 V)
       │ └──── GND (y la lengüeta)      │ └──── IN
       └────── IN                       └────── GND
```

> ⚠️ **El pinout del 79xx NO es el mismo que el del 78xx.** Es el error número
> uno de esta práctica y quema el chip. En el 78xx la pata central y la lengüeta
> metálica son **GND**; en el 79xx la pata central es la **entrada** y la
> lengüeta es la entrada también (¡no está a tierra!). Por eso, si atornillas
> ambos al mismo disipador, necesitas **aislador de mica y bujes**.

| Modelo | Salida | | Modelo | Salida |
|---|---|---|---|---|
| 7805 | +5 V | | 7905 | −5 V |
| 7809 | +9 V | | 7909 | −9 V |
| **7812** | **+12 V** | | **7912** | **−12 V** |
| 7815 | +15 V | | 7915 | −15 V |

**Parámetros clave (7812, encapsulado TO-220):**

| Parámetro | Valor |
|---|---|
| Corriente de salida | 1 A (con disipador adecuado) |
| **Voltaje de dropout** | **~2 V** ⟹ necesita $V_{in} \ge 14$ V *en todo momento*, incluido el valle del rizo |
| $V_{in}$ máximo | 35 V |
| Rechazo de rizo | ~60 dB (÷1000) |
| Regulación de carga | ~0.4 % |
| Protecciones internas | Limitación de corriente, apagado térmico, área segura |

> **La regla del dropout es la que más se equivoca.** No basta con que el
> promedio esté arriba de 14 V: el **valle del rizo** ($V_{min} = V_m - V_{r(pp)}$)
> debe estar arriba de 14 V. Si no, el regulador "se cae" 120 veces por segundo
> y aparece rizo en la salida.

**Capacitores obligatorios:**
```
  V_in ──┬──────[ 78xx ]──────┬── V_out
         │        │            │
       ==C_in    GND         ==C_out
      0.33 µF                0.1 µF (+ 10 µF electrolítico)
```
- $C_{in}$ (0.33 µF cerámico, **pegado a la pata**): evita oscilación si el
  filtro está lejos.
- $C_{out}$ (0.1 µF cerámico + 10 µF): mejora la respuesta a transitorios.

**Diodo de protección:** un 1N4007 entre salida y entrada (cátodo a la entrada)
protege al regulador si la salida queda a mayor voltaje que la entrada al apagar
(un capacitor de salida grande descargándose hacia atrás lo puede dañar).

### 6.2 LM317 — regulador ajustable

Tres patas: ADJ, OUT, IN. Mantiene **1.25 V constantes entre OUT y ADJ**.

```
   V_in ──[ LM317 ]──┬──────────── V_out
          IN   OUT   │
               ADJ  [R1] 240 Ω
                │    │
                └────┼──── (nodo de ajuste)
                     │
                    [R2]
                     │
                    GND
```

$$\boxed{V_{out} = 1.25\left(1 + \frac{R_2}{R_1}\right) + I_{ADJ}R_2}$$

El término $I_{ADJ}R_2$ es despreciable ($I_{ADJ}\approx 50$ µA). Con
$R_1 = 240\ \Omega$ (valor recomendado por el fabricante, para garantizar la
corriente mínima de carga):

| $R_2$ | $V_{out}$ |
|---|---|
| 0 | 1.25 V |
| 240 Ω | 2.5 V |
| 1 kΩ | 6.46 V |
| 2 kΩ | 11.67 V |
| 2.2 kΩ | 12.71 V |
| 5 kΩ | 27.3 V |

Si usas un potenciómetro de 5 kΩ en $R_2$ tienes una **fuente variable de 1.25 a
~27 V**, que es mucho más útil en el laboratorio. El complemento negativo es el
**LM337**.

### 6.3 Comparativa de opciones de regulación

| Método | $I_{out}$ | Eficiencia | Complejidad | Cuándo usarlo |
|---|---|---|---|---|
| Zener solo | < 50 mA | Muy mala | Mínima | Referencia de voltaje, no fuente |
| Zener + BJT | < 1 A | Mala | Baja | Cuando lo pide el profesor / didáctico |
| **78xx/79xx** | 1 A | Mala (lineal) | **Mínima** | **La opción por defecto** |
| LM317/337 | 1.5 A | Mala | Baja | Cuando necesitas ajustable |
| LDO (LM1117, AMS1117) | 0.8 A | Mala pero dropout de 1 V | Mínima | 5 V→3.3 V |
| Conmutada (LM2596 buck) | 3 A | **85–95 %** | Media | Cuando la potencia importa |

---

## 7. Proyecto: diseño completo de la fuente dual (tema 2.5)

**Especificación objetivo:** ±12 V y +5 V, 500 mA por riel.

### 7.1 Diagrama completo

```
  127 V ──[F 0.5A]──┬───┐                                 ┌──[7812]──┬── +12 V
   60 Hz            │   ) )                    D1  D2     │    │     │
                    │   ) )  12-0-12 ──────────►|──|◄──┬──┴───┬─┴──┬──┴──[7805]──┬── +5 V
                    │   ) )  1 A            ┌───────────┤     ===  ===           │
                  ──┴───┘ )                 │           │  C1  C3  C5          ==C7
                     T1   ) ── CT ──────────┼───────────┼──────┴────┴────────────┴── GND
                          ) )               │           │
                          ) ) ─────────►|───┴──|◄───────┴──┬───┬──[7912]──┬── −12 V
                                       D3     D4          === ===   │     │
                                                          C2  C4   GND  ==C8
                                                           │  │           │
                                                          GND GND        GND
```

Un puente de 4 diodos (o un puente integrado W04M) **con la toma central puesta
a tierra** da los dos rieles a la vez.

### 7.2 Cálculo paso a paso

**Paso 1 — Voltaje de pico por riel.** Cada mitad del secundario da 12 V RMS, y
cada riel atraviesa **un solo diodo**:
$$V_m = 12\sqrt2 = 16.97\ \text{V} \qquad V_{pico} = 16.97 - 0.7 = \mathbf{16.27\ V}$$

**Paso 2 — Verifica el margen de dropout.** El 7812 necesita $V_{in}\ge14$ V,
así que el rizo pico a pico permitido es a lo mucho:
$$V_{r(pp),max} = 16.27 - 14 = 2.27\ \text{V}$$

**Paso 3 — Capacitor de filtro.** Con $I_L = 0.5$ A, $f_r = 120$ Hz y un objetivo
de $V_{r(pp)} = 2$ V:
$$C = \frac{0.5}{120\times2} = 2083\ \mu\text{F} \;\Longrightarrow\; \boxed{2200\ \mu\text{F}/35\ \text{V}}$$

**Paso 4 — Verifica lo que quedó:**

| Cantidad | Valor |
|---|---|
| $V_{r(pp)} = I_L/(f_rC) = 0.5/(120\cdot2200\mu)$ | **1.894 V** |
| $V_{min} = 16.27 - 1.894$ | **14.38 V** ≥ 14 V ✔ (apretado pero válido) |
| $V_{DC} = 16.27 - 1.894/2$ | 15.32 V |
| $V_{r(rms)} = 1.894/(2\sqrt3)$ | 0.547 V |
| Factor de rizo $r = 0.547/15.32$ | **3.57 %** |
| Rizo a la salida del 7812 (rechazo 60 dB) | ≈ **0.5 mV** ✔ |

> **Si quieres margen real, sube a 4700 µF:** $V_{r(pp)} = 0.887$ V y
> $V_{min} = 15.38$ V. Es lo que yo haría; el capacitor cuesta 10 pesos más y
> te ahorra un dolor de cabeza en la demostración.

**Paso 5 — Potencia disipada en el regulador** (esto define el disipador):
$$P_D = (V_{DC} - V_{out})\,I_L = (15.32 - 12)(0.5) = \mathbf{1.66\ W}$$

**Paso 6 — Diodos.** PIV que ven: $2V_m = 33.9$ V; corriente promedio 0.5 A por
riel. Un **1N4007** (1 A, 1000 V) sobra por mucho. ✔

**Paso 7 — Transformador.** Corriente RMS del secundario ≈ 1.8 × $I_{DC}$ = 0.9 A
por riel. Un transformador **12-0-12 de 1 A** está al límite; **2 A** es la
elección correcta si vas a cargar ambos rieles a la vez.

**Paso 8 — Fusible del primario.**
$$I_{primario} \approx \frac{P_{secundario}}{V_{primario}\cdot\eta} = \frac{2\times(12)(0.5)}{127\times0.8} = 118\ \text{mA}$$
Usa un fusible **lento (T) de 250–500 mA** (holgado, para tolerar la corriente de
irrupción).

### 7.3 Lista de materiales (BOM)

| Cant | Componente | Especificación | Nota |
|---|---|---|---|
| 1 | Transformador | 127 V : 12-0-12 V, 2 A, con toma central | El componente más caro |
| 4 | Diodo | 1N4007 (o 1 puente W04M) | PIV 1000 V |
| 2 | Capacitor electrolítico | 2200–4700 µF / 35 V | Filtro principal |
| 2 | Capacitor electrolítico | 10 µF / 25 V | Salida |
| 4 | Capacitor cerámico | 0.33 µF y 0.1 µF | Entrada/salida de reguladores |
| 1 | Regulador | **7812** | +12 V |
| 1 | Regulador | **7912** | −12 V |
| 1 | Regulador | **7805** | +5 V (alimentado desde el riel de +12 V) |
| 3 | Disipador | TO-220, ~20 °C/W | Con pasta térmica |
| 1 | Aislador de mica + buje | Para el 7912 | **Obligatorio** si comparte disipador |
| 3 | LED + resistencia | LED 3 mm + 1 kΩ (para 5 V) / 4.7 kΩ (para 12 V) | Indicadores |
| 1 | Portafusible + fusible | 0.5 A tipo T | Primario |
| 1 | Interruptor | 127 V, 2 A | Primario |
| 1 | Clema / bornera | 3 vías | Salidas +12, GND, −12 |

**Nota sobre el 7805:** puedes alimentarlo desde el riel de +12 V ya regulado
(más limpio) o directamente desde el filtro. Si lo alimentas de +12 V, disipa
$(12-5)(I_{5V})$; a 500 mA son **3.5 W**, bastante calor. Si sólo necesitas
100 mA en 5 V, son 0.7 W y no hay problema.

### 7.4 Diseño del PCB (usando lo de Dibujo Asistido por Computadora)

**Software recomendado:** KiCad (gratis, profesional) o EasyEDA (en navegador).
Si tu profesor pide Proteus/ARES, también sirve.

**Flujo:** esquemático → asignar huellas (*footprints*) → *netlist* → colocar
componentes → rutear → verificar (DRC) → imprimir → transferir a baquelita →
atacar con cloruro férrico → perforar → soldar.

**Reglas de diseño concretas:**

| Regla | Valor | Por qué |
|---|---|---|
| Ancho de pista de potencia | **≥ 2 mm (80 mil)** para 1 A | Caída de voltaje y calentamiento |
| Ancho de pista de señal | 0.4–0.8 mm | Suficiente |
| Pistas del primario (127 V) | ≥ 2.5 mm, y **≥ 3 mm de separación** a todo lo demás | **Seguridad eléctrica** |
| Plano de tierra | Lo más ancho posible | Baja impedancia, menos ruido |
| Filtro → regulador | Lo más corto posible | Evita oscilación |
| $C_{in}$ del regulador | **Pegado a la pata** | Idem |
| Orientación de reguladores | Con las lengüetas hacia el borde | Espacio para disipadores |
| Marcas de polaridad | Serigrafía de + en electrolíticos y de banda en diodos | Evita errores al soldar |

**Método de tierra en estrella:** lleva todas las tierras a un solo punto físico
(la toma central del transformador o el negativo del filtro). Si haces una
cadena, la corriente de un riel genera caída en la pista y contamina la
referencia del otro. En una fuente dual esto se nota como zumbido.

### 7.5 Procedimiento de encendido (para no quemar nada)

1. **Antes de conectar:** revisa continuidad con el óhmetro. Comprueba que **no
   haya corto** entre +12 y GND, ni entre −12 y GND, ni entre +12 y −12.
2. Verifica **polaridad de los electrolíticos** y **orientación de los diodos**.
3. **Primer encendido sin carga y sin los reguladores** (si son de zócalo) para
   medir el voltaje del filtro: debe dar ~16 V y ~−16 V.
4. Apaga, coloca los reguladores, enciende y mide las salidas.
5. Con osciloscopio en **acoplamiento AC** y escala de 10 mV/div, mide el rizo de
   salida: debe ser de pocos mV.
6. Carga con una resistencia de potencia (24 Ω / 10 W da 500 mA a 12 V) y
   repite. Calcula la regulación de carga.
7. Toca los reguladores tras 10 minutos: si no puedes dejar el dedo, falta
   disipador.

---

## 8. Diseño térmico (el paso que todos olvidan)

Aquí se aplica directamente lo de **Fundamentos de termodinámica**: es la ley de
Ohm, pero con calor.

$$\boxed{T_J = T_A + P_D\left(\theta_{JC} + \theta_{CS} + \theta_{SA}\right)}$$

| Símbolo | Significado | Analogía eléctrica |
|---|---|---|
| $T_J$ | Temperatura de la unión (máx. 125–150 °C) | Voltaje en el nodo caliente |
| $T_A$ | Temperatura ambiente (usa 40 °C, no 25 °C) | Tierra |
| $P_D$ | Potencia disipada (W) | Corriente |
| $\theta_{JC}$ | Resistencia térmica unión–encapsulado (°C/W) | Resistencia |
| $\theta_{CS}$ | Encapsulado–disipador (pasta térmica, mica) | Resistencia |
| $\theta_{SA}$ | Disipador–ambiente | Resistencia |

**Valores típicos:**

| Caso | $\theta$ total |
|---|---|
| TO-220 **sin** disipador | ~65 °C/W |
| TO-220 con disipador pequeño de aletas | ~20 °C/W |
| TO-220 con disipador mediano | ~10 °C/W |
| $\theta_{JC}$ del 7812 (TO-220) | 5 °C/W |
| $\theta_{CS}$ con pasta térmica | 0.5–1 °C/W |
| $\theta_{CS}$ con mica + pasta | 1.5–2 °C/W |

### Cálculo para nuestra fuente

$P_D = 1.66$ W, $T_A = 40$ °C, $T_{J(max)} = 125$ °C.

**Sin disipador:** $T_J = 40 + 1.66(65) = 148\ °\text{C}$ ⟹ **excede el límite**.
El apagado térmico interno lo salvaría, pero la fuente se apagaría sola. ❌

**Resistencia térmica total permitida:**
$$\theta_{total} \le \frac{T_{J(max)} - T_A}{P_D} = \frac{125-40}{1.66} = 51.1\ °\text{C/W}$$

**Disipador necesario:**
$$\theta_{SA} \le 51.1 - \theta_{JC} - \theta_{CS} = 51.1 - 5 - 1 = 45.1\ °\text{C/W}$$

Un disipador chico de aletas (20 °C/W) cumple de sobra. Con él:
$$T_J = 40 + 1.66(5+1+20) = 83\ °\text{C}\quad ✔$$

> **Regla práctica de taller:** si vas a disipar más de 1 W en un TO-220,
> ponle disipador. Punto.

---

## 9. Protecciones y errores clásicos

### Protecciones que vale la pena incluir

| Protección | Cómo | Contra qué |
|---|---|---|
| Fusible en el **primario** | 0.5 A tipo T | Corto general, incendio |
| **Limitador de irrupción** | NTC de 10 Ω en serie con el primario | Fusible que salta al encender |
| **Diodo de retorno** en el regulador | 1N4007 de OUT a IN (cátodo a IN) | Descarga inversa del $C_{out}$ |
| **Diodo entre rieles** | 1N4007 de −12 a GND y de GND a +12 | Que un riel arranque antes que el otro |
| **Resistencia de descarga** | 10 kΩ / 1 W en el filtro | Que el capacitor quede cargado y te dé toques |
| **LED indicador** | Con su resistencia | Saber si está encendida |
| Limitación de corriente | Interna del 78xx | Corto en la salida |

### Errores clásicos de esta práctica

| Error | Consecuencia | Cómo evitarlo |
|---|---|---|
| Confundir el pinout del **79xx** | Regulador quemado (a veces con chispa) | Consultar el datasheet, no suponerlo |
| Atornillar 7812 y 7912 al **mismo disipador sin aislar** | Cortocircuito de la salida de +12 contra la entrada del −12 | Mica + buje aislante |
| Electrolítico al revés | Explota | Verificar la banda antes de soldar |
| Capacitor de filtro demasiado chico | El regulador cae por debajo del dropout, aparece zumbido de 120 Hz | Calcular $V_{min}$, no sólo el promedio |
| Sin disipador | Se apaga sola cada minuto (apagado térmico) | Calcular $P_D$ y $\theta$ |
| Medir el secundario con el multímetro en **DC** | "No da nada" | El secundario es AC: usa el rango AC |
| Tierra en cadena en vez de estrella | Zumbido y rieles desbalanceados | Tierra en estrella |
| Trabajar con la fuente conectada a 127 V | **Descarga eléctrica** | Desconectar SIEMPRE antes de tocar |

⚠️ **Seguridad.** El lado del primario tiene 127 V RMS (180 V de pico), que puede
matar. Nunca trabajes en el circuito conectado. Descarga los capacitores de
filtro con una resistencia antes de manipular; guardan energía durante minutos.

---

## 10. Resumen de la Unidad 2

### Fórmulas indispensables

$$V_m = \sqrt2\,V_{RMS} \qquad
V_{DC(media\ onda)} = \frac{V_m}{\pi} \qquad
V_{DC(onda\ completa)} = \frac{2V_m}{\pi}$$

$$V_{r(pp)} = \frac{I_L}{f_r C} \qquad
C = \frac{I_L}{f_r V_{r(pp)}} \qquad
r = \frac{V_{r(pp)}/(2\sqrt3)}{V_{DC}}\times100\%$$

$$R_{S(max)} = \frac{V_{in(min)}-V_Z}{I_{ZK}+I_{L(max)}} \qquad
I_{ZM} = \frac{P_Z}{V_Z}$$

$$V_{out(LM317)} = 1.25\left(1+\frac{R_2}{R_1}\right) \qquad
P_D = (V_{in}-V_{out})I_L \qquad
T_J = T_A + P_D\,\theta_{JA}$$

$$\%VR = \frac{V_{NL}-V_{FL}}{V_{FL}}\times100$$

### Autoevaluación

1. Un transformador de 18 V RMS alimenta un puente. ¿Cuál es el voltaje del
   capacitor de filtro sin carga?
2. ¿Por qué la frecuencia de rizo de un puente es 120 Hz y no 60 Hz?
3. Media onda con filtro capacitivo: ¿por qué el PIV es $2V_m$ y no $V_m$?
4. Calcula $C$ para $V_{r(pp)} = 1$ V con $I_L = 250$ mA en onda completa.
5. ¿Qué pasa si el valle del rizo cae por debajo del dropout del 7812?
6. Zener de 9.1 V, 1 W, $I_{ZK} = 5$ mA. $V_{in} = 14\pm1$ V, $I_L$ = 0–40 mA.
   Diseña $R_S$ y verifica potencias.
7. Un 7805 recibe 15 V y entrega 800 mA. ¿Cuánta potencia disipa? ¿Necesita
   disipador si $\theta_{JA}$ sin disipador es 65 °C/W y $T_A = 35$ °C?
8. ¿Por qué el 7912 no puede compartir disipador con el 7812 sin aislante?
9. Sin carga tu fuente da 12.4 V y con 500 mA da 12.1 V. ¿Cuál es la regulación
   de carga?
10. ¿Por qué una fuente conmutada es más eficiente que una lineal?

<details><summary><b>Respuestas</b></summary>

1. $V_m = 18\sqrt2 = 25.46$ V; menos 2 diodos del puente = **24.06 V**.
2. Porque el puente rectifica **ambos** semiciclos: en cada periodo de la línea
   (16.67 ms) hay dos picos, así que el rizo tiene periodo de 8.33 ms → 120 Hz.
3. Porque el capacitor queda cargado a $+V_m$ y, en el semiciclo negativo, la
   entrada está en $-V_m$: el diodo ve la diferencia, $2V_m$.
4. $C = 0.25/(120\times1) = 2083\ \mu\text{F}$ → **2200 µF**.
5. El regulador pierde la regulación durante ese instante: aparece rizo de
   120 Hz en la salida (zumbido) y baja el voltaje medio.
6. $R_{S(max)} = (13-9.1)/(0.005+0.040) = 3.9/0.045 = 86.7\ \Omega$ → usa
   **82 Ω**. $I_{Z(max)} = (15-9.1)/82 = 72$ mA → $P_Z = 9.1\times0.072 = 0.65$ W
   (cabe en 1 W ✔). $P_{R_S} = (15-9.1)^2/82 = 0.42$ W → resistencia de **1 W**.
7. $P_D = (15-5)(0.8) = \mathbf{8\ W}$. Sin disipador:
   $T_J = 35 + 8(65) = 555\ °$C. **Absolutamente necesita disipador**, y grande:
   $\theta_{total} \le (125-35)/8 = 11.25$ °C/W ⟹ $\theta_{SA}\le5.25$ °C/W.
   Es un caso donde deberías bajar el voltaje de entrada o usar una conmutada.
8. Porque en el 7912 la lengüeta metálica está conectada a la **entrada**
   (−16 V), mientras que en el 7812 está a **GND**. Atornillarlos juntos
   cortocircuita −16 V con tierra.
9. $\%VR = (12.4-12.1)/12.1\times100 = \mathbf{2.48\ \%}$.
10. Porque el elemento de paso trabaja **conmutando** (o está en corte, con
    corriente cero, o en saturación, con voltaje casi cero): en ambos estados
    $P = VI \approx 0$. El lineal, en cambio, tiene voltaje **y** corriente
    simultáneamente, y ese producto es calor obligatorio.
</details>

---

**Anterior:** [← 02 · Unidad 1](02-u1-semiconductores-y-diodos.md) ·
**Siguiente:** [04 · Unidad 3a — Transistor bipolar (BJT) →](04-u3-bjt.md)
