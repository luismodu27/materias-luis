# 30 problemas resueltos tipo examen

> **Cómo usar este archivo:** lee el enunciado, **tápate la solución**, resuélvelo, y luego
> compara. La solución no solo da el número: explica el razonamiento y señala la trampa.
> Todos los resultados están verificados numéricamente.

**Índice**
- [Unidad 1 — Circuitos magnéticos (R1–R4)](#unidad-1--circuitos-magnéticos)
- [Unidad 2 — Transformadores (R5–R10)](#unidad-2--transformadores)
- [Unidad 3 — Máquinas de CD (R11–R16)](#unidad-3--máquinas-de-cd)
- [Unidad 4 — Máquinas síncronas (R17–R21)](#unidad-4--máquinas-síncronas)
- [Unidad 5 — Máquinas de inducción (R22–R28)](#unidad-5--máquinas-de-inducción)
- [Unidad 6 — Motores especiales (R29–R30)](#unidad-6--motores-especiales)

---

## Unidad 1 — Circuitos magnéticos

### R1 — Circuito magnético con entrehierro

**Un núcleo ferromagnético tiene longitud media de trayectoria $l_c=45$ cm, sección
$A_c=12\ \text{cm}^2$ y un entrehierro de $l_g=1$ mm. Está devanado con $N=350$ vueltas y
$\mu_r=3000$. Con $i=3$ A, halla: (a) las reluctancias, (b) el flujo, (c) $B$, (d) $L$,
(e) la energía almacenada, (f) el % de fmm que consume el entrehierro.**

<details><summary>Solución</summary>

**(a)**

```math
\mathcal R_c=\frac{0.45}{(3000)(4\pi\times10^{-7})(12\times10^{-4})}=\frac{0.45}{4.524\times10^{-6}}=9.947\times10^{4}\ \text{A}\cdot\text{v/Wb}
```

```math
\mathcal R_g=\frac{0.001}{(4\pi\times10^{-7})(12\times10^{-4})}=\frac{0.001}{1.508\times10^{-9}}=6.631\times10^{5}\ \text{A}\cdot\text{v/Wb}
```

```math
\mathcal R_{eq}=7.626\times10^{5}\ \text{A}\cdot\text{v/Wb}
```

**(b)** $\mathcal F=Ni=350(3)=1050$ A·v → $\Phi=\dfrac{1050}{7.626\times10^5}=\mathbf{1.377\ \text{mWb}}$

**(c)** $B=\dfrac{1.377\times10^{-3}}{12\times10^{-4}}=\mathbf{1.147\ T}$ ✔ (por debajo del codo, realista)

**(d)** $L=\dfrac{N^2}{\mathcal R_{eq}}=\dfrac{350^2}{7.626\times10^5}=\mathbf{0.1606\ H}$

**(e)** $W=\tfrac12Li^2=\tfrac12(0.1606)(9)=\mathbf{0.723\ J}$

**(f)** $\dfrac{6.631\times10^5}{7.626\times10^5}=\mathbf{87.0\ \%}$

> 🔑 **1 mm de aire consume 87 % de la fmm** frente a 45 cm de hierro. Y ahí es donde vive
> casi toda la energía. Nunca desprecies el entrehierro.
</details>

---

### R2 — Separación de pérdidas en el núcleo

**Un núcleo disipa 240 W a 60 Hz y 100 W a 30 Hz, manteniendo $B_{max}$ constante. Separa
las pérdidas por histéresis y por corrientes de Foucault a 60 Hz.**

<details><summary>Solución</summary>

Con $B_{max}$ constante: $P=k_1f+k_2f^2$. Dividimos entre $f$ para **linealizar**:

```math
\frac{P}{f}=k_1+k_2f
```

```math
\text{60 Hz: } \frac{240}{60}=4.000=k_1+60k_2 \qquad \text{30 Hz: } \frac{100}{30}=3.333=k_1+30k_2
```

Restando: $0.667=30k_2\Rightarrow k_2=0.02222$, $k_1=4.000-60(0.02222)=2.667$

**A 60 Hz:**

```math
P_h=k_1f=2.667(60)=\mathbf{160\ W}\qquad P_e=k_2f^2=0.02222(3600)=\mathbf{80\ W}
```

Comprobación: $160+80=240$ ✔ · A 30 Hz: $80+20=100$ ✔

> ⚠️ **La trampa:** para mantener $B_{max}$ al bajar de 60 a 30 Hz hay que **bajar el
> voltaje a la mitad**, porque $B_{max}\propto V/f$. Si el problema dice "a voltaje
> constante", $B_{max}$ **se duplica** y el análisis es otro completamente distinto.
</details>

---

### R3 — Fuerza de un electroimán

**Un electroimán en forma de U debe sostener una placa de acero de 400 kg. Cada polo tiene
una sección de 30 cm². (a) ¿Qué densidad de flujo se necesita? (b) ¿Es factible?
(c) Si el entrehierro residual es de 0.2 mm y $N=800$, ¿qué corriente hace falta
(despreciando el hierro)?**

<details><summary>Solución</summary>

**(a)** Peso $=400(9.81)=3924$ N, repartido en **2 polos** → 1962 N por polo.

```math
F=\frac{B^2A}{2\mu_0}\Rightarrow B=\sqrt{\frac{2\mu_0F}{A}}=\sqrt{\frac{2(1.2566\times10^{-6})(1962)}{30\times10^{-4}}}=\sqrt{1.6437}=\mathbf{1.282\ T}
```

**(b)** **Sí**: 1.28 T está por debajo del codo de saturación del acero (~1.5–1.8 T).

**(c)** Hay **dos** entrehierros en serie (uno por polo). Con hierro despreciable:

```math
\mathcal F=2H_gl_g=2\frac{B}{\mu_0}l_g=2\frac{1.282}{1.2566\times10^{-6}}(0.0002)=408.1\ \text{A}\cdot\text{v}
```

```math
i=\frac{408.1}{800}=\mathbf{0.51\ A}
```

> 💡 Con solo 0.2 mm de entrehierro basta medio ampere. **Con 2 mm harían falta 5.1 A**
> (10 veces más) para la misma fuerza. Por eso las caras polares de un electroimán se
> **rectifican y pulen**: cada micra de aire cuesta corriente.
</details>

---

### R4 — Fuerza en un solenoide (método de la energía)

**Un solenoide tiene $L(x)=\dfrac{0.25}{0.001+x}$ H, con $x$ el entrehierro en metros. La
bobina lleva 2 A. (a) Halla la fuerza en $x=2$ mm. (b) ¿En qué dirección actúa?
(c) ¿Qué pasa con la fuerza conforme se cierra?**

<details><summary>Solución</summary>

**(a)** $\dfrac{dL}{dx}=-\dfrac{0.25}{(0.001+x)^2}$. En $x=0.002$: $\dfrac{dL}{dx}=-\dfrac{0.25}{(0.003)^2}=-27\,778$ H/m

```math
F=\tfrac12i^2\frac{dL}{dx}=\tfrac12(4)(-27\,778)=\mathbf{-55\,556\ N}
```

**(b)** El signo negativo significa que actúa en el sentido de **disminuir $x$**: **el
émbolo es jalado hacia adentro, cerrando el entrehierro**. Siempre es así — el sistema busca
**mínima reluctancia / máxima inductancia**.

**(c)** La fuerza va como $1/(0.001+x)^2$: **crece muy rápido** al cerrarse. En $x=1$ mm
sería $-125\,000$ N. Por eso un relé "se azota" al final del recorrido y por eso los
contactores hacen ese golpe característico. 🔧
</details>

---

## Unidad 2 — Transformadores

### R5 — Densidad de flujo en un transformador

**Un transformador de 13 800 V, 60 Hz, tiene 2500 vueltas en el primario y una sección de
núcleo de 140 cm². (a) ¿Cuál es $B_{max}$? (b) ¿Qué pasaría si se conectara a 50 Hz al
mismo voltaje? (c) ¿A qué voltaje sí se podría conectar a 50 Hz?**

<details><summary>Solución</summary>

**(a)** $\Phi_{max}=\dfrac{V}{4.44fN}=\dfrac{13\,800}{4.44(60)(2500)}=\dfrac{13\,800}{666\,000}=0.02072$ Wb

```math
B_{max}=\frac{0.02072}{140\times10^{-4}}=\mathbf{1.48\ T}\quad\text{✔ diseño correcto}
```

**(b)** $B_{max}\propto V/f$. A 50 Hz con el mismo voltaje: $B_{max}=1.48\times\dfrac{60}{50}=\mathbf{1.78\ T}$
→ **el núcleo entra en saturación**: la corriente de magnetización se dispara (puede
multiplicarse por 5–10), el transformador zumba fuerte, se sobrecalienta y puede fallar.
**No se debe hacer.**

**(c)** Se debe conservar $V/f=13\,800/60=230$ V/Hz:

```math
V_{50Hz}=230\times50=\mathbf{11\,500\ V}
```

El transformador funcionaría perfecto, pero su capacidad en kVA baja proporcionalmente
(mismo límite de corriente, menos voltaje).
</details>

---

### R6 — Parámetros del circuito equivalente a partir de las pruebas

**Transformador de 75 kVA, 4800/240 V, 60 Hz. Pruebas:**
- **Vacío (lado de 240 V):** 240 V, 3.6 A, 320 W
- **Cortocircuito (lado de 4800 V):** 165 V, 15.625 A, 610 W

**Halla los 4 parámetros referidos al lado de ALTA TENSIÓN y verifica el %Z.**

<details><summary>Solución</summary>

```math
a=\frac{4800}{240}=20\qquad I_{1n}=\frac{75\,000}{4800}=15.625\ \text{A}\qquad I_{2n}=312.5\ \text{A}
```

✔ La prueba de corto se hizo exactamente a corriente nominal.

**Rama de excitación (en BT):**

```math
R_C=\frac{240^2}{320}=180\ \Omega\qquad \lvert Y \rvert=\frac{3.6}{240}=0.015\ \text{S}
```

```math
B_M=\sqrt{0.015^2-\left(\tfrac{1}{180}\right)^2}=\sqrt{2.25\times10^{-4}-3.086\times10^{-5}}=0.013933\ \text{S}
```

```math
X_M=\frac{1}{0.013933}=71.77\ \Omega
```

**Referidas a AT (× $a^2=400$):**

```math
\boxed{R_C'=72\,000\ \Omega=72\ \text{k}\Omega}\qquad \boxed{X_M'=28\,708\ \Omega=28.7\ \text{k}\Omega}
```

**Rama serie (ya en AT):**

```math
\lvert Z_{eq} \rvert=\frac{165}{15.625}=10.56\ \Omega\qquad R_{eq}=\frac{610}{15.625^2}=\boxed{2.499\ \Omega}
```

```math
X_{eq}=\sqrt{10.56^2-2.499^2}=\boxed{10.26\ \Omega}
```

**Verificación en p.u.:** $Z_{base}=\dfrac{4800^2}{75\,000}=307.2\ \Omega$

```math
R_{pu}=0.0081\quad X_{pu}=0.0334\quad \lvert Z_{pu} \rvert=\mathbf{0.0344=3.44\ \%}\ \text{✔ rango normal}
```

</details>

---

### R7 — Regulación y eficiencia

**Para el transformador de R6, halla la regulación de voltaje a plena carga con fp 0.85
atrasado, unitario y 0.85 adelantado. Después halla la eficiencia a plena carga (fp 0.85
atrasado), la carga de máxima eficiencia y $\eta_{max}$.**

<details><summary>Solución</summary>

$\mathbf Z_{eq}=2.499+j10.26$, $\mathbf V_2'=4800\angle0^\circ$, $I=15.625$ A.

| fp | $\mathbf I$ | $\lvert \mathbf V_1 \rvert$ | **RV** |
|---|---|---|---|
| 0.85 atrasado | $13.28-j8.23$ | 4919.0 V | **+2.48 %** |
| 1.0 | $15.625$ | 4841.7 V | **+0.87 %** |
| 0.85 adelantado | $13.28+j8.23$ | 4751.3 V | **−1.01 %** |

*Cálculo del primero:* $\mathbf I\mathbf Z_{eq}=(13.28-j8.23)(2.499+j10.26)=117.6+j115.7$,
$\mathbf V_1=4917.6+j115.7$, $\lvert \mathbf V_1 \rvert=4919.0$ V.

**Eficiencia a plena carga (fp 0.85):**

```math
P_{sal}=75\,000(0.85)=63\,750\ \text{W}\quad P_{Cu}=610\ \text{W}\quad P_{\text{núcleo}}=320\ \text{W}
```

```math
\eta=\frac{63\,750}{63\,750+930}=\mathbf{98.56\ \%}
```

**Máxima eficiencia:**

```math
x=\sqrt{\frac{320}{610}}=0.724\ \Rightarrow\ \mathbf{54.3\ kVA\ (72.4\ \%\ de\ carga)}
```

```math
\eta_{max}=\frac{0.724(75\,000)(0.85)}{0.724(75\,000)(0.85)+320+320}=\frac{46\,173}{46\,813}=\mathbf{98.63\ \%}
```

</details>

---

### R8 — Autotransformador

**Un transformador de 10 kVA, 480/120 V se reconecta como autotransformador para dar
600/480 V. (a) ¿Cuál es su nueva capacidad? (b) ¿Cuánta potencia pasa por conducción y
cuánta por transformación? (c) ¿Cuál es su corriente de salida nominal?**

<details><summary>Solución</summary>

$N_C \to 480$ V (devanado común), $N_{SE}\to120$ V (devanado serie).

**(a)**

```math
\frac{S_{IO}}{S_W}=\frac{N_{SE}+N_C}{N_{SE}}=\frac{120+480}{120}=5
```

```math
S_{IO}=5\times10=\mathbf{50\ kVA}
```

**(b)** Por **transformación magnética**: 10 kVA (lo que puede el hierro y el cobre).
Por **conducción directa**: $50-10=\mathbf{40\ kVA}$ (pasan por el cable sin transformarse).

**(c)** $I_{sal}=\dfrac{50\,000}{480}=\mathbf{104.2\ A}$ (lado de 480 V).

> 🔴 El precio de esa multiplicación por 5: **se pierde el aislamiento galvánico**. Los 600 V
> del primario están eléctricamente conectados a los 480 V del secundario.
</details>

---

### R9 — Banco trifásico Δ–Y

**Tres transformadores monofásicos de 250 kVA, 7620/277 V se conectan en banco Δ–Y.
Halla: (a) los voltajes de línea de ambos lados, (b) la capacidad del banco,
(c) las corrientes de línea nominales.**

<details><summary>Solución</summary>

$a=\dfrac{7620}{277}=27.51$ (relación **por fase**)

**(a)** *Primario en Δ:* $V_{L,prim}=V_{\phi,prim}=\mathbf{7620\ V}$
*Secundario en Y:* $V_{L,sec}=\sqrt3(277)=\mathbf{479.8\ V}\approx480$ V ✔

**(b)** $S_{banco}=3(250)=\mathbf{750\ kVA}$

**(c)**

```math
I_{L,prim}=\frac{750\,000}{\sqrt3(7620)}=\mathbf{56.8\ A}\qquad I_{L,sec}=\frac{750\,000}{\sqrt3(479.8)}=\mathbf{902.5\ A}
```

**Verificación:** $\dfrac{902.5}{56.8}=15.9=\dfrac{7620}{479.8}$ ✔ (la relación de corrientes
es la inversa de la de voltajes de línea).

> 💡 Es la configuración clásica de distribución en México: alimenta 13.8 kV o 7.62 kV en Δ y
> entrega **480Y/277 V** con **neutro** para cargas monofásicas.
</details>

---

### R10 — Transformadores en paralelo

**Dos transformadores alimentan una carga de 400 kVA:**
- **T1:** 300 kVA, $Z=4.0\ \%$
- **T2:** 200 kVA, $Z=5.0\ \%$

**Ambos tienen la misma relación y el mismo grupo de conexión. ¿Cómo se reparte la carga?
¿Se sobrecarga alguno?**

<details><summary>Solución</summary>

La carga se reparte **inversamente a la impedancia en una base común**. Tomando 300 kVA
como base:

```math
Z_{T1}=4.0\ \%\qquad Z_{T2}=5.0\%\times\frac{300}{200}=7.5\ \%
```

Corrientes (y potencias) inversamente proporcionales:

```math
\frac{S_1}{S_2}=\frac{7.5}{4.0}=1.875
```

```math
S_1=400\left(\frac{1.875}{2.875}\right)=\mathbf{260.9\ kVA}\qquad S_2=400\left(\frac{1}{2.875}\right)=\mathbf{139.1\ kVA}
```

**Carga relativa:**

```math
T1:\ \frac{260.9}{300}=87.0\ \%\qquad T2:\ \frac{139.1}{200}=69.6\ \%
```

**Ninguno se sobrecarga**, pero **el reparto es desigual**: T1 trabaja más. La capacidad
total instalada es 500 kVA pero **no se pueden aprovechar los 500** — al llegar T1 al 100 %
(345 kVA totales), T2 apenas estaría al 80 %.

> 🔑 **Regla:** para repartir en proporción a su capacidad, los transformadores en paralelo
> deben tener **la misma impedancia porcentual**. El de menor %Z siempre toma más carga.
</details>

---

## Unidad 3 — Máquinas de CD

### R11 — Motor de CD en derivación, análisis completo

**Motor shunt de 240 V, $R_A=0.30\ \Omega$, $R_F=80\ \Omega$. A plena carga toma
$I_L=45$ A y gira a 1150 rpm. Las pérdidas rotacionales son 500 W. Halla: (a) $I_F$, $I_A$,
$E_A$, $K\phi$; (b) $\tau_{ind}$ y $P_{conv}$; (c) $P_{sal}$ y $\eta$; (d) la velocidad en
vacío y la regulación de velocidad.**

<details><summary>Solución</summary>

**(a)**

```math
I_F=\frac{240}{80}=3.0\ \text{A}\qquad I_A=45-3=42.0\ \text{A}
```

```math
E_A=240-42(0.30)=\mathbf{227.4\ V}
```

```math
\omega=\frac{2\pi(1150)}{60}=120.43\ \text{rad/s}\ \Rightarrow\ K\phi=\frac{227.4}{120.43}=\mathbf{1.888\ V\cdots/rad}
```

**(b)** $\tau_{ind}=1.888(42)=\mathbf{79.3\ \text{N}\cdot\text{m}}$ · $P_{conv}=E_AI_A=227.4(42)=\mathbf{9551\ W}$
*(Verificación: $\tau\omega=79.3(120.43)=9551$ W ✔)*

**(c)**

```math
P_{ent}=240(45)=10\,800\ \text{W}
```

```math
P_{Cu,campo}=240(3)=720\ \text{W}\qquad P_{Cu,ind}=42^2(0.30)=529\ \text{W}
```

*(Verificación: $10\,800-720-529=9551=P_{conv}$ ✔)*

```math
P_{sal}=9551-500=\mathbf{9051\ W}=12.1\ \text{HP}\qquad \eta=\frac{9051}{10\,800}=\mathbf{83.8\ \%}
```

**(d)** En vacío $I_A\approx0$ → $E_A\approx240$ V:

```math
n_0=1150\left(\frac{240}{227.4}\right)=\mathbf{1213.7\ \text{rpm}}\qquad \text{RV}_n=\frac{1213.7-1150}{1150}=\mathbf{5.54\ \%}
```

</details>

---

### R12 — Control de velocidad por campo

**Al motor de R11 se le reduce el flujo un 10 % con el reóstato de campo, **manteniendo el
mismo par de carga**. Halla la nueva corriente de armadura y la nueva velocidad.**

<details><summary>Solución</summary>

Mismo par ⇒ $K\phi\,I_A$ = constante. Con $K\phi_2=0.90(1.888)=1.699$:

```math
I_{A2}=\frac{\tau}{K\phi_2}=\frac{79.3}{1.699}=\mathbf{46.67\ A}
```

```math
E_{A2}=240-46.67(0.30)=226.0\ \text{V}
```

```math
\omega_2=\frac{226.0}{1.699}=133.0\ \text{rad/s}\ \Rightarrow\ n_2=\mathbf{1269.9\ \text{rpm}}
```

**Resumen:** flujo −10 % → velocidad **+10.4 %**, corriente **+11.1 %**.

> 🔑 **Ese es el precio del control por campo:** subes la velocidad, pero la corriente (y el
> calentamiento $I^2R$) sube en la misma proporción, mientras que el par máximo disponible
> **baja**. Por eso arriba de la velocidad base se opera en **régimen de potencia
> constante**, no de par constante.
>
> 🔴 Y el caso extremo: si $I_F\to0$, entonces $K\phi\to0$ y $\omega\to\infty$. **Embalamiento.**
</details>

---

### R13 — Motor serie

**Motor serie de 250 V con $R_A+R_S=0.35\ \Omega$. Con $I_A=60$ A gira a 900 rpm. Suponiendo
$\phi\propto I_A$ (sin saturación), halla la velocidad y el par cuando la corriente baja a
30 A. ¿Qué pasaría en vacío?**

<details><summary>Solución</summary>

**Estado 1:** $E_{A1}=250-60(0.35)=229.0$ V, $\omega_1=94.25$ rad/s.
Con $E_A=K'I_A\omega$: $K'=\dfrac{229.0}{60(94.25)}=0.04050$

**Estado 2 ($I_A=30$ A):**

```math
E_{A2}=250-30(0.35)=239.5\ \text{V}
```

```math
\omega_2=\frac{239.5}{0.04050(30)}=197.1\ \text{rad/s}\ \Rightarrow\ n_2=\mathbf{1882.5\ \text{rpm}}
```

**Pares:** $\tau_1=0.04050(60)^2=\mathbf{145.8\ \text{N}\cdot\text{m}}$ · $\tau_2=0.04050(30)^2=\mathbf{36.4\ \text{N}\cdot\text{m}}$

**Resumen:** al **reducir la corriente a la mitad**, la velocidad **se duplicó** y el par
cayó a **la cuarta parte** ($\tau\propto I_A^2$).

**En vacío** ($I_A\to0$): $\omega=\dfrac{E_A}{K'I_A}\to\infty$. Con $I_A=3$ A ya daría
$\approx19\,700$ rpm.
> 🔴🔴 **El motor serie SE DESTRUYE en vacío por fuerza centrífuga.** Nunca se acopla por
> banda o cadena; siempre acoplamiento directo o engranes.
</details>

---

### R14 — Generador de CD en derivación que no levanta voltaje

**Un generador shunt gira a velocidad nominal pero el voltímetro marca solo 6 V. Enumera
las causas posibles y cómo se corrige cada una.**

<details><summary>Solución</summary>

Los 6 V que sí aparecen son el voltaje del **magnetismo remanente**: el generador gira y
genera, pero **no se autoexcita**. Las causas son exactamente tres:

**1. Campo conectado con polaridad invertida.** La corriente de campo que produce el voltaje
remanente crea un flujo que **cancela** el remanente en vez de reforzarlo. El proceso de
realimentación positiva se vuelve negativo.
→ *Solución:* **invertir las dos conexiones del devanado de campo** (o invertir el sentido de
giro; cualquiera de las dos).

**2. Resistencia de campo mayor que la resistencia crítica.** La recta $V=I_FR_F$ queda más
inclinada que la parte lineal de la curva de magnetización y no la corta.
→ *Solución:* **bajar el reóstato de campo**. *(Ojo: bajar la velocidad "aplana" la curva de
magnetización y tiene el mismo efecto — verifica también las rpm.)*

**3. Magnetismo remanente insuficiente o perdido** (por vibración, calor, o por haberlo
desmagnetizado con una conexión errónea previa).
→ *Solución:* **cebarlo (*field flashing*)**: conectar momentáneamente una batería de 12 V al
devanado de campo con la polaridad correcta.

**Causas adicionales de campo:** circuito de campo abierto (escobillas levantadas, fusible
del campo abierto, reóstato en circuito abierto), o escobillas mal asentadas.

> 🔑 **Procedimiento de diagnóstico:** (1) mide continuidad del campo; (2) verifica rpm;
> (3) baja el reóstato al mínimo; (4) si sigue sin levantar, invierte el campo; (5) si
> tampoco, cébalo con batería.
</details>

---

### R15 — Arranque de un motor de CD

**El motor de R11 (240 V, $R_A=0.30\ \Omega$, $I_A$ nominal = 42 A) se va a arrancar.
(a) ¿Cuál sería la corriente si se arranca directo? (b) ¿Qué resistencia hay que agregar
para limitarla a 2.5 veces la nominal? (c) Cuando el motor alcanza 600 rpm, ¿cuánto vale la
corriente si no se ha retirado esa resistencia?**

<details><summary>Solución</summary>

**(a)** $\omega=0\Rightarrow E_A=0$:

```math
I_{arr}=\frac{240}{0.30}=\mathbf{800\ A}=19\times I_{nom}\quad\text{→ destructivo}
```

**(b)** Límite $=2.5(42)=105$ A:

```math
R_{total}=\frac{240}{105}=2.286\ \Omega\ \Rightarrow\ R_{ext}=2.286-0.30=\mathbf{1.986\ \Omega}
```

**(c)** A 600 rpm ($\omega=62.83$ rad/s) con $K\phi=1.888$:

```math
E_A=1.888(62.83)=118.6\ \text{V}
```

```math
I_A=\frac{240-118.6}{2.286}=\mathbf{53.1\ A}
```

**La corriente ya bajó a la mitad por sí sola**, gracias a la fcem. Ese es el momento de
**quitar un escalón** de resistencia para volver a subir la corriente (y con ella el par) y
seguir acelerando. Así funciona un arrancador multipaso.
</details>

---

### R16 — Frenado regenerativo

**Un motor de CD de 500 V, $R_A=0.25\ \Omega$, mueve un montacargas. Bajando, gira a 600 rpm
con $I_A=80$ A. Por el peso de la carga, la velocidad sube a 650 rpm manteniendo $V_T$.
¿Qué ocurre? Cuantifica.**

<details><summary>Solución</summary>

**A 600 rpm (modo motor):**

```math
E_{A1}=500-80(0.25)=480\ \text{V}\qquad \omega_1=62.83\ \text{rad/s}\ \Rightarrow\ K\phi=\frac{480}{62.83}=7.639
```

**A 650 rpm ($\omega=68.07$ rad/s):**

```math
E_{A2}=7.639(68.07)=520\ \text{V}\ >\ V_T=500\ \text{V}
```

```math
I_A=\frac{500-520}{0.25}=\mathbf{-80\ A}
```

**La corriente se invirtió: la máquina pasó a GENERADOR.**

```math
P=V_TI_A=500(-80)=\mathbf{-40\ kW}\quad(\text{devuelve 40 kW a la fuente})
```

```math
\tau_{ind}=7.639(-80)=\mathbf{-611\ \text{N}\cdot\text{m}}\quad(\text{par de FRENADO})
```

> 🔑 **Frenado regenerativo:** la energía potencial de la carga que baja se convierte en
> energía eléctrica que **regresa a la red** (o a la batería). Es lo que hace un auto
> eléctrico al frenar y un elevador al descender. **Cuando $E_A>V_T$, la máquina genera.
> No hay que cambiar nada físicamente: solo la velocidad.** 🔧
</details>

---

## Unidad 4 — Máquinas síncronas

### R17 — Velocidad síncrona y número de polos

**(a) Una turbina hidráulica gira a 150 rpm. ¿Cuántos polos necesita su generador para 60 Hz?
(b) Un turbogenerador de vapor gira a 3600 rpm. ¿Cuántos polos? (c) Si una placa dice
1780 rpm a 60 Hz, ¿qué máquina es y de cuántos polos?**

<details><summary>Solución</summary>

**(a)** $P=\dfrac{120f}{n_s}=\dfrac{120(60)}{150}=\mathbf{48\ \text{polos}}$ (24 pares).
Necesariamente de **polos salientes** (rotor grande y corto, tipo rueda).

**(b)** $P=\dfrac{120(60)}{3600}=\mathbf{2\ \text{polos}}$. **Rotor cilíndrico**
obligatoriamente: a 3600 rpm la fuerza centrífuga arrancaría polos salientes.

**(c)** 1780 rpm **no** es un submúltiplo de 7200 ($120\times60$). El más cercano es
$n_s=1800$ (4 polos). Por lo tanto es un **motor de inducción de 4 polos** con

```math
s=\frac{1800-1780}{1800}=1.11\ \%
```

Una máquina síncrona diría **1800 exactos**. **Los números "sucios" delatan a la inducción.**
</details>

---

### R18 — Generador síncrono bajo carga

**Generador síncrono de 200 kVA, 480 V, Y, 60 Hz, $X_s=0.9\ \Omega$, $R_A=0.05\ \Omega$.
A plena carga, halla $E_A$, $\delta$ y la RV para fp 0.9 atrasado, unitario y 0.9
adelantado.**

<details><summary>Solución</summary>

```math
V_\phi=\frac{480}{\sqrt3}=277.13\ \text{V}\qquad I_A=\frac{200\,000}{\sqrt3(480)}=240.56\ \text{A}
```

$\mathbf E_A=\mathbf V_\phi+(0.05+j0.9)\mathbf I_A$:

| fp | $\mathbf I_A$ | $\lvert \mathbf E_A \rvert$ | $\delta$ | **RV** |
|---|---|---|---|---|
| **0.9 atrasado** | $216.5-j104.8$ | **426.8 V** | 26.38° | **+54.0 %** |
| 1.0 | $240.56$ | **361.2 V** | 36.82° | **+30.3 %** |
| **0.9 adelantado** | $216.5+j104.8$ | **278.4 V** | 45.95° | **+0.46 %** |

*Ejemplo del primero:* $\mathbf I_A\mathbf Z_s=(216.5-j104.8)(0.05+j0.9)=105.1+j189.6$;
$\mathbf E_A=382.2+j189.6=426.8\angle26.38^\circ$.

> 🔑 **RV de 54 % contra el 2.5 % de un transformador.** No es un error: $X_s$ de una
> máquina síncrona vale ~0.8 p.u. (aquí $0.9/1.152=0.78$ p.u.) contra 0.03–0.10 p.u. de un
> transformador. **Por eso todo generador necesita un AVR** (regulador automático de voltaje)
> que suba $I_F$ al cargarlo. Sin él, el voltaje se hundiría al conectar carga.
</details>

---

### R19 — Potencia, ángulo y estabilidad

**El generador de R18 (con $E_A=426.8$ V del caso fp 0.9 atrasado) se conecta a un bus
infinito de 480 V. (a) ¿Cuánta potencia entrega con $\delta=20^\circ$? (b) ¿Cuál es su $P_{max}$?
(c) ¿Qué pasa si el operador sigue subiendo el vapor de la turbina?**

<details><summary>Solución</summary>

**(a)**

```math
P=\frac{3V_\phi E_A}{X_s}\sin\delta=\frac{3(277.13)(426.8)}{0.9}\sin20^\circ=394\,227(0.342)=\mathbf{134.8\ kW}
```

**(b)**

```math
P_{max}=\frac{3(277.13)(426.8)}{0.9}=\mathbf{394.2\ kW}\quad(\text{en }\delta=90^\circ)
```

**(c)** Al subir el par de la turbina, $\delta$ **crece** y con él la potencia entregada
— **pero solo hasta $\delta=90^\circ$**. Pasado ese punto:
- $\sin\delta$ **disminuye** → la potencia eléctrica que puede transmitir **baja**
- El par mecánico ya no es equilibrado → el rotor **acelera** → $\delta$ crece más → transmite
  aún menos → **realimentación positiva destructiva**
- **PÉRDIDA DE SINCRONISMO (*polo deslizante*)**: vibración violenta, oscilaciones de
  corriente enormes, y disparo de las protecciones.

> 🔴 En la práctica se opera con $\delta\le30^\circ$. Y nota que 394 kW es casi **el doble** de
> los 200 kVA nominales: el límite real **no es el de estabilidad sino el TÉRMICO**. Los
> devanados se quemarían mucho antes de llegar a 90°.
</details>

---

### R20 — Motor síncrono para corregir el factor de potencia

**Una planta consume 600 kW con fp 0.78 atrasado. Se instala un motor síncrono que absorbe
150 kW eléctricos y opera con fp 0.85 **adelantado**. Halla el nuevo factor de potencia
global.**

<details><summary>Solución</summary>

**Carga original:** $\varphi_1=\arccos(0.78)=38.74^\circ$

```math
Q_1=600\tan(38.74^\circ)=+481.4\ \text{kvar}\quad(\text{consume})
```

**Motor síncrono (fp adelantado ⇒ $Q$ negativa):** $\varphi_2=-31.79^\circ$

```math
Q_2=150\tan(-31.79^\circ)=-93.0\ \text{kvar}\quad(\text{ENTREGA})
```

**Totales:**

```math
P=600+150=750\ \text{kW}\qquad Q=481.4-93.0=388.4\ \text{kvar}
```

```math
\varphi=\arctan\!\left(\frac{388.4}{750}\right)=27.4^\circ\ \Rightarrow\ \text{fp}=\mathbf{0.888\ \text{atrasado}}
```

**Subió de 0.78 a 0.888 sin instalar ni un capacitor**, y de paso se obtuvieron 150 kW de
trabajo mecánico útil. Si se quiere llegar a 0.95, basta **sobreexcitar más** el motor
síncrono (subir $I_F$), que es literalmente girar una perilla.
</details>

---

### R21 — Reactancia síncrona a partir de pruebas

**Generador síncrono de 13.8 kV, Y, 60 Hz. Pruebas:**
- **OCC:** con $I_F=200$ A se miden 13 800 V de línea en vacío.
- **SCC:** con $I_F=200$ A circulan 900 A por las líneas en cortocircuito.
- **Prueba de CD** entre dos terminales: 1.5 V, 100 A.

**Halla $R_A$, $Z_s$ y $X_s$ por fase, y expresa $X_s$ en p.u. si la máquina es de 25 MVA.**

<details><summary>Solución</summary>

**Resistencia (prueba de CD, conexión Y — se miden dos devanados en serie):**

```math
R_A=\frac{1.5}{2(100)}=\mathbf{0.0075\ \Omega}
```

**Impedancia síncrona (ambas pruebas al mismo $I_F$):**

```math
E_A=\frac{13\,800}{\sqrt3}=7967.4\ \text{V}\qquad Z_s=\frac{7967.4}{900}=\mathbf{8.853\ \Omega}
```

```math
X_s=\sqrt{8.853^2-0.0075^2}=\mathbf{8.853\ \Omega}
```

*(La resistencia es tan pequeña que no cambia el resultado ni en la cuarta cifra: por eso
se desprecia sistemáticamente.)*

**En p.u.:**

```math
Z_{base}=\frac{13\,800^2}{25\times10^6}=7.618\ \Omega\ \Rightarrow\ X_{s,pu}=\frac{8.853}{7.618}=\mathbf{1.162\ \text{p.u.}}
```

✔ Rango típico (0.8–1.5 p.u.).

```math
SCR=\frac{1}{1.162}=0.861
```

> ⚠️ Este $X_s$ es el **saturado**, porque se calculó al $I_F$ que da voltaje nominal. Para
> estudios de cortocircuito se usaría el **no saturado**, obtenido de la extrapolación de la
> parte lineal de la OCC (que da un valor **mayor** de $E_A$ y por lo tanto de $X_s$).
</details>

---

## Unidad 5 — Máquinas de inducción

### R22 — Deslizamiento y frecuencia del rotor

**Un motor de inducción de 8 polos, 60 Hz, tiene $s=4$ % a plena carga. Halla $n_s$, $n$,
la velocidad de deslizamiento y $f_r$. ¿Cuánto vale $f_r$ en el instante del arranque?**

<details><summary>Solución</summary>

```math
n_s=\frac{120(60)}{8}=\mathbf{900\ \text{rpm}}\qquad n=900(1-0.04)=\mathbf{864\ \text{rpm}}
```

```math
n_{desl}=900-864=\mathbf{36\ \text{rpm}}\qquad f_r=sf=0.04(60)=\mathbf{2.4\ Hz}
```

**En el arranque** $s=1$ → $f_r=\mathbf{60\ Hz}$.

> 🔧 **Por qué importa esa diferencia (60 Hz vs 2.4 Hz):** a 60 Hz el **efecto piel** en las
> barras del rotor es fuerte → resistencia efectiva alta → **buen par de arranque**. A 2.4 Hz
> no hay efecto piel → resistencia baja → **poco deslizamiento y buena eficiencia en marcha**.
> Ese cambio automático es la base de los motores de ranura profunda y doble jaula (clases
> NEMA B y C).
</details>

---

### R23 — Flujo de potencia completo (el problema estrella)

**Motor de inducción trifásico, 480 V, 6 polos, Y, 60 Hz. Parámetros por fase referidos al
estator: $R_1=0.30\ \Omega$, $R_2'=0.22\ \Omega$, $X_1=0.50\ \Omega$, $X_2'=0.50\ \Omega$,
$X_M=22.0\ \Omega$. Pérdidas rotacionales = 800 W. Con $s=3.5$ %, halla todo el flujo de
potencia, los pares y la eficiencia.**

<details><summary>Solución</summary>

**Paso 1 — Velocidades**

```math
n_s=\frac{120(60)}{6}=1200\ \text{rpm}\qquad \omega_s=125.66\ \text{rad/s}
```

```math
n=1200(0.965)=1158\ \text{rpm}\qquad \omega=121.26\ \text{rad/s}\qquad f_r=0.035(60)=2.1\ \text{Hz}
```

**Paso 2 — Impedancias**

```math
\mathbf Z_2=\frac{0.22}{0.035}+j0.50=6.286+j0.50\ \Omega
```

```math
\mathbf Z_f=\frac{(j22)(6.286+j0.50)}{6.286+j22.50}=\mathbf{5.574+j2.046\ \Omega}
```

```math
\mathbf Z_{tot}=(0.30+j0.50)+(5.574+j2.046)=5.874+j2.546=6.402\angle23.43^\circ\ \Omega
```

**Paso 3 — Corriente**

```math
V_\phi=\frac{480}{\sqrt3}=277.13\ \text{V}\qquad \mathbf I_1=\frac{277.13}{6.402\angle23.43^\circ}=\mathbf{43.28\angle{-23.43^\circ}\ A}
```

```math
\text{fp}=\cos(23.43^\circ)=\mathbf{0.918\ \text{atrasado}}
```

**Paso 4 — Potencias (en cascada)**

```math
P_{ent}=3(277.13)(43.28)(0.918)=\mathbf{33\,018\ W}
```

```math
P_{SCL}=3(43.28)^2(0.30)=\mathbf{1686\ W}
```

```math
P_{AG}=3(43.28)^2(5.574)=\mathbf{31\,332\ W}\quad\checkmark\ (33\,018-1686=31\,332)
```

```math
P_{RCL}=sP_{AG}=0.035(31\,332)=\mathbf{1097\ W}
```

```math
P_{conv}=0.965(31\,332)=\mathbf{30\,235\ W}
```

```math
P_{sal}=30\,235-800=\mathbf{29\,435\ W}=\mathbf{39.5\ HP}
```

**Paso 5 — Pares**

```math
\tau_{ind}=\frac{31\,332}{125.66}=\mathbf{249.3\ \text{N}\cdot\text{m}}\qquad \tau_{carga}=\frac{29\,435}{121.26}=\mathbf{242.7\ \text{N}\cdot\text{m}}
```

**Paso 6 — Eficiencia**

```math
\eta=\frac{29\,435}{33\,018}=\mathbf{89.2\ \%}
```

> 🔴 **Las tres trampas de este problema:**
> 1. Dividir $P_{AG}$ entre $\omega$ en vez de $\omega_s$ para el par inducido.
> 2. Restar las pérdidas rotacionales antes de $P_{conv}$.
> 3. Olvidar el 3 (por fase → trifásico) en alguna potencia.
</details>

---

### R24 — Par máximo y de arranque

**Para el motor de R23, halla el equivalente de Thévenin, $s_{max}$, $\tau_{max}$,
$\tau_{arranque}$ y la corriente de arranque. Compara con los valores nominales.**

<details><summary>Solución</summary>

**Thévenin:**

```math
V_{TH}=277.13\frac{22.0}{\sqrt{0.30^2+22.50^2}}=\mathbf{270.95\ V}
```

```math
\mathbf Z_{TH}=\frac{(j22)(0.30+j0.50)}{0.30+j22.50}=\mathbf{0.2868+j0.4927\ \Omega}
```

**Deslizamiento de par máximo:**

```math
s_{max}=\frac{0.22}{\sqrt{0.2868^2+(0.4927+0.50)^2}}=\frac{0.22}{1.0334}=\mathbf{0.2129}\ \ (n=945\ \text{rpm})
```

**Par máximo:**

```math
\tau_{max}=\frac{3(270.95)^2}{2(125.66)(0.2868+1.0334)}=\mathbf{663.8\ \text{N}\cdot\text{m}}
```

**Par de arranque ($s=1$):**

```math
\tau_{arr}=\frac{3(270.95)^2(0.22)}{125.66\left[(0.2868+0.22)^2+0.9927^2\right]}=\mathbf{310.4\ \text{N}\cdot\text{m}}
```

**Corriente de arranque:** recalculando $\mathbf Z_{tot}$ con $s=1$:

```math
\mathbf I_{arr}=\mathbf{248.6\ A}=\mathbf{5.74\times I_{nom}}
```

**Comparación:**

| | Valor | Relación con lo nominal |
|---|---|---|
| $\tau_{nom}$ | 249.3 N·m | 1.00 |
| $\tau_{arranque}$ | 310.4 N·m | **1.25** |
| $\tau_{max}$ | 663.8 N·m | **2.66** |
| $I_{arranque}$ | 248.6 A | **5.74** |

✔ Todo dentro de los rangos NEMA típicos de un motor **clase B**.
</details>

---

### R25 — Efecto de la caída de voltaje

**El motor de R23 se instala al final de un cable largo y en la práctica recibe 432 V
(10 % menos). (a) ¿Cuál es su nuevo par máximo y de arranque? (b) Si la carga exige 300 N·m
en el arranque, ¿arranca? (c) ¿Cambió $s_{max}$?**

<details><summary>Solución</summary>

**(a)** $\tau\propto V^2$, y $(0.90)^2=0.81$:

```math
\tau_{max}=663.8(0.81)=\mathbf{537.7\ \text{N}\cdot\text{m}}\qquad \tau_{arr}=310.4(0.81)=\mathbf{251.4\ \text{N}\cdot\text{m}}
```

**(b)** La carga exige **300 N·m** y el motor solo puede dar **251.4 N·m** en el arranque:
**NO ARRANCA.** El rotor se queda bloqueado, la corriente permanece en ~5.7× la nominal
($\approx224$ A a 432 V) y **el motor se quema en 10–30 segundos** si la protección térmica
no actúa.

*(A 480 V sí arrancaría: 310.4 > 300, aunque con muy poco margen — un diseño imprudente.)*

**(c)** **NO.** $s_{max}=\dfrac{R_2'}{\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}}$ **no contiene el
voltaje**. La curva se "achata" verticalmente pero el pico sigue en $s=0.2129$.

> 🔧 **Esto es un problema real de instalación, no un ejercicio académico.** La NOM-001-SEDE
> limita la caída de tensión al 3 % en alimentadores y 5 % total precisamente por esto. Es
> una de las causas más comunes de motores quemados en la industria.
</details>

---

### R26 — Arranque estrella-triángulo

**Un motor de 40 HP, 480 V, código NEMA G (6.0 kVA/HP), con $\tau_{arr,DOL}=1.25\,\tau_{nom}$,
se va a arrancar. (a) Corriente de arranque en directo. (b) Corriente y par en Y-Δ.
(c) Si la carga es una bomba centrífuga que requiere 20 % del par nominal para arrancar,
¿funciona? (d) ¿Y si fuera una banda transportadora cargada que requiere 70 %?**

<details><summary>Solución</summary>

**(a)** $S_{arr}=40(6.0)=240$ kVA

```math
I_{arr,DOL}=\frac{240\,000}{\sqrt3(480)}=\mathbf{288.7\ A}
```

**(b)** En Y-Δ, **ambos se reducen a un tercio**:

```math
I_{arr,Y}=\frac{288.7}{3}=\mathbf{96.2\ A}\qquad \tau_{arr,Y}=\frac{1.25\,\tau_{nom}}{3}=\mathbf{0.417\,\tau_{nom}}
```

**(c) Bomba centrífuga (20 % del par):** $0.417>0.20$ ✔ **SÍ arranca**, con buen margen.
Además, una bomba centrífuga tiene par **cuadrático** ($\tau\propto n^2$, §0.5.5), así que
su demanda de par **crece despacio** mientras el motor acelera. **Es la aplicación ideal
para Y-Δ.**

**(d) Banda cargada (70 % del par):** $0.417<0.70$ ✘ **NO arranca.** El motor se quedaría
zumbando en Y, tomando 96 A indefinidamente, hasta que la protección térmica lo dispare.
**Solución:** arrancador por autotransformador al 80 % ($\tau=0.64\times1.25=0.80\,\tau_{nom}$ ✔),
un arrancador suave con rampa de par, o un VFD.

> 🔑 **La regla:** Y-Δ solo sirve para cargas que arrancan **casi en vacío**. Elegirlo mal
> es uno de los errores más caros en instalaciones industriales.
</details>

---

### R27 — Determinación de parámetros por pruebas

**Pruebas sobre un motor de 460 V, 3φ, 4 polos, Y, 60 Hz, clase NEMA B:**
- **CD** (entre dos terminales): 8.0 V, 24.0 A
- **Vacío:** 460 V, 12.5 A, 900 W
- **Rotor bloqueado a 15 Hz:** 38.0 V, 45.0 A, 1800 W

**Halla $R_1$, $R_2'$, $X_1$, $X_2'$, $X_M$ y las pérdidas rotacionales.**

<details><summary>Solución</summary>

**(1) Prueba de CD** (conexión Y ⇒ se miden dos devanados en serie):

```math
R_1=\frac{8.0}{2(24.0)}=\mathbf{0.1667\ \Omega}
```

**(2) Rotor bloqueado** (los valores medidos son de línea; hay que pasarlos a fase):

```math
V_\phi=\frac{38.0}{\sqrt3}=21.94\ \text{V}\qquad \lvert Z_{RB} \rvert=\frac{21.94}{45.0}=0.4875\ \Omega
```

```math
R_{RB}=\frac{1800}{3(45.0)^2}=0.2963\ \Omega=R_1+R_2'\ \Rightarrow\ \boxed{R_2'=0.2963-0.1667=0.1296\ \Omega}
```

```math
X_{RB@15Hz}=\sqrt{0.4875^2-0.2963^2}=0.3872\ \Omega
```

**Corrección a 60 Hz** (la reactancia es proporcional a la frecuencia):

```math
X_1+X_2'=\frac{60}{15}(0.3872)=1.549\ \Omega
```

**Reparto clase B (40 / 60):**

```math
\boxed{X_1=0.40(1.549)=0.620\ \Omega}\qquad \boxed{X_2'=0.60(1.549)=0.929\ \Omega}
```

**(3) Prueba de vacío:**

```math
V_\phi=\frac{460}{\sqrt3}=265.6\ \text{V}\qquad \lvert Z_{vacío} \rvert=\frac{265.6}{12.5}=21.25\ \Omega=X_1+X_M
```

```math
\boxed{X_M=21.25-0.620=20.63\ \Omega}
```

```math
P_{rot}=P_{vacío}-3I^2R_1=900-3(12.5)^2(0.1667)=900-78.1=\mathbf{821.9\ W}
```

> ⚠️ **La corrección de frecuencia en la prueba de rotor bloqueado es obligatoria** y es lo
> que más se olvida. Se hace a 15 Hz precisamente para que la distribución de corriente en
> las barras sea la de operación normal (sin efecto piel) y los parámetros sirvan para
> predecir el comportamiento en marcha.
</details>

---

### R28 — Motor monofásico

**(a) ¿Por qué un motor monofásico de inducción no arranca solo? (b) ¿Por qué sí sigue
girando si se le da un empujón? (c) Un ventilador de techo usa un motor PSC. Si se le quema
el capacitor, ¿qué síntoma tendrá?**

<details><summary>Solución</summary>

**(a)** Un solo devanado produce un campo **pulsante** sobre un eje fijo, no un campo
giratorio. Por la identidad $\sin A\cos B=\tfrac12[\sin(A-B)+\sin(A+B)]$, ese campo pulsante
equivale a **dos campos giratorios de amplitud mitad girando en sentidos opuestos**. En
reposo, ambos ven el mismo deslizamiento ($s=1$) y producen **pares iguales y opuestos**:
**par neto CERO**. El motor solo zumba y vibra.

**(b)** Al girar a una velocidad $n$, el campo **directo** pasa a tener deslizamiento
pequeño ($s$), mientras el campo **inverso** tiene deslizamiento $2-s$ (casi 2). Como el par
crece mucho al reducir el deslizamiento en la zona de operación, el par del campo directo
**supera ampliamente** al del inverso → **par neto en el sentido del empujón** → el motor
acelera solo y se queda girando.

**(c) Motor PSC sin capacitor:** el devanado auxiliar queda sin desfase útil (o desconectado
del todo) → **el motor NO arranca**: zumba, se calienta y no gira. Pero si se le da un
empujón con la mano, **arranca y funciona** (aunque con menos par y peor factor de potencia).
🔧 **Ese es exactamente el síntoma clásico del capacitor de marcha averiado en un
ventilador de techo o una manejadora de aire**, y es de las reparaciones más comunes que
existen.
</details>

---

## Unidad 6 — Motores especiales

### R29 — Motor a pasos en una impresora 3D

**Una impresora 3D usa un motor NEMA 17 de 1.8°/paso acoplado a una polea GT2 de 20 dientes
(paso de banda: 2 mm/diente). El driver está en 1/16 de micropaso. Halla: (a) la resolución
lineal, (b) los micropasos/mm que hay que configurar en el firmware, (c) los pulsos/s para
moverse a 60 mm/s, (d) ¿mejora la precisión si pasas a 1/32?**

<details><summary>Solución</summary>

**(a)** Perímetro efectivo de la polea: $20\ \text{dientes}\times2\ \text{mm}=40$ mm/vuelta.

```math
\text{Micropasos/vuelta}=\frac{360}{1.8}\times16=200\times16=3200
```

```math
\text{Resolución}=\frac{40\ \text{mm}}{3200}=\mathbf{0.0125\ \text{mm}}\ (12.5\ \mu\text{m})
```

**(b)**

```math
\text{steps/mm}=\frac{3200}{40}=\mathbf{80\ \text{micropasos/mm}}
```
*(Este es literalmente el valor `DEFAULT_AXIS_STEPS_PER_UNIT = 80` que trae Marlin para los
ejes X e Y de casi toda impresora con GT2-20 y 1/16. Ahora sabes de dónde sale.)* 🔧

**(c)**

```math
60\ \frac{\text{mm}}{\text{s}}\times80\ \frac{\text{pasos}}{\text{mm}}=\mathbf{4800\ \text{pasos/s}}
```
*(= 1.5 rev/s = 90 rpm del motor.)*

**(d)** **NO mejora la precisión.** Pasar a 1/32 duplica la **resolución de comando**
(0.00625 mm) y hace el movimiento **más suave y silencioso**, pero la **exactitud** sigue
limitada por:
- El error de fabricación del motor (±5 % del paso completo ≈ ±0.01 mm aquí)
- El juego (*backlash*) de la banda y la polea
- La rigidez del pórtico

> 🔑 **Micropasos = suavidad y silencio, NO exactitud.** Confundir ambas cosas es el mito más
> extendido de la impresión 3D. Y además, más micropasos exige más pulsos/s del
> microcontrolador: a 1/128 y velocidades altas, el firmware se queda sin ciclos.
</details>

---

### R30 — Selección de servomotor para un eje de robot

**Un eje de robot debe mover una carga de $J_L=0.12$ kg·m² que gira a 90 rpm máximo, con
2.5 N·m de fricción. El perfil de movimiento es: acelerar en 0.15 s, moverse 0.6 s a
velocidad constante, frenar en 0.15 s, y reposar 0.4 s. Se dispone de un servomotor con
$J_m=2.5\times10^{-4}$ kg·m², par continuo 1.27 N·m y par pico 3.8 N·m a 3000 rpm.**

**(a) Elige la relación de reducción. (b) Verifica el acoplamiento de inercias.
(c) Calcula los pares del ciclo. (d) ¿Sirve el motor?**

<details><summary>Solución</summary>

**(a) Relación de reducción**

```math
i=\frac{n_{motor}}{n_{carga}}=\frac{3000}{90}=33.3\ \Rightarrow\ \text{se elige una caja comercial de }\ \boxed{i=30}
```

(velocidad del motor a 90 rpm de carga: $30\times90=2700$ rpm ✔ dentro del rango).

**(b) Acoplamiento de inercias**

```math
J_{ref}=\frac{0.12}{30^2}=\frac{0.12}{900}=1.333\times10^{-4}\ \text{kg}\cdot\text{m}^2
```

```math
\text{Relación}=\frac{1.333\times10^{-4}}{2.5\times10^{-4}}=\mathbf{0.53}
```

✔ **Excelente** (el rango recomendado es 1–5; por debajo de 1 el motor domina, lo que da una
respuesta muy rígida y fácil de sintonizar).

**(c) Pares del ciclo** (en el eje del motor, suponiendo $\eta_{caja}=0.90$)

Aceleración de la carga: $\omega_L=90\cdot\frac{2\pi}{60}=9.425$ rad/s en 0.15 s →
$\alpha_L=62.83$ rad/s². En el motor: $\alpha_m=30(62.83)=1885$ rad/s².

```math
\tau_{\text{fricción,ref}}=\frac{2.5}{30(0.90)}=0.0926\ \text{N}\cdot\text{m}
```

| Fase | Cálculo | $\tau$ | $t$ |
|---|---|---|---|
| **Acelerar** | $(J_m+J_{ref})\alpha_m+\tau_{f,ref}=(3.833\times10^{-4})(1885)+0.0926$ | **0.815 N·m** | 0.15 s |
| **Constante** | solo fricción | **0.093 N·m** | 0.60 s |
| **Frenar** | $-(3.833\times10^{-4})(1885)+0.0926$ | **−0.630 N·m** | 0.15 s |
| **Reposo** | — | 0 | 0.40 s |

*(Al frenar, la fricción **ayuda**, así que se resta del par de inercia.)*

**Par RMS:**

```math
\tau_{RMS}=\sqrt{\frac{(0.815)^2(0.15)+(0.093)^2(0.60)+(0.630)^2(0.15)}{1.30}}
```

```math
=\sqrt{\frac{0.0996+0.0052+0.0595}{1.30}}=\sqrt{0.1264}=\mathbf{0.356\ \text{N}\cdot\text{m}}
```

**(d) Verificación**

| Criterio | Requerido | Motor | ¿Cumple? |
|---|---|---|---|
| Par **continuo** ≥ $\tau_{RMS}$ | 0.356 N·m | 1.27 N·m | ✅ margen 3.6× |
| Par **pico** ≥ $\tau_{max}$ | 0.815 N·m | 3.8 N·m | ✅ margen 4.7× |
| Velocidad | 2700 rpm | 3000 rpm | ✅ |
| Relación de inercias | 0.53 | ideal 1–5 | ✅ |

**El motor SIRVE, y de hecho está sobrado.** Se podría bajar a un modelo más pequeño y barato
— aunque conservar margen es buena práctica para absorber fricciones no modeladas,
desgaste, y futuros cambios de carga.

> 🔑 **El método completo, en orden:** (1) relación de reducción por **velocidad**;
> (2) inercia reflejada y acoplamiento; (3) pares del **ciclo** con signos correctos;
> (4) $\tau_{RMS}$ contra el continuo y $\tau_{pico}$ contra el pico. **Nunca selecciones un
> motor solo por el par máximo: el límite continuo es TÉRMICO.**
</details>

---

**Anterior:** [← Formulario](07-formulario.md) · **Siguiente:** [Glosario y placa de datos →](09-glosario-y-placa-de-datos.md)
