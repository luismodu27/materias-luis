# Unidad 3 — Máquinas de corriente directa

> **Por qué la máquina de CD sigue estudiándose:** industrialmente ya casi no se usa (el
> motor de inducción con variador la desplazó). Pero es **la máquina más fácil de entender
> y de controlar**, y su modelo matemático es idéntico al de un **servomotor de CD sin
> escobillas**, al de un **motor de imán permanente** de robótica y a lo que verás en
> Control. Si entiendes esta unidad, entiendes el 70 % de los actuadores de un robot. 🔧

**Contenido**

- [§3.1 La espira giratoria: el corazón de la máquina](#31-la-espira-giratoria-el-corazón-de-la-máquina)
- [§3.2 El conmutador: el rectificador mecánico](#32-el-conmutador-el-rectificador-mecánico)
- [§3.3 Las dos ecuaciones fundamentales](#33-las-dos-ecuaciones-fundamentales)
- [§3.4 Construcción real](#34-construcción-real)
- [§3.5 Reacción de inducido y problemas de conmutación](#35-reacción-de-inducido-y-problemas-de-conmutación)
- [§3.6 Tipos de excitación](#36-tipos-de-excitación-la-clasificación-que-lo-decide-todo)
- [§3.7 Generadores de CD](#37-generadores-de-cd)
- [§3.8 Motores de CD: características par-velocidad](#38-motores-de-cd-características-par-velocidad)
- [§3.9 Arranque, control de velocidad y frenado](#39-arranque-control-de-velocidad-y-frenado)
- [§3.10 Pérdidas y eficiencia](#310-pérdidas-y-eficiencia)
- [§3.11 Modelo dinámico y control](#311-modelo-dinámico-y-control-el-puente-a-mecatrónica)
- [§3.12 Problemas propuestos](#312-problemas-propuestos)

---

## 3.1 La espira giratoria: el corazón de la máquina

Toma una **espira rectangular** de alambre y hazla girar dentro de un campo magnético $B$
uniforme.

```
        N (polo norte)
   ┌─────────────────────┐
   │    ╭───────────╮    │        Los dos lados largos (a-b y c-d)
   │    │           │    │        de la espira cortan las líneas
   │    │  ← espira │    │        de campo al girar.
   │    ╰───────────╯    │
   └─────────────────────┘
        S (polo sur)
```

### Efecto generador ($e=BLv$)

Cada lado activo de la espira genera $e = Blv\sin\theta$, donde $\theta$ es el ángulo entre
la velocidad y el campo. Los dos lados están en posiciones opuestas, así que sus voltajes
**se suman** al recorrer la espira:

```math
e_{total}(t)=2Blv\sin(\omega t)
```

**Es una senoide.** ⬅️ **Esta es la clave de toda la unidad:** *la máquina de CD genera CA
internamente.* Siempre. Sin excepción.

### Efecto motor ($F=BiL$)

Si en vez de girarla le metes corriente, cada lado siente $F=Bil$ en sentidos opuestos
(porque las corrientes van en direcciones opuestas). Dos fuerzas opuestas separadas por una
distancia = **par**:

```math
\tau=2\,(Bil)\,r\sin\theta
```

**Ambos efectos ocurren simultáneamente y en la misma espira** (recuerda §0.4.7).

---

## 3.2 El conmutador: el rectificador mecánico

**El problema:** el voltaje generado es CA, pero queremos CD en las terminales.

**La solución de 1832:** en vez de dos anillos rozantes continuos (que darían CA), se usa
un **anillo partido** en dos mitades aisladas (las **delgas**), sobre el que rozan dos
**escobillas** fijas.

**Cómo funciona:** el anillo gira con la espira. Justo cuando el voltaje de la espira está
por invertirse (cuando pasa por cero), las escobillas **cambian de delga**. El resultado:
la escobilla positiva siempre toca el lado de la espira que en ese momento es positivo.

```math
\text{CA en la espira} \xrightarrow{\text{conmutador}} \text{CD pulsante en las escobillas}
```

```
 Sin conmutador (CA):        Con conmutador (CD pulsante):
   ╱╲    ╱╲                    ╱╲  ╱╲  ╱╲  ╱╲
  ╱  ╲  ╱  ╲       →          ╱  ╲╱  ╲╱  ╲╱  ╲
 ────────────                 ─────────────────
      ╲╱  ╲╱
```

### 🔑 La definición correcta de "máquina de CD"

> Una máquina de CD **no** genera CD. Genera **CA** y la rectifica mecánicamente con el
> conmutador. **El conmutador es un rectificador de onda completa hecho de cobre y grafito.**

**Cómo se alisa el rizo:** con **muchas espiras** (bobinas) distribuidas uniformemente y
**muchas delgas**. Cada bobina aporta su "joroba" desfasada de las demás; la suma es
prácticamente plana. Una máquina real tiene decenas o cientos de delgas y un rizo < 1 %.

### 🔧 Por qué esto importa en mecatrónica

Las escobillas son la debilidad de la máquina: **se desgastan, chispean, generan ruido
electromagnético (EMI) y limitan la velocidad máxima**. Toda la evolución posterior —
BLDC, PMSM, servomotores sin escobillas (§6.4) — consiste en **hacer el conmutador con
transistores en vez de con grafito**. Un BLDC es literalmente un motor de CD volteado al
revés con conmutación electrónica.

---

## 3.3 Las dos ecuaciones fundamentales

Sumando la contribución de **todos** los conductores del inducido (armadura):

```math
\boxed{E_A=K\,\phi\,\omega} \qquad\qquad \boxed{\tau_{ind}=K\,\phi\,I_A}
```

con la **constante de máquina**:

```math
K=\frac{Z\,P}{2\pi\,a}
```

| Símbolo | Nombre | Unidad |
|---|---|---|
| $E_A$ | fem generada en el inducido (fcem si es motor) | V |
| $\phi$ | flujo **por polo** | Wb |
| $\omega$ | velocidad angular del rotor | rad/s |
| $I_A$ | corriente del inducido | A |
| $Z$ | número **total** de conductores del inducido | — |
| $P$ | número de **polos** | — |
| $a$ | número de **trayectorias paralelas** del devanado | — |

Versión con rpm, común en libros: $E_A=\dfrac{Z\,P\,\phi\,n}{60\,a}$

### 🔑 La verificación que debe salir siempre

```math
P_{conv}=E_AI_A=(K\phi\omega)I_A=(K\phi I_A)\omega=\tau_{ind}\,\omega
```

**Potencia eléctrica convertida = potencia mecánica desarrollada.** Si en un problema estos
dos números no coinciden, te equivocaste. **Úsalo como control de calidad en cada ejercicio.**

### Simplificación práctica: la constante $K\phi$

En la mayoría de los problemas $\phi$ es constante (motor shunt o de imán permanente), así
que $K\phi$ se maneja como **un solo número** con unidades de **V·s/rad** (o
equivalentemente **N·m/A**).

```math
E_A=(K\phi)\,\omega \qquad \tau=(K\phi)\,I_A
```

🔧 En catálogos de motores de CD y BLDC verás esa constante con dos nombres:

- $K_e$ = **constante de fem** [V/(rad/s)] o su inverso $K_V$ [rpm/V]
- $K_t$ = **constante de par** [N·m/A]

**En unidades SI, $K_e=K_t$ numéricamente.** No es coincidencia: es la consecuencia directa
de que $E_AI_A=\tau\omega$. Es el mismo número visto desde dos lados.

### Circuito equivalente del inducido

```
        I_A →    R_A
   ○────────[/\/\]────(  E_A  )────○
   │                                │
  V_T                              (rotor)
```

**Como MOTOR** (la corriente entra, $E_A<V_T$):

```math
\boxed{V_T=E_A+I_AR_A}\quad\Longrightarrow\quad I_A=\frac{V_T-E_A}{R_A}
```

**Como GENERADOR** (la corriente sale, $E_A>V_T$):

```math
\boxed{V_T=E_A-I_AR_A}
```

> 🔴 **Error clásico:** poner el signo al revés. **Regla mental:** en un motor, la máquina
> "se opone" a la fuente ⇒ $E_A$ es **menor** que $V_T$. En un generador, la máquina
> "empuja" ⇒ $E_A$ es **mayor** que $V_T$. Si te sale un $E_A$ mayor que $V_T$ en un motor,
> revisa el signo.

**Ejemplo 3.1** — Motor de CD de 250 V con $R_A=0.25\ \Omega$. A plena carga toma
$I_A=40$ A y gira a 1200 rpm. Halla $K\phi$, el par y la potencia convertida.

```math
E_A=250-40(0.25)=240\ \text{V}
```

```math
\omega=\frac{2\pi(1200)}{60}=125.66\ \text{rad/s}
```

```math
K\phi=\frac{E_A}{\omega}=\frac{240}{125.66}=\mathbf{1.910\ \text{V}\cdot\text{s/rad}}
```

```math
\tau_{ind}=K\phi\,I_A=1.910(40)=\mathbf{76.4\ \text{N}\cdot\text{m}}
```

```math
P_{conv}=E_AI_A=240(40)=\mathbf{9600\ W}
```

Verificación: $\tau\omega=76.4(125.66)=9600$ W ✔

---

## 3.4 Construcción real

### Partes

| Parte | Ubicación | Función |
|---|---|---|
| **Estator / carcasa (yugo)** | fijo, exterior | cierra el circuito magnético |
| **Polos principales** (con devanado de campo) | fijos, en el estator | crean el flujo $\phi$ |
| **Inducido / armadura (rotor)** | gira | lleva las bobinas donde se induce $E_A$ y se produce el par |
| **Conmutador (delgas)** | en el eje del rotor | rectifica mecánicamente |
| **Escobillas** (grafito) | fijas | llevan corriente al rotor girando |
| **Interpolos / polos de conmutación** | fijos, entre los principales | mejoran la conmutación (§3.5) |
| **Devanado de compensación** | en las caras polares | cancela la reacción de inducido (§3.5) |

> ⚠️ **Ojo, esto se invierte en las máquinas de CA:** en una máquina de CD, el **campo está
> en el estator** y la **armadura en el rotor**. En una máquina síncrona (§4) es al revés:
> el campo en el rotor y la armadura en el estator. La razón es la misma en ambos casos:
> **se pone en el rotor lo que maneja menos potencia**, para que las escobillas o anillos
> sean pequeños.

### Devanados del inducido

| Tipo | Trayectorias $a$ | Característica | Uso |
|---|---|---|---|
| **Imbricado** (lap) | $a=P$ | muchas trayectorias → **mucha corriente**, poco voltaje | máquinas de baja tensión y alta corriente |
| **Ondulado** (wave) | $a=2$ | pocas trayectorias → **alto voltaje**, poca corriente | máquinas de alta tensión |
| Imbricado múltiple | $a=mP$ | $m$ = multiplicidad | máquinas muy grandes |

**Ejemplo:** máquina de 4 polos, 500 conductores, $\phi=0.02$ Wb, 1500 rpm.

- **Imbricado** ($a=4$): $E_A=\dfrac{500(4)(0.02)(1500)}{60(4)}=250$ V
- **Ondulado** ($a=2$): $E_A=\dfrac{500(4)(0.02)(1500)}{60(2)}=500$ V

**Mismo hierro, mismo cobre, el doble de voltaje** — solo cambiando cómo se interconectan
las bobinas. A cambio, el ondulado soporta la mitad de corriente.

---

## 3.5 Reacción de inducido y problemas de conmutación

### 3.5.1 Reacción de inducido

**Qué es:** cuando circula $I_A$, el propio inducido **también crea un campo magnético**.
Ese campo se suma vectorialmente al del campo principal y **lo distorsiona**.

**Dos efectos, ambos malos:**

**(a) Desplazamiento del plano neutro.** El "plano neutro magnético" (donde $B=0$ y donde
deberían estar las escobillas para conmutar sin chispa) se **corre** en el sentido de giro
(motor: en contra; generador: a favor). Como las escobillas están fijas, ahora conmutan
bobinas que **todavía tienen voltaje** → **chispas**, desgaste, y en casos extremos
**flameo circular (flashover)**: un arco que rodea todo el conmutador y destruye la máquina.

**Y lo peor:** el desplazamiento depende de $I_A$, o sea de la carga. **No hay una posición
fija de escobillas que sirva para todas las cargas.**

**(b) Debilitamiento del flujo.** Por la saturación (§1.4): en la mitad del polo donde los
campos se suman, el hierro **ya está saturado** y no aporta el aumento esperado; en la
mitad donde se restan, sí baja lo esperado. **La suma neta es negativa: $\phi$ disminuye.**

**Consecuencia en un motor:** menos $\phi$ → más velocidad ($n\propto1/\phi$) → más
corriente → más reacción de inducido → más velocidad… **realimentación positiva**. En
motores compuestos diferenciales esto puede llevar al **embalamiento**.

### 3.5.2 Las soluciones

| Solución | Cómo funciona | Costo |
|---|---|---|
| **Desplazar las escobillas** | seguir el plano neutro manualmente | barato, pero solo sirve para **una** carga |
| **Interpolos** (polos de conmutación) | polos pequeños entre los principales, **en serie con el inducido**, que crean un campo local que cancela el de reacción justo en la zona de conmutación | **la solución estándar**; corrige (a) automáticamente a cualquier carga |
| **Devanado de compensación** | conductores en ranuras de las **caras polares**, en serie con el inducido y con corriente opuesta, que cancelan la fmm del inducido punto por punto | corrige (a) **y** (b); **caro**, solo en máquinas grandes o de servicio severo |

> 💡 **Por qué los interpolos y el devanado de compensación van SIEMPRE en serie con el
> inducido:** porque el problema es proporcional a $I_A$, así que la corrección también debe
> serlo. Es una compensación **automática y proporcional**. Elegante.

### 3.5.3 Otros problemas de conmutación

- **Voltaje de reactancia (L·di/dt):** la bobina en conmutación tiene inductancia y debe
  invertir su corriente en microsegundos. Ese $L\,di/dt$ produce un voltaje que hace chispa.
  Los **interpolos también combaten esto** induciendo un voltaje contrario.
- **Caída en escobillas:** aproximadamente **2 V constantes** (no óhmica; es un contacto de
  grafito). En problemas, si te la dan, réstala: $E_A=V_T-I_AR_A-2$.

---

## 3.6 Tipos de excitación: la clasificación que lo decide todo

**Todo el comportamiento de una máquina de CD depende de cómo se alimenta el campo.** Esta
es la sección más importante de la unidad.

| Tipo | Conexión del campo | Ecuación de $\phi$ | Característica dominante |
|---|---|---|---|
| **Excitación separada** | fuente independiente | $\phi$ = cte (ajustable) | máximo control |
| **Derivación (shunt)** | en **paralelo** con el inducido | $\phi\approx$ cte (porque $V_T$ es cte) | **velocidad casi constante** |
| **Serie** | en **serie** con el inducido | $\phi\propto I_A$ | **par de arranque enorme**, velocidad muy variable |
| **Compuesto (compound)** | ambos devanados | $\phi=\phi_{sh}\pm\phi_{se}$ | intermedio |
| **Imán permanente (PMDC)** | sin devanado de campo | $\phi$ = cte fija | el de robótica 🔧 |

### Detalles que hay que tener claros

**Campo en derivación (shunt):** muchas vueltas de alambre **delgado**, alta resistencia
($R_F$ de decenas a cientos de Ω), corriente pequeña (1–5 % de la nominal).
$I_F=V_T/R_F$, y $I_L=I_A+I_F$.

**Campo en serie:** pocas vueltas de alambre **muy grueso**, resistencia mínima
($R_S$ de décimas de Ω), porque lleva toda la corriente del inducido. $I_A=I_S=I_L$.

**Compuesto acumulativo:** las dos fmm **se suman**. Es el útil: combina el buen par de
arranque del serie con la estabilidad del shunt.
**Compuesto diferencial:** las fmm **se restan**. Es **inestable** (al subir la carga, el
flujo baja y la velocidad sube). Prácticamente no se usa; aparece en examen como pregunta
conceptual.

**Conexión larga vs corta:** si el campo serie va antes o después del nodo del campo shunt.
La diferencia numérica es mínima; no pierdas tiempo ahí.

---

## 3.7 Generadores de CD

### 3.7.1 Curva de magnetización

Es $E_A$ vs $I_F$ (o vs fmm) **a velocidad constante**. Es la curva $B$-$H$ del §1.4
vestida de otra forma, porque $E_A\propto\phi$ y $\phi\propto B$, mientras que $I_F\propto H$.

**Si te dan la curva a $n_0$ y necesitas $E_A$ a otra velocidad $n$:**

```math
\boxed{\frac{E_A}{E_{A0}}=\frac{n}{n_0}}
```

Esto es de las cosas que más se preguntan. Sale directo de $E_A=K\phi\omega$ con $\phi$ fijo.

### 3.7.2 Autoexcitación del generador en derivación (proceso completo)

Un generador shunt **arranca sin ninguna fuente externa**. Así:

1. Existe **magnetismo remanente** $B_r$ en los polos (§1.5.1) → hay un pequeño flujo.
2. Al girar, ese flujo induce un voltaje pequeño (5–20 V).
3. Ese voltaje aplicado al campo (que está en paralelo) hace circular una $I_F$ pequeña.
4. Esa $I_F$ **refuerza** el flujo → más $E_A$ → más $I_F$ → más $E_A$…
5. El proceso se detiene cuando la curva de magnetización **se cruza** con la recta de
   carga del campo $V=I_FR_F$. Y se detiene **gracias a la saturación**: sin ella el
   voltaje crecería sin límite.

```
 E_A │        curva de magnetización
     │      ┌──────────────  ← satura
     │    ╱ ╱ ← recta R_F (pendiente = R_F)
     │  ╱ ╱
     │ ╱╱  ● punto de operación (intersección)
     │╱
  Er ┤ ← magnetismo remanente
     └──────────────────► I_F
```

### 🔴 Las tres razones por las que un generador shunt "no levanta voltaje"

Esto es **pregunta de examen garantizada**:

1. **No hay magnetismo remanente** (se perdió por golpe, calor o por haberlo desmagnetizado).
   *Solución:* "cebarlo" (flashing) conectando una batería al campo unos segundos.
2. **El campo está conectado al revés**: la $I_F$ que se genera **destruye** el remanente en
   vez de reforzarlo. *Solución:* invertir las conexiones del campo (o el sentido de giro).
3. **$R_F$ supera la resistencia crítica de campo**: la recta $V=I_FR_F$ queda **más
   inclinada** que la parte lineal de la curva y no la corta más que en el origen.
   *Solución:* bajar el reóstato de campo. **También pasa si la velocidad es muy baja**,
   porque bajar $n$ "aplana" la curva de magnetización.

### 3.7.3 Características externas ($V_T$ vs $I_L$)

| Generador | Comportamiento al cargar | Por qué |
|---|---|---|
| **Excitación separada** | cae poco y linealmente | solo por $I_AR_A$ (y reacción de inducido) |
| **Derivación** | cae **más** que el separado | además de $I_AR_A$, al caer $V_T$ cae $I_F$, cae $\phi$, cae $E_A$: **efecto acumulativo** |
| **Serie** | **sube** y luego cae | $\phi$ crece con la carga hasta que la saturación y $I_A(R_A+R_S)$ ganan |
| **Compuesto acumulativo** | se puede hacer **plano** | el campo serie compensa exactamente la caída |

**Los tres grados del compuesto acumulativo:**
- **Hipocompuesto**: $V_{pc}<V_{vacío}$ (compensa de menos)
- **Plano** (*flat*): $V_{pc}=V_{vacío}$ ← el ideal para distribución
- **Hipercompuesto**: $V_{pc}>V_{vacío}$ ← útil para compensar la caída de una línea larga

**Regulación de voltaje:** $\text{RV}=\dfrac{V_{vacío}-V_{pc}}{V_{pc}}\times100\%$
(idéntica en concepto a la del transformador, §2.8).

---

## 3.8 Motores de CD: características par-velocidad

Esta es la sección que más se usa en la práctica. **La curva $\tau$ vs $n$ es la "identidad"
de un motor.**

### 3.8.1 Motor en derivación (shunt) y de excitación separada

📐 **Derivación de la ecuación de velocidad** (hazla tú una vez y ya no se te olvida):

```math
V_T=E_A+I_AR_A=K\phi\,\omega+I_AR_A \quad\Longrightarrow\quad \omega=\frac{V_T-I_AR_A}{K\phi}
```

Y como $I_A=\dfrac{\tau_{ind}}{K\phi}$:

```math
\boxed{\omega=\frac{V_T}{K\phi}-\frac{R_A}{(K\phi)^2}\,\tau_{ind}}
```

**¡Es una RECTA de pendiente negativa!**

```
  ω │
    │ ω₀ = V_T/(Kφ)      ← velocidad en vacío
 ω₀ ●─────
    │      ────────                pendiente = −R_A/(Kφ)²
    │              ────────           (MUY pequeña)
    │                      ────────
    └──────────────────────────────► τ
```

**Lo importante: la pendiente $-R_A/(K\phi)^2$ es diminuta**, porque $R_A$ es del orden de
décimas de ohm. Por eso:

> 🔑 **El motor en derivación es un motor de VELOCIDAD PRÁCTICAMENTE CONSTANTE.** Aunque le
> pongas toda la carga nominal, la velocidad cae solo 3–5 %.

**Regulación de velocidad:**

```math
\text{RV}_n=\frac{n_{vacío}-n_{pc}}{n_{pc}}\times100\ \%
```

**Ejemplo 3.2** — Motor del Ejemplo 3.1 ($V_T=250$ V, $R_A=0.25\ \Omega$, $K\phi=1.910$).
Construye la característica:

| $I_A$ [A] | $E_A=250-0.25I_A$ [V] | $n$ [rpm] | $\tau=1.910\,I_A$ [N·m] |
|---|---|---|---|
| 0 (vacío) | 250.0 | **1250** | 0 |
| 10 | 247.5 | 1237.5 | 19.1 |
| 20 | 245.0 | 1225 | 38.2 |
| 40 (nominal) | 240.0 | **1200** | 76.4 |
| 60 (sobrecarga) | 235.0 | 1175 | 114.6 |

```math
\text{RV}_n=\frac{1250-1200}{1200}=\mathbf{4.17\ \%}
```

**Duplicar el par (de 38 a 76 N·m) baja la velocidad solo 2 %.** Esa es la firma del shunt.

### 3.8.2 Motor serie

Aquí $\phi\propto I_A$ (hasta la saturación). Sea $\phi=cI_A$:

```math
E_A=K c I_A\omega \qquad \tau_{ind}=KcI_A^2
```

**Las dos consecuencias enormes:**

```math
\boxed{\tau\propto I_A^2}\qquad\qquad \boxed{\omega\propto\frac{1}{\sqrt{\tau}}}
```

📐 Combinando: $I_A=\sqrt{\tau/(Kc)}$, y de $V_T=KcI_A\omega+I_A(R_A+R_S)$:

```math
\omega=\frac{V_T}{\sqrt{Kc\,\tau}}-\frac{R_A+R_S}{Kc}
```

```
  ω │╲
    │ ╲                 ← HIPÉRBOLA, no recta
    │  ╲
    │    ╲___
    │        ────────____
    └──────────────────────► τ
    ↑
    ω → ∞ cuando τ → 0  ¡EMBALAMIENTO!
```

**Ejemplo 3.3** — Motor serie de 250 V, $R_A+R_S=0.4\ \Omega$, $K c=0.04$ V·s/(rad·A).

| $I_A$ [A] | $E_A$ [V] | $\omega$ [rad/s] | $n$ [rpm] | $\tau$ [N·m] |
|---|---|---|---|---|
| **5** (casi vacío) | 248 | 1240 | **11 841** ⚠️ | 1.0 |
| 25 | 240 | 240 | 2292 | 25.0 |
| 50 (nominal) | 230 | 115 | 1098 | 100.0 |
| 75 | 220 | 73.3 | 700 | 225.0 |
| 100 | 210 | 52.5 | 501 | 400.0 |

**Lee la tabla con atención:**
- **Al doble de corriente (50→100 A), el par se CUADRUPLICA** (100→400 N·m). Ningún otro
  motor hace eso.
- **En vacío, la velocidad se dispara a casi 12 000 rpm** → el rotor se desintegra por
  fuerza centrífuga.

> 🔴🔴 **REGLA DE SEGURIDAD: un motor serie NUNCA debe arrancarse sin carga, y NUNCA debe
> acoplarse por banda o cadena** (si se rompe, queda sin carga). **Siempre acoplamiento
> directo o engranes.** Esto es de examen y es real: motores serie se han despedazado así.

**Dónde se usa el motor serie:** 🔧 tracción eléctrica (trenes, tranvías, montacargas),
arrancadores (*starters*) de automóvil, grúas, malacates, taladros. Todo lo que necesita
**par brutal desde cero** y siempre tiene carga.

### 3.8.3 Motor compuesto

**Acumulativo:** curva **intermedia** entre shunt y serie. Buen par de arranque (por el
campo serie) pero con velocidad en vacío **limitada** (por el campo shunt). Es el
compromiso práctico: prensas, elevadores, compresores, laminadores.

**Diferencial:** las fmm se restan → al aumentar la carga, $\phi$ baja → $\omega$ **sube**.
Con carga suficiente, **inestable y embala**. Solo aparece como pregunta conceptual.

### 3.8.4 Comparación final

| | **Serie** | **Derivación** | **Compuesto acum.** |
|---|---|---|---|
| Par de arranque | ⭐⭐⭐ Excelente ($\propto I^2$) | ⭐ Moderado | ⭐⭐ Muy bueno |
| Regulación de velocidad | ✘ Muy mala | ⭐⭐⭐ Excelente (3–5 %) | ⭐⭐ Buena |
| ¿Embala en vacío? | **SÍ, peligroso** | No | No |
| Aplicación típica | tracción, grúas | ventiladores, bombas, máquinas-herramienta | elevadores, prensas |

---

## 3.9 Arranque, control de velocidad y frenado

### 3.9.1 El problema del arranque

En reposo, $\omega=0$, luego **$E_A=0$**, y entonces:

```math
I_{arranque}=\frac{V_T}{R_A}
```

**Ejemplo 3.4** — Con el motor del Ejemplo 3.1:

```math
I_{arr}=\frac{250}{0.25}=1000\ \text{A}=\mathbf{25\times I_{nominal}}
```

Eso quema el inducido, funde las escobillas y hunde el voltaje de la red.

**Las soluciones:**

1. **Resistencia de arranque en serie**, retirada por pasos conforme el motor acelera y
   $E_A$ crece. Para limitar a $2I_{nom}=80$ A se necesita
   $R_{total}=250/80=3.125\ \Omega$, es decir
   $R_{arranque}=3.125-0.25=\mathbf{2.875\ \Omega}$.
   Los arrancadores clásicos tienen 3–5 pasos con contactores temporizados.
2. **Arranque a voltaje reducido** (fuente variable, rampa). Es lo moderno.
3. 🔧 **Control PWM con puente H** — lo que usarás en robótica. Se arranca con ciclo de
   trabajo bajo y se sube en rampa. El propio PWM **es** el arranque a voltaje reducido.

> 💡 **Siempre arranca con el reóstato de campo en su mínimo (máximo $\phi$).** Así el par
> de arranque es máximo y la corriente, para un par dado, es mínima.

### 3.9.2 Control de velocidad — los tres métodos

De la ecuación $\omega=\dfrac{V_T-I_AR_A}{K\phi}$ hay exactamente **tres** perillas:

#### (a) Control por voltaje de armadura $V_T$ — **el bueno**

- **Rango:** desde 0 hasta la velocidad **base** (nominal).
- **$\phi$ se mantiene máximo** → $\tau_{max}=K\phi I_{A,max}$ **constante**.
- Régimen de **PAR CONSTANTE**.
- **Alta eficiencia** (no se disipa nada extra), excelente controlabilidad.
- 🔧 Se implementa con **PWM** (robótica, CNC) o **rectificador controlado por tiristores**
  (industria pesada). **Es el método universal hoy.**

#### (b) Control por flujo (reóstato de campo) — **para ir MÁS RÁPIDO**

- **Al bajar $I_F$**, baja $\phi$, y como $\omega\propto1/\phi$: **la velocidad SUBE**.
- **Rango:** de la velocidad base hacia **arriba** (típicamente hasta 3–4× la base).
- Pero $\tau_{max}=K\phi I_{A,max}$ **baja** proporcionalmente.
- Régimen de **POTENCIA CONSTANTE** (porque $P=\tau\omega$, y si $\tau$ baja igual que
  $\omega$ sube, el producto no cambia).
- Muy eficiente (el campo maneja poca potencia).

> 🔴🔴 **NUNCA abras el circuito de campo de un motor shunt en marcha.** $I_F\to0$ →
> $\phi\to\phi_{remanente}$ (casi cero) → $\omega=E_A/(K\phi)\to\infty$: **el motor embala y
> se destruye**. Por eso los motores shunt llevan un **relé de pérdida de campo**. Es la
> falla más famosa de esta unidad y sale en examen.

#### (c) Resistencia en serie con el inducido — **el malo**

- Funciona (baja la velocidad), pero **disipa toda la energía en calor**.
- Mala regulación (la velocidad varía mucho con la carga).
- Solo se usa en equipos viejos y muy pequeños.

### 📊 El diagrama completo de operación (memorízalo, es de examen)

```
  τ, P │
       │        PAR CONSTANTE     │   POTENCIA CONSTANTE
       │  ┌─────────────────────┐ │
   τ   │  │      τ = cte        │ │╲       τ ∝ 1/n
       │  │                     │ │ ╲___
       │  │       P ∝ n      ___│ │──────────── P = cte
       │  │           ______/   │ │
       │  └──────────────────────┘│
       └───────────────────────────────────────► n
         ←─ control por V_T ──→  n_base  ←─ control por φ ─→
```

### 3.9.3 Frenado

| Método | Cómo | Energía | Uso |
|---|---|---|---|
| **Dinámico (reostático)** | se desconecta la fuente y se conecta una **resistencia** al inducido; el motor actúa como generador y disipa en $R$ | se **quema** en calor | el más común; frenado suave |
| **Regenerativo** | se hace $E_A>V_T$ (bajando $V_T$ o subiendo $n$) → la corriente se **invierte** → **devuelve energía a la fuente** | se **recupera** | 🔧 autos eléctricos, elevadores, trenes |
| **Contracorriente (plugging)** | se **invierte la polaridad** de la fuente estando en marcha | máxima disipación; corriente enorme (¡se necesita $R$ limitadora!) | paro de emergencia |

📐 **Por qué el frenado regenerativo funciona:** $I_A=\dfrac{V_T-E_A}{R_A}$. Si $E_A>V_T$,
entonces $I_A<0$: la corriente cambia de sentido. Con $I_A$ negativa, $\tau=K\phi I_A$
también es negativo (**frena**) y $P=V_TI_A$ es negativa (**entrega** potencia a la fuente).
**Un motor bajando una carga es literalmente un generador.** 🔧

---

## 3.10 Pérdidas y eficiencia

Las mismas cuatro familias de §1.9:

| Pérdida | Expresión | Depende de |
|---|---|---|
| Cobre del inducido | $I_A^2R_A$ | carga ($I_A^2$) |
| Cobre del campo | $I_F^2R_F=V_TI_F$ (shunt) o $I_A^2R_S$ (serie) | fijo (shunt) / carga (serie) |
| Escobillas | $\approx2\ \text{V}\times I_A$ | carga |
| Núcleo | histéresis + Foucault en el rotor | $n$ y $\phi$ |
| Mecánicas | fricción de rodamientos y escobillas + ventilación | $n$ |
| Dispersas | ≈ 1 % de la salida | carga |

**Flujo de potencia de un MOTOR de CD:**

```math
P_{ent}=V_TI_L \xrightarrow{-P_{Cu,campo}-P_{Cu,ind}-P_{esc}} P_{conv}=E_AI_A=\tau_{ind}\omega \xrightarrow{-P_{\text{núcleo}}-P_{mec}-P_{disp}} P_{sal}=\tau_{carga}\,\omega
```

**Flujo de potencia de un GENERADOR de CD:** exactamente el mismo diagrama **leído de
derecha a izquierda**.

```math
\eta=\frac{P_{sal}}{P_{ent}}\times100\ \%
```

**Ejemplo 3.5** — Motor shunt del Ejemplo 3.1 con $R_F=125\ \Omega$, $P_{\text{núcleo}}+P_{mec}=400$ W.

```math
I_F=\frac{250}{125}=2\ \text{A}\qquad I_L=I_A+I_F=40+2=42\ \text{A}
```

```math
P_{ent}=250(42)=10\,500\ \text{W}
```

```math
P_{Cu,campo}=250(2)=500\ \text{W}\qquad P_{Cu,ind}=40^2(0.25)=400\ \text{W}
```

```math
P_{conv}=E_AI_A=240(40)=9600\ \text{W}\quad\checkmark\ (10\,500-500-400=9600)
```

```math
P_{sal}=9600-400=9200\ \text{W}=12.3\ \text{HP}
```

```math
\eta=\frac{9200}{10\,500}=\mathbf{87.6\ \%}
```

---

## 3.11 Modelo dinámico y control (el puente a Mecatrónica) 🔧

Aquí es donde esta unidad se conecta con **Ecuaciones Diferenciales**, con **Electrónica
Analógica/Digital** y con la materia de **Control** que llevarás después.

### Las cuatro ecuaciones del motor de CD de imán permanente

```math
\text{(1) Eléctrica:}\quad v(t)=R_Ai(t)+L_A\frac{di}{dt}+K_e\,\omega(t)
```

```math
\text{(2) Par:}\quad \tau_e(t)=K_t\,i(t)
```

```math
\text{(3) Mecánica:}\quad J\frac{d\omega}{dt}=\tau_e(t)-B\omega(t)-\tau_L(t)
```

```math
\text{(4) Posición:}\quad \frac{d\theta}{dt}=\omega(t)
```

Es un **sistema de EDOs lineales acopladas**. Justamente lo de tu materia de Ecuaciones
Diferenciales, pero con nombres de ingeniería.

### Función de transferencia (aplicando Laplace, con $\tau_L=0$)

```math
\frac{\Omega(s)}{V(s)}=\frac{K_t}{(L_As+R_A)(Js+B)+K_tK_e}
```

**Es un sistema de segundo orden.** Y como casi siempre $L_A/R_A \ll J/B$ (la constante de
tiempo **eléctrica** es mucho más rápida que la **mecánica**), se aproxima a primer orden:

```math
\frac{\Omega(s)}{V(s)}\approx\frac{K_t/(R_AB+K_tK_e)}{\tau_m s+1}, \qquad \tau_m=\frac{R_AJ}{R_AB+K_tK_e}
```

**Las dos constantes de tiempo:**
- **Eléctrica** $\tau_e=L_A/R_A$: típicamente **0.1–5 ms**.
- **Mecánica** $\tau_m$: típicamente **10–500 ms**.

Su separación (~100×) es lo que permite el **control en cascada**: un lazo interno rápido
de corriente (= par) y un lazo externo lento de velocidad o posición. Es la arquitectura
estándar de **todo servoaccionamiento**.

### Cómo se maneja en la práctica

- **Puente H** (4 transistores) para poder girar en ambos sentidos y frenar.
- **PWM** a 10–25 kHz: el promedio del voltaje conmutado equivale a un voltaje de CD
  variable. La inductancia $L_A$ hace de filtro y alisa la corriente.
- **Encoder** o **tacogenerador** para realimentar velocidad/posición.
- **Sensor de corriente** (shunt o Hall) para el lazo de par — que es lo mismo que un lazo
  de corriente, porque $\tau=K_ti$.

> 🔑 **La razón profunda de por qué el motor de CD es el rey del control:** en él,
> **par y flujo son independientes por construcción**. El conmutador mantiene siempre a 90°
> el campo del rotor respecto al del estator, que es el ángulo de par máximo. Controlar
> $i_A$ es controlar el par directamente, sin más.
> Lograr esa misma independencia en un motor de CA es exactamente lo que hace el **control
> vectorial (FOC)**, que verás en §5.9 y §6.4. **El FOC existe para que un motor de CA se
> comporte como uno de CD.**

---

## 3.12 Problemas propuestos

**P3.1** Un generador de CD de 6 polos, devanado imbricado, 720 conductores, gira a 1200 rpm
con $\phi=0.025$ Wb/polo. Halla $E_A$. ¿Y si el devanado fuera ondulado?

**P3.2** Motor shunt de 120 V, $R_A=0.2\ \Omega$, $R_F=60\ \Omega$. A plena carga
$I_L=32$ A y $n=1500$ rpm. Halla: (a) $I_F$, $I_A$, $E_A$, $K\phi$; (b) el par desarrollado;
(c) la velocidad en vacío ($I_A\approx0$) y la regulación de velocidad.

**P3.3** El motor de P3.2 se arranca directo a 120 V. (a) ¿Cuál es la corriente de arranque?
(b) ¿Qué resistencia debe agregarse para limitarla a 2.5 veces la nominal del inducido?

**P3.4** El motor de P3.2 opera con la misma carga (mismo par). Se reduce el flujo un 15 %
con el reóstato de campo. Halla la nueva $I_A$ y la nueva velocidad.

**P3.5** Motor serie de 220 V con $R_A+R_S=0.5\ \Omega$. A 40 A gira a 800 rpm. Suponiendo
$\phi\propto I_A$ (sin saturación), halla la velocidad y el par relativo cuando la corriente
baja a 20 A.

**P3.6** 🔴 Explica qué le pasa a un motor shunt en marcha si: (a) se abre el circuito de
campo; (b) se abre el circuito de armadura; (c) se duplica la carga mecánica.

**P3.7** Un motor de CD de 240 V, $R_A=0.4\ \Omega$, gira a 1000 rpm con $I_A=50$ A
bajando una carga. Si por la inercia de la carga la velocidad sube a 1300 rpm manteniendo
$V_T$, ¿qué ocurre? Cuantifica la corriente y la potencia.

**P3.8** 🔧 Un motor PMDC de catálogo tiene $K_V=470$ rpm/V y $R_A=0.35\ \Omega$, alimentado
a 12 V. (a) Halla $K_e$ en V·s/rad y $K_t$ en N·m/A. (b) ¿Cuál es la velocidad en vacío?
(c) ¿Cuál es el par de arranque (*stall torque*)? (d) ¿A qué velocidad entrega la potencia
mecánica máxima y cuánto vale?

<details>
<summary><b>Respuestas</b></summary>

**P3.1** Imbricado: $a=P=6$. $E_A=\dfrac{ZP\phi n}{60a}=\dfrac{720(6)(0.025)(1200)}{60(6)}=\mathbf{360\ V}$.
Ondulado: $a=2$ → $E_A=\dfrac{720(6)(0.025)(1200)}{60(2)}=\mathbf{1080\ V}$ (3× más, porque $a$ pasó de 6 a 2).

**P3.2** (a) $I_F=120/60=2$ A; $I_A=32-2=30$ A; $E_A=120-30(0.2)=114$ V;
$\omega=2\pi(1500)/60=157.1$ rad/s; $K\phi=114/157.1=\mathbf{0.7257}$ V·s/rad.
(b) $\tau=0.7257(30)=\mathbf{21.77\ \text{N}\cdot\text{m}}$.
(c) En vacío $E_A\approx120$ V → $n_0=1500(120/114)=\mathbf{1578.9\ \text{rpm}}$;
$\text{RV}_n=(1578.9-1500)/1500=\mathbf{5.26\ \%}$.

**P3.3** (a) $I_{arr}=120/0.2=\mathbf{600\ A}=20\times I_A$ nominal. **Destructivo.**
(b) Límite $=2.5(30)=75$ A → $R_{tot}=120/75=1.6\ \Omega$ → $R_{ext}=1.6-0.2=\mathbf{1.4\ \Omega}$.

**P3.4** Mismo par: $\tau=K\phi I_A$ → si $K\phi$ baja a $0.85(0.7257)=0.6168$, entonces
$I_A=21.77/0.6168=\mathbf{35.3\ A}$ (¡la corriente **sube** 18 %!).
$E_A=120-35.3(0.2)=112.9$ V → $\omega=112.9/0.6168=183.0$ rad/s → $n=\mathbf{1747\ \text{rpm}}$.
**Bajar el flujo 15 % subió la velocidad 16.5 % y la corriente 18 %.** Este es el precio del
control por campo: más velocidad, más corriente, más calentamiento.

**P3.5** A 40 A: $E_{A1}=220-40(0.5)=200$ V. Con $\phi\propto I_A$: $E_A=K'I_A\omega$ →
$K'=200/(40\times83.78)=0.0597$.
A 20 A: $E_{A2}=220-20(0.5)=210$ V → $\omega_2=210/(0.0597\times20)=175.9$ rad/s →
$n_2=\mathbf{1680\ \text{rpm}}$ (más del doble).
Par: $\tau\propto I_A^2$ → $\tau_2/\tau_1=(20/40)^2=\mathbf{0.25}$ (la cuarta parte).

**P3.6** (a) **Embalamiento.** $\phi$ cae al remanente → $\omega=E_A/(K\phi)$ se dispara →
la máquina se destruye por fuerza centrífuga. *(Y en el instante inicial $E_A$ no puede caer
de golpe, así que $I_A$ también se dispara.)* **La falla más peligrosa del motor shunt.**
(b) El motor **se detiene** (sin $I_A$ no hay par). El campo sigue energizado; no hay daño.
(c) $I_A$ se duplica aproximadamente (porque $\tau=K\phi I_A$ con $\phi$ constante), $E_A$
baja un poco más por la mayor caída $I_AR_A$, y la velocidad **baja levemente** (3–5 %).
El motor **se estabiliza solo** en un nuevo punto: esa es la ventaja del shunt.

**P3.7** A 1000 rpm con $I_A=50$ A: $E_{A1}=240-50(0.4)=220$ V → $K\phi=220/104.7=2.101$.
A 1300 rpm: $E_{A2}=2.101(136.1)=286\ \text{V} > 240$ V.

```math
I_A=\frac{240-286}{0.4}=\mathbf{-115\ A}
```

**La corriente se invirtió: la máquina pasó a GENERADOR.** Devuelve
$P=240(115)=\mathbf{27.6\ kW}$ a la fuente y produce un **par de frenado** de
$2.101(115)=241.6$ N·m. Esto es **frenado regenerativo**: exactamente lo que ocurre cuando
un auto eléctrico baja una pendiente. 🔧
*(Nota: 115 A es mucho; en la práctica el controlador limita esta corriente.)*

**P3.8** (a) $K_V=470$ rpm/V → $K_e=\dfrac{1}{470}\ \text{V/rpm}=\dfrac{60}{2\pi(470)}=\mathbf{0.02032\ \text{V}\cdot\text{s/rad}}$.
En SI, $K_t=K_e=\mathbf{0.02032\ \text{N}\cdot\text{m/A}}$.
(b) En vacío ideal $I_A\to0$, $E_A\to12$ V → $\omega_0=12/0.02032=590.6$ rad/s =
$\mathbf{5640\ \text{rpm}}$ (= $470\times12$ ✔).
(c) *Stall*: $\omega=0$, $I_{stall}=12/0.35=34.3$ A → $\tau_{stall}=0.02032(34.3)=\mathbf{0.697\ \text{N}\cdot\text{m}}$.
(d) La curva $\tau$-$\omega$ de un PMDC es una **recta** entre $(\tau_{stall},0)$ y
$(0,\omega_0)$. La potencia $P=\tau\omega$ es una parábola con máximo **justo a la mitad**:

```math
\omega=\frac{\omega_0}{2}=295.3\ \text{rad/s}=\mathbf{2820\ \text{rpm}},\quad \tau=\frac{\tau_{stall}}{2}=0.348\ \text{N}\cdot\text{m}
```

```math
P_{max}=0.348(295.3)=\mathbf{102.9\ W}
```

*(La eficiencia máxima ocurre en otro punto, a velocidad más alta — normalmente a ~80–90 %
de $\omega_0$. Máxima potencia ≠ máxima eficiencia: en el punto de $P_{max}$ la eficiencia es
apenas ~50 %.)* 🔧

</details>

---

**Anterior:** [← Unidad 2](02-transformadores.md) · **Siguiente:** [Unidad 4 — Máquinas síncronas →](04-maquinas-sincronas.md)
