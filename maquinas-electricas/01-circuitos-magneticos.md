# Unidad 1 — Circuitos magnéticos y conversión de energía

> **Por qué esta unidad primero:** un transformador, un motor de CD, un motor de inducción
> y un servomotor son, por dentro, **el mismo objeto**: hierro con bobinas. Lo que aprendas
> aquí no se vuelve a explicar; se da por sabido en las unidades 2 a 6.

**Contenido**

- [§1.1 La analogía que lo resuelve todo](#11-la-analogía-que-lo-resuelve-todo)
- [§1.2 Reluctancia y Ley de Hopkinson](#12-reluctancia-y-ley-de-hopkinson)
- [§1.3 Circuitos magnéticos en serie y en paralelo. El entrehierro](#13-circuitos-magnéticos-en-serie-y-en-paralelo-el-entrehierro)
- [§1.4 Curva de magnetización y saturación](#14-curva-de-magnetización-y-saturación)
- [§1.5 Histéresis y sus pérdidas](#15-histéresis-y-sus-pérdidas)
- [§1.6 Corrientes de Foucault y por qué el núcleo es laminado](#16-corrientes-de-foucault-y-por-qué-el-núcleo-es-laminado)
- [§1.7 Inductancia y energía almacenada](#17-inductancia-y-energía-almacenada)
- [§1.8 Fuerza y par de origen magnético](#18-fuerza-y-par-de-origen-magnético)
- [§1.9 Conversión electromecánica de energía](#19-conversión-electromecánica-de-energía-el-balance-general)
- [§1.10 Problemas propuestos](#110-problemas-propuestos)

---

## 1.1 La analogía que lo resuelve todo

Ya sabes resolver circuitos eléctricos (Análisis de Circuitos Eléctricos). Resulta que un
circuito magnético se resuelve **con exactamente las mismas herramientas**, porque las
ecuaciones tienen la misma forma matemática.

| Circuito **eléctrico** | Circuito **magnético** | Comentario |
|---|---|---|
| fem $V$ [V] | **fmm** $\mathcal F = Ni$ [A·v] | lo que empuja |
| corriente $I$ [A] | **flujo** $\Phi$ [Wb] | lo que fluye |
| resistencia $R=\dfrac{l}{\sigma A}$ [Ω] | **reluctancia** $\mathcal R=\dfrac{l}{\mu A}$ [A·v/Wb] | lo que se opone |
| conductividad $\sigma$ | permeabilidad $\mu$ | qué tan bueno es el material |
| $V=IR$ (Ohm) | $\mathcal F=\Phi\mathcal R$ (**Hopkinson**) | la ley fundamental |
| LCK: $\sum I=0$ en un nodo | $\sum\Phi=0$ en un nodo | por Gauss magnética |
| LVK: $\sum V=0$ en una malla | $\sum\mathcal F=\sum\Phi\mathcal R$ | por Ampère |
| conductancia $G=1/R$ | **permeancia** $\mathcal P=1/\mathcal R$ | el inverso |

**Traducción práctica:** si sabes resolver un divisor de voltaje, sabes resolver un
circuito magnético. Cambias los nombres y ya.

### Dónde falla la analogía (esto lo preguntan en examen)

La analogía es **útil pero imperfecta**. Cuatro diferencias reales:

1. **No hay aislantes magnéticos.** La resistividad eléctrica varía en $10^{20}$ entre
   cobre y vidrio; la permeabilidad varía solo en ~$10^4$ entre hierro y aire. Por eso
   siempre hay **flujo de dispersión** (fugas por el aire) — el equivalente sería un
   circuito eléctrico cuyos cables tienen aislamiento mediocre. Ese flujo disperso es el
   origen de $X_1$ y $X_2$ en el transformador (§2.4) y de la reactancia de dispersión en
   todos los motores.
2. **$\mu$ no es constante.** $\mathcal R$ depende del flujo que ella misma conduce
   (**saturación**, §1.4). Es un circuito **no lineal**. Un resistor de 10 Ω siempre vale
   10 Ω; una reluctancia no.
3. **El flujo no disipa energía.** Mantener $\Phi$ constante en un núcleo con CD no cuesta
   potencia (solo cuesta el $I^2R$ del cobre). Mantener $I$ en un resistor sí. La
   reluctancia **no es un elemento disipativo**: se parece más a un inductor.
4. **Hay memoria.** Por la histéresis (§1.5), el estado actual depende de la historia
   pasada. Ninguna resistencia hace eso.

---

## 1.2 Reluctancia y Ley de Hopkinson

```math
\boxed{\mathcal F = \Phi\,\mathcal R} \qquad \mathcal R=\frac{l}{\mu A}=\frac{l}{\mu_r\mu_0 A}\ \left[\frac{\text{A}\cdot\text{v}}{\text{Wb}}\right]
```

📐 **De dónde sale** (dos líneas, de Ampère y de la definición de flujo):

```math
\mathcal F = Ni = H\,l = \frac{B}{\mu}\,l = \frac{\Phi/A}{\mu}\,l = \Phi\underbrace{\frac{l}{\mu A}}_{\mathcal R}
```

**Lo que dice la fórmula de $\mathcal R$:**

- Más **largo** el camino → más reluctancia (más difícil).
- Más **área** → menos reluctancia (más fácil).
- Más **permeable** el material → menos reluctancia.

Todo idéntico a $R=l/(\sigma A)$.

### La longitud media

En un núcleo rectangular no todas las líneas de campo recorren la misma distancia (las de
adentro recorren menos). Se usa la **trayectoria media**: la línea que pasa por el centro
de la sección transversal.

```
   ┌───────────────────┐
   │  ┌─────────────┐  │      lc = perímetro de la línea punteada
   │  ┊ - - - - - - ┊  │         (por el centro del material)
   │  ┊             ┊  │
   │  ┊ - - - - - - ┊  │
   │  └─────────────┘  │
   └───────────────────┘
```

Para un núcleo rectangular de dimensiones exteriores $a\times b$ y espesor de "pata" $t$:
$l_c=2(a-t)+2(b-t)$.

---

## 1.3 Circuitos magnéticos en serie y en paralelo. El entrehierro

### 1.3.1 Reglas

**En serie** (mismo flujo por todas las secciones):

```math
\mathcal R_{eq}=\mathcal R_1+\mathcal R_2+\cdots \qquad \mathcal F_{total}=\Phi(\mathcal R_1+\mathcal R_2+\cdots)
```

**En paralelo** (misma fmm, el flujo se reparte):

```math
\frac{1}{\mathcal R_{eq}}=\frac{1}{\mathcal R_1}+\frac{1}{\mathcal R_2}+\cdots
```

**Fuentes de fmm en serie:** si dos bobinas están sobre el mismo núcleo,
$\mathcal F_{total}=N_1i_1\pm N_2i_2$. El signo depende del sentido de devanado (marcas de
polaridad / puntos). **Este detalle es exactamente lo que gobierna el transformador (§2)**.

### 1.3.2 El entrehierro: el protagonista silencioso

Un **entrehierro** (air gap) es una interrupción de aire en el camino magnético. Existe
obligatoriamente en toda máquina rotatoria (el rotor tiene que poder girar) y a propósito
en electroimanes, relés y reactores.

**Lo importante:** como $\mu_{aire}=\mu_0$ y $\mu_{hierro}=\mu_r\mu_0$ con $\mu_r\sim4000$,
**un milímetro de aire estorba lo mismo que 4 metros de hierro.**

**Ejemplo 1.1 — El cálculo que debes saber hacer dormido**

Núcleo de acero, sección cuadrada de 5 cm × 5 cm, longitud media del hierro
$l_c=60$ cm, entrehierro $l_g=0.5$ cm, $N=200$ vueltas, $\mu_r=4000$.
**¿Qué corriente se necesita para tener $B=1.0$ T en el entrehierro?**

**Paso 1 — Flujo** (es el mismo en hierro y aire; están en serie):

```math
A=0.05\times0.05=2.5\times10^{-3}\ \text{m}^2 \qquad \Phi=BA=1.0\times2.5\times10^{-3}=2.5\ \text{mWb}
```

**Paso 2 — Reluctancia del hierro:**

```math
\mathcal R_c=\frac{0.60}{(4000)(4\pi\times10^{-7})(2.5\times10^{-3})}=\frac{0.60}{1.2566\times10^{-5}}=4.775\times10^{4}\ \text{A}\cdot\text{v/Wb}
```

**Paso 3 — Reluctancia del entrehierro:**

```math
\mathcal R_g=\frac{0.005}{(4\pi\times10^{-7})(2.5\times10^{-3})}=\frac{0.005}{3.1416\times10^{-9}}=1.5915\times10^{6}\ \text{A}\cdot\text{v/Wb}
```

**Paso 4 — Serie:**

```math
\mathcal R_{eq}=4.775\times10^{4}+1.5915\times10^{6}=1.6393\times10^{6}\ \text{A}\cdot\text{v/Wb}
```

**Paso 5 — fmm y corriente:**

```math
\mathcal F=\Phi\mathcal R_{eq}=(2.5\times10^{-3})(1.6393\times10^{6})=4098\ \text{A}\cdot\text{v}
```

```math
i=\frac{\mathcal F}{N}=\frac{4098}{200}=\mathbf{20.5\ A}
```

### 🔑 La lección del ejemplo (no la olvides)

```math
\frac{\mathcal R_g}{\mathcal R_{eq}}=\frac{1.5915\times10^6}{1.6393\times10^6}=\mathbf{97.1\ \%}
```

**El 0.5 cm de aire se lleva el 97 % de la fmm; los 60 cm de hierro solo el 2.9 %.**
Repartición de la fmm: 3979 A·v en el aire, 119 A·v en el hierro.

Tres consecuencias que verás una y otra vez:

1. **En una máquina real, el entrehierro domina el diseño magnético.** Por eso el
   entrehierro de un motor de inducción es de 0.3–1 mm: cada décima de milímetro extra
   cuesta corriente magnetizante y empeora el factor de potencia.
2. **Como $\mathcal R_g$ es lineal y enorme, "linealiza" el circuito.** Un núcleo con
   entrehierro se satura mucho menos: por eso los inductores de potencia de tu Electrónica
   Analógica tienen un gap. 🔧
3. **Si un problema tiene entrehierro, casi puedes despreciar el hierro** para una
   estimación rápida. Ojo: en examen, calcúlalo igual salvo que digan "núcleo ideal".

### 1.3.3 Corrección por dispersión de bordes (fringing)

En el entrehierro las líneas de campo se "abren", así que el área efectiva es mayor que la
del núcleo. La corrección práctica estándar es sumar $l_g$ a cada dimensión:

```math
A_g\approx(a+l_g)(b+l_g)
```

En el ejemplo: $A_g=(0.055)(0.055)=3.025\times10^{-3}$ m², lo que baja $\mathcal R_g$ a
$1.315\times10^6$ y la corriente a **17.0 A** (¡17 % menos!). No es despreciable.

> ⚠️ La corrección solo vale si $l_g$ es pequeño frente a las dimensiones de la sección.
> Si el gap es grande, el flujo se dispersa tanto que el modelo de circuito magnético deja
> de servir y hay que ir a elemento finito (FEM).

### 1.3.4 Receta general para resolver un circuito magnético

**Caso A — Te dan el flujo (o $B$) y piden la corriente:** es **directo**.
$\Phi\rightarrow$ cada $B_k = \Phi/A_k \rightarrow$ cada $H_k$ (por curva B-H o $H=B/\mu$)
$\rightarrow \mathcal F=\sum H_k l_k \rightarrow i=\mathcal F/N$.

**Caso B — Te dan la corriente y piden el flujo:** es **iterativo** si hay saturación,
porque $\mu$ depende de $B$ que depende de $\Phi$ que es lo que buscas.
Método: supón $\Phi$, calcula $\mathcal F$ necesaria, compara con $Ni$, corrige. Dos o tres
iteraciones bastan. (Aquí es donde tus **Métodos Numéricos** sirven de verdad: es punto
fijo o Newton-Raphson.)

> 🔴 **Error clásico:** usar $\mu_r$ constante cuando el problema entrega una **curva de
> magnetización**. Si te dan la curva, es porque **quieren** que la uses. Usar $\mu_r$
> constante ahí es respuesta incorrecta aunque el procedimiento se vea bonito.

---

## 1.4 Curva de magnetización y saturación

### 1.4.1 Qué pasa dentro del hierro

El hierro está dividido en **dominios magnéticos**: regiones microscópicas donde todos los
momentos magnéticos ya apuntan en la misma dirección. En un pedazo desmagnetizado, los
dominios apuntan en direcciones aleatorias y se cancelan.

Al aplicar $H$ ocurren tres etapas:

| Etapa | Zona de la curva | Qué pasa microscópicamente |
|---|---|---|
| 1 | tramo inicial, pendiente creciente | los dominios ya alineados **crecen** a costa de los demás (movimiento reversible de paredes) |
| 2 | tramo casi recto, pendiente máxima | movimiento irreversible de paredes: saltos de Barkhausen |
| 3 | **codo y saturación** | ya casi todos los dominios están alineados; **queda poco por alinear** |

Cuando **todos** los dominios están alineados, subir más $H$ solo añade la contribución
del vacío. La curva se vuelve una recta de pendiente $\mu_0$: prácticamente plana.

```
 B [T]
 2.0│                    ┌────────────  ← saturación (pendiente ≈ μ₀)
    │                ╱
 1.5│            ╱          ← CODO (knee): aquí se diseña
    │        ╱
 1.0│     ╱                 ← zona lineal (μ máxima)
    │   ╱
 0.5│  ╱
    │ ╱
 0.0└──────────────────────────────► H [A·v/m]
```

### 1.4.2 Consecuencias de la saturación (todas aparecen en la materia)

- **$\mu_r$ no es un número, es una función de $B$.** Puede valer 8000 en la zona lineal y
  caer a 100 en saturación profunda.
- **Se diseña justo antes del codo** (típicamente $B_{max}=1.4$–$1.7$ T en acero al
  silicio). Más abajo desperdicias hierro; más arriba la corriente se dispara.
- 🔴 **La corriente de magnetización se vuelve NO senoidal.** Si el flujo es senoidal
  (porque el voltaje lo es, por Faraday) y la relación $B$-$H$ es curva, entonces la
  corriente tiene **picos** y contiene fuerte **3.ª armónica**. Este es el origen de las
  armónicas en transformadores (§2.4) y de por qué existen los devanados en Δ para
  atraparlas (§2.10).
- **Limita el par máximo de los motores.** Aunque metas más corriente, el flujo ya no crece
  y el par deja de aumentar proporcionalmente.

### 1.4.3 Cómo usar una curva de magnetización dada

Si el problema te da la curva $B$ vs $H$ (o vs $\mathcal F$/$l$):

1. Calcula $B_k=\Phi/A_k$ en cada tramo.
2. **Lee** $H_k$ de la curva (no la calcules).
3. $\mathcal F_{total}=\sum H_kl_k$ (¡suma de caídas, como LVK!).
4. Para el entrehierro **siempre** usa $H_g=B_g/\mu_0$ — el aire nunca satura.

---

## 1.5 Histéresis y sus pérdidas

### 1.5.1 El lazo

Si magnetizas el hierro, lo desmagnetizas y vuelves, **no regresas por el mismo camino**.
El material "recuerda".

```
       B
       │      ╭────────── Bsat
   Br ─┤   ╱─╯               Br = magnetismo REMANENTE
       │  │                       (B que queda con H = 0)
       │  │
  ─────┼──┼──────────► H       Hc = fuerza COERCITIVA
       │ Hc                        (H necesario para llevar B a 0)
       │  │
       │ ╰─╱
       │────────╯
```

| Parámetro | Nombre | Significado |
|---|---|---|
| $B_r$ | **remanencia** | el imán que queda al quitar la corriente |
| $H_c$ | **coercitividad** | cuánto cuesta borrarlo |
| Área del lazo | **energía perdida por ciclo**, en J/m³ | 📐 se demuestra abajo |

**Materiales blandos** (*soft*): lazo **delgado**, $H_c$ pequeño. Fáciles de magnetizar y
desmagnetizar → poca pérdida → **núcleos de transformadores y motores**. Ej.: acero al
silicio, permalloy, ferritas.

**Materiales duros** (*hard*): lazo **ancho**, $H_c$ grande. Difíciles de desmagnetizar →
**imanes permanentes**. Ej.: alnico, ferrita cerámica, SmCo, **NdFeB** (el de los BLDC y
servos). 🔧

> 💡 El **magnetismo residual $B_r$** no es solo teoría: es lo que permite que un generador
> de CD en derivación **se autoexcite** (§3.7). Sin ese remanente, el generador nunca
> arranca y hay que "cebarlo" con una batería.

### 1.5.2 Por qué el área del lazo es la energía perdida

📐 La energía que entrega la fuente al campo por unidad de volumen, entre dos estados:

```math
w=\int H\,dB \quad\left[\frac{\text{J}}{\text{m}^3}\right]
```

Recorrer un ciclo completo del lazo hace que esa integral **no valga cero** (porque el
camino de ida difiere del de vuelta). Lo que sobra es el **área encerrada**, y se convierte
en **calor**. Es energía gastada en mover paredes de dominio contra el rozamiento interno
del cristal.

```math
P_h = (\text{área del lazo})\times f\times(\text{volumen})
```

De ahí la **fórmula empírica de Steinmetz**:

```math
\boxed{P_h=k_h\,f\,B_{max}^{\,n}} \qquad n\approx1.5-2.5\ \ (\text{típico }1.6)
```

**Depende linealmente de $f$**: cada ciclo cuesta la misma área, y hay $f$ ciclos por segundo.

### 1.5.3 Cómo se reduce

- Acero al silicio de grano orientado (GO), donde los cristales se alinean con el flujo.
- Recocido después del troquelado (el corte introduce esfuerzos que empeoran la histéresis
  — conexión directa con **Procesos de Fabricación** y **Ciencia de Materiales**).
- Aleaciones amorfas (*metglas*): pérdidas hasta 70 % menores; se usan en transformadores
  de distribución de alta eficiencia.

---

## 1.6 Corrientes de Foucault y por qué el núcleo es laminado

### 1.6.1 El problema

El núcleo de hierro **también es un conductor eléctrico**. Un flujo variable induce voltaje
en el propio hierro (Faraday no distingue entre cobre y hierro), y ese voltaje hace
circular corrientes en remolino dentro del núcleo: **corrientes de Foucault** (*eddy
currents*). Se disipan como $I^2R$ → **calor puro, pérdida neta.**

### 1.6.2 La solución: laminar

Se construye el núcleo con **láminas delgadas aisladas entre sí** (barniz u óxido),
apiladas en la dirección del flujo. Cada lámina es un camino cerrado mucho más pequeño →
menos voltaje inducido por lámina y más resistencia → mucho menos corriente.

```math
\boxed{P_e=k_e\,f^2\,B_{max}^2\,t^2\,\text{(volumen)}}
```

donde $t$ es el **espesor de la lámina**.

**Las dos dependencias clave:**

- $P_e\propto f^2$ → en alta frecuencia esta pérdida explota. Por eso las fuentes
  conmutadas (20–200 kHz) usan **ferrita** (aislante) y no laminación de acero. 🔧
- $P_e\propto t^2$ → **partir la lámina a la mitad reduce la pérdida a la cuarta parte.**
  Espesores típicos: 0.35–0.65 mm a 60 Hz; 0.1–0.2 mm en máquinas de alta frecuencia.

> 🔴 **Pregunta trampa de examen:** "¿Por qué el núcleo de un electroimán de CD puede ser
> macizo, pero el de un transformador debe ser laminado?"
> Respuesta: en CD, $d\Phi/dt=0$ en régimen permanente → **no hay** corrientes de Foucault
> (solo durante el transitorio de encendido/apagado). En CA el flujo alterna 120 veces por
> segundo, así que la laminación es obligatoria.

### 1.6.3 Pérdidas totales en el núcleo y su separación

```math
P_{\text{núcleo}}=P_h+P_e=k_hfB_{max}^n+k_ef^2B_{max}^2
```

Se llaman también **pérdidas en vacío** o **pérdidas de hierro**. Son prácticamente
**constantes** mientras el voltaje y la frecuencia lo sean, sin importar la carga. Esto es
crucial para el cálculo de eficiencia en §2.9.

**Ejemplo 1.2 — Separación de pérdidas (problema clásico)**

Un núcleo tiene 60 W de pérdidas totales a 60 Hz y 24 W a 30 Hz, **manteniendo $B_{max}$
constante**. Separa histéresis y Foucault a 60 Hz.

A $B_{max}$ constante, $P=k_1f+k_2f^2$. Divide todo entre $f$ para linealizar:

```math
\frac{P}{f}=k_1+k_2f
```

```math
\text{60 Hz:}\quad \frac{60}{60}=1.0=k_1+60k_2
```

```math
\text{30 Hz:}\quad \frac{24}{30}=0.8=k_1+30k_2
```

Restando: $0.2=30k_2\Rightarrow k_2=6.667\times10^{-3}$, y $k_1=1.0-60(6.667\times10^{-3})=0.6$.

**A 60 Hz:**

```math
P_h=k_1f=0.6(60)=\mathbf{36\ W}\qquad P_e=k_2f^2=6.667\times10^{-3}(3600)=\mathbf{24\ W}
```

Comprobación: $36+24=60$ W ✔ (y a 30 Hz: $18+6=24$ W ✔).

> 🔬 **Cómo se logra "$B_{max}$ constante" en el laboratorio:** por Faraday,
> $B_{max}\propto V/f$. Así que para mantener $B_{max}$ al bajar de 60 a 30 Hz hay que
> **bajar el voltaje a la mitad**. Esta idea — mantener $V/f$ constante — es exactamente
> el principio del **control escalar V/f de los variadores de frecuencia** (§5.9). Ya te
> topaste con él aquí. 🔧

---

## 1.7 Inductancia y energía almacenada

### 1.7.1 Inductancia desde el circuito magnético

```math
L=\frac{\lambda}{i}=\frac{N\Phi}{i}=\frac{N(Ni/\mathcal R)}{i}=\boxed{\frac{N^2}{\mathcal R}}
```

**Tres lecturas inmediatas:**

- $L\propto N^2$ — **duplicar vueltas cuadruplica la inductancia** (una $N$ por crear más
  flujo, otra $N$ por enlazarlo más veces).
- $L\propto 1/\mathcal R$ — más hierro y menos aire → más inductancia.
- **$L$ no es constante si hay saturación**, porque $\mathcal R$ crece al saturar. Un
  inductor saturado "pierde" inductancia de golpe → la corriente se dispara. Esto quema
  fuentes conmutadas. 🔧

Del Ejemplo 1.1: $L=\dfrac{200^2}{1.6393\times10^6}=24.4$ mH.

### 1.7.2 Energía almacenada

```math
W=\int_0^{\lambda}i\,d\lambda \xrightarrow{\ L\ \text{constante}\ } \boxed{W=\tfrac12Li^2=\tfrac12\frac{\lambda^2}{L}}
```

**Densidad de energía** (por unidad de volumen):

```math
\boxed{w=\frac{B^2}{2\mu}=\frac{BH}{2}\ \left[\frac{\text{J}}{\text{m}^3}\right]}
```

### 🔑 La energía vive en el ENTREHIERRO, no en el hierro

Comprobémoslo con el Ejemplo 1.1 ($B=1.0$ T en ambos):

| Región | $\mu$ | $w=B^2/2\mu$ | Volumen | Energía |
|---|---|---|---|---|
| Entrehierro | $\mu_0$ | $3.979\times10^5$ J/m³ | $1.25\times10^{-5}$ m³ | **4.974 J** |
| Hierro | $4000\mu_0$ | $99.5$ J/m³ | $1.5\times10^{-3}$ m³ | 0.149 J |
| | | | **Total** | **5.12 J** |

Comprobación con la otra fórmula: $\tfrac12Li^2=\tfrac12(0.0244)(20.5)^2=5.12$ J ✔

**El entrehierro, con 120 veces menos volumen, guarda 33 veces más energía.**

> 🔑 **Por qué esto es la idea central de toda máquina rotatoria:** la conversión de
> energía **ocurre en el entrehierro**. El hierro es solo la "tubería" que lleva el flujo
> hasta ahí. Cuando en §3, §4 y §5 hablemos de "densidad de flujo en el entrehierro", ahora
> ya sabes por qué es *el* parámetro de diseño: es donde está la energía que se va a
> convertir en trabajo.

---

## 1.8 Fuerza y par de origen magnético

### 1.8.1 El método de la energía (el que funciona siempre)

La fuerza de Lorentz $F=BiL$ sirve cuando hay un conductor con corriente en el campo. Pero
¿cómo calculas la fuerza con la que un electroimán jala una placa de hierro **sin
corriente**? Ahí no hay $i$ en el objeto atraído. Se usa el **método de la energía**.

**Principio:** el sistema evoluciona para **minimizar la reluctancia** (o equivalentemente,
para maximizar la inductancia). El hierro es atraído hacia donde el campo es más intenso, y
el entrehierro tiende a **cerrarse**.

**Con corriente constante** (usando la **coenergía** $W'$):

```math
\boxed{F=\left.\frac{\partial W'(i,x)}{\partial x}\right|_{i=cte}}\qquad \boxed{\tau=\left.\frac{\partial W'(i,\theta)}{\partial\theta}\right|_{i=cte}}
```

**Con flujo constante** (usando la energía $W$):

```math
F=-\left.\frac{\partial W(\lambda,x)}{\partial x}\right|_{\lambda=cte}
```

En el caso **lineal** (sin saturación), $W'=W=\tfrac12Li^2$, y entonces:

```math
\boxed{F=\frac{1}{2}i^2\frac{dL}{dx}}\qquad\qquad \boxed{\tau=\frac{1}{2}i^2\frac{dL}{d\theta}}
```

> ⚠️ Los dos signos y las dos variables (¿$W$ o $W'$? ¿$i$ o $\lambda$ constante?) confunden
> a todo el mundo. **En el caso lineal las dos fórmulas dan el mismo resultado**, así que
> para el 95 % de los problemas de este curso usa $F=\tfrac12i^2\,dL/dx$ y listo. La
> distinción solo importa con saturación fuerte.

### 1.8.2 Fórmula del electroimán (la más útil)

Para un entrehierro de área $A$ y densidad $B$, la fuerza de atracción por entrehierro es:

```math
\boxed{F=\frac{B^2A}{2\mu_0}}
```

📐 **Derivación en 3 líneas:** la energía en el gap es $W=\frac{B^2}{2\mu_0}(A\,x)$. Cerrar
el gap una distancia $dx$ libera $dW=\frac{B^2A}{2\mu_0}dx$, y trabajo = fuerza × distancia,
así que $F=\frac{B^2A}{2\mu_0}$.

**Ejemplo 1.3** — Electroimán en U del Ejemplo 1.1 ($A=25$ cm², $B=1.0$ T). ¿Cuánto peso
levanta?

```math
F_{\text{por gap}}=\frac{(1.0)^2(2.5\times10^{-3})}{2(4\pi\times10^{-7})}=994.7\ \text{N}
```

Una U tiene **dos** entrehierros (dos polos tocando la placa):

```math
F_{total}=2(994.7)=1989\ \text{N}=\mathbf{203\ kgf}
```

> 💡 **$F\propto B^2$**: duplicar el flujo **cuadruplica** la fuerza. Y como $B$ satura en
> ~1.8 T, existe un **límite físico duro** de ~$1.3\times10^6$ N/m² ≈ **13 kgf/cm²** para
> cualquier electroimán de hierro. Ningún truco de bobinado lo supera. Este mismo límite es
> el que acota el par por volumen de todos los motores del mundo.

### 1.8.3 Par de reluctancia

Si un rotor de hierro **sin bobinas ni imanes** está en un campo, siente un par que trata
de alinearlo con el campo (posición de mínima reluctancia). Ese es el **par de
reluctancia**, y es la base de:

- El **motor de reluctancia conmutada (SRM)** (§6.5).
- El motor **paso a paso de reluctancia variable** (§6.2).
- Una parte del par de los motores **síncronos de polos salientes** (§4.8) y de los
  **IPMSM** de autos eléctricos.

```math
\tau_{rel}=\frac{1}{2}i^2\frac{dL}{d\theta}
```

**Consecuencia:** solo hay par **mientras $L$ cambia con la posición**. En la posición
alineada $dL/d\theta=0$ → par cero. Por eso un SRM **necesita conmutación electrónica
obligatoriamente**: hay que apagar la fase antes de llegar a la alineación y encender la
siguiente. 🔧

---

## 1.9 Conversión electromecánica de energía: el balance general

Este es el marco conceptual que une **todo** el curso.

```math
\boxed{\underbrace{W_{elec}}_{\text{entra}} = \underbrace{W_{mec}}_{\text{sale}} + \underbrace{\Delta W_{campo}}_{\text{se guarda}} + \underbrace{W_{\text{pérdidas}}}_{\text{se disipa}}}
```

En forma de potencias, para un **motor**:

```
                    ┌──────────────┐
   P_elec ─────────►│              │────────► P_mec (al eje)
   (V·I)            │  CAMPO       │           (τ·ω)
                    │  MAGNÉTICO   │
                    │  (almacena)  │
                    └──────┬───────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        P_cobre (I²R)  P_núcleo    P_mecánicas
        en devanados   (hist+Foucault) (fricción+ventilación)
```

**Las cuatro pérdidas de cualquier máquina eléctrica** (memorízalas, se repiten en §2, §3,
§4 y §5 con los mismos nombres):

| Pérdida | Símbolo | Origen | ¿Depende de la carga? |
|---|---|---|---|
| **Cobre** (óhmicas, $I^2R$) | $P_{Cu}$ | resistencia de los devanados | **Sí**, $\propto I^2$ |
| **Núcleo** (hierro) | $P_{\text{núcleo}}$ | histéresis + Foucault | **No** (depende de $V$ y $f$) |
| **Mecánicas** | $P_{mec}$ | fricción de rodamientos + ventilación | No (depende de $n$) |
| **Dispersas** (adicionales) | $P_{disp}$ | armónicas, flujos parásitos, efecto piel | Sí; se estima en **1 % de la salida** |

```math
\eta=\frac{P_{salida}}{P_{entrada}}=\frac{P_{salida}}{P_{salida}+\sum P_{\text{pérdidas}}}
```

> 🔴 **Regla de oro de eficiencia (vale para toda la materia):**
> **la eficiencia es máxima cuando las pérdidas variables igualan a las fijas**, es decir,
> cuando $P_{Cu}=P_{\text{núcleo}}+P_{mec}$. Se demuestra en §2.9 derivando $\eta$ respecto a la
> carga. Es la razón de que los transformadores se diseñen para máxima eficiencia a ~60–70 %
> de carga y no al 100 %.

---

## 1.10 Problemas propuestos

**P1.1** Un núcleo toroidal de acero tiene longitud media 50 cm, sección 10 cm², 400
vueltas y $\mu_r=2500$. Calcula: (a) $\mathcal R$, (b) el flujo con $i=1.5$ A, (c) $B$,
(d) $L$, (e) la energía almacenada.

**P1.2** Al mismo núcleo se le hace un entrehierro de 2 mm. Repite (a)–(e). ¿En qué
porcentaje cayó el flujo? ¿Dónde está ahora la energía?

**P1.3** Un electroimán debe sostener 500 kg. Su sección polar es de 40 cm² por polo (dos
polos). ¿Qué $B$ se necesita? ¿Es factible con acero al silicio?

**P1.4** Un núcleo tiene pérdidas de 120 W a 60 Hz y 1.5 T. Si $n=1.8$ para la histéresis y
las pérdidas de Foucault son 40 % del total a 60 Hz, estima las pérdidas totales a 50 Hz
con **el mismo $B_{max}$**.

**P1.5** Un circuito magnético en paralelo tiene una pata central con la bobina
($N=300$, $i=2$ A, $\mathcal R_c=2\times10^4$) y dos patas laterales idénticas
($\mathcal R=8\times10^4$ cada una). Halla el flujo en cada pata.

**P1.6** Explica, en tus palabras y usando §1.7, por qué un motor con entrehierro más grande
tiene peor factor de potencia.

**P1.7** 🔧 Un solenoide de un electroválvula tiene $L(x)=\dfrac{0.4}{0.002+x}$ H, con $x$ el
entrehierro en metros. Con $i=1.5$ A y $x=3$ mm, halla la fuerza y su dirección.

<details>
<summary><b>Respuestas</b></summary>

**P1.1** (a) $\mathcal R=\dfrac{0.5}{2500(4\pi\times10^{-7})(10^{-3})}=1.5915\times10^5$ A·v/Wb.
(b) $\mathcal F=600$ A·v → $\Phi=3.770$ mWb.
(c) $B=3.770$ T ← **¡imposible!** El núcleo está profundamente saturado; en realidad $B\approx1.8$ T
y $\mu_r$ efectiva es ~7 veces menor. **Este es el punto del problema.**
(d) Con el valor lineal (ficticio) $L=N^2/\mathcal R=1.005$ H. (e) $W=\tfrac12Li^2=1.13$ J.

**P1.2** $\mathcal R_g=\dfrac{0.002}{(4\pi\times10^{-7})(10^{-3})}=1.5915\times10^6$ → $\mathcal R_{eq}=1.751\times10^6$.
$\Phi=600/(1.751\times10^6)=0.3427$ mWb, $B=0.343$ T (ahora **sí** realista, sin saturación).
$L=N^2/\mathcal R_{eq}=400^2/(1.751\times10^6)=91.4$ mH; $W=\tfrac12(0.0914)(1.5)^2=0.103$ J.
**El flujo cayó 90.9 %**, y ahora el 90.9 % de la energía está en los 2 mm de aire.

**P1.3** $F_{total}=500(9.81)=4905$ N → $F$ por polo $=2452.5$ N.
$B=\sqrt{\dfrac{2\mu_0F}{A}}=\sqrt{\dfrac{2(1.2566\times10^{-6})(2452.5)}{4\times10^{-3}}}=1.24$ T.
**Sí es factible** (está por debajo del codo, ~1.5 T).

**P1.4** A 60 Hz: $P_e=48$ W, $P_h=72$ W. Con $B$ constante: $P_h\propto f$, $P_e\propto f^2$.
A 50 Hz: $P_h=72(50/60)=60$ W; $P_e=48(50/60)^2=33.3$ W. **Total = 93.3 W.**
(Nota: $n=1.8$ es un distractor — solo importa si cambia $B_{max}$.)

**P1.5** Las dos patas laterales están **en paralelo**: $\mathcal R_{par}=8\times10^4/2=4\times10^4$.
$\mathcal R_{eq}=2\times10^4+4\times10^4=6\times10^4$. $\mathcal F=600$ A·v.
$\Phi_{central}=600/6\times10^4=\mathbf{10\ \text{mWb}}$; por simetría cada lateral lleva **5 mWb**.

**P1.6** Más entrehierro → más $\mathcal R$ → menos $L$ magnetizante → **más corriente de
magnetización** para el mismo flujo. Esa corriente es casi puramente reactiva (atrasa 90°),
así que crece $Q$ mientras $P$ (útil) no cambia → $\cos\varphi=P/S$ **baja**. Es exactamente
por esto que el motor de inducción tiene peor fp que el síncrono, y por lo que el
entrehierro de los motores de inducción se hace lo más pequeño que la mecánica permita.

**P1.7** $\dfrac{dL}{dx}=-\dfrac{0.4}{(0.002+x)^2}$. En $x=0.003$:
$\dfrac{dL}{dx}=-\dfrac{0.4}{(0.005)^2}=-16\,000$ H/m.
$F=\tfrac12i^2\dfrac{dL}{dx}=\tfrac12(1.5)^2(-16\,000)=\mathbf{-18\,000\ \text{N}}$.
El signo negativo indica que la fuerza actúa en el sentido de **disminuir $x$**: el émbolo
es jalado hacia adentro, **cerrando el entrehierro**. Siempre es así — el sistema busca
mínima reluctancia. (El valor es enorme porque el $L(x)$ del enunciado es didáctico, no de
un solenoide real.)

</details>

---

**Anterior:** [← Módulo 0](00-prerrequisitos.md) · **Siguiente:** [Unidad 2 — Transformadores →](02-transformadores.md)
