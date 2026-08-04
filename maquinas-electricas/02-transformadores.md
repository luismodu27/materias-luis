# Unidad 2 — Transformadores

> **Por qué el transformador va antes que los motores:** es la única máquina eléctrica
> **sin partes móviles**. Toda la física está ahí (circuito magnético, Faraday, pérdidas,
> circuito equivalente, pruebas, regulación, eficiencia) pero **sin la complicación de la
> mecánica**. El método que aprendas aquí se copia casi tal cual en las unidades 4 y 5.

**Contenido**

- [§2.1 Para qué existe el transformador](#21-para-qué-existe-el-transformador)
- [§2.2 Cómo funciona, paso a paso](#22-cómo-funciona-paso-a-paso)
- [§2.3 La ecuación fundamental: E = 4.44 f N Φmax](#23-la-ecuación-fundamental-e--444-f-n-φmax)
- [§2.4 Transformador ideal](#24-transformador-ideal)
- [§2.5 Transformador real y su circuito equivalente](#25-transformador-real-y-su-circuito-equivalente)
- [§2.6 Referir impedancias de un lado a otro](#26-referir-impedancias-de-un-lado-a-otro)
- [§2.7 Las dos pruebas: vacío y cortocircuito](#27-las-dos-pruebas-vacío-y-cortocircuito)
- [§2.8 Regulación de voltaje](#28-regulación-de-voltaje)
- [§2.9 Pérdidas y eficiencia](#29-pérdidas-y-eficiencia)
- [§2.10 Autotransformador](#210-autotransformador)
- [§2.11 Transformadores trifásicos](#211-transformadores-trifásicos)
- [§2.12 Transformadores de instrumento (TC y TP)](#212-transformadores-de-instrumento-tc-y-tp)
- [§2.13 Fenómenos reales: inrush, armónicas, polaridad, paralelo](#213-fenómenos-reales-inrush-armónicas-polaridad-paralelo)
- [§2.14 Problemas propuestos](#214-problemas-propuestos)

---

## 2.1 Para qué existe el transformador

### El problema que resuelve

Transmitir potencia $P$ por una línea que tiene resistencia $R_{\text{línea}}$ produce
pérdidas:

```math
P_{\text{pérdida}}=I^2R_{\text{línea}}, \qquad\text{con}\qquad I=\frac{P}{V\cos\varphi}
```

Sustituyendo:

```math
P_{\text{pérdida}}=\left(\frac{P}{V\cos\varphi}\right)^2R_{\text{línea}}\ \propto\ \frac{1}{V^2}
```

**Subir el voltaje 10 veces reduce las pérdidas 100 veces.** Ese es todo el argumento. Por
eso la red mexicana transmite a 400 kV y 230 kV, distribuye a 23 kV o 13.8 kV, y entrega a
220/127 V. **Cada cambio de nivel es un transformador.**

Sin transformadores, la electricidad se generaría y consumiría en el mismo edificio. Fue
literalmente la "Guerra de las Corrientes": la CD de Edison no se podía transformar, la CA
de Tesla y Westinghouse sí. Ganó la CA por esta única razón.

### Otras funciones (igual de importantes en mecatrónica)

- **Aislamiento galvánico**: separa eléctricamente dos circuitos que comparten energía. Es
  seguridad y es supresión de lazos de tierra. 🔧
- **Adaptación de impedancias**: $Z'=a^2Z$ (§2.6). Base de los transformadores de audio y RF.
- **Medición**: TC y TP permiten medir 100 A y 13 kV con instrumentos de 5 A y 120 V (§2.12).

---

## 2.2 Cómo funciona, paso a paso

**Construcción:** dos (o más) devanados sobre un **núcleo ferromagnético laminado** común.
No hay conexión eléctrica entre ellos: la energía viaja **por el campo magnético**.

- **Primario**: el devanado conectado a la fuente. Se le ponen subíndices 1 o $p$.
- **Secundario**: el devanado conectado a la carga. Subíndices 2 o $s$.

> ⚠️ Primario **≠** alta tensión. Primario es "donde entra la energía". Un transformador
> reductor tiene el primario en AT; uno elevador, en BT. Si inviertes la conexión, se
> invierten los papeles.

### La secuencia física completa (esta es la explicación que casi nadie da)

1. Se aplica $v_1(t)$ senoidal al primario.
2. Circula una corriente pequeña, la **corriente de excitación** $i_\phi$.
3. Esa corriente crea una fmm $N_1i_\phi$ que establece un **flujo mutuo** $\Phi_m$ en el núcleo.
4. Por Faraday, ese flujo variable induce $e_1=-N_1\,d\Phi_m/dt$ en el primario. Por Lenz,
   $e_1$ **se opone** a $v_1$: es una fcem. **El equilibrio $v_1\approx e_1$ es lo que
   limita la corriente en vacío.** Sin ese flujo, el primario sería un pedazo de alambre y
   se quemaría.
5. El **mismo** flujo atraviesa el secundario e induce $e_2=-N_2\,d\Phi_m/dt$.
6. Al cerrar la carga, circula $i_2$. Su fmm $N_2i_2$ **tiende a reducir** el flujo (Lenz).
7. Pero el flujo **no puede cambiar**, porque está amarrado a $v_1$ por Faraday (paso 4).
   Entonces el primario **automáticamente** absorbe una corriente extra $i_1'$ tal que
   $N_1i_1'=N_2i_2$: exactamente la que cancela la fmm del secundario.
8. Esa corriente extra es la que trae la energía de la fuente. **El transformador "pide"
   de la red exactamente lo que la carga consume.**

### 🔑 La idea que hay que llevarse

> **El flujo en el núcleo lo fija el VOLTAJE de entrada, no la carga.**
> La carga fija la CORRIENTE.
> $\Phi$ es prácticamente el mismo en vacío y a plena carga.

De aquí salen dos consecuencias que se usan todo el tiempo:

- Las **pérdidas en el núcleo son constantes** (dependen de $\Phi$, que depende de $V$).
- Las **pérdidas en el cobre varían con la carga** ($\propto I^2$).

Y de ahí sale toda la teoría de eficiencia (§2.9) y el diseño de las dos pruebas (§2.7).

---

## 2.3 La ecuación fundamental: E = 4.44 f N Φmax

📐 **Derivación (sale en examen, apréndela):**

Si el flujo es senoidal, $\Phi(t)=\Phi_{max}\sin\omega t$, entonces por Faraday:

```math
e(t)=N\frac{d\Phi}{dt}=N\Phi_{max}\,\omega\cos\omega t
```

El valor **pico** de la fem es $E_{max}=N\omega\Phi_{max}$. Su valor **eficaz**:

```math
E_{rms}=\frac{N\omega\Phi_{max}}{\sqrt2}=\frac{N(2\pi f)\Phi_{max}}{\sqrt2}=\frac{2\pi}{\sqrt2}fN\Phi_{max}
```

```math
\boxed{E_{rms}=4.44\,f\,N\,\Phi_{max}=4.44\,f\,N\,B_{max}A_c}
```

porque $\dfrac{2\pi}{\sqrt2}=4.4429$.

### Lo que esta ecuación te dice (mucho más de lo que parece)

**(a) El flujo lo manda el voltaje.** Despejando:

```math
\Phi_{max}=\frac{V}{4.44\,f\,N}\qquad\Longrightarrow\qquad \boxed{B_{max}\propto \frac{V}{f}}
```

**(b) 🔴 Por eso NUNCA conectes un transformador de 60 Hz a 50 Hz al mismo voltaje.**
Si $f$ baja 17 % y $V$ se mantiene, $B_{max}$ **sube** 20 %. Si el diseño estaba a 1.5 T,
ahora está a 1.8 T: **saturación**, corriente de magnetización disparada, sobrecalentamiento
y falla. Al revés (50 Hz → 60 Hz) es seguro magnéticamente, aunque el equipo queda
subutilizado.

**(c) 🔧 Es el fundamento del control V/f de los variadores de frecuencia** (§5.9). Para
mover un motor a media velocidad se baja $f$ a la mitad **y también $V$ a la mitad**,
manteniendo $V/f$ constante para que el flujo (y por tanto el par disponible) no cambie.
Ese "truco" que verás en la unidad 5 nace aquí.

**(d) Más frecuencia = transformador más chico.** Para el mismo voltaje, subir $f$ permite
bajar $N$ o $A_c$. Por eso una fuente conmutada de 100 kHz cabe en tu mano mientras un
transformador de 60 Hz de la misma potencia pesa kilos. 🔧

**Ejemplo 2.1** — Un transformador de 60 Hz con $N_1=500$ vueltas y núcleo de 40 cm² opera
a 2400 V. ¿Cuál es $B_{max}$?

```math
\Phi_{max}=\frac{2400}{4.44(60)(500)}=\frac{2400}{133\,200}=1.802\times10^{-2}\ \text{Wb}
```

```math
B_{max}=\frac{1.802\times10^{-2}}{40\times10^{-4}}=\mathbf{4.50\ T}\quad\longleftarrow\ \text{saturadísimo}
```

Este transformador está mal diseñado: necesitaría $N_1\approx1500$ vueltas para operar en
1.5 T. **Verifica siempre que $B_{max}$ te dé entre 1.2 y 1.7 T**; si no, revisa datos.

---

## 2.4 Transformador ideal

**Suposiciones del modelo ideal** (las cuatro se van eliminando en §2.5):

1. Resistencia de los devanados = 0 (sin pérdida de cobre).
2. $\mu_{\text{núcleo}}=\infty$ → $\mathcal R=0$ → corriente de magnetización = 0.
3. Sin pérdidas en el núcleo.
4. Todo el flujo enlaza ambos devanados (**sin dispersión**).

### Relación de transformación

```math
\boxed{a=\frac{N_1}{N_2}=\frac{V_1}{V_2}=\frac{I_2}{I_1}}
```

📐 **De dónde salen:**
De $V=4.44fN\Phi_{max}$ con el **mismo** $\Phi_{max}$ para ambos devanados:
$\dfrac{V_1}{V_2}=\dfrac{N_1}{N_2}$.
De la cancelación de fmm ($\mathcal F_{neta}=\Phi\mathcal R=0$ porque $\mathcal R=0$):
$N_1I_1=N_2I_2 \Rightarrow \dfrac{I_1}{I_2}=\dfrac{N_2}{N_1}$.

> 🔴 **El error #1 en transformadores:** el voltaje va **directo** ($V_1/V_2=a$) pero la
> corriente va **al revés** ($I_1/I_2=1/a$). Mnemotecnia: **el lado de alta tensión tiene
> muchas vueltas de alambre DELGADO** (mucho voltaje, poca corriente); el de baja tensión,
> pocas vueltas de alambre GRUESO. Si abres un transformador lo ves a simple vista.

**Consecuencia obligada:** $S_1=V_1I_1=(aV_2)(I_2/a)=V_2I_2=S_2$. **La potencia aparente se
conserva.** Un transformador no crea ni destruye potencia: solo cambia la proporción entre
volts y amperes. Por eso se venden en **kVA** y no en kW.

### Notación de puntos (marcas de polaridad)

Los puntos (•) en el diagrama indican terminales de **la misma polaridad instantánea**.

**Regla:** si la corriente **entra** por el punto del primario, **sale** por el punto del
secundario. Si ambas corrientes entran por sus puntos, sus fmm **se suman**.

Esto no es un capricho: define el signo de $V_2$ y es indispensable en autotransformadores
(§2.10), conexiones trifásicas (§2.11) y conexión en paralelo (§2.13).

---

## 2.5 Transformador real y su circuito equivalente

Ahora quitamos las cuatro idealizaciones, una por una. **Cada imperfección se convierte en
un elemento del circuito** — este es el razonamiento que debes entender, no memorizar:

| Imperfección real | Elemento que la modela | Dónde va |
|---|---|---|
| Resistencia del alambre del primario | $R_1$ | en serie, primario |
| Resistencia del alambre del secundario | $R_2$ | en serie, secundario |
| Flujo del primario que **no** llega al secundario (se fuga por el aire) | $X_1$ (reactancia de dispersión) | en serie, primario |
| Flujo disperso del secundario | $X_2$ | en serie, secundario |
| El núcleo necesita corriente para magnetizarse ($\mathcal R\ne0$) | $X_M$ (reactancia magnetizante) | en **paralelo** |
| El núcleo se calienta (histéresis + Foucault) | $R_C$ (resistencia de pérdidas) | en **paralelo** |

### Por qué la dispersión es una reactancia (y no una resistencia)

El flujo disperso $\Phi_{d1}$ es proporcional a $i_1$ y se cierra **por el aire** (que no
satura y no disipa). Induce un voltaje $e_{d1}=N_1\,d\Phi_{d1}/dt$, que adelanta 90° a la
corriente. Un voltaje proporcional a $di/dt$ **es**, por definición, una inductancia. Como
el camino es aire, esa inductancia es **constante y lineal**.

### Circuito equivalente exacto (referido al primario)

```
   ○──[R₁]──[jX₁]──┬───────[R₂']──[jX₂']──○
   │               │                       │
   │              ┌┴┐        ┌┴┐           │
  V₁            R_C│        │jX_M        V₂' = aV₂
   │              └┬┘        └┬┘           │
   │               │          │            │
   ○───────────────┴──────────┴────────────○
                 rama de excitación
```

con $R_2'=a^2R_2$, $X_2'=a^2X_2$, $V_2'=aV_2$, $I_2'=I_2/a$ (§2.6).

### Circuito equivalente aproximado (el que usarás siempre)

Como $R_C$ y $X_M$ son **enormes** comparadas con $R_1$ y $X_1$ (la corriente de excitación
es 2–5 % de la nominal), mover la rama de excitación a la entrada apenas cambia el
resultado y simplifica muchísimo:

```
   ○────┬──────[R_eq]──[jX_eq]────○
        │                          │
       ┌┴┐   ┌┴┐                   │
      R_C   jX_M                  V₂'
       └┬┘   └┬┘                   │
   ○────┴─────┴───────────────────○
```

```math
\boxed{R_{eq}=R_1+a^2R_2 \qquad X_{eq}=X_1+a^2X_2 \qquad \mathbf Z_{eq}=R_{eq}+jX_{eq}}
```

Y para **regulación de voltaje** (§2.8) suele bastar el modelo **serie puro**, ignorando
por completo la rama de excitación (que no afecta la caída de voltaje bajo carga).

**Valores típicos en p.u. (úsalos para verificar tus resultados):**

| Parámetro | Valor típico p.u. |
|---|---|
| $R_{eq}$ | 0.005 – 0.02 |
| $X_{eq}$ | 0.03 – 0.10 |
| $\lvert Z_{eq} \rvert$ | 0.02 – 0.10 (el "% Z" de la placa) |
| $I_{excitación}$ | 0.01 – 0.05 |

---

## 2.6 Referir impedancias de un lado a otro

Es el paso que más confunde. Aquí está la justificación completa.

**Qué significa "referir":** reemplazar el secundario real por un circuito equivalente
visto desde el primario, que consume exactamente lo mismo. Así todo queda en un solo nivel
de voltaje y se resuelve como un circuito ordinario.

📐 **Derivación:** una impedancia $Z_2$ en el secundario ve $V_2$ y conduce $I_2$. Desde el
primario:

```math
Z_{visto}=\frac{V_1}{I_1}=\frac{aV_2}{I_2/a}=a^2\frac{V_2}{I_2}=a^2Z_2
```

```math
\boxed{Z_2'=a^2Z_2 \qquad V_2'=aV_2 \qquad I_2'=\frac{I_2}{a}}
```

**Del primario al secundario** (al revés): divide entre $a^2$.

> 🔴 **La trampa:** ¿multiplico o divido por $a^2$? **Regla infalible:** al referir hacia
> el lado de **ALTO voltaje**, la impedancia **CRECE**. Al referir hacia el lado de **BAJO
> voltaje**, la impedancia **BAJA**. Piénsalo así: en alta tensión hay mucho volt y poco
> ampere → $V/I$ grande → impedancia grande. **Nunca falla.**

**Ejemplo 2.2** — Transformador 8000/240 V ($a=33.33$). Una carga de $4\ \Omega$ en el
secundario, ¿qué impedancia ve la fuente?

```math
Z'=a^2Z=(33.33)^2(4)=4444\ \Omega
```

Verificación de sensatez: alta tensión → impedancia grande ✔

🔧 **Esta es la "adaptación de impedancias"** de tu Electrónica Analógica: para acoplar una
bocina de 8 Ω a una etapa de salida que quiere ver 5000 Ω, se usa un transformador con
$a=\sqrt{5000/8}=25$. Máxima transferencia de potencia (teorema que viste en Análisis de
Circuitos), lograda magnéticamente.

---

## 2.7 Las dos pruebas: vacío y cortocircuito

**Objetivo:** obtener los 4 parámetros del circuito equivalente ($R_C$, $X_M$, $R_{eq}$,
$X_{eq}$) sin desarmar el transformador.

**La idea genial detrás:** el circuito equivalente tiene dos ramas muy distintas (una serie
pequeña, una paralelo enorme). Cada prueba se diseña para que **una de las dos domine** y
la otra sea despreciable.

### 2.7.1 Prueba de circuito abierto (vacío)

**Montaje:** secundario **abierto**, voltaje **nominal** al primario. Se mide $V_{oc}$,
$I_{oc}$, $P_{oc}$.

**Se hace normalmente por el lado de BAJA TENSIÓN**, porque es más seguro y porque la
corriente en vacío es más fácil de medir ahí.

**Por qué funciona:** sin carga, $I_2=0$, así que por la rama serie solo pasa la
corriente de excitación (2–5 % de la nominal). La caída en $R_{eq}$ y $X_{eq}$ es
despreciable → **solo se ve la rama de excitación**.

**Lo que mide cada instrumento:**
- El voltímetro: prácticamente todo el voltaje cae en la rama paralelo.
- El amperímetro: la corriente de excitación.
- El wattímetro: **las pérdidas en el núcleo** ($P_{Cu}$ es despreciable con corriente tan chica).

```math
\boxed{P_{oc}\approx P_{\text{núcleo}}}
```

**Cálculo:**

```math
\lvert Y_{exc} \rvert=\frac{I_{oc}}{V_{oc}} \qquad \theta=-\arccos\!\left(\frac{P_{oc}}{V_{oc}I_{oc}}\right)\ \ (\text{negativo: es inductiva})
```

```math
\mathbf Y_{exc}=\lvert Y_{exc} \rvert\angle\theta=\underbrace{\frac{1}{R_C}}_{G_C}-j\underbrace{\frac{1}{X_M}}_{B_M}
```

Atajo directo (más rápido y menos propenso a error):

```math
\boxed{R_C=\frac{V_{oc}^2}{P_{oc}}} \qquad \boxed{X_M=\frac{1}{\sqrt{\left(\frac{I_{oc}}{V_{oc}}\right)^2-\left(\frac{1}{R_C}\right)^2}}}
```

### 2.7.2 Prueba de cortocircuito

**Montaje:** secundario en **cortocircuito franco**, y se sube el voltaje del primario
**despacio** hasta que circule la corriente **nominal**. Se mide $V_{sc}$, $I_{sc}$, $P_{sc}$.

**Se hace normalmente por el lado de ALTA TENSIÓN**, porque así la corriente a manejar es
la menor de las dos.

**Por qué funciona:** el voltaje necesario es solo 2–10 % del nominal (¡es el "%Z" de la
placa!). Con tan poco voltaje, el flujo es 2–10 % del normal, así que las pérdidas del
núcleo (que van como $B^2$ o peor) son **despreciables**, y $R_C$, $X_M$ tienen tanta
impedancia comparada con el corto que no pasa nada por ahí → **solo se ve la rama serie**.

```math
\boxed{P_{sc}\approx P_{Cu}\ \text{a corriente nominal}}
```

**Cálculo:**

```math
\lvert Z_{eq} \rvert=\frac{V_{sc}}{I_{sc}} \qquad \theta=+\arccos\!\left(\frac{P_{sc}}{V_{sc}I_{sc}}\right)
```

```math
R_{eq}=\lvert Z_{eq} \rvert\cos\theta=\frac{P_{sc}}{I_{sc}^2} \qquad X_{eq}=\lvert Z_{eq} \rvert\sin\theta=\sqrt{\lvert Z_{eq} \rvert^2-R_{eq}^2}
```

> 🔴 **Cuatro errores clásicos en esta sección:**
> 1. Aplicar voltaje nominal en la prueba de corto → **destruyes el transformador** (¡20×
>    la corriente nominal!). Se sube desde cero con variac.
> 2. Olvidar en qué lado se hizo la prueba. Los parámetros salen **referidos a ese lado**.
>    Si la prueba de vacío fue en BT y la de corto en AT, tienes parámetros en lados
>    distintos: **hay que referir uno de los dos** antes de armar el circuito.
> 3. Usar $R_C=V^2/P$ con el $V$ del lado equivocado.
> 4. Confundir $P_{oc}$ con $P_{Cu}$ y $P_{sc}$ con $P_{núcleo}$. Es exactamente al revés.

### 2.7.3 Ejemplo 2.3 — Ejemplo integrador completo (guárdalo, es el modelo de examen)

**Datos.** Transformador monofásico **20 kVA, 8000/240 V, 60 Hz**.
- **Prueba de vacío** (en el lado de **240 V**): $V_{oc}=240$ V, $I_{oc}=1.2$ A, $P_{oc}=90$ W.
- **Prueba de corto** (en el lado de **8000 V**): $V_{sc}=489$ V, $I_{sc}=2.5$ A, $P_{sc}=240$ W.

**Paso 0 — Datos base.**

```math
a=\frac{8000}{240}=33.33 \qquad I_{1,nom}=\frac{20\,000}{8000}=2.5\ \text{A} \qquad I_{2,nom}=\frac{20\,000}{240}=83.33\ \text{A}
```

✔ La prueba de corto se hizo justo a $I_{nom}$ del lado AT. Correcto.

**Paso 1 — Rama de excitación (referida al lado BT, 240 V):**

```math
R_C=\frac{240^2}{90}=\mathbf{640\ \Omega} \qquad \lvert Y \rvert=\frac{1.2}{240}=5\times10^{-3}\ \text{S}
```

```math
\text{fp}_{oc}=\frac{90}{(240)(1.2)}=0.3125 \Rightarrow \theta=-71.79^\circ
```

```math
\mathbf Y=5\times10^{-3}\angle{-71.79^\circ}=1.5625\times10^{-3}-j4.7496\times10^{-3}
```

```math
X_M=\frac{1}{4.7496\times10^{-3}}=\mathbf{210.5\ \Omega}
```

**Paso 2 — Referirla al lado AT** (para trabajar todo en el primario). Vamos hacia alta
tensión → **multiplicar** por $a^2=1111$:

```math
R_C'=640(1111)=\mathbf{711\ \text{k}\Omega} \qquad X_M'=210.5(1111)=\mathbf{234\ \text{k}\Omega}
```

(Enormes, como se esperaba: por eso se pueden despreciar en cálculos de regulación.)

**Paso 3 — Rama serie (ya está referida al lado AT):**

```math
\lvert Z_{eq} \rvert=\frac{489}{2.5}=195.6\ \Omega \qquad \text{fp}_{sc}=\frac{240}{(489)(2.5)}=0.1963\Rightarrow\theta=78.68^\circ
```

```math
R_{eq}=\frac{240}{2.5^2}=\mathbf{38.4\ \Omega} \qquad X_{eq}=195.6\sin(78.68^\circ)=\mathbf{191.8\ \Omega}
```

**Paso 4 — Verificación en p.u.** (¡siempre hazla!):

```math
Z_{base,AT}=\frac{8000^2}{20\,000}=3200\ \Omega
```

```math
R_{eq}=\frac{38.4}{3200}=0.0120\ \text{p.u.}\quad X_{eq}=\frac{191.8}{3200}=0.0599\ \text{p.u.}\quad \lvert Z_{eq} \rvert=0.0611\ \text{p.u.}=\mathbf{6.11\ \%}
```

✔ Todos dentro de los rangos típicos de la tabla de §2.5. **El transformador es realista.**

---

## 2.8 Regulación de voltaje

### Definición

```math
\boxed{\text{RV}=\frac{V_{2,\text{vacío}}-V_{2,plena\ carga}}{V_{2,plena\ carga}}\times100\ \%=\frac{\frac{V_1}{a}-V_{2,pc}}{V_{2,pc}}\times100\ \%}
```

**Qué significa:** cuánto se **hunde** el voltaje de salida al conectar la carga nominal,
manteniendo $V_1$ fijo. Un cliente quiere RV **pequeña** (voltaje estable). Un transformador
ideal tiene RV = 0 %.

> 💡 La RV existe porque la corriente de carga cae en $Z_{eq}$. Sin carga no hay corriente,
> no hay caída, y el secundario da $V_1/a$ exacto.

### Cálculo (modelo serie, referido al primario)

```math
\mathbf V_1=\mathbf V_2'+\mathbf I_2'\,\mathbf Z_{eq}
```

**Procedimiento:**
1. Toma $\mathbf V_2'=V_{2,nom}'\angle0^\circ$ como referencia (el fasor a 0°).
2. $\mathbf I_2'=I_{nom}\angle{-\arccos(\text{fp})}$ para fp **atrasado**, $\angle{+}$ para **adelantado**.
3. Suma **fasorialmente** $\mathbf V_1=\mathbf V_2'+\mathbf I_2'\mathbf Z_{eq}$.
4. $\text{RV}=\dfrac{\lvert \mathbf V_1 \rvert-V_2'}{V_2'}\times100$.

### Ejemplo 2.4 — Con los datos del Ejemplo 2.3

$\mathbf Z_{eq}=38.4+j191.8\ \Omega$, $I_{nom}=2.5$ A, $V_2'=8000\angle0^\circ$ V.

**Caso fp = 0.8 atrasado** ($\mathbf I=2.5\angle{-36.87^\circ}=2.0-j1.5$ A):

```math
\mathbf I\mathbf Z_{eq}=(2.0-j1.5)(38.4+j191.8)=364.5+j326.0
```

```math
\mathbf V_1=8000+364.5+j326.0=8364.5+j326.0=8370.8\angle2.23^\circ\ \text{V}
```

```math
\text{RV}=\frac{8370.8-8000}{8000}=\mathbf{+4.64\ \%}
```

**Los tres casos juntos** (mismo transformador, misma corriente, distinto fp):

| Factor de potencia | $\lvert \mathbf V_1 \rvert$ | **RV** | Interpretación |
|---|---|---|---|
| 0.8 **atrasado** (inductivo) | 8370.8 V | **+4.64 %** | el voltaje **cae** bajo carga |
| 1.0 (resistivo) | 8110.2 V | **+1.38 %** | cae poco |
| 0.8 **adelantado** (capacitivo) | 7801.6 V | **−2.48 %** | ¡el voltaje **SUBE** bajo carga! |

### 🔑 Por qué una carga capacitiva SUBE el voltaje

Este es el resultado conceptualmente más rico de la unidad, y sale en examen.

Con carga inductiva, $\mathbf I$ atrasa y la caída $\mathbf I\mathbf Z_{eq}$ (que es casi
puramente $+j$) queda **casi alineada** con $\mathbf V_2$ → se suma en magnitud → $V_1$
debe ser mayor → RV positiva.

Con carga capacitiva, $\mathbf I$ adelanta, y la caída $j X_{eq}\mathbf I$ apunta **casi en
contra** de $\mathbf V_2$ → se resta → $V_1$ puede ser **menor** que $V_2'$ → **RV
negativa**.

🔧 **Consecuencia práctica enorme:** este es el **efecto Ferranti**, y es la razón por la
que una línea larga con poca carga (capacitiva por naturaleza) puede tener **sobrevoltaje**
en el extremo. También es por lo que **sobrecorregir el factor de potencia es peligroso**
(§0.2.4): pasas de RV positiva a negativa y elevas el voltaje en la planta.

### Fórmula aproximada (útil para estimar rápido)

```math
\text{RV}\ \%\approx \frac{I(R_{eq}\cos\varphi \pm X_{eq}\sin\varphi)}{V_2'}\times100 \qquad (+\ \text{atrasado},\ -\ \text{adelantado})
```

En p.u. queda aún más limpia: $\text{RV}\approx R_{pu}\cos\varphi\pm X_{pu}\sin\varphi$.
Verificación del caso 1: $0.012(0.8)+0.0599(0.6)=0.0096+0.0359=0.0455=4.55\%$ ✔ (contra
4.64 % exacto; el error del 2 % es el de la aproximación).

---

## 2.9 Pérdidas y eficiencia

### Las dos familias

| Pérdida | Fórmula | ¿Varía con la carga? | Se mide con |
|---|---|---|---|
| **Núcleo** (hierro, en vacío) | $P_{\text{núcleo}}$ = constante | **NO** (depende de $V$ y $f$) | prueba de **vacío** |
| **Cobre** (óhmicas) | $P_{Cu}=I^2R_{eq}$ | **SÍ**, $\propto I^2$ | prueba de **corto** |

```math
\boxed{\eta=\frac{P_{sal}}{P_{sal}+P_{Cu}+P_{\text{núcleo}}}=\frac{S_{nom}\,x\cos\varphi}{S_{nom}\,x\cos\varphi+x^2P_{Cu,nom}+P_{\text{núcleo}}}}
```

donde $x$ = **fracción de carga** ($x=1$ es plena carga, $x=0.5$ es media carga).

> 🔴 **Error clásico:** escalar las pérdidas del núcleo con la carga. **No cambian.** Y
> escalar las de cobre linealmente: van con $x^2$, no con $x$. A media carga las pérdidas de
> cobre son la **cuarta parte**, no la mitad.

### Ejemplo 2.5 — Eficiencia del transformador del Ejemplo 2.3

A plena carga, fp = 0.8 atrasado:

```math
P_{sal}=20\,000(0.8)=16\,000\ \text{W}
```

```math
P_{Cu}=I^2R_{eq}=(2.5)^2(38.4)=240\ \text{W}\quad(\text{= }P_{sc}\text{, como debe ser})
```

```math
P_{\text{núcleo}}=90\ \text{W}\quad(\text{= }P_{oc})
```

```math
\eta=\frac{16\,000}{16\,000+240+90}=\frac{16\,000}{16\,330}=\mathbf{97.98\ \%}
```

### 📐 Condición de eficiencia máxima (demostración)

Derivando $\eta$ respecto a $x$ e igualando a cero (o más elegante: minimizando
$\frac{\text{pérdidas}}{\text{salida}}=\frac{x^2P_{Cu}+P_{\text{núcleo}}}{xS\cos\varphi}$):

```math
\frac{d}{dx}\left(\frac{xP_{Cu}}{S\cos\varphi}+\frac{P_{\text{núcleo}}}{xS\cos\varphi}\right)=\frac{P_{Cu}}{S\cos\varphi}-\frac{P_{\text{núcleo}}}{x^2S\cos\varphi}=0
```

```math
\Longrightarrow\quad x^2P_{Cu,nom}=P_{\text{núcleo}}\quad\Longrightarrow\quad\boxed{x_{\eta max}=\sqrt{\frac{P_{\text{núcleo}}}{P_{Cu,nom}}}}
```

**En palabras: la eficiencia es máxima cuando las pérdidas variables igualan a las fijas.**
Esta regla vale para transformadores, motores, generadores… y prácticamente cualquier
máquina. Es **la** regla de eficiencia de todo el curso.

**En el ejemplo:**

```math
x=\sqrt{\frac{90}{240}}=0.612\quad\Rightarrow\quad\text{a 61.2 \% de carga (12.25 kVA)}
```

```math
\eta_{max}=\frac{0.612(20\,000)(0.8)}{0.612(20\,000)(0.8)+90+90}=\frac{9798}{9978}=\mathbf{98.20\ \%}
```

> 💡 **Por qué los transformadores se diseñan así:** un transformador de distribución está
> energizado 8760 h/año pero solo tiene carga alta unas horas al día. Diseñarlo para máxima
> eficiencia a ~60 % de carga (poniendo pérdidas de núcleo bajas) ahorra más energía anual
> que optimizar el pico. Ese criterio se cuantifica con la **eficiencia de todo el día**.

### Eficiencia de todo el día (all-day efficiency)

```math
\eta_{\text{día}}=\frac{\text{kWh entregados en 24 h}}{\text{kWh entregados}+\text{kWh perdidos en 24 h}}
```

Con $P_{\text{núcleo}}$ actuando las **24 horas** completas (aunque no haya carga) y $P_{Cu}$
solo durante las horas con carga, ponderado por $x^2$ en cada tramo.

---

## 2.10 Autotransformador

### Qué es

**Un solo devanado** con una derivación (tap). Parte del devanado es **común** a entrada y
salida; la otra parte es **serie**. Hay conexión eléctrica directa entre primario y
secundario: **se pierde el aislamiento galvánico**.

```
        ○───────┬──────  ← entrada (alta)
                │
              N_SE  (devanado SERIE)
                │
        ○───────┼──────  ← salida (baja)
                │
              N_C   (devanado COMÚN)
                │
        ○───────┴──────  ← común a ambos
```

```math
\frac{V_{AT}}{V_{BT}}=\frac{N_{SE}+N_C}{N_C}
```

### La ventaja de potencia (esto es lo que preguntan)

```math
\boxed{\frac{S_{IO}}{S_W}=\frac{N_{SE}+N_C}{N_{SE}}}
```

donde $S_{IO}$ es la potencia **que maneja** el autotransformador (entrada/salida) y $S_W$
es la potencia **que realmente transforma magnéticamente** (la que dimensiona el hierro y
el cobre).

**Ejemplo 2.6** — Un transformador de **1 kVA, 120/12 V** se reconecta como autotransformador
para dar **132/120 V**.

```math
N_C\to120\ \text{V},\quad N_{SE}\to12\ \text{V}
```

```math
\frac{S_{IO}}{S_W}=\frac{12+120}{12}=11 \quad\Longrightarrow\quad S_{IO}=11\times1\ \text{kVA}=\mathbf{11\ kVA}
```

**El mismo fierro y el mismo cobre manejan 11 veces más potencia.** No hay magia: 10 de
esas 11 kVA pasan **por conducción directa** (por el cable), no por el campo magnético.
Solo 1 kVA se transforma realmente.

### Ventajas vs. desventajas

| ✔ Ventajas | ✘ Desventajas |
|---|---|
| Mucho más pequeño, ligero y barato para la misma $S$ | **Sin aislamiento galvánico** → una falla pone AT en el lado de BT |
| Mayor eficiencia (menos cobre y menos hierro → menos pérdidas) | Corriente de cortocircuito mucho mayor (menor $Z_{pu}$) |
| Mejor regulación de voltaje | No sirve si la relación es grande (la ventaja desaparece si $a\gg2$) |

**Dónde se usan:** arrancadores de motores por autotransformador (§5.7), variacs (autotrafo
de tap variable), interconexión 400/230 kV, adaptadores 220↔127 V.

> 🔴 **Nunca uses un autotransformador para aislar a una persona de la red.** Ese es el
> único uso prohibido, y es de examen.

---

## 2.11 Transformadores trifásicos

### Dos formas de construirlo

1. **Banco trifásico**: 3 transformadores monofásicos independientes. Más caro y voluminoso,
   pero si uno falla se puede seguir operando en Δ abierta, y el reemplazo es barato.
2. **Unidad trifásica**: un solo núcleo de 3 columnas con los 6 devanados. ~15 % más barato,
   más eficiente y más compacto. Si falla, se pierde todo.

### Las cuatro conexiones

Se nombran **primario–secundario**. Notación IEC: mayúscula = AT, minúscula = BT
(**D**/**d** = delta, **Y**/**y** = estrella, **N**/**n** = neutro accesible).

| Conexión | $\dfrac{V_{L,prim}}{V_{L,sec}}$ | Desfase | Ventajas | Desventajas | Uso típico |
|---|---|---|---|---|---|
| **Y–Y** | $a$ | 0° | neutro en ambos lados; aislamiento barato en AT | **problemas serios de 3.ª armónica**; muy sensible a desbalance | poco usada sin devanado terciario |
| **Y–Δ** | $\sqrt3\,a$ | **−30°** | la Δ atrapa las 3.ª armónicas; estable con desbalance | sin neutro en el secundario | **elevación** en subestaciones |
| **Δ–Y** | $\dfrac{a}{\sqrt3}$ | **+30°** | neutro en el secundario (para 4 hilos); atrapa armónicas | sin neutro en el primario | **la más usada en distribución** (13.8 kV → 220/127 V) |
| **Δ–Δ** | $a$ | 0° | permite **Δ abierta**; robusta ante desbalance | sin neutro en ningún lado | cargas industriales trifásicas puras |

donde $a=N_1/N_2$ es la relación **por fase** (de los devanados), no de línea.

> 🔴 **El error #1 de esta sección:** confundir la relación de vueltas por fase con la
> relación de voltajes de línea. **Siempre haz este proceso en 4 pasos:**
> 1. $V_{L,prim}\rightarrow V_{\phi,prim}$ (divide entre $\sqrt3$ si es Y; igual si es Δ)
> 2. $V_{\phi,sec}=V_{\phi,prim}/a$ (aquí **sí** usas la relación de vueltas)
> 3. $V_{\phi,sec}\rightarrow V_{L,sec}$ (multiplica por $\sqrt3$ si es Y; igual si es Δ)
> 4. Verifica que el resultado tenga sentido.

**Ejemplo 2.7** — Banco Δ–Y con 3 transformadores de 100 kVA, 13800/7967 V cada uno.

```math
a=\frac{13800}{7967}=1.732
```

Primario Δ: $V_{\phi}=V_L=13\,800$ V.
Secundario: $V_\phi=13\,800/1.732=7967$ V; como es Y, $V_L=\sqrt3(7967)=13\,800$ V.

Es decir: **relación de línea 1:1**, pero con neutro creado en el secundario y desfase de
30°. Este es exactamente el truco que se usa para crear un neutro donde no lo había.

Potencia del banco: $3\times100=300$ kVA.
Corriente de línea en el secundario: $I_L=\dfrac{300\,000}{\sqrt3(13\,800)}=12.55$ A.

### El desfase de 30° y el índice horario

En Y–Δ y Δ–Y el secundario queda desfasado **30°** respecto al primario. Se codifica con el
**índice horario**, como las horas de un reloj (cada hora = 30°):

- **Dyn11**: Δ en AT, Y en BT con neutro, secundario adelantado 30° (posición 11 del reloj,
  = −30° en sentido horario). **Es la conexión de distribución estándar en México.**
- **Dyn1**: igual pero atrasado 30°.
- **Yy0**: sin desfase.

> 🔴 **Consecuencia crítica:** **no se pueden poner en paralelo dos transformadores con
> índice horario distinto**. Un Dyn11 y un Dyn1 difieren 60° → circularía una corriente
> enorme entre ellos y se destruirían. Esto se pregunta en examen y es un error real de
> campo.

### La conexión Δ abierta (V–V)

Si en un banco Δ–Δ **falla un transformador**, se puede quitar y seguir operando con los
otros dos. La conexión resultante todavía entrega **potencia trifásica balanceada**.

```math
S_{\Delta\ abierta}=\sqrt3\,S_{unidad}=0.577\times S_{\Delta\ cerrada}
```

**Es decir: pierdes el 42.3 % de la capacidad, no el 33 % que uno esperaría.** Y respecto a
los dos transformadores que quedan, solo aprovechas el **86.6 %** de su capacidad conjunta.

📐 **Por qué 57.7 % y no 66.7 %:** en Δ cerrada cada unidad lleva $I_L/\sqrt3$. En Δ abierta
cada unidad debe llevar la corriente de línea **completa**. Para no sobrecargarlas hay que
bajar la corriente de línea en $\sqrt3$: $\frac{2}{3}\cdot\frac{1}{\sqrt{3}}\cdot\sqrt3$…
en limpio: $S_{V}=\sqrt3 V_LI_{unidad}$ contra $S_{\Delta}=3V_LI_{unidad}$, y
$\sqrt3/3=1/\sqrt3=0.577$.

Además, en Δ abierta el factor de potencia de las dos unidades es distinto (una opera a
$\cos(\varphi+30^\circ)$ y la otra a $\cos(\varphi-30^\circ)$), así que se calientan diferente.

### El asunto de la 3.ª armónica (por qué la Δ siempre está presente)

Por la saturación (§1.4), la corriente de magnetización contiene fuerte **3.ª armónica**.
En un sistema trifásico, las terceras armónicas de las tres fases están **en fase entre
sí** (son de "secuencia cero": $3\times120^\circ=360^\circ=0^\circ$).

- En un devanado **Δ**, esas corrientes iguales pueden **circular dentro del lazo cerrado**
  y ahí se quedan. El flujo queda senoidal y todo está bien.
- En **Y sin neutro**, no tienen por dónde circular → deforman el flujo → aparecen
  **sobrevoltajes de 3.ª armónica** en las fases y el neutro "flota".

**Por eso casi todo transformador trifásico tiene al menos un devanado en Δ**, y cuando se
necesita Y–Y se agrega un tercer devanado (**terciario en Δ**) solo para esto.

---

## 2.12 Transformadores de instrumento (TC y TP)

🔧 Estos aparecen en tu vida real: son el puente entre la potencia y la instrumentación.

### Transformador de corriente (TC / CT)

- **Primario:** el propio conductor de la línea (a veces 1 sola vuelta o el cable pasando por una ventana).
- **Secundario:** muchas vueltas, entrega **5 A** (o 1 A) nominales.
- Relación típica: **200:5**, **600:5**, **1000:5**.
- Se conecta **en serie** con la línea; su secundario alimenta amperímetros y relés.

> 🔴🔴 **REGLA DE SEGURIDAD ABSOLUTA: NUNCA abras el secundario de un TC energizado.**
> Con el secundario cortocircuitado (operación normal), la fmm del secundario cancela la
> del primario y el flujo es pequeño. Si abres el secundario, $I_2=0$ → nada cancela la fmm
> del primario → el núcleo se satura brutalmente → aparecen **miles de volts** en las
> terminales abiertas (voltaje letal) y el TC se destruye por calentamiento.
> **Para desconectar un instrumento, primero se cortocircuita el secundario del TC.**
> Esto se pregunta en examen y mata gente en el campo.

### Transformador de potencial (TP / PT)

- Reduce el voltaje de línea a **120 V** nominales para voltímetros y relés.
- Relación típica **13800:120** (115:1).
- Se conecta **en paralelo** (como un voltímetro).
- **Nunca lo cortocircuites** (es un transformador normal: se quemaría).

**Mnemotecnia:** TC ≈ fuente de corriente (nunca abrir). TP ≈ fuente de voltaje (nunca
cortocircuitar). **Lo contrario de lo que uno intuye para el TC.**

---

## 2.13 Fenómenos reales: inrush, armónicas, polaridad, paralelo

### 2.13.1 Corriente de magnetización de entrada (inrush)

Al energizar un transformador en vacío puede circular una corriente de **8 a 30 veces la
nominal** durante unos ciclos.

**Por qué:** por Faraday, $\Phi(t)=\frac{1}{N}\int v\,dt$. Si cierras el interruptor
justo cuando $v$ pasa por **cero**, el flujo arranca desde su valor inicial y crece durante
**medio ciclo completo** hasta $2\Phi_{max}$. Si además había magnetismo remanente $B_r$ del
mismo signo, se llega a $2\Phi_{max}+\Phi_r$: **saturación profunda**, $\mathcal R$ colapsa a
la del aire, y la corriente se dispara.

**Consecuencias prácticas:** 🔧
- La protección debe tener **retardo** o el interruptor se dispararía en cada arranque.
- El peor caso es cerrar en el **cruce por cero del voltaje**; el mejor, en el **pico**.
  Los interruptores de cierre controlado aprovechan esto.
- Es la misma razón por la que las fuentes conmutadas grandes llevan **NTC limitadores de
  corriente de arranque**.

### 2.13.2 Polaridad aditiva y sustractiva

**Prueba de polaridad:** se unen dos terminales adyacentes (H1 con X1), se aplica voltaje al
primario y se mide entre las otras dos.

- Lectura **menor** que la aplicada → **polaridad sustractiva** (los voltajes se restan).
- Lectura **mayor** → **polaridad aditiva**.

Norma ANSI: los transformadores de hasta 200 kVA y 8660 V suelen ser **aditivos**; los
mayores, **sustractivos**. Es indispensable conocerla antes de conectar en paralelo o de
formar un banco trifásico.

### 2.13.3 Conexión en paralelo

**Condiciones obligatorias:**

1. **Misma relación de transformación.** Si no, circula corriente entre ellos aun en vacío.
2. **Misma polaridad / mismo índice horario.**
3. **Misma secuencia de fases** (en trifásicos).
4. **Impedancias porcentuales iguales o muy parecidas** — si no, no se reparten la carga en
   proporción a su capacidad: **el de menor %Z se sobrecarga**.

La carga se reparte **inversamente proporcional a la impedancia p.u.**:

```math
\frac{S_A}{S_B}=\frac{Z_{pu,B}}{Z_{pu,A}}\cdot\frac{S_{nom,A}}{S_{nom,B}}
```

---

## 2.14 Problemas propuestos

**P2.1** Un transformador de 50 kVA, 2400/240 V, 60 Hz. Halla $a$, $I_{1n}$, $I_{2n}$, y la
impedancia base de cada lado.

**P2.2** El transformador de P2.1 tiene $R_{eq}=1.2\ \Omega$ y $X_{eq}=4.8\ \Omega$ referidos
al **primario**. (a) Exprésalos en p.u. (b) Halla la RV a plena carga con fp = 0.85
atrasado. (c) Con fp = 0.85 adelantado.

**P2.3** Pruebas sobre un transformador de 15 kVA, 2300/230 V:
- Vacío (lado BT): 230 V, 2.1 A, 50 W
- Corto (lado AT): 47 V, 6.52 A, 160 W

Halla los 4 parámetros del circuito equivalente **referidos al lado de AT**, y verifica que
el %Z sea razonable.

**P2.4** Con el transformador de P2.3, calcula la eficiencia a plena carga con fp = 0.9
atrasado, la fracción de carga de máxima eficiencia, y $\eta_{max}$.

**P2.5** Un transformador de 5 kVA, 480/120 V se conecta como autotransformador 600/480 V.
(a) ¿Cuál es su nueva capacidad en kVA? (b) ¿Cuánta potencia pasa por conducción y cuánta
por transformación?

**P2.6** Un banco Y–Δ alimenta con 34.5 kV de línea en el primario y entrega 480 V de línea.
Cada transformador es de 500 kVA. Halla la relación de vueltas por fase y la corriente de
línea nominal en cada lado.

**P2.7** 🔴 Un transformador de 60 Hz, 480/120 V, se conecta a 480 V, 50 Hz. ¿Qué le pasa?
Cuantifícalo. ¿Y si lo conectas a 400 V, 50 Hz?

**P2.8** 🔧 Necesitas acoplar un sensor de 50 Ω a una entrada de instrumentación de 2 kΩ
usando un transformador. ¿Qué relación de vueltas necesitas?

<details>
<summary><b>Respuestas</b></summary>

**P2.1** $a=10$. $I_{1n}=50\,000/2400=20.83$ A; $I_{2n}=50\,000/240=208.3$ A.
$Z_{base,AT}=2400^2/50\,000=115.2\ \Omega$; $Z_{base,BT}=240^2/50\,000=1.152\ \Omega$.
(Nota: $115.2/1.152=100=a^2$ ✔)

**P2.2** (a) $R_{pu}=1.2/115.2=0.01042$; $X_{pu}=4.8/115.2=0.04167$; $\lvert Z_{pu} \rvert=0.0429$ (4.29 %).
(b) $\varphi=-31.79^\circ$; $\mathbf I=20.83\angle{-31.79^\circ}=17.71-j10.97$ A.
$\mathbf I\mathbf Z=(17.71-j10.97)(1.2+j4.8)=(21.25+52.66)+j(85.01-13.16)=73.91+j71.85$.
$\mathbf V_1=2473.9+j71.85=2474.9$ V → **RV = +3.12 %**.
(c) $\mathbf I=17.71+j10.97$: $\mathbf I\mathbf Z=(21.25-52.66)+j(85.01+13.16)=-31.41+j98.17$.
$\mathbf V_1=2368.6+j98.2=2370.6$ V → **RV = −1.23 %** (sube el voltaje).

**P2.3** $a=10$; $I_{1n}=6.52$ A; $I_{2n}=65.2$ A. ✔ (la prueba de corto se hizo a $I_{nom}$).
*Vacío (en BT):* $R_C=230^2/50=1058\ \Omega$; $\lvert Y \rvert=2.1/230=9.130\times10^{-3}$;
fp$=50/(230\times2.1)=0.1035$, $\theta=-84.06^\circ$; $B_M=9.130\times10^{-3}\sin(84.06^\circ)=9.081\times10^{-3}$
→ $X_M=110.1\ \Omega$.
*Referidos a AT* (×100): $R_C'=\mathbf{105.8\ \text{k}\Omega}$, $X_M'=\mathbf{11.01\ \text{k}\Omega}$.
*Corto (ya en AT):* $\lvert Z_{eq} \rvert=47/6.52=7.209\ \Omega$; $R_{eq}=160/6.52^2=\mathbf{3.764\ \Omega}$;
$X_{eq}=\sqrt{7.209^2-3.764^2}=\mathbf{6.150\ \Omega}$.
*Verificación:* $Z_{base}=2300^2/15\,000=352.7\ \Omega$ → $\lvert Z_{pu} \rvert=7.209/352.7=0.0204=\mathbf{2.04\ \%}$.
Un poco bajo pero plausible para un transformador chico. $R_{pu}=1.07\%$, $X_{pu}=1.74\%$.

**P2.4** $P_{sal}=15\,000(0.9)=13\,500$ W; $P_{Cu}=160$ W; $P_{nú}=50$ W.
$\eta=13\,500/13\,710=\mathbf{98.47\ \%}$.
$x_{\eta max}=\sqrt{50/160}=0.559$ → **55.9 % de carga (8.39 kVA)**.
$\eta_{max}=\dfrac{0.559(15\,000)(0.9)}{0.559(15\,000)(0.9)+50+50}=\dfrac{7547}{7647}=\mathbf{98.69\ \%}$.

**P2.5** $N_C\to480$ V, $N_{SE}\to120$ V.
(a) $S_{IO}/S_W=(120+480)/120=5$ → $S_{IO}=5\times5=\mathbf{25\ kVA}$.
(b) Por transformación: **5 kVA**. Por conducción directa: $25-5=\mathbf{20\ kVA}$.

**P2.6** Primario Y: $V_\phi=34\,500/\sqrt3=19\,919$ V. Secundario Δ: $V_\phi=V_L=480$ V.
$a=19\,919/480=\mathbf{41.5}$.
Banco: $S=3(500)=1500$ kVA. $I_{L,prim}=1\,500\,000/(\sqrt3\times34\,500)=\mathbf{25.1\ A}$;
$I_{L,sec}=1\,500\,000/(\sqrt3\times480)=\mathbf{1804\ A}$.

**P2.7** $B_{max}\propto V/f$. A 480 V/50 Hz, $V/f$ sube $60/50=1.20$ → **$B_{max}$ sube 20 %**.
Si estaba diseñado a 1.5 T, ahora opera a 1.8 T → **saturación**: la corriente de
magnetización puede multiplicarse por 5–10, con calentamiento severo y posible falla. **No
se debe hacer.**
A **400 V, 50 Hz**: $V/f=400/50=8.0$ contra el original $480/60=8.0$. **Idéntico** → el
flujo es el mismo y el transformador opera perfecto, entregando $120\times(400/480)=100$ V
en el secundario. *(Este es el mismo razonamiento V/f de los variadores.)*

**P2.8** $Z'=a^2Z$ → $2000=a^2(50)$ → $a=\sqrt{40}=\mathbf{6.32}$, con el sensor en el lado de
menos vueltas. Ej.: 20:126 vueltas.

</details>

---

**Anterior:** [← Unidad 1](01-circuitos-magneticos.md) · **Siguiente:** [Unidad 3 — Máquinas de CD →](03-maquinas-cd.md)
