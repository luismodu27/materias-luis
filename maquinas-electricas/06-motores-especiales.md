# Unidad 6 — Motores especiales y selección de accionamientos

> 🔧 **Esta es TU unidad.** Todo lo anterior fue la física; aquí está la ingeniería
> mecatrónica. Los motores de este módulo son los que vas a especificar, programar y montar
> en un robot, una CNC, una impresora 3D, un dron o una celda automatizada. Y todos, sin
> excepción, se explican con lo que ya viste en las unidades 1 a 5.

**Contenido**

- [§6.1 Panorama: cómo se relacionan todos](#61-panorama-cómo-se-relacionan-todos)
- [§6.2 Motor a pasos (PaP / stepper)](#62-motor-a-pasos-pap--stepper)
- [§6.3 Servomotores](#63-servomotores)
- [§6.4 BLDC y PMSM](#64-bldc-y-pmsm-los-motores-de-la-década)
- [§6.5 Motor de reluctancia conmutada (SRM)](#65-motor-de-reluctancia-conmutada-srm)
- [§6.6 Motor universal y otros](#66-motor-universal-y-otros)
- [§6.7 Selección y dimensionamiento de un accionamiento](#67-selección-y-dimensionamiento-de-un-accionamiento)
- [§6.8 Problemas propuestos](#68-problemas-propuestos)

---

## 6.1 Panorama: cómo se relacionan todos

Todos los motores de esta unidad son **variantes** de los que ya estudiaste:

```
             ┌── conmutación MECÁNICA ──► Motor de CD con escobillas (§3)
             │                              └─► PMDC (imán permanente)
   El mismo  │                                    └─► Motor universal (funciona en CA)
   principio ┤
   (§0.4.7)  │                          ┌─► BLDC (fem trapezoidal, 6 pasos)
             └── conmutación ELECTRÓNICA┤
                                        ├─► PMSM (fem senoidal, FOC) = síncrono (§4)
                                        ├─► Motor a pasos (lazo abierto, muchos polos)
                                        └─► SRM (par de reluctancia puro, §1.8.3)
```

> 🔑 **La idea unificadora de toda la unidad:**
> Un motor de CD es fácil de controlar pero tiene escobillas. Un motor de CA es robusto
> pero difícil de controlar. **Los motores de esta unidad son motores de CA (sin escobillas)
> a los que la ELECTRÓNICA les da la controlabilidad del motor de CD.**
> El conmutador de cobre y grafito se reemplazó por transistores y un microcontrolador.

---

## 6.2 Motor a pasos (PaP / stepper)

### 6.2.1 Qué lo hace especial

> **Un motor a pasos convierte pulsos eléctricos en incrementos angulares discretos y
> precisos, SIN necesidad de sensor de posición.**

Si le mandas 200 pulsos y el motor es de 1.8°, ha girado exactamente una vuelta. **Control
de posición en lazo abierto.** Esa es toda su razón de ser, y por eso está en impresoras 3D,
CNC hobby, escáneres y máquinas de laboratorio.

### 6.2.2 Los tres tipos

| Tipo | Rotor | Ángulo de paso típico | Par | Par de detención (sin corriente) |
|---|---|---|---|---|
| **Imán permanente (PM)** | imán magnetizado radialmente | 7.5° – 15° | bajo | **sí** |
| **Reluctancia variable (VR)** | hierro dentado **sin imán** (§1.8.3) | 5° – 15° | bajo | **no** |
| **Híbrido (HB)** | imán axial + dos coronas dentadas desfasadas media ranura | **1.8°** (200 pasos/rev) o 0.9° | **alto** | **sí** |

**El híbrido domina el mercado.** Cuando alguien dice "un NEMA 17", se refiere a un híbrido
bipolar de 1.8°. *(NEMA 17 es el tamaño de la brida: 1.7 pulgadas. No dice nada del par.)*

**Ángulo de paso:**

```math
\theta_{paso}=\frac{360^\circ}{\text{pasos por revolución}}=\frac{360^\circ}{m\cdot N_r}
```

con $m$ = número de fases y $N_r$ = dientes del rotor. Para un híbrido típico: $m=4$
(2 fases × 2 polaridades), $N_r=50$ → $\theta=360/200=1.8^\circ$ ✔

### 6.2.3 Unipolar vs bipolar

| | **Unipolar** (5 o 6 hilos) | **Bipolar** (4 hilos) |
|---|---|---|
| Devanado | con derivación central; la corriente siempre va en un sentido por cada mitad | devanado completo; la corriente se **invierte** |
| Driver | simple: 4 transistores | requiere **dos puentes H** |
| Aprovechamiento del cobre | 50 % (media bobina activa) | **100 %** |
| Par | menor (~70 % del bipolar) | **mayor** |
| Uso hoy | poco | **el estándar** |

### 6.2.4 Secuencias de excitación

| Secuencia | Fases activas | Par | Resolución | Notas |
|---|---|---|---|---|
| **Onda** (*wave*, paso completo 1φ) | 1 a la vez | ~70 % | 1 paso | menor consumo |
| **Paso completo** (*full step*, 2φ) | 2 a la vez | **100 %** | 1 paso | el clásico |
| **Medio paso** (*half step*) | alterna 1 y 2 | variable (irregular) | **½ paso** | doble resolución, par desigual |
| **Micropasos** (*microstepping*) | corrientes **senoidales** en ambas fases | ~70 % del pico | 1/8, 1/16, 1/32… | 🏆 **suave y silencioso** |

**Micropasos, explicado bien:** en vez de conmutar las fases entre encendido y apagado, el
driver les inyecta corrientes que siguen un **seno y un coseno**. El vector de campo
resultante (§4.3, mismo principio) apunta a ángulos **intermedios** entre pasos.

> ⚠️ **Los micropasos mejoran la SUAVIDAD, no la PRECISIÓN.** Un motor de 1.8° con 1/16 de
> micropaso tiene 3200 posiciones por vuelta, pero su **exactitud** sigue siendo ±5 % del
> paso completo (error de fabricación de los dientes). No creas que 1/256 te da precisión de
> 0.007°: te da movimiento suave y silencioso, que ya es mucho.

### 6.2.5 Curvas de par y la falla clásica

```
  τ │
    │──╲  ← par de mantenimiento (holding torque), a velocidad 0
    │   ╲___  PULL-OUT (par máximo en marcha)
    │       ╲___
    │  ┌────────╲___          ← región de arranque/paro seguro
    │  │ PULL-IN     ╲___
    │  └──────────────────╲___
    └──────────────────────────► velocidad [pasos/s]
```

- **Par de mantenimiento (*holding*)**: el que resiste con el motor parado y energizado. Es
  el número que trae la hoja de datos (ej. 0.4 N·m para un NEMA 17).
- **Par de detención (*detent*)**: el residual **sin corriente**, por los imanes. ~5–10 % del
  holding.
- **Curva pull-in**: hasta esta velocidad el motor puede **arrancar o parar en seco** sin
  perder pasos.
- **Curva pull-out**: el par máximo que soporta **ya en movimiento**. Fuera de ella,
  **pierde el sincronismo**.

> 🔴 **El pecado capital del motor a pasos: PERDER PASOS.** Como opera en **lazo abierto**,
> el controlador **no se entera**. La pieza sale mal y no hay alarma. Causas: exceso de par
> de carga, aceleración demasiado brusca (fuera del pull-in), velocidad alta con voltaje
> bajo, o **resonancia** (típicamente entre 100 y 300 pasos/s).
> **Soluciones:** rampas de aceleración/desaceleración (perfil trapezoidal o en S),
> micropasos para pasar la resonancia, amortiguadores, o **closed-loop** (steppers con
> encoder, tipo servo híbrido).

### 6.2.6 El driver: control de corriente por chopper 🔧

Un motor a pasos es una carga **inductiva**: al subir la velocidad, la corriente no alcanza
a establecerse ($\tau_e=L/R$, §3.11) y **el par se desploma**.

**La solución universal:** alimentar el motor con un voltaje **mucho mayor** que el nominal
(por ejemplo 24 V a un motor de 2.8 V) y usar un **chopper** que corta el PWM en cuanto la
corriente llega al valor programado. El voltaje alto acelera $di/dt$; el chopper impide que
se pase.

| Driver | Notas |
|---|---|
| **A4988** | 1/16 micropasos, hasta 2 A, económico, ruidoso |
| **DRV8825** | 1/32, hasta 2.2 A, algo mejor |
| **TMC2208/2209** | *StealthChop* (silencioso), *StallGuard* (detección de bloqueo sin sensor), UART |

**Ajuste de corriente (Vref):** todo driver tiene un potenciómetro que fija la corriente de
pico. Ponerlo bajo = pierde pasos. Ponerlo alto = el motor se sobrecalienta. Se calcula con
la fórmula del fabricante, típicamente $I_{max}=\dfrac{V_{ref}}{8\,R_{sense}}$.

---

## 6.3 Servomotores

**"Servo" no es un tipo de motor: es un tipo de CONTROL.** Un servomotor es cualquier motor
con **realimentación de posición/velocidad en lazo cerrado**.

### 6.3.1 Servo de radiocontrol (el de los kits) 🔧

**Composición:** motor de CD pequeño + caja reductora + potenciómetro + circuito de control,
todo dentro de una cajita.

**Control por ancho de pulso** (no es PWM de potencia; es **PPM**, modulación de posición):

| Ancho del pulso | Posición |
|---|---|
| 1.0 ms | −90° (extremo) |
| **1.5 ms** | **0° (centro)** |
| 2.0 ms | +90° (extremo) |

Periodo típico: **20 ms (50 Hz)**.

El circuito interno compara el ancho de pulso comandado contra el voltaje del potenciómetro
(la posición real) y mueve el motor hasta que coinciden. **Es un lazo P (proporcional)
analógico.** Si le quitas el potenciómetro y lo dejas fijo en el centro, se convierte en un
motorreductor de rotación continua (*servo de rotación continua*).

### 6.3.2 Servo industrial

**Composición:** PMSM (§6.4) de alta calidad + **encoder** de alta resolución (17–23 bits) +
freno opcional + **servodriver** con FOC.

**Arquitectura de control en cascada** (tres lazos anidados):

```
   Posición ──►[PID pos]──► Velocidad ──►[PI vel]──► Corriente ──►[PI corr]──► PWM ──► Motor
   comandada        ▲                        ▲                       ▲
                    │                        │                       │
                 encoder ◄──────────── encoder/derivada ◄──── sensor de corriente
```

- **Lazo de corriente** (= lazo de par, porque $\tau=K_ti$): el más rápido, ~10 kHz.
- **Lazo de velocidad:** ~1 kHz.
- **Lazo de posición:** ~250 Hz.

Cada lazo es **10 veces más lento** que el interior. Esa separación viene directamente de la
separación de constantes de tiempo eléctrica y mecánica que dedujimos en §3.11.

### 6.3.3 Servo vs motor a pasos — la decisión práctica

| Criterio | **Motor a pasos** | **Servomotor** |
|---|---|---|
| Lazo | **abierto** (sin encoder) | **cerrado** |
| Costo | **bajo** | alto (3–10×) |
| Par a baja velocidad | **excelente** | bueno |
| Par a alta velocidad | **se desploma** | **se mantiene** |
| Velocidad máxima | ~1000–3000 rpm | 3000–6000 rpm |
| Pérdida de posición | **posible y silenciosa** | **imposible** (se detecta y corrige) |
| Consumo en reposo | **corriente plena** (se calienta parado) | **casi cero** |
| Ruido / vibración | notable | bajo |
| Cuándo elegirlo | impresora 3D, CNC hobby, ejes ligeros y repetitivos | robots, máquinas de producción, ejes con carga variable, alta dinámica |

---

## 6.4 BLDC y PMSM: los motores de la década

🔧 Están en drones, autos eléctricos, patines, bicicletas eléctricas, ventiladores de PC,
discos duros, herramientas inalámbricas, robots colaborativos y bombas modernas.

### 6.4.1 Qué son

**Un BLDC/PMSM es un motor SÍNCRONO de imanes permanentes (§4)** con el rotor de imanes y
el estator trifásico. La diferencia con el motor síncrono de §4 es que **no se conecta a
una red de 60 Hz**: lo alimenta un **inversor** que genera la frecuencia exacta que
corresponde a la velocidad del rotor, leyendo su posición.

> 🔑 **La inversión conceptual respecto al motor de CD:**
> En un motor de CD con escobillas, el **rotor** lleva la armadura y el **estator** los
> imanes, y el conmutador de grafito invierte la corriente.
> En un BLDC, **es al revés**: los imanes están en el rotor y la armadura en el estator, y
> la conmutación la hacen **transistores**.
> **BLDC = motor de CD volteado de adentro hacia afuera, con conmutador electrónico.**
> Por eso conserva la curva par-velocidad **lineal** del motor de CD (§3.12, P3.8).

### 6.4.2 BLDC vs PMSM: la diferencia real

| | **BLDC** | **PMSM** |
|---|---|---|
| Forma de la fem inducida | **trapezoidal** | **senoidal** |
| Devanado | concentrado | distribuido |
| Conmutación | **6 pasos** (120°), dos fases energizadas a la vez | **senoidal / FOC**, las tres fases siempre |
| Rizo de par | **notable** (~15 %) | **mínimo** (<2 %) |
| Complejidad de control | baja (sensores Hall bastan) | alta (requiere posición precisa y FOC) |
| Uso típico | drones, ventiladores, patines | servos industriales, autos eléctricos, robots |

*(En la práctica industrial mucha gente usa los términos como sinónimos y llama "BLDC" a
todo. Técnicamente la diferencia es la forma de onda.)*

### 6.4.3 Conmutación de 6 pasos con sensores Hall

Tres sensores de efecto Hall a 120° detectan la posición del rotor en **6 sectores** de 60°.
Para cada sector, el inversor energiza un par de fases distinto:

| Sector | Hall (H1H2H3) | Fase + | Fase − | Fase flotante |
|---|---|---|---|---|
| 1 | 101 | A | B | C |
| 2 | 100 | A | C | B |
| 3 | 110 | B | C | A |
| 4 | 010 | B | A | C |
| 5 | 011 | C | A | B |
| 6 | 001 | C | B | A |

**La idea:** siempre se energizan las dos fases que producen el campo **más perpendicular**
al del rotor, porque el par es máximo a 90° (§1.8, §4.8). Es exactamente lo que hacía el
conmutador mecánico del motor de CD, pero con lógica digital.

**Sin sensores (*sensorless*):** se detecta el **cruce por cero de la fem inducida** en la
fase flotante. Barato y confiable en marcha, pero **no funciona a velocidad cero** (sin
movimiento no hay fem). Por eso los drones arrancan con una secuencia forzada de *open
loop* y luego enganchan. Y por eso un ESC "cogea" al arrancar con hélice pesada. 🔧

### 6.4.4 La constante $K_V$ y los cálculos que harás en la práctica

Los motores BLDC de hobby se especifican con $K_V$ en **rpm por volt** (¡sin carga!):

```math
n_{vacío}\ [\text{rpm}]\approx K_V\times V
```

Y su relación con la constante de par (SI):

```math
\boxed{K_t\ [\text{N}\cdot\text{m/A}]=\frac{60}{2\pi\,K_V}=\frac{9.549}{K_V}}
```

**Ejemplo 6.1** — Motor de dron **900 KV** con batería **3S LiPo (11.1 V)**:

```math
n_{vacío}=900\times11.1=\mathbf{9990\ \text{rpm}}
```

```math
K_t=\frac{9.549}{900}=\mathbf{0.01061\ \text{N}\cdot\text{m/A}}
```

Si consume 20 A en vuelo: $\tau\approx0.01061(20)=0.212$ N·m.

> 🔑 **La regla de oro del $K_V$ (dilo así en una entrevista de trabajo):**
> **$K_V$ alto = muchas rpm, poco par** (hélice pequeña, alta velocidad).
> **$K_V$ bajo = pocas rpm, mucho par** (hélice grande, dron de carga).
> Es la misma disyuntiva $P=\tau\omega$ de §0.5.3: para una potencia dada, uno u otro.

### 6.4.5 Inrunner vs outrunner

| | **Inrunner** (rotor interno) | **Outrunner** (carcasa giratoria) |
|---|---|---|
| $K_V$ | alto | bajo |
| Par | menor | **mayor** (mayor radio → mayor brazo de palanca, §0.5.2) |
| Inercia | **baja** (buena dinámica) | alta |
| Uso | herramientas, autos RC, servos | **drones**, bicicletas eléctricas, ventiladores |

### 6.4.6 Debilitamiento de campo en PMSM

Los imanes no se pueden apagar, así que la fem crece con la velocidad hasta igualar el
voltaje del bus: ahí el motor no puede ir más rápido.

**Solución electrónica:** inyectar una corriente $i_d$ **negativa** que se opone al flujo de
los imanes. Es el equivalente exacto del **reóstato de campo del motor de CD** (§3.9.2) y
del **debilitamiento de campo del VFD** (§5.10), pero hecho con software.

🔧 **Es lo que permite que un auto eléctrico llegue a 200 km/h con un motor optimizado para
par a baja velocidad.** Misma idea, tercera vez que aparece en el curso.

---

## 6.5 Motor de reluctancia conmutada (SRM)

**Construcción:** doblemente saliente. Polos salientes en el estator (con bobinas) **y** en
el rotor (hierro **puro**, sin imanes, sin bobinas, sin barras).

**Principio:** puro **par de reluctancia** (§1.8.3): el rotor gira para alinearse con la
fase energizada, minimizando la reluctancia. Se apaga esa fase justo antes de alinearse y se
enciende la siguiente.

```math
\tau=\tfrac12i^2\frac{dL}{d\theta}
```

| ✔ Ventajas | ✘ Desventajas |
|---|---|
| El rotor más barato y robusto posible (una pieza de hierro) | **Rizo de par grande** y ruido acústico |
| Tolera altísima temperatura y velocidad | **Obligatoriamente** requiere electrónica y sensor de posición |
| Sin imanes → **sin tierras raras** (independencia geopolítica del NdFeB) | Control no trivial |
| Tolerante a fallas (fases independientes) | Necesita entrehierro muy pequeño |

🔧 **Dónde está creciendo:** vehículos eléctricos (por el tema de las tierras raras),
electrodomésticos de alta gama (aspiradoras Dyson), bombas y compresores industriales.

> 💡 El **motor a pasos de reluctancia variable** (§6.2.2) es un SRM operado en lazo abierto.
> Misma máquina, distinto control.

---

## 6.6 Motor universal y otros

### Motor universal

Es un **motor serie de CD** (§3.8.2) construido con **estator laminado**, lo que le permite
funcionar **con CA o con CD**.

📐 **Por qué funciona en CA:** en un motor serie, $\tau=K\phi I_A$ con $\phi\propto I_A$, así
que $\tau\propto I_A^2$. **Al invertirse la corriente de la CA, se invierten simultáneamente
el campo y la corriente del inducido, y el par mantiene su signo.** ($(-I)^2=I^2$.)

| ✔ | ✘ |
|---|---|
| Par de arranque enorme | escobillas → mantenimiento, chispa, EMI |
| **Velocidades altísimas** (10 000–30 000 rpm) | ruidoso |
| Alta potencia por kilogramo | vida corta (200–1000 h) |
| Velocidad regulable con TRIAC | 🔴 **embala en vacío** (es un motor serie) |

🔧 **Dónde está:** taladro, esmeriladora, licuadora, aspiradora, batidora, sierra circular
de mano. Todo lo portátil que hace mucho ruido y gira muy rápido.

### Otros que vale la pena conocer

- **Motor de histéresis:** rotor de acero duro (§1.5.1); arranca solo y llega a velocidad
  síncrona sin escalones. Silencioso y de par uniforme. Se usaba en tocadiscos y relojes.
- **Servomotor de CA de dos fases:** un motor de inducción bifásico chiquito usado en
  servomecanismos analógicos antiguos. Aparece en libros de Control.
- **Actuador lineal / solenoide:** §1.8.2 aplicado directamente. Fuerza $F=B^2A/2\mu_0$.
- **Motor piezoeléctrico / ultrasónico:** no es electromagnético; usa vibración mecánica.
  Sin campo magnético, sin ruido eléctrico. En autoenfoque de cámaras y equipo de resonancia
  magnética.
- **Motor de CD *coreless*:** el devanado es una canasta autoportante sin núcleo de hierro
  → **inercia bajísima** y cero *cogging*. Micro-robótica y prótesis.

---

## 6.7 Selección y dimensionamiento de un accionamiento

🔧 Esta sección conecta directo con **Mecanismos** y es lo que realmente se hace en la
industria. Es también un excelente tema para tu **Taller de Investigación II**.

### Paso 1 — Caracterizar la carga

```math
\tau_{requerido}=\underbrace{J_{total}\,\alpha}_{\text{acelerar}}+\underbrace{\tau_{\text{fricción}}}_{\text{vencer roce}}+\underbrace{\tau_{proceso}}_{\text{el trabajo útil}}+\underbrace{\tau_{gravedad}}_{\text{si sube peso}}
```

Y recuerda §0.5.5: ¿la carga es de par constante, cuadrático o de potencia constante?

### Paso 2 — Inercia reflejada (el concepto clave) 📐

A través de una reducción de relación $i=\dfrac{n_{motor}}{n_{carga}}$:

```math
\boxed{J_{reflejada}=\frac{J_{carga}}{i^2}}\qquad\qquad \boxed{\tau_{reflejado}=\frac{\tau_{carga}}{i\,\eta_{caja}}}
```

**El $i^2$ es lo importante:** una reducción 10:1 hace que la carga "se sienta"
**100 veces más ligera** en inercia. Es exactamente la misma matemática que $Z'=a^2Z$ del
transformador (§2.6) — un reductor mecánico **es** un transformador de par y velocidad.
*(Y sale de la conservación de energía: $\tfrac12J_L\omega_L^2=\tfrac12J_{ref}\omega_m^2$ con
$\omega_m=i\,\omega_L$.)*

### Paso 3 — Acoplamiento de inercias (*inertia matching*)

```math
\text{Relación de inercias}=\frac{J_{reflejada}}{J_{motor}}
```

| Relación | Consecuencia |
|---|---|
| $\approx1$ | máxima transferencia de potencia; óptimo teórico |
| **1 – 5** | ✅ **rango recomendado para servos de alta dinámica** |
| 5 – 10 | aceptable con buena sintonización |
| > 10 | ⚠️ difícil de sintonizar; oscilaciones, resonancia mecánica |

### Paso 4 — Par RMS del ciclo de trabajo

Un motor puede dar mucho par **un instante** (limitado por saturación magnética, §1.4) pero
su límite continuo es **térmico** ($I^2R$). Por eso se calcula el **par eficaz** del ciclo:

```math
\boxed{\tau_{RMS}=\sqrt{\frac{\sum \tau_k^2\,t_k}{\sum t_k}}}
```

**Criterios de selección:**
- $\tau_{RMS}\le\tau_{nominal\ continuo}$ del motor
- $\tau_{pico}\le\tau_{pico}$ del motor (típicamente 3× el nominal, durante segundos)

### Ejemplo 6.2 — Dimensionar el motor de una articulación de robot

**Datos:** carga con $J_L=0.05$ kg·m², debe pasar de 0 a 60 rpm en 0.2 s, con 2.0 N·m de par
de fricción constante.

**Opción A — Accionamiento directo (sin reductor):**

```math
\alpha=\frac{60\cdot\frac{2\pi}{60}}{0.2}=\frac{6.283}{0.2}=31.42\ \text{rad/s}^2
```

```math
\tau=J_L\alpha+\tau_f=0.05(31.42)+2.0=\mathbf{3.57\ \text{N}\cdot\text{m}\ a\ 60\ \text{rpm}}
```

Un servomotor de 3.6 N·m a 60 rpm es **grande, pesado y caro** (los servos rinden a miles de
rpm, no a 60).

**Opción B — Con reductor $i=10$** (supongamos $\eta_{caja}=1$ y $J_{motor}=5\times10^{-4}$ kg·m²):

```math
J_{reflejada}=\frac{0.05}{10^2}=5\times10^{-4}\ \text{kg}\cdot\text{m}^2\quad(\text{relación de inercias}=1.0\ \text{✅ perfecta})
```

```math
\alpha_{motor}=10(31.42)=314.2\ \text{rad/s}^2
```

```math
\tau_{motor}=(J_m+J_{ref})\alpha_m+\frac{\tau_f}{i}=(1\times10^{-3})(314.2)+0.20=\mathbf{0.514\ \text{N}\cdot\text{m}\ a\ 600\ \text{rpm}}
```

**Conclusión: 7 veces menos par, a una velocidad donde el servo trabaja bien.** Un motor
NEMA 23 de 0.6 N·m basta.

> 🔑 **La lección de ingeniería:** el reductor **no es un accesorio**, es parte del diseño
> del accionamiento. Elegir bien $i$ es tan importante como elegir el motor. Es
> literalmente la adaptación de impedancias mecánica (§2.6).

### Ejemplo 6.3 — Par RMS de un ciclo

| Fase | Par | Duración |
|---|---|---|
| Aceleración | 3.0 N·m | 0.2 s |
| Velocidad constante | 1.0 N·m | 0.5 s |
| Frenado | −2.5 N·m | 0.2 s |
| Reposo | 0 | 0.3 s |

```math
\tau_{RMS}=\sqrt{\frac{(3.0)^2(0.2)+(1.0)^2(0.5)+(2.5)^2(0.2)+0}{1.2}}=\sqrt{\frac{3.55}{1.2}}=\mathbf{1.72\ \text{N}\cdot\text{m}}
```

**Se selecciona un motor con par continuo ≥ 1.72 N·m y par pico ≥ 3.0 N·m.**

> 💡 El **frenado cuenta con signo positivo** en el RMS: aunque el par sea negativo, la
> corriente sigue calentando ($I^2R$ no distingue el sentido). Y esa energía hay que
> disiparla en algún lado — resistencia de frenado o devolverla al bus (frenado
> regenerativo, §3.9.3).

### Tabla de decisión rápida 🔧

| Necesito… | Elige |
|---|---|
| Posicionamiento barato y repetitivo, carga ligera y predecible | **Motor a pasos** |
| Posicionamiento con carga variable, alta dinámica, sin fallar nunca | **Servo (PMSM + encoder)** |
| Máxima potencia por gramo, alta velocidad | **BLDC outrunner + ESC** |
| Mover una banda/bomba/ventilador industrial, potencia media-alta, bajo costo | **Inducción jaula + VFD** |
| Velocidad rigurosamente constante y/o corregir el fp de la planta | **Motor síncrono** |
| Par brutal desde cero, con carga siempre presente (tracción) | **Serie de CD** o **inducción con FOC** |
| Herramienta portátil, muchas rpm, poco peso, sin electrónica | **Motor universal** |
| Control simple con presupuesto mínimo, potencia pequeña | **PMDC + puente H + PWM** |

---

## 6.8 Problemas propuestos

**P6.1** Un motor a pasos híbrido de 1.8° se opera con micropasos de 1/16. (a) ¿Cuántos
micropasos por vuelta? (b) Si el driver recibe 8000 pulsos/s, ¿a qué velocidad gira en rpm?
(c) ¿Cuántos micropasos para girar exactamente 37.5°?

**P6.2** Un motor a pasos de 200 pasos/rev mueve un husillo de bolas de **paso 8 mm/vuelta**
(*lead*), en una CNC. (a) ¿Cuál es la resolución lineal a paso completo? (b) ¿Y con 1/16?
(c) Si el eje debe moverse a 30 mm/s, ¿a cuántos pasos/s hay que pulsarlo (paso completo)?

**P6.3** 🔧 Un motor BLDC de **1400 KV** se alimenta con una batería 4S (14.8 V nominal).
(a) Velocidad en vacío. (b) $K_t$. (c) Si el ESC limita a 30 A, ¿cuál es el par máximo?
(d) ¿Cuál es la potencia mecánica aproximada a media velocidad de vacío con ese par?

**P6.4** Una banda transportadora requiere 12 N·m a 45 rpm. Se dispone de servomotores que
dan su par nominal a 3000 rpm. (a) ¿Qué relación de reducción necesitas? (b) ¿Qué par
nominal debe tener el motor si la caja tiene $\eta=0.90$?

**P6.5** Un eje tiene $J_{carga}=0.8$ kg·m². Se quiere una relación de inercias de 5:1 con un
servomotor cuyo $J_{motor}=1.2\times10^{-4}$ kg·m². ¿Qué relación de reducción necesitas?

**P6.6** Un accionamiento tiene el siguiente ciclo: 2.4 N·m durante 0.3 s, 0.8 N·m durante
1.0 s, −2.0 N·m durante 0.3 s, y 0 N·m durante 0.4 s. Halla $\tau_{RMS}$ y di qué motor
elegirías si dispones de: (A) continuo 1.0 / pico 3.0 N·m; (B) continuo 1.5 / pico 4.5 N·m.

**P6.7** 🔴 Explica por qué un motor a pasos **se calienta más estando parado que girando**,
mientras que un motor de inducción hace exactamente lo contrario.

**P6.8** 🔧 Un dron cuadricóptero pesa 1.2 kg. Cada motor debe generar 0.6 kgf de empuje al
50 % de acelerador para tener margen. Explica cualitativamente cómo elegirías $K_V$, número
de celdas de la batería y tamaño de hélice, usando lo que aprendiste en §6.4.

<details>
<summary><b>Respuestas</b></summary>

**P6.1** (a) $200\times16=\mathbf{3200}$ micropasos/vuelta.
(b) $\dfrac{8000}{3200}=2.5$ rev/s $\times60=\mathbf{150\ \text{rpm}}$.
(c) $\dfrac{37.5^\circ}{360^\circ}(3200)=\mathbf{333.33}$ micropasos → **no es entero**: el motor no
puede posicionarse exactamente en 37.5° con esa configuración. Iría a 333 micropasos
(37.4625°) con un error de 0.0375°. *(Lección práctica: elige resoluciones compatibles con
tus ángulos objetivo, o usa 1/32 donde $37.5/360\times6400=666.67$ — tampoco. La solución
real es usar un ángulo o una reducción que sí divida exacto.)*

**P6.2** (a) $\dfrac{8\ \text{mm}}{200\ \text{pasos}}=\mathbf{0.04\ \text{mm/paso}}$ (40 µm).
(b) $\dfrac{0.04}{16}=\mathbf{0.0025\ \text{mm}}$ (2.5 µm) — de suavidad, no de exactitud.
(c) $\dfrac{30\ \text{mm/s}}{8\ \text{mm/rev}}=3.75$ rev/s $\times200=\mathbf{750\ \text{pasos/s}}$.

**P6.3** (a) $1400\times14.8=\mathbf{20\,720\ \text{rpm}}$ en vacío.
(b) $K_t=\dfrac{9.549}{1400}=\mathbf{6.82\times10^{-3}\ \text{N}\cdot\text{m/A}}$.
(c) $\tau=6.82\times10^{-3}(30)=\mathbf{0.205\ \text{N}\cdot\text{m}}$.
(d) A media velocidad de vacío: $n=10\,360$ rpm → $\omega=1085$ rad/s →
$P=0.205(1085)=\mathbf{222\ W}$. *(Consistente con un consumo de $14.8\times30=444$ W
eléctricos: el punto de máxima potencia mecánica de un motor con curva lineal está a
~50 % de eficiencia, igual que en P3.8(d). En vuelo real se opera mucho más arriba en
velocidad para tener buena eficiencia.)*

**P6.4** (a) $i=\dfrac{3000}{45}=\mathbf{66.7}$ (se elegiría una caja comercial de 1:70 o
1:50 + ajuste).
(b) $\tau_{motor}=\dfrac{\tau_{carga}}{i\,\eta}=\dfrac{12}{66.7(0.90)}=\mathbf{0.200\ \text{N}\cdot\text{m}}$.
Un servo de 200 W y 0.64 N·m nominales sobra con margen amplio.

**P6.5** $J_{ref}=5\,J_{motor}=5(1.2\times10^{-4})=6\times10^{-4}$ kg·m².

```math
i=\sqrt{\frac{J_{carga}}{J_{ref}}}=\sqrt{\frac{0.8}{6\times10^{-4}}}=\sqrt{1333}=\mathbf{36.5}
```

Se elegiría una caja de **1:35 o 1:40** comercial.

**P6.6** $\sum t=2.0$ s.

```math
\tau_{RMS}=\sqrt{\frac{(2.4)^2(0.3)+(0.8)^2(1.0)+(2.0)^2(0.3)}{2.0}}=\sqrt{\frac{1.728+0.64+1.2}{2.0}}=\sqrt{1.784}=\mathbf{1.34\ \text{N}\cdot\text{m}}
```

Pico $=2.4$ N·m.
**Motor A** (continuo 1.0) **NO sirve**: $1.34>1.0$ → se sobrecalienta y falla por térmica.
**Motor B** (continuo 1.5, pico 4.5) **sí sirve**: $1.34<1.5$ ✔ y $2.4<4.5$ ✔ con margen.

**P6.7** **Motor a pasos:** para **mantener** una posición necesita corriente plena en sus
devanados (es lo que genera el par de mantenimiento). Parado: $P=I_{nom}^2R$ de pérdida y
**cero potencia mecánica de salida** → toda la energía se vuelve calor, y encima **el
ventilador de la máquina no ayuda porque el motor no gira**. Girando rápido, la fem inducida
reduce la corriente real y disipa menos.
**Motor de inducción:** parado sin energizar no consume nada; energizado y parado ($s=1$)
toma 6–8 veces su corriente nominal — se quema en segundos. Pero en **operación normal** su
corriente es la nominal, su ventilador propio gira y se enfría bien. El problema del motor
de inducción es el **rotor bloqueado**, no el reposo.
*Consecuencia de diseño: a un stepper que no necesita sostener carga conviene bajarle la
corriente en reposo (los drivers tienen "current reduction"). A un motor de inducción que
opera mucho a baja velocidad con VFD hay que ponerle **ventilación forzada**.* 🔧

**P6.8** Razonamiento (no hay una única respuesta correcta, pero sí un método):
1. **Empuje necesario:** 1.2 kg de peso / 4 motores = 0.3 kgf por motor solo para
   sostenerse. Pedir 0.6 kgf al 50 % de acelerador da una **relación empuje/peso de 2:1** en
   total, que es lo mínimo aceptable para maniobrar. ✔
2. **Hélice:** el empuje viene sobre todo del **diámetro** de la hélice (área barrida). Una
   hélice grande mueve más aire a menos rpm → **más eficiente**, más autonomía. Una hélice
   pequeña necesita muchas rpm.
3. **$K_V$ y celdas:** una vez elegida la hélice, ella fija las **rpm necesarias**. Y como
   $n\approx K_V\times V$, eliges la combinación $K_V\times V$ que dé esas rpm.
   - Hélice grande (10–12") → pocas rpm → **$K_V$ bajo** (700–900) y/o **más celdas** (4S–6S).
   - Hélice pequeña (5") de dron de carreras → muchas rpm → **$K_V$ alto** (1800–2600) con 4S.
4. **La restricción física:** más voltaje con el mismo $K_V$ = más rpm = **más corriente y
   más calor**. El ESC y los cables deben soportar la corriente pico. Y como $P=\tau\omega$
   (§0.5.3), **no puedes tener alto par y alta velocidad con el mismo motor**: eso lo decide
   el $K_V$ y no se negocia.
5. **Regla práctica de la industria:** motor **outrunner** de $K_V$ bajo + hélice grande +
   batería de más celdas = **dron de carga con autonomía**. Motor de $K_V$ alto + hélice
   pequeña = **dron ágil de carreras**. Es la misma disyuntiva par-velocidad de §0.5.3, a
   nivel de producto.

</details>

---

**Anterior:** [← Unidad 5](05-maquinas-induccion.md) · **Siguiente:** [Formulario →](07-formulario.md)
