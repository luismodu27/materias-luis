# 04 — Análisis de aceleración

> **La pregunta:** ¿cómo cambia la velocidad de cada eslabón?
>
> **Por qué importa:** porque $\mathbf{F} = m\mathbf{a}$. Sin aceleraciones no puedes
> dimensionar el motor, los pasadores, ni predecir las vibraciones. **Este capítulo
> es el puente entre la cinemática y el diseño real.**
>
> **La idea:** deriva **otra vez** la ecuación de lazo.

---

## Índice

1. [Las dos componentes de la aceleración](#1-las-dos-componentes)
2. [Ecuación de aceleraciones relativas](#2-ecuación-de-aceleraciones-relativas)
3. [Método analítico: la MISMA matriz de velocidad](#3-método-analítico)
4. [Ejemplo maestro resuelto](#4-ejemplo-maestro-resuelto)
5. [Polígono de aceleraciones](#5-polígono-de-aceleraciones)
6. [Manivela–corredera](#6-manivela-corredera)
7. [**Aceleración de Coriolis**](#7-aceleración-de-coriolis) ← lo más difícil del curso
8. [Ejemplo completo con Coriolis](#8-ejemplo-completo-con-coriolis)
9. [Sacudimiento (jerk)](#9-sacudimiento-jerk)
10. [Código en Python](#10-código-en-python)
11. [Errores frecuentes](#errores-frecuentes)
12. [Problemas](#problemas)

---

## 1. Las dos componentes

Cuando un punto $B$ gira alrededor de $A$, su aceleración tiene **dos partes**, y
entender la diferencia es lo esencial del capítulo.

### Componente tangencial

$$\mathbf{a}^t_{B/A} = \boldsymbol{\alpha}\times\mathbf{r}_{B/A} \qquad |\mathbf{a}^t| = \alpha\,r$$

- **Existe solo si $\alpha \ne 0$** (si la velocidad angular está cambiando)
- **Dirección: perpendicular a $AB$**
- Es la que **cambia la rapidez** del punto

### Componente normal (centrípeta)

$$\mathbf{a}^n_{B/A} = -\omega^2\,\mathbf{r}_{B/A} \qquad |\mathbf{a}^n| = \omega^2 r$$

- **Existe siempre que $\omega \ne 0$**, aunque $\alpha = 0$
- **Dirección: de $B$ hacia $A$** (hacia el centro de giro) — por eso el signo menos
- Es la que **cambia la dirección** de la velocidad

```
                      a^t = α·r    (⊥ a AB, cambia la RAPIDEZ)
                       ↑
                       │
       A ●←─────────────● B
            a^n = ω²r
         (de B hacia A, cambia la DIRECCION)
```

### El malentendido que hay que matar

> **"Si $\omega$ es constante, no hay aceleración."**  ❌ **FALSO.**

Si $\omega$ es constante, no hay aceleración **tangencial** ($\alpha = 0$), pero
**sigue habiendo aceleración normal** $\omega^2 r$, porque la **dirección** de la
velocidad cambia continuamente.

**En el ejemplo maestro**, $\omega_2 = 10$ rad/s es constante y $\alpha_2 = 0$. Aun
así:

$$|\mathbf{a}_A| = a\,\omega_2^2 = 40(10)^2 = 4000\ \text{mm/s}^2 = 4\ \text{m/s}^2$$

Y esa aceleración es la que genera las fuerzas de inercia del [capítulo 05](05-fuerzas.md).

### Por qué son dos: la vista de Cálculo

De la [sección 7 del cap. 00](00-prerrequisitos.md#7-derivadas-la-regla-de-la-cadena-es-todo),
derivando dos veces $R e^{j\theta}$ con la regla del producto:

$$\frac{d^2}{dt^2}\left(Re^{j\theta}\right) = \underbrace{jR\alpha\,e^{j\theta}}_{\text{tangencial}} \; \underbrace{-\ R\omega^2 e^{j\theta}}_{\text{normal}}$$

- El término con $\alpha$ viene de derivar $\omega$ → **tangencial**
- El término con $\omega^2$ viene de derivar $e^{j\theta}$ otra vez → **normal**

**No son dos conceptos que hay que memorizar.** Son literalmente los dos términos que
produce la regla del producto.

---

## 2. Ecuación de aceleraciones relativas

Para **dos puntos del mismo cuerpo rígido**:

$$\boxed{\ \mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} - \omega^2\,\mathbf{r}_{B/A}\ }$$

Aplicada al cuatro barras:

| Término | Magnitud | Dirección | ¿Conocido? |
|---|---|---|---|
| $\mathbf{a}^n_A$ | $a\omega_2^2$ | de $A$ a $O_2$ | ✅ Sí |
| $\mathbf{a}^t_A$ | $a\alpha_2$ | $\perp O_2A$ | ✅ Sí ($=0$ si $\alpha_2=0$) |
| $\mathbf{a}^n_{B/A}$ | $b\omega_3^2$ | de $B$ a $A$ | ✅ Sí ($\omega_3$ del cap. 03) |
| $\mathbf{a}^t_{B/A}$ | $b\alpha_3$ | $\perp AB$ | ❌ **Incógnita** |
| $\mathbf{a}^n_B$ | $c\omega_4^2$ | de $B$ a $O_4$ | ✅ Sí |
| $\mathbf{a}^t_B$ | $c\alpha_4$ | $\perp O_4B$ | ❌ **Incógnita** |

**Dos incógnitas** ($\alpha_3$, $\alpha_4$), **dos ecuaciones** (componentes $x$, $y$).
Sistema bien planteado. ✓

> **Requisito ineludible:** para resolver aceleración **necesitas $\omega_3$ y
> $\omega_4$ del capítulo 03**. Los términos normales dependen de $\omega^2$. Por eso
> el orden posición → velocidad → aceleración no se puede saltar.

---

## 3. Método analítico

### Derivación

Partimos de la ecuación de velocidad del
[capítulo 03](03-velocidad.md#4-método-3-analítico):

$$j\,a\,\omega_2\,e^{j\theta_2} + j\,b\,\omega_3\,e^{j\theta_3} - j\,c\,\omega_4\,e^{j\theta_4} = 0$$

Derivamos otra vez. Cada término es un producto $\omega\cdot e^{j\theta}$, así que
por regla del producto cada uno da **dos** términos:

$$\underbrace{j a\alpha_2 e^{j\theta_2} - a\omega_2^2 e^{j\theta_2}}_{\text{eslabón 2}}
+ \underbrace{j b\alpha_3 e^{j\theta_3} - b\omega_3^2 e^{j\theta_3}}_{\text{eslabón 3}}
- \underbrace{j c\alpha_4 e^{j\theta_4} + c\omega_4^2 e^{j\theta_4}}_{\text{eslabón 4}} = 0$$

Separando en real e imaginaria (usando $je^{j\theta} = -\sin\theta + j\cos\theta$):

**Real:**
$$-a\alpha_2\sin\theta_2 - a\omega_2^2\cos\theta_2 - b\alpha_3\sin\theta_3 - b\omega_3^2\cos\theta_3 + c\alpha_4\sin\theta_4 + c\omega_4^2\cos\theta_4 = 0$$

**Imaginaria:**
$$a\alpha_2\cos\theta_2 - a\omega_2^2\sin\theta_2 + b\alpha_3\cos\theta_3 - b\omega_3^2\sin\theta_3 - c\alpha_4\cos\theta_4 + c\omega_4^2\sin\theta_4 = 0$$

### Forma matricial — **el resultado más elegante de la materia**

Poniendo las incógnitas $\alpha_3, \alpha_4$ a la izquierda:

$$\boxed{
\begin{bmatrix} -b\sin\theta_3 & \ \ c\sin\theta_4\\[4pt] \ \ b\cos\theta_3 & -c\cos\theta_4 \end{bmatrix}
\begin{Bmatrix}\alpha_3\\[4pt]\alpha_4\end{Bmatrix} =
\begin{Bmatrix}
a\alpha_2\sin\theta_2 + a\omega_2^2\cos\theta_2 + b\omega_3^2\cos\theta_3 - c\omega_4^2\cos\theta_4 \\[6pt]
-a\alpha_2\cos\theta_2 + a\omega_2^2\sin\theta_2 + b\omega_3^2\sin\theta_3 - c\omega_4^2\sin\theta_4
\end{Bmatrix}}$$

> ### 🔑 **La matriz es EXACTAMENTE la misma que la de velocidad.**
>
> Compárala con la del [capítulo 03](03-velocidad.md#forma-matricial-recomendada).
> Idéntica. Solo cambia el lado derecho.
>
> **Consecuencias prácticas:**
> 1. Si ya invertiste $[M]$ para velocidad, **reutilízala**. Ahorras la mitad del
>    trabajo en el examen.
> 2. El determinante es el mismo: $\Delta = bc\sin(\theta_3-\theta_4)$. **Las
>    singularidades de velocidad y aceleración están en el mismo lugar** — los
>    toggles.
> 3. Esto no es coincidencia: $[M]$ es el **jacobiano** del mecanismo. En
>    Robótica lo vas a ver con ese nombre. La estructura
>    $[M]\dot{q} = f(q)$, $[M]\ddot{q} = g(q,\dot q)$ es universal en sistemas
>    multicuerpo.

### Solución por Cramer

Con $\Delta = bc\sin(\theta_3 - \theta_4)$ y llamando $\{b_1, b_2\}$ al lado derecho:

$$\alpha_3 = \frac{-b_1\,c\cos\theta_4 - b_2\,c\sin\theta_4}{\Delta} \qquad
\alpha_4 = \frac{-b_1\,b\cos\theta_3 - b_2\,b\sin\theta_3}{\Delta}$$

**En la práctica es más seguro armar la matriz y resolver el $2\times2$
numéricamente** que memorizar estas expresiones.

### Aceleraciones lineales

$$\mathbf{a}_A = a\alpha_2(-\sin\theta_2,\ \cos\theta_2) - a\omega_2^2(\cos\theta_2,\ \sin\theta_2)$$
$$\mathbf{a}_B = c\alpha_4(-\sin\theta_4,\ \cos\theta_4) - c\omega_4^2(\cos\theta_4,\ \sin\theta_4)$$
$$\mathbf{a}_P = \mathbf{a}_A + p\alpha_3(-\sin\Phi,\ \cos\Phi) - p\omega_3^2(\cos\Phi,\ \sin\Phi), \quad \Phi = \theta_3 + \delta_3$$

---

## 4. Ejemplo maestro resuelto

$$a=40,\ b=120,\ c=80,\ d=100\ \text{mm};\quad \theta_2 = 60°,\ \omega_2 = 10\ \text{rad/s},\ \alpha_2 = 0$$

**Datos de los capítulos anteriores:**

| | |
|---|---|
| $\theta_3 = 18.376°$ | $\sin\theta_3 = 0.315266$, $\cos\theta_3 = 0.948999$ |
| $\theta_4 = 64.944°$ | $\sin\theta_4 = 0.905933$, $\cos\theta_4 = 0.423400$ |
| $\omega_3 = -0.39555$ rad/s | $\omega_3^2 = 0.156460$ |
| $\omega_4 = +4.57349$ rad/s | $\omega_4^2 = 20.9168$ |

### Paso 1 — Armar la matriz

$$[M] = \begin{bmatrix} -120(0.315266) & 80(0.905933)\\ 120(0.948999) & -80(0.423400)\end{bmatrix}
= \begin{bmatrix} -37.8302 & \ \ 72.4712\\ \ \ 113.8810 & -33.8810\end{bmatrix}$$

$$\Delta = (-37.8302)(-33.8810) - (72.4712)(113.8810) = 1281.68 - 8253.05 = -6971.37$$

**Verificación con la fórmula:** $\Delta = bc\sin(\theta_3-\theta_4) = 120(80)\sin(-46.568°) = 9600(-0.726185) = -6971.37$ ✓

### Paso 2 — Lado derecho (con $\alpha_2 = 0$)

$$b_1 = \underbrace{0}_{a\alpha_2\sin\theta_2} + \underbrace{40(100)(0.5)}_{a\omega_2^2\cos\theta_2} + \underbrace{120(0.156460)(0.948999)}_{b\omega_3^2\cos\theta_3} - \underbrace{80(20.9168)(0.423400)}_{c\omega_4^2\cos\theta_4}$$
$$b_1 = 0 + 2000.000 + 17.816 - 708.442 = 1309.137$$

$$b_2 = 0 + \underbrace{40(100)(0.866025)}_{a\omega_2^2\sin\theta_2} + \underbrace{120(0.156460)(0.315266)}_{b\omega_3^2\sin\theta_3} - \underbrace{80(20.9168)(0.905933)}_{c\omega_4^2\sin\theta_4}$$
$$b_2 = 0 + 3464.102 + 5.919 - 1515.866 = 1954.155$$

### Paso 3 — Resolver

$$\alpha_3 = \frac{1}{\Delta}\begin{vmatrix}1309.137 & 72.4712\\ 1954.155 & -33.8810\end{vmatrix}
= \frac{(1309.137)(-33.8810) - (72.4712)(1954.155)}{-6971.37}$$
$$= \frac{-44346.9 - 141621.1}{-6971.37} = \frac{-185968.0}{-6971.37} = \boxed{+26.677\ \text{rad/s}^2}$$

$$\alpha_4 = \frac{1}{\Delta}\begin{vmatrix}-37.8302 & 1309.137\\ 113.8810 & 1954.155\end{vmatrix}
= \frac{(-37.8302)(1954.155) - (1309.137)(113.8810)}{-6971.37}$$
$$= \frac{-73922.9 - 149066.4}{-6971.37} = \frac{-222989.3}{-6971.37} = \boxed{+31.990\ \text{rad/s}^2}$$

### Paso 4 — Verificación (obligatoria)

Sustituye en la ecuación real original:

$$-0 - 2000.000 - 120(26.677)(0.315266) - 17.816 + 80(31.990)(0.905933) + 708.442$$
$$= -2000.000 - 1009.17 - 17.816 + 2318.35 + 708.442 = -0.19 \approx 0\ \checkmark$$

*(El residual de $-0.19$ sobre términos de magnitud ~2000 es error de redondeo a
5 cifras; con doble precisión el residual es $10^{-13}$.)*

### Paso 5 — Aceleraciones lineales

$$\mathbf{a}_A = -40(100)(\cos 60°,\ \sin 60°) = (-2000.0,\ -3464.1)\ \text{mm/s}^2$$
$$|\mathbf{a}_A| = 4000\ \text{mm/s}^2 = a\omega_2^2\ \checkmark \quad\text{(apunta de } A \text{ hacia } O_2\ \checkmark)$$

$$\mathbf{a}_B = \underbrace{80(31.990)(-0.905933,\ 0.423400)}_{\text{tangencial}} \underbrace{-\ 80(20.9168)(0.423400,\ 0.905933)}_{\text{normal}}$$
$$= (-2318.4,\ 1083.5) + (-708.4,\ -1515.9) = \boxed{(-3026.8,\ -432.4)\ \text{mm/s}^2}$$
$$|\mathbf{a}_B| = 3057.5\ \text{mm/s}^2 = 3.06\ \text{m/s}^2$$

### Interpretación física

> **Esto es lo importante del ejemplo:** $\alpha_2 = 0$ (motor a velocidad
> perfectamente constante), pero $\alpha_3 = 26.7$ y $\alpha_4 = 32.0$ rad/s².
> **El mecanismo genera aceleraciones angulares grandes por sí solo**, únicamente
> por su geometría.
>
> Esas aceleraciones producen **pares de inercia** ($I\alpha$) que el motor tiene
> que vencer, y **fuerzas de sacudimiento** que se transmiten al bastidor y hacen
> vibrar toda la máquina. Todo eso se calcula en el [capítulo 05](05-fuerzas.md).
>
> **Moraleja de diseño:** un mecanismo cinemáticamente correcto puede ser
> dinámicamente inaceptable. Por eso el análisis no termina en el capítulo 03.

---

## 5. Polígono de aceleraciones

El equivalente gráfico. Se construye igual que el de velocidades, pero cada término
relativo tiene **dos componentes**:

1. Dibuja $\mathbf{a}^n_A$ (de $A$ hacia $O_2$, magnitud $a\omega_2^2$) desde el polo.
2. Suma $\mathbf{a}^t_A$ ($\perp$, magnitud $a\alpha_2$). Si $\alpha_2=0$, sáltalo.
3. Desde ahí, suma $\mathbf{a}^n_{B/A}$ (de $B$ hacia $A$, magnitud $b\omega_3^2$).
   **Esta es conocida** porque $\omega_3$ ya se calculó.
4. Traza la línea de dirección de $\mathbf{a}^t_{B/A}$ ($\perp AB$).
5. Desde el polo, dibuja $\mathbf{a}^n_B$ (de $B$ hacia $O_4$, magnitud $c\omega_4^2$),
   y desde su punta traza la línea de $\mathbf{a}^t_B$ ($\perp O_4B$).
6. **La intersección cierra el polígono.** Mide $\alpha_3 = |a^t_{B/A}|/b$ y
   $\alpha_4 = |a^t_B|/c$.

> **Orden que evita errores:** dibuja **primero todas las componentes normales**
> (son conocidas), y **al final las tangenciales** (son las incógnitas). Si mezclas
> el orden te pierdes.

---

## 6. Manivela-corredera

Derivando la ecuación de velocidad del
[capítulo 03 §6](03-velocidad.md#6-manivela-corredera):

$$j a\alpha_2 e^{j\theta_2} - a\omega_2^2 e^{j\theta_2} + j b\alpha_3 e^{j\theta_3} - b\omega_3^2 e^{j\theta_3} - \ddot{d} = 0$$

**Imaginaria** (una sola incógnita, $\alpha_3$):

$$a\alpha_2\cos\theta_2 - a\omega_2^2\sin\theta_2 + b\alpha_3\cos\theta_3 - b\omega_3^2\sin\theta_3 = 0$$

$$\boxed{\ \alpha_3 = \frac{a\omega_2^2\sin\theta_2 + b\omega_3^2\sin\theta_3 - a\alpha_2\cos\theta_2}{b\cos\theta_3}\ }$$

**Real:**

$$\boxed{\ \ddot{d} = -a\alpha_2\sin\theta_2 - a\omega_2^2\cos\theta_2 - b\alpha_3\sin\theta_3 - b\omega_3^2\cos\theta_3\ }$$

### Ejemplo numérico

$a=50$, $b=150$ mm, $e=0$, $\theta_2=45°$, $\omega_2=100$ rad/s, $\alpha_2=0$.
De los caps. 02–03: $\theta_3 = -13.633°$, $\omega_3 = -24.254$ rad/s.

$$\omega_3^2 = 588.26 \qquad \sin\theta_3 = -0.235702,\quad \cos\theta_3 = 0.971825$$

$$\alpha_3 = \frac{50(10000)(0.707107) + 150(588.26)(-0.235702) - 0}{150(0.971825)}$$
$$= \frac{353553.4 - 20797.2}{145.774} = \frac{332756.2}{145.774} = \boxed{2282.69\ \text{rad/s}^2}$$

$$\ddot{d} = -0 - 50(10000)(0.707107) - 150(2282.69)(-0.235702) - 150(588.26)(0.971825)$$
$$= -353553.4 + 80710.0 - 85759.9 = \boxed{-358603\ \text{mm/s}^2 = -358.6\ \text{m/s}^2}$$

> **Contexto:** $358.6$ m/s² son **36.6 g**. Y esto es a solo 955 rpm. Un motor de
> auto a 6000 rpm tiene aceleraciones de pistón ~40 veces mayores (miles de g). Por
> eso las bielas y pistones se hacen de aluminio forjado o titanio: **la fuerza de
> inercia domina completamente sobre la presión de combustión** a alta rpm.

### Aproximación clásica de motores

Con $e=0$, $\alpha_2=0$ y $a/b$ pequeño:

$$\ddot{d} \approx -a\omega_2^2\left(\cos\theta_2 + \frac{a}{b}\cos 2\theta_2\right)$$

- El término $\cos\theta_2$ es la **inercia de primer orden** (frecuencia $\omega_2$)
- El término $\frac{a}{b}\cos2\theta_2$ es la **inercia de segundo orden**
  (frecuencia $2\omega_2$)

**Por qué esto importa en el mundo real:** el término de segundo orden **no se puede
balancear** con contrapesos en el cigüeñal (giran a $\omega_2$, no a $2\omega_2$).
Por eso los motores de 4 cilindros en línea de más de ~2.0 L llevan **ejes
balanceadores contrarrotantes a $2\times$** (sistema Lanchester). Es una aplicación
directa de esta fórmula.

**Comprobación con nuestro ejemplo:**
$$\ddot d \approx -50(10000)\left(\cos 45° + \tfrac{1}{3}\cos 90°\right) = -500000(0.707107 + 0) = -353553\ \text{mm/s}^2$$
vs. el exacto $-358603$. Error de 1.4%. ✓

---

## 7. Aceleración de Coriolis

> **Este es el tema más difícil de la materia y el que más se equivoca en exámenes.**
> Vamos despacio.

### Cuándo aparece — la regla de oro

$$\boxed{\text{Hay Coriolis} \iff \text{hay DESLIZAMIENTO sobre un eslabón que ROTA}}$$

**Ambas condiciones a la vez.** Si falta una, no hay Coriolis:

| Situación | ¿Deslizamiento? | ¿El eslabón rota? | ¿Coriolis? |
|---|---|---|---|
| Pistón en un motor (corredera sobre bastidor fijo) | ✅ | ❌ | **No** |
| Cuatro barras (solo pasadores) | ❌ | ✅ | **No** |
| Corredera sobre balancín (retorno rápido) | ✅ | ✅ | **✅ SÍ** |
| Yugo escocés con corredera sobre disco rotatorio | ✅ | ✅ | **✅ SÍ** |
| Leva con seguidor de cara plana | ✅ | ✅ | **✅ SÍ** |

### De dónde sale (la intuición)

Imagina que caminas **hacia afuera** sobre un carrusel que gira.

Al alejarte del centro, tu distancia $r$ crece. Pero tu velocidad tangencial es
$v_t = \omega r$, así que **conforme te alejas, tu velocidad tangencial tiene que
aumentar** — aunque $\omega$ no cambie. Ese aumento forzado de velocidad tangencial
es una aceleración.

Hay **dos efectos que suman** y ambos valen $\omega v_{\text{rel}}$:

1. **Tu velocidad tangencial crece** porque $r$ crece: $\frac{d}{dt}(\omega r) = \omega\dot r = \omega v_{\text{rel}}$
2. **Tu velocidad radial cambia de dirección** porque el marco gira: la
   contribución es también $\omega v_{\text{rel}}$

$$\text{Total} = 2\,\omega\,v_{\text{rel}} \quad\longleftarrow\ \textbf{de ahí sale el factor 2}$$

> Este es el mismo Coriolis que desvía los huracanes y los proyectiles de largo
> alcance en la Tierra. Aquí lo ves en una escala de centímetros.

### La ecuación completa

$$\boxed{\ \mathbf{a}_{P} = \mathbf{a}_{P'} + \mathbf{a}_{\text{rel}} + \underbrace{2\,\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}}_{\text{Coriolis}}\ }$$

| Término | Qué es |
|---|---|
| $\mathbf{a}_P$ | Aceleración **absoluta** del punto $P$ (el que desliza) |
| $\mathbf{a}_{P'}$ | Aceleración del **punto coincidente** $P'$ del eslabón rotatorio (incluye sus componentes normal y tangencial) |
| $\mathbf{a}_{\text{rel}}$ | Aceleración de $P$ **relativa al eslabón**, **a lo largo de la trayectoria de deslizamiento** |
| $2\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ | **Coriolis** |

donde $\boldsymbol{\omega}$ es la del **eslabón sobre el que se desliza**.

### Magnitud y dirección

$$|\mathbf{a}^{cor}| = 2\,\omega\,v_{\text{rel}}$$

**Dirección:** toma $\mathbf{v}_{\text{rel}}$ y **rótalo 90° en el sentido de
$\boldsymbol{\omega}$**.

```
   Si ω es CCW (positiva):        Si ω es CW (negativa):
   
        a^cor                              v_rel
          ↑                                  →
          │                                  │
          │  v_rel                           ↓
          └──────→                        a^cor

   (v_rel rotado 90° CCW)          (v_rel rotado 90° CW)
```

**Ojo crítico:** la dirección de Coriolis **no depende del signo de
$v_{\text{rel}}$ de forma independiente** — si $v_{\text{rel}}$ invierte su sentido,
Coriolis también. Pero **sí depende del signo de $\omega$**. Confundir esto invierte
el término y arruina el problema.

### Procedimiento infalible (5 pasos)

1. **Identifica el punto de coincidencia** y **etiqueta explícitamente** a qué
   eslabón pertenece cada versión: $A_2$ (de la manivela), $A_4$ (del balancín).
   *Escríbelo en la hoja.* Este paso es donde se pierde la mitad de la gente.
2. Escribe la **ecuación de velocidad**: $\mathbf{v}_{A_2} = \mathbf{v}_{A_4} + \mathbf{v}_{\text{rel}}$.
   Resuelve por proyección sobre las direcciones $\hat u$ (a lo largo del eslabón) y
   $\hat n$ ($\perp$). Obtienes $\omega_4$ y $v_{\text{rel}}$.
3. Calcula **Coriolis** con los valores que acabas de obtener.
4. Escribe la **ecuación de aceleración** con los cuatro términos.
5. Proyecta otra vez sobre $\hat u$ y $\hat n$ para despejar $a_{\text{rel}}$ y
   $\alpha_4$.

> **El truco de las proyecciones.** En lugar de resolver un sistema $2\times2$
> genérico, proyecta sobre $\hat u$ y $\hat n$: cada incógnita queda **aislada en su
> propia ecuación**. $a_{\text{rel}}$ solo aparece en la de $\hat u$, y $\alpha_4$
> solo en la de $\hat n$. Es mucho más rápido y menos propenso a error.

---

## 8. Ejemplo completo con Coriolis

**Mecanismo de retorno rápido (inversión 3 de la manivela–corredera).**

```
                          eslabon 4 (balancin)
                        ╱
                      ╱
                    ╱  ▄▄  <- corredera (3) sobre el eslabon 4
                  ╱   ███
                ╱    ▀▀ ● A   <- pasador de la manivela (eslabon 2)
              ╱      ╱
            ╱      ╱ a = 40
          ╱      ╱
        ╱   O₂ ●  ←  origen
      ╱        ┊
    ╱          ┊ L = 100
  ╱            ┊
O₄ ●───────────┘
```

**Datos:** $a = 40$ mm, $L = |O_2O_4| = 100$ mm (con $O_4$ **debajo** de $O_2$),
$\theta_2 = 60°$, $\omega_2 = 10$ rad/s CCW, $\alpha_2 = 0$.

---

### Paso 0 — Geometría

$O_2 = (0,0)$, $O_4 = (0,\ -100)$

$$A = (40\cos 60°,\ 40\sin 60°) = (20.000,\ 34.641)$$

Vector de $O_4$ a $A$:
$$\mathbf{r} = A - O_4 = (20.000,\ 134.641), \qquad r = |{\mathbf{r}}| = 136.118\ \text{mm}$$
$$\theta_4 = \operatorname{atan2}(134.641,\ 20) = 81.551°$$

**Vectores unitarios** (los usaremos para proyectar):
$$\hat u = \frac{\mathbf r}{r} = (0.146931,\ 0.989147) \quad \text{(a lo largo del eslabón 4)}$$
$$\hat n = (-0.989147,\ 0.146931) \quad \text{($\hat u$ rotado 90° CCW)}$$

---

### Paso 1 — Etiquetar los puntos

- $A_2$ = el punto $A$ **como parte de la manivela** (eslabón 2)
- $A_4$ = el punto **coincidente** del **eslabón 4** que en este instante está en $A$

**Son puntos distintos que casualmente están en el mismo lugar ahora.**
$A_2$ está a distancia fija de $O_2$; $A_4$ está a distancia fija de $O_4$ (pero esa
distancia cambia con el tiempo porque el bloque se desliza).

---

### Paso 2 — Velocidades

$$\mathbf{v}_{A_2} = \omega_2\hat k\times\mathbf{r}_{A/O_2} = 10(-34.641,\ 20.000) = (-346.410,\ 200.000)\ \text{mm/s}$$

$$\mathbf{v}_{A_2} = \mathbf{v}_{A_4} + \mathbf{v}_{\text{rel}}$$

**Proyectando sobre $\hat u$** (dirección de deslizamiento). Como $\mathbf{v}_{A_4}$
es $\perp$ al eslabón 4, su proyección sobre $\hat u$ es **cero**:

$$v_{\text{rel}} = \mathbf{v}_{A_2}\cdot\hat u = (-346.410)(0.146931) + (200)(0.989147)$$
$$= -50.898 + 197.829 = \boxed{146.931\ \text{mm/s}}$$

**Proyectando sobre $\hat n$.** Aquí $\mathbf{v}_{\text{rel}}$ da cero, y
$\mathbf{v}_{A_4} = \omega_4 r\,\hat n$:

$$\omega_4 r = \mathbf{v}_{A_2}\cdot\hat n = (-346.410)(-0.989147) + (200)(0.146931) = 342.650 + 29.386 = 372.036$$

$$\omega_4 = \frac{372.036}{136.118} = \boxed{2.73319\ \text{rad/s (CCW)}}$$

---

### Paso 3 — Coriolis

$$\mathbf{v}_{\text{rel}} = 146.931\,\hat u = (21.589,\ 145.336)\ \text{mm/s}$$

$$\mathbf{a}^{cor} = 2\omega_4\hat k\times\mathbf{v}_{\text{rel}} = 2(2.73319)\,(-145.336,\ 21.589)$$

$$\boxed{\mathbf{a}^{cor} = (-794.462,\ 118.012)\ \text{mm/s}^2,\qquad |\mathbf{a}^{cor}| = 803.18\ \text{mm/s}^2}$$

**Comprobación de magnitud:** $2\omega_4 v_{\text{rel}} = 2(2.73319)(146.931) = 803.18$ ✓

> **Fíjate en el tamaño:** 803 mm/s² comparado con $|\mathbf a_{A_2}| = 4000$ mm/s².
> **Coriolis es el 20% de la aceleración total.** Ignorarlo no es una aproximación —
> es un error grosero.

---

### Paso 4 — Ecuación de aceleración

$$\mathbf{a}_{A_2} = -a\omega_2^2(\cos\theta_2,\ \sin\theta_2) = (-2000.00,\ -3464.10)\ \text{mm/s}^2$$

$$\mathbf{a}_{A_2} = \underbrace{\alpha_4\hat k\times\mathbf r - \omega_4^2\mathbf r}_{\mathbf{a}_{A_4}} + \underbrace{a_{\text{rel}}\hat u}_{\text{relativa}} + \mathbf{a}^{cor}$$

Pasando lo conocido a la izquierda ($\omega_4^2 = 7.47033$):

$$\mathbf{L} = \mathbf{a}_{A_2} + \omega_4^2\mathbf r - \mathbf{a}^{cor}$$
$$= (-2000.00,\ -3464.10) + 7.47033(20.000,\ 134.641) - (-794.462,\ 118.012)$$
$$= (-2000.00,\ -3464.10) + (149.407,\ 1005.80) + (794.462,\ -118.012)$$
$$= (-1056.132,\ -2576.304)$$

---

### Paso 5 — Proyectar y despejar

**Sobre $\hat u$** (aquí $\alpha_4\hat k\times\mathbf r$ da cero porque es $\perp$):

$$a_{\text{rel}} = \mathbf{L}\cdot\hat u = (-1056.132)(0.146931) + (-2576.304)(0.989147)$$
$$= -155.180 - 2548.34 = \boxed{-2703.52\ \text{mm/s}^2}$$

**Sobre $\hat n$:**

$$\alpha_4\,r = \mathbf{L}\cdot\hat n = (-1056.132)(-0.989147) + (-2576.304)(0.146931) = 1044.67 - 378.539 = 666.13$$

$$\alpha_4 = \frac{666.13}{136.118} = \boxed{4.89376\ \text{rad/s}^2\ \text{(CCW)}}$$

**Verificación:** sustituyendo los cuatro términos en la ecuación vectorial
completa, el residual es $0.00$ en ambas componentes (verificado numéricamente en
doble precisión). ✓

---

### Bonus: la relación de tiempos de retorno rápido

El eslabón 4 oscila entre las posiciones donde la manivela es **tangente** al radio
$O_4A$ (ahí $v_{\text{rel}}$ es máxima y $\omega_4 = 0$... en realidad ahí
$\mathbf v_{A_2}$ es puramente radial):

$$\text{Oscilación total} = 2\arcsin\!\left(\frac{a}{L}\right) = 2\arcsin(0.4) = 47.156°$$

Los ángulos de manivela en esas posiciones: $\theta_2 = 270° \pm \arccos(a/L) = 270° \pm 66.422°$,
es decir $203.578°$ y $336.422°$.

- Carrera de **avance**: $360° - 132.844° = 227.156°$ de giro de manivela
- Carrera de **retorno**: $132.844°$

$$\boxed{\ Q = \frac{227.156°}{132.844°} = 1.710\ }$$

**Interpretación:** el retorno es **1.71 veces más rápido** que el avance. Eso es
exactamente lo que quieres en una cepilladora: la herramienta corta despacio (con
fuerza) y regresa rápido (sin cortar). El ahorro de tiempo es real y por eso el
mecanismo existe.

**Consistencia:** el "ángulo de desbalance" $\alpha$ en la fórmula estándar
$Q = \frac{180° + \alpha}{180° - \alpha}$ resulta ser $47.156°$ — exactamente igual al
ángulo de oscilación del eslabón 4. Verificación cruzada:
$\frac{180+47.156}{180-47.156} = \frac{227.156}{132.844} = 1.710$ ✓

---

## 9. Sacudimiento (jerk)

$$j = \frac{da}{dt} = \frac{d^3s}{dt^3} \qquad [\text{m/s}^3]$$

**Por qué existe este concepto:** la fuerza es $F = ma$. Si $a$ cambia **de golpe**
(salto discontinuo), la fuerza también, y eso excita todos los modos de vibración de
la estructura. Se oye como un **golpeteo** y se siente como una **sacudida**.

**Dónde importa en esta materia:**

| Aplicación | Efecto del jerk |
|---|---|
| **Levas** ([cap. 06](06-levas.md)) | Es **el criterio de diseño**. Un perfil con jerk infinito destruye la leva |
| Elevadores | Norma ISO: jerk $< 2$ m/s³ para confort |
| Robots / CNC | Los controladores modernos hacen "S-curve" o *jerk limiting* |
| Montañas rusas | Los tramos de transición son clotoides justo para limitar el jerk |

> **Conexión con Mecatrónica:** cuando programes un servo o un CNC y veas el
> parámetro "jerk limit" o "S-curve acceleration", **esto es lo que está limitando**.
> No es un capricho del fabricante: es la diferencia entre una máquina que dura y una
> que se descalibra sola.

En mecanismos de barras el jerk rara vez se calcula (los perfiles son suaves por
naturaleza). En levas **es lo primero que se revisa**.

---

## 10. Código en Python

```python
import numpy as np

def cuatro_barras_completo(a, b, c, d, th2, w2, al2=0.0, rama='abierta'):
    """
    Analisis completo: posicion, velocidad y aceleracion.

    NOTA CLAVE: la matriz [M] es LA MISMA para velocidad y aceleracion.
    Solo cambia el lado derecho. Por eso se factoriza una sola vez.
    """
    th3, th4 = cuatro_barras(a, b, c, d, th2, rama)      # del capitulo 02

    s2, c2 = np.sin(th2), np.cos(th2)
    s3, c3 = np.sin(th3), np.cos(th3)
    s4, c4 = np.sin(th4), np.cos(th4)

    M = np.array([[-b*s3,  c*s4],
                  [ b*c3, -c*c4]])              # <-- LA MISMA para ambos

    # --- Velocidad ---
    rhs_v = np.array([ a*w2*s2,
                      -a*w2*c2])
    w3, w4 = np.linalg.solve(M, rhs_v)

    # --- Aceleracion (misma M, distinto rhs) ---
    rhs_a = np.array([ a*al2*s2 + a*w2**2*c2 + b*w3**2*c3 - c*w4**2*c4,
                      -a*al2*c2 + a*w2**2*s2 + b*w3**2*s3 - c*w4**2*s4])
    al3, al4 = np.linalg.solve(M, rhs_a)

    return dict(th3=th3, th4=th4, w3=w3, w4=w4, al3=al3, al4=al4,
                det=np.linalg.det(M))


def residual_aceleracion(a, b, c, d, th2, w2, al2, th3, th4, w3, w4, al3, al4):
    """Residual de la ecuacion de lazo derivada dos veces. Debe ser ~0."""
    re = (-a*al2*np.sin(th2) - a*w2**2*np.cos(th2)
          -b*al3*np.sin(th3) - b*w3**2*np.cos(th3)
          +c*al4*np.sin(th4) + c*w4**2*np.cos(th4))
    im = ( a*al2*np.cos(th2) - a*w2**2*np.sin(th2)
          +b*al3*np.cos(th3) - b*w3**2*np.sin(th3)
          -c*al4*np.cos(th4) + c*w4**2*np.sin(th4))
    return np.hypot(re, im)


# --- Ejemplo maestro ---
a, b, c, d = 40., 120., 80., 100.
r = cuatro_barras_completo(a, b, c, d, np.radians(60.), 10., 0.)
print(f"th3 = {np.degrees(r['th3']):8.4f} deg   th4 = {np.degrees(r['th4']):8.4f} deg")
print(f"w3  = {r['w3']:8.4f} rad/s    w4  = {r['w4']:8.4f} rad/s")
print(f"al3 = {r['al3']:8.4f} rad/s2  al4 = {r['al4']:8.4f} rad/s2")
print(f"det = {r['det']:8.2f}   (= b*c*sin(th3-th4))")
# th3 =  18.3760 deg   th4 =  64.9435 deg
# w3  =  -0.3956 rad/s    w4  =   4.5735 rad/s
# al3 =  26.6769 rad/s2  al4 =  31.9897 rad/s2
# det = -6971.37


# --- Coriolis: mecanismo de retorno rapido ---
def retorno_rapido(a, L, th2, w2, al2=0.0):
    """O2 en el origen, O4 en (0, -L). Devuelve w4, v_rel, al4, a_rel."""
    A  = np.array([a*np.cos(th2), a*np.sin(th2)])
    rv = A - np.array([0., -L])
    r  = np.linalg.norm(rv)
    u  = rv/r                       # a lo largo del eslabon 4
    n  = np.array([-u[1], u[0]])    # perpendicular (u rotado 90 CCW)

    vA2   = w2*np.array([-A[1], A[0]])
    v_rel = vA2 @ u                 # proyeccion sobre u
    w4    = (vA2 @ n) / r           # proyeccion sobre n

    aA2 = al2*np.array([-A[1], A[0]]) - w2**2*A
    vrv = v_rel*u
    cor = 2*w4*np.array([-vrv[1], vrv[0]])      # 2 w x v_rel

    L_ = aA2 + w4**2*rv - cor
    a_rel = L_ @ u
    al4   = (L_ @ n) / r
    return w4, v_rel, al4, a_rel, np.linalg.norm(cor)

w4, vrel, al4, arel, cor = retorno_rapido(40., 100., np.radians(60.), 10.)
print(f"\nw4 = {w4:.5f} rad/s   v_rel = {vrel:.3f} mm/s")
print(f"al4 = {al4:.5f} rad/s2  a_rel = {arel:.2f} mm/s2  |Coriolis| = {cor:.2f} mm/s2")
# w4 = 2.73319 rad/s   v_rel = 146.931 mm/s
# al4 = 4.89376 rad/s2  a_rel = -2703.52 mm/s2  |Coriolis| = 803.18 mm/s2
```

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | "Si $\omega$ = cte, $a = 0$" | **Falso.** Siempre hay $a^n = \omega^2 r$ |
| 2 | Poner $\mathbf a^n$ hacia afuera | Apunta **hacia el centro** (de $B$ a $A$) |
| 3 | Olvidar Coriolis cuando hay deslizamiento sobre algo que rota | Aplica la regla de oro del §7 |
| 4 | Poner Coriolis sin el factor **2** | Son dos efectos que suman |
| 5 | Usar $\omega$ del eslabón equivocado en Coriolis | Es la $\omega$ del eslabón **sobre el que se desliza** |
| 6 | Rotar $\mathbf v_{\text{rel}}$ en el sentido equivocado | Rótalo en el sentido de $\boldsymbol\omega$ |
| 7 | No etiquetar $A_2$ vs $A_4$ | Escríbelo explícitamente. Es el paso 1 |
| 8 | Usar $\lvert \omega_3\rvert $ en vez de $\omega_3$ con signo | $\omega^2$ es igual, pero $\alpha$ y Coriolis **sí** dependen del signo |
| 9 | Recalcular $[M]$ desde cero para aceleración | Es **la misma** matriz. Reutilízala |
| 10 | Confundir $\mathbf a_{\text{rel}}$ con $\mathbf a^{cor}$ | $\mathbf a_{\text{rel}}$ va **a lo largo** del deslizamiento; Coriolis va **perpendicular** |

---

## Problemas

### P4.1
Para el ejemplo maestro en $\theta_2 = 120°$ ($\theta_3 = 21.964°$,
$\theta_4 = 96.250°$, $\omega_3 = 1.3946$, $\omega_4 = 5.1431$ rad/s), calcula
$\alpha_3$ y $\alpha_4$ con $\omega_2 = 10$ rad/s, $\alpha_2 = 0$.

<details><summary>Solución</summary>

$s_3 = 0.374029$, $c_3 = 0.927417$, $s_4 = 0.994056$, $c_4 = -0.108874$
$\omega_3^2 = 1.94487$, $\omega_4^2 = 26.45172$

$$[M] = \begin{bmatrix}-44.8834 & 79.5244\\ 111.2901 & \ \ 8.7099\end{bmatrix},\qquad \Delta = -390.93 - 8850.28 = -9241.21$$

*(Verificación: $bc\sin(\theta_3-\theta_4) = 9600\sin(-74.286°) = -9241.21$ ✓ exacto)*

$$b_1 = 0 + 4000(-0.5) + 120(1.94487)(0.927417) - 80(26.45172)(-0.108874)$$
$$= -2000 + 216.44 + 230.39 = -1553.16$$
$$b_2 = 0 + 4000(0.866025) + 120(1.94487)(0.374029) - 80(26.45172)(0.994056)$$
$$= 3464.10 + 87.31 - 2103.58 = 1447.84$$

$$\alpha_3 = \frac{(-1553.16)(8.7099) - (79.5244)(1447.84)}{-9241.21} = \frac{-13527.7 - 115136.1}{-9241.21} = \boxed{+13.923\ \text{rad/s}^2}$$
$$\alpha_4 = \frac{(-44.8834)(1447.84) - (-1553.16)(111.2901)}{-9241.21} = \frac{-64977.5 + 172830.5}{-9241.21} = \boxed{-11.673\ \text{rad/s}^2}$$

**Compara con $\theta_2 = 60°$:** ahí $\alpha_4 = +32.0$; aquí $\alpha_4 = -11.7$.
El balancín pasó de acelerar a frenar. Ese cambio de signo del par de inercia es lo
que hace vibrar la máquina.
</details>

### P4.2
En el manivela–corredera del §6, ¿en qué $\theta_2$ es máxima la magnitud de la
aceleración del pistón, y cuánto vale?

<details><summary>Solución</summary>

Con la aproximación $\ddot d \approx -a\omega_2^2(\cos\theta_2 + \frac{a}{b}\cos2\theta_2)$,
el máximo en magnitud ocurre en $\theta_2 = 0°$ (punto muerto superior), donde ambos
cosenos valen 1:

$$|\ddot d|_{\max} \approx a\omega_2^2\left(1 + \frac{a}{b}\right) = 50(10000)\left(1+\tfrac{1}{3}\right) = 666667\ \text{mm/s}^2 = \boxed{666.7\ \text{m/s}^2}$$

**Barrido numérico de la expresión exacta:** el máximo está en $\theta_2 = 0.000°$
con $|\ddot d| = 666666.7$ mm/s² — **la aproximación es exacta en los puntos
muertos** (ahí $\theta_3 = 0$ y no hay error de truncamiento). ✓

Eso son **68 g**. En $\theta_2 = 180°$ (PMI) el valor exacto es
$a\omega_2^2(1 - a/b) = 333333$ mm/s² $= 333.3$ m/s², **la mitad**.

> **Consecuencia real:** la biela trabaja mucho más duro en el PMS que en el PMI.
> Por eso las fallas de biela por fatiga ocurren cerca del punto muerto superior,
> y por eso el perno del pistón es la pieza más crítica de un motor de alta rpm.
</details>

### P4.3
Un disco gira a $\omega = 20$ rad/s CCW constante. Un bloque se desliza radialmente
hacia afuera sobre él a $v_{\text{rel}} = 0.5$ m/s constante, y está a $r = 0.3$ m del
centro. Calcula la aceleración absoluta del bloque.

<details><summary>Solución</summary>

Pon el bloque sobre el eje $+x$ en este instante: $\hat u = (1,0)$, $\hat n = (0,1)$.

- $\mathbf a_{P'}$ (punto del disco): $\alpha = 0$, solo normal:
  $-\omega^2 r\,\hat u = -(400)(0.3)(1,0) = (-120,\ 0)$ m/s²
- $\mathbf a_{\text{rel}}$: $v_{\text{rel}}$ constante → $(0,\ 0)$
- Coriolis: $2\omega\hat k\times\mathbf v_{\text{rel}} = 2(20)\hat k\times(0.5, 0) = 40(0,\ 0.5) = (0,\ 20)$ m/s²

$$\mathbf a_P = (-120,\ 0) + (0,0) + (0,\ 20) = \boxed{(-120,\ 20)\ \text{m/s}^2}$$
$$|\mathbf a_P| = \sqrt{14400 + 400} = 121.66\ \text{m/s}^2$$

**Observa:** aunque tanto $\omega$ como $v_{\text{rel}}$ son constantes y
$\mathbf a_{\text{rel}} = 0$, **hay una aceleración transversal de 20 m/s²**. Ese
es Coriolis puro. Si soltaras el bloque, se desviaría lateralmente.
</details>

### P4.4
En el mecanismo de retorno rápido del §8, ¿cuánto valdría $\mathbf a^{cor}$ si
$\omega_2$ fuera **horaria** ($-10$ rad/s) en lugar de antihoraria?

<details><summary>Solución</summary>

Invertir $\omega_2$ invierte $\mathbf v_{A_2}$, y por tanto invierte tanto
$v_{\text{rel}}$ como $\omega_4$:
$$v_{\text{rel}} = -146.931\ \text{mm/s},\qquad \omega_4 = -2.73319\ \text{rad/s}$$

Coriolis $= 2\omega_4\hat k\times\mathbf v_{\text{rel}}$: **ambos factores cambian de
signo**, así que el producto **NO cambia**:

$$\mathbf a^{cor} = (-794.462,\ 118.012)\ \text{mm/s}^2 \quad\text{(igual que antes)}$$

> **Esto es importante y contraintuitivo:** Coriolis es **cuadrático** en la
> velocidad de entrada, igual que la aceleración normal. Por eso **no se puede
> "balancear" invirtiendo el sentido de giro** — a diferencia de los efectos
> lineales en $\omega$.
</details>

### P4.5
Demuestra que en un mecanismo de paralelogramo, $\alpha_3 = 0$ y $\alpha_4 = \alpha_2$.

<details><summary>Solución</summary>

Del [problema P3.5](03-velocidad.md#problemas): $\theta_3 = 0$, $\theta_4 = \theta_2$,
$\omega_3 = 0$, $\omega_4 = \omega_2$ siempre.

Derivando respecto al tiempo estas identidades (válidas para todo $t$):
$$\alpha_3 = \dot\omega_3 = \frac{d}{dt}(0) = \boxed{0}$$
$$\alpha_4 = \dot\omega_4 = \frac{d}{dt}(\omega_2) = \boxed{\alpha_2}$$

**Interpretación:** el acoplador se traslada en círculo **sin rotar nunca**. Todos
sus puntos tienen la misma velocidad y la misma aceleración en cada instante
(traslación curvilínea pura). Por eso una plataforma montada en el acoplador de un
paralelogramo se mantiene horizontal — es el principio del elevador de tijera y de
las suspensiones de doble horquilla.
</details>

---

**Anterior:** [03 — Análisis de velocidad](03-velocidad.md) · **Siguiente:** [05 — Análisis de fuerzas](05-fuerzas.md)
