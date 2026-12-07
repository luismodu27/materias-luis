# 00 — Prerrequisitos: todo lo que necesitas, desde cero

> **Por qué existe este capítulo.** Mecanismos usa herramientas de Cálculo
> vectorial, Álgebra lineal, Ecuaciones diferenciales, Estática y Dinámica. En
> lugar de decirte "recuerda esto de Dinámica", aquí está **re-derivado desde el
> principio**, pero mostrando exactamente cómo se usa en Mecanismos. Si algo ya lo
> dominas, sáltatelo — pero léelo, porque en varios casos la *forma* en que se usa
> aquí es distinta a como te lo enseñaron.

---

## Índice

1. [Ángulos y convenciones de signo](#1-ángulos-y-convenciones-de-signo)
2. [Vectores en el plano](#2-vectores-en-el-plano)
3. [Producto punto y producto cruz](#3-producto-punto-y-producto-cruz)
4. [Números complejos como vectores](#4-números-complejos-como-vectores) ← **la herramienta central**
5. [Trigonometría: leyes del seno y coseno](#5-trigonometría-leyes-del-seno-y-coseno)
6. [`atan2`: por qué `atan` te va a reprobar](#6-atan2)
7. [Derivadas: la regla de la cadena es todo](#7-derivadas-la-regla-de-la-cadena-es-todo)
8. [Sistemas lineales y regla de Cramer](#8-sistemas-lineales-y-regla-de-cramer)
9. [Estática: DCL y las tres ecuaciones](#9-estática)
10. [Dinámica: cinemática del cuerpo rígido](#10-dinámica-cinemática-del-cuerpo-rígido)
11. [Momento de inercia](#11-momento-de-inercia)
12. [Chequeo rápido de unidades](#12-chequeo-de-unidades)

---

## 1. Ángulos y convenciones de signo

**Regla única de toda la guía (y de tu examen):**

- Todos los ángulos se miden **desde el eje $+x$**, girando **antihorario (CCW)**.
- CCW = **positivo**. CW = **negativo**.
- Esto aplica a $\theta$, $\omega$ y $\alpha$ por igual.

```
                  y
                  ↑
                  │      ╱ vector a θ = 60°
                  │    ╱
                  │  ╱
                  │╱  ) θ = +60°  (CCW desde +x)
    ──────────────┼──────────────→ x
                  │
                  │
                  │  ) θ = −45° (CW desde +x) ≡ 315°
                  │ ╲
                  │  ╲
```

**Por qué importa tanto:** en un mecanismo de cuatro barras, $\omega_3$ suele salir
negativa y $\omega_4$ positiva. Si te equivocas de convención a la mitad del
problema, todo lo demás (aceleraciones, Coriolis, fuerzas) sale mal — y el error no
es visible hasta el final.

**Interpretación física del signo:** $\omega_3 = -0.396$ rad/s significa que el
eslabón 3 gira **en sentido horario** a 0.396 rad/s. No significa "hacia atrás" ni
"hacia abajo". Es solo el sentido de giro.

---

## 2. Vectores en el plano

Un vector en 2D tiene dos representaciones equivalentes. **Vas a saltar entre ellas
constantemente**, así que ten claras las conversiones.

### Forma polar → cartesiana

$$\mathbf{R} = R\angle\theta \quad\Longrightarrow\quad \mathbf{R} = \underbrace{R\cos\theta}_{R_x}\,\hat{\imath} + \underbrace{R\sin\theta}_{R_y}\,\hat{\jmath}$$

### Cartesiana → polar

$$R = \sqrt{R_x^2 + R_y^2} \qquad\qquad \theta = \operatorname{atan2}(R_y,\ R_x)$$

### Suma de vectores

Se suman componente a componente:

$$\mathbf{R}_1 + \mathbf{R}_2 = (R_{1x}+R_{2x})\,\hat{\imath} + (R_{1y}+R_{2y})\,\hat{\jmath}$$

Gráficamente es la regla del "cabeza con cola": pones el inicio del segundo vector
donde termina el primero, y el resultante va del inicio del primero al final del
segundo.

```
        B
        ↗ ╲
   R₂  ╱   ╲
      ╱     ↘ C
     A ─────→
        R₁          R₁ + R₂ = AC
```

### El concepto clave: **vector de posición relativa**

Si $A$ y $B$ son dos puntos, el vector **de $A$ hacia $B$** es:

$$\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$$

Se lee "**posición de B relativa a A**". La notación con diagonal es universal en
esta materia y **el orden importa**: $\mathbf{r}_{B/A} = -\mathbf{r}_{A/B}$.

> **Truco mnemotécnico:** el subíndice se lee de derecha a izquierda como "desde".
> $\mathbf{r}_{B/A}$ = "desde A hacia B".

**Cómo se usa en Mecanismos:** un eslabón rígido que va del punto $A$ al punto $B$
*es* el vector $\mathbf{r}_{B/A}$. Como el eslabón es rígido, $|\mathbf{r}_{B/A}|$
es **constante** — solo cambia su dirección. Esa es toda la restricción que impone
un eslabón, y de ahí sale toda la cinemática.

---

## 3. Producto punto y producto cruz

### Producto punto (escalar)

$$\mathbf{A}\cdot\mathbf{B} = A_xB_x + A_yB_y = |A||B|\cos\phi$$

Devuelve un **número**. Mide "cuánto apunta $\mathbf{A}$ en la dirección de
$\mathbf{B}$".

**Uso en Mecanismos:** calcular potencia ($P = \mathbf{F}\cdot\mathbf{v}$), y
determinar el ángulo entre dos eslabones.

### Producto cruz (vectorial)

En 3D:

$$\mathbf{A}\times\mathbf{B} = \begin{vmatrix}\hat{\imath} & \hat{\jmath} & \hat{k}\\ A_x & A_y & A_z\\ B_x & B_y & B_z\end{vmatrix}$$

**En el plano (que es todo lo que usarás)**, con $\boldsymbol{\omega} = \omega\hat{k}$
(perpendicular al plano) y $\mathbf{r} = r_x\hat{\imath} + r_y\hat{\jmath}$:

$$\boxed{\ \boldsymbol{\omega}\times\mathbf{r} = \omega\hat{k}\times(r_x\hat{\imath}+r_y\hat{\jmath}) = -\omega r_y\,\hat{\imath} + \omega r_x\,\hat{\jmath}\ }$$

usando $\hat{k}\times\hat{\imath}=\hat{\jmath}$ y $\hat{k}\times\hat{\jmath}=-\hat{\imath}$.

**Lee esto con calma, porque es LA operación de la materia:**

$$\omega\hat{k}\times(r_x, r_y) = \omega\,(-r_y,\ r_x)$$

es decir: **tomar $(r_x, r_y)$, rotarlo 90° CCW → $(-r_y, r_x)$, y escalarlo por $\omega$.**

Interpretación física: la velocidad de un punto que gira alrededor de un eje es
**perpendicular al radio** (rotado 90° en el sentido de $\omega$) y de magnitud
$\omega r$. Eso es exactamente lo que dice la fórmula.

```
        v = ω × r  (con ω > 0, CCW)
                ↑ v
                │
                │
         r      │
    O ──────────● P
    
    r apunta →  ⟹  v apunta ↑  (r rotado 90° CCW)
```

---

## 4. Números complejos como vectores

> **Esta es la herramienta más importante de toda la materia.** Si solo te llevas
> una cosa del capítulo 00, que sea esta sección.

### La idea

Un número complejo $z = x + jy$ se puede ver como un vector en el plano
(en ingeniería usamos $j$ en lugar de $i$, igual que en Análisis de circuitos).
Pero su forma **polar exponencial** es lo que lo hace mágico:

$$\boxed{\ \mathbf{R} = R\,e^{j\theta} = R(\cos\theta + j\sin\theta)\ }$$

- Parte real $= R\cos\theta$ = componente $x$
- Parte imaginaria $= R\sin\theta$ = componente $y$

Esto se llama **fórmula de Euler**. Es la misma que usaste en Análisis de circuitos
para fasores, y en Ecuaciones diferenciales para soluciones oscilatorias.

### ¿Por qué es tan útil aquí?

Porque **derivar es trivial**. Si un eslabón de longitud constante $R$ gira con
ángulo $\theta(t)$:

$$\frac{d}{dt}\left(R\,e^{j\theta}\right) = R\,e^{j\theta}\cdot j\frac{d\theta}{dt} = j\,R\,\omega\,e^{j\theta}$$

Y otra vez:

$$\frac{d^2}{dt^2}\left(R\,e^{j\theta}\right) = j R\alpha\, e^{j\theta} + j R\omega \cdot j\omega\, e^{j\theta} = \underbrace{jR\alpha e^{j\theta}}_{\text{tangencial}} \underbrace{-\,R\omega^2 e^{j\theta}}_{\text{normal}}$$

**Fíjate en lo que acaba de pasar:** en dos renglones obtuvimos la aceleración
tangencial y la aceleración centrípeta, con signos y direcciones correctos,
**sin dibujar nada**. Con vectores y productos cruz esto toma media página.

### El significado de multiplicar por $j$

$$j = e^{j\pi/2} \quad\Longrightarrow\quad j\cdot Re^{j\theta} = Re^{j(\theta + 90°)}$$

$$\boxed{\text{Multiplicar por } j \equiv \text{rotar } 90° \text{ en sentido CCW}}$$

Compáralo con la sección anterior: $\omega\hat{k}\times\mathbf{r}$ también era
"rotar 90° CCW y escalar". **Son la misma operación.** Los complejos solo la
escriben más corto.

| Operación | Notación vectorial | Notación compleja |
|---|---|---|
| Posición | $\mathbf{r} = r_x\hat{\imath} + r_y\hat{\jmath}$ | $Re^{j\theta}$ |
| Velocidad de punto girando | $\boldsymbol{\omega}\times\mathbf{r}$ | $jR\omega e^{j\theta}$ |
| Acel. tangencial | $\boldsymbol{\alpha}\times\mathbf{r}$ | $jR\alpha e^{j\theta}$ |
| Acel. normal | $-\omega^2\mathbf{r}$ | $-R\omega^2 e^{j\theta}$ |

### Separar en componentes

Una ecuación compleja $\;=0\;$ equivale a **dos ecuaciones reales**:

$$Ae^{j\theta_1} + Be^{j\theta_2} = 0 \quad\Longleftrightarrow\quad
\begin{cases}
A\cos\theta_1 + B\cos\theta_2 = 0 & \text{(parte real)}\\
A\sin\theta_1 + B\sin\theta_2 = 0 & \text{(parte imaginaria)}
\end{cases}$$

**Este es el paso que convierte geometría en álgebra**, y es literalmente el
procedimiento de los capítulos 02, 03 y 04.

### Formulario mínimo

$$e^{j\theta} = \cos\theta + j\sin\theta$$
$$j\,e^{j\theta} = -\sin\theta + j\cos\theta \quad\text{(¡memorízalo, se usa en cada derivada!)}$$
$$-e^{j\theta} = -\cos\theta - j\sin\theta$$
$$j^2 = -1$$

---

## 5. Trigonometría: leyes del seno y coseno

Para un triángulo con lados $a, b, c$ y ángulos $A, B, C$ opuestos:

```
              B
             ╱ ╲
          c ╱   ╲ a
           ╱     ╲
          ╱       ╲
         A─────────C
              b
```

### Ley de cosenos

$$c^2 = a^2 + b^2 - 2ab\cos C$$

Se usa **al revés** casi siempre, para despejar el ángulo:

$$\boxed{\ \cos C = \frac{a^2+b^2-c^2}{2ab}\ }$$

**Uso en Mecanismos:** es la forma más rápida de resolver la posición de un cuatro
barras (capítulo 02) y de calcular el ángulo de transmisión.

### Ley de senos

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$$

> ⚠️ **Trampa clásica:** la ley de senos es **ambigua** — $\sin(30°) = \sin(150°)$.
> Cuando despejas un ángulo con `asin`, siempre te da el valor entre −90° y +90°, y
> puede que el correcto sea el suplementario. **La ley de cosenos no tiene esta
> ambigüedad** (porque `acos` cubre 0° a 180°). Por eso en esta guía uso cosenos
> siempre que puedo. Úsala tú también.

### Identidades que sí vas a necesitar

$$\sin(A\pm B) = \sin A\cos B \pm \cos A\sin B$$
$$\cos(A\pm B) = \cos A\cos B \mp \sin A\sin B$$
$$\sin^2\theta + \cos^2\theta = 1$$
$$\sin(-\theta) = -\sin\theta \qquad \cos(-\theta) = \cos\theta$$

La identidad de suma de ángulos es la que aparece cuando simplificas los resultados
de velocidad — de ahí salen los $\sin(\theta_4 - \theta_2)$ del capítulo 03.

---

## 6. `atan2`

**Este es probablemente el error #1 en tareas de esta materia.**

### El problema

Considera dos vectores: $(3, 4)$ y $(-3, -4)$. Apuntan en direcciones **opuestas**
(uno a 53.1°, el otro a 233.1°). Pero:

$$\arctan\left(\frac{4}{3}\right) = 53.1° \qquad \arctan\left(\frac{-4}{-3}\right) = \arctan\left(\frac{4}{3}\right) = 53.1°$$

`atan` **da la misma respuesta para ambos**, porque al dividir se pierde el signo.
El error es de exactamente 180°.

### La solución

$$\theta = \operatorname{atan2}(y,\ x)$$

`atan2` recibe **los dos argumentos por separado**, así que conoce los signos de $x$
y de $y$ y puede determinar el cuadrante. Devuelve un ángulo en $(-180°, 180°]$.

> **Ojo con el orden:** es `atan2(y, x)` — **primero la $y$**. Es contraintuitivo,
> pero es así en Python, MATLAB, C, Excel (`ATAN2` en Excel es al revés: `ATAN2(x,y)`),
> y en calculadoras científicas con función `R→P`.

### Ejemplo real de esta guía

En el capítulo 02 calculamos la dirección del vector de $O_4$ hacia $A$, donde
$A - O_4 = (-80,\ 34.641)$:

$$\gamma = \operatorname{atan2}(34.641,\ -80) = 156.59° \quad\checkmark$$
$$\arctan\!\left(\frac{34.641}{-80}\right) = -23.41° \quad\text{✗ (error de 180°)}$$

Si usas `atan`, tu mecanismo queda espejeado y todo lo demás está mal.

### Si tu calculadora no tiene `atan2`

Usa `atan` y **corrige a mano** con el cuadrante:

| Signo de $x$ | Signo de $y$ | Cuadrante | Corrección |
|---|---|---|---|
| $+$ | $+$ | I | $\theta = \arctan(y/x)$ |
| $-$ | $+$ | II | $\theta = \arctan(y/x) + 180°$ |
| $-$ | $-$ | III | $\theta = \arctan(y/x) + 180°$ |
| $+$ | $-$ | IV | $\theta = \arctan(y/x)$ (o $+360°$) |

**Regla corta: si $x < 0$, súmale 180°.**

---

## 7. Derivadas: la regla de la cadena es todo

De Cálculo diferencial sabes que la derivada mide razón de cambio. Aquí, la
variable independiente es **el tiempo** $t$, y usamos la notación de punto:

$$\dot{\theta} = \frac{d\theta}{dt} = \omega \qquad\qquad \ddot{\theta} = \frac{d^2\theta}{dt^2} = \alpha$$

### La regla de la cadena, que es el 90% del trabajo

Si $f$ depende de $\theta$, y $\theta$ depende de $t$:

$$\frac{d}{dt}f(\theta) = \frac{df}{d\theta}\cdot\frac{d\theta}{dt} = f'(\theta)\,\omega$$

**Ejemplos que vas a usar literalmente en cada problema:**

$$\frac{d}{dt}\cos\theta = -\sin\theta\cdot\omega$$
$$\frac{d}{dt}\sin\theta = \cos\theta\cdot\omega$$
$$\frac{d}{dt}e^{j\theta} = j\,\omega\,e^{j\theta}$$

### La segunda derivada: regla del producto

$$\frac{d}{dt}\left(-\sin\theta\cdot\omega\right) = -\cos\theta\cdot\omega^2 - \sin\theta\cdot\alpha$$

**Fíjate:** aparece $\omega^2$. **De ahí sale la aceleración centrípeta.** No es un
concepto adicional que hay que memorizar — es simplemente lo que produce la regla
del producto cuando derivas dos veces algo que gira.

### Por qué esto importa conceptualmente

En el capítulo 06 (levas) vas a ver una distinción sutil pero crítica:

$$\underbrace{\frac{ds}{d\theta}}_{\text{geometría de la leva, mm/rad}} \quad\text{vs}\quad \underbrace{\frac{ds}{dt} = \frac{ds}{d\theta}\cdot\omega}_{\text{velocidad real, mm/s}}$$

La primera **solo depende de la forma de la leva**. La segunda depende de qué tan
rápido la giras. **Confundirlas es el error clásico del capítulo de levas.**

### Derivación implícita

Si tienes una ecuación como $a\cos\theta_2 + b\cos\theta_3 - c\cos\theta_4 - d = 0$,
donde $\theta_3$ y $\theta_4$ dependen implícitamente de $\theta_2$, derivas
**término a término respecto a $t$**, tratando cada $\theta_i$ como función de $t$:

$$-a\sin\theta_2\,\omega_2 - b\sin\theta_3\,\omega_3 + c\sin\theta_4\,\omega_4 = 0$$

Nota que $d$ es constante → su derivada es 0, y las longitudes $a, b, c$ también son
constantes (eslabones rígidos). **Este es exactamente el paso del capítulo 03.**

---

## 8. Sistemas lineales y regla de Cramer

De Álgebra lineal. Un sistema de dos ecuaciones con dos incógnitas:

$$\begin{cases} m_{11}x_1 + m_{12}x_2 = b_1\\ m_{21}x_1 + m_{22}x_2 = b_2\end{cases}
\quad\Longleftrightarrow\quad
\begin{bmatrix} m_{11} & m_{12}\\ m_{21} & m_{22}\end{bmatrix}\begin{Bmatrix}x_1\\x_2\end{Bmatrix} = \begin{Bmatrix}b_1\\b_2\end{Bmatrix}$$

### Regla de Cramer

$$\Delta = m_{11}m_{22} - m_{12}m_{21}$$

$$x_1 = \frac{1}{\Delta}\begin{vmatrix}b_1 & m_{12}\\ b_2 & m_{22}\end{vmatrix} = \frac{b_1m_{22} - m_{12}b_2}{\Delta}
\qquad
x_2 = \frac{1}{\Delta}\begin{vmatrix}m_{11} & b_1\\ m_{21} & b_2\end{vmatrix} = \frac{m_{11}b_2 - b_1m_{21}}{\Delta}$$

(Sustituyes la columna correspondiente a la incógnita por el vector $\{b\}$.)

### Por qué esto es más que un truco de cálculo

**Todo el análisis de velocidad y aceleración de un cuatro barras se reduce a
resolver el mismo sistema $2\times 2$ dos veces**, con la *misma* matriz $[M]$ y
diferente lado derecho:

$$[M]\begin{Bmatrix}\omega_3\\\omega_4\end{Bmatrix} = \{b_{\text{vel}}\} \qquad\qquad [M]\begin{Bmatrix}\alpha_3\\\alpha_4\end{Bmatrix} = \{b_{\text{acel}}\}$$

Y hay un resultado precioso: para el cuatro barras,

$$\Delta = bc\,\sin(\theta_3 - \theta_4)$$

**Cuando $\theta_3 = \theta_4$** (acoplador y balancín colineales), $\Delta = 0$ →
el sistema **no tiene solución única**. Eso es exactamente una **posición de
agarrotamiento (toggle)**. La singularidad matemática *es* la singularidad física.

> Esto es lo mismo que en robótica se llama **singularidad del jacobiano**. Cuando
> lleves Robótica el próximo semestre, ya lo vas a haber visto aquí.

---

## 9. Estática

Repaso de 3er semestre, pero con el enfoque que necesitas aquí.

### Diagrama de cuerpo libre (DCL)

Aíslas **un eslabón**, dibujas **todas** las fuerzas y pares que actúan sobre él:

- Fuerzas de los pasadores (juntas) — **desconocidas en magnitud y dirección**, se
  descomponen en $F_x$ y $F_y$
- Fuerzas externas conocidas
- Peso (si es relevante)
- Pares aplicados (motor, carga)

**Convención de subíndices en Mecanismos:** $\mathbf{F}_{12}$ es "la fuerza que el
eslabón 1 ejerce **sobre** el eslabón 2". Por tercera ley de Newton:

$$\mathbf{F}_{12} = -\mathbf{F}_{21}$$

### Las tres ecuaciones (equilibrio plano)

$$\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M_O = 0$$

El momento se puede tomar **respecto a cualquier punto**. Elige el punto donde
concurran más incógnitas — así desaparecen de la ecuación de momentos.

### Momento de una fuerza

$$M = \mathbf{r}\times\mathbf{F} \quad\Longrightarrow\quad \text{en 2D:}\quad M_z = r_xF_y - r_yF_x$$

donde $\mathbf{r}$ va **del punto pivote al punto de aplicación de la fuerza**.
Positivo = CCW.

### Dos casos especiales que ahorran muchísimo trabajo

**Miembro de dos fuerzas:** un eslabón con fuerzas aplicadas en solo dos puntos (y
sin par aplicado). Entonces las dos fuerzas son **iguales, opuestas y colineales
con la línea que une los dos puntos**.

```
    A ●━━━━━━━━━━━━━━━● B
      ↖               ↘
       F              F     ← la fuerza va A LO LARGO de AB
```

**El acoplador de un cuatro barras sin carga es un miembro de dos fuerzas.** Esto
reduce enormemente el análisis estático.

**Miembro de tres fuerzas:** las tres líneas de acción **concurren en un punto**.
Muy útil para resolver gráficamente.

---

## 10. Dinámica: cinemática del cuerpo rígido

Esto es 4° semestre, y es **la base directa del capítulo 03 y 04**.

### La idea fundamental

Un cuerpo rígido en el plano tiene 3 GDL: se traslada ($x$, $y$) y rota ($\theta$).
Cualquier movimiento se descompone en **traslación + rotación**.

### Ecuación de velocidades

Para dos puntos $A$ y $B$ **del mismo cuerpo rígido**:

$$\boxed{\ \mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}_{B/A}\ }$$

**Traducción:** "la velocidad de B = la velocidad de A + lo que B se mueve *por
girar alrededor de A*".

El término $\boldsymbol{\omega}\times\mathbf{r}_{B/A}$ se escribe también
$\mathbf{v}_{B/A}$ y tiene:
- **magnitud** $\omega\cdot|AB|$
- **dirección perpendicular a $AB$**, en el sentido de $\omega$

> **⚠️ Restricción crítica:** esta fórmula **solo aplica si A y B pertenecen al
> mismo cuerpo rígido**. Si están en cuerpos distintos que deslizan uno sobre otro,
> necesitas la ecuación de movimiento relativo (siguiente).

### Ecuación de aceleraciones

Derivando la anterior:

$$\boxed{\ \mathbf{a}_B = \mathbf{a}_A + \underbrace{\boldsymbol{\alpha}\times\mathbf{r}_{B/A}}_{\text{tangencial}} \underbrace{-\ \omega^2\mathbf{r}_{B/A}}_{\text{normal}}\ }$$

- **Tangencial** $\mathbf{a}^t_{B/A}$: magnitud $\alpha\cdot|AB|$, perpendicular a $AB$
- **Normal** $\mathbf{a}^n_{B/A}$: magnitud $\omega^2|AB|$, **siempre apuntando de
  $B$ hacia $A$** (hacia el centro de giro)

```
                    a^t = α·r  (⊥ a AB)
                        ↑
                        │
        A ●─────────────● B
                        │
                        ↓ ... no: a^n apunta de B HACIA A:
        A ●←────────────● B
              a^n = ω²r
```

> **La aceleración normal existe aunque $\alpha = 0$.** Un eslabón girando a
> velocidad constante **sí tiene aceleración** (centrípeta), porque la *dirección*
> de la velocidad cambia. Este es un error conceptual muy común.

### Marcos rotatorios y Coriolis

Cuando un punto **desliza sobre un eslabón que a su vez rota** (mecanismos de
retorno rápido, correderas sobre balancines), la fórmula anterior **no sirve**.
Necesitas:

$$\mathbf{a}_P = \mathbf{a}_{P'} + \mathbf{a}_{\text{rel}} + \underbrace{2\,\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}}_{\text{Coriolis}}$$

donde $P'$ es el punto del eslabón rotatorio que en ese instante coincide con $P$.

El término de Coriolis se explica a fondo en el
[capítulo 04](04-aceleracion.md#7-aceleración-de-coriolis). Por ahora, quédate con:
**si hay deslizamiento sobre algo que gira, hay Coriolis.**

### Segunda ley de Newton para cuerpo rígido

$$\sum\mathbf{F} = m\,\mathbf{a}_G \qquad\qquad \sum M_G = I_G\,\alpha$$

donde $G$ es el **centro de masa**. Si tomas momentos respecto a $G$, la ecuación es
simple. Respecto a cualquier otro punto aparecen términos extra.

---

## 11. Momento de inercia

$$I_G = \int r^2\,dm \qquad [\text{kg}\cdot\text{m}^2]$$

Mide "qué tan difícil es cambiar la velocidad angular". Es el análogo rotacional de
la masa.

### Valores comunes

| Cuerpo | $I_G$ |
|---|---|
| Barra delgada de largo $L$, respecto al centro | $\dfrac{1}{12}mL^2$ |
| Barra delgada, respecto a un extremo | $\dfrac{1}{3}mL^2$ |
| Disco/cilindro macizo de radio $R$ | $\dfrac{1}{2}mR^2$ |
| Anillo delgado de radio $R$ | $mR^2$ |
| Rectángulo $b\times h$, respecto al centro | $\dfrac{1}{12}m(b^2+h^2)$ |

### Teorema de ejes paralelos

$$I_O = I_G + m\,d^2$$

donde $d$ es la distancia de $G$ al nuevo eje $O$. Se usa mucho en el capítulo 05.

### Radio de giro

$$k = \sqrt{\frac{I}{m}} \quad\Longrightarrow\quad I = mk^2$$

Muchos problemas dan $k$ en lugar de $I$ (y SolidWorks te lo reporta así).

---

## 12. Chequeo de unidades

**Haz esto siempre antes de entregar.** Detecta más errores que revisar el álgebra.

| Cantidad | SI | Nota |
|---|---|---|
| Longitud | m o mm | **Sé consistente**. Si trabajas en mm, la velocidad sale en mm/s |
| Ángulo | rad | **En todas las fórmulas.** Los grados son solo para leer |
| $\omega$ | rad/s | |
| $\alpha$ | rad/s² | |
| $v$ | m/s | $v = \omega r$ → (rad/s)(m) = m/s ✓ (el radián es adimensional) |
| $a$ | m/s² | |
| Fuerza | N | |
| Par | N·m | |

### Conversiones que vas a usar

$$1\ \text{rpm} = \frac{2\pi}{60}\ \text{rad/s} \approx 0.10472\ \text{rad/s}$$
$$\omega\,[\text{rad/s}] = \frac{\pi\,n}{30}\ \text{con } n \text{ en rpm}$$
$$1° = \frac{\pi}{180}\ \text{rad} \approx 0.017453\ \text{rad}$$

> **Error letal, muy común:** dejar la calculadora en grados y evaluar
> $s = h[\theta/\beta - \sin(2\pi\theta/\beta)/2\pi]$. Los argumentos de las
> funciones trigonométricas en fórmulas de levas están **en radianes**. Ponla en
> RAD y déjala ahí toda la materia.

### Prueba de sensatez rápida

Antes de entregar, pregúntate: *¿la magnitud tiene sentido?*

- Si $\omega_2 = 10$ rad/s y $a = 40$ mm, entonces $v_A = 400$ mm/s = 0.4 m/s.
  Razonable.
- $|a_A| = a\omega_2^2 = 40 \times 100 = 4000$ mm/s² = 4 m/s². Menos de 1 g.
  Razonable.
- Si te sale $\omega_4 = 5000$ rad/s con $\omega_2 = 10$ rad/s, **algo está mal**:
  un cuatro barras normal no amplifica 500 veces (salvo cerca de un toggle).

---

## Checklist antes de pasar al capítulo 01

- [ ] Sé que todos los ángulos van desde $+x$, CCW positivo
- [ ] Puedo convertir polar ↔ cartesiana sin pensarlo
- [ ] Entiendo que $\boldsymbol{\omega}\times\mathbf{r}$ = "rotar $\mathbf{r}$ 90° y escalar por $\omega$"
- [ ] Sé que $\frac{d}{dt}(Re^{j\theta}) = jR\omega e^{j\theta}$ y qué significa el $j$
- [ ] Sé separar una ecuación compleja en parte real e imaginaria
- [ ] Uso `atan2(y, x)`, nunca `atan(y/x)`
- [ ] Sé que $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}_{B/A}$ **solo vale dentro del mismo cuerpo rígido**
- [ ] Sé que la aceleración normal existe aunque $\alpha = 0$
- [ ] Mi calculadora está en **radianes**

---

**Siguiente:** [01 — Fundamentos y movilidad](01-fundamentos.md)
