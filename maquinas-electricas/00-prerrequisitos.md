# Módulo 0 — Prerrequisitos, reexplicados desde cero

> **No saltes este módulo.** En Máquinas Eléctricas casi nadie reprueba por no entender un
> motor: reprueban por equivocarse con un $\sqrt{3}$, por confundir valor pico con eficaz, o
> por no saber de dónde salió un $\cos\varphi$. Aquí está todo eso resuelto.

**Contenido**

- [§0.1 Señales senoidales, valor eficaz y fasores](#01-señales-senoidales-valor-eficaz-y-fasores)
- [§0.2 Potencia en corriente alterna](#02-potencia-en-corriente-alterna)
- [§0.3 Sistemas trifásicos](#03-sistemas-trifásicos)
- [§0.4 Magnetismo desde cero](#04-magnetismo-desde-cero)
- [§0.5 Mecánica rotacional](#05-mecánica-rotacional)
- [§0.6 El sistema por unidad (p.u.)](#06-el-sistema-por-unidad-pu)
- [§0.7 Autoevaluación](#07-autoevaluación-del-módulo-0)

---

## 0.1 Señales senoidales, valor eficaz y fasores

### 0.1.1 Por qué todo es senoidal

Un generador eléctrico tiene una bobina girando dentro de un campo magnético. La proyección
de un movimiento circular uniforme sobre un eje **es** una senoide. Por eso la electricidad
del mundo entero es senoidal: no es una elección de diseño, es geometría del movimiento
rotatorio.

Una señal senoidal se escribe:

```math
v(t) = V_m\cos(\omega t + \theta)
```

| Símbolo | Nombre | Unidad | Significado físico |
|---|---|---|---|
| $V_m$ | amplitud o valor pico | V | el valor máximo que alcanza |
| $\omega$ | frecuencia angular | rad/s | qué tan rápido gira el "vector" que genera la senoide |
| $f$ | frecuencia | Hz (1/s) | ciclos completos por segundo |
| $T$ | periodo | s | duración de un ciclo |
| $\theta$ | ángulo de fase | rad o ° | dónde arranca la senoide en $t=0$ |

Relaciones que debes tener memorizadas:

```math
\omega = 2\pi f \qquad\qquad T=\frac{1}{f}
```

**En México $f = 60$ Hz**, por lo tanto $\omega = 2\pi(60) = 376.99 \approx 377$ rad/s.
En Europa y buena parte de Sudamérica $f=50$ Hz, y entonces $\omega = 314.16$ rad/s.

> 🔴 **Error clásico:** usar 377 rad/s en un problema que dice 50 Hz. Siempre verifica la
> frecuencia del enunciado. En transformadores y motores la frecuencia cambia el resultado
> de forma dramática (§2.3 y §5.2).

### 0.1.2 Valor eficaz (RMS): por qué 127 V y no 180 V

Si mides el contacto de tu casa con un multímetro dice ~127 V. Si lo ves en un osciloscopio,
la senoide llega hasta ±180 V. **Ambos son correctos**: el multímetro mide el valor
**eficaz** (RMS, *root mean square*).

**Definición física:** el valor eficaz de una señal alterna es el valor de CD que produciría
**la misma disipación de calor** en una resistencia.

📐 **De dónde sale el $\sqrt{2}$**

La potencia instantánea en una resistencia es $p(t) = v(t)^2/R$. La potencia media en un
ciclo es:

```math
P_{prom} = \frac{1}{T}\int_0^T \frac{V_m^2\cos^2(\omega t)}{R}\,dt
```

Usando la identidad $\cos^2 x = \tfrac{1}{2}(1+\cos 2x)$, la parte con $\cos 2x$ integra
cero en un ciclo completo, así que queda:

```math
P_{prom} = \frac{V_m^2}{2R}
```

Si comparamos con una fuente de CD que da la misma potencia, $P = V_{CD}^2/R$, entonces:

```math
\frac{V_{CD}^2}{R}=\frac{V_m^2}{2R}
\qquad\Longrightarrow\qquad
V_{CD}=\frac{V_m}{\sqrt2}
```

Ese es el valor eficaz. Por eso:

```math
\boxed{\;V_{rms}=\frac{V_m}{\sqrt2}=0.7071\,V_m
\qquad
I_{rms}=\frac{I_m}{\sqrt2}\;}
```

Verificación: $127 \times \sqrt{2} = 179.6$ V pico. ✔

> ⚠️ **El $1/\sqrt2$ solo vale para senoides puras.** Para una onda cuadrada
> $V_{rms}=V_m$; para triangular $V_{rms}=V_m/\sqrt3$. En §6 (drivers PWM) esto importa.

**Regla operativa para esta materia:** **todo dato de una máquina eléctrica está en valor
eficaz**, salvo que diga explícitamente "pico". Placas de datos, voltajes nominales,
corrientes nominales: todos RMS.

### 0.1.3 Fasores: convertir cálculo en álgebra

Trabajar con $v(t)=V_m\cos(\omega t+\theta)$ obliga a resolver ecuaciones diferenciales para
cada circuito. El **fasor** es un truco que convierte esas ecuaciones diferenciales en
simple álgebra de números complejos.

**La idea:** si todas las señales del circuito tienen la **misma frecuencia** (y en una
máquina en régimen permanente la tienen), entonces $\omega$ no aporta información nueva.
Basta guardar **amplitud** y **fase**:

```math
v(t)=V_m\cos(\omega t+\theta)
\qquad\longleftrightarrow\qquad
\mathbf{V}=V_{rms}\angle\theta
```

Un fasor es un vector giratorio "congelado". Su longitud es el valor eficaz y su ángulo es
el desfase.

**Las dos formas de escribirlo (y cuándo usar cada una):**

| Forma | Escritura | Úsala para |
|---|---|---|
| Polar | $V\angle\theta$ | **multiplicar y dividir** (magnitudes se multiplican, ángulos se suman) |
| Rectangular | $a+jb$ | **sumar y restar** (parte real con parte real, imaginaria con imaginaria) |

Conversión:

```math
a = V\cos\theta,\qquad b = V\sin\theta
```

```math
V=\sqrt{a^2+b^2},\qquad \theta=\text{atan2}(b,\,a)
```

> 🔴 **Error clásico:** sumar magnitudes de fasores directamente.
> $100\angle 0^\circ + 100\angle 90^\circ \neq 200$. Es $100+j100 = 141.4\angle45^\circ$.
> En el circuito equivalente del transformador (§2.4) y del motor de inducción (§5.4) este
> error te cambia todo el resultado.

**Usa `atan2`, no `arctan`:** si calculas $\theta = \arctan(b/a)$ con calculadora, para
$a<0$ te da un ángulo equivocado por 180°. Ejemplo: $-3-j4$ está en el tercer cuadrante
($233.13^\circ$, o equivalentemente $-126.87^\circ$), pero
$\arctan(-4/-3)=\arctan(1.333)=53.13^\circ$, que es el primer cuadrante.
**Siempre dibuja el fasor mentalmente para verificar el cuadrante.**

### 0.1.4 Impedancia: la resistencia generalizada

En CD solo hay resistencia. En CA, bobinas y capacitores también "estorban" al paso de la
corriente, pero además **desfasan**. La impedancia $\mathbf{Z}$ captura ambas cosas en un
solo número complejo:

```math
\boxed{\;\mathbf{V}=\mathbf{I}\,\mathbf{Z}\;}
\qquad\text{(Ley de Ohm fasorial)}
```

| Elemento | Impedancia | Magnitud | Ángulo | Qué le hace a la corriente |
|---|---|---|---|---|
| Resistencia $R$ | $\mathbf{Z}_R = R$ | $R$ | $0^\circ$ | en fase con el voltaje |
| Inductor $L$ | $\mathbf{Z}_L = j\omega L = jX_L$ | $\omega L$ | $+90^\circ$ | la corriente **atrasa** 90° |
| Capacitor $C$ | $\mathbf{Z}_C = 1/(j\omega C)=-jX_C$ | $1/(\omega C)$ | $-90^\circ$ | la corriente **adelanta** 90° |

**Regla mnemotécnica (ELI the ICE man):**

- **ELI**: en un inductor (**L**), el voltaje (**E**) va antes que la corriente (**I**).
- **ICE**: en un capacitor (**C**), la corriente (**I**) va antes que el voltaje (**E**).

**Nombres que vas a ver constantemente:**

- $X$ = **reactancia** [Ω] — la parte imaginaria de $\mathbf{Z}$.
- $\mathbf{Z} = R+jX$, con módulo $\lvert Z\rvert=\sqrt{R^2+X^2}$ y ángulo $\theta_Z=\arctan(X/R)$.
- $\mathbf{Y}=1/\mathbf{Z} = G+jB$ = **admitancia** [S, siemens]; $G$ = conductancia, $B$ = susceptancia.

> 🔴 **Trampa:** $G \neq 1/R$ cuando hay reactancia. Si $\mathbf{Z} = R+jX$, entonces
>
> ```math
> \mathbf{Y} = \frac{R}{R^2+X^2} - j\,\frac{X}{R^2+X^2}
> \qquad\text{o sea}\qquad
> G = \frac{R}{R^2+X^2}
> ```
>
> Esto aparece **literalmente** en la prueba de circuito abierto del transformador (§2.6).

### 0.1.5 Por qué las máquinas son fuertemente inductivas

Toda máquina eléctrica tiene bobinas alrededor de hierro. Eso es inductancia grande. Por lo
tanto:

- La corriente **siempre atrasa** al voltaje en un motor (factor de potencia atrasado).
- Un motor de inducción típico tiene $\cos\varphi \approx 0.8$ a $0.88$ a plena carga, y
  puede caer a $0.2$ en vacío.
- Esto tiene consecuencias económicas reales: **CFE cobra multa por bajo factor de
  potencia**. De ahí que §2 y §4 dediquen espacio a la corrección de FP.

---

## 0.2 Potencia en corriente alterna

### 0.2.1 El problema: la potencia oscila

En CA, tanto $v$ como $i$ cambian a cada instante, así que la potencia instantánea
$p(t)=v(t)\,i(t)$ también.

📐 Con $v(t)=V_m\cos\omega t$ e $i(t)=I_m\cos(\omega t-\varphi)$, y usando
$\cos A\cos B = \tfrac12[\cos(A-B)+\cos(A+B)]$:

```math
p(t)=\underbrace{\frac{V_mI_m}{2}\cos\varphi}_{\text{constante}}
\;+\;
\underbrace{\frac{V_mI_m}{2}\cos(2\omega t-\varphi)}_{\text{oscila al doble de frecuencia, promedio cero}}
```

**Tres conclusiones directas de esta ecuación:**

1. Solo el primer término entrega energía neta: $P = V_{rms}I_{rms}\cos\varphi$.
2. El segundo término va y viene entre fuente y carga: **no hace trabajo, pero sí ocupa el
   cable**. Ese es el origen de la potencia reactiva.
3. La potencia pulsa al **doble** de la frecuencia de línea (120 Hz en México). Por eso un
   transformador zumba a 120 Hz, no a 60 Hz. 🔧

### 0.2.2 Las tres potencias

| Potencia | Símbolo | Fórmula | Unidad | Significado |
|---|---|---|---|---|
| **Activa / real** | $P$ | $VI\cos\varphi$ | W (watt) | **La que hace trabajo:** mueve el eje, calienta, ilumina. Es la que te cobran en kWh. |
| **Reactiva** | $Q$ | $VI\sin\varphi$ | VAR | La que va y viene para **crear y sostener el campo magnético**. Promedio cero, pero necesaria. |
| **Aparente** | $S$ | $VI$ | VA | El producto bruto voltaje × corriente. **Es la que dimensiona el equipo** (por eso los transformadores se venden en kVA). |

Se relacionan con el **triángulo de potencias** (es un triángulo rectángulo):

```math
S^2=P^2+Q^2
\qquad\qquad
\boxed{\;\mathbf{S}=P+jQ=\mathbf{V}\,\mathbf{I}^{*}\;}
```

```
                    ╱|
                  ╱  |
             S  ╱    |  Q  (reactiva, VAR)
              ╱      |
            ╱ φ      |
          ╱__________|
              P  (activa, W)
```

> 🔴 **El asterisco de $\mathbf{I}^{*}$ (conjugado) NO es opcional.** Si calculas
> $\mathbf{S}=\mathbf{V}\mathbf{I}$ sin conjugar, el signo de $Q$ te sale al revés y vas a
> decir que un motor entrega reactivos en lugar de consumirlos. Conjugar significa cambiar
> el signo del ángulo: $(10\angle{-30^\circ})^{*}=10\angle{+30^\circ}$.

### 0.2.3 Factor de potencia

```math
\boxed{\;\text{fp}=\cos\varphi = \frac{P}{S}\;}
```

donde $\varphi = \theta_V - \theta_I$ es el ángulo entre voltaje y corriente (**y también es
el ángulo de la impedancia de la carga**).

| Tipo de carga | Corriente respecto al voltaje | Signo de $Q$ | Nombre del fp | Ejemplo |
|---|---|---|---|---|
| Inductiva ($X_L$) | **atrasa** | $Q>0$ (consume) | **atrasado** (*lagging*) | motor, transformador, balastro |
| Resistiva | en fase | $Q=0$ | **unitario** | resistencia, calefactor, foco incandescente |
| Capacitiva ($X_C$) | **adelanta** | $Q<0$ (entrega) | **adelantado** (*leading*) | banco de capacitores, motor síncrono sobreexcitado |

> 🔴 **Error clásico brutal:** decir "fp = 0.8" sin especificar atrasado o adelantado.
> $\cos\varphi$ es igual para $+36.87^\circ$ y $-36.87^\circ$, así que la información se
> pierde. **En el examen, un fp sin la palabra "atrasado/adelantado" es una respuesta
> incompleta.**

### 0.2.4 Corrección del factor de potencia

Aparece en las unidades 2, 4 y 5. Vale la pena entenderla bien desde aquí.

**Por qué importa (con números):** una carga de 1920 W a 240 V.

| Factor de potencia | $S = P/\text{fp}$ | $I = S/V$ |
|---|---|---|
| 0.80 | 2400 VA | **10.00 A** |
| 0.95 | 2021 VA | **8.42 A** |

**Misma potencia útil, 16 % menos corriente.** Menos corriente = cables más delgados, menos
pérdidas $I^2R$, transformador más chico, y sin multa de CFE.

**Cómo se hace:** se conecta un capacitor **en paralelo** con la carga. El capacitor entrega
$Q$ negativa que cancela parte de la $Q$ positiva del motor. La $P$ no cambia.

**Procedimiento (memorízalo, es de examen):**

1. $\varphi_1=\arccos(\text{fp}_1)$ y $Q_1=P\tan\varphi_1$
2. $\varphi_2=\arccos(\text{fp}_2)$ y $Q_2=P\tan\varphi_2$
3. $Q_C=Q_1-Q_2$ ← lo que debe aportar el capacitor
4. $C=\dfrac{Q_C}{\omega V^2}$, con $V$ eficaz **a través del capacitor**

**Ejemplo 0.1** — Corregir la carga anterior de fp 0.80 atrasado a 0.95 atrasado.
Datos: $P=1920$ W, $V=240$ V, $f=60$ Hz.

```math
\varphi_1=\arccos 0.80=36.87^\circ
\;\Longrightarrow\;
Q_1=1920\tan(36.87^\circ)=1440\ \text{VAR}
```

```math
\varphi_2=\arccos 0.95=18.19^\circ
\;\Longrightarrow\;
Q_2=1920\tan(18.19^\circ)=631.1\ \text{VAR}
```

```math
Q_C=1440-631.1=808.9\ \text{VAR}
```

```math
C=\frac{808.9}{(377)(240)^2}=\frac{808.9}{2.172\times10^{7}}
=3.73\times10^{-5}\ \text{F}=\mathbf{37.3\ \mu F}
```

> 💡 Fíjate que corregimos a **0.95 y no a 1.0**. Sobre-corregir vuelve la carga capacitiva,
> lo que causa **sobrevoltajes** y puede resonar con la inductancia de la red. En la práctica
> se corrige a 0.92–0.95.

### 0.2.5 Medición de potencia: el wattímetro

Un wattímetro tiene **dos bobinas**: una de corriente (en serie, baja impedancia) y una de
voltaje (en paralelo, alta impedancia). Su lectura es:

```math
W = V\,I\cos\varphi
```

es decir, **mide potencia activa directamente**, no $V\times I$. Esto se conecta con lo que
viste en Metrología, y es exactamente lo que se usa en las pruebas de vacío y cortocircuito
del transformador (§2.6).

---

## 0.3 Sistemas trifásicos

### 0.3.1 Por qué tres fases y no una

Tres razones, todas importantes en esta materia:

1. **Potencia constante.** En monofásico, $p(t)$ pulsa entre 0 y su máximo. En trifásico
   balanceado, las tres pulsaciones se suman y dan una **constante**. Resultado: un motor
   trifásico no vibra por pulsación de par; uno monofásico sí.
2. **Campo magnético giratorio "gratis".** Tres bobinas a 120° eléctricos y físicos producen
   un campo que gira solo (§4.3). Esto es lo que hace posible el motor de inducción, la
   máquina más importante de la industria.
3. **Menos cobre.** Transmitir la misma potencia requiere ~25 % menos material conductor.

📐 **Demostración de la potencia constante**

```math
p(t)=V_mI_m\big[\cos\omega t\cos(\omega t-\varphi)
+\cos(\omega t-120^\circ)\cos(\omega t-120^\circ-\varphi)
+\cos(\omega t+120^\circ)\cos(\omega t+120^\circ-\varphi)\big]
```

Cada término da $\tfrac12 V_mI_m[\cos\varphi+\cos(2\omega t - \varphi + k)]$. Los tres
términos oscilantes quedan separados 240° entre sí (porque $2\times120^\circ=240^\circ$), y
**tres fasores iguales separados 120° suman cero**. Queda:

```math
p(t)=\tfrac{3}{2}V_mI_m\cos\varphi = 3V_{rms}I_{rms}\cos\varphi = \text{constante}
```

### 0.3.2 Las dos conexiones

**Conexión estrella (Y, *wye*):** los tres devanados se unen en un punto común (**neutro**).

**Conexión delta (Δ, triángulo):** los tres devanados se conectan en serie formando un lazo
cerrado. **No hay neutro.**

**Definiciones (aquí es donde todos se equivocan):**

- **Voltaje de fase** $V_\phi$: el voltaje **a través de un devanado**.
- **Voltaje de línea** $V_L$: el voltaje **entre dos conductores de línea**.
- **Corriente de fase** $I_\phi$: la que circula **por un devanado**.
- **Corriente de línea** $I_L$: la que circula **por un conductor de la línea**.

| | Estrella (Y) | Delta (Δ) |
|---|---|---|
| Voltaje | $V_L=\sqrt3\,V_\phi$ | $V_L=V_\phi$ |
| Corriente | $I_L=I_\phi$ | $I_L=\sqrt3\,I_\phi$ |
| Desfase | $V_L$ adelanta 30° a $V_\phi$ | $I_L$ atrasa 30° a $I_\phi$ |
| Neutro | sí | no |

**Regla para no olvidarlo nunca:**

> En **Y** el voltaje se multiplica por $\sqrt3$ (**Y** de "**V**oltaje": ambas letras son
> "picudas"). En **Δ** la corriente se multiplica por $\sqrt3$.
> En ambos casos, **lo de línea es mayor o igual que lo de fase.** Si te sale menor, te
> equivocaste de sentido.

📐 **De dónde sale el $\sqrt3$**

En Y, $\mathbf V_{AB} = \mathbf V_{AN}-\mathbf V_{BN}$. Con $\mathbf V_{AN}=V_\phi\angle0^\circ$
y $\mathbf V_{BN}=V_\phi\angle{-120^\circ}$:

```math
\mathbf V_{AB}=V_\phi\big(1\angle0^\circ - 1\angle{-120^\circ}\big)
= V_\phi\big[(1+0.5) + j(0+0.866)\big] = V_\phi(1.5+j0.866)
```

```math
\lvert \mathbf V_{AB}\rvert = V_\phi\sqrt{1.5^2+0.866^2}=V_\phi\sqrt{3}=1.732\,V_\phi
\qquad\text{con ángulo } 30^\circ
```

Es geometría pura: el triángulo isósceles con ángulo de 120° tiene base $\sqrt3$ veces el lado.

### 0.3.3 Potencia trifásica

```math
\boxed{\;P_{3\phi}=3V_\phi I_\phi\cos\varphi=\sqrt3\,V_LI_L\cos\varphi\;}
```

```math
Q_{3\phi}=\sqrt3\,V_LI_L\sin\varphi
\qquad\qquad
S_{3\phi}=\sqrt3\,V_LI_L
```

**La fórmula con $\sqrt3$ vale para Y y para Δ por igual.** Es la ventaja de usar cantidades
de línea: no tienes que saber la conexión.

> 🔴 **Error clásico #1 de toda la materia:** en la fórmula $\sqrt3\,V_LI_L\cos\varphi$, el
> ángulo $\varphi$ es el **ángulo de la impedancia de fase** (entre $V_\phi$ e $I_\phi$),
> **NO** el ángulo entre $V_L$ e $I_L$. El $\sqrt3$ ya se comió los 30° de desfase entre
> línea y fase. Si le restas 30° otra vez, mal.

**Ejemplo 0.2** — Carga trifásica balanceada en Y, $V_L=220$ V, con impedancia de fase
$\mathbf Z_\phi=10\angle30^\circ\ \Omega$. Halla corrientes y potencias.

```math
V_\phi=\frac{220}{\sqrt3}=127.0\ \text{V}
```

```math
I_\phi=\frac{127.0}{10}=12.70\ \text{A}\;=\;I_L
\qquad(\text{porque es Y})
```

```math
P=\sqrt3\,(220)(12.70)\cos30^\circ=\mathbf{4191\ W}
```

```math
Q=\sqrt3\,(220)(12.70)\sin30^\circ=\mathbf{2420\ VAR}
\qquad
S=\mathbf{4840\ VA}
```

**Comprobación por fase:** $P = 3I_\phi^2 R_\phi = 3(12.70)^2(10\cos30^\circ)=3(161.3)(8.66)=4191$ W ✔

### 0.3.4 Circuito equivalente por fase — la técnica que usarás todo el semestre

**Toda máquina trifásica balanceada se analiza con UNA sola fase**, y al final se multiplica
la potencia por 3. Ese es el método completo:

1. Si la máquina está en **Δ**, conviértela a **Y equivalente**: $\mathbf Z_Y=\mathbf Z_\Delta/3$.
2. Trabaja con $V_\phi = V_L/\sqrt3$ en un circuito monofásico simple.
3. Calcula $I_\phi$ (que en Y es $I_L$).
4. Potencias: multiplica por 3 lo obtenido en una fase.

> 🔴 Si la máquina es Δ y quieres la corriente **de línea**, no olvides que
> $I_L=\sqrt3\,I_\phi$. Pero si ya convertiste a Y equivalente, la corriente que te sale
> **ya es de línea**. No apliques $\sqrt3$ dos veces.

### 0.3.5 Secuencia de fases

**Secuencia positiva (ABC):**
$\mathbf V_A=V\angle0^\circ$, $\mathbf V_B=V\angle{-120^\circ}$, $\mathbf V_C=V\angle{+120^\circ}$.

**Secuencia negativa (ACB):** se intercambian B y C.

**Consecuencia práctica:** la secuencia determina **el sentido de giro** de todo motor
trifásico. Para invertir el giro de un motor de inducción o síncrono, **intercambias dos de
las tres fases**. Cualesquiera dos. Eso es todo. 🔧

### 0.3.6 Método de los dos wattímetros

Para medir potencia en un sistema trifásico de 3 hilos (con o sin balance) bastan **dos**
wattímetros:

```math
P_{total}=W_1+W_2
\qquad
Q_{total}=\sqrt3\,(W_1-W_2)
\qquad
\tan\varphi = \sqrt3\,\frac{W_1-W_2}{W_1+W_2}
```

- Si fp = 1 → ambos leen igual.
- Si fp = 0.5 → uno lee cero.
- Si fp < 0.5 → **uno lee negativo** (hay que invertir la bobina y restar). Esto no es una
  falla: es lo esperado. Aparece al medir motores en vacío.

---

## 0.4 Magnetismo desde cero

Este es **el corazón** de la materia. Léelo con calma.

### 0.4.1 Las dos "magnitudes B" y por qué se confunden

| Símbolo | Nombre | Unidad SI | Analogía eléctrica | Qué es |
|---|---|---|---|---|
| $H$ | **intensidad de campo magnético** | A·vuelta/m | campo eléctrico $E$ | El **esfuerzo** que hace la corriente por magnetizar. Depende **solo de la corriente y la geometría**, no del material. |
| $B$ | **densidad de flujo magnético** | T (tesla) | densidad de corriente $J$ | El **resultado**: cuánto campo hay realmente. Depende del material. |

Se relacionan por:

```math
\boxed{\;B=\mu H\;}
\qquad\qquad
\mu=\mu_r\,\mu_0
```

- $\mu_0 = 4\pi\times10^{-7}$ H/m $= 1.2566\times10^{-6}$ H/m — permeabilidad del vacío (y
  prácticamente del aire).
- $\mu_r$ — **permeabilidad relativa**, adimensional. Para el aire $\mu_r=1$. Para el acero
  al silicio de un motor, $\mu_r\approx 2000$ a $8000$ (¡y no es constante! §1.4).

**La idea clave de toda la materia:** el hierro conduce el flujo magnético **miles de veces
mejor** que el aire, igual que el cobre conduce corriente mejor que el plástico. Por eso las
máquinas están hechas de hierro: para **guiar** el flujo por donde nos conviene.

Otra unidad que verás en libros gringos y en imanes comerciales: **1 T = 10 000 gauss**.
Un imán de refrigerador ≈ 0.05 T; el entrehierro de un motor ≈ 0.8 a 1.0 T; una resonancia
magnética ≈ 1.5 a 3 T.

### 0.4.2 Flujo magnético

```math
\Phi=\int_S \vec B\cdot d\vec A
\qquad\xrightarrow{\;\vec B\ \text{uniforme y}\ \perp A\;}\qquad
\Phi=BA
```

Unidad: **weber (Wb)**. Un weber es 1 T·m².

**Interpretación:** si $B$ es "qué tan apretadas están las líneas de campo", $\Phi$ es
"cuántas líneas hay en total". Pasar de $B$ a $\Phi$ es multiplicar por el área. Esto es
exactamente el flujo de un campo vectorial que viste en Cálculo Vectorial.

**Ley de Gauss magnética:** $\oint \vec B\cdot d\vec A = 0$. No existen monopolos: **todo lo
que entra sale**. Consecuencia práctica: en un circuito magnético, el flujo se conserva al
pasar de una sección a otra, igual que la corriente en un nodo. Es literalmente la **LCK del
magnetismo**.

### 0.4.3 Ley de Ampère: la corriente crea el campo

```math
\oint \vec H\cdot d\vec l = I_{enc}
```

Si un devanado de $N$ vueltas lleva corriente $i$, la trayectoria cerrada encierra $N$ veces
esa corriente:

```math
\oint\vec H\cdot d\vec l = Ni \equiv \mathcal{F}
```

$\mathcal{F}=Ni$ se llama **fuerza magnetomotriz (fmm)**, unidad **ampere-vuelta (A·v)**. Es
el equivalente magnético del voltaje: **es lo que empuja al flujo**.

> ⚠️ Estrictamente, la "vuelta" es adimensional, así que la unidad SI de fmm es el ampere.
> Pero se escribe A·v para recordar el origen. En esta guía uso A·v.

**Caso práctico (el que se usa el 90 % del tiempo):** núcleo de hierro con trayectoria media
$l_c$ y sección $A_c$, con $H$ aproximadamente uniforme:

```math
H\,l_c = Ni
\qquad\Longrightarrow\qquad
H=\frac{Ni}{l_c}
```

**Ejemplo 0.3** — Un núcleo toroidal de 40 cm de longitud media tiene 500 vueltas y circula
2 A. Con $\mu_r=3000$ y $A_c = 25\ \text{cm}^2$, halla $H$, $B$ y $\Phi$.

```math
H=\frac{(500)(2)}{0.40}=2500\ \text{A}\cdot\text{v/m}
```

```math
B=\mu_r\mu_0H=(3000)(4\pi\times10^{-7})(2500)=9.42\ \text{T}
```

⬅️ **Ese resultado es imposible.**

> 🔴 ¡Y eso es una lección! **El hierro se satura alrededor de 1.5 a 2.0 T.** Ningún material
> ferromagnético comercial pasa de ~2.2 T. Si un cálculo te da 9 T, no es que el núcleo sea
> mágico: es que $\mu_r$ **dejó de valer 3000** hace rato. Esto se llama **saturación** y se
> estudia a fondo en §1.4. Es la razón de que los problemas serios usen la **curva B-H** en
> vez de un $\mu_r$ constante.

Con el núcleo saturado a $B\approx1.8$ T: $\Phi = BA = 1.8\times25\times10^{-4}=4.5$ mWb.

### 0.4.4 Ley de Faraday: el campo variable crea voltaje (efecto GENERADOR)

```math
\boxed{\;e=-\frac{d\lambda}{dt}=-N\frac{d\Phi}{dt}\;}
```

donde $\lambda = N\Phi$ se llama **enlaces de flujo** (*flux linkage*), unidad Wb·v.

**Traducción:** si el flujo que atraviesa una bobina cambia, aparece un voltaje. **Si no
cambia, no aparece nada.** Por eso un transformador **no funciona en CD**: sin variación de
flujo, no hay voltaje inducido en el secundario (solo se quema el primario).

Hay **dos formas** de hacer que $\Phi$ cambie, y de ahí salen las dos familias de máquinas:

| Mecanismo | Nombre | Máquina resultante |
|---|---|---|
| La **corriente** cambia con el tiempo (CA) | fem de transformador | **Transformador** (§2) |
| El **conductor se mueve** dentro del campo | fem de movimiento (de rotación) | **Todas las máquinas rotatorias** (§3, §4, §5) |

**El caso del conductor móvil** (memorízalo, es la base de §3 y §4):

```math
\boxed{\;e=(\vec v\times\vec B)\cdot\vec L
\quad\xrightarrow{\;\perp\;}\quad
e=B\,L\,v\;}
```

donde $L$ es la longitud del conductor dentro del campo y $v$ su velocidad.

### 0.4.5 Ley de Lenz: el signo menos, o por qué el universo es conservador

> **El voltaje inducido se opone, mediante la corriente que produce, a la causa que lo produjo.**

Este signo menos **no es un detalle matemático**: es la conservación de la energía.

🔧 **Experimento mental que explica todos los motores:** empuja un imán hacia una bobina
cerrada. La corriente inducida crea un campo que **empuja de regreso** al imán. Tienes que
hacer trabajo mecánico para vencer esa fuerza, y ese trabajo es exactamente la energía
eléctrica que aparece en la bobina.

**Si Lenz tuviera el signo contrario**, la bobina jalaría al imán, generando energía sin
gastar nada: movimiento perpetuo. El signo menos es lo que lo prohíbe.

**Consecuencia directa en máquinas:** cuando le pones carga a un generador, aparece una
corriente que crea un par **opuesto** al giro. Por eso el motor de combustión del generador
tiene que trabajar más cuando enciendes más focos. Y en un motor, la fem inducida (llamada
**fuerza contraelectromotriz, fcem**) se opone al voltaje de alimentación, limitando la
corriente. **Un motor detenido no tiene fcem → corriente enorme.** Ese es el problema del
arranque, que reaparece en §3.6 y §5.7.

### 0.4.6 Fuerza de Lorentz: el campo sobre la corriente crea fuerza (efecto MOTOR)

Sobre una carga: $\vec F=q(\vec E+\vec v\times\vec B)$.

Sobre un conductor de longitud $L$ con corriente $i$:

```math
\boxed{\;\vec F=i\,\vec L\times\vec B
\quad\xrightarrow{\;\perp\;}\quad
F=B\,i\,L\;}
```

**Regla de la mano derecha** (para $\vec a\times\vec b$): los dedos apuntan a $\vec a$
(corriente), se cierran hacia $\vec b$ (campo), y el **pulgar** da $\vec F$.

*Alternativa (regla de Fleming de la mano izquierda, para motores):* pulgar = **F**uerza,
índice = campo (**B**), medio = corrie**n**te.

### 0.4.7 La dualidad generador–motor: la idea más importante del curso

Observa las dos ecuaciones juntas:

```math
e = BLv
\qquad\qquad
F = BiL
```

**Toda máquina eléctrica cumple las dos al mismo tiempo, siempre.** No hay máquinas
"generador" y máquinas "motor": hay **una sola máquina** operando en uno de dos modos.

| | Modo **MOTOR** | Modo **GENERADOR** |
|---|---|---|
| Entra | energía eléctrica | energía mecánica |
| Sale | energía mecánica | energía eléctrica |
| $F=BiL$ produce… | el **par útil** | el **par de oposición** (lo que cuesta girarlo) |
| $e=BLv$ produce… | la **fcem** que se opone a la fuente | el **voltaje generado** útil |
| Relación $E$ contra $V$ | $E < V$ (la corriente entra) | $E > V$ (la corriente sale) |

📐 **Prueba de que la conversión es perfecta (sin pérdidas)**

Potencia eléctrica convertida y potencia mecánica desarrollada:

```math
P_{elec}=e\,i=(BLv)\,i
\qquad\qquad
P_{mec}=F\,v=(BiL)\,v
```

```math
\Longrightarrow\qquad P_{elec}=P_{mec}
```

**Idénticas.** El campo magnético convierte energía sin quedarse nada. Todo lo que se pierde
en una máquina real (cobre, hierro, fricción) ocurre **fuera** de esta conversión. Esto es
la base del diagrama de flujo de potencia que usarás en §3, §4 y §5.

### 0.4.8 Materiales magnéticos en una tabla

| Tipo | $\mu_r$ | Comportamiento | Ejemplos |
|---|---|---|---|
| Diamagnéticos | poco menor que 1 | repelidos débilmente | cobre, agua, bismuto |
| Paramagnéticos | poco mayor que 1 | atraídos débilmente | aluminio, oxígeno |
| **Ferromagnéticos** | $10^3$ a $10^5$ | **fuertemente atraídos, saturan, tienen histéresis** | **hierro, acero al silicio, cobalto, níquel** |
| Ferrimagnéticos | $10^2$ a $10^4$ | como los ferro, pero aislantes eléctricos | ferritas (Mn-Zn, Ni-Zn) |

**Por qué el acero al silicio:** agregar 3–4 % de silicio al hierro **multiplica su
resistividad** (menos corrientes parásitas, §1.5) sin arruinar la permeabilidad. Es el
material del 99 % de los núcleos de transformadores y motores. Conexión con **Ciencia e
Ingeniería de Materiales**: es una solución sólida sustitucional.

**Por qué las ferritas en alta frecuencia:** son cerámicas, prácticamente aislantes
(resistividad del orden de $10^{6}\ \Omega\cdot$m contra $10^{-7}$ del hierro), así que las
corrientes de Foucault son despreciables. Por eso las fuentes conmutadas y los inductores de
tu Electrónica Analógica usan ferrita, no laminación de acero. 🔧

---

## 0.5 Mecánica rotacional

Todo lo que sigue lo viste en Dinámica, pero aquí está el vocabulario exacto que se usa en
máquinas.

### 0.5.1 Variables angulares

| Magnitud | Símbolo | Unidad SI | Unidad práctica |
|---|---|---|---|
| Posición angular | $\theta$ | rad | ° o vueltas |
| Velocidad angular | $\omega$ | rad/s | **rpm** (revoluciones por minuto) |
| Aceleración angular | $\alpha$ | rad/s² | — |
| Par (torque) | $\tau$ | N·m | kgf·m, lb·ft |
| Momento de inercia | $J$ | kg·m² | — |

**Conversión que usarás en cada problema:**

```math
\boxed{\;\omega\ [\text{rad/s}]=\frac{2\pi\,n}{60}=0.1047\,n
\qquad\text{con } n \text{ en rpm}\;}
```

```math
n\ [\text{rpm}] = \frac{60\,\omega}{2\pi}=9.549\,\omega
```

> 🔴 **Error clásico:** meter rpm directamente en $P=\tau\omega$. La fórmula exige rad/s. Si
> el resultado te sale ~9.5 veces más grande de lo esperado, olvidaste convertir.

### 0.5.2 Par

```math
\tau = r\,F\sin\theta
\qquad\qquad
\vec\tau = \vec r\times\vec F
```

**Interpretación:** el par es "fuerza con brazo de palanca". Una fuerza aplicada en el eje
($r=0$) no produce giro; aplicada en el borde de una polea grande, sí.

**Comparación conceptual con Dinámica:**

| Traslación | Rotación |
|---|---|
| $F=ma$ | $\tau=J\alpha$ |
| $P=Fv$ | $P=\tau\omega$ |
| $E_k=\tfrac12mv^2$ | $E_k=\tfrac12J\omega^2$ |
| masa $m$ | inercia $J$ |

### 0.5.3 Potencia mecánica — la fórmula más usada del curso

```math
\boxed{\;P\ [\text{W}]=\tau\ [\text{N}\cdot\text{m}]\times\omega\ [\text{rad/s}]\;}
```

Versión con rpm, muy práctica:

```math
P\ [\text{W}]=\frac{2\pi\,n\,\tau}{60}=\frac{n\,\tau}{9.549}
```

**Ejemplo 0.4** — Un motor de 5 HP gira a 1750 rpm. ¿Cuál es su par nominal?

```math
P=5\times746=3730\ \text{W}
```

```math
\omega=\frac{2\pi(1750)}{60}=183.3\ \text{rad/s}
```

```math
\tau=\frac{3730}{183.3}=\mathbf{20.35\ \text{N}\cdot\text{m}}
```

> 💡 **Lectura de ingeniero:** para la misma potencia, **más velocidad = menos par**. Por eso
> existe el motorreductor: el motor da poco par a alta velocidad, y el reductor lo convierte
> en mucho par a baja velocidad. Esto conecta directo con **Mecanismos**: la relación de
> transmisión $i$ multiplica el par por $i$ y divide la velocidad por $i$ (menos las
> pérdidas). Se desarrolla en §6.7.

### 0.5.4 La ecuación de movimiento (aquí entran tus Ecuaciones Diferenciales)

```math
\boxed{\;J\frac{d\omega}{dt}=\tau_{ind}-\tau_{carga}-B\,\omega\;}
```

- $\tau_{ind}$: par que produce el motor (electromagnético).
- $\tau_{carga}$: par que opone la carga.
- $B\,\omega$: fricción viscosa ($B$ = coeficiente de fricción, N·m·s/rad).

**Lecturas de esta ecuación:**

- Si $\tau_{ind}>\tau_{carga}$ → $d\omega/dt>0$ → **acelera**.
- Si $\tau_{ind}=\tau_{carga}$ → $d\omega/dt=0$ → **velocidad constante** (régimen permanente).
- Si $\tau_{ind}<\tau_{carga}$ → **frena** (y si nunca se igualan, se **cala**).

**El punto de operación de cualquier motor** es la intersección de su curva par-velocidad con
la curva par-velocidad de la carga. Esta idea gráfica es la que usarás en §3.5, §5.5 y §6.7,
y es la respuesta a la pregunta "¿a qué velocidad va a girar realmente?".

**Es una EDO lineal de primer orden.** Con $\tau_{ind}$ constante, su solución es una
exponencial con constante de tiempo mecánica $\tau_m = J/B$. Es exactamente la misma
matemática de un circuito RL que viste en Análisis de Circuitos: **misma ecuación, distinta
ropa**.

### 0.5.5 Cargas mecánicas típicas

Te sirve para §5.8 y §6.7.

| Tipo de carga | $\tau$ contra velocidad | Ejemplos |
|---|---|---|
| Par constante | $\tau = k$ | banda transportadora, grúa, compresor de pistón, extrusora |
| Par proporcional | $\tau \propto n$ | calandrias, mezcladores viscosos |
| **Par cuadrático** | $\tau\propto n^2$ | **bomba centrífuga, ventilador** (conecta con Análisis de Fluidos) |
| Potencia constante | $\tau\propto 1/n$ | torno, bobinadora, taladro |

🔧 La carga cuadrática es la razón económica #1 de los variadores de frecuencia: en un
ventilador, $P\propto n^3$, así que bajar la velocidad 20 % **reduce la potencia ~50 %**.

---

## 0.6 El sistema por unidad (p.u.)

### 0.6.1 Qué es y para qué sirve

En lugar de trabajar con volts, amperes y ohms, se escogen valores **base** y todo se expresa
como fracción de esa base:

```math
\text{valor p.u.}=\frac{\text{valor real}}{\text{valor base}}
```

**Tres ventajas reales:**

1. **Los transformadores desaparecen.** En p.u., una impedancia vale lo mismo vista desde el
   primario o el secundario. Se acaba el "referir al primario" (§2.5).
2. **Detectas errores al instante.** La impedancia de un transformador siempre anda entre
   0.02 y 0.10 p.u.; la reactancia síncrona de un generador entre 0.8 y 1.5 p.u. Si te sale
   17 p.u., algo está mal.
3. **Compara máquinas de tamaños distintos.** Un transformador de 10 kVA y otro de 10 MVA
   tienen impedancias p.u. parecidas.

### 0.6.2 Cómo escoger las bases

Se eligen **dos** bases libremente (normalmente $S_{base}$ y $V_{base}$) y las demás salen
solas.

**Monofásico:**

```math
I_{base}=\frac{S_{base}}{V_{base}}
\qquad\qquad
Z_{base}=\frac{V_{base}}{I_{base}}=\frac{V_{base}^2}{S_{base}}
```

**Trifásico** (con $S_{base}$ **trifásica total** y $V_{base}$ de **línea**):

```math
I_{base}=\frac{S_{base,3\phi}}{\sqrt3\,V_{base,L}}
\qquad\qquad
Z_{base}=\frac{V_{base,L}^2}{S_{base,3\phi}}
```

> 💡 La fórmula $Z_{base}=V^2/S$ es idéntica en ambos casos si usas $V_L$ y $S_{3\phi}$. Los
> $\sqrt3$ se cancelan. Por eso conviene siempre esa convención.

### 0.6.3 Cambio de base (sale en examen)

Un fabricante da la impedancia en la base de **su** equipo. Para meterla en tu estudio con
otra base:

```math
\boxed{\;Z_{pu,\text{nueva}}=Z_{pu,\text{vieja}}
\left(\frac{V_{base,\text{vieja}}}{V_{base,\text{nueva}}}\right)^{2}
\left(\frac{S_{base,\text{nueva}}}{S_{base,\text{vieja}}}\right)\;}
```

**Ejemplo 0.5** — Un transformador de 50 kVA, 13800/480 V tiene $Z=0.05$ p.u. en su propia
base. Exprésala en base de 100 kVA y 13800 V.

```math
Z_{nueva}=0.05\left(\frac{13800}{13800}\right)^{2}\left(\frac{100}{50}\right)
=\mathbf{0.10\ \text{p.u.}}
```

En ohms reales referidos al lado de 13.8 kV:

```math
Z_{base}=\frac{13800^2}{50\,000}=3809\ \Omega
\qquad\Longrightarrow\qquad
Z=0.05\times3809=\mathbf{190.4\ \Omega}
```

### 0.6.4 Porcentaje

$Z\% = Z_{pu}\times100$. La placa de un transformador dice "**Z = 5 %**": significa
$Z_{pu}=0.05$ en la base del propio transformador.

🔧 **Interpretación física de ese 5 %:** es el voltaje (en % del nominal) que hay que aplicar
al primario para que circule corriente nominal con el secundario en cortocircuito. Y también
dice que **la corriente de cortocircuito será $1/0.05 = 20$ veces la nominal**. Ese número es
el que dimensiona el interruptor de protección.

---

## 0.7 Autoevaluación del Módulo 0

Si puedes responder estas 12 sin buscar, estás listo para la Unidad 1.

1. Un motor dice 220 V en la placa. ¿Es pico o eficaz? ¿Cuánto vale el pico?
2. ¿Por qué la potencia instantánea de un transformador monofásico pulsa a 120 Hz?
3. ¿Cuál es la diferencia física entre $H$ y $B$?
4. Un núcleo tiene 800 A·v de fmm y 4000 A·v/Wb de reluctancia. ¿Cuánto flujo circula?
5. ¿Por qué un transformador no funciona en CD?
6. Una carga en Δ tiene $V_L=440$ V. ¿Cuánto vale $V_\phi$?
7. Misma carga en Δ, con $I_\phi=10$ A. ¿Cuánto vale $I_L$?
8. Motor de 10 HP a 1200 rpm. ¿Cuál es su par nominal?
9. Explica con Lenz por qué el generador de una planta de emergencia "se pone más pesado"
   cuando enciendes más cargas.
10. ¿Por qué $E=BLv$ y $F=BiL$ implican que la conversión es 100 % eficiente, si sabemos que
    ningún motor lo es?
11. Un transformador tiene $Z=6\ \%$. ¿Cuántas veces la corriente nominal circulará en un
    cortocircuito franco en bornes?
12. ¿Qué le pasa al sentido de giro de un motor trifásico si intercambias las fases B y C?

<details>
<summary><b>Respuestas</b> — ábrelo hasta después de intentarlo</summary>

**1.** **Eficaz.** El pico vale $220\sqrt2=311.1$ V.

**2.** Porque $p(t)$ contiene un término en $\cos(2\omega t-\varphi)$: el doble de 60 Hz.

**3.** $H$ es la **causa** (depende solo de $Ni/l$, es decir de la corriente y la geometría);
$B$ es el **efecto** (depende del material vía $\mu$). Mismo $H$ en aire y en hierro produce
un $B$ miles de veces mayor en el hierro.

**4.** Por la Ley de Hopkinson (§1.2):

```math
\Phi=\frac{\mathcal F}{\mathcal R}=\frac{800}{4000}=\mathbf{0.2\ \text{Wb}}
```

**5.** Porque Faraday exige $d\Phi/dt\neq0$. En CD el flujo es constante, así que no hay
voltaje inducido en el secundario. Además el primario solo ve su resistencia óhmica (muy
baja) y se quema.

**6.** En Δ, $V_\phi=V_L=\mathbf{440\ V}$.

**7.** $I_L=\sqrt3\,(10)=\mathbf{17.32\ A}$.

**8.** $P=7460$ W; $\omega=2\pi(1200)/60=125.7$ rad/s; por lo tanto
$\tau=7460/125.7=\mathbf{59.4\ \text{N}\cdot\text{m}}$.

**9.** Al conectar carga circula corriente en el estator; por Lenz esa corriente crea un
campo que **se opone al movimiento** del rotor, produciendo un par resistente. El motor
primario debe entregar más par (y más combustible) para mantener las rpm. Ese par extra **es**
la potencia eléctrica entregada.

**10.** Porque $E=BLv$ y $F=BiL$ describen **solo la conversión** electromecánica, que sí es
ideal. Las pérdidas (resistencia del cobre, histéresis y Foucault en el hierro, fricción y
ventilación) ocurren **antes y después** de ese punto de conversión, no dentro de él.

**11.** $1/0.06=\mathbf{16.7}$ veces la nominal.

**12.** **Se invierte.** Cambiar dos fases cualesquiera invierte la secuencia y por lo tanto
el sentido del campo giratorio.

</details>

---

**Siguiente:** [Unidad 1 — Circuitos magnéticos y conversión de energía →](01-circuitos-magneticos.md)
