# Unidad 4 — Máquinas síncronas

> **Importancia:** prácticamente **el 100 % de la energía eléctrica del mundo** se genera
> con máquinas síncronas (hidro, térmica, nuclear, geotérmica, eólica moderna). Y como
> motor, es la única que gira a velocidad **exactamente** constante y que puede **entregar**
> potencia reactiva a la red. Además, el **PMSM** de los autos eléctricos y de los
> servomotores industriales es una máquina síncrona de imanes permanentes. 🔧

**Contenido**

- [§4.1 Construcción](#41-construcción)
- [§4.2 Velocidad síncrona](#42-velocidad-síncrona)
- [§4.3 El campo magnético giratorio](#43-el-campo-magnético-giratorio-la-demostración-clave-del-curso)
- [§4.4 Voltaje generado](#44-voltaje-generado)
- [§4.5 Circuito equivalente y reactancia síncrona](#45-circuito-equivalente-y-reactancia-síncrona)
- [§4.6 Pruebas de vacío y cortocircuito](#46-pruebas-de-vacío-y-cortocircuito)
- [§4.7 El generador síncrono bajo carga](#47-el-generador-síncrono-bajo-carga)
- [§4.8 Potencia y ángulo de par](#48-potencia-y-ángulo-de-par)
- [§4.9 Operación en paralelo con la red](#49-operación-en-paralelo-con-la-red-bus-infinito)
- [§4.10 El motor síncrono y las curvas V](#410-el-motor-síncrono-y-las-curvas-v)
- [§4.11 Arranque del motor síncrono](#411-arranque-del-motor-síncrono)
- [§4.12 Problemas propuestos](#412-problemas-propuestos)

---

## 4.1 Construcción

### La inversión respecto a la máquina de CD

| | Máquina de **CD** | Máquina **síncrona** |
|---|---|---|
| **Estator** | campo (polos con $I_F$ de CD) | **armadura** (3 devanados de CA, la potencia) |
| **Rotor** | armadura (potencia) | **campo** (devanado con $I_F$ de **CD**) |
| Contactos deslizantes | escobillas + conmutador (manejan **toda** la potencia) | anillos rozantes (manejan solo la corriente de campo) o ninguno (sin escobillas) |

**Por qué esta inversión es mejor:** en la máquina síncrona los contactos deslizantes solo
manejan **1–3 %** de la potencia (la del campo). La potencia principal sale por terminales
**fijas** del estator, que pueden aislarse para 13.8 kV o 25 kV sin problema. Un conmutador
nunca podría hacer eso.

### Tipos de rotor

| | **Polos salientes** | **Rotor cilíndrico (liso)** |
|---|---|---|
| Aspecto | polos que sobresalen, con bobinas alrededor | cilindro macizo con ranuras y devanado distribuido |
| Número de polos | muchos (4 a 60+) | pocos (2 o 4) |
| Velocidad | baja (100–900 rpm) | alta (1800 o 3600 rpm) |
| Motor primario típico | **turbina hidráulica**, motor diésel | **turbina de vapor o gas** |
| Diámetro / longitud | grande / corto (como una rueda) | pequeño / largo (como un cigarro) |
| Modelo | requiere **dos reactancias** ($X_d$, $X_q$) | una sola $X_s$ |

**Por qué:** un rotor de 3600 rpm sufre fuerzas centrífugas enormes; polos que sobresalen
saldrían disparados. Por eso alta velocidad ⇒ cilíndrico. Una turbina hidráulica gira lento,
así que necesita muchos polos para dar 60 Hz (§4.2), y muchos polos ⇒ salientes.

### Excitación del campo

- **Clásica:** una **excitatriz** (generador de CD) en el mismo eje alimenta el campo por
  **anillos rozantes**.
- **Sin escobillas (brushless):** un pequeño alternador **invertido** (campo en el estator,
  armadura en el rotor) con un **rectificador de diodos montado en el propio rotor**. Sin
  contactos deslizantes: cero mantenimiento. **Es el estándar moderno.** 🔧
- **Imanes permanentes (PMSM):** el rotor lleva imanes de NdFeB. No hay $I_F$ que ajustar,
  pero tampoco se puede controlar el flujo (salvo por electrónica: *field weakening*).
  Es el motor de los autos eléctricos y de los servos industriales.

---

## 4.2 Velocidad síncrona

```math
\boxed{n_s=\frac{120\,f}{P}\ [\text{rpm}] \qquad\qquad \omega_s=\frac{4\pi f}{P}\ [\text{rad/s}]}
```

donde $P$ = número de **polos** (siempre par) y $f$ = frecuencia eléctrica [Hz].

📐 **De dónde sale el 120:** un par de polos (N-S) corresponde a **una vuelta eléctrica**
completa (360° eléctricos). Con $P$ polos hay $P/2$ pares, así que una vuelta mecánica son
$P/2$ ciclos eléctricos:

```math
f = \frac{n\ [\text{rpm}]}{60}\cdot\frac{P}{2}\quad\Longrightarrow\quad n=\frac{120f}{P}
```

**Relación de ángulos:** $\theta_{\text{eléctrico}}=\dfrac{P}{2}\,\theta_{\text{mecánico}}$.

### Tabla que debes tener en la cabeza

| Polos | $n_s$ a **60 Hz** | $n_s$ a 50 Hz |
|---|---|---|
| 2 | **3600 rpm** | 3000 rpm |
| 4 | **1800 rpm** | 1500 rpm |
| 6 | **1200 rpm** | 1000 rpm |
| 8 | **900 rpm** | 750 rpm |
| 10 | 720 rpm | 600 rpm |
| 12 | 600 rpm | 500 rpm |

> 💡 **Truco de reconocimiento:** si en una placa lees **1750 rpm**, es un motor de
> **inducción** de 4 polos (síncrona 1800, con ~2.8 % de deslizamiento). Si lees
> **1800 rpm exactos**, es **síncrono**. Los números "redondos" delatan a la máquina
> síncrona. Ver §5.3.

---

## 4.3 El campo magnético giratorio (la demostración clave del curso)

> Este resultado es el que hace posibles **todas** las máquinas de CA. Merece su propia
> sección y merece que lo entiendas, no que lo memorices.

### El enunciado

> **Tres devanados idénticos, colocados a 120° en el espacio, alimentados con corrientes
> trifásicas balanceadas desfasadas 120° en el tiempo, producen un campo magnético de
> magnitud CONSTANTE que GIRA a velocidad síncrona.**

Es decir: **un campo que gira, sin que nada se mueva mecánicamente**.

### 📐 La demostración completa

Sean tres devanados $aa'$, $bb'$, $cc'$ cuyos ejes magnéticos apuntan a 0°, 120° y 240° en
el espacio. Les inyectamos:

```math
i_a=I_M\sin\omega t,\qquad i_b=I_M\sin(\omega t-120^\circ),\qquad i_c=I_M\sin(\omega t-240^\circ)
```

Cada devanado produce una densidad de flujo **pulsante** a lo largo de su propio eje:

```math
\vec B_a=B_M\sin(\omega t)\,\angle0^\circ,\quad \vec B_b=B_M\sin(\omega t-120^\circ)\,\angle120^\circ,\quad \vec B_c=B_M\sin(\omega t-240^\circ)\,\angle240^\circ
```

**Descomponemos en componentes cartesianas.** Con
$\angle0^\circ=(1,0)$, $\angle120^\circ=(-\tfrac12,\tfrac{\sqrt3}{2})$, $\angle240^\circ=(-\tfrac12,-\tfrac{\sqrt3}{2})$:

```math
B_x=B_M\left[\sin\omega t-\tfrac12\sin(\omega t-120^\circ)-\tfrac12\sin(\omega t-240^\circ)\right]
```

```math
B_y=B_M\left[\tfrac{\sqrt3}{2}\sin(\omega t-120^\circ)-\tfrac{\sqrt3}{2}\sin(\omega t-240^\circ)\right]
```

Expandimos con $\sin(A-B)=\sin A\cos B-\cos A\sin B$:

```math
\sin(\omega t-120^\circ)=-\tfrac12\sin\omega t-\tfrac{\sqrt3}{2}\cos\omega t
```

```math
\sin(\omega t-240^\circ)=-\tfrac12\sin\omega t+\tfrac{\sqrt3}{2}\cos\omega t
```

Sustituyendo en $B_x$:

```math
B_x=B_M\left[\sin\omega t+\tfrac14\sin\omega t+\tfrac{\sqrt3}{4}\cos\omega t+\tfrac14\sin\omega t-\tfrac{\sqrt3}{4}\cos\omega t\right]=\boxed{\tfrac32 B_M\sin\omega t}
```

Y en $B_y$:

```math
B_y=B_M\tfrac{\sqrt3}{2}\left[(-\tfrac12\sin\omega t-\tfrac{\sqrt3}{2}\cos\omega t)-(-\tfrac12\sin\omega t+\tfrac{\sqrt3}{2}\cos\omega t)\right]=\boxed{-\tfrac32B_M\cos\omega t}
```

**El resultado:**

```math
\vec B_{neto}=\tfrac32B_M\left(\sin\omega t\,,\,-\cos\omega t\right)
```

```math
\lvert \vec B_{neto} \rvert=\tfrac32B_M\sqrt{\sin^2\omega t+\cos^2\omega t}=\boxed{1.5\,B_M=\text{CONSTANTE}}
```

```math
\angle\vec B_{neto}=\arctan\!\left(\frac{-\cos\omega t}{\sin\omega t}\right)=\omega t-90^\circ\ \Longrightarrow\ \text{gira a }\omega
```

### 🔑 Las tres conclusiones (memorízalas)

1. **La magnitud del campo resultante es constante:** $1.5\,B_M$ (el 50 % más que el pico de
   un devanado solo). No pulsa. No vibra.
2. **El campo gira** a velocidad angular $\omega$ eléctrica ⇒ $n_s=120f/P$ mecánicas.
3. **El sentido de giro depende del orden de las corrientes.** Intercambiar dos fases
   invierte el giro (§0.3.5). **Ahora sabes exactamente por qué.**

### Por qué esto lo cambia todo

Sin campo giratorio, todo motor de CA necesitaría un conmutador. Con él:

- El **motor síncrono** solo tiene que "enganchar" su rotor magnetizado al campo giratorio.
- El **motor de inducción** (§5) usa el campo giratorio para inducir corrientes en un rotor
  **sin conexiones eléctricas**: el motor más simple, barato y robusto jamás construido.

### 💡 Analogía física exacta

Imagina que arrastras un imán con la mano en círculos sobre una mesa. Debajo, otro imán
(libre) lo sigue: **eso es el motor síncrono** — gira exactamente a tu ritmo o se pierde.
Si en vez del imán pones un disco de aluminio, las corrientes inducidas en él lo hacen
girar, pero **siempre un poco más lento**: **ese es el motor de inducción**. Toda la unidad
5 está contenida en esta analogía.

---

## 4.4 Voltaje generado

```math
\boxed{E_A=K\,\phi\,\omega} \qquad\text{o en forma práctica:}\qquad E_A=4.44\,f\,N_\phi\,\phi\,k_w
```

| Símbolo | Significado |
|---|---|
| $E_A$ | fem interna generada **por fase** |
| $\phi$ | flujo por polo, producido por la corriente de campo $I_F$ |
| $N_\phi$ | vueltas en serie por fase |
| $k_w$ | **factor de devanado** ($\approx0.85$–$0.96$) |

Compara con $E=4.44fN\Phi$ del transformador (§2.3): **es la misma ecuación**, corregida por
$k_w$.

### El factor de devanado $k_w=k_d\cdot k_p$

En un transformador todas las vueltas de una bobina están en el mismo lugar, así que sus
voltajes se suman **aritméticamente**. En una máquina de CA las bobinas están **distribuidas
en varias ranuras** y a menudo **acortadas de paso**, así que sus voltajes están desfasados
y se suman **fasorialmente**: la suma es menor.

- **$k_d$ (factor de distribución):** por repartir el devanado en $q$ ranuras por polo y
  fase. Vale $k_d=\dfrac{\sin(q\gamma/2)}{q\sin(\gamma/2)}$, donde $\gamma$ es el ángulo
  eléctrico entre ranuras.
- **$k_p$ (factor de paso):** por acortar el paso de bobina un ángulo $\rho$. Vale
  $k_p=\cos(\rho/2)$.

**¿Por qué se hace, si reduce el voltaje?** Porque **elimina armónicas**: el paso acortado
mata selectivamente la 5.ª y 7.ª armónica y la distribución suaviza la onda. Se sacrifica
~5 % de fundamental para obtener una senoide casi perfecta. **Vale la pena.**

**Lo importante para esta materia:** $E_A\propto\phi\propto I_F$ (mientras no sature), y
$E_A\propto n$. Con eso resuelves todos los problemas.

---

## 4.5 Circuito equivalente y reactancia síncrona

### Las tres cosas que hacen que $V_\phi\ne E_A$

1. **Reacción de inducido.** La corriente $I_A$ del estator crea su **propio** campo
   giratorio, que se suma al del rotor. El campo neto cambia y con él el voltaje. Se
   demuestra que este efecto se modela **exactamente** como una reactancia $X_{ar}$ en
   serie. (📐 Razón: el voltaje que produce la reacción de inducido resulta ser
   proporcional a $I_A$ y **atrasado 90°** respecto a ella — que es justo lo que hace una
   reactancia.)
2. **Reactancia de dispersión** $X_l$: el flujo del estator que no llega al entrehierro.
3. **Resistencia del devanado** $R_A$: pequeña, a menudo despreciable.

Las dos reactancias se juntan en la **reactancia síncrona**:

```math
\boxed{X_s=X_{ar}+X_l}
```

### El circuito equivalente por fase

```
   (  E_A  )────[R_A]────[jX_s]────○  ← terminal
                                    │
                                   V_φ
                                    │
   ────────────────────────────────○
```

**Ecuación fundamental (¡el signo depende del modo!):**

```math
\text{GENERADOR:}\quad \boxed{\mathbf E_A=\mathbf V_\phi+(R_A+jX_s)\mathbf I_A}
```

```math
\text{MOTOR:}\quad \boxed{\mathbf E_A=\mathbf V_\phi-(R_A+jX_s)\mathbf I_A}
```

> 🔴 Es el mismo criterio de §3.3: en el generador la corriente **sale** de la máquina
> ($E_A>V_\phi$ típicamente); en el motor **entra** ($E_A<V_\phi$ si está subexcitado).
> Si prefieres una sola ecuación, usa siempre la de generador y deja que $\mathbf I_A$ salga
> negativa cuando sea motor.

**Valores típicos:** $X_s=0.8$–$1.5$ p.u. (¡mucho mayor que el 0.05 de un transformador!),
$R_A=0.01$–$0.05$ p.u. Por eso $R_A$ casi siempre se desprecia.

> 💡 Que $X_s$ sea del orden de 1 p.u. tiene una consecuencia importante:
> la **corriente de cortocircuito sostenida** de un generador es solo ~1 p.u.,
> es decir, **apenas la nominal**. Un generador no puede alimentar una falla indefinidamente
> con corriente enorme (a diferencia de la red). Por eso los generadores de emergencia
> necesitan protecciones especiales.

---

## 4.6 Pruebas de vacío y cortocircuito

### Prueba de circuito abierto (OCC — *Open Circuit Characteristic*)

- La máquina gira a velocidad **nominal**, con terminales **abiertas**.
- Se varía $I_F$ y se mide $V_{\phi,vacío}$. Como no hay corriente de armadura, no hay
  caídas: $V_\phi=E_A$.
- La gráfica $E_A$ vs $I_F$ es **la curva de magnetización** de la máquina (§1.4 otra vez).
  Es lineal al principio y **satura**.

### Prueba de cortocircuito (SCC — *Short Circuit Characteristic*)

- La máquina gira a velocidad nominal con las terminales **en cortocircuito** a través de
  amperímetros.
- Se varía $I_F$ y se mide $I_A$. La gráfica $I_A$ vs $I_F$ es **una recta**.

📐 **¿Por qué la SCC no satura?** En cortocircuito, $V_\phi=0$, así que toda la $E_A$ cae
en $X_s$: $\mathbf I_A=\mathbf E_A/(jX_s)$. Esa corriente atrasa 90° a $E_A$, lo que hace
que su reacción de inducido sea **puramente desmagnetizante**. Resultado: el flujo neto en
el entrehierro es **muy pequeño** y el hierro **nunca se satura**. Por eso es una recta
perfecta.

### Cálculo de $X_s$

```math
\boxed{X_s(I_F)=\frac{E_{A,\,OCC}(I_F)}{I_{A,\,SCC}(I_F)}}\qquad\text{(ambos al MISMO }I_F)
```

Si se quiere incluir $R_A$: $Z_s=E_A/I_A$ y $X_s=\sqrt{Z_s^2-R_A^2}$.
$R_A$ se mide aparte con una **prueba de CD** (aplicar CD entre dos terminales y medir; en Y,
$R_A=R_{medida}/2$).

> 🔴 **$X_s$ NO es constante**: como la OCC satura y la SCC no, el cociente **disminuye** al
> subir $I_F$. Hay dos valores usados:
> - **$X_s$ no saturada:** con la parte **lineal** de la OCC (extrapolada). Se usa para
>   estudios de cortocircuito.
> - **$X_s$ saturada:** al valor de $I_F$ que da voltaje **nominal** en vacío. Se usa para
>   regulación de voltaje. **Es la que piden normalmente.**

### Relación de cortocircuito (SCR)

```math
SCR=\frac{I_F\ \text{para }V_{nom}\ \text{en vacío}}{I_F\ \text{para }I_{nom}\ \text{en corto}}=\frac{1}{X_{s,sat}\ [\text{p.u.}]}
```

Un SCR alto (≈1) significa $X_s$ baja: **máquina "rígida"**, buena regulación, más estable,
pero **más cara** (más hierro). Los turbogeneradores modernos tienen SCR de 0.5–0.7.

---

## 4.7 El generador síncrono bajo carga

### Ejemplo 4.1 — El problema tipo de esta unidad

Generador síncrono de **50 kVA, 480 V, 60 Hz, conexión Y**, $X_s=1.0\ \Omega$, $R_A\approx0$.
Opera a plena carga. Halla $E_A$, $\delta$ y la regulación de voltaje para tres factores de
potencia.

**Paso 0:**

```math
V_\phi=\frac{480}{\sqrt3}=277.1\ \text{V}\qquad I_A=\frac{50\,000}{\sqrt3(480)}=60.14\ \text{A}
```

**Caso 1 — fp = 0.8 atrasado** ($\mathbf I_A=60.14\angle{-36.87^\circ}=48.11-j36.08$):

```math
\mathbf E_A=277.1+j(1.0)(48.11-j36.08)=277.1+36.08+j48.11=313.2+j48.11
```

```math
\lvert \mathbf E_A \rvert=\mathbf{316.9\ V},\quad \delta=\mathbf{8.73^\circ}
```

```math
\text{RV}=\frac{316.9-277.1}{277.1}=\mathbf{+14.35\ \%}
```

**Los tres casos juntos:**

| Factor de potencia | $\lvert \mathbf E_A \rvert$ | $\delta$ | **RV** | ¿Qué hace la carga? |
|---|---|---|---|---|
| 0.8 **atrasado** | 316.9 V | 8.73° | **+14.35 %** | **desmagnetiza** → hay que excitar más |
| 1.0 | 283.6 V | 12.24° | **+2.33 %** | casi neutra |
| 0.8 **adelantado** | 245.8 V | 11.29° | **−11.31 %** | **magnetiza** → el voltaje sube solo |

### 🔑 La interpretación física (esto es lo que se pregunta)

**Con carga inductiva (atrasada):** $\mathbf I_A$ atrasa a $\mathbf V_\phi$, y su reacción
de inducido **se opone** al campo del rotor → el flujo neto baja → $V_\phi$ cae. **Efecto
desmagnetizante.** Para sostener el voltaje hay que **subir $I_F$**.

**Con carga capacitiva (adelantada):** la reacción de inducido **refuerza** el campo del
rotor. **Efecto magnetizante.** El voltaje **sube** por sí solo → RV negativa.

> 🔧 **Consecuencia operativa real:** el regulador automático de voltaje (**AVR**) de un
> generador es exactamente un lazo de control que ajusta $I_F$ para mantener $V$ constante
> cuando cambia el factor de potencia de la carga. Es lo que hace que la planta de
> emergencia de un hospital mantenga 220 V sin importar qué se conecte. Es el mismo
> fenómeno que la RV del transformador (§2.8), y también es el efecto Ferranti.

---

## 4.8 Potencia y ángulo de par

### La ecuación potencia-ángulo (la más importante de la unidad)

Despreciando $R_A$:

```math
\boxed{P_{3\phi}=\frac{3\,V_\phi\,E_A}{X_s}\sin\delta}\qquad\qquad \boxed{Q_{3\phi}=\frac{3V_\phi(E_A\cos\delta-V_\phi)}{X_s}}
```

$\delta$ = **ángulo de par** o **ángulo de potencia**: el ángulo entre $\mathbf E_A$ (rotor)
y $\mathbf V_\phi$ (red).

📐 **De dónde sale:** $P=3V_\phi I_A\cos\varphi$. Del diagrama fasorial con $R_A=0$,
la componente de $\mathbf I_A$ en fase con $\mathbf V_\phi$ es
$I_A\cos\varphi=\dfrac{E_A\sin\delta}{X_s}$. Sustituyendo, sale la fórmula.

**Verificación con el Ejemplo 4.1 (fp 0.8 atrasado):**

```math
P=\frac{3(277.1)(316.9)\sin(8.73^\circ)}{1.0}=40\,000\ \text{W}=50\ \text{kVA}\times0.8\quad\checkmark
```

### 🔑 Cinco lecturas de $P=\frac{3V_\phi E_A}{X_s}\sin\delta$

1. **$\delta$ es la "palanca" de la potencia activa.** Con $V_\phi$ y $E_A$ fijos, **toda** la
   potencia se controla con $\delta$ — y $\delta$ se controla **con el par mecánico** del
   motor primario (turbina). *Más vapor ⇒ más $\delta$ ⇒ más potencia eléctrica.*
2. **$\delta>0$** ⇒ el rotor **adelanta** al campo del estator ⇒ **GENERADOR**.
   **$\delta<0$** ⇒ el rotor **atrasa** ⇒ **MOTOR**. El signo de $\delta$ es literalmente el
   modo de operación.
3. **Potencia máxima en $\delta=90^\circ$:** $P_{max}=\dfrac{3V_\phi E_A}{X_s}$. Se llama
   **límite estático de estabilidad**.
4. **Pasar de 90° NO da más potencia: da MENOS.** Y ahí el sistema es inestable: al perder
   potencia el rotor frena aún más, $\delta$ crece más, pierde más… **pérdida de sincronismo
   (*polo deslizante*)**. La máquina vibra violentamente y las protecciones la disparan.
   En operación real se trabaja con $\delta\le30^\circ$ para tener margen.
5. **Subir $I_F$ (y con ella $E_A$) aumenta el margen de estabilidad**, porque sube $P_{max}$.

### El par

```math
\tau_{ind}=\frac{P_{conv}}{\omega_s}=\frac{3V_\phi E_A\sin\delta}{\omega_s X_s}
```

Y como $\omega_s$ es **constante** (velocidad síncrona), $\tau\propto P$. **En una máquina
síncrona, hablar de par o de potencia es lo mismo.**

---

## 4.9 Operación en paralelo con la red (bus infinito)

### Qué es un "bus infinito"

Una red tan grande que su **voltaje y frecuencia no cambian** sin importar lo que le
conectes. La red de CFE, vista desde tu generador de 50 kVA, es un bus infinito.

### Las cuatro condiciones de sincronización (¡de examen!)

Antes de cerrar el interruptor que conecta el generador a la red:

| # | Condición | Cómo se ajusta | Qué pasa si falla |
|---|---|---|---|
| 1 | **Mismo voltaje** (magnitud eficaz) | corriente de campo $I_F$ | circula gran corriente reactiva |
| 2 | **Misma frecuencia** | velocidad del motor primario | oscilaciones y golpe de par |
| 3 | **Misma secuencia de fases** | intercambiar dos fases | **cortocircuito violento**: se destruye la máquina |
| 4 | **Mismo ángulo de fase** (en el instante de cierre) | esperar el momento correcto | golpe de par que puede romper el eje |

**Instrumentos para hacerlo:**
- **Sincronoscopio:** una aguja que gira; cuando apunta a las 12 (y gira lentamente en
  sentido "rápido"), se cierra.
- **Método de las 3 lámparas:** conectadas entre las fases del generador y las de la red.
  - *Lámparas apagadas simultáneamente* → sincronismo correcto → cerrar.
  - *Lámparas que encienden y apagan en secuencia rotatoria* → **secuencia de fases
    incorrecta** → intercambiar dos fases.

**En la práctica moderna:** un **sincronizador automático** hace todo esto y cierra el
interruptor en el instante exacto.

### 🔑 Qué controla qué, una vez conectado al bus infinito

Esta tabla resuelve la mitad de las preguntas conceptuales de la unidad:

| Si aumentas… | …cambia | …y NO cambia |
|---|---|---|
| **Par mecánico** (más combustible/vapor) | **$P$ entregada** ↑ y $\delta$ ↑ | la velocidad (**sigue siendo $n_s$**), $V$, $f$ |
| **Corriente de campo $I_F$** (más excitación) | **$Q$ entregada** ↑ y $E_A$ ↑ | $P$, la velocidad, $V$, $f$ |

> 🔑 **La conclusión que hay que grabarse:**
> **El motor primario controla la POTENCIA ACTIVA. La excitación controla la POTENCIA
> REACTIVA.** Y la velocidad **no cambia jamás**: la impone la red.

📐 **Por qué la velocidad no cambia:** un generador aislado que recibe más par **acelera**.
Uno conectado al bus infinito no puede acelerar (está amarrado magnéticamente a los 60 Hz de
la red), así que el par extra se convierte en un **avance de ángulo** $\delta$, y por
$P=\frac{3V_\phi E_A}{X_s}\sin\delta$, en **más potencia eléctrica**. La energía extra sale
por los cables en vez de en forma de velocidad.

---

## 4.10 El motor síncrono y las curvas V

### Cómo produce par

El campo giratorio del estator (§4.3) "arrastra" magnéticamente al rotor excitado. El rotor
gira **exactamente** a $n_s$ — nunca más rápido, nunca más lento. Al cargarlo, el rotor
**se atrasa un ángulo $\delta$** (sin bajar de velocidad), y ese atraso es lo que produce el par.

**Analogía:** dos imanes unidos por un resorte invisible. Al cargar, el resorte se estira
(crece $\delta$) pero la velocidad de giro es la misma. Si estiras demasiado
($\delta>90^\circ$), **el resorte se rompe**: pérdida de sincronismo.

```math
\tau_{max}=\frac{3V_\phi E_A}{\omega_s X_s}\quad\text{(par de desenganche, \text{pull-out torque})}
```

### 🔑 El superpoder del motor síncrono: controlar su factor de potencia

**Un motor síncrono es el único motor cuyo factor de potencia se ajusta a voluntad**, con
solo girar la perilla de la corriente de campo.

| Estado | Condición | $\mathbf E_A$ vs $\mathbf V_\phi$ | Factor de potencia | La máquina… |
|---|---|---|---|---|
| **Subexcitado** | $I_F$ bajo | $E_A\cos\delta<V_\phi$ | **atrasado** | **consume** $Q$ (como un inductor) |
| **Excitación normal** | $I_F$ justo | $E_A\cos\delta=V_\phi$ | **unitario** | ni consume ni entrega $Q$ |
| **Sobreexcitado** | $I_F$ alto | $E_A\cos\delta>V_\phi$ | **adelantado** | **ENTREGA** $Q$ (como un capacitor) 🔑 |

📐 De $Q=\dfrac{3V_\phi(E_A\cos\delta-V_\phi)}{X_s}$: el signo de $Q$ es el signo de
$(E_A\cos\delta-V_\phi)$. Ahí está toda la tabla.

### Ejemplo 4.2 — El mismo motor con tres excitaciones

Motor síncrono de **480 V, 60 Hz, Y**, $X_s=1.1\ \Omega$, que absorbe **74.6 kW** (100 HP).
$V_\phi=277.1$ V.

| Excitación | $I_A$ | $\mathbf E_A$ | $\lvert E_A \rvert$ | $\delta$ | fp |
|---|---|---|---|---|---|
| **Sub** | 112.2 A ∠−36.9° | $203.1-j98.7$ | **225.8 V** | −25.9° | 0.8 **atrasado** |
| **Normal** | 89.7 A ∠0° | $277.1-j98.7$ | **294.2 V** | −19.6° | **1.0** |
| **Sobre** | 112.2 A ∠+36.9° | $351.2-j98.7$ | **364.8 V** | −15.7° | 0.8 **adelantado** |

*(Cálculo del primer renglón: $\mathbf E_A=\mathbf V_\phi-jX_s\mathbf I_A=277.1-j1.1(89.76-j67.32)=277.1-74.05-j98.74$.)*

**Lee la tabla:** con la **misma potencia mecánica de salida**, subir la excitación llevó el
fp de 0.8 atrasado → 1.0 → 0.8 adelantado. Y la corriente es **mínima justo en fp unitario**
(89.7 A contra 112.2 A). Esa es la forma de la curva V.

### Las curvas V

Graficando $I_A$ vs $I_F$ para varias cargas constantes, salen curvas en forma de **V**:

```
  I_A │╲                              ╱
      │ ╲    P = 100 %              ╱
      │  ╲___                    __╱
      │      ╲___            __╱
      │  ╲       ╲________╱      ╱   ← P = 50 %
      │   ╲__               ___╱
      │      ╲_____________╱
      │            ●  ← mínimo: fp = 1
      └────────────────────────────► I_F
       ← atrasado │ adelantado →
```

- El **mínimo** de cada V ocurre en **fp = 1** (mínima corriente para esa potencia, mínimas
  pérdidas $I^2R$).
- A la **izquierda** del mínimo: subexcitado, fp atrasado.
- A la **derecha**: sobreexcitado, fp adelantado.
- Uniendo los mínimos se obtiene la **línea de fp unitario**.

### 🔧 Aplicación estrella: el condensador síncrono

Un motor síncrono **sin carga mecánica y sobreexcitado** es un **generador puro de potencia
reactiva**: un banco de capacitores **ajustable continuamente**. Se llama **condensador
síncrono** (o *capacitor síncrono*).

**Uso real:** en una planta con muchos motores de inducción (fp 0.75 atrasado), se instala
**un** motor síncrono grande que mueve el compresor principal **y además** corrige el factor
de potencia de toda la planta. Doble función, una sola máquina, y sin la multa de CFE.

**Ventaja sobre un banco de capacitores:** es **continuamente ajustable** y no resuena con
la red. Desventaja: cuesta más y tiene partes móviles. Hoy compite con los **STATCOM** de
electrónica de potencia.

### Comparación con el motor de inducción

| | **Síncrono** | **Inducción** (§5) |
|---|---|---|
| Velocidad | **exactamente** $n_s$, constante con la carga | $n_s$ menos el deslizamiento; varía con la carga |
| Factor de potencia | **ajustable**, puede ser adelantado | siempre atrasado (0.8–0.88) |
| Arranque | **no arranca solo** (§4.11) | arranca solo |
| Costo y mantenimiento | alto (necesita excitación) | bajo (jaula de ardilla: nada) |
| Eficiencia | mayor (sin pérdidas en el rotor) | menor |
| Uso típico | grandes compresores, molinos, corrección de fp | **todo lo demás** |

---

## 4.11 Arranque del motor síncrono

### 🔴 Por qué no arranca solo (pregunta garantizada de examen)

En reposo, el campo del estator gira a 3600 rpm (60 Hz) mientras el rotor está quieto. En
medio ciclo (8.3 ms) el campo del estator jala al rotor en un sentido; en el siguiente medio
ciclo, en el sentido **contrario**.

**El par medio en un ciclo es CERO.** El rotor, con su inercia, no alcanza a moverse en
8.3 ms. Solo vibra. **Nunca arranca.**

### Las tres soluciones

**(1) Devanados amortiguadores (jaula de ardilla / devanados *amortisseur*)** ← la clásica

Se ponen barras de cobre cortocircuitadas en las caras polares del rotor, **igual que la
jaula de un motor de inducción** (§5.1).

**Procedimiento de arranque:**
1. El campo de CD **se desconecta** (o se cortocircuita a través de una resistencia de
   descarga, para evitar el sobrevoltaje inducido en el devanado de campo).
2. Se energiza el estator: el motor arranca **como motor de inducción** usando la jaula.
3. Acelera hasta ~95 % de $n_s$ (no puede llegar a $n_s$: si lo hiciera, no habría
   deslizamiento y la jaula no daría par — §5.3).
4. **Se aplica la CD al campo.** El rotor "engancha" (*pull-in*) y sube a la velocidad
   síncrona exacta.
5. Una vez en sincronismo, **la jaula deja de funcionar** (no hay movimiento relativo →
   no hay corriente inducida). Queda como **amortiguador de oscilaciones**, que es su otra
   función y de donde viene su nombre.

> 🔴 **NUNCA arranques un motor síncrono con el campo abierto (en circuito abierto).** El
> campo giratorio induciría **miles de volts** en el devanado de campo (que tiene muchísimas
> vueltas) y rompería su aislamiento. Siempre se cortocircuita a través de una resistencia.
> Es el equivalente exacto de "nunca abras el secundario de un TC" (§2.12).

**(2) Motor auxiliar (*pony motor*)**: un motor de inducción pequeño lo lleva hasta cerca de
$n_s$; se sincroniza y se desacopla. Solo en máquinas grandes que arrancan sin carga.

**(3) 🔧 Variador de frecuencia (VFD)**: se arranca con $f$ muy baja (1–2 Hz), donde el campo
gira lento y el rotor **sí** puede engancharse, y se sube la frecuencia en rampa.
**Es la solución moderna**, y es exactamente cómo arrancan los PMSM de un auto eléctrico y
los servomotores. Sin jaula, sin motor auxiliar, sin drama.

---

## 4.12 Problemas propuestos

**P4.1** Un generador síncrono de 8 polos debe generar a 60 Hz. ¿A qué velocidad debe girar
su turbina? ¿Y si fueran 12 polos a 50 Hz?

**P4.2** Generador síncrono de 100 kVA, 600 V, Y, 60 Hz, $X_s=1.5\ \Omega$, $R_A=0.1\ \Omega$.
Opera a plena carga con fp 0.85 atrasado. Halla $E_A$, $\delta$ y la RV.

**P4.3** El generador de P4.2 se conecta a un bus infinito. Si se mantiene $E_A$ fija y se
aumenta el par de la turbina hasta que $\delta=25^\circ$, ¿cuánta potencia entrega? ¿Cuál es su
$P_{max}$?

**P4.4** Un motor síncrono de 480 V, Y, $X_s=2.0\ \Omega$, mueve una carga de 50 kW.
Se ajusta $I_F$ para que $E_A=350$ V por fase. Halla $\delta$, $\mathbf I_A$ y el factor de
potencia. ¿Está sub o sobreexcitado?

**P4.5** 🔴 Un motor síncrono trabaja a plena carga con fp unitario. Se aumenta la carga
mecánica un 30 % sin tocar $I_F$. ¿Qué pasa con: (a) la velocidad, (b) $\delta$, (c) $I_A$,
(d) el factor de potencia?

**P4.6** Una planta tiene motores de inducción que consumen 800 kW con fp 0.75 atrasado. Se
instala un motor síncrono de 200 kW (potencia eléctrica absorbida) que opera con fp 0.8
**adelantado**. Halla el factor de potencia global de la planta.

**P4.7** Pruebas sobre un generador síncrono, 480 V, Y, 60 Hz:
- OCC: con $I_F=5$ A se obtienen 480 V de línea en vacío.
- SCC: con $I_F=5$ A circulan 120 A por las líneas en cortocircuito.
- Prueba de CD entre dos terminales: 12 V, 30 A.
Halla $R_A$, $Z_s$ y $X_s$ por fase.

**P4.8** 🔧 Explica por qué un generador eólico moderno de imanes permanentes **no puede**
conectarse directamente a la red, y qué se hace en su lugar.

<details>
<summary><b>Respuestas</b></summary>

**P4.1** $n_s=120(60)/8=\mathbf{900\ \text{rpm}}$. Con 12 polos a 50 Hz: $120(50)/12=\mathbf{500\ \text{rpm}}$.

**P4.2** $V_\phi=600/\sqrt3=346.4$ V; $I_A=100\,000/(\sqrt3\times600)=96.23$ A.
$\varphi=-31.79^\circ$ → $\mathbf I_A=81.79-j50.69$ A.
$\mathbf Z_s=0.1+j1.5$. $\mathbf I_A\mathbf Z_s=(8.179+76.03)+j(122.7-5.069)=84.21+j117.6$.
$\mathbf E_A=346.4+84.21+j117.6=430.6+j117.6=\mathbf{446.4\ V}\ \angle\,\mathbf{15.28^\circ}$.
$\text{RV}=(446.4-346.4)/346.4=\mathbf{+28.9\ \%}$ *(alta, típico de máquinas síncronas: $X_s$ es grande).*

**P4.3** $P=\dfrac{3V_\phi E_A\sin\delta}{X_s}=\dfrac{3(346.4)(446.4)\sin25^\circ}{1.5}=\mathbf{130.7\ kW}$.
$P_{max}=\dfrac{3(346.4)(446.4)}{1.5}=\mathbf{309.3\ kW}$ (a $\delta=90^\circ$).
*(Nota: 130.7 kW ya excede los 100 kVA nominales — térmicamente no es sostenible. El límite
real de operación es el térmico, no el de estabilidad.)*

**P4.4** $V_\phi=277.1$ V. De $P=\dfrac{3V_\phi E_A\sin\delta}{X_s}$:

```math
\sin\delta=\frac{50\,000(2.0)}{3(277.1)(350)}=0.3437\Rightarrow\delta=\mathbf{-20.10^\circ}\ (\text{motor})
```

$\mathbf E_A=350\angle{-20.10^\circ}=328.7-j120.28$.
$\mathbf I_A=\dfrac{\mathbf V_\phi-\mathbf E_A}{jX_s}=\dfrac{(277.1-328.7)+j120.28}{j2.0}=\dfrac{-51.6+j120.28}{j2.0}$
$=60.14+j25.78=65.43\angle23.20^\circ$ A.
**fp $=\cos(23.20^\circ)=0.919$ ADELANTADO** → la máquina está **sobreexcitada**.
*Verificación:* $P=3(277.1)(65.45)\cos(23.17^\circ)=50.0$ kW ✔

**P4.5** (a) **La velocidad NO cambia**: sigue siendo exactamente $n_s$. Esa es la definición
de máquina síncrona.
(b) $\delta$ **aumenta** (de $\sin\delta\propto P$): si estaba en, digamos, 20°,
$\sin\delta$ sube 30 % → $\delta\approx26.1^\circ$.
(c) $I_A$ **aumenta** (más potencia con el mismo voltaje).
(d) El fp **empeora, volviéndose ATRASADO**. Al crecer $\delta$ con $E_A$ fijo,
$E_A\cos\delta$ **disminuye**, y por $Q=\frac{3V_\phi(E_A\cos\delta-V_\phi)}{X_s}$, la $Q$
pasa de 0 a **negativa**… es decir, el motor pasa a **consumir** reactivos.
**Moraleja: para mantener fp unitario al cargar más, hay que SUBIR $I_F$.** Eso es lo que
hace un regulador de fp automático. 🔧

**P4.6** Motores de inducción: $P_1=800$ kW, $\varphi_1=41.41^\circ$ → $Q_1=800\tan(41.41^\circ)=+705.6$ kvar.
Motor síncrono: $P_2=200$ kW, fp 0.8 **adelantado** → $\varphi_2=-36.87^\circ$ →
$Q_2=200\tan(-36.87^\circ)=-150.0$ kvar (**entrega** reactivos).
Totales: $P=1000$ kW, $Q=705.6-150.0=555.6$ kvar.

```math
\text{fp}=\cos\left[\arctan\left(\frac{555.6}{1000}\right)\right]=\cos(29.05^\circ)=\mathbf{0.874\ \text{atrasado}}
```

Subió de 0.75 a 0.874 **sin instalar un solo capacitor**, y además se obtuvieron 200 kW de
trabajo mecánico útil.

**P4.7** *Prueba de CD:* $R_{medida}=12/30=0.4\ \Omega$. En Y se miden **dos** devanados en
serie → $R_A=0.4/2=\mathbf{0.2\ \Omega}$ por fase.
*OCC:* $E_A=480/\sqrt3=277.1$ V por fase. *SCC:* $I_A=120$ A.
$Z_s=277.1/120=\mathbf{2.309\ \Omega}$; $X_s=\sqrt{2.309^2-0.2^2}=\mathbf{2.300\ \Omega}$.
*(Como se ve, despreciar $R_A$ habría dado 2.309 en vez de 2.300: 0.4 % de error. Por eso
casi siempre se desprecia.)*

**P4.8** Un generador de imanes permanentes tiene $E_A\propto n$ **y** $f\propto n$: no se
puede regular ni el voltaje (los imanes no se ajustan) ni la frecuencia (el viento no es
constante). Conectarlo directo a 60 Hz exigiría velocidad rigurosamente constante, lo que
tiraría casi toda la energía capturable del viento.
**Solución real:** el generador entrega CA de **frecuencia y voltaje variables**, que se
**rectifica a CD** y luego se **invierte** a 60 Hz fijos con un inversor sincronizado con la
red (convertidor *back-to-back* de escala completa). Así la turbina gira a la velocidad que
maximiza la captura de energía (**MPPT**) y la electrónica se encarga de la interfaz con la
red. Es exactamente lo mismo que hace el inversor de un auto eléctrico, al revés. 🔧

</details>

---

**Anterior:** [← Unidad 3](03-maquinas-cd.md) · **Siguiente:** [Unidad 5 — Máquinas de inducción →](05-maquinas-induccion.md)
