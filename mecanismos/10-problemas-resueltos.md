# 10 — Problemas resueltos tipo examen

> **Cómo usar este capítulo:** intenta cada problema **antes** de ver la solución.
> Las soluciones incluyen las verificaciones que deberías hacer tú, porque en un
> examen la verificación es lo que convierte "creo que está bien" en "sé que está
> bien".
>
> Todos los resultados numéricos están **verificados computacionalmente**.

---

## El mecanismo de trabajo de este capítulo

Para los problemas 3 a 8 usamos un **segundo** cuatro barras (distinto del ejemplo
maestro), para que practiques con números nuevos:

$$\boxed{a = 50,\quad b = 200,\quad c = 120,\quad d = 180\ \text{mm}}$$
$$\theta_2 = 45°, \qquad \omega_2 = 20\ \text{rad/s (CCW)}, \qquad \alpha_2 = 5\ \text{rad/s}^2$$

*(Nota: aquí $\alpha_2 \ne 0$ — el motor está acelerando. Es el caso general.)*

---

## Problema 1 — Movilidad

Un mecanismo tiene 7 eslabones. Las conexiones son: 8 juntas de pasador simples,
una junta donde concurren **3 eslabones**, y un contacto de **leva–seguidor de cuña**.
Calcula la movilidad e interpreta el resultado.

<details><summary><b>Solución</b></summary>

**Conteo de juntas:**
- 8 pasadores simples → 8 juntas de 1 GDL
- 1 junta múltiple de 3 eslabones → $(3-1) = 2$ juntas de 1 GDL
- **Total $J_1 = 8 + 2 = 10$**
- 1 contacto leva–cuña (rueda y desliza) → $J_2 = 1$

**Kutzbach:**
$$M = 3(L-1) - 2J_1 - J_2 = 3(7-1) - 2(10) - 1 = 18 - 20 - 1 = \boxed{-3}$$

**Interpretación:** $M = -3$ → **estructura hiperestática (sobre-restringida)**, con
3 restricciones redundantes. No se mueve, y además el ensamble genera esfuerzos
internos (precarga) si las piezas no están perfectamente maquinadas.

**En un examen agrega:** *"a menos que existan condiciones geométricas especiales
(eslabones paralelos e iguales) que hagan redundantes algunas restricciones, en cuyo
caso habría que verificar físicamente."*

> **Errores que este problema busca cazar:** (1) contar la junta múltiple como 1;
> (2) contar la leva–cuña como $J_1$; (3) olvidar que el bastidor cuenta en $L$.
</details>

---

## Problema 2 — Grashof e inversiones

Una cadena cinemática de cuatro barras tiene eslabones de **35, 80, 95 y 130 mm**.

**(a)** ¿Es Grashof?
**(b)** Enumera las cuatro inversiones y clasifica cada una.
**(c)** ¿Qué eslabón debe ser el bastidor para tener un doble balancín?

<details><summary><b>Solución</b></summary>

**(a)** $S = 35$, $L = 130$, $P = 80$, $Q = 95$

$$S + L = 35 + 130 = 165 \qquad P + Q = 80 + 95 = 175$$
$$165 < 175 \quad\Longrightarrow\quad \textbf{Grashof clase I}\ ✓$$

**(b)** El eslabón más corto es el de **35 mm**. Las inversiones dependen de dónde
quede:

| Bastidor | Posición de $S=35$ | Mecanismo |
|---|---|---|
| 35 | Es el bastidor | **Doble manivela** (drag link) |
| 80 | Adyacente | **Manivela–balancín** (el de 35 es la manivela) |
| 95 | **Opuesto** (acoplador) | **Doble balancín** |
| 130 | Adyacente | **Manivela–balancín** |

*(Con la cadena ordenada $35 - 80 - 95 - 130 - 35$: el eslabón de 35 está adyacente
al de 80 y al de 130, y es opuesto al de 95.)*

**(c)** Para **doble balancín**, el eslabón corto debe ser el **acoplador**, es decir,
el bastidor debe ser el eslabón **opuesto** a él: $\boxed{\text{el de 95 mm}}$

> **Detalle clave:** en un doble balancín de Grashof, ninguno de los eslabones unidos
> a tierra da vuelta completa, **pero el acoplador sí gira 360°**. No es lo mismo que
> un triple balancín (no-Grashof), donde nada gira completo.
</details>

---

## Problema 3 — Análisis de posición completo

Para el mecanismo de trabajo ($a=50$, $b=200$, $c=120$, $d=180$) en $\theta_2 = 45°$:

**(a)** Verifica Grashof y clasifica.
**(b)** Calcula $\theta_3$ y $\theta_4$ (rama abierta).
**(c)** Calcula el ángulo de transmisión.
**(d)** Encuentra las posiciones de agarrotamiento y el ángulo de oscilación del
balancín.

<details><summary><b>Solución</b></summary>

**(a) Grashof:** $S = 50$, $L = 200$, $P = 120$, $Q = 180$
$$S+L = 250 < P+Q = 300\ ✓ \quad\text{Clase I}$$
$S$ es el eslabón $a$, **adyacente al bastidor** → **manivela–balancín** ✓

**(b) Posición:**
$$A = (50\cos45°,\ 50\sin45°) = (35.355,\ 35.355)\ \text{mm}$$
$$A - O_4 = (35.355 - 180,\ 35.355) = (-144.645,\ 35.355)$$
$$f = \sqrt{144.645^2 + 35.355^2} = \sqrt{20922.2 + 1250.0} = \sqrt{22172.2} = 148.903\ \text{mm}$$
$$\gamma = \operatorname{atan2}(35.355,\ -144.645) = 166.265°$$

$$\cos\psi = \frac{f^2+c^2-b^2}{2fc} = \frac{22172.2 + 14400 - 40000}{2(148.903)(120)} = \frac{-3427.8}{35736.7} = -0.095919$$
$$\psi = 95.504°$$

$$\theta_4 = 166.265° - 95.504° = \boxed{70.760°}$$

$$B = (180 + 120\cos70.760°,\ 120\sin70.760°) = (180 + 39.543,\ 113.298) = (219.543,\ 113.298)$$
$$\theta_3 = \operatorname{atan2}(113.298 - 35.355,\ 219.543 - 35.355) = \operatorname{atan2}(77.943,\ 184.188) = \boxed{22.937°}$$

**Verificación:** $|B-A| = \sqrt{184.188^2 + 77.943^2} = \sqrt{33925.2 + 6075.1} = \sqrt{40000.3} = 200.00$ ✓

**Verificación del lazo (componente $x$):**
$$50\cos45° + 200\cos22.937° - 120\cos70.760° - 180 = 35.355 + 184.188 - 39.543 - 180 = 0.000\ ✓$$

**(c) Ángulo de transmisión:**
$$\cos\mu = \frac{b^2+c^2-f^2}{2bc} = \frac{40000 + 14400 - 22172.2}{2(200)(120)} = \frac{32227.8}{48000} = 0.671413$$
$$\mu = \boxed{47.82°}\ ✓\ \text{(dentro de }40°\text{–}140°)$$

*(Barriendo todo el ciclo: $\mu_{\min} = 38.62°$, $\mu_{\max} = 88.21°$. El mínimo
queda **apenas** por debajo de 40° → diseño aceptable pero mejorable.)*

**(d) Agarrotamientos:**

Extendido ($a+b = 250$):
$$\cos\theta_2 = \frac{250^2+180^2-120^2}{2(180)(250)} = \frac{62500+32400-14400}{90000} = \frac{80500}{90000} = 0.894444 \Rightarrow \theta_2 = \pm 26.563°$$

Plegado ($a-b = -150$):
$$\cos\theta_2 = \frac{(-150)^2+180^2-120^2}{2(180)(-150)} = \frac{22500+32400-14400}{-54000} = \frac{40500}{-54000} = -0.750 \Rightarrow \theta_2 = \pm 138.590°$$

**Oscilación del balancín** (barrido numérico de la rama abierta):
$$\theta_4 \in [68.689°,\ 124.229°] \quad\Longrightarrow\quad \boxed{\Delta\theta_4 = 55.54°}$$
</details>

---

## Problema 4 — Manivela-corredera con excentricidad

Un manivela–corredera tiene $a = 60$ mm, $b = 240$ mm y offset $e = 30$ mm. Gira a
$\omega_2 = 50$ rad/s constante. Para $\theta_2 = 120°$, calcula $\theta_3$, la
posición, velocidad y aceleración de la corredera. Calcula también la carrera total.

<details><summary><b>Solución</b></summary>

**Posición:**
$$\sin\theta_3 = \frac{e - a\sin\theta_2}{b} = \frac{30 - 60\sin120°}{240} = \frac{30 - 51.962}{240} = -0.091506$$
$$\theta_3 = \boxed{-5.250°}$$
$$d = 60\cos120° + 240\cos(-5.250°) = -30.000 + 238.993 = \boxed{208.993\ \text{mm}}$$

**Verificación** (componente $y$): $60\sin120° + 240\sin(-5.250°) = 51.962 - 21.962 = 30.000 = e$ ✓

**Velocidad:**
$$\omega_3 = -\frac{a\omega_2\cos\theta_2}{b\cos\theta_3} = -\frac{60(50)(-0.5)}{240(0.995805)} = \frac{1500}{238.993} = \boxed{+6.276\ \text{rad/s}}$$
$$\dot d = -a\omega_2\sin\theta_2 - b\omega_3\sin\theta_3 = -2598.08 - 240(6.276)(-0.091506)$$
$$= -2598.08 + 137.85 = \boxed{-2460.24\ \text{mm/s} = -2.46\ \text{m/s}}$$

**Aceleración** ($\alpha_2 = 0$):
$$\alpha_3 = \frac{a\omega_2^2\sin\theta_2 + b\omega_3^2\sin\theta_3}{b\cos\theta_3} = \frac{60(2500)(0.866025) + 240(39.392)(-0.091506)}{238.993}$$
$$= \frac{129903.8 - 865.2}{238.993} = \boxed{539.93\ \text{rad/s}^2}$$

$$\ddot d = -a\omega_2^2\cos\theta_2 - b\alpha_3\sin\theta_3 - b\omega_3^2\cos\theta_3$$
$$= -150000(-0.5) - 240(539.93)(-0.091506) - 240(39.392)(0.995805)$$
$$= 75000.0 + 11857.6 - 9414.5 = \boxed{77443\ \text{mm/s}^2 = 77.4\ \text{m/s}^2}$$

**Carrera:**
$$d_{\max} = \sqrt{(a+b)^2 - e^2} = \sqrt{300^2 - 30^2} = \sqrt{89100} = 298.496\ \text{mm}$$
$$d_{\min} = \sqrt{(b-a)^2 - e^2} = \sqrt{180^2 - 30^2} = \sqrt{31500} = 177.482\ \text{mm}$$
$$\text{Carrera} = 298.496 - 177.482 = \boxed{121.014\ \text{mm}}$$

> **Observa:** la carrera **no** es $2a = 120$ mm. El offset la alargó 1.01 mm (0.85%)
> y, más importante, **hizo asimétrico el movimiento** — de ahí el retorno rápido.
</details>

---

## Problema 5 — Velocidad por dos métodos

Para el mecanismo de trabajo en $\theta_2 = 45°$, $\omega_2 = 20$ rad/s:

**(a)** Calcula $\omega_3$ y $\omega_4$ analíticamente.
**(b)** Ubica $I_{24}$ y verifica $\omega_4$ por centros instantáneos.
**(c)** Calcula la ventaja mecánica.

<details><summary><b>Solución</b></summary>

Del [problema 3](#problema-3--análisis-de-posición-completo):
$\theta_3 = 22.937°$, $\theta_4 = 70.760°$.

**(a) Analítico:**
$$\theta_4 - \theta_2 = 25.760° \Rightarrow \sin = 0.434588$$
$$\theta_3 - \theta_4 = -47.824° \Rightarrow \sin = -0.740916$$
$$\theta_2 - \theta_3 = 22.063° \Rightarrow \sin = 0.375596$$

$$\omega_3 = \frac{50(20)}{200}\cdot\frac{0.434588}{-0.740916} = 5(-0.586448) = \boxed{-2.932\ \text{rad/s (CW)}}$$
$$\omega_4 = \frac{50(20)}{120}\cdot\frac{0.375596}{0.740916} = 8.3333(0.506934) = \boxed{+4.224\ \text{rad/s (CCW)}}$$

**Verificación (componente imaginaria del lazo derivado):**
$$50(20)\sin45° + 200(-2.932)\sin22.937° - 120(4.224)\sin70.760°$$
$$= 707.107 - 228.607 - 478.500 = 0.000\ ✓$$

**(b) Centros instantáneos:**

$I_{24}$ = intersección de la recta $AB$ con el eje $x$.
$A = (35.355,\ 35.355)$, $B - A = (184.188,\ 77.943)$.

$$35.355 + t(77.943) = 0 \Rightarrow t = -0.453599$$
$$x = 35.355 - 0.453599(184.188) = 35.355 - 83.548 = -48.194$$

$$I_{24} = (-48.194,\ 0)$$

$$\frac{\omega_4}{\omega_2} = \frac{\overline{I_{12}I_{24}}}{\overline{I_{14}I_{24}}} = \frac{48.194}{48.194 + 180} = \frac{48.194}{228.194} = 0.211196$$

$$\omega_4 = 0.211196(20) = \boxed{4.224\ \text{rad/s}}\ ✓$$

**Analítico:** $4.22392/20 = 0.211196$ — **idénticos a 6 cifras.** ✓

**Signo:** $I_{24}$ cae **fuera** del segmento $O_2O_4$ → mismo sentido de giro → ambos
CCW ✓

**(c) Ventaja mecánica:**
$$MA = \frac{\omega_2}{\omega_4} = \frac{20}{4.224} = \boxed{4.735}$$

El mecanismo multiplica el par por 4.73 en esta posición — bastante más que el ejemplo
maestro (2.19), porque aquí el balancín es más corto respecto a la manivela.
</details>

---

## Problema 6 — Aceleración con $\alpha_2 \ne 0$

Para el mecanismo de trabajo con $\omega_2 = 20$ rad/s y $\alpha_2 = 5$ rad/s²,
calcula $\alpha_3$, $\alpha_4$ y $\mathbf a_B$.

<details><summary><b>Solución</b></summary>

**Datos:** $\theta_3 = 22.937°$, $\theta_4 = 70.760°$, $\omega_3 = -2.93224$,
$\omega_4 = 4.22392$
$$\omega_3^2 = 8.5980, \qquad \omega_4^2 = 17.8415$$
$$s_3 = 0.389711,\ c_3 = 0.920937 \qquad s_4 = 0.944148,\ c_4 = 0.329522$$

**Matriz** (la misma que en velocidad):
$$[M] = \begin{bmatrix}-200(0.389711) & 120(0.944148)\\ 200(0.920937) & -120(0.329522)\end{bmatrix} = \begin{bmatrix}-77.942 & 113.298\\ 184.187 & -39.543\end{bmatrix}$$

$$\Delta = (-77.942)(-39.543) - (113.298)(184.187) = 3081.9 - 20867.9 = -17786.0$$

**Verificación:** $bc\sin(\theta_3-\theta_4) = 24000\sin(-47.824°) = 24000(-0.740916) = -17782.0$ ✓
*(diferencia por redondeo; con doble precisión: $-17785.96$)*

**Lado derecho:**
$$b_1 = \underbrace{50(5)(0.707107)}_{a\alpha_2\sin\theta_2} + \underbrace{50(400)(0.707107)}_{a\omega_2^2\cos\theta_2} + \underbrace{200(8.5980)(0.920937)}_{b\omega_3^2\cos\theta_3} - \underbrace{120(17.8415)(0.329522)}_{c\omega_4^2\cos\theta_4}$$
$$= 176.777 + 14142.14 + 1583.72 - 705.57 = 15197.06$$

$$b_2 = \underbrace{-50(5)(0.707107)}_{-a\alpha_2\cos\theta_2} + \underbrace{50(400)(0.707107)}_{a\omega_2^2\sin\theta_2} + \underbrace{200(8.5980)(0.389711)}_{b\omega_3^2\sin\theta_3} - \underbrace{120(17.8415)(0.944148)}_{c\omega_4^2\sin\theta_4}$$
$$= -176.777 + 14142.14 + 670.11 - 2021.37 = 12614.10$$

**Resolviendo:**
$$\alpha_3 = \frac{(15197.06)(-39.543) - (113.298)(12614.10)}{-17785.96} = \frac{-600937 - 1429159}{-17785.96} = \boxed{+114.14\ \text{rad/s}^2}$$

$$\alpha_4 = \frac{(-77.942)(12614.10) - (15197.06)(184.187)}{-17785.96} = \frac{-983164 - 2799108}{-17785.96} = \boxed{+212.66\ \text{rad/s}^2}$$

**Aceleración de $B$:**
$$\mathbf a_B = \underbrace{120(212.66)(-0.944148,\ 0.329522)}_{\text{tangencial}} \underbrace{-\ 120(17.8415)(0.329522,\ 0.944148)}_{\text{normal}}$$
$$= (-24093.6,\ 8408.9) + (-705.6,\ -2021.4) = \boxed{(-24799,\ 6388)\ \text{mm/s}^2}$$
$$|\mathbf a_B| = 25608\ \text{mm/s}^2 = 25.6\ \text{m/s}^2$$

**Aceleración de $A$** (con $\alpha_2 \ne 0$, hay componente tangencial):
$$\mathbf a_A = 50(5)(-0.707107,\ 0.707107) - 50(400)(0.707107,\ 0.707107)$$
$$= (-176.8,\ 176.8) + (-14142.1,\ -14142.1) = (-14318.9,\ -13965.4)\ \text{mm/s}^2$$
$$|\mathbf a_A| = 20002\ \text{mm/s}^2$$

**Residual de la ecuación original: $6\times10^{-12}$** ✓
</details>

---

## Problema 7 — Coriolis en un mecanismo de retorno rápido

Una manivela de $a = 60$ mm gira sobre $O_2$ (origen) a $\omega_2 = 15$ rad/s CCW
constante. Su pasador $A$ desliza dentro de una corredera montada sobre el eslabón 4,
que pivota en $O_4 = (0,\ -150)$ mm. Para $\theta_2 = 135°$, calcula $\omega_4$,
$v_{\text{rel}}$, la aceleración de Coriolis, $\alpha_4$ y $a_{\text{rel}}$.

<details><summary><b>Solución</b></summary>

**Paso 0 — Geometría:**
$$A = (60\cos135°,\ 60\sin135°) = (-42.426,\ 42.426)\ \text{mm}$$
$$\mathbf r = A - O_4 = (-42.426,\ 192.426), \qquad r = 197.048\ \text{mm}$$
$$\theta_4 = \operatorname{atan2}(192.426,\ -42.426) = 102.434°$$
$$\hat u = (-0.215310,\ 0.976546), \qquad \hat n = (-0.976546,\ -0.215310)$$

**Paso 1 — Etiquetar:** $A_2$ = punto de la manivela; $A_4$ = punto coincidente del
eslabón 4.

**Paso 2 — Velocidades:**
$$\mathbf v_{A_2} = 15(-42.426,\ -42.426)\ \dots$$

Cuidado: $\mathbf v_{A_2} = \omega_2\hat k\times\mathbf r_{A/O_2} = 15(-A_y,\ A_x) = 15(-42.426,\ -42.426)$
$$= (-636.396,\ -636.396)\ \text{mm/s}$$

$$v_{\text{rel}} = \mathbf v_{A_2}\cdot\hat u = (-636.396)(-0.215310) + (-636.396)(0.976546)$$
$$= 137.02 - 621.47 = \boxed{-484.45\ \text{mm/s}}$$

*(Negativo → el bloque se **acerca** a $O_4$.)*

$$\omega_4\,r = \mathbf v_{A_2}\cdot\hat n = (-636.396)(-0.976546) + (-636.396)(-0.215310) = 621.47 + 137.02 = 758.49$$
$$\omega_4 = \frac{758.49}{197.048} = \boxed{+3.849\ \text{rad/s (CCW)}}$$

**Paso 3 — Coriolis:**
$$\mathbf v_{\text{rel}} = -484.45\,\hat u = (104.30,\ -473.09)\ \text{mm/s}$$
$$\mathbf a^{cor} = 2(3.849)\hat k\times(104.30,\ -473.09) = 7.699(473.09,\ 104.30)$$
$$\boxed{\mathbf a^{cor} = (3642.1,\ 803.0)\ \text{mm/s}^2, \qquad |\mathbf a^{cor}| = 3729.5\ \text{mm/s}^2}$$

**Comprobación:** $2\omega_4 v_{\text{rel}} = 2(3.849)(484.45) = 3729.5$ ✓

**Paso 4 — Aceleración:**
$$\mathbf a_{A_2} = -60(225)(\cos135°,\ \sin135°) = (9545.9,\ -9545.9)\ \text{mm/s}^2$$

$$\mathbf L = \mathbf a_{A_2} + \omega_4^2\mathbf r - \mathbf a^{cor}$$
$$= (9545.9,\ -9545.9) + 14.817(-42.426,\ 192.426) - (3642.1,\ 803.0)$$
$$= (9545.9,\ -9545.9) + (-628.6,\ 2851.1) + (-3642.1,\ -803.0) = (5275.2,\ -7497.8)$$

**Paso 5 — Proyectar:**
$$a_{\text{rel}} = \mathbf L\cdot\hat u = (5275.2)(-0.215310) + (-7497.8)(0.976546) = -1135.8 - 7321.9 = \boxed{-8457.7\ \text{mm/s}^2}$$
$$\alpha_4 = \frac{\mathbf L\cdot\hat n}{r} = \frac{(5275.2)(-0.976546) + (-7497.8)(-0.215310)}{197.048} = \frac{-5151.5 + 1614.4}{197.048} = \boxed{-17.95\ \text{rad/s}^2}$$

**Residual: $2\times10^{-12}$** ✓

**Relación de tiempos:**
$$\alpha = 2\arcsin\!\left(\frac{a}{L}\right) = 2\arcsin(0.4) = 47.156° \qquad Q = \frac{227.156}{132.844} = 1.710$$

> **Observa:** este $Q$ es **idéntico** al del ejemplo del
> [capítulo 04](04-aceleracion.md#8-ejemplo-completo-con-coriolis), aunque los tamaños
> son distintos ($60/150$ vs $40/100$). Es porque **solo importa la relación
> $a/L = 0.4$**, no las dimensiones absolutas. Ese tipo de observación adimensional es
> lo que distingue a un buen diseñador.

> **Lo que este problema busca cazar:** Coriolis vale 3730 mm/s², **el 28% de
> $|\mathbf a_{A_2}| = 13500$ mm/s²**. Olvidarlo es un error de magnitud, no de
> detalle.
</details>

---

## Problema 8 — Análisis dinámico de fuerzas

El mecanismo de trabajo lleva barras uniformes de acero: $m_2 = 0.5$ kg,
$m_3 = 2.0$ kg, $m_4 = 1.2$ kg. Sobre el eslabón 4 actúa un par resistente
$T_4 = -50$ N·m. Con $\omega_2 = 20$ rad/s y $\alpha_2 = 5$ rad/s²:

**(a)** Calcula el par de entrada $T_{12}$.
**(b)** Calcula la fuerza en el pasador $O_2$.
**(c)** Calcula la fuerza de sacudimiento.
**(d)** Verifica por balance de potencia.

<details><summary><b>Solución</b></summary>

*(Trabajamos en **metros** para obtener newtons.)*

**Momentos de inercia** (barras uniformes, $I_G = \frac{1}{12}mL^2$):
$$I_2 = \tfrac{1}{12}(0.5)(0.05)^2 = 1.0417\times10^{-4} \quad
I_3 = \tfrac{1}{12}(2.0)(0.20)^2 = 6.6667\times10^{-3} \quad
I_4 = \tfrac{1}{12}(1.2)(0.12)^2 = 1.4400\times10^{-3}\ \text{kg·m}^2$$

**Centros de masa:**
$$G_2 = (0.017678,\ 0.017678) \quad G_3 = (0.127449,\ 0.074327) \quad G_4 = (0.199771,\ 0.056649)\ \text{m}$$

**Aceleraciones de los centros de masa:**
$$\mathbf a_{G_2} = (-7.159,\ -6.983)\ \text{m/s}^2, \qquad |{\cdot}| = 10.001$$
$$\mathbf a_{G_3} = (-19.559,\ -3.789)\ \text{m/s}^2, \qquad |{\cdot}| = 19.923$$
$$\mathbf a_{G_4} = (-12.399,\ 3.194)\ \text{m/s}^2, \qquad |{\cdot}| = 12.804$$

**Sistema 9×9** (ver [cap. 05 §3](05-fuerzas.md#3-análisis-dinámico-newton-euler)).
Resultados:

| | $x$ [N] | $y$ [N] | Magnitud [N] |
|---|---|---|---|
| $\mathbf F_{12}$ | $-576.70$ | $-245.66$ | **626.84** |
| $\mathbf F_{32}$ | $573.12$ | $242.17$ | 622.19 |
| $\mathbf F_{43}$ | $534.00$ | $234.59$ | 583.26 |
| $\mathbf F_{14}$ | $519.12$ | $238.43$ | 571.26 |

**(a)** $$T_{12} = \boxed{11.703\ \text{N·m}}$$

**(b)** $$|\mathbf F_{12}| = \boxed{626.84\ \text{N}}$$

Con esa fuerza dimensionarías el pasador $O_2$ (esfuerzo cortante y de aplastamiento
— ahí conectas con Mecánica de materiales).

**(c) Fuerza de sacudimiento:**
$$\mathbf F_s = -(\mathbf F_{12} + \mathbf F_{14}) = -(-576.70 + 519.12,\ -245.66 + 238.43)$$
$$= \boxed{(57.58,\ 7.24)\ \text{N}, \qquad |\mathbf F_s| = 58.03\ \text{N a } 7.16°}$$

**(d) Balance de potencia:**
$$T_{12}\omega_2 + T_4\omega_4 = 11.703(20) + (-50)(4.22392) = 234.06 - 211.20 = 22.863\ \text{W}$$
$$\sum\left(m_i\mathbf v_{G_i}\!\cdot\mathbf a_{G_i} + I_{G_i}\omega_i\alpha_i\right) = 22.863\ \text{W}$$
$$\text{Diferencia} = 3.6\times10^{-14}\ \text{W}\ ✓$$

**Comparación con el análisis estático:**
$$T_{12,\text{estático}} = -T_4\frac{\omega_4}{\omega_2} = 50\,\frac{4.22392}{20} = 10.560\ \text{N·m}$$

$$\frac{11.703 - 10.560}{10.560} = 10.8\%$$

> **Conclusión de ingeniería:** aquí la inercia agrega **casi 11%** al par requerido
> (contra 0.46% en el ejemplo maestro). La diferencia: eslabones **4 veces más
> pesados** y velocidad **2 veces mayor**. **Con estos números el análisis estático ya
> no es suficiente** para dimensionar el motor.
</details>

---

## Problema 9 — Diseño de leva

Diseña una leva de disco con seguidor de rodillo traslacional radial que:
- **Suba 30 mm en 120°** con movimiento **3-4-5**
- **Se detenga 60°**
- **Baje 30 mm en 120°** con movimiento **cicloidal**
- **Se detenga 60°**

Gira a $\omega = 15$ rad/s. Radio del rodillo $R_r = 12$ mm. Propón $R_b = 50$ mm y
verifica ángulo de presión y curvatura.

<details><summary><b>Solución</b></summary>

**Verificación de la ley fundamental:** ambos tramos son *dwell–rise–dwell*
(o *dwell–fall–dwell*), así que necesitan $a = 0$ en los extremos. Tanto 3-4-5 como
cicloidal cumplen ✓. *(Armónico o parabólico habrían sido incorrectos.)*

**Datos:** $h = 30$ mm, $\beta = 120° = 2.0944$ rad, $\omega = 15$ rad/s,
$R_p = 50 + 12 = 62$ mm.

**Cinemática del seguidor:**

| Tramo | Ley | $C_v$ | $v_{\max}$ [mm/s] | $C_a$ | $a_{\max}$ [m/s²] |
|---|---|---|---|---|---|
| Subida | 3-4-5 | 1.8750 | **402.86** | 5.7735 | **8.88** |
| Bajada | Cicloidal | 2.0000 | **429.72** | 6.2832 | **9.67** |

*(Con $\frac{h\omega}{\beta} = \frac{30(15)}{2.0944} = 214.86$ mm/s y
$\frac{h\omega^2}{\beta^2} = \frac{30(225)}{4.3865} = 1538.7$ mm/s².)*

**Verificación del ángulo de presión** (barriendo cada tramo con $R_b = 50$ mm):

| Tramo | $\phi_{\max}$ | ¿Dónde? | ¿Cumple $\le 30°$? |
|---|---|---|---|
| Subida (3-4-5) | $19.53°$ | $\theta = 54.5°$ | ✅ |
| Bajada (cicloidal) | $20.70°$ | $\theta = 64.8°$ | ✅ |

**Verificación de curvatura:**

| Tramo | $\rho_{\min}$ | $\rho_{\min}/R_r$ | ¿Cumple $\ge 2$–$3$? |
|---|---|---|---|
| Subida | $62.00$ mm | $5.17$ | ✅ |
| Bajada | $60.05$ mm | $5.00$ | ✅ |

**Conclusión:** el diseño con $R_b = 50$ mm **cumple ambos criterios con buen
margen**. El diámetro de la leva es $2(50) + 2(\text{elevación}) \approx 160$ mm en
su punto más ancho.

**Nota de diseño:** el ángulo de presión máximo (20.7°) queda muy por debajo del
límite de 30°. **Se podría reducir $R_b$** para hacer la leva más compacta. Iterando
hacia abajo, con $R_b \approx 30$ mm el $\phi_{\max}$ subiría a ~29° — al límite pero
todavía válido, y la leva sería **40% más pequeña**. Ese es el compromiso a discutir
con el cliente.

**¿Por qué 3-4-5 en la subida y cicloidal en la bajada?** En la subida el seguidor
trabaja **contra** la carga (fuerzas mayores) → conviene minimizar $a_{\max}$ →
**3-4-5**. En la bajada la carga ayuda y el riesgo es el **despegue del seguidor**
(*follower jump*) → conviene minimizar el jerk → **cicloidal**. Esa justificación
es exactamente lo que un examen de diseño busca.
</details>

---

## Problema 10 — Trenes de engranes

**(a)** Diseña un tren compuesto **revertido** con relación exacta **24:1**, mismo
módulo, mínimo 17 dientes por engrane.

**(b)** Un planetario tiene sol de 20 dientes, planetas de 40 y corona de 100. La
corona está fija y el **portador** es la entrada, girando a 500 rpm **CW**. Calcula la
velocidad del sol.

<details><summary><b>Solución</b></summary>

**(a)** Factorizamos $24 = 6\times 4$. Con $N_2+N_3 = N_4+N_5 = S$:
$$N_2 = \frac{S}{1+6} = \frac{S}{7}, \qquad N_4 = \frac{S}{1+4} = \frac{S}{5}$$

$S$ debe ser divisible entre 7 y 5 → múltiplo de 35. Y $N_2 = S/7 \ge 17 \Rightarrow S \ge 119$.

Con $S = 140$:
$$N_2 = 20, \quad N_3 = 120, \quad N_4 = 28, \quad N_5 = 112$$

**Verificación:**
- $e = \frac{20}{120}\cdot\frac{28}{112} = \frac{1}{6}\cdot\frac{1}{4} = \frac{1}{24}$ ✓
- $N_2+N_3 = 140 = N_4+N_5$ ✓ **coaxial**
- Todos $\ge 17$ ✓
- Signo: 2 mallas externas → $(-1)^2 = +$ → entrada y salida en el mismo sentido

$$\boxed{N_2=20,\quad N_3=120,\quad N_4=28,\quad N_5=112}$$

Con $m = 2$ mm: $C = \frac{2(140)}{2} = 140$ mm de distancia entre ejes.

**(b)** Verificación geométrica: $N_r = N_s + 2N_p = 20 + 80 = 100$ ✓

Tomando $F$ = sol, $L$ = corona, con el portador **fijo**:
$$e = \left(-\frac{N_s}{N_p}\right)\left(+\frac{N_p}{N_r}\right) = -\frac{20}{100} = -0.20$$

Willis, con $\omega_L = \omega_{\text{corona}} = 0$ y $\omega_A = -500$ rpm (CW):
$$\frac{0 - (-500)}{\omega_{\text{sol}} - (-500)} = -0.20$$
$$\frac{500}{\omega_{\text{sol}} + 500} = -0.20$$
$$500 = -0.20\,\omega_{\text{sol}} - 100 \quad\Rightarrow\quad -0.20\,\omega_{\text{sol}} = 600$$
$$\boxed{\omega_{\text{sol}} = -3000\ \text{rpm (CW)}}$$

**Verificación con la fórmula conocida (corona fija):**
$$\frac{\omega_A}{\omega_{\text{sol}}} = \frac{N_s}{N_s+N_r} = \frac{20}{120} = 0.16667$$
$$\omega_{\text{sol}} = \frac{-500}{0.16667} = -3000\ \text{rpm}\ ✓$$

**Interpretación:** entrando por el **portador** y saliendo por el **sol**, el
planetario es un **multiplicador 6:1** (el sol gira 6 veces más rápido). Si entraras
por el sol, sería un **reductor 6:1**.

> **Este es el punto de los planetarios:** la misma caja da reducción o multiplicación
> según por dónde entres, y otra relación distinta si fijas el sol en vez de la
> corona. **Tres relaciones con un solo conjunto de engranes.**
</details>

---

## Problema 11 — Síntesis de tres posiciones

Un cuerpo rígido lleva un segmento $CD$ de 50 mm. Debe pasar por:

| Pos | $C$ | Orientación |
|---|---|---|
| 1 | $(0,\ 0)$ | $0°$ |
| 2 | $(40,\ 40)$ | $15°$ |
| 3 | $(100,\ 10)$ | $20°$ |

Diseña el cuatro barras y evalúa si es utilizable.

<details><summary><b>Solución</b></summary>

**Paso 1 — Posiciones de $D = C + 50\,e^{j\theta}$:**

| Pos | $C$ | $D$ |
|---|---|---|
| 1 | $(0.0000,\ 0.0000)$ | $(50.0000,\ 0.0000)$ |
| 2 | $(40.0000,\ 40.0000)$ | $(88.2963,\ 52.9410)$ |
| 3 | $(100.0000,\ 10.0000)$ | $(146.9846,\ 27.1010)$ |

**Paso 2 — Circuncentro de $C_1C_2C_3$** (fórmula del [cap. 08 §4](08-sintesis.md#4-síntesis-de-tres-posiciones)):

$$\boxed{O_2 = (51.6667,\ -11.6667)}$$

**Verificación — los tres radios deben ser idénticos:**
$$|O_2C_1| = |O_2C_2| = |O_2C_3| = 52.9675\ \text{mm}\ \checkmark$$

*(Si no coinciden a varios decimales, hay error de cálculo. **Haz siempre esta
comprobación**: es lo único que distingue un circuncentro bien calculado de uno mal.)*

**Paso 3 — Circuncentro de $D_1D_2D_3$:**

$$\boxed{O_4 = (101.4017,\ 3.1390)}$$
$$|O_4D_1| = |O_4D_2| = |O_4D_3| = 51.4974\ \text{mm}\ \checkmark$$

**Paso 4 — Dimensiones:**

$$O_4 - O_2 = (49.7350,\ 14.8057) \quad\Rightarrow\quad d = \sqrt{49.7350^2 + 14.8057^2} = 51.8920\ \text{mm}$$

$$\boxed{a = 52.97,\qquad b = 50.00,\qquad c = 51.50,\qquad d = 51.89\ \text{mm}}$$

**Paso 5 — Evaluación:**

**Proporciones:** los cuatro eslabones caen entre 50 y 53 mm — relación
$\text{máx}/\text{mín} = 1.06$. **Extraordinariamente compacto y equilibrado.**
Compáralo con el ejemplo del [capítulo 08](08-sintesis.md#ejemplo-completo), donde
$c$ salió de 168 mm para un cuerpo de 40 mm.

**Grashof:** $S = 50.00$ (el **acoplador** $b$), $L = 52.97$ ($a$),
$P = 51.50$, $Q = 51.89$
$$S+L = 102.97 \qquad P+Q = 103.39$$
$$102.97 < 103.39 \quad\Longrightarrow\quad \textbf{Grashof clase I}\ ✓$$

**Pero: el eslabón más corto es el ACOPLADOR** → por la tabla de inversiones del
[capítulo 01 §5](01-fundamentos.md#5-la-ley-de-grashof), esto es un **doble
balancín**.

**Conclusión:**

✅ Mecanismo compacto, bien proporcionado, cumple exactamente las tres posiciones.

⚠️ Al ser **doble balancín**, **ninguno de los dos eslabones unidos a tierra da vuelta
completa** — no le puedes poner un motor de giro continuo en $O_2$ ni en $O_4$.
El **acoplador sí gira 360°**.

**Opciones de accionamiento:**
1. **Actuador lineal** (neumático o eléctrico) entre el bastidor y uno de los
   eslabones — la opción más simple.
2. **Servomotor con límites de recorrido**, que oscile el eslabón 2 dentro de su
   rango. Muy natural en Mecatrónica.
3. **Agregar una díada** que convierta rotación continua en la oscilación
   requerida → mecanismo de 6 barras.

> **El margen de Grashof es de solo 0.42 mm sobre ~103 mm (0.4%).** Está tan cerca de
> la frontera que las **tolerancias de fabricación podrían cruzarlo** a no-Grashof.
> En un diseño real ajustarías ligeramente las posiciones especificadas para ganar
> margen, o simplemente aceptarías que va a ser doble balancín de todas formas y
> diseñarías el accionamiento en consecuencia.
</details>

---

## Problema 12 — Problema integrador de diseño

Una máquina empacadora necesita un mecanismo que:
- Empuje una caja **200 mm** en línea recta
- Con **retorno rápido**, $Q = 1.5$
- Operando a **90 ciclos/min**
- Con una fuerza de empuje de **400 N** durante la carrera de trabajo

**(a)** Propón el tipo de mecanismo y justifica.
**(b)** Dimensiona el mecanismo de retorno rápido.
**(c)** Estima el par y la potencia del motor.
**(d)** Estima el efecto de la inercia.

<details><summary><b>Solución</b></summary>

**(a) Síntesis de tipo**

| Opción | Evaluación |
|---|---|
| Actuador neumático | ✗ No da retorno rápido controlado; se necesita aire comprimido |
| Leva + seguidor | ✓ Cualquier perfil, pero el contacto de par superior a 400 N y 90 cpm se desgasta |
| **Manivela–corredera con offset** | Sencillo y robusto, pero $Q\approx1.3$ máximo → **insuficiente** |
| **Whitworth / cepilladora (6 barras)** | ✓✓ Alcanza $Q>2$, solo pasadores, ideal para carga alta |

**Elección: mecanismo de retorno rápido tipo cepilladora (Whitworth)**, por tres
razones: alcanza el $Q$ requerido, usa **solo pares inferiores** (durable con carga
alta), y su carrera es directamente ajustable con la longitud de la manivela.

**(b) Dimensionamiento**

**Ángulo de desbalance:**
$$\alpha = 180°\frac{Q-1}{Q+1} = 180°\frac{0.5}{2.5} = \boxed{36.0°}$$

**Relación manivela/bastidor** ([cap. 08 §8](08-sintesis.md#8-mecanismos-de-retorno-rápido)):
$$\frac{a}{L} = \sin\frac{\alpha}{2} = \sin 18° = 0.30902$$

**Oscilación del eslabón 4:** $\Delta\theta_4 = \alpha = 36.0°$

**Longitud del eslabón oscilante** para una carrera de 200 mm. Si el extremo del
eslabón 4 (de longitud $\ell_4$) traza aproximadamente la carrera:
$$\text{Carrera} \approx 2\,\ell_4\sin\frac{\Delta\theta_4}{2} = 2\,\ell_4\sin18° = 0.61803\,\ell_4$$
$$\ell_4 = \frac{200}{0.61803} = \boxed{323.6\ \text{mm}}$$

Eligiendo $L = |O_2O_4| = 150$ mm:
$$a = 0.30902(150) = \boxed{46.35\ \text{mm}}$$

**Verificación de $Q$:** $\alpha = 2\arcsin(46.35/150) = 2\arcsin(0.30900) = 36.0°$ ✓
$$Q = \frac{180+36}{180-36} = \frac{216}{144} = 1.500\ ✓$$

**(c) Par y potencia**

$$\omega_2 = \frac{2\pi(90)}{60} = 9.4248\ \text{rad/s} \qquad T_{\text{ciclo}} = \frac{60}{90} = 0.667\ \text{s}$$

**Tiempo de trabajo:** $\dfrac{216}{360}(0.667) = 0.400$ s
**Tiempo de retorno:** $\dfrac{144}{360}(0.667) = 0.267$ s

**Velocidad media de la carrera de trabajo:**
$$v_{\text{med}} = \frac{200\ \text{mm}}{0.400\ \text{s}} = 500\ \text{mm/s} = 0.50\ \text{m/s}$$

**Potencia media de trabajo:**
$$P_{\text{med}} = F\,v_{\text{med}} = 400(0.50) = \boxed{200\ \text{W}}$$

**Par medio en la manivela** (durante la carrera de trabajo, ideal sin pérdidas):
$$T_{\text{med}} = \frac{P_{\text{med}}}{\omega_2} = \frac{200}{9.4248} = \boxed{21.2\ \text{N·m}}$$

**Par pico:** la velocidad instantánea no es uniforme; el pico suele ser
**1.5–2×** el medio → $T_{\text{pico}} \approx 32$–$42$ N·m.

**Selección del motor:** con eficiencia del mecanismo $\eta \approx 0.85$ y factor de
servicio 1.5:
$$P_{\text{motor}} \ge \frac{200}{0.85}(1.5) = 353\ \text{W} \approx \boxed{0.5\ \text{HP}}$$

**(d) Efecto de la inercia**

El eslabón 4 (323.6 mm, digamos 1.5 kg de acero) tiene:
$$I_{O_4} = \tfrac13 m\ell_4^2 = \tfrac13(1.5)(0.3236)^2 = 0.0524\ \text{kg·m}^2$$

Su $\omega_4$ máxima es aproximadamente
$\omega_{4,\max} \approx \dfrac{\Delta\theta_4}{\Delta t}\cdot\dfrac{\pi}{2}$ (pico
sobre el promedio) $= \dfrac{0.6283\ \text{rad}}{0.267\ \text{s}}(1.57) = 3.70$ rad/s
en el retorno, y su $\alpha_4$ pico del orden de $\omega_4^2 \approx 14$ rad/s²… en
realidad hay que calcularlo con el método del [capítulo 04](04-aceleracion.md).

**Estimación del par de inercia:** $T_{\text{inercia}} \sim I\alpha \approx 0.0524(50) \approx 2.6$ N·m,
que es ~12% del par de trabajo (21.2 N·m).

> **Conclusión:** a 90 cpm la inercia es **significativa pero no dominante** (~12%).
> El diseño estático más un margen del 20% es defendible. **Si la máquina subiera a
> 200 cpm**, la inercia escalaría por $(200/90)^2 = 4.9$ → ~60% del par de trabajo,
> y ahí **sí** habría que hacer el análisis dinámico completo del
> [capítulo 05](05-fuerzas.md) y considerar un volante.

**Resumen del diseño:**

| Parámetro | Valor |
|---|---|
| Tipo | Retorno rápido tipo cepilladora (6 barras) |
| $a$ (manivela) | 46.35 mm |
| $L$ ($O_2O_4$) | 150 mm |
| $\ell_4$ (oscilante) | 323.6 mm |
| $\alpha$ (desbalance) | 36.0° |
| $Q$ | 1.500 ✓ |
| Carrera | 200 mm ✓ |
| Velocidad | 90 cpm (9.42 rad/s) |
| Potencia del motor | 0.5 HP (373 W) |
| Par medio | 21.2 N·m |
</details>

---

## Autoevaluación

Marca lo que puedes hacer **sin ver la guía**:

- [ ] Calcular GDL contando bien juntas múltiples y de 2 GDL
- [ ] Clasificar por Grashof y decir qué inversión da qué mecanismo
- [ ] Resolver la posición de un cuatro barras con ley de cosenos
- [ ] Calcular el ángulo de transmisión y las posiciones de agarrotamiento
- [ ] Armar la matriz $[M]$ y resolver velocidad **y** aceleración con ella
- [ ] Ubicar $I_{24}$ y verificar $\omega_4$ por centros instantáneos
- [ ] Reconocer cuándo hay Coriolis y calcularlo con el signo correcto
- [ ] Plantear el sistema 9×9 de fuerzas y verificar por potencia
- [ ] Elegir la ley de movimiento correcta para un caso *dwell–rise–dwell*
- [ ] Verificar ángulo de presión y socavación de una leva
- [ ] Calcular un tren revertido y un planetario con Willis
- [ ] Sintetizar un cuatro barras para 3 posiciones y **evaluar si sirve**

Si algo te falta, el capítulo correspondiente está enlazado en el
[índice](README.md#índice).

---

**Anterior:** [09 — Formulario](09-formulario.md) · **Siguiente:** [11 — Errores frecuentes](11-errores-frecuentes.md)
