# 08 · Formulario completo de Electrónica Analógica

> **Cómo usarlo:** imprímelo a dos caras. Cada fórmula viene con su **condición
> de validez**, que es lo que se olvida en el examen. Si tu profesor permite
> formulario, éste es el que llevas.

---

## Constantes y conversiones

| Constante | Valor |
|---|---|
| Voltaje térmico $V_T = kT/q$ (a 300 K) | **25.9 mV ≈ 26 mV** |
| Barrera del Si / Ge / Schottky | 0.7 V / 0.3 V / 0.2–0.4 V |
| $V_{BE}$ activa / saturación | 0.7 V / 0.8–1.0 V |
| $V_{CE(sat)}$ típico | 0.2 V |
| Línea eléctrica (México) | 127 V RMS, 60 Hz ⟹ **179.6 V pico** |
| Coef. térmico de $V_D$ y $V_{BE}$ | **−2 mV/°C** |
| $I_S$ se duplica cada | **10 °C** |

**Atajo de unidades:** $\dfrac{\text{V}}{\text{k}\Omega}=\text{mA}$ ·
$\dfrac{\text{V}}{\text{M}\Omega}=\mu\text{A}$ · $\text{mA}\times\text{k}\Omega=\text{V}$

**Serie E12 (±10 %):** 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82

---

## 1. Circuitos básicos y señales

$$V=IR \qquad P=VI=I^2R=\frac{V^2}{R} \qquad R_{par}=\frac{R_1R_2}{R_1+R_2}$$

$$\text{Divisor de V: } V_2=V_{in}\frac{R_2}{R_1+R_2} \qquad
\text{Divisor de I: } I_1=I_T\frac{R_2}{R_1+R_2}$$

$$V_{TH}=V_{CC}\frac{R_2}{R_1+R_2} \qquad R_{TH}=R_1\parallel R_2$$

$$V_{rms}=\frac{V_m}{\sqrt2}=0.707V_m \qquad V_{pp}=2V_m$$

$$X_C=\frac{1}{2\pi fC} \qquad X_L=2\pi fL \qquad f_c=\frac{1}{2\pi RC} \qquad \tau=RC$$

$$A_{dB}=20\log_{10}|A_v| \qquad BW=f_H-f_L \qquad A_{v,\text{real}}=A_v\frac{R_L}{R_L+Z_{out}}$$

| Forma de onda | $V_{prom}$ | $V_{rms}$ |
|---|---|---|
| Senoidal | 0 | $0.707V_m$ |
| Rect. media onda | $V_m/\pi=0.318V_m$ | $V_m/2$ |
| Rect. onda completa | $2V_m/\pi=0.636V_m$ | $0.707V_m$ |
| Triangular | 0 | $0.577V_m$ |

**Capacitor de acoplamiento:** $C \ge \dfrac{10}{2\pi f_{min}R}$

---

## 2. Unidad 1 — Diodos

$$i_D=I_S\left(e^{v_D/nV_T}-1\right) \qquad n = 1\ \text{a}\ 2$$

$$\boxed{r_d=\frac{26\ \text{mV}}{I_D}} \qquad\text{(resistencia dinámica en el punto Q)}$$

**Recta de carga:** $i_D=\dfrac{V_{DD}-v_D}{R}$ · Puntos: $(V_{DD},0)$ y $(0, V_{DD}/R)$

**Modelos:** ideal ($V_D=0$) · caída constante ($V_D=0.7$ V) ← **el estándar** ·
lineal por tramos ($v_D=0.7+i_Dr_d$)

**Temperatura:** $\Delta V_D=-2\ \text{mV}/°\text{C}$ ·
$I_S(T_2)=I_S(T_1)\cdot2^{(T_2-T_1)/10}$

**LED:** $R=\dfrac{V_{fuente}-V_F}{I_F}$

**Varicap:** $C_j=\dfrac{C_0}{(1+V_R/V_0)^m}$

**Efecto Zener** < 5 V (coef. térmico −) · **Avalancha** > 6 V (coef. +) ·
**5.6 V = el más estable**

---

## 3. Unidad 2 — Fuentes lineales

$$V_m=\sqrt2\,V_{RMS} \qquad \frac{V_1}{V_2}=\frac{N_1}{N_2}$$

| | Media onda | Onda completa CT | Puente |
|---|---|---|---|
| $V_{DC}$ (sin filtro) | $V_m/\pi$ | $2V_m/\pi$ | $2V_m/\pi$ |
| $f_{rizo}$ | 60 Hz | **120 Hz** | **120 Hz** |
| PIV | $V_m$ ($2V_m$ c/filtro) | $2V_m$ | $V_m$ |
| Caída de diodos | 0.7 V | 0.7 V | 1.4 V |
| Eficiencia máx | 40.6 % | 81.2 % | 81.2 % |

**Filtro capacitivo:**
$$\boxed{V_{r(pp)}=\frac{I_L}{f_r C}} \qquad \boxed{C=\frac{I_L}{f_rV_{r(pp)}}}$$

$$V_{DC}=V_m-\frac{V_{r(pp)}}{2} \qquad V_{min}=V_m-V_{r(pp)} \qquad
V_{r(rms)}=\frac{V_{r(pp)}}{2\sqrt3}$$

$$r=\frac{V_{r(rms)}}{V_{DC}}\times100\ \% \qquad
\%VR=\frac{V_{NL}-V_{FL}}{V_{FL}}\times100$$

**Regulador Zener:**
$$\boxed{R_{S(max)}=\frac{V_{in(min)}-V_Z}{I_{ZK}+I_{L(max)}}} \qquad
I_{ZM}=\frac{P_{Z(max)}}{V_Z}$$
$$I_{Z(max)}=\frac{V_{in(max)}-V_Z}{R_S}\ (\text{con } I_L=0) \qquad
P_{R_S}=\frac{(V_{in(max)}-V_Z)^2}{R_S}$$

**Zener + BJT:** $V_{out}=V_Z-0.7$ V · $I_{out(max)}\approx\beta I_{R_S}$

**LM317:** $V_{out}=1.25\left(1+\dfrac{R_2}{R_1}\right)$, con $R_1=240\ \Omega$

**78xx:** dropout ≈ 2 V ⟹ **$V_{min}$ (valle del rizo) $\ge V_{out}+2$ V**

**Térmico:** $P_D=(V_{in}-V_{out})I_L$ ·
$\boxed{T_J=T_A+P_D(\theta_{JC}+\theta_{CS}+\theta_{SA})}$

| $\theta$ | Valor |
|---|---|
| TO-220 sin disipador | 65 °C/W |
| TO-220 con disipador chico | 20 °C/W |
| $\theta_{JC}$ del 78xx | 5 °C/W |
| $\theta_{CS}$ con pasta / con mica | 0.5–1 / 1.5–2 °C/W |

---

## 4. Unidad 3a — BJT

### DC (polarización)

$$I_E=I_C+I_B \qquad \beta=\frac{I_C}{I_B} \qquad \alpha=\frac{I_C}{I_E}=\frac{\beta}{\beta+1}
\qquad \beta=\frac{\alpha}{1-\alpha}$$

| Polarización | $I_B$ |
|---|---|
| **Fija** | $\dfrac{V_{CC}-V_{BE}}{R_B}$ |
| **Emisor** | $\dfrac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}$ |
| **Divisor (exacto)** | $\dfrac{V_{TH}-V_{BE}}{R_{TH}+(\beta+1)R_E}$ |
| **Divisor (aprox.)** | $V_E=V_{TH}-0.7$, $I_E=V_E/R_E$ — válido si $\beta R_E\ge10R_2$ |
| **Realim. de colector** | $\dfrac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_C}$ |

$$V_{CE}=V_{CC}-I_CR_C-I_ER_E \qquad I_{C(sat)}=\frac{V_{CC}-V_{CE(sat)}}{R_C+R_E}$$

**Recta de carga DC:** puntos $(V_{CC},0)$ y $(0, V_{CC}/(R_C+R_E))$

**Regiones:** corte ($V_{BE}<0.7$) · activa ($V_{BE}=0.7$, $V_{CE}>0.2$) ·
saturación ($V_{CE}=0.2$, $I_C<\beta I_B$)

**Criterios de diseño:** $V_E\approx0.1V_{CC}$ · $V_{CE}\approx0.5V_{CC}$ ·
$I_{R_2}\ge10I_B$

### Interruptor

$$\boxed{I_B=\frac{I_{C(sat)}}{\beta_{forzada}}},\ \beta_{forzada}=10 \qquad
R_B=\frac{V_{in}-0.7}{I_B} \qquad R_C=\frac{V_{CC}-V_{carga}-0.2}{I_C}$$

**Siempre: diodo volante en antiparalelo con cargas inductivas.**

### AC (pequeña señal)

$$\boxed{r_e=\frac{26\ \text{mV}}{I_E}} \qquad g_m=\frac{I_C}{26\ \text{mV}}
\qquad h_{ie}=\beta r_e \qquad r_o=\frac{V_A}{I_C}$$

| Config. | $A_v$ | $Z_i$ | $Z_o$ | Fase |
|---|---|---|---|---|
| **EC** (con bypass) | $-\dfrac{R_C\parallel R_L}{r_e}$ | $R_1\parallel R_2\parallel\beta r_e$ | $R_C$ | 180° |
| **EC** (sin bypass) | $-\dfrac{R_C\parallel R_L}{r_e+R_E}$ | $R_1\parallel R_2\parallel\beta(r_e+R_E)$ | $R_C$ | 180° |
| **CC** (seguidor) | $\dfrac{R_E'}{r_e+R_E'}\approx1$ | $R_1\parallel R_2\parallel\beta(r_e+R_E')$ | $R_E\parallel\left(r_e+\dfrac{R_S'}{\beta}\right)$ | 0° |
| **BC** | $+\dfrac{R_C\parallel R_L}{r_e}$ | $R_E\parallel r_e\approx r_e$ | $R_C$ | 0° |

$R_E'=R_E\parallel R_L$ · $R_S'=R_S\parallel R_1\parallel R_2$

**Recta de carga AC:**
$$i_{C(max)}=I_{CQ}+\frac{V_{CEQ}}{R_C\parallel R_L} \qquad
v_{CE(max)}=V_{CEQ}+I_{CQ}(R_C\parallel R_L)$$

$$\boxed{V_{o(pico,max)}=\min\left[V_{CEQ},\ I_{CQ}(R_C\parallel R_L)\right]}$$

**Frecuencia:**
$$f_{L(C1)}=\frac{1}{2\pi(R_S+Z_i)C_1} \quad
f_{L(C2)}=\frac{1}{2\pi(R_C+R_L)C_2} \quad
f_{L(C_E)}=\frac{1}{2\pi R_e'C_E}$$

$$\boxed{C_{Mi}=C_{bc}(1+|A_v|)} \qquad GBW=|A_v|\cdot BW\approx f_T$$

---

## 5. Unidad 3b — FET

### JFET y MOSFET-D

$$\boxed{I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2} \qquad
V_{GS}=V_P\left(1-\sqrt{\frac{I_D}{I_{DSS}}}\right)$$

$$g_{m0}=\frac{2I_{DSS}}{|V_P|} \qquad
\boxed{g_m=g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)=\frac{2}{|V_P|}\sqrt{I_{DSS}I_D}}$$

**Tres puntos de la curva:** $(0, I_{DSS})$, $(V_P/2, I_{DSS}/4)$, $(V_P, 0)$

### MOSFET-E

$$\boxed{I_D=k(V_{GS}-V_{th})^2} \qquad k=\frac{I_{D(on)}}{(V_{GS(on)}-V_{th})^2}$$

$$\boxed{g_m=2k(V_{GS}-V_{th})=2\sqrt{kI_D}}$$

### Polarización

$$\text{Fija: } V_{GS}=-V_{GG} \qquad
\text{Autopolarización: } V_{GS}=-I_DR_S \qquad
\text{Divisor: } V_{GS}=V_G-I_DR_S$$

$$V_{DS}=V_{DD}-I_D(R_D+R_S)$$

**Región de saturación (amplificación) si:**
$V_{DS}\ge V_{GS}-V_{th}$ (MOSFET-E) o $V_{DS}\ge|V_P|-|V_{GS}|$ (JFET)

> Sustituye y resuelve la **cuadrática**; descarta la raíz con $V_{GS}$ fuera de
> rango o $I_D>I_{DSS}$.

### AC

| Config. | $A_v$ | $Z_i$ | $Z_o$ | Fase |
|---|---|---|---|---|
| **Fuente común** | $-g_m(R_D\parallel R_L)$ | $R_1\parallel R_2$ (MΩ) | $R_D$ | 180° |
| SC sin bypass | $\dfrac{-g_m(R_D\parallel R_L)}{1+g_mR_S}$ | $R_1\parallel R_2$ | $R_D$ | 180° |
| **Drenaje común** | $\dfrac{g_mR_S'}{1+g_mR_S'}<1$ | $R_G$ | $R_S\parallel\dfrac{1}{g_m}$ | 0° |
| **Compuerta común** | $+g_m(R_D\parallel R_L)$ | $1/g_m$ | $R_D$ | 0° |

### MOSFET de potencia

$$\boxed{P_{cond}=I_D^2R_{DS(on)}} \qquad
P_{conm}\approx\tfrac12V_{DS}I_D(t_{on}+t_{off})f_{sw}$$

**Checklist:** MOSFET *logic level* si controlas con 5 V · $R_g$ serie 10–100 Ω ·
pull-down 10 kΩ · diodo volante · disipador

---

## 6. Unidad 3c — Multietapa, Darlington, diferencial, opto

$$A_{total}=A_1A_2A_3\cdots \qquad A_{dB(total)}=\sum A_{k(dB)}$$
> Calcula cada $A_k$ **con $Z_{i(k+1)}$ como carga**.

**Darlington:** $\beta_{total}=\beta_1\beta_2$ · $V_{BE}=1.4$ V ·
$V_{CE(sat)}\approx0.7$–1 V
**Sziklai:** $\beta_{total}=\beta_1\beta_2$ · $V_{BE}=0.7$ V

**Amplificador diferencial:**
$$I_{cola}=\frac{V_{EE}-0.7}{R_E} \qquad I_E=\frac{I_{cola}}{2} \qquad r_e=\frac{26\ \text{mV}}{I_E}$$

$$\boxed{A_d=\frac{R_C}{2r_e}}\ (\text{salida simple}) \qquad A_{d(bal)}=\frac{R_C}{r_e}$$

$$\boxed{A_{cm}\approx-\frac{R_C}{2R_E}} \qquad
\boxed{CMRR=\left|\frac{A_d}{A_{cm}}\right|\approx\frac{R_E}{r_e}} \qquad
CMRR_{dB}=20\log_{10}(CMRR)$$

> Con fuente de corriente en la cola, $R_E \to r_o$ (≈1 MΩ) ⟹ CMRR sube ~40 dB.

**Optoacoplador:** $\boxed{CTR=\dfrac{I_C}{I_F}\times100\ \%}$ ·
$I_F=\dfrac{I_{C(deseada)}}{CTR_{min}}$ · $R_{LED}=\dfrac{V_{CC}-V_F}{I_F}$

---

## 7. Unidad 4 — Amplificadores operacionales

> **Regla 1:** $i_+=i_-=0$ · **Regla 2:** $v_+=v_-$
> *(la Regla 2 sólo con realimentación negativa)*

| Circuito | Salida | $Z_{in}$ |
|---|---|---|
| **Inversor** | $v_o=-\dfrac{R_f}{R_1}v_i$ | $R_1$ |
| **No inversor** | $v_o=\left(1+\dfrac{R_f}{R_1}\right)v_i$ | ∞ |
| **Seguidor** | $v_o=v_i$ | ∞ |
| **Sumador** | $v_o=-R_f\left(\dfrac{v_1}{R_1}+\dfrac{v_2}{R_2}+\cdots\right)$ | $R_k$ c/u |
| **Restador** | $v_o=\dfrac{R_f}{R_1}(v_2-v_1)$ *(si $R_1=R_2$, $R_f=R_3$)* | baja |
| **Integrador** | $v_o=-\dfrac{1}{RC}\displaystyle\int v_i\,dt$ | $R$ |
| **Derivador** | $v_o=-RC\dfrac{dv_i}{dt}$ | variable |
| **I → V** | $v_o=-i_{in}R_f$ | ≈0 |
| **V → I** | $I_L=\dfrac{v_{in}}{R_1}$ (carga flotante) | ∞ |
| **Instrumentación** | $v_o=\left(1+\dfrac{2R_1}{R_G}\right)\dfrac{R_3}{R_2}(v_2-v_1)$ | ∞ |

**Compensación de $I_B$:** $R_{comp}=R_1\parallel R_f$ en la entrada +

**Integrador práctico:** $R_f\ge10R$ en paralelo con $C$ ⟹ $f_c=\dfrac{1}{2\pi R_fC}$

**Schmitt trigger:**
$$\text{No inversor: } V_{UTP,LTP}=\pm V_{sat}\frac{R_1}{R_2} \qquad
\text{Inversor: } V_{UTP,LTP}=\pm V_{sat}\frac{R_2}{R_1+R_2}$$
$$V_H=V_{UTP}-V_{LTP}$$

**Limitaciones reales:**
$$\boxed{BW=\frac{GBW}{A_{CL}}} \qquad \boxed{f_{max}=\frac{SR}{2\pi V_p}} \qquad
V_{o(error)}=V_{OS}\left(1+\frac{R_f}{R_1}\right)$$

**Filtros y osciladores:**
$$\text{Sallen-Key ($R_1=R_2$, $C_1=C_2$): } f_c=\frac{1}{2\pi RC}\ (-40\ \text{dB/déc})$$
$$\text{Wien: } f_0=\frac{1}{2\pi RC},\ A_v=3 \qquad
\text{Desplaz. de fase: } f_0=\frac{1}{2\pi RC\sqrt6},\ |A_v|=29$$
$$\text{Barkhausen: } |A\beta_f|=1,\ \angle A\beta_f=0°$$

**555:**
$$f=\frac{1.44}{(R_A+2R_B)C} \qquad D=\frac{R_A+R_B}{R_A+2R_B} \qquad
T_{mono}=1.1RC$$

**Conversión:** $LSB=\dfrac{V_{ref}}{2^n}$ · ADC flash de $n$ bits ⟹ $2^n-1$
comparadores · antialiasing: $f_c\le f_s/2$ (práctico: $f_s/5$)

---

## 8. Tabla de decisión rápida

| Necesito… | Uso |
|---|---|
| Rectificar la línea | Puente + 1N4007 |
| Regular 5/12 V fijos | 7805 / 7812 + disipador |
| Regular ajustable | LM317 |
| Referencia de voltaje | Zener 5.6 V |
| Amplificar señal, ganancia alta | BJT en **EC** |
| Adaptar impedancia | Seguidor emisor o **buffer con AO** |
| Entrada de altísima impedancia | **JFET** o AO con entrada FET |
| Encender un LED / relevador desde un micro | BJT en **saturación** + diodo volante |
| Controlar un motor con PWM | **MOSFET logic level** + diodo Schottky |
| Manejar corriente grande con poca base | **Darlington** (TIP120) o ULN2003 |
| Leer un sensor diferencial de mV | **Amp. de instrumentación** (INA128) |
| Leer un fotodiodo | **I→V** con AO de entrada FET |
| Aislar galvánicamente | **Optoacoplador** (4N35 / 6N137) |
| Limpiar una señal ruidosa a digital | **Schmitt trigger** |
| Filtrar antes de un ADC | **Sallen-Key** pasa bajas |
| Generar una senoidal | **Puente de Wien** |
| Generar reloj / PWM simple | **555** |

---

## 9. Checklist antes de entregar un problema

- [ ] ¿Verifiqué la **región de operación**? (activa / saturación / corte)
- [ ] ¿$V_{CE}$ salió **positivo** y mayor que 0.2 V?
- [ ] ¿Usé $I_E$ (no $I_C$) para calcular $r_e$?
- [ ] En AC, ¿puse $R_C \parallel R_L$?
- [ ] ¿Los capacitores están **abiertos en DC** y **en corto en AC**?
- [ ] ¿$V_{CC}$ está a **tierra** en el equivalente AC?
- [ ] ¿La resistencia elegida es de la **serie comercial**? ¿Recalculé con ella?
- [ ] ¿Verifiqué la **potencia** de cada resistencia y del semiconductor?
- [ ] ¿El resultado tiene **sentido físico**? (¿ganancia de 5000 con un 741?)
- [ ] ¿Anoté las **unidades**?

---

**Anterior:** [← 07 · Unidad 4](07-u4-amplificadores-operacionales.md) ·
**Siguiente:** [09 · Problemario →](09-problemario.md)
