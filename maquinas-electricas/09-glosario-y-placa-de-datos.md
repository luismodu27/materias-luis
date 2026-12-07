# Glosario ES/EN y cómo leer una placa de datos

---

## Parte 1 — Cómo leer la placa de datos de un motor 🔧

La **placa de datos (*nameplate*)** es el documento de identidad legal del motor. Saber
leerla es una habilidad profesional concreta que se evalúa en examen y se usa todos los días.

### Placa de ejemplo (motor de inducción trifásico)

```
┌──────────────────────────────────────────────────────────┐
│  MOTOR DE INDUCCIÓN TRIFÁSICO           NEMA MG-1        │
│                                                          │
│  HP        25          FRAME       284T                  │
│  VOLTS     460/230     RPM         1760                  │
│  AMPS      30.8/61.6   HZ          60        PH   3      │
│  S.F.      1.15        DESIGN      B         CODE  G     │
│  INSUL     F           AMB         40 °C     DUTY  CONT  │
│  EFF       93.6 %      P.F.        0.85      IP    55    │
│  BEARINGS  6309 / 6207          WT   180 kg              │
└──────────────────────────────────────────────────────────┘
```

### Qué dice cada campo (y qué NO dice)

| Campo | Significado | Lo que la gente entiende mal |
|---|---|---|
| **HP / kW** | Potencia **de salida en el eje** a plena carga | 🔴 **NO** es la potencia que consume de la red. La consumida es $P_{sal}/\eta$ |
| **VOLTS 460/230** | Los dos voltajes de conexión posibles (devanados en serie / en paralelo) | Es el voltaje **de línea**, eficaz |
| **AMPS (FLA)** | *Full Load Amps*: corriente de **línea** a plena carga y voltaje nominal | 🔴 No es el máximo absoluto; con S.F. 1.15 puede subir. Y en el arranque es 5–8× esto |
| **RPM 1760** | Velocidad **a plena carga**, no la síncrona | Con 60 Hz, $n_s=1800$ → **4 polos**, $s=2.2$ % |
| **HZ / PH** | Frecuencia y número de fases | |
| **S.F. (factor de servicio)** | Sobrecarga continua permitida: 1.15 = 15 % | 🔴 **No es margen de diseño**: operar ahí acorta la vida del aislamiento |
| **DESIGN B** | Clase NEMA: forma de la curva par-velocidad (§5.8) | Define par de arranque y corriente |
| **CODE G** | kVA de rotor bloqueado por HP (5.6–6.3) | **Sirve para calcular la corriente de arranque** |
| **INSUL F** | Clase de aislamiento térmico | Ver tabla abajo |
| **AMB 40 °C** | Temperatura ambiente máxima de diseño | Arriba de eso hay que **derratear** |
| **DUTY CONT** | Servicio continuo (S1) | Otros: S2 (corto tiempo), S3 (intermitente) |
| **EFF / P.F.** | Eficiencia y factor de potencia **a plena carga** | Ambos **caen mucho** en cargas parciales |
| **IP 55** | Protección: 5 = polvo, 5 = chorros de agua | Ver tabla abajo |
| **FRAME 284T** | Tamaño mecánico normalizado (bridas, altura de eje) | **No dice nada de la potencia** |

### Cálculos que puedes hacer solo con la placa

**1. Potencia de entrada y consumo real**

```math
P_{ent}=\frac{P_{sal}}{\eta}=\frac{25(746)}{0.936}=19\,925\ \text{W}\approx19.9\ \text{kW}
```

**2. Verificación de la corriente nominal**

```math
I=\frac{P_{ent}}{\sqrt3\,V_L\cos\varphi}=\frac{19\,925}{\sqrt3(460)(0.85)}=29.4\ \text{A}
```

✔ Coincide razonablemente con los 30.8 A de placa (la diferencia es el redondeo del
fabricante y su margen).

**3. Par nominal**

```math
\tau=\frac{25(746)}{1760\cdot\frac{2\pi}{60}}=\frac{18\,650}{184.3}=\mathbf{101.2\ \text{N}\cdot\text{m}}
```

**4. Corriente de arranque (con el código)**

```math
S_{RB}=25\ \text{HP}\times6.0\ \frac{\text{kVA}}{\text{HP}}=150\ \text{kVA}\ \Rightarrow\ I_{arr}=\frac{150\,000}{\sqrt3(460)}=\mathbf{188\ A}=6.1\times I_{nom}
```

**5. Número de polos y deslizamiento**

```math
n_s=1800\ \text{(el múltiplo de }120f/P\text{ más cercano por arriba)}\ \Rightarrow\ P=4,\ s=\frac{1800-1760}{1800}=2.2\ \%
```

**6. Reactivos que consume (para dimensionar capacitores)**

```math
Q=P_{ent}\tan(\arccos 0.85)=19\,925(0.620)=12.35\ \text{kvar}
```

### Clases de aislamiento (norma NEMA/IEC)

| Clase | Temperatura total máxima | Elevación permitida (a 40 °C amb., S.F. 1.0) |
|---|---|---|
| A | 105 °C | 60 °C |
| B | 130 °C | 80 °C |
| **F** | **155 °C** | **105 °C** ← el más común hoy |
| H | 180 °C | 125 °C |

> 🔑 **La regla de los 10 °C (regla de Montsinger):** por **cada 10 °C** que se exceda la
> temperatura de diseño, **la vida del aislamiento se reduce a la MITAD**. Un motor clase F
> operando 10 °C por encima pasa de 20 años de vida a 10. Por eso la temperatura es *el*
> parámetro de diseño térmico y por eso importan tanto la ventilación y el derrateo por
> altitud.

### Grado de protección IP (IEC 60529)

**IP + primer dígito (sólidos) + segundo dígito (líquidos)**

| 1.er dígito | Protege contra | 2.º dígito | Protege contra |
|---|---|---|---|
| 4 | objetos > 1 mm | 4 | salpicaduras |
| 5 | polvo (limitado) | 5 | chorros de agua |
| **6** | **polvo (total)** | **6** | chorros potentes |
| | | 7 | inmersión temporal |

Típicos: **IP55** industrial general · **IP54** interior · **IP65/66** intemperie o lavado.

### Cómo conectar 460/230 V

Un motor de doble voltaje tiene los devanados de cada fase divididos en dos mitades:

- **460 V (alto):** las dos mitades **en serie** → cada una recibe 230 V.
- **230 V (bajo):** las dos mitades **en paralelo** → cada una recibe 230 V.

**En ambos casos cada bobina ve el mismo voltaje** — por eso funciona. Y por eso la
**corriente de línea se duplica** en la conexión de 230 V (mismo kVA, la mitad del voltaje).

> 🔴 **Conectar en 230 V un motor alimentado con 460 V destruye el motor en segundos**
> (doble voltaje por bobina → saturación brutal y corriente descontrolada). Es un error de
> instalación clásico. Verifica **siempre** el diagrama de la tapa de la caja de conexiones.

---

## Parte 2 — Glosario español ↔ inglés

> Los libros de referencia (Chapman, Fitzgerald, Sen, Wildi) y las hojas de datos están en
> inglés. Este glosario te ahorra horas.

### Generales

| Español | English | Notas |
|---|---|---|
| Máquina eléctrica | Electrical machine | |
| Devanado, bobinado | Winding | |
| Núcleo | Core | |
| Laminación / chapa | Lamination | |
| Entrehierro | **Air gap** | |
| Estator | Stator | parte fija |
| Rotor | Rotor | parte giratoria |
| Inducido, armadura | **Armature** | donde se induce la fem principal |
| Campo (devanado de) | Field (winding) | donde se crea el flujo |
| Escobilla | **Brush** | |
| Conmutador, colector | **Commutator** | |
| Delga | Commutator segment / bar | |
| Anillo rozante | **Slip ring** | |
| Ranura | Slot | |
| Yugo, carcasa | Yoke / frame | |
| Polo saliente | Salient pole | |
| Rotor cilíndrico, liso | Cylindrical / round rotor | |
| Jaula de ardilla | **Squirrel cage** | |
| Rotor devanado | **Wound rotor** | |
| Rodamiento, balero | Bearing | |

### Magnetismo

| Español | English |
|---|---|
| Densidad de flujo magnético | Magnetic flux density |
| Intensidad de campo magnético | Magnetic field intensity |
| Flujo magnético | Magnetic flux |
| Fuerza magnetomotriz (fmm) | **Magnetomotive force (mmf)** |
| Reluctancia | **Reluctance** |
| Permeancia | Permeance |
| Permeabilidad | Permeability |
| Saturación | Saturation |
| Codo de la curva | **Knee** |
| Histéresis | Hysteresis |
| Remanencia, magnetismo residual | **Remanence / residual magnetism** |
| Fuerza coercitiva | Coercive force |
| Corrientes de Foucault / parásitas | **Eddy currents** |
| Dispersión de bordes | **Fringing** |
| Flujo disperso, de fuga | **Leakage flux** |
| Enlaces de flujo | Flux linkage |

### Eléctricas

| Español | English |
|---|---|
| Fuerza electromotriz (fem) | Electromotive force (emf) |
| Fuerza contraelectromotriz (fcem) | **Back-emf / counter-emf** |
| Valor eficaz | **RMS value** |
| Factor de potencia | **Power factor** |
| Atrasado / adelantado | **Lagging / leading** |
| Potencia activa / reactiva / aparente | Real (active) / reactive / apparent power |
| Reactancia de dispersión | **Leakage reactance** |
| Reactancia magnetizante | Magnetizing reactance |
| Reactancia síncrona | **Synchronous reactance** |
| Corriente de excitación | Exciting current |
| Prueba de vacío / circuito abierto | **No-load / open-circuit test** |
| Prueba de cortocircuito | **Short-circuit test** |
| Prueba de rotor bloqueado | **Locked-rotor / blocked-rotor test** |
| Regulación de voltaje | **Voltage regulation** |
| Por unidad | **Per unit (p.u.)** |
| Corriente de entrada / de irrupción | **Inrush current** |
| Bus / barra infinita | **Infinite bus** |

### Mecánicas y de operación

| Español | English |
|---|---|
| Par, momento de torsión | **Torque** |
| Par de arranque | **Starting / locked-rotor torque** |
| Par máximo, de desenganche | **Breakdown / pull-out torque** |
| Par de mantenimiento (PaP) | **Holding torque** |
| Par de detención (PaP) | **Detent torque** |
| Deslizamiento | **Slip** |
| Velocidad síncrona | Synchronous speed |
| Velocidad base | Base speed |
| Embalamiento | **Runaway / overspeed** |
| Pérdida de sincronismo | **Pole slipping / loss of synchronism** |
| Debilitamiento de campo | **Field weakening** |
| Frenado dinámico / regenerativo / por contracorriente | Dynamic / regenerative / **plugging** braking |
| Arranque directo | **DOL — Direct On Line** |
| Arranque estrella-triángulo | **Star-delta / wye-delta starting** |
| Arrancador suave | **Soft starter** |
| Variador de frecuencia | **VFD — Variable Frequency Drive** (o *inverter*) |
| Reacción de inducido | **Armature reaction** |
| Devanado de compensación | Compensating winding |
| Interpolo, polo de conmutación | **Interpole / commutating pole** |
| Devanado amortiguador | **Damper / amortisseur winding** |
| Factor de servicio | **Service factor** |
| Placa de datos | **Nameplate** |
| Derrateo | **Derating** |
| Excitación separada / en derivación / serie / compuesta | Separately excited / **shunt** / **series** / **compound** |
| Acumulativo / diferencial | Cumulative / differential |
| Devanado imbricado / ondulado | **Lap / wave winding** |
| Ciclo de trabajo | Duty cycle |
| Inercia reflejada | **Reflected inertia** |
| Relación de transmisión | **Gear ratio** |

### Motores especiales

| Español | English |
|---|---|
| Motor a pasos | **Stepper motor** |
| Paso completo / medio paso / micropaso | Full step / half step / **microstepping** |
| Motor sin escobillas | **Brushless motor (BLDC)** |
| Motor síncrono de imanes permanentes | **PMSM** |
| Control vectorial / de campo orientado | **FOC — Field Oriented Control** |
| Motor de reluctancia conmutada | **SRM — Switched Reluctance Motor** |
| Motor universal | Universal motor |
| Fase partida | **Split-phase** |
| Capacitor de arranque / de marcha | **Start / run capacitor** |
| Capacitor permanente | **PSC — Permanent Split Capacitor** |
| Polo sombreado | **Shaded pole** |
| Interruptor centrífugo | **Centrifugal switch** |
| Encoder, codificador | Encoder |
| Puente H | **H-bridge** |
| Controlador de velocidad electrónico | **ESC — Electronic Speed Controller** |

---

## Parte 3 — Símbolos usados en toda la guía

| Símbolo | Magnitud | Unidad |
|---|---|---|
| $B$ | densidad de flujo magnético | T |
| $H$ | intensidad de campo magnético | A·v/m |
| $\Phi$ | flujo magnético | Wb |
| $\lambda$ | enlaces de flujo | Wb·v |
| $\mathcal F$ | fuerza magnetomotriz | A·v |
| $\mathcal R$ | reluctancia | A·v/Wb |
| $\mu,\mu_r,\mu_0$ | permeabilidad, relativa, del vacío | H/m |
| $E_A$ | fem generada en el inducido | V |
| $V_T$, $V_\phi$, $V_L$ | voltaje terminal, de fase, de línea | V |
| $I_A$, $I_F$, $I_L$ | corriente de inducido, de campo, de línea | A |
| $R_A$, $R_F$, $R_S$ | resistencia de inducido, campo shunt, campo serie | Ω |
| $X_s$, $X_M$, $X_1$, $X_2'$ | reactancia síncrona, magnetizante, de dispersión | Ω |
| $R_C$ | resistencia de pérdidas en el núcleo | Ω |
| $a$ | relación de transformación / trayectorias paralelas | — |
| $s$ | deslizamiento | — (o %) |
| $\delta$ | ángulo de par / potencia | ° |
| $\varphi$ | ángulo del factor de potencia | ° |
| $\tau$ | par | N·m |
| $\omega$, $\omega_s$ | velocidad angular, síncrona | rad/s |
| $n$, $n_s$ | velocidad, síncrona | rpm |
| $J$ | momento de inercia | kg·m² |
| $P$ | polos / potencia activa | — / W |
| $\eta$ | eficiencia | % |
| $k_w$ | factor de devanado | — |
| $K_t$, $K_e$, $K_V$ | constante de par, de fem, de velocidad | N·m/A, V·s/rad, rpm/V |

---

**Anterior:** [← Problemas resueltos](08-problemas-resueltos.md) · **Siguiente:** [Plan de estudio →](10-plan-de-estudio.md)
