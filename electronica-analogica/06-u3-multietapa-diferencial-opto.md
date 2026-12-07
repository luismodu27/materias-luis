# 06 · Unidad 3c — Sistemas multietapa, Darlington, amplificador diferencial y optoacopladores

**Temas oficiales:** 3.3 Sistemas multietapa (3.3.1 circuitos mixtos BJT-FET,
3.3.2 transistor Darlington, 3.3.3 amplificador diferencial) y 3.4 Optotransistores
(3.4.1 optoaisladores con salida a transistor y a Darlington, 3.4.2 con salida de
compuerta lógica, 3.4.3 optointerruptores reflectivos y de ranura).

> **Este archivo es el puente hacia la Unidad 4.** El amplificador diferencial
> de §3 **es literalmente la etapa de entrada de un amplificador operacional**.
> Cuando en la Unidad 4 se hable de "entrada inversora", "entrada no inversora" y
> "CMRR", te estarás refiriendo a este circuito.

**Contenido**
1. [Amplificadores multietapa y acoplamiento](#1-amplificadores-multietapa-y-tipos-de-acoplamiento-tema-33)
2. [Circuitos mixtos BJT-FET y cascode](#2-circuitos-mixtos-bjt-fet-y-cascode-tema-331)
3. [El amplificador diferencial](#3-el-amplificador-diferencial-tema-333)
4. [El transistor Darlington](#4-el-transistor-darlington-tema-332)
5. [Optoacopladores](#5-optoacopladores-y-optotransistores-tema-34)
6. [Resumen y autoevaluación](#6-resumen-y-autoevaluación)

---

## 1. Amplificadores multietapa y tipos de acoplamiento (tema 3.3)

### 1.1 Por qué encadenar etapas

Una sola etapa rara vez cumple **todos** los requisitos a la vez. Encadenando,
cada etapa se especializa:

```
   sensor ──► ETAPA 1 ──────► ETAPA 2 ──────► ETAPA 3 ──► carga
              (entrada)       (ganancia)      (salida)
              Z_in alta       A_v alta        Z_out baja
              bajo ruido                      alta corriente
              JFET o CC       EC              seguidor emisor
```

### 1.2 La ganancia total y el efecto de carga

$$\boxed{A_{v(total)} = A_{v1}\times A_{v2}\times A_{v3}\cdots}$$

$$A_{v(total)}\big|_{dB} = A_{v1}\big|_{dB} + A_{v2}\big|_{dB} + \cdots$$

> **La trampa que cuesta puntos:** $A_{v1}$ debe calcularse **con la impedancia de
> entrada de la etapa 2 como carga**. Es decir, en las fórmulas de la etapa 1,
> $R_L = Z_{i2}$. Si usas la ganancia en vacío de cada etapa y las multiplicas,
> tu resultado saldrá demasiado alto.

**Ejemplo.** Dos etapas EC de $A_v = -70$ y $A_v = -50$ (ya calculadas con
carga): $A_{total} = (-70)(-50) = \mathbf{+3500}$, o $\mathbf{70.9}$ dB. Nota que
**dos inversiones se cancelan**: la salida está en fase con la entrada.

### 1.3 Tipos de acoplamiento entre etapas

| Tipo | Cómo | Ventajas | Desventajas |
|---|---|---|---|
| **RC / capacitivo** | Capacitor en serie | Cada etapa se polariza independientemente; el más fácil de diseñar | **No pasa DC**; el capacitor limita $f_L$; ocupa espacio |
| **Directo** | Colector de una a base de la siguiente | Responde desde **DC**; sin capacitores; ideal para CI | Las polarizaciones **se acoplan**: un corrimiento térmico en la etapa 1 se amplifica en todas las demás (*deriva*) |
| **Por transformador** | Devanados acoplados | Acopla impedancias; aísla; permite clase B con toma central | Caro, voluminoso, mala respuesta en frecuencia |
| **Óptico** | LED + fototransistor | **Aislamiento galvánico total** (§5) | Lento, no lineal |

> **Por qué importa:** el acoplamiento **directo** es el que se usa dentro de un
> amplificador operacional, y es la razón de que un AO responda hasta DC
> (puedes amplificar el voltaje de un termopar, que no varía). También es la
> razón de que exista el **voltaje de offset**: la deriva de la primera etapa se
> amplifica por todo el resto.

---

## 2. Circuitos mixtos BJT-FET y cascode (tema 3.3.1)

### 2.1 La combinación clásica: JFET seguido de BJT

```
   v_in ──► [ JFET, fuente común ] ──► [ BJT, emisor común ] ──► [ seguidor emisor ] ──► carga
             Z_in = 10 MΩ                 A_v = −100                  Z_out = 30 Ω
             bajo ruido                                                
```

**Por qué es la combinación ganadora:** el FET aporta lo que al BJT le falta
(impedancia de entrada enorme y bajo ruido) y el BJT aporta lo que al FET le falta
(ganancia alta, porque $g_m$ del BJT es mucho mayor a igual corriente).

**Aplicación directa en Mecatrónica:** cualquier sensor de alta impedancia
(piezoeléctrico, pH-metro, fotodiodo, micrófono de condensador) **exige** una
primera etapa FET. Si le pones un BJT, la impedancia de entrada de kΩ carga el
sensor y la señal desaparece.

### 2.2 Cascode: EC + BC (o SC + GC)

```
              V_CC
               │
              [R_C]
               │
               ├────── v_out
               │ C
        ┌──────┤ Q2  ← BASE COMÚN (base fija por un divisor)
        │      │ E
       ===     ├──────┐
        │      │ C    │
       GND     │ Q1   │  ← EMISOR COMÚN
   v_in ───────┤ B    │
               │ E    │
              [R_E]───┘
               │
              GND
```

**La idea:** Q1 (emisor común) tiene ganancia de voltaje **≈ 1** porque su carga
es la impedancia de entrada de Q2, que es $r_e$ (bajísima). Como
$C_{Mi}=C_{bc}(1+|A_v|)$ y aquí $|A_v|\approx1$, **el efecto Miller desaparece**.
Q2 (base común) aporta toda la ganancia de voltaje y no sufre Miller porque su
base está a tierra en AC.

**Resultado:** ganancia alta **y** ancho de banda alto simultáneamente. Es la
topología estándar en amplificadores de RF y en los circuitos integrados.

---

## 3. El amplificador diferencial (tema 3.3.3)

**El circuito más importante de toda la electrónica analógica.** Es la entrada
de todo amplificador operacional, de todo comparador y de todo amplificador de
instrumentación.

### 3.1 El circuito

```
                    +V_CC
             ┌────────┴────────┐
            [R_C]            [R_C]
             │                 │
        v_o1 ├─────┐     ┌─────┤ v_o2
             │ C   │     │   C │
     v_1 ────┤ Q1  │     │  Q2 ├──── v_2
             │ E   │     │   E │
             └──┬──┘     └──┬──┘
                └─────┬─────┘
                      │
                    [R_E]  ← "cola" (tail). Idealmente una FUENTE DE CORRIENTE
                      │
                    −V_EE
```

Dos transistores **idénticos** (apareados), con emisores unidos a una resistencia
(o fuente de corriente) común.

### 3.2 Cómo funciona: los dos modos

**La cola fija la corriente total:** $I_{E1}+I_{E2} = I_{cola} \approx$ constante.
Ésa es la clave de todo.

**Modo diferencial** — las entradas se mueven en **sentidos opuestos**
($v_1 \uparrow$, $v_2\downarrow$):
- Q1 toma más corriente, Q2 toma menos, pero la suma es constante.
- El voltaje del nodo común de emisores **no se mueve** (es una "tierra virtual"
  para la señal diferencial).
- $v_{o1}$ baja y $v_{o2}$ sube: **se amplifica mucho**.

**Modo común** — las entradas se mueven **juntas**, en el mismo sentido:
- Ambos quieren tomar más corriente, pero la cola no lo permite.
- El voltaje de emisores **sube con las entradas**, así que $V_{BE}$ apenas
  cambia.
- $I_C$ casi no varía: **la señal común se rechaza**.

> **Ésta es la magia del circuito:** amplifica la **diferencia** entre sus
> entradas y **rechaza** lo que ambas tienen en común. Y "lo que ambas tienen en
> común" es, típicamente, **el ruido captado por los cables** (interferencia de
> 60 Hz, ruido de motores, EMI). Por eso los sensores industriales se cablean con
> par trenzado y señal diferencial.

### 3.3 Ganancias

Cualquier par de entradas se descompone en:

$$v_d = v_1 - v_2 \qquad\qquad v_{cm} = \frac{v_1+v_2}{2}$$

**Ganancia diferencial** (salida tomada de un solo colector, *single-ended*):
$$\boxed{A_d = \frac{R_C}{2r_e}}$$

**Ganancia diferencial** (salida entre los dos colectores, *balanceada*):
$$A_{d(bal)} = \frac{R_C}{r_e} \qquad (\text{el doble})$$

**Ganancia en modo común** (salida simple):
$$\boxed{A_{cm} = -\frac{R_C}{2R_E+r_e} \approx -\frac{R_C}{2R_E}}$$

**Razón de rechazo en modo común (CMRR):**
$$\boxed{CMRR = \left|\frac{A_d}{A_{cm}}\right| \approx \frac{R_E}{r_e}} \qquad\qquad CMRR_{dB}=20\log_{10}(CMRR)$$

### 3.4 Ejemplo numérico

$V_{CC}=+12$ V, $V_{EE}=-12$ V, $R_C=10$ kΩ, $R_E=10$ kΩ, transistores apareados.

$$I_{cola} = \frac{12-0.7}{10\ \text{k}\Omega} = 1.13\ \text{mA} \quad\Rightarrow\quad I_E \text{ por transistor} = 0.565\ \text{mA}$$
$$r_e = \frac{26\ \text{mV}}{0.565\ \text{mA}} = 46.0\ \Omega$$
$$A_d = \frac{10\,000}{2(46.0)} = \mathbf{108.7} \qquad A_{cm} = -\frac{10\,000}{20\,000} = \mathbf{-0.5}$$
$$CMRR = \frac{108.7}{0.5} = 217 \;\Rightarrow\; \mathbf{46.7\ dB}$$

### 3.5 La mejora clave: sustituir $R_E$ por una fuente de corriente

$CMRR \approx R_E/r_e$ ⟹ **para mejorar el CMRR hay que aumentar $R_E$**. Pero
si subes $R_E$, con $V_{EE}$ fijo la corriente cae y $r_e$ crece: no ganas nada.

**La solución:** una **fuente de corriente** tiene resistencia **dinámica**
altísima ($r_o = V_A/I_C$, del orden de 1 MΩ) pero fija una corriente DC cómoda.
Es exactamente lo que necesitas.

Con $r_o = 1$ MΩ en lugar de $R_E$:
$$A_{cm} = -\frac{10\,000}{2\times10^6} = -0.005 \quad\Rightarrow\quad CMRR = \frac{108.7}{0.005} = 21\,731 \;\Rightarrow\; \mathbf{86.7\ dB}$$

**Ganaste 40 dB (un factor de 100) sin tocar la ganancia diferencial.** Por eso
**todos** los amplificadores operacionales usan una fuente de corriente en la
cola. Un LM741 tiene CMRR de 90 dB; un INA128 de instrumentación llega a 120 dB.

### 3.6 Del par diferencial al amplificador operacional

```
   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
   │ PAR          │   │ ETAPA DE     │   │ ETAPA DE     │
   │ DIFERENCIAL  │──►│ GANANCIA     │──►│ SALIDA       │──► v_out
   │ (esta §)     │   │ (EC + carga  │   │ (seguidor    │
   │              │   │  activa)     │   │  clase AB)   │
   └──────────────┘   └──────────────┘   └──────────────┘
    A_d ≈ 100          A_v ≈ 1000         A_v ≈ 1
    CMRR alto          acoplada           Z_out baja
    Z_in alta          directamente       ±25 mA
    ↑ ↑
   (−)(+)  ← LAS ENTRADAS INVERSORA Y NO INVERSORA DEL AO SON ESTAS DOS BASES
```

$$A_{OL} \approx 100\times1000\times1 = 100\,000 \quad(100\ \text{dB})$$

**Ése es exactamente el esquema interno del tema 4.2 de la Unidad 4.** El AO no
es magia: es el par diferencial de esta sección, seguido de más ganancia y de un
buffer de salida.

**La entrada "−" es la base de Q1** (donde una subida hace bajar la salida) y
la **"+" es la base de Q2**.

### 3.7 Voltaje de offset: por qué existe

En teoría, con $v_1=v_2$ la salida debería ser cero. En la práctica los dos
transistores **nunca son exactamente iguales** (dispersión de fabricación en
$\beta$, en $V_{BE}$, en $R_C$), así que hay un pequeño desbalance. El
**voltaje de offset de entrada** $V_{OS}$ es el voltaje que hay que aplicar entre
las entradas para que la salida sea realmente cero.

En un CI, los dos transistores del par se fabrican **uno junto al otro en la misma
oblea**, en la misma operación, con la misma orientación (y a veces entrelazados,
*interdigitados*), justamente para que sus parámetros sean lo más idénticos
posible. Aun así, quedan mV de offset. Volveremos a esto en la
[Unidad 4 §3](07-u4-amplificadores-operacionales.md).

---

## 4. El transistor Darlington (tema 3.3.2)

### 4.1 El circuito

Dos transistores en cascada directa donde **el emisor del primero alimenta la
base del segundo**:

```
        C (común)
        │
   ┌────┼────┐
   │    │    │
   │  ┌─┴─┐  │
 B ┼──┤Q1 │  │
   │  └─┬─┘  │
   │    │  ┌─┴─┐
   │    └──┤Q2 │
   │       └─┬─┘
   └─────────┼──── E
             │
```

$$\boxed{\beta_{total} = \beta_1 \times \beta_2}$$

> **Ejemplo.** Dos transistores de $\beta=100$ dan $\beta_{total}=10\,000$.
> Un TIP120 comercial garantiza $h_{FE}\ge 1000$ a 3 A.

### 4.2 Ventajas y desventajas

| ✔ Ventajas | ✖ Desventajas |
|---|---|
| $\beta$ enorme ⟹ corriente de base mínima (un pin de micro puede manejar 5 A) | **$V_{BE}$ = 2 × 0.7 = 1.4 V** (dos uniones en serie) |
| Impedancia de entrada altísima ($\beta_1\beta_2 R_E$) | **$V_{CE(sat)}\approx0.7$–1 V**, no 0.2 V ⟹ **disipa mucho más** |
| Ideal para etapas de salida de potencia y seguidores | **Lento**: $t_s$ se suma; malo para PWM rápido |
| Existe encapsulado (TIP120/122, MJ3001) | Corrientes de fuga multiplicadas ⟹ menos estable térmicamente |

> **La desventaja que importa en la práctica:** con $V_{CE(sat)}=1$ V manejando
> 5 A, un Darlington disipa **5 W**. Un MOSFET con $R_{DS(on)}=30$ mΩ disipa
> $5^2\times0.03 = 0.75$ W. **Por eso hoy se prefiere el MOSFET** en cualquier
> aplicación de conmutación de potencia. El Darlington sobrevive en circuitos
> donde ya existe el diseño o donde se necesita un dispositivo controlado por
> corriente.

### 4.3 Par Sziklai (Darlington complementario)

```
        C
        │
   ┌────┴────┐
   │       ┌─┴─┐
 B ┼───────┤Q1 │ NPN
   │       └─┬─┘
   │      ┌──┴──┐
   │      │ Q2  │ PNP
   │      └──┬──┘
   └─────────┴──── E
```

Un NPN y un PNP. **Ventaja: $V_{BE}$ total = 0.7 V** (una sola unión), no 1.4 V.
Mantiene $\beta_{total}=\beta_1\beta_2$.

Se usa en etapas de salida de audio "cuasi-complementarias", donde permite usar
dos transistores de potencia NPN (más baratos y con mejores parámetros que los
PNP equivalentes) en ambas ramas.

### 4.4 Darlington como driver desde microcontrolador

El circuito integrado **ULN2003 / ULN2803** contiene 7 u 8 Darlingtons con
diodos volantes ya incluidos. Es la forma más rápida de manejar relevadores,
motores paso a paso unipolares y solenoides desde un micro.

```
   Pin del micro ──[ULN2003]── carga a +12 V (por el lado bajo)
   3.3 V / 5 V,      con diodos de protección internos
   sólo ~1 mA        hasta 500 mA por canal
```

**Limitación:** su $V_{CE(sat)}$ de ~1.1 V lo hace inadecuado para cargas de
5 V (perderías el 22 % del voltaje) y para corrientes grandes.

---

## 5. Optoacopladores y optotransistores (tema 3.4)

### 5.1 Qué son y para qué sirven

Un **optoacoplador** (u optoaislador) es un LED y un fotodetector encapsulados
juntos, ópticamente acoplados y **eléctricamente aislados**.

```
   ┌──────────────────────────────┐
   │  ánodo ──►│──┐    ┌─── C     │
   │           LED│ ~~ │          │  ~~ = luz
   │  cátodo ─────┘    └─── E     │
   │              ⇡              │
   │      AISLAMIENTO GALVÁNICO   │
   │      (2500 – 7500 V RMS)     │
   └──────────────────────────────┘
     lado de entrada    lado de salida
     (control)          (potencia)
```

**Para qué sirve en Mecatrónica** (esto es lo que hay que entender):

| Problema | Cómo lo resuelve el optoacoplador |
|---|---|
| Un motor de 220 V y un micro de 3.3 V en el mismo tablero | Rompe la conexión eléctrica: un rayo en el motor no llega al micro |
| Lazos de tierra que meten ruido de 60 Hz | Al no haber conexión metálica, no hay lazo |
| Un fallo en la etapa de potencia destruiría el micro | Aísla: la sobretensión no cruza |
| Señales entre equipos con tierras distintas | Cada lado con su referencia |
| Seguridad ante el usuario (normas) | Barrera de seguridad certificada |

### 5.2 El parámetro clave: CTR

$$\boxed{CTR = \frac{I_C}{I_F}\times100\ \%}$$

*(Current Transfer Ratio: razón de transferencia de corriente.)*

| Salida | CTR típico | Ejemplos |
|---|---|---|
| Transistor | 20 – 100 % | 4N25, 4N35, PC817 |
| **Darlington** | **500 – 5000 %** | 4N32, 4N33, 6N138 |
| Compuerta lógica | (no aplica: es digital) | 6N137, H11L1 |
| TRIAC / SCR | (para AC) | MOC3021, MOC3041 |

> ⚠️ **El CTR se degrada con el tiempo** (el LED envejece: pierde 20–50 % de
> eficiencia en años) **y baja con la temperatura**. **Diseña siempre con el CTR
> mínimo del datasheet, no con el típico**, y déjale margen.

### 5.3 Optoaisladores con salida a transistor y a Darlington (tema 3.4.1)

**Salida a transistor — el 4N25 / 4N35 / PC817:**

```
        +5 V (lado micro)              +24 V (lado carga)
          │                              │
   pin ──[R1]──►|──┐              ┌─────[R_C]
   micro       LED │              │      │
                   └── GND        │      ├──── salida
                                  │      │ C
                                  └──────┤ (fototransistor)
                                         │ E
                                        GND (¡tierra DISTINTA!)
```

**Diseño (ejemplo con 4N35, $CTR_{min}=100$ %):**

1. **Corriente que necesitas a la salida:** digamos $I_C = 5$ mA.
2. **Corriente del LED:** $I_F = I_C/CTR_{min} = 5\ \text{mA}/1.0 = 5$ mA.
   *(Con margen: usa 10 mA para tolerar el envejecimiento.)*
3. **Resistencia del LED** ($V_F\approx1.2$ V, desde 5 V):
   $$R_1 = \frac{5-1.2}{0.005} = 760\ \Omega \;\to\; \mathbf{680\ \Omega}$$
4. **Resistencia de colector** (para saturar con $V_{CE(sat)}=0.3$ V desde 5 V):
   $$R_C = \frac{5-0.3}{0.005} = 940\ \Omega \;\to\; \mathbf{1\ k\Omega}$$

> **Nota importante:** el fototransistor es **lento** (t_r ≈ 2–5 µs en el 4N35).
> Sirve perfectamente para señales de control, encendido/apagado y hasta unos
> 10 kHz, pero **no** para comunicación serial rápida ni PWM de alta frecuencia.

**Salida a Darlington — el 4N32 / 4N33:**

Mismo principio pero con un Darlington como fotodetector. **CTR de 500 %** o más:
con sólo 1 mA en el LED obtienes 5 mA de salida. Ideal cuando el lado de control
tiene poquísima corriente disponible.

**El precio:** es aún **más lento** (decenas de µs) y su $V_{CE(sat)}$ es de ~1 V.

### 5.4 Optoaisladores con salida de compuerta lógica (tema 3.4.2)

Aquí la salida no es un transistor analógico sino una **compuerta lógica
completa** (con Schmitt trigger y salida totem-pole o colector abierto).

```
   ┌────────────────────────────────┐
   │  ──►│──   ~~   ┌───┐           │
   │    LED         │ ⊐ ├── OUT     │  ⊐ = Schmitt trigger + buffer
   │                └─┬─┘           │
   │                V_CC, GND       │
   └────────────────────────────────┘
```

**Ventajas decisivas frente al fototransistor:**

| Característica | Salida transistor | **Salida lógica** |
|---|---|---|
| Velocidad | 2–10 µs | **10–100 ns** (hasta 10 Mbit/s) |
| Salida | Analógica, hay que saturarla | **Niveles digitales limpios** |
| Flancos | Lentos y dependientes del CTR | **Rápidos, con histéresis** |
| CTR importa | Sí, mucho | **No** (se compensa internamente) |
| Necesita $V_{CC}$ del lado de salida | No | **Sí** |

**Ejemplos:** **6N137** (10 Mbit/s, el estándar), HCPL-2601, H11L1 (Schmitt
trigger), ADuM1201 (aislador digital moderno con acoplamiento magnético).

**Dónde se usan en Mecatrónica:**
- **Buses de campo aislados:** RS-485, CAN, Modbus, Profibus.
- **Realimentación de encoder** desde un motor a alto voltaje.
- **Comunicación serial** entre tarjetas con tierras distintas.
- **Interfaces de programación** aisladas (programadores de PLC).

> **Requisito de montaje:** un capacitor de desacoplo de **100 nF pegado a las
> patas $V_{CC}$-GND del lado de salida**. Sin él, el 6N137 oscila. Viene
> explícito en el datasheet y es la causa número uno de fallas con este chip.

### 5.5 Optointerruptores reflectivos y de ranura (tema 3.4.3)

Aquí LED y fotodetector **no están ópticamente sellados**: el camino de la luz
está expuesto para que un objeto lo interrumpa o lo refleje. **Son sensores, no
aisladores.**

#### (a) De ranura (*slotted* / herradura / transmisivo)

```
      ┌───┐   ranura   ┌───┐
      │LED│─ ─ ─│─ ─ ─►│FT │      El objeto entra en la ranura
      └───┘     ▲      └───┘      e INTERRUMPE el haz
                │
             objeto
```

- El emisor y el detector se **miran de frente**, separados 3–10 mm.
- Salida: **objeto presente = haz bloqueado = fototransistor en corte**.
- **Muy confiable** (no depende del color ni de la reflectividad del objeto).

**Aplicaciones en Mecatrónica:**
- **Encoders incrementales** de eje: un disco ranurado gira en la ranura y genera
  pulsos ⟹ mides **posición, velocidad y sentido de giro** (con dos canales en
  cuadratura, A y B).
- **Finales de carrera sin contacto** (*home switch*) en impresoras 3D y CNC.
- Contadores de piezas en bandas transportadoras.
- Detección de fin de papel/cinta.

**Ejemplos:** H21A1, GP1A57HRJ00, TCST2103, ITR9608.

#### (b) Reflectivo (*reflective*)

```
      ┌───┐ ┌───┐
      │LED│ │FT │      Emisor y detector apuntan al MISMO lado
      └─┬─┘ └─▲─┘
        │     │        La luz sale, rebota en la superficie
        ▼     │        y regresa al detector
   ═══════════════
     superficie
```

- Salida: **superficie clara/reflejante ⟹ mucha luz de regreso ⟹ conduce.
  Superficie oscura ⟹ poca luz ⟹ corte.**
- Sensible al **color**, a la **distancia** y a la **luz ambiente** (por eso casi
  todos usan **infrarrojo** y algunos **modulan** el LED para filtrar la luz del
  sol).

**Aplicaciones en Mecatrónica:**
- **Robots seguidores de línea** (la aplicación estrella en proyectos escolares).
- Detección de presencia de objeto a corta distancia.
- Lectura de marcas o códigos impresos.
- Encoders de rueda con disco impreso blanco/negro.
- Sensores de nivel y de fin de rollo.

**Ejemplos:** **CNY70** (el clásico, 0–5 mm), **TCRT5000** (0.2–15 mm, con
filtro de luz diurna), QRE1113, QRD1114.

#### Circuito típico del CNY70 (seguidor de línea)

```
        +5 V
         │
    ┌────┴────┐
   [220Ω]    [10kΩ]        220 Ω → I_LED ≈ (5−1.25)/220 = 17 mA
    │         │
   ►│ LED     ├──── salida analógica ──► ADC del micro
    │ IR      │ C                        (o comparador/Schmitt
    │  CNY70  ┤ fototransistor            para salida digital)
    │         │ E
   GND       GND
```

**Consejos prácticos:**
- La resistencia de colector (10 kΩ) determina la sensibilidad: súbela si el
  contraste es bajo, bájala si se satura.
- Si necesitas salida **digital**, pásala por un **comparador con histéresis**
  (Schmitt trigger — ver [Unidad 4 §6](07-u4-amplificadores-operacionales.md)).
  Sin histéresis, la salida oscila en el borde de la línea.
- **Calibra** en el sitio: lee el valor sobre blanco y sobre negro, y usa el
  punto medio como umbral. La luz ambiente cambia todo.
- Protege de la luz ambiente con una carcasa opaca.

### 5.6 Tabla de selección de optoacopladores

| Necesito | Uso |
|---|---|
| Aislar una señal de control lenta | 4N25 / 4N35 / PC817 |
| Aislar con muy poca corriente disponible | 4N32 / 4N33 (Darlington) |
| Aislar comunicación digital rápida | **6N137** o ADuM120x |
| Disparar una carga de 127/220 V AC | **MOC3021** (sin cruce por cero) o **MOC3041** (con cruce por cero) + TRIAC |
| Detectar interrupción de un haz (encoder, fin de carrera) | H21A1 (ranura) |
| Detectar reflectividad (línea, presencia) | **CNY70 / TCRT5000** |
| Realimentación aislada en una fuente conmutada | PC817 + TL431 |

---

## 6. Resumen y autoevaluación

### Lo esencial

1. **Multietapa:** $A_{total} = A_1 A_2 \cdots$, pero **calcula cada etapa con la
   $Z_{in}$ de la siguiente como carga**.
2. **Acoplamiento:** RC (fácil, no pasa DC), directo (pasa DC, deriva), por
   transformador (acopla impedancias), óptico (aísla).
3. **BJT + FET:** el FET al frente (alta $Z_{in}$, bajo ruido), el BJT en medio
   (ganancia), un seguidor al final (baja $Z_{out}$).
4. **Cascode:** EC + BC ⟹ mata el efecto Miller ⟹ ganancia alta con ancho de
   banda alto.
5. **Diferencial:** amplifica $v_1-v_2$, rechaza lo común.
   $A_d = R_C/2r_e$, $A_{cm}\approx -R_C/2R_E$, $CMRR \approx R_E/r_e$.
   **Fuente de corriente en la cola ⟹ CMRR altísimo.**
6. **El par diferencial es la entrada del amplificador operacional.**
7. **Darlington:** $\beta_1\beta_2$, pero $V_{BE}=1.4$ V, $V_{CE(sat)}\approx1$ V
   y es lento. Sziklai lo arregla ($V_{BE}=0.7$ V).
8. **Optoacoplador:** aísla galvánicamente. $CTR = I_C/I_F$. Diseña con el
   **CTR mínimo**.
9. **Salida lógica (6N137)** cuando necesitas velocidad; **Darlington (4N33)**
   cuando necesitas ganancia.
10. **Optointerruptor de ranura** = encoder / fin de carrera.
    **Reflectivo (CNY70)** = seguidor de línea / detección de superficie.

### Autoevaluación

1. Dos etapas con $A_{v1}=-80$ y $A_{v2}=-40$: ¿ganancia total en veces y en dB?
   ¿Está la salida en fase con la entrada?
2. ¿Por qué NO puedes multiplicar las ganancias en vacío de cada etapa?
3. ¿Qué ventaja tiene el acoplamiento directo y qué problema trae?
4. ¿Por qué la primera etapa de un preamplificador de micrófono de condensador
   debe ser FET?
5. Par diferencial con $R_C=15$ kΩ, $R_E=12$ kΩ, $V_{EE}=-15$ V. Calcula
   $I_{cola}$, $r_e$, $A_d$ (salida simple), $A_{cm}$ y CMRR en dB.
6. En el problema anterior, si sustituyes $R_E$ por una fuente de corriente de
   $r_o=800$ kΩ que da la misma corriente, ¿cuál es el nuevo CMRR en dB?
7. ¿Por qué un Darlington tiene $V_{BE}=1.4$ V?
8. Un TIP120 conmuta 4 A con $V_{CE(sat)}=1.1$ V. ¿Cuánta potencia disipa?
   Compáralo con un IRLZ44N ($R_{DS(on)}=22$ mΩ).
9. Optoacoplador con $CTR_{min}=50$ %: necesitas 8 mA de salida. ¿Qué $I_F$
   necesitas y qué resistencia desde 5 V ($V_F=1.2$ V)?
10. ¿Qué tipo de optointerruptor usarías para (a) un encoder de eje de motor,
    (b) un robot seguidor de línea, (c) detectar el fin de carrera de un eje de
    impresora 3D?

<details><summary><b>Respuestas</b></summary>

1. $A_{total}=(-80)(-40)=\mathbf{+3200}$ ⟹ $20\log(3200)=\mathbf{70.1}$ dB.
   Sí: dos inversiones de 180° suman 360°, así que **está en fase**.
2. Porque la etapa 2 **carga** a la etapa 1: la impedancia de entrada de la 2 es
   la $R_L$ de la 1. Ignorarlo sobreestima la ganancia (a veces por mucho, si
   $Z_{i2}$ es comparable a $R_{C1}$).
3. **Ventaja:** responde desde DC (0 Hz) y no requiere capacitores, lo que
   permite integrarlo. **Problema:** las polarizaciones quedan acopladas, así que
   cualquier deriva térmica de la primera etapa se amplifica por toda la cadena
   (esto es el origen del voltaje de offset del AO).
4. Porque un micrófono de condensador es una fuente de **altísima impedancia**
   (cientos de MΩ). Un BJT, con $Z_{in}$ de kΩ, formaría un divisor que atenuaría
   la señal casi por completo. El FET, con $Z_{in}$ de MΩ, no la carga.
5. $I_{cola} = (15-0.7)/12\text{k} = 1.192$ mA ⟹ $I_E = 0.596$ mA por transistor.
   $r_e = 26/0.596 = 43.6\ \Omega$.
   $A_d = 15\,000/(2\times43.6) = \mathbf{172}$.
   $A_{cm} = -15\,000/24\,000 = \mathbf{-0.625}$.
   $CMRR = 172/0.625 = 275 \Rightarrow \mathbf{48.8\ dB}$.
6. $A_{cm} = -15\,000/(2\times800\,000) = -0.009375$.
   $CMRR = 172/0.009375 = 18\,347 \Rightarrow \mathbf{85.3\ dB}$.
   **Ganó 36.5 dB.**
7. Porque hay **dos uniones base-emisor en serie** entre la base del Darlington y
   el emisor de salida: la de Q1 y la de Q2, 0.7 V cada una.
8. TIP120: $P = 1.1\times4 = \mathbf{4.4}$ W (necesita disipador grande).
   IRLZ44N: $P = 4^2\times0.022 = \mathbf{0.35}$ W. **12.6 veces menos.**
9. $I_F = 8\ \text{mA}/0.50 = \mathbf{16\ mA}$ (y con margen por envejecimiento,
   usa 20 mA). $R = (5-1.2)/0.016 = 237\ \Omega \to \mathbf{220\ \Omega}$.
10. (a) **De ranura** con disco ranurado (dos canales en cuadratura para saber el
    sentido). (b) **Reflectivo** (CNY70 o TCRT5000). (c) **De ranura**, con una
    banderita en el carro: es inmune al polvo, al color y a la luz ambiente, y no
    tiene rebote mecánico.
</details>

---

**Anterior:** [← 05 · Unidad 3b — FET](05-u3-fet.md) ·
**Siguiente:** [07 · Unidad 4 — Amplificadores operacionales →](07-u4-amplificadores-operacionales.md)
