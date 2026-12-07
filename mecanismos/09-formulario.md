# 09 — Formulario

> **Para el examen.** Todo lo que necesitas en un solo lugar, sin explicaciones.
> Si algo no te suena, el capítulo correspondiente está enlazado.
>
> **Convención universal de esta guía:** ángulos desde $+x$, **CCW positivo**.
> Eslabón 1 = bastidor, 2 = entrada. Todos los ángulos **en radianes** dentro de
> las fórmulas.

---

## 1. Movilidad y estructura → [cap. 01](01-fundamentos.md)

**Criterio de Kutzbach (plano):**
$$M = 3(L-1) - 2J_1 - J_2$$

$L$ = eslabones (incluye bastidor) · $J_1$ = juntas de 1 GDL · $J_2$ = juntas de 2 GDL
Junta múltiple de $n$ eslabones $\Rightarrow$ cuenta como $(n-1)$ juntas.

**Espacial:**
$$M = 6(L-1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$$

**Número de centros instantáneos:**
$$C = \frac{n(n-1)}{2}$$

**Ley de Grashof** ($S$ = más corto, $L$ = más largo, $P,Q$ = los otros):

| Condición | Clase |
|---|---|
| $S + L < P + Q$ | I — Grashof (hay rotación completa) |
| $S + L > P + Q$ | II — No-Grashof (triple balancín) |
| $S + L = P + Q$ | III — Punto de cambio |

| $S$ es el… | Mecanismo |
|---|---|
| Bastidor | Doble manivela |
| Adyacente al bastidor | Manivela–balancín |
| Acoplador | Doble balancín |

**Cadenas con $M=1$ y solo revolutas:** $J = \dfrac{3L-4}{2}$ ($L$ debe ser par)
· 4 eslabones → 1 cadena · 6 → 2 (Watt, Stephenson) · 8 → 16

**Ángulo de transmisión:**
$$f = \sqrt{a^2+d^2-2ad\cos\theta_2} \qquad \cos\mu = \frac{b^2+c^2-f^2}{2bc}$$
Aceptable: $40° \le \mu \le 140°$. Ideal $90°$.

**Posiciones de agarrotamiento (toggle):**
$$\cos\theta_{2,\text{tog}} = \frac{(a\pm b)^2 + d^2 - c^2}{2\,d\,(a\pm b)}$$
⚠️ **No pongas valor absoluto** en $(a-b)$: déjala con su signo.

---

## 2. Posición → [cap. 02](02-posicion.md)

**Ecuación de lazo (cuatro barras)**, con $O_2$ en el origen y $O_4$ en $(d,0)$:
$$a\,e^{j\theta_2} + b\,e^{j\theta_3} - c\,e^{j\theta_4} - d = 0$$
$$\begin{cases} a\cos\theta_2 + b\cos\theta_3 - c\cos\theta_4 - d = 0\\ a\sin\theta_2 + b\sin\theta_3 - c\sin\theta_4 = 0\end{cases}$$

**Método de la ley de cosenos (recomendado):**
$$A = (a\cos\theta_2,\ a\sin\theta_2)$$
$$f = |A - O_4| \qquad \gamma = \operatorname{atan2}(A_y,\ A_x - d)$$
$$\cos\psi = \frac{f^2 + c^2 - b^2}{2fc} \qquad \theta_4 = \gamma \mp \psi \quad\begin{cases}-\ \text{abierta}\\+\ \text{cruzada}\end{cases}$$
$$B = (d + c\cos\theta_4,\ c\sin\theta_4) \qquad \theta_3 = \operatorname{atan2}(B_y - A_y,\ B_x - A_x)$$

**Verificación obligatoria:** $|B - A| = b$

**Freudenstein:**
$$K_1 = \frac{d}{a},\quad K_2 = \frac{d}{c},\quad K_3 = \frac{a^2-b^2+c^2+d^2}{2ac}$$
$$K_1\cos\theta_4 - K_2\cos\theta_2 + K_3 = \cos(\theta_2-\theta_4)$$

**Manivela–corredera** (offset $e$, posición de corredera $d$):
$$\sin\theta_3 = \frac{e - a\sin\theta_2}{b} \qquad d = a\cos\theta_2 + b\cos\theta_3$$
Carrera: $\ d_{\max}-d_{\min} = \sqrt{(a+b)^2-e^2} - \sqrt{(b-a)^2-e^2}$
(con $e=0$: carrera $= 2a$)

**Punto del acoplador:**
$$\mathbf R_P = \mathbf R_A + p\,e^{j(\theta_3+\delta_3)}$$

---

## 3. Velocidad → [cap. 03](03-velocidad.md)

**Cuerpo rígido:** $\ \mathbf v_B = \mathbf v_A + \boldsymbol\omega\times\mathbf r_{B/A}$
· $|\mathbf v_{B/A}| = \omega\,|AB|$, $\perp AB$

**Sistema matricial (cuatro barras):**
$$\underbrace{\begin{bmatrix} -b\sin\theta_3 & c\sin\theta_4\\ b\cos\theta_3 & -c\cos\theta_4\end{bmatrix}}_{[M]}
\begin{Bmatrix}\omega_3\\\omega_4\end{Bmatrix} = \begin{Bmatrix}a\omega_2\sin\theta_2\\ -a\omega_2\cos\theta_2\end{Bmatrix}$$

$$\Delta = \det[M] = bc\,\sin(\theta_3-\theta_4)$$

**Solución cerrada:**
$$\omega_3 = \frac{a\omega_2}{b}\cdot\frac{\sin(\theta_4-\theta_2)}{\sin(\theta_3-\theta_4)} \qquad
\omega_4 = \frac{a\omega_2}{c}\cdot\frac{\sin(\theta_2-\theta_3)}{\sin(\theta_4-\theta_3)}$$

**Velocidades lineales:**
$$\mathbf v_A = a\omega_2(-\sin\theta_2,\ \cos\theta_2) \qquad \mathbf v_B = c\omega_4(-\sin\theta_4,\ \cos\theta_4)$$

**Centros instantáneos:**

| Junta | $I_{ij}$ |
|---|---|
| Pasador | En el pasador |
| Prismática | En el infinito, $\perp$ al deslizamiento |
| Rodadura pura | En el punto de contacto |
| Rodadura+deslizamiento | Sobre la normal común |

**Kennedy:** tres cuerpos → tres CI **colineales**.
$$I_{24} = (\text{línea } O_2O_4)\cap(\text{línea } AB) \qquad I_{13} = (\text{línea } O_2A)\cap(\text{línea } O_4B)$$
$$\frac{\omega_4}{\omega_2} = \frac{\overline{I_{12}I_{24}}}{\overline{I_{14}I_{24}}}$$
$I_{24}$ **entre** $I_{12}$ e $I_{14}$ → sentidos opuestos; **fuera** → mismo sentido.

**Ventaja mecánica:**
$$MA = \frac{T_{\text{sal}}}{T_{\text{ent}}} = \frac{\omega_{\text{ent}}}{\omega_{\text{sal}}} = \frac{\overline{I_{14}I_{24}}}{\overline{I_{12}I_{24}}}$$

**Manivela–corredera:**
$$\omega_3 = -\frac{a\omega_2\cos\theta_2}{b\cos\theta_3} \qquad \dot d = -a\omega_2\sin\theta_2 - b\omega_3\sin\theta_3$$

**Deslizamiento entre eslabones:** $\ \mathbf v_{P_3} = \mathbf v_{P_2} + \mathbf v_{\text{rel}}$,
con $\mathbf v_{\text{rel}}$ **a lo largo** de la trayectoria de deslizamiento.

---

## 4. Aceleración → [cap. 04](04-aceleracion.md)

**Cuerpo rígido:**
$$\mathbf a_B = \mathbf a_A + \underbrace{\boldsymbol\alpha\times\mathbf r_{B/A}}_{a^t = \alpha r,\ \perp AB} \underbrace{-\ \omega^2\mathbf r_{B/A}}_{a^n = \omega^2 r,\ \text{de }B\text{ a }A}$$

**Sistema matricial — MISMA $[M]$ que velocidad:**
$$[M]\begin{Bmatrix}\alpha_3\\\alpha_4\end{Bmatrix} = \begin{Bmatrix}
a\alpha_2\sin\theta_2 + a\omega_2^2\cos\theta_2 + b\omega_3^2\cos\theta_3 - c\omega_4^2\cos\theta_4\\[4pt]
-a\alpha_2\cos\theta_2 + a\omega_2^2\sin\theta_2 + b\omega_3^2\sin\theta_3 - c\omega_4^2\sin\theta_4
\end{Bmatrix}$$

**Aceleraciones lineales:**
$$\mathbf a_A = a\alpha_2(-\sin\theta_2,\cos\theta_2) - a\omega_2^2(\cos\theta_2,\sin\theta_2)$$
$$\mathbf a_B = c\alpha_4(-\sin\theta_4,\cos\theta_4) - c\omega_4^2(\cos\theta_4,\sin\theta_4)$$

**Coriolis** — aparece **solo** si hay deslizamiento sobre un eslabón que rota:
$$\mathbf a_P = \mathbf a_{P'} + \mathbf a_{\text{rel}} + \underbrace{2\,\boldsymbol\omega\times\mathbf v_{\text{rel}}}_{|{\cdot}| = 2\omega v_{\text{rel}}}$$
Dirección: $\mathbf v_{\text{rel}}$ rotado 90° en el sentido de $\boldsymbol\omega$.
$\boldsymbol\omega$ = la del eslabón **sobre el que se desliza**.

**Truco de proyecciones** ($\hat u$ = a lo largo del eslabón, $\hat n = \hat u$ rotado 90° CCW):
$$\mathbf L = \mathbf a_P + \omega^2\mathbf r - \mathbf a^{cor} \quad\Rightarrow\quad a_{\text{rel}} = \mathbf L\cdot\hat u, \qquad \alpha = \frac{\mathbf L\cdot\hat n}{r}$$

**Manivela–corredera:**
$$\alpha_3 = \frac{a\omega_2^2\sin\theta_2 + b\omega_3^2\sin\theta_3 - a\alpha_2\cos\theta_2}{b\cos\theta_3}$$
$$\ddot d = -a\alpha_2\sin\theta_2 - a\omega_2^2\cos\theta_2 - b\alpha_3\sin\theta_3 - b\omega_3^2\cos\theta_3$$
Aproximación ($e=0$, $\alpha_2=0$): $\ \ddot d \approx -a\omega_2^2\left(\cos\theta_2 + \frac{a}{b}\cos 2\theta_2\right)$

---

## 5. Fuerzas y dinámica → [cap. 05](05-fuerzas.md)

**Newton–Euler** (por cada eslabón, momentos respecto a $G$):
$$\sum F_x = m\,a_{Gx} \qquad \sum F_y = m\,a_{Gy} \qquad \sum M_G = I_G\,\alpha$$

$\mathbf F_{ij}$ = fuerza de $i$ sobre $j$ · $\mathbf F_{ij} = -\mathbf F_{ji}$
· En 2D: $\ \mathbf r\times\mathbf F = r_xF_y - r_yF_x$

**Estático (atajo de potencia):**
$$T_{12}\omega_2 + T_{\text{carga}}\,\omega_4 = 0 \quad\Rightarrow\quad T_{12} = -T_{\text{carga}}\frac{\omega_4}{\omega_2}$$

**D'Alembert:** agrega $-m\mathbf a_G$ en $G$ y $-I_G\alpha$ → resuelve como estática.
⚠️ Sentido **opuesto** a $\mathbf a_G$.

**Verificación por potencia** (siempre hazla):
$$T_{12}\omega_2 + T_4\omega_4 = \sum_i\left(m_i\,\mathbf v_{G_i}\!\cdot\mathbf a_{G_i} + I_{G_i}\omega_i\alpha_i\right)$$

**Modelo dinámicamente equivalente:**
$$m_1 + m_2 = m, \qquad m_1l_1 = m_2l_2, \qquad m_1l_1^2 + m_2l_2^2 = I_G$$
$$l_2 = \frac{I_G}{m\,l_1}, \qquad m_1 = \frac{m\,l_2}{l_1+l_2}, \qquad m_2 = \frac{m\,l_1}{l_1+l_2}$$

**Fuerza de sacudimiento:** $\ \mathbf F_s = -\sum_i m_i\mathbf a_{G_i}$ · Escala como $\omega^2$

**Balanceo de rotores:**
- Estático (1 plano): $\sum m_i\mathbf r_i = 0$
- Dinámico (2 planos): $\sum m_i\mathbf r_i = 0$ **y** $\sum m_i\mathbf r_iz_i = 0$
- Desbalance: $F = m\,e\,\omega^2$

**Volante:**
$$C_s = \frac{\omega_{\max}-\omega_{\min}}{\omega_{\text{prom}}} \qquad I = \frac{E}{C_s\,\omega_{\text{prom}}^2}$$
Disco: $I = \frac12 mR^2$ · Anillo: $I = mR^2$

**Momentos de inercia:**

| Cuerpo | $I_G$ |
|---|---|
| Barra, centro | $\frac{1}{12}mL^2$ |
| Barra, extremo | $\frac13 mL^2$ |
| Disco | $\frac12 mR^2$ |
| Anillo | $mR^2$ |
| Rectángulo $b\times h$ | $\frac{1}{12}m(b^2+h^2)$ |

Ejes paralelos: $I_O = I_G + md^2$ · Radio de giro: $I = mk^2$

---

## 6. Levas → [cap. 06](06-levas.md)

**Relación $\theta$ ↔ $t$** (con $\omega$ constante):
$$v = s'\omega \qquad a = s''\omega^2 \qquad j = s'''\omega^3$$
donde $s' = ds/d\theta$ **en mm/rad**.

**Ley fundamental:** $s$, $v$ y $a$ **continuas en todo el ciclo**, incluidas las
fronteras entre tramos. Jerk finito.

**Leyes de movimiento** ($x = \theta/\beta$):

| Ley | $s(x)/h$ |
|---|---|
| Uniforme | $x$ |
| Parabólico | $2x^2$ (1ª mitad) ; $1-2(1-x)^2$ (2ª) |
| Armónico | $\frac12\left[1-\cos(\pi x)\right]$ |
| **Cicloidal** | $x - \dfrac{\sin(2\pi x)}{2\pi}$ |
| **3-4-5** | $10x^3 - 15x^4 + 6x^5$ |
| 4-5-6-7 | $35x^4 - 84x^5 + 70x^6 - 20x^7$ |

**Coeficientes** ($v_{\max}=C_v\frac{h\omega}{\beta}$, $a_{\max}=C_a\frac{h\omega^2}{\beta^2}$, $j_{\max}=C_j\frac{h\omega^3}{\beta^3}$):

| Ley | $C_v$ | $C_a$ | $C_j$ | ¿*dwell-rise-dwell*? |
|---|---|---|---|---|
| Parabólico | 2.0000 | **4.0000** | $\infty$ | ❌ |
| Armónico | **1.5708** | 4.9348 | $\infty$ | ❌ |
| **3-4-5** | 1.8750 | **5.7735** | 60.00 | ✅ |
| **Cicloidal** | 2.0000 | 6.2832 | **39.478** | ✅ |
| 4-5-6-7 | 2.1875 | 7.5132 | 52.50 | ✅ |

**Ángulo de presión** (seguidor de rodillo traslacional):
$$\tan\phi = \frac{s' - e}{s + \sqrt{R_p^2 - e^2}} \qquad\xrightarrow{e=0}\qquad \tan\phi = \frac{s'}{s + R_b + R_r}$$
Criterio: $\phi_{\max} \le 30°$ (traslacional), $\le 35$–$45°$ (oscilante).
$R_p = R_b + R_r$

**Radio de curvatura de la curva de paso:**
$$\rho = \frac{\left[(R_p+s)^2 + (s')^2\right]^{3/2}}{(R_p+s)^2 + 2(s')^2 - (R_p+s)s''} \qquad \rho_{\text{leva}} = \rho - R_r$$
Criterio: $\rho_{\min} \ge 2$–$3\,R_r$

**Seguidor de cara plana:**
$$\rho = R_b + s + s'' > 0 \quad \forall\theta \qquad \text{Ancho de cara} \ge 2|s'|_{\max}$$

---

## 7. Engranes → [cap. 07](07-engranes.md)

**Básicos:**
$$m = \frac{d}{N} \qquad P_d = \frac{N}{d} \qquad m\,[\text{mm}] = \frac{25.4}{P_d}$$
$$r_b = r\cos\phi \qquad p = \pi m \qquad p_b = \pi m\cos\phi$$
$$a = m,\quad b = 1.25m,\quad c = 0.25m,\quad h_t = 2.25m$$
$$d_o = m(N+2), \qquad d_r = m(N-2.5), \qquad C = \frac{m(N_2+N_3)}{2}$$

⚠️ **Solo engranan si tienen el mismo $m$ y el mismo $\phi$.**

**Relación de contacto:**
$$Z = \sqrt{r_{a2}^2-r_{b2}^2} + \sqrt{r_{a3}^2-r_{b3}^2} - C\sin\phi \qquad m_p = \frac{Z}{p_b}$$
Criterio: $m_p \ge 1.4$

**Interferencia** (mínimo de dientes, addendum $= 1m$):
$$N_{\min}(\text{cremallera}) = \frac{2}{\sin^2\phi} \qquad N_{\min}(m_G) = \frac{2\left(m_G+\sqrt{m_G^2+(1+2m_G)\sin^2\phi}\right)}{(1+2m_G)\sin^2\phi}$$

| $\phi$ | vs cremallera | vs igual ($m_G=1$) |
|---|---|---|
| 14.5° | 32 | 23 |
| **20°** | **18** | **13** |
| 25° | 12 | 9 |

**Helicoidales:**
$$m_n = m_t\cos\psi \qquad \tan\phi_n = \tan\phi_t\cos\psi \qquad F_a = F_t\tan\psi \qquad N_v = \frac{N}{\cos^3\psi}$$

**Tornillo sin fin:**
$$m_G = \frac{N_g}{N_w} \qquad L = p_x N_w \qquad \tan\lambda = \frac{L}{\pi d_w}$$
Autobloqueo si $\lambda < \sim5°$.
$$\eta = \frac{\cos\phi_n - f\tan\lambda}{\cos\phi_n + f\cot\lambda}$$

**Trenes ordinarios:**
$$e = \frac{\prod N_{\text{conductores}}}{\prod N_{\text{conducidos}}} \qquad \omega_{\text{sal}} = e\,\omega_{\text{ent}} \qquad \text{signo} = (-1)^{\#\text{mallas externas}}$$
Los engranes locos se cancelan (solo cambian el signo).
Las mallas **internas** no invierten.

**Tren revertido** (entrada y salida coaxiales, mismo módulo):
$$N_2 + N_3 = N_4 + N_5$$

**Planetarios ($M=2$):**
$$N_{\text{corona}} = N_{\text{sol}} + 2N_{\text{planeta}}$$
$$\boxed{\frac{\omega_L - \omega_A}{\omega_F - \omega_A} = e}$$
$e$ se calcula **como tren ordinario, con el portador fijo**. El portador **nunca**
entra en $e$.

Casos comunes (planetario simple):

| Fijo | Relación |
|---|---|
| Corona | $\dfrac{\omega_A}{\omega_{\text{sol}}} = \dfrac{N_s}{N_s+N_r}$ |
| Sol | $\dfrac{\omega_A}{\omega_{\text{corona}}} = \dfrac{N_r}{N_s+N_r}$ |
| Portador | $\dfrac{\omega_{\text{corona}}}{\omega_{\text{sol}}} = -\dfrac{N_s}{N_r}$ |

**Diferencial:** $\ \omega_{\text{izq}} + \omega_{\text{der}} = 2\,\omega_{\text{corona}}$

---

## 8. Síntesis → [cap. 08](08-sintesis.md)

**Dos posiciones, salida en balancín** ($O_2$ sobre la recta $B_1B_2$):
$$a = \frac{|O_2B_2| - |O_2B_1|}{2} \qquad b = \frac{|O_2B_2| + |O_2B_1|}{2}$$

**Dos posiciones, cuerpo:** los pivotes están en las **mediatrices** de $C_1C_2$ y $D_1D_2$.

**Tres posiciones (guiado de cuerpo rígido):**
$$O_2 = \text{circuncentro}(C_1,C_2,C_3) \qquad O_4 = \text{circuncentro}(D_1,D_2,D_3)$$
$$a = |O_2C_1|,\quad b = |C_1D_1|,\quad c = |O_4D_1|,\quad d = |O_2O_4|$$

**Circuncentro:**
$$D = 2\left[x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\right]$$
$$u_x = \frac{s_1(y_2-y_3)+s_2(y_3-y_1)+s_3(y_1-y_2)}{D},\quad u_y = \frac{s_1(x_3-x_2)+s_2(x_1-x_3)+s_3(x_2-x_1)}{D}$$
con $s_i = x_i^2+y_i^2$.

**Generación de función (Freudenstein, 3 puntos):**
$$\begin{bmatrix}\cos\theta_{41} & -\cos\theta_{21} & 1\\ \cos\theta_{42} & -\cos\theta_{22} & 1\\ \cos\theta_{43} & -\cos\theta_{23} & 1\end{bmatrix}\begin{Bmatrix}K_1\\K_2\\K_3\end{Bmatrix} = \begin{Bmatrix}\cos(\theta_{21}-\theta_{41})\\ \cos(\theta_{22}-\theta_{42})\\ \cos(\theta_{23}-\theta_{43})\end{Bmatrix}$$
$$a = \frac{d}{K_1},\qquad c = \frac{d}{K_2},\qquad b = \sqrt{a^2+c^2+d^2-2acK_3}$$
($d$ es libre: toma $d=1$ y escala.)

**Chebyshev:**
$$x_j = \frac{x_0+x_f}{2} - \frac{x_f-x_0}{2}\cos\left(\frac{(2j-1)\pi}{2n}\right)$$

**Ecuación de díada estándar:**
$$\mathbf W\left(e^{j\beta_j}-1\right) + \mathbf Z\left(e^{j\alpha_j}-1\right) = \boldsymbol\delta_j$$

| Posiciones | Ec. escalares | Incógnitas | Libres |
|---|---|---|---|
| 2 | 2 | 5 | 3 |
| 3 | 4 | 6 | 2 |
| 4 | 6 | 7 | 1 |
| 5 | 8 | 8 | 0 (no lineal) |

**Retorno rápido:**
$$Q = \frac{180°+\alpha}{180°-\alpha} \qquad \alpha = 180°\frac{Q-1}{Q+1}$$
Whitworth: $\ \dfrac{a}{L} = \sin\dfrac{\alpha}{2}$, oscilación $= 2\arcsin\dfrac{a}{L}$

---

## 9. Conversiones y constantes

$$1\ \text{rpm} = \frac{2\pi}{60}\ \text{rad/s} = 0.10472\ \text{rad/s} \qquad \omega\,[\text{rad/s}] = \frac{\pi n}{30}$$
$$1° = 0.0174533\ \text{rad} \qquad 1\ \text{rad} = 57.2958°$$
$$g = 9.81\ \text{m/s}^2 \qquad \rho_{\text{acero}} = 7850\ \text{kg/m}^3 \qquad \rho_{\text{Al}} = 2700\ \text{kg/m}^3$$

$$P\,[\text{W}] = T\,[\text{N·m}]\cdot\omega\,[\text{rad/s}] \qquad 1\ \text{HP} = 745.7\ \text{W}$$

---

## 10. Ejemplo maestro — valores de referencia

Úsalos para verificar que tu método funciona.

$$a = 40,\ b = 120,\ c = 80,\ d = 100\ \text{mm};\quad \theta_2 = 60°,\ \omega_2 = 10\ \text{rad/s},\ \alpha_2 = 0$$

| Cantidad | Valor |
|---|---|
| Grashof | $S+L = 160 < P+Q = 180$ → Clase I, manivela–balancín |
| $A$ | $(20.000,\ 34.641)$ mm |
| $B$ | $(133.881,\ 72.471)$ mm |
| $f$ (diagonal $AO_4$) | $87.178$ mm |
| $\theta_3$ | $18.376°$ |
| $\theta_4$ | $64.944°$ |
| $\mu$ | $46.57°$ |
| Toggles | $\theta_2 = 24.147°$ y $231.318°$ |
| Oscilación del balancín | $73.78°$ ($\theta_4$: $54.900°\to128.682°$) |
| $\omega_3$ | $-0.3956$ rad/s |
| $\omega_4$ | $+4.5735$ rad/s |
| $I_{24}$ | $(-84.280,\ 0)$ |
| $MA$ | $2.187$ |
| $\Delta = \det[M]$ | $-6971.37$ |
| $\alpha_3$ | $+26.677$ rad/s² |
| $\alpha_4$ | $+31.990$ rad/s² |
| $\mathbf a_A$ | $(-2000.0,\ -3464.1)$ mm/s² |
| $\mathbf a_B$ | $(-3026.8,\ -432.4)$ mm/s², $\lvert {\cdot}\rvert  = 3057.5$ |

**Con masas** ($m_2=0.20$, $m_3=0.60$, $m_4=0.40$ kg, barras uniformes, $T_4=-20$ N·m):

| Cantidad | Valor |
|---|---|
| $T_{12}$ (dinámico) | $9.189$ N·m |
| $T_{12}$ (estático) | $9.147$ N·m |
| $\lvert \mathbf F_s\rvert $ | $2.81$ N |
| A $\omega_2=100$ rad/s: $T_{12}$ | $13.356$ N·m |
| A $\omega_2=100$ rad/s: $\lvert \mathbf F_s\rvert $ | $281.38$ N |

---

**Anterior:** [08 — Síntesis](08-sintesis.md) · **Siguiente:** [10 — Problemas resueltos](10-problemas-resueltos.md)
