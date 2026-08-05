# 09 · Problemario

> **Cómo usarlo.** Los problemas **resueltos** muéstralos primero tapando la
> solución: intenta 10 minutos, luego compara. Los **propuestos** hazlos
> cronometrados (5–10 min cada uno) para simular examen. Las respuestas vienen
> al final de cada bloque, plegadas.

**Índice**
- [Unidad 1 — Diodos](#unidad-1--diodos)
- [Unidad 2 — Fuentes](#unidad-2--fuentes-lineales)
- [Unidad 3a — BJT](#unidad-3a--bjt)
- [Unidad 3b — FET](#unidad-3b--fet)
- [Unidad 3c — Diferencial y opto](#unidad-3c--diferencial-y-optoacopladores)
- [Unidad 4 — Amplificadores operacionales](#unidad-4--amplificadores-operacionales)
- [Examen de práctica integrador](#examen-de-práctica-integrador)

---

# Unidad 1 — Diodos

## ✅ P1.1 (resuelto) — Circuito serie básico

**Enunciado.** Una fuente de 9 V alimenta una resistencia de 1.5 kΩ en serie con
un diodo de silicio. Halla $I_D$, $V_D$, la potencia disipada en el diodo y su
resistencia dinámica $r_d$.

**Solución.**

*Paso 1 — Modelo.* Como 9 V ≫ 0.7 V, el modelo de caída constante es adecuado.

*Paso 2 — LVK en la malla:*
$$9 = I_DR + V_D \;\Rightarrow\; I_D = \frac{9-0.7}{1500} = \frac{8.3}{1500} = \mathbf{5.533\ mA}$$

*Paso 3 —* $V_D = \mathbf{0.7\ V}$ (por el modelo).

*Paso 4 — Potencia:*
$$P_D = V_DI_D = 0.7\times5.533\ \text{mA} = \mathbf{3.87\ mW}$$
(Un 1N4148 aguanta 500 mW: sobra.)

*Paso 5 — Resistencia dinámica:*
$$r_d = \frac{26\ \text{mV}}{5.533\ \text{mA}} = \mathbf{4.70\ \Omega}$$

> **Interpretación:** esos 4.7 Ω son la resistencia que "ve" una señal pequeña
> superpuesta. Comparados con los 1500 Ω de $R$, son despreciables — por eso el
> modelo de 0.7 V funciona tan bien.

---

## ✅ P1.2 (resuelto) — Método de suposición

**Enunciado.** $V=10$ V alimenta $R_1 = 4.7$ kΩ hasta el nodo A. Del nodo A a
tierra hay dos ramas en paralelo: un diodo de Si (ánodo en A) y $R_2=3.3$ kΩ.
Determina si el diodo conduce y halla todas las corrientes.

**Solución.**

*Paso 1 — Prueba: ¿conduce el diodo?* Quítalo mentalmente y calcula $V_A$:
$$V_A = 10\times\frac{3.3}{4.7+3.3} = 10\times0.4125 = 4.125\ \text{V}$$
Como $4.125 > 0.7$ V, **el diodo SÍ conduce**. ✔

*Paso 2 — Con el diodo conduciendo,* $V_A$ queda anclado en **0.7 V**.

*Paso 3 — Corrientes:*
$$I_{R_1} = \frac{10-0.7}{4700} = \mathbf{1.979\ mA}$$
$$I_{R_2} = \frac{0.7}{3300} = \mathbf{0.212\ mA}$$
$$I_D = I_{R_1}-I_{R_2} = \mathbf{1.767\ mA}$$

*Paso 4 — Verificación:* $I_D > 0$ ✔ consistente con la suposición.

---

## ✅ P1.3 (resuelto) — Regulador Zener con dos cargas

**Enunciado.** $V_{in}=20$ V, $R_S=220\ \Omega$, Zener de $V_Z=10$ V / 1 W.
Analiza para (a) $R_L=1$ kΩ y (b) $R_L=100\ \Omega$.

**Solución.**

**(a) $R_L = 1$ kΩ**

*Paso 1 — ¿Está el Zener en ruptura?* Quítalo y calcula:
$$V_L = 20\frac{1000}{220+1000} = 16.39\ \text{V} > V_Z = 10\ \text{V} \;\Rightarrow\; \textbf{Zener ON} ✔$$

*Paso 2 — Con el Zener regulando, $V_L = V_Z = 10$ V:*
$$I_{R_S}=\frac{20-10}{220}=\mathbf{45.45\ mA} \qquad I_L=\frac{10}{1000}=\mathbf{10\ mA}$$
$$I_Z = 45.45-10 = \mathbf{35.45\ mA}$$

*Paso 3 — Potencia del Zener:*
$$P_Z = 10\times35.45\ \text{mA} = \mathbf{354.5\ mW} < 1\ \text{W}\ ✔$$

**(b) $R_L = 100\ \Omega$**

*Paso 1 — Prueba:*
$$V_L = 20\frac{100}{320} = 6.25\ \text{V} < 10\ \text{V} \;\Rightarrow\; \textbf{Zener APAGADO} ✖$$

*Paso 2 —* El Zener no conduce, es un circuito abierto. **No hay regulación**:
$$V_L = \mathbf{6.25\ V} \qquad I_L = \frac{6.25}{100} = \mathbf{62.5\ mA} \qquad I_Z = 0$$

> **Moraleja:** un regulador Zener deja de regular si la carga pide demasiada
> corriente. El límite es cuando $I_Z$ cae por debajo de $I_{ZK}$.

---

## ✅ P1.4 (resuelto) — Recortador y sujetador

**Enunciado.** Entrada senoidal de ±12 V pico. Dibuja la salida de:
(a) un recortador paralelo con el diodo hacia tierra (cátodo a tierra) y una
fuente de 5 V en serie con el diodo;
(b) un sujetador con capacitor en serie y diodo del nodo de salida a tierra
(ánodo a tierra).

**Solución.**

**(a) Recortador.** El diodo conduce cuando $v_{out}$ intenta subir por encima de
$5 + 0.7 = 5.7$ V.
- Mientras $v_{in} < 5.7$ V: diodo abierto ⟹ $v_{out} = v_{in}$.
- Cuando $v_{in} \ge 5.7$ V: diodo conduce ⟹ $v_{out}$ **queda fijo en 5.7 V**.

**Salida:** senoidal con la cresta positiva **plana en +5.7 V**, y el semiciclo
negativo intacto hasta −12 V.

**(b) Sujetador con el ánodo a tierra** (cátodo al nodo de salida): el diodo
conduce cuando el nodo intenta bajar de −0.7 V. En el primer semiciclo negativo
el capacitor se carga a 11.3 V, y luego la señal completa queda desplazada
**hacia arriba**.

**Salida:** senoidal de la misma amplitud (24 V pico a pico) oscilando entre
**−0.7 V y +23.3 V**.

> **Regla para no equivocarse:** el sujetador **no cambia el valor pico a pico**,
> sólo el nivel de DC. El recortador **sí** cambia la forma de la onda.

---

## 📝 Propuestos — Unidad 1

**1.5** Fuente de 15 V, $R=3.3$ kΩ, diodo de Si. Halla $I_D$, $P_R$, $r_d$.

**1.6** LED azul ($V_F=3.2$ V) a 18 mA desde 12 V. Calcula $R$ comercial, la
corriente real y la potencia de la resistencia.

**1.7** Un diodo tiene $I_S=4$ nA a 25 °C. ¿Cuánto vale a 95 °C? ¿Y $V_D$ si a
25 °C valía 0.70 V?

**1.8** $V=8$ V — $R_1=2.2$ kΩ — nodo A; de A a tierra: un diodo de Si (ánodo en
A) y $R_2=1$ kΩ. Determina el estado del diodo y todas las corrientes.

**1.9** Zener de 6.2 V / 500 mW, $R_S=330\ \Omega$, $V_{in}=15$ V, $R_L=470\ \Omega$.
¿Regula? ¿Cuánto vale $I_Z$ y $P_Z$?

**1.10** Dos diodos de Si en serie con $R=1$ kΩ desde 12 V. ¿Cuánto vale $I$?
¿Y si están en paralelo (mismo sentido)?

<details><summary><b>Respuestas 1.5–1.10</b></summary>

**1.5** $I_D=(15-0.7)/3300 = \mathbf{4.33\ mA}$;
$P_R = (4.33\text{m})^2(3300) = \mathbf{61.9\ mW}$;
$r_d = 26/4.33 = \mathbf{6.00\ \Omega}$.

**1.6** $R=(12-3.2)/0.018 = 489\ \Omega \to \mathbf{470\ \Omega}$;
$I_F = 8.8/470 = \mathbf{18.7\ mA}$;
$P_R = (0.0187)^2(470) = \mathbf{164\ mW}$ → 1/4 W ✔

**1.7** $I_S = 4\ \text{nA}\cdot2^{(95-25)/10} = 4\cdot2^7 = \mathbf{512\ nA}$.
$V_D = 0.70 - 0.002(70) = \mathbf{0.56\ V}$.

**1.8** Sin diodo: $V_A = 8(1/3.2) = 2.5$ V > 0.7 ⟹ **conduce**.
$V_A = 0.7$ V; $I_{R1}=(8-0.7)/2200 = 3.318$ mA;
$I_{R2}=0.7/1000 = 0.7$ mA; $I_D = \mathbf{2.618\ mA}$.

**1.9** Sin Zener: $V_L = 15(470/800) = 8.81$ V > 6.2 ⟹ **sí regula**.
$I_{RS}=(15-6.2)/330 = 26.67$ mA; $I_L = 6.2/470 = 13.19$ mA;
$I_Z = \mathbf{13.48\ mA}$; $P_Z = 6.2(0.01348) = \mathbf{83.6\ mW}$ < 500 mW ✔

**1.10** Serie: $I = (12-1.4)/1000 = \mathbf{10.6\ mA}$.
Paralelo: $I_{total} = (12-0.7)/1000 = \mathbf{11.3\ mA}$, pero **no se reparte
por igual**: por la exponencial, el diodo con menor $V_F$ toma casi toda la
corriente. Se necesitan resistencias de balanceo en serie con cada diodo.
</details>

---

# Unidad 2 — Fuentes lineales

## ✅ P2.1 (resuelto) — Diseño completo de una fuente de 9 V / 400 mA

**Enunciado.** Diseña una fuente lineal de +9 V, 400 mA, usando un transformador
de 12 V RMS, rectificador de puente y un 7809 (dropout 2 V). Calcula $C$, el
rizo, la potencia disipada y el disipador necesario ($T_A=40$ °C,
$T_{J(max)}=125$ °C, $\theta_{JC}=5$, $\theta_{CS}=1$ °C/W).

**Solución.**

*Paso 1 — Voltaje pico tras el puente* (2 diodos en el camino):
$$V_m = 12\sqrt2 - 1.4 = 16.97 - 1.4 = \mathbf{15.57\ V}$$

*Paso 2 — Rizo máximo permitido.* El 7809 necesita $V_{in}\ge 9+2 = 11$ V **en
todo momento**:
$$V_{r(pp),max} = 15.57 - 11 = 4.57\ \text{V}$$

*Paso 3 — Capacitor.* Diseñando con un objetivo cómodo de $V_{r(pp)}=2$ V, y con
$f_r = 120$ Hz (onda completa):
$$C = \frac{I_L}{f_rV_{r(pp)}} = \frac{0.4}{120\times2} = 1667\ \mu\text{F} \;\to\; \boxed{2200\ \mu\text{F}/25\ \text{V}}$$

*Paso 4 — Verificación con el valor comercial:*
$$V_{r(pp)} = \frac{0.4}{120\times2200\times10^{-6}} = \mathbf{1.515\ V}$$
$$V_{min} = 15.57 - 1.52 = \mathbf{14.06\ V} \ge 11\ \text{V}\ ✔ \text{ (margen de 3 V)}$$
$$V_{DC} = 15.57 - \frac{1.52}{2} = \mathbf{14.81\ V}$$

*Paso 5 — Factor de rizo:*
$$V_{r(rms)} = \frac{1.515}{2\sqrt3} = 0.437\ \text{V} \quad\Rightarrow\quad r = \frac{0.437}{14.81}\times100 = \mathbf{2.95\ \%}$$

*Paso 6 — Potencia en el regulador:*
$$P_D = (14.81-9)(0.4) = \mathbf{2.33\ W}$$

*Paso 7 — Disipador:*
$$\theta_{total} \le \frac{125-40}{2.33} = 36.6\ °\text{C/W} \;\Rightarrow\; \theta_{SA} \le 36.6-5-1 = \mathbf{30.6\ °C/W}$$
Un disipador chico de aletas (20 °C/W) cumple con margen. **Sin disipador**
($\theta_{JA}=65$): $T_J = 40+2.33(65) = 191$ °C ⟹ se apagaría por protección
térmica. ❌

*Paso 8 — Diodos:* PIV = $V_m = 16.97$ V, $I_{prom} = 0.4$ A ⟹ **1N4007** de
sobra.

*Paso 9 — Transformador:* $I_{sec(rms)}\approx1.8\times0.4 = 0.72$ A ⟹ pide **1 A**.

---

## ✅ P2.2 (resuelto) — Diseño de un regulador Zener por peor caso

**Enunciado.** Diseña un regulador Zener de 6.8 V alimentado de $16\pm2$ V, para
una carga de 0 a 25 mA. $I_{ZK}=5$ mA. Elige $R_S$ y la potencia del Zener y de
la resistencia.

**Solución.**

*Paso 1 — Peor caso B (mínima $I_Z$): $V_{in}$ mínimo y carga máxima.*
$$R_{S(max)} = \frac{V_{in(min)}-V_Z}{I_{ZK}+I_{L(max)}} = \frac{14-6.8}{0.005+0.025} = \frac{7.2}{0.030} = 240\ \Omega$$

*Paso 2 — Elige el valor comercial inmediato inferior:* $R_S = \mathbf{220\ \Omega}$.

*Paso 3 — Peor caso A (máxima $I_Z$): $V_{in}$ máximo y carga desconectada.*
$$I_{Z(max)} = \frac{18-6.8}{220} = \mathbf{50.9\ mA} \quad\Rightarrow\quad P_Z = 6.8\times0.0509 = \mathbf{346\ mW}$$
Necesitas un Zener de **500 mW** o más (mejor 1 W, para margen). Un 1N4736A
(6.8 V, 1 W) es la elección. ✔

*Paso 4 — Potencia en $R_S$:*
$$P_{R_S} = \frac{(18-6.8)^2}{220} = \frac{125.4}{220} = \mathbf{570\ mW} \;\Rightarrow\; \text{resistencia de \textbf{1 W}}$$

*Paso 5 — Verificación del peor caso B con $R_S=220$:*
$$I_{Z(min)} = \frac{14-6.8}{220}-0.025 = 32.7-25 = \mathbf{7.7\ mA} \ge 5\ \text{mA}\ ✔$$

---

## 📝 Propuestos — Unidad 2

**2.3** Transformador de 24 V RMS con toma central y rectificador de onda
completa. ¿$V_m$ por rama? ¿$V_{DC}$ sin filtro? ¿PIV de los diodos?

**2.4** Diseña $C$ para $V_{r(pp)}\le0.8$ V con $I_L=1.2$ A en un puente a 60 Hz.

**2.5** Un 7812 recibe 18 V DC y entrega 700 mA. Calcula $P_D$ y el $\theta_{SA}$
máximo del disipador si $T_A=45$ °C y $T_{J(max)}=125$ °C ($\theta_{JC}=5$,
$\theta_{CS}=1$).

**2.6** LM317 con $R_1=240\ \Omega$. ¿Qué $R_2$ da 15 V? ¿Y qué voltaje da con un
potenciómetro de 5 kΩ al máximo?

**2.7** Una fuente da 12.6 V sin carga y 11.9 V a 800 mA. Calcula la regulación
de carga y la resistencia de salida equivalente.

**2.8** ¿Por qué un capacitor de filtro más grande aumenta la corriente pico en
los diodos?

<details><summary><b>Respuestas 2.3–2.8</b></summary>

**2.3** Cada rama da 12 V RMS ⟹ $V_m = 12\sqrt2 = \mathbf{16.97}$ V (menos 0.7 del
diodo = 16.27 V). $V_{DC}$ sin filtro $= 2(16.97)/\pi = \mathbf{10.80}$ V.
**PIV $=2V_m = 33.9$ V** (toma central).

**2.4** $C = 1.2/(120\times0.8) = \mathbf{12\,500\ \mu F}$ → comercial
**15 000 µF/25 V** (o dos de 6800 µF en paralelo).

**2.5** $P_D = (18-12)(0.7) = \mathbf{4.2\ W}$.
$\theta_{total}\le(125-45)/4.2 = 19.0$ °C/W ⟹
$\theta_{SA}\le 19.0-5-1 = \mathbf{13.0\ °C/W}$ (disipador mediano con pasta).

**2.6** $15 = 1.25(1+R_2/240) \Rightarrow R_2 = 240(12-1) = \mathbf{2640\ \Omega}$
→ 2.7 kΩ (que da 15.3 V). Con 5 kΩ: $V = 1.25(1+5000/240) = \mathbf{27.3\ V}$.

**2.7** $\%VR = (12.6-11.9)/11.9\times100 = \mathbf{5.88\ \%}$.
$R_{out} = \Delta V/\Delta I = 0.7/0.8 = \mathbf{0.875\ \Omega}$.

**2.8** Porque el capacitor se descarga menos entre picos, así que el diodo sólo
conduce durante un **ángulo más estrecho** cerca de la cresta. Como la carga
total que debe reponer cada ciclo es la misma ($Q=I_LT$), entregarla en menos
tiempo exige un **pico de corriente mayor**. Por eso hay que revisar $I_{FSM}$
del diodo y usar un limitador de irrupción.
</details>

---

# Unidad 3a — BJT

## ✅ P3.1 (resuelto) — Polarización por divisor: exacto vs aproximado

**Enunciado.** $V_{CC}=18$ V, $R_1=82$ kΩ, $R_2=12$ kΩ, $R_C=3.6$ kΩ,
$R_E=1.2$ kΩ, $\beta=120$. Halla el punto Q por el método exacto y por el
aproximado; verifica la regla de validez y la región de operación.

**Solución.**

*Paso 1 — Thévenin del divisor:*
$$V_{TH} = 18\frac{12}{94} = \mathbf{2.298\ V} \qquad R_{TH} = \frac{82\times12}{94} = \mathbf{10.47\ k\Omega}$$

*Paso 2 — Malla de base (exacto):*
$$I_B = \frac{2.298-0.7}{10\,470+121(1200)} = \frac{1.598}{155\,670} = \mathbf{10.27\ \mu A}$$

*Paso 3 — Corrientes:*
$$I_C = 120(10.27\mu) = \mathbf{1.232\ mA} \qquad I_E = 121(10.27\mu) = \mathbf{1.242\ mA}$$

*Paso 4 — Voltajes:*
$$V_E = 1.242\ \text{mA}\times1.2\ \text{k}\Omega = \mathbf{1.490\ V}$$
$$V_C = 18 - 1.232(3.6) = \mathbf{13.566\ V}$$
$$V_{CE} = 13.566-1.490 = \mathbf{12.08\ V}$$

*Paso 5 — Región:* $V_{BE}=0.7$ V ✔ y $V_{CE}=12.08 > 0.2$ V ✔ ⟹ **región activa.**

*Paso 6 — Método aproximado:*
$$V_B \approx 2.298\ \text{V} \Rightarrow V_E = 1.598\ \text{V} \Rightarrow I_E = \frac{1.598}{1200} = \mathbf{1.332\ mA}$$
Error respecto al exacto: $(1.332-1.242)/1.242 = \mathbf{+7.2\ \%}$.

*Paso 7 — Regla de validez:* $\beta R_E = 120(1200) = 144$ kΩ contra
$10R_2 = 120$ kΩ. **Se cumple** (144 > 120), y efectivamente el error es < 10 %.
✔

---

## ✅ P3.2 (resuelto) — Amplificador EC completo

**Enunciado.** Al circuito de P3.1 se le agregan: $C_E$ desacoplando $R_E$,
capacitores de acoplamiento y $R_L=12$ kΩ. Halla $r_e$, $A_v$, $Z_i$, $Z_o$, la
ganancia en dB y la excursión máxima de salida.

**Solución.**

*Paso 1 — Del análisis DC (P3.1):* $I_E = 1.242$ mA, $V_{CEQ}=12.08$ V,
$I_{CQ}=1.232$ mA.

*Paso 2 — Resistencia dinámica del emisor:*
$$r_e = \frac{26\ \text{mV}}{1.242\ \text{mA}} = \mathbf{20.93\ \Omega}$$

*Paso 3 — Carga AC* (recuerda: $V_{CC}$ es tierra en AC):
$$R_C' = R_C\parallel R_L = \frac{3.6\times12}{15.6} = \mathbf{2.769\ k\Omega}$$

*Paso 4 — Ganancia:*
$$A_v = -\frac{R_C'}{r_e} = -\frac{2769}{20.93} = \mathbf{-132.3} \qquad (42.4\ \text{dB, con inversión de 180°})$$

*Paso 5 — Impedancias:*
$$\beta r_e = 120(20.93) = 2.512\ \text{k}\Omega$$
$$Z_i = R_{TH}\parallel\beta r_e = 10.47\text{k}\parallel2.512\text{k} = \mathbf{2.03\ k\Omega}$$
$$Z_o \approx R_C = \mathbf{3.6\ k\Omega}$$

*Paso 6 — Excursión máxima:*
$$I_{CQ}R_C' = 1.232\ \text{mA}\times2.769\ \text{k}\Omega = 3.41\ \text{V}$$
$$V_{o(pico,max)} = \min(12.08,\ 3.41) = \mathbf{3.41\ V\ pico}$$

> **Diagnóstico:** el punto Q está **desbalanceado** en la recta de carga AC (se
> recortará por saturación mucho antes que por corte). Para maximizar excursión
> habría que subir $I_{CQ}$ o subir $R_C$.

*Paso 7 — Verificación de "pequeña señal":* con $v_{be(pico)}\le10$ mV, la señal
de entrada máxima es de 10 mV pico y la salida sería $132.3\times10\ \text{mV} =
1.32$ V pico — dentro del límite de 3.41 V. ✔

---

## ✅ P3.3 (resuelto) — Diseño de interruptor

**Enunciado.** Diseña un driver con 2N2222 ($\beta_{min}=50$) para un relevador de
24 V cuya bobina es de 400 Ω, controlado desde un pin de 3.3 V. Incluye
protecciones.

**Solución.**

*Paso 1 — Corriente de colector:*
$$I_C = \frac{24}{400} = \mathbf{60\ mA}$$
(Verifica: el 2N2222 aguanta 800 mA ✔ y $V_{CEO}=40$ V > 24 V ✔)

*Paso 2 — Corriente de base con saturación forzada ($\beta_{forzada}=10$):*
$$I_B = \frac{60\ \text{mA}}{10} = \mathbf{6\ mA}$$

*Paso 3 — Resistencia de base:*
$$R_B = \frac{3.3-0.7}{0.006} = 433\ \Omega \;\to\; \mathbf{390\ \Omega}$$
Recalculando: $I_B = 2.6/390 = 6.67$ mA ✔ (aún más margen de saturación).

*Paso 4 — Verifica que el micro pueda dar 6.67 mA.* Un pin de ESP32 da 12 mA
típico, uno de Arduino 20 mA ✔.

*Paso 5 — Disipación:*
$$P = V_{CE(sat)}I_C = 0.2\times0.060 = \mathbf{12\ mW} \quad\text{(despreciable)}$$

*Paso 6 — Protecciones:*
- **1N4007 en antiparalelo con la bobina** (cátodo al +24 V). ⚠️ Sin él, el pico
  inductivo destruye el transistor.
- **10 kΩ de base a emisor**: garantiza el corte si el pin queda en alta
  impedancia (durante el arranque del micro).
- Capacitor de 100 nF entre +24 V y GND cerca del relevador.

---

## ✅ P3.4 (resuelto) — Seguidor emisor

**Enunciado.** $V_{CC}=15$ V, $R_1=R_2=56$ kΩ, $R_E=4.7$ kΩ, $\beta=150$,
$R_L=470\ \Omega$, $R_S=1$ kΩ. Halla el punto Q, $A_v$, $Z_i$ y $Z_o$.

**Solución.**

*DC:*
$$V_{TH}=7.5\ \text{V},\quad R_{TH}=28\ \text{k}\Omega$$
$$I_B = \frac{7.5-0.7}{28\,000+151(4700)} = \frac{6.8}{737\,700} = 9.22\ \mu\text{A}$$
$$I_E = 151(9.22\mu) = \mathbf{1.392\ mA} \qquad V_E = \mathbf{6.542\ V} \qquad V_{CE} = 15-6.542 = \mathbf{8.46\ V}\ ✔$$

*AC:*
$$r_e = \frac{26}{1.392} = \mathbf{18.68\ \Omega} \qquad R_E' = 4.7\text{k}\parallel470 = \mathbf{427.3\ \Omega}$$
$$A_v = \frac{427.3}{18.68+427.3} = \mathbf{0.958}$$
$$Z_b = 150(18.68+427.3) = 66.9\ \text{k}\Omega \;\Rightarrow\; Z_i = 28\text{k}\parallel66.9\text{k} = \mathbf{19.7\ k\Omega}$$
$$R_S' = 1\text{k}\parallel28\text{k} = 965.5\ \Omega \;\Rightarrow\; Z_o = 4.7\text{k}\parallel\left(18.68+\frac{965.5}{150}\right) = \mathbf{25.0\ \Omega}$$

> **Lectura del resultado:** ganancia de 0.958 (prácticamente 1), entrada de
> 19.7 kΩ y salida de 25 Ω. **Transformó una fuente de 1 kΩ en una de 25 Ω.**
> Ésa es su función: manejar la carga de 470 Ω sin que la fuente original
> pudiera hacerlo.

---

## 📝 Propuestos — Unidad 3a

**3.5** Polarización fija: $V_{CC}=20$ V, $R_B=560$ kΩ, $R_C=4.7$ kΩ. Halla el
punto Q para $\beta=80$ y para $\beta=240$. ¿Qué le pasa al amplificador?

**3.6** Divisor de voltaje: $V_{CC}=15$ V, $R_1=47$ kΩ, $R_2=6.8$ kΩ,
$R_C=2.7$ kΩ, $R_E=680\ \Omega$, $\beta=200$. Punto Q exacto y aproximado.

**3.7** Con el circuito de 3.6, $C_E$ y $R_L=8.2$ kΩ: halla $r_e$, $A_v$, $Z_i$,
$Z_o$ y la ganancia en dB.

**3.8** Al circuito de 3.7 se le quita $C_E$. ¿Cuál es la nueva $A_v$ y $Z_i$?
¿Por qué alguien haría eso?

**3.9** Diseña un driver de LED de potencia (3.4 V, 350 mA) desde 5 V con un pin
de 3.3 V, usando un BJT. ¿Qué transistor eliges y por qué?

**3.10** Un amplificador EC tiene $V_{CEQ}=7$ V, $I_{CQ}=3$ mA,
$R_C\parallel R_L=1.2$ kΩ. ¿Excursión máxima? ¿Por dónde se recorta primero?
¿Cómo lo mejorarías?

**3.11** $C_{bc}=5$ pF y $A_v=-150$. ¿Cuál es la capacitancia de Miller vista en
la entrada?

<details><summary><b>Respuestas 3.5–3.11</b></summary>

**3.5** $I_B = (20-0.7)/560\text{k} = 34.46\ \mu$A (fija, no depende de $\beta$).
- $\beta=80$: $I_C = 2.757$ mA, $V_{CE} = 20-12.96 = \mathbf{7.04\ V}$ ✔ activa.
- $\beta=240$: $I_C = 8.27$ mA, $V_{CE} = 20-38.9 = \mathbf{-18.9\ V}$ ⟹
  **imposible: está SATURADO** ($I_{C(sat)} = 19.8/4700 = 4.21$ mA).
- **El amplificador deja de funcionar por completo:** en saturación no hay
  ganancia. Esto ilustra por qué la polarización fija no sirve para amplificar.

**3.6** $V_{TH} = 15(6.8/53.8) = 1.896$ V; $R_{TH} = 5.941$ kΩ.
$I_B = (1.896-0.7)/(5941+201\times680) = 1.196/142\,621 = 8.386\ \mu$A.
$I_C = \mathbf{1.677\ mA}$; $I_E = \mathbf{1.686\ mA}$; $V_E = 1.146$ V;
$V_C = 15-4.528 = 10.47$ V; $V_{CE} = \mathbf{9.33\ V}$ ✔ activa.
*Aproximado:* $V_E = 1.196$ V, $I_E = 1.759$ mA (error +4.3 %).
*Regla:* $\beta R_E = 136$ kΩ ≥ $10R_2 = 68$ kΩ ✔

**3.7** $r_e = 26/1.686 = \mathbf{15.42\ \Omega}$;
$R_C' = 2.7\text{k}\parallel8.2\text{k} = 2.031$ kΩ;
$A_v = -2031/15.42 = \mathbf{-131.7}$ (**42.4 dB**);
$\beta r_e = 3.084$ kΩ; $Z_i = 5.941\text{k}\parallel3.084\text{k} = \mathbf{2.03\ k\Omega}$;
$Z_o \approx \mathbf{2.7\ k\Omega}$.

**3.8** $A_v = -2031/(15.42+680) = \mathbf{-2.92}$ (cae **45 veces**);
$Z_i = 5.941\text{k}\parallel200(695.4) = 5.941\text{k}\parallel139\text{k} = \mathbf{5.70\ k\Omega}$.
**Por qué:** la ganancia queda fijada por resistencias ($\approx R_C'/R_E$) y ya
no depende de $r_e$ ⟹ es estable ante temperatura y dispersión, hay menos
distorsión, mayor $Z_i$ y más ancho de banda.

**3.9** $I_C = 350$ mA. Con $\beta_{forzada}=10$: $I_B = 35$ mA — **demasiado
para un pin de micro**. Opciones: (a) **Darlington TIP120** ($\beta\ge1000$ ⟹
$I_B = 0.35$ mA), (b) **MOSFET logic level** (mejor: sin corriente de compuerta y
menos disipación), (c) dos BJT en cascada. $R_C = (5-3.4-0.2)/0.35 = 4\ \Omega$
(¡de potencia: $P = 0.35^2\times4 = 0.49$ W!). **Lo correcto en la práctica es
un driver de corriente constante**, no una resistencia, para que la corriente del
LED no dependa de $V_F$ ni de la temperatura.

**3.10** $I_{CQ}R_C' = 3\ \text{mA}\times1.2\ \text{k}\Omega = 3.6$ V;
$V_{o(max)} = \min(7,\ 3.6) = \mathbf{3.6\ V}$ pico. Se recorta primero por
**saturación** (el límite lo pone la corriente). **Mejora:** subir $I_{CQ}$ o
$R_C$ hasta que $I_{CQ}R_C' \approx V_{CEQ}$, que es la condición de excursión
simétrica máxima.

**3.11** $C_{Mi} = 5(1+150) = \mathbf{755\ pF}$ — 151 veces mayor.
</details>

---

# Unidad 3b — FET

## ✅ P4.1 (resuelto) — JFET con autopolarización

**Enunciado.** JFET con $I_{DSS}=6$ mA, $V_P=-3$ V. $V_{DD}=18$ V, $R_D=2.7$ kΩ,
$R_S=1$ kΩ, $R_G=1$ MΩ, $R_L=10$ kΩ. Halla el punto Q, verifica la región,
calcula $g_m$ y $A_v$ (con $R_S$ desacoplada).

**Solución.**

*Paso 1 — Ecuación de autopolarización:* $V_{GS} = -I_DR_S$. Sustituyendo en
Shockley:
$$I_D = 6\ \text{mA}\left(1-\frac{-1000I_D}{-3}\right)^2 = 0.006\,(1-333.3\,I_D)^2$$

*Paso 2 — Cuadrática:*
$$666.67\,I_D^2 - 5\,I_D + 0.006 = 0$$
$$I_D = \frac{5\pm\sqrt{25-16}}{1333.3} = \frac{5\pm3}{1333.3}$$

| Raíz | $I_D$ | $V_{GS}=-I_DR_S$ | ¿Válida? |
|---|---|---|---|
| 1 | 6.00 mA | −6.00 V | ✖ ($V_{GS} < V_P$: estaría en corte) |
| 2 | **1.50 mA** | **−1.50 V** | ✔ |

*Paso 3 — Punto Q:*
$$I_{DQ}=\mathbf{1.5\ mA} \qquad V_{GSQ}=\mathbf{-1.5\ V}$$
$$V_S = 1.5\ \text{V},\quad V_D = 18-1.5(2.7) = 13.95\ \text{V},\quad \mathbf{V_{DS} = 12.45\ V}$$

*Paso 4 — Verificación de región:*
$$V_{DS} \ge |V_P|-|V_{GS}| = 3-1.5 = 1.5\ \text{V} \quad\Rightarrow\quad 12.45 > 1.5\ ✔\ \textbf{saturación (amplifica)}$$

*Paso 5 — Transconductancia:*
$$g_{m0} = \frac{2(6\ \text{mA})}{3} = \mathbf{4\ mS} \qquad
g_m = 4\left(1-\frac{-1.5}{-3}\right) = 4(0.5) = \mathbf{2\ mS}$$

*Paso 6 — Ganancia:*
$$R_D' = 2.7\text{k}\parallel10\text{k} = 2.126\ \text{k}\Omega$$
$$A_v = -g_mR_D' = -(2\times10^{-3})(2126) = \mathbf{-4.25}$$
$$Z_i = R_G = \mathbf{1\ M\Omega} \qquad Z_o \approx R_D = \mathbf{2.7\ k\Omega}$$

> **Compara:** el BJT de P3.2 daba $A_v=-132$ con $Z_i=2$ kΩ; este JFET da
> $A_v=-4.25$ con $Z_i=1$ MΩ. **Ése es exactamente el intercambio entre BJT y
> FET.**

---

## ✅ P4.2 (resuelto) — MOSFET-E con divisor de voltaje

**Enunciado.** MOSFET-E con $V_{th}=2.5$ V y $k=8$ mA/V². $V_{DD}=24$ V,
$R_1=2.2$ MΩ, $R_2=1$ MΩ, $R_D=1.5$ kΩ, $R_S=470\ \Omega$, $R_L=10$ kΩ.
Halla el punto Q, verifica la región y calcula $A_v$.

**Solución.**

*Paso 1 — Voltaje de compuerta:*
$$V_G = 24\frac{1}{3.2} = \mathbf{7.5\ V}$$

*Paso 2 — Ecuación:* $V_{GS}=V_G-I_DR_S$, y $I_D = k(V_{GS}-V_{th})^2$:
$$I_D = 0.008\,(7.5-470I_D-2.5)^2 = 0.008\,(5-470I_D)^2$$
$$1767.2\,I_D^2 - 38.6\,I_D + 0.2 = 0$$

| Raíz | $I_D$ | $V_{GS}$ | ¿Válida? |
|---|---|---|---|
| 1 | 13.39 mA | 1.21 V | ✖ ($V_{GS}<V_{th}$: contradice que conduzca) |
| 2 | **8.451 mA** | **3.528 V** | ✔ |

*Paso 3 — Punto Q:*
$$V_S = 8.451\ \text{mA}\times470 = 3.972\ \text{V}$$
$$V_D = 24-8.451(1.5) = 11.32\ \text{V} \qquad \mathbf{V_{DS} = 7.35\ V}$$

*Paso 4 — Verificación:* $V_{GS}-V_{th} = 1.028$ V, y $V_{DS}=7.35 > 1.028$ ✔
**saturación.**

*Paso 5 — Transconductancia y ganancia:*
$$g_m = 2k(V_{GS}-V_{th}) = 2(0.008)(1.028) = \mathbf{16.45\ mS}$$
$$R_D' = 1.5\text{k}\parallel10\text{k} = 1.304\ \text{k}\Omega$$
$$A_v = -(16.45\times10^{-3})(1304) = \mathbf{-21.5}$$
$$Z_i = R_1\parallel R_2 = 2.2\text{M}\parallel1\text{M} = \mathbf{688\ k\Omega}$$

---

## 📝 Propuestos — Unidad 3b

**4.3** JFET: $I_{DSS}=10$ mA, $V_P=-4$ V. Calcula $I_D$ para $V_{GS}=-1$, −2 y
−3 V. Grafica los tres puntos.

**4.4** Autopolarización con $I_{DSS}=8$ mA, $V_P=-4$ V, $R_S=560\ \Omega$.
Halla el punto Q.

**4.5** ¿Cuánto vale $g_m$ en el problema 4.4?

**4.6** Un IRLZ44N ($R_{DS(on)}=22$ mΩ a $V_{GS}=5$ V) conmuta un motor de 8 A.
Calcula $P_{cond}$ y decide si necesita disipador ($\theta_{JA}$ sin disipador
= 62 °C/W, $T_A=35$ °C, $T_{J(max)}=175$ °C).

**4.7** ¿Qué pasa si usas un IRF540N ($R_{DS(on)}=44$ mΩ **a 10 V**, pero ~0.5 Ω
a 5 V) en el mismo circuito de 4.6 con control de 5 V?

**4.8** ¿Por qué la ganancia de un amplificador de fuente común es tan baja
comparada con la de un emisor común?

<details><summary><b>Respuestas 4.3–4.8</b></summary>

**4.3** $V_{GS}=-1$: $I_D = 10(1-0.25)^2 = \mathbf{5.63}$ mA.
$V_{GS}=-2$: $10(0.5)^2 = \mathbf{2.50}$ mA.
$V_{GS}=-3$: $10(0.25)^2 = \mathbf{0.625}$ mA.

**4.4** $I_D = 0.008(1-140I_D)^2 \Rightarrow 156.8I_D^2 - 3.24I_D + 0.008 = 0$.
$I_D = \dfrac{3.24\pm\sqrt{10.498-5.018}}{313.6} = \dfrac{3.24\pm2.341}{313.6}$.
Raíces: 17.8 mA (✖) y **2.866 mA** ✔.
$V_{GS} = -2.866\text{m}(560) = \mathbf{-1.605\ V}$ ✔ (dentro de $[-4,0]$).

**4.5** $g_{m0} = 2(8)/4 = 4$ mS;
$g_m = 4(1-(-1.605)/(-4)) = 4(0.5988) = \mathbf{2.40\ mS}$.

**4.6** $P = 8^2\times0.022 = \mathbf{1.41\ W}$.
Sin disipador: $T_J = 35+1.41(62) = \mathbf{122\ °C}$ — está por debajo de los
175 °C, así que **técnicamente sobrevive**, pero con muy poco margen y muy
caliente al tacto. **Ponle disipador**: con uno de 15 °C/W, $T_J = 35+1.41(20) =
63\ °$C. Además, el arranque del motor multiplica la corriente por 5–8, así que
el pico real es mucho mayor.

**4.7** $P = 8^2\times0.5 = \mathbf{32\ W}$. **Se destruye en segundos.** Éste es
exactamente el error de usar un MOSFET no *logic level* con 5 V.

**4.8** Porque $A_v = -g_mR_D'$ y el $g_m$ de un FET es mucho menor que el de un
BJT a la misma corriente. Para un BJT, $g_m = I_C/26\ \text{mV}$: a 1.5 mA da
**58 mS**. Para el JFET de P4.1, a 1.5 mA da **2 mS**: 29 veces menos. La razón
física es que la curva del BJT es **exponencial** (pendiente proporcional a
$I_C$) y la del FET es **cuadrática** (pendiente proporcional a $\sqrt{I_D}$).
</details>

---

# Unidad 3c — Diferencial y optoacopladores

## ✅ P5.1 (resuelto) — Amplificador diferencial y CMRR

**Enunciado.** Par diferencial con $V_{CC}=+9$ V, $V_{EE}=-9$ V, $R_C=8.2$ kΩ,
$R_E=6.8$ kΩ. Halla $A_d$ (salida simple), $A_{cm}$ y CMRR en dB. Después,
sustituye $R_E$ por una fuente de corriente de $r_o=500$ kΩ que da la misma
corriente y recalcula el CMRR.

**Solución.**

*Paso 1 — Corriente de cola:*
$$I_{cola} = \frac{9-0.7}{6800} = \mathbf{1.221\ mA} \;\Rightarrow\; I_E \text{ por transistor} = \mathbf{0.610\ mA}$$

*Paso 2 —* $r_e = \dfrac{26\ \text{mV}}{0.610\ \text{mA}} = \mathbf{42.6\ \Omega}$

*Paso 3 — Ganancias:*
$$A_d = \frac{R_C}{2r_e} = \frac{8200}{85.2} = \mathbf{96.2}$$
$$A_{cm} = -\frac{R_C}{2R_E} = -\frac{8200}{13\,600} = \mathbf{-0.603}$$

*Paso 4 — CMRR:*
$$CMRR = \frac{96.2}{0.603} = 159.6 \;\Rightarrow\; 20\log_{10}(159.6) = \mathbf{44.1\ dB}$$

*Paso 5 — Con fuente de corriente ($R_E \to r_o = 500$ kΩ):*
$$A_{cm} = -\frac{8200}{10^6} = -0.0082 \;\Rightarrow\; CMRR = \frac{96.2}{0.0082} = 11\,732 \;\Rightarrow\; \mathbf{81.4\ dB}$$

> **Ganaste 37.3 dB** (un factor de 74) sin cambiar en nada la ganancia
> diferencial. Ésa es la razón de que todos los AO usen fuente de corriente en la
> cola.

---

## 📝 Propuestos — Unidad 3c

**5.2** Dos etapas con $A_1 = -25$ y $A_2 = -18$. Ganancia total en veces, en dB,
y fase de la salida.

**5.3** Par diferencial con $V_{EE}=-12$ V, $R_E=10$ kΩ, $R_C=15$ kΩ. Calcula
$A_d$, $A_{cm}$ y CMRR en dB.

**5.4** Un Darlington de dos transistores con $\beta_1=60$ y $\beta_2=80$.
¿$\beta_{total}$? Si $I_C=2$ A, ¿cuánta $I_B$ necesita?

**5.5** Un TIP120 con $V_{CE(sat)}=1.0$ V conmuta 3 A. ¿Cuánto disipa? Compáralo
con un MOSFET de $R_{DS(on)}=25$ mΩ.

**5.6** Optoacoplador PC817 con $CTR_{min}=50$ %. Necesitas 10 mA de salida.
¿Qué $I_F$? ¿Qué resistencia desde un pin de 3.3 V ($V_F=1.2$ V)?

**5.7** ¿Por qué un 6N137 es mejor que un 4N35 para aislar una línea RS-485 a
500 kbit/s?

<details><summary><b>Respuestas 5.2–5.7</b></summary>

**5.2** $A_{total} = (-25)(-18) = \mathbf{+450}$;
$20\log(450) = \mathbf{53.1\ dB}$; la salida está **en fase** con la entrada
(dos inversiones de 180° = 360°).

**5.3** $I_{cola} = 11.3/10\text{k} = 1.13$ mA ⟹ $I_E = 0.565$ mA;
$r_e = 46.0\ \Omega$.
$A_d = 15\,000/92.0 = \mathbf{163}$; $A_{cm} = -15\,000/20\,000 = \mathbf{-0.75}$;
$CMRR = 217.3 \Rightarrow \mathbf{46.7\ dB}$.

**5.4** $\beta_{total} = 60\times80 = \mathbf{4800}$.
$I_B = 2/4800 = \mathbf{417\ \mu A}$ — perfectamente manejable desde un micro.

**5.5** TIP120: $P = 1.0\times3 = \mathbf{3\ W}$ (necesita disipador).
MOSFET: $P = 3^2\times0.025 = \mathbf{0.225\ W}$. **13 veces menos.**

**5.6** $I_F = 10/0.50 = \mathbf{20\ mA}$ (y con margen por envejecimiento del
LED, considera 25 mA). $R = (3.3-1.2)/0.020 = 105\ \Omega \to \mathbf{100\ \Omega}$.
⚠️ Verifica que el pin del micro pueda dar 21 mA; si no, mete un transistor.

**5.7** Porque el 4N35 tiene un **fototransistor**, con tiempos de subida y
bajada de microsegundos: a 500 kbit/s el periodo de bit es de 2 µs y la señal se
deformaría por completo. El 6N137 tiene **fotodiodo + amplificador + Schmitt
trigger** internos, con tiempos de decenas de nanosegundos y salida digital
limpia (hasta 10 Mbit/s). Además, el 6N137 no depende del CTR, que se degrada con
el tiempo.
</details>

---

# Unidad 4 — Amplificadores operacionales

## ✅ P6.1 (resuelto) — Cascada de dos etapas y límites reales

**Enunciado.** Etapa 1: inversor con $R_1=10$ kΩ, $R_f=100$ kΩ. Etapa 2: no
inversor con $R_1=10$ kΩ, $R_f=47$ kΩ. Ambos con LM741 (GBW = 1 MHz,
SR = 0.5 V/µs). Halla la ganancia total, el ancho de banda y la frecuencia máxima
si la salida es de 6 V pico.

**Solución.**

*Paso 1 — Ganancias:*
$$A_1 = -\frac{100}{10} = -10 \qquad A_2 = 1+\frac{47}{10} = 5.7$$
$$A_{total} = (-10)(5.7) = \mathbf{-57} \qquad (35.1\ \text{dB, invierte})$$

*Paso 2 — Ancho de banda de cada etapa:*
$$BW_1 = \frac{1\ \text{MHz}}{10} = \mathbf{100\ kHz} \qquad BW_2 = \frac{1\ \text{MHz}}{5.7} = \mathbf{175\ kHz}$$
El ancho de banda del conjunto lo domina el más restrictivo: **≈100 kHz**
(en realidad algo menos, porque los dos polos se suman).

*Paso 3 — Límite por slew rate (6 V pico):*
$$f_{max} = \frac{0.5\times10^6}{2\pi(6)} = \mathbf{13.3\ kHz}$$

*Paso 4 — Conclusión:* **manda el slew rate**. Arriba de 13.3 kHz con 6 V de
salida, la senoidal se deforma en triangular aunque el GBW permitiera 100 kHz.

> **Comparación de diseño:** si hubieras hecho la ganancia de 57 en **una sola
> etapa**, el ancho de banda sería $1\ \text{MHz}/57 = 17.5$ kHz. Repartirla en
> dos etapas lo subió a ~100 kHz. **Repartir la ganancia amplía el ancho de
> banda.** (Aunque aquí el slew rate sigue mandando: para arreglarlo hay que
> cambiar a un TL081.)

---

## ✅ P6.2 (resuelto) — Puente de galgas + amplificador de instrumentación

**Enunciado.** Un puente de Wheatstone de un cuarto con excitación de 10 V lleva
una galga de $GF=2.1$ pegada a una viga. La deformación máxima esperada es
$500\ \mu\varepsilon$. Diseña la cadena para obtener 2.5 V a fondo de escala,
usando un AD620 ($G = 1+49.4\text{k}/R_G$).

**Solución.**

*Paso 1 — Señal del puente:*
$$\Delta V = \frac{V_{ex}\cdot GF\cdot\varepsilon}{4} = \frac{10\times2.1\times500\times10^{-6}}{4} = \mathbf{2.625\ mV}$$

*Paso 2 — Ganancia necesaria:*
$$G = \frac{2.5\ \text{V}}{2.625\ \text{mV}} = \mathbf{952}$$

*Paso 3 — Resistencia de ganancia del AD620:*
$$R_G = \frac{49.4\ \text{k}\Omega}{952-1} = \mathbf{51.9\ \Omega} \;\to\; 51\ \Omega\ \text{(o 49.9 Ω al 0.1 \%)}$$

*Paso 4 — Verificación crítica del CMRR.* La señal de 2.625 mV va montada sobre
un modo común de $V_{ex}/2 = 5$ V. Con el CMRR del AD620 a G = 952 (≈130 dB, es
decir $3.16\times10^6$), el error por modo común referido a la entrada es:
$$V_{error} = \frac{5\ \text{V}}{3.16\times10^6} = 1.6\ \mu\text{V}$$
Comparado con la señal de 2625 µV, es un **0.06 %**. ✔

> **Contraste:** con un restador simple de resistencias al 1 % (CMRR ≈ 46 dB, o
> sea 200), el error sería $5/200 = 25$ mV **referido a la entrada**, es decir
> **10 veces mayor que la señal**. El circuito no funcionaría.

*Paso 5 — Qué falta en la cadena real:*
- **Filtro pasa bajas** antialiasing antes del ADC.
- **Ajuste de offset** (el puente nunca está perfectamente balanceado en reposo).
- **Referencia estable** para $V_{ex}$ (si $V_{ex}$ deriva, la medida deriva).
- Diodos de sujeción a $V_{CC}$ y GND para proteger el ADC.

---

## ✅ P6.3 (resuelto) — Integrador con onda cuadrada

**Enunciado.** Integrador con $R=47$ kΩ, $C=0.1$ µF. Entrada: onda cuadrada de
±2 V a 1 kHz. Describe y dimensiona la salida. Añade la resistencia que hace
práctico al circuito.

**Solución.**

*Paso 1 — Constante:*
$$\frac{1}{RC} = \frac{1}{47\times10^3\times0.1\times10^{-6}} = \mathbf{212.8\ s^{-1}}$$

*Paso 2 — Pendiente de la rampa.* Durante el semiciclo positivo ($v_i=+2$ V):
$$\frac{dv_o}{dt} = -\frac{v_i}{RC} = -212.8\times2 = \mathbf{-425.5\ V/s}$$

*Paso 3 — Excursión en medio periodo* ($T/2 = 0.5$ ms):
$$\Delta v_o = 425.5\times0.5\times10^{-3} = \mathbf{0.213\ V}$$

*Paso 4 — Salida:* **onda triangular de 0.213 V pico a pico** (±0.106 V),
desfasada 180° respecto a la integral (por el signo negativo del inversor), a la
misma frecuencia de 1 kHz.

*Paso 5 — Resistencia de estabilización:*
$$R_f \ge 10R = 470\ \text{k}\Omega \;\to\; \text{usa } \mathbf{1\ M\Omega}$$
$$f_c = \frac{1}{2\pi(10^6)(0.1\times10^{-6})} = \mathbf{1.59\ Hz}$$
El circuito integra correctamente para $f \gg 1.59$ Hz — y 1 kHz lo cumple
holgadamente. ✔ **Sin esta resistencia, el offset del AO haría que la salida
derivara hasta saturar en pocos segundos.**

---

## ✅ P6.4 (resuelto) — Acondicionador completo de sensor

**Enunciado.** Un sensor entrega 0 a 50 mV. Diseña la cadena completa para
alimentar el ADC de 0–3.3 V de un microcontrolador que muestrea a 200 muestras
por segundo. Especifica cada bloque.

**Solución.**

**Bloque 1 — Amplificación.**
$$G = \frac{3.3\ \text{V}}{50\ \text{mV}} = \mathbf{66}$$
Si la señal es **diferencial** (sensor de puente): AD620 con
$R_G = 49.4\text{k}/65 = 760\ \Omega$.
Si es **unipolar referida a tierra**: no inversor con $1+R_f/R_1 = 66$ ⟹
$R_1 = 1$ kΩ, $R_f = 65$ kΩ (usa 65 kΩ = 47 k + 18 k, o un trimpot para calibrar).

**Elección del AO:** debe tener $V_{OS}$ bajo. Con un 741 ($V_{OS}=6$ mV máx),
el error de salida sería $6\ \text{mV}\times66 = 396$ mV ⟹ **12 % del fondo de
escala**. ❌ Con un **OP07** ($V_{OS}=25\ \mu$V): $25\mu\times66 = 1.65$ mV ⟹
**0.05 %**. ✔

**Bloque 2 — Filtro antialiasing.**
$$f_s = 200\ \text{Hz} \;\Rightarrow\; f_{Nyquist} = 100\ \text{Hz} \;\Rightarrow\; f_c \approx \frac{200}{5} = \mathbf{40\ Hz}$$
Sallen-Key pasa bajas de 2º orden: con $R=10$ kΩ,
$C = \dfrac{1}{2\pi(10^4)(40)} = 398\ \text{nF} \to \mathbf{390\ nF}$
($f_c$ real = 40.8 Hz ✔).

**Bloque 3 — Ajuste de nivel** (si el sensor puede dar valores negativos):
sumador que añada un offset de +1.65 V, para centrar el rango en la mitad de la
escala del ADC.

**Bloque 4 — Protección de entrada del ADC:**
dos diodos **BAT54S** (Schottky) de la señal a 3.3 V y a GND, más una resistencia
de 1 kΩ en serie que limite la corriente de sujeción.

**Bloque 5 — Alimentación:** el AO necesita ±5 V o ±12 V (o bien un AO
*rail-to-rail* alimentado con los mismos 3.3 V del micro). **Aquí es donde se
usa la fuente dual de la Unidad 2.**

**Diagrama:**
```
 sensor ──► [AD620 o OP07] ──► [Sallen-Key 40 Hz] ──► [sumador offset] ──► [1kΩ + BAT54S] ──► ADC
   50 mV        G = 66            antialiasing          si hace falta        protección      3.3 V
```

---

## 📝 Propuestos — Unidad 4

**6.5** Inversor con $R_1=2.2$ kΩ, $R_f=33$ kΩ. Ganancia, $Z_{in}$, $R_{comp}$ y
salida para $v_i=-0.2$ V.

**6.6** Diseña un no inversor de ganancia 15 usando resistencias de la serie E12.

**6.7** Sumador: $R_f=68$ kΩ, entradas de 1 V por $R_1=68$ kΩ, 2 V por
$R_2=34$ kΩ y −3 V por $R_3=17$ kΩ. ¿$v_o$?

**6.8** Restador con las cuatro resistencias de 22 kΩ. Entradas $v_1=3.2$ V,
$v_2=3.5$ V. ¿$v_o$? ¿Y si $v_1=v_2=10$ V?

**6.9** Schmitt trigger no inversor con $R_1=10$ kΩ, $R_2=100$ kΩ,
$V_{sat}=\pm12$ V. Umbrales e histéresis.

**6.10** Un TL081 (SR = 13 V/µs, GBW = 3 MHz) en un no inversor de ganancia 20
con salida de 10 V pico. ¿Cuál es la frecuencia máxima útil y por qué causa?

**6.11** Derivador con $R=10$ kΩ, $C=10$ nF. Entrada: triangular de ±1 V a
500 Hz. ¿Cómo es la salida y de qué amplitud?

**6.12** Diseña un convertidor I→V para un fotodiodo que entrega 0–200 nA y debes
obtener 0–2 V. ¿Qué $R_f$ y qué AO?

**6.13** 555 astable: quieres 1 kHz con 60 % de ciclo de trabajo. Con $C=10$ nF,
halla $R_A$ y $R_B$.

**6.14** ¿Por qué el offset de un AO es más grave en un integrador que en un
amplificador inversor común?

<details><summary><b>Respuestas 6.5–6.14</b></summary>

**6.5** $A_v = -33/2.2 = \mathbf{-15}$; $Z_{in} = \mathbf{2.2\ k\Omega}$;
$R_{comp} = 2.2\text{k}\parallel33\text{k} = \mathbf{2.06\ k\Omega}$ → 2.2 kΩ;
$v_o = -15(-0.2) = \mathbf{+3\ V}$.

**6.6** $1+R_f/R_1 = 15 \Rightarrow R_f = 14R_1$. Con $R_1 = 1$ kΩ:
$R_f = 14$ kΩ (no es E12). Opciones: $R_1 = 2.2$ kΩ y
$R_f = 30.8$ kΩ ≈ **33 kΩ** ⟹ $A_v = 16.0$; o **$R_1=1$ kΩ + $R_f = 12$ kΩ**
($A_v=13$) más un trimpot en serie; o **$R_1 = 3.3$ kΩ, $R_f = 47$ kΩ**
⟹ $A_v = 15.24$ (**el mejor con E12**, error 1.6 %).

**6.7** $v_o = -68\left(\frac{1}{68}+\frac{2}{34}+\frac{-3}{17}\right) =
-68(0.01471+0.05882-0.17647) = -68(-0.10294) = \mathbf{+7\ V}$.

**6.8** $v_o = \frac{22}{22}(3.5-3.2) = \mathbf{0.3\ V}$.
Con $v_1=v_2=10$ V: $v_o = \mathbf{0\ V}$ **idealmente** — pero si las
resistencias tienen ±1 %, el CMRR real es ~46 dB y aparecerían unos **50 mV** de
error. Ése es el argumento a favor del amplificador de instrumentación.

**6.9** $V_{UTP} = +12(10/100) = \mathbf{+1.2\ V}$; $V_{LTP} = \mathbf{-1.2\ V}$;
$V_H = \mathbf{2.4\ V}$.

**6.10** Por GBW: $BW = 3\ \text{MHz}/20 = \mathbf{150\ kHz}$.
Por slew rate: $f_{max} = 13\times10^6/(2\pi\times10) = \mathbf{207\ kHz}$.
**Manda el GBW** (150 kHz < 207 kHz). Nota que con un 741 mandaría el slew rate
(7.96 kHz): el TL081 mueve el cuello de botella.

**6.11** $RC = 10^4\times10^{-8} = 100\ \mu$s. Una triangular de ±1 V a 500 Hz
sube 2 V en medio periodo (1 ms), es decir a **2000 V/s**.
$v_o = -RC\frac{dv_i}{dt} = -100\ \mu\text{s}\times2000 = \mathbf{\mp0.2\ V}$.
**Salida: onda cuadrada de 0.4 V pico a pico** (±0.2 V) a 500 Hz.
⚠️ En la práctica se vería muy ruidosa: hay que añadir $R_1$ en serie con $C$.

**6.12** $R_f = 2\ \text{V}/200\ \text{nA} = \mathbf{10\ M\Omega}$.
**AO con entrada JFET o CMOS** obligatorio: con un 741 ($I_B = 80$ nA) el error
sería del **40 %** de la señal. Usa un **TL081** (30 pA ⟹ 0.015 %) o mejor un
**OPA129/LMC6482**. Añade un capacitor de ~0.5–1 pF en paralelo con $R_f$ para
evitar oscilación, y usa **guarda** (anillo de tierra) alrededor de la pista de
entrada en el PCB, porque a 10 MΩ las fugas superficiales importan.

**6.13** $f = 1$ kHz ⟹ $T = 1$ ms. $D = 0.6$ ⟹ $t_{alto} = 0.6$ ms,
$t_{bajo}=0.4$ ms.
$t_{bajo} = 0.693R_BC \Rightarrow R_B = \dfrac{0.4\times10^{-3}}{0.693\times10^{-8}} = \mathbf{57.7\ k\Omega}$ → 56 kΩ.
$t_{alto} = 0.693(R_A+R_B)C \Rightarrow R_A+R_B = \dfrac{0.6\times10^{-3}}{0.693\times10^{-8}} = 86.6$ kΩ
⟹ $R_A = \mathbf{28.9\ k\Omega}$ → 27 kΩ o 30 kΩ.

**6.14** Porque el integrador tiene **ganancia infinita en DC** (el capacitor es
un circuito abierto a 0 Hz). El offset, que es un voltaje DC constante, se
**integra sin límite** y la salida crece linealmente hasta saturar, aunque la
entrada sea cero. En un inversor común el offset sólo produce un error DC
**constante** de $V_{OS}(1+R_f/R_1)$, que es molesto pero acotado y se puede
calibrar.
</details>

---

# Examen de práctica integrador

> **90 minutos, sin apuntes salvo el [formulario](08-formulario.md).**

**1 (15 pts).** Diseña una fuente lineal de +15 V / 600 mA a partir de un
transformador de 18 V RMS con rectificador de puente y un 7815 (dropout 2 V).
Especifica $C$, verifica el margen de dropout, calcula el factor de rizo y el
disipador necesario ($T_A=40$ °C).

**2 (20 pts).** $V_{CC}=20$ V, $R_1=100$ kΩ, $R_2=18$ kΩ, $R_C=4.7$ kΩ,
$R_E=1$ kΩ, $\beta=150$, $C_E$ presente, $R_L=15$ kΩ.
(a) Punto Q exacto. (b) Verifica la regla del método aproximado.
(c) $r_e$, $A_v$, $Z_i$, $Z_o$. (d) Excursión máxima de salida.

**3 (15 pts).** JFET con $I_{DSS}=9$ mA, $V_P=-3.5$ V, autopolarización con
$R_S=680\ \Omega$, $R_D=3.3$ kΩ, $V_{DD}=20$ V, $R_L$ = ∞.
(a) Punto Q. (b) Verifica la región. (c) $g_m$ y $A_v$.

**4 (15 pts).** Diseña un driver con MOSFET para un motor de 12 V / 2.5 A
controlado por PWM desde un pin de 3.3 V. Especifica el MOSFET, todas las
resistencias, la protección, y calcula la disipación y si necesita disipador.

**5 (20 pts).** Un sensor de puente entrega ±8 mV sobre un modo común de 2.5 V.
Diseña la cadena para obtener 0–3.3 V en el ADC de un micro que muestrea a
1 kHz. Justifica la elección de cada componente y calcula todos los valores.

**6 (15 pts).** Un LM741 en un no inversor de ganancia 80 debe amplificar una
señal de 20 kHz con salida de 5 V pico.
(a) ¿Funciona? Justifica con números. (b) Si no, propón **dos** soluciones
distintas y demuestra que cada una resuelve el problema.

<details><summary><b>Guía de respuestas del examen</b></summary>

**1.** $V_m = 18\sqrt2-1.4 = 24.06$ V. Dropout: $V_{min}\ge17$ V ⟹
$V_{r(pp),max} = 7.06$ V. Con objetivo de 2 V:
$C = 0.6/(120\times2) = 2500\ \mu$F → **3300 µF/35 V**.
Real: $V_{r(pp)} = 0.6/(120\times3300\mu) = 1.515$ V; $V_{min}=22.5$ V ✔;
$V_{DC}=23.3$ V. $r = (1.515/(2\sqrt3))/23.3 = \mathbf{1.88\ \%}$.
$P_D = (23.3-15)(0.6) = \mathbf{4.98\ W}$ ⟹ $\theta_{total}\le(125-40)/4.98 =
17.1$ °C/W ⟹ $\theta_{SA}\le\mathbf{11.1\ °C/W}$: **disipador mediano-grande**.
*(Comentario esperado: 5 W de calor para entregar 9 W útiles es una eficiencia
del 64 % — el argumento a favor de una fuente conmutada.)*

**2.** (a) $V_{TH}=20(18/118)=3.051$ V; $R_{TH}=15.25$ kΩ.
$I_B = (3.051-0.7)/(15\,254+151\,000) = 2.351/166\,254 = 14.14\ \mu$A;
$I_C = \mathbf{2.121\ mA}$; $I_E = \mathbf{2.135\ mA}$; $V_E = 2.135$ V;
$V_C = 20-9.969 = 10.03$ V; $\mathbf{V_{CE}=7.90\ V}$ ✔ activa.
(b) $\beta R_E = 150$ kΩ ≥ $10R_2 = 180$ kΩ ⟹ **NO se cumple**; el aproximado
daría $I_E = 2.351$ mA (error +10.1 %), consistente con la advertencia.
(c) $r_e = 26/2.135 = \mathbf{12.18\ \Omega}$;
$R_C' = 4.7\text{k}\parallel15\text{k} = 3.579$ kΩ;
$A_v = -3579/12.18 = \mathbf{-294}$ (49.4 dB);
$\beta r_e = 1.827$ kΩ; $Z_i = 15.25\text{k}\parallel1.827\text{k} = \mathbf{1.63\ k\Omega}$;
$Z_o \approx \mathbf{4.7\ k\Omega}$.
(d) $I_{CQ}R_C' = 2.121\text{m}(3579) = 7.59$ V;
$V_{o(max)} = \min(7.90,\ 7.59) = \mathbf{7.59\ V}$ pico. *(Punto Q casi
óptimo.)*

**3.** (a) $I_D = 0.009(1-194.29I_D)^2 \Rightarrow 339.8I_D^2-4.497I_D+0.009=0$;
$I_D = \dfrac{4.497\pm\sqrt{20.223-12.233}}{679.6} = \dfrac{4.497\pm2.827}{679.6}$.
Raíces: 10.78 mA (✖ > $I_{DSS}$) y **2.458 mA** ✔.
$V_{GS} = -2.458\text{m}(680) = \mathbf{-1.671\ V}$.
$V_S=1.671$ V; $V_D = 20-8.11 = 11.89$ V; $\mathbf{V_{DS}=10.22\ V}$.
(b) $|V_P|-|V_{GS}| = 1.829$ V < 10.22 ✔ **saturación**.
(c) $g_{m0} = 2(9)/3.5 = 5.14$ mS;
$g_m = 5.14(1-1.671/3.5) = 5.14(0.5226) = \mathbf{2.69\ mS}$;
$A_v = -2.69\text{m}(3300) = \mathbf{-8.87}$.

**4.** $I_D = 2.5$ A (¡y el arranque puede ser 5–8×, o sea hasta 20 A!).
**MOSFET:** IRLZ44N (*logic level*, $V_{DS}=55$ V ≥ 2×12 ✔, $I_D=47$ A ✔,
$R_{DS(on)}=22$ mΩ a $V_{GS}=4$ V). ⚠️ Con 3.3 V está al límite; verifica el
$R_{DS(on)}$ a 3.3 V en la curva, o usa un driver, o un MOSFET especificado a
2.5 V (AO3400, IRLML2502).
**Resistencias:** $R_g$ serie de 47 Ω; pull-down de 10 kΩ entre G y S.
**Protección:** diodo Schottky **MBR1045** en antiparalelo con el motor;
capacitor de 100 nF en las terminales del motor; capacitor de 470 µF en la
alimentación.
**Disipación:** $P = 2.5^2\times0.022 = \mathbf{0.14\ W}$ de conducción — nada.
Pero suma las pérdidas de conmutación: a 20 kHz de PWM con $t_{on}+t_{off}\approx
200$ ns: $P_{conm} = 0.5(12)(2.5)(200\text{n})(20\text{k}) = 0.06$ W.
**Total ≈ 0.2 W: no necesita disipador**, aunque conviene una pequeña aleta por
el arranque.

**5.** Ganancia: $3.3\ \text{V}/16\ \text{mV(pp)} = 206$; para ±8 mV a un rango
centrado, $G \approx 200$ con offset de +1.65 V.
**Etapa 1:** AD620 con $R_G = 49.4\text{k}/199 = \mathbf{248\ \Omega}$ → 249 Ω
(0.1 %). Se elige instrumentación por el modo común de 2.5 V y por $Z_{in}$ alta.
**Etapa 2:** sumador o el pin REF del AD620 conectado a 1.65 V (más elegante:
el AD620 tiene entrada REF justo para eso).
**Etapa 3:** filtro antialiasing Sallen-Key con $f_c \approx 1000/5 = 200$ Hz
($R=10$ kΩ, $C=79.6$ nF → 82 nF, $f_c$ = 194 Hz ✔).
**Etapa 4:** 1 kΩ en serie + diodos Schottky BAT54S a 3.3 V y GND.
**Alimentación:** ±5 V (fuente dual de la Unidad 2) o un AO rail-to-rail a 3.3 V.
**Referencia:** $V_{ex}$ del puente de una referencia estable (REF3033), porque
un error en $V_{ex}$ se traduce directamente en error de medida.

**6.** (a) **NO funciona.**
- Por GBW: $BW = 1\ \text{MHz}/80 = 12.5$ kHz **< 20 kHz** ❌
- Por slew rate: $f_{max} = 0.5\times10^6/(2\pi\times5) = 15.9$ kHz **< 20 kHz** ❌
**Falla por las dos razones.**
(b) **Solución 1 — cambiar de AO:** un TL081 (GBW = 3 MHz, SR = 13 V/µs):
$BW = 3\ \text{MHz}/80 = 37.5$ kHz ✔ y
$f_{max} = 13\times10^6/(2\pi\times5) = 414$ kHz ✔. Resuelto.
**Solución 2 — repartir la ganancia en dos etapas de $\sqrt{80}=8.94$ cada una**
(con 741): $BW$ por etapa $= 1\ \text{MHz}/8.94 = 112$ kHz ✔ — **pero el slew
rate de la etapa final sigue limitando a 15.9 kHz** ❌. Por lo tanto esta
solución **sola no basta**: hay que combinarla con reducir la amplitud de salida
a menos de 4 V pico ($f_{max} = 0.5\text{M}/(2\pi\times4) = 19.9$ kHz, aún justo)
o poner un TL081 sólo en la última etapa.
*(El punto del ejercicio es distinguir la limitación de pequeña señal (GBW) de la
de gran señal (slew rate): repartir la ganancia arregla la primera pero no la
segunda.)*
</details>

---

**Anterior:** [← 08 · Formulario](08-formulario.md) ·
**Siguiente:** [10 · Laboratorio, simulación y datasheets →](10-laboratorio-simulacion-datasheets.md)
