# Unidad 7 · Turbomaquinaria — bombas y turbinas

[⬅ Índice](./README.md) · [⬅ U6 Flujo externo](./06-flujo-externo.md) · [Siguiente: U8 Medición e instrumentación ➡](./08-medicion-e-instrumentacion.md)

> **Objetivo:** seleccionar, dimensionar y analizar bombas y turbinas. Es la
> unidad donde todo lo anterior se junta en un problema de ingeniería real:
> "¿qué bomba compro y cuánto va a costar operarla?".

---

## Contenido

1. [Clasificación de máquinas de fluidos](#1-clasificación-de-máquinas-de-fluidos)
2. [Bombas de desplazamiento positivo](#2-bombas-de-desplazamiento-positivo)
3. [Bomba centrífuga: anatomía y funcionamiento](#3-bomba-centrífuga-anatomía-y-funcionamiento)
4. [Triángulos de velocidad y ecuación de Euler](#4-triángulos-de-velocidad-y-ecuación-de-euler)
5. [Curvas características](#5-curvas-características-de-una-bomba)
6. [Curva del sistema y punto de operación](#6-curva-del-sistema-y-punto-de-operación)
7. [Bombas en serie y en paralelo](#7-bombas-en-serie-y-en-paralelo)
8. [Cavitación y NPSH](#8-cavitación-y-npsh)
9. [Leyes de afinidad y velocidad específica](#9-leyes-de-afinidad-y-velocidad-específica)
10. [Selección de bombas](#10-cómo-seleccionar-una-bomba-procedimiento-completo)
11. [Turbinas hidráulicas](#11-turbinas-hidráulicas)
12. [Ventiladores y compresores](#12-ventiladores-y-compresores)
13. [Resumen y checklist](#13-resumen-de-la-unidad)

---

## 1. Clasificación de máquinas de fluidos

```
                    MÁQUINAS DE FLUIDOS
                            │
        ┌───────────────────┴───────────────────┐
        ▼                                       ▼
   GENERADORAS                             MOTORAS
   (le dan energía al fluido)         (le quitan energía al fluido)
        │                                       │
   ┌────┴────┐                          ┌───────┴───────┐
   ▼         ▼                          ▼               ▼
 BOMBAS   COMPRESORES                TURBINAS       MOTORES
 (líquidos) VENTILADORES            HIDRÁULICAS    HIDRÁULICOS
            SOPLADORES              (Pelton,       (de pistón,
            (gases)                  Francis,       de engranes)
                                     Kaplan)
```

### Bombas: las dos grandes familias

```
                          BOMBAS
                            │
        ┌───────────────────┴───────────────────┐
        ▼                                       ▼
  DESPLAZAMIENTO POSITIVO              DINÁMICAS (ROTODINÁMICAS)
  Atrapan un volumen y lo empujan      Aceleran el fluido y convierten
                                       energía cinética en presión
        │                                       │
   ┌────┴─────┬──────────┐              ┌───────┴──────┬─────────┐
   ▼          ▼          ▼              ▼              ▼         ▼
 Engranes  Pistones   Peristáltica   CENTRÍFUGA   FLUJO MIXTO  AXIAL
 Paletas   Tornillo   Diafragma      (radial)                 (propela)
 Lóbulos
```

### Comparación fundamental

| | Desplazamiento positivo | Dinámica (centrífuga) |
|---|---|---|
| Caudal vs presión | `Q` casi **constante** sin importar `P` | `Q` **baja** al subir `P` |
| Curva `H-Q` | Vertical | Descendente |
| Autocebado | **Sí** (genera vacío) | **No** (necesita cebarse) |
| Presión máxima | Muy alta (hasta 700 bar) | Moderada (hasta ~20 bar por etapa) |
| Caudal | Bajo a medio | Bajo a **muy alto** |
| Fluidos viscosos | **Excelente** | Malo |
| Pulsaciones | Sí (hay que amortiguar) | No, flujo suave |
| Si cierras la descarga | **¡REVIENTA!** Necesita válvula de alivio | Solo recircula y se calienta |
| Costo | Alto | Bajo |
| Uso típico | Hidráulica de potencia, dosificación, aceites | Agua, procesos, HVAC, riego |

> ⚠️ **REGLA DE SEGURIDAD:** una bomba de desplazamiento positivo **SIEMPRE**
> necesita una **válvula de alivio (relief valve)** en la descarga. Si se cierra
> la línea, la presión crece sin límite hasta romper algo. Una bomba centrífuga
> no: simplemente llega a su "carga de cierre" (*shut-off head*) y recircula.
>
> 🔗 Esto es central en *Sistemas hidráulicos y neumáticos* (6° sem).

---

## 2. Bombas de desplazamiento positivo

**Ecuación básica:**
```
Q_teórico = V_desplazamiento × N              [m³/s]
Q_real = Q_teórico × η_volumétrico

Par requerido:  T = ΔP × V_desp/(2π η_mecánico)
Potencia:       Ẇ = ΔP × Q/η_total
```

**`V_desplazamiento`** = volumen desplazado por revolución [m³/rev o cm³/rev].
Es el dato de placa de toda bomba hidráulica.

| Tipo | Presión máx | Caudal | Notas |
|---|---|---|---|
| **Engranes externos** | 250 bar | Bajo-medio | Barata, robusta, ruidosa. La más común en maquinaria móvil. |
| **Engranes internos / gerotor** | 300 bar | Bajo-medio | Más silenciosa |
| **Paletas** | 175 bar | Medio | Puede ser de desplazamiento variable |
| **Pistones axiales** | 400+ bar | Medio-alto | La mejor: alta eficiencia, desplazamiento variable, cara |
| **Pistones radiales** | 700 bar | Bajo | Presiones extremas |
| **Tornillo** | 200 bar | Medio | Muy silenciosa, flujo sin pulsaciones |
| **Peristáltica** | 15 bar | Muy bajo | El fluido no toca la bomba → estéril, dosificación |
| **Diafragma** | 100 bar | Bajo | Dosificación precisa, químicos |

> 🔗 **Mecatrónica:** la bomba de pistones axiales de **desplazamiento variable**
> es el corazón de los sistemas hidráulicos modernos: un servo cambia el ángulo
> del plato inclinado y con eso el caudal, sin estrangular = sin desperdiciar
> energía. Es "control de flujo por variación de la fuente" en vez de "por
> estrangulamiento".

---

## 3. Bomba centrífuga: anatomía y funcionamiento

```
                    VOLUTA (carcasa espiral)
                  ╭──────────────────────╮
                 ╱                        ╲___
                │      ╭──────╮               ╲──────► DESCARGA
   SUCCIÓN      │     ╱ IMPUL- ╲               │
   ═════════════►    │   SOR    │              │
   (ojo del      │    ╲ (rodete)╱              │
    impulsor)    │     ╰──────╯               ╱
                 ╲        ↻ ω               ╱
                  ╰──────────────────────╯
```

**Cómo funciona (paso por paso):**

1. El fluido entra **axialmente** por el "ojo" del impulsor.
2. Los álabes lo **aceleran** y lo lanzan hacia afuera por fuerza centrífuga →
   sale a alta velocidad por la periferia.
3. La **voluta** (carcasa de sección creciente) **desacelera** el fluido
   gradualmente → por Bernoulli, la energía cinética se convierte en **presión**.
4. Sale por la descarga a alta presión.

> ⭐ **La bomba no "empuja" el agua: la acelera y luego la frena.** Toda la
> presión viene de convertir energía cinética. Por eso la voluta (o el difusor)
> es tan importante como el impulsor.

**Partes clave:**

| Parte | Función |
|---|---|
| **Impulsor (rodete)** | Transfiere energía del eje al fluido |
| **Voluta / difusor** | Convierte velocidad en presión |
| **Ojo de succión** | Entrada axial |
| **Anillos de desgaste** | Minimizan la recirculación interna |
| **Sello mecánico / estopero** | Evita fugas por el eje |
| **Cojinetes** | Soportan las cargas radial y axial |

**Tipos de impulsor:**
- **Cerrado:** dos tapas. Máxima eficiencia. Para líquidos limpios.
- **Semiabierto:** una tapa. Para líquidos con algunos sólidos.
- **Abierto:** sin tapas. Para lodos y líquidos sucios. Menor eficiencia.
- **Vortex:** el impulsor está retirado del flujo. Para sólidos grandes
  (aguas negras).

---

## 4. Triángulos de velocidad y ecuación de Euler

### 4.1 Las tres velocidades

En cualquier punto del impulsor hay tres vectores:

```
   V = velocidad ABSOLUTA (vista desde fuera, desde el laboratorio)
   W = velocidad RELATIVA (vista desde el álabe que gira)
   U = velocidad TANGENCIAL del álabe = ω r

                    V = U + W        (suma vectorial)
```

> 🔗 **Dinámica (4° sem) y Mecanismos (este semestre):** es exactamente el
> movimiento relativo `v_A = v_B + v_A/B`. Mismo triángulo, otro contexto.

```
         Triángulo de velocidad a la SALIDA (punto 2)

                    ╱│
              V₂  ╱  │ V_m2 (componente MERIDIONAL o radial)
                ╱ α₂ │        → determina el CAUDAL
              ╱______│
         ←── V_t2 ───→        (componente TANGENCIAL)
                              → determina la CARGA
              ↑
              │  W₂ (relativa, tangente al álabe)
              │
         ←──── U₂ = ω r₂ ────→
```

### 4.2 Ecuación de Euler de las turbomáquinas

Del momento de la cantidad de movimiento (Unidad 3):

```
     ┌──────────────────────────────────────────────────────┐
     │   T_eje = ṁ (r₂ V_t2 − r₁ V_t1)                      │
     │                                                       │
     │   Ẇ = ω T = ṁ (U₂ V_t2 − U₁ V_t1)                    │
     │                                                       │
     │   H_teórica = (U₂ V_t2 − U₁ V_t1)/g          [m]      │
     └──────────────────────────────────────────────────────┘
```

**Diseño típico:** entrada sin prerrotación (`V_t1 = 0`, el fluido entra
radialmente). Entonces:

```
     H_teórica = U₂ V_t2 / g
```

### 4.3 Relación con el caudal

De la geometría del triángulo de salida:

```
V_t2 = U₂ − V_m2/tan β₂          β₂ = ángulo del álabe a la salida
V_m2 = Q/(π D₂ b₂)                b₂ = ancho del impulsor a la salida
```

Sustituyendo:

```
     ┌──────────────────────────────────────────────────────┐
     │   H_teórica = U₂²/g  −  U₂ Q/(g π D₂ b₂ tan β₂)      │
     │                ↑                    ↑                 │
     │           constante          proporcional a Q         │
     └──────────────────────────────────────────────────────┘
```

**¡Es una RECTA `H` vs `Q`!** Y su pendiente depende del ángulo del álabe:

| Álabe | `β₂` | Pendiente | Comportamiento |
|---|---|---|---|
| **Curvado hacia atrás** | `< 90°` | **Negativa** (H baja con Q) | ✅ **El más usado.** Estable, buena eficiencia, la potencia no se dispara |
| Radial | `= 90°` | Cero (H constante) | Robusto, para lodos |
| Curvado hacia adelante | `> 90°` | Positiva (H sube con Q) | Mucha carga pero **inestable** y potencia creciente. Se usa solo en ventiladores tipo "jaula de ardilla" |

> ⭐ **Casi todas las bombas centrífugas industriales tienen álabes curvados hacia
> atrás** (`β₂ ≈ 20–35°`). Es la razón física de que la curva `H-Q` real sea
> descendente.

### 4.4 De la curva teórica a la real

```
   H
    │  ╲ ╲  ← H_Euler (recta teórica, número infinito de álabes)
    │   ╲ ╲___
    │    ╲    ╲___   ← menos pérdida por número finito de álabes
    │     ╲       ╲___
    │      ╲__________╲__   ← menos pérdidas por fricción (∝ Q²)
    │        ‾‾╲‾‾‾‾‾‾‾  ╲  ← menos pérdidas por choque (mínimas en el punto
    │            ╲________ ╲    de diseño, crecen a ambos lados)
    │             CURVA REAL
    └────────────────────────► Q
```

---

## 5. Curvas características de una bomba

Todo fabricante publica tres curvas en función del caudal:

```
   H [m]                                                    η [%]
    │                                                        │
 60 ┤●───────╲                                            80 ┤       ╱‾‾╲
    │          ╲──────╲          CURVA H-Q                   │     ╱      ╲
 40 ┤ H_shutoff       ╲───╲                               60 ┤   ╱    ●     ╲
    │                       ╲──╲                             │  ╱   BEP       ╲
 20 ┤                            ╲──╲                     40 ┤ ╱                ╲
    │                                 ╲╲                     │╱                  ╲
  0 ┼──────────────────────────────────╲──► Q             0 ┼─────────────────────► Q
                                                                      ↑
   P [kW]                                                        Punto de Mejor
    │                       ______                              Eficiencia (BEP)
 15 ┤              _______╱                CURVA P-Q
    │      _______╱
 10 ┤_____╱
    └─────────────────────────────────────► Q
```

| Curva | Qué muestra | Observaciones |
|---|---|---|
| **H – Q** | Carga vs caudal | Descendente. `H` máxima con `Q = 0` (**shut-off head**) |
| **η – Q** | Eficiencia vs caudal | Tiene un **máximo**: el **BEP** (*Best Efficiency Point*) |
| **P – Q** | Potencia al eje vs caudal | Generalmente **creciente** con `Q` |
| **NPSH_r – Q** | NPSH requerido | Creciente con `Q` |

### 5.1 El BEP (punto de mejor eficiencia)

> ⭐ **La bomba debe operar cerca del BEP.** Fuera de él:
>
> - **Muy a la izquierda (caudal bajo):** recirculación interna, sobrecalentamiento,
>   vibración, daño a cojinetes y sellos.
> - **Muy a la derecha (caudal alto):** cavitación (NPSH_r crece), sobrecarga del
>   motor, erosión.
>
> **Rango aceptable:** 70 % a 120 % del caudal del BEP. Rango ideal: 85–110 %.

### 5.2 Curvas para distintos diámetros de impulsor

Un mismo modelo de bomba admite varios diámetros de impulsor (se "recorta" el
rodete). El fabricante publica un mapa:

```
   H
    │╲╲╲
    │ ╲ ╲╲___     D = 250 mm
    │  ╲  ╲___╲___
    │   ╲___╲    ╲___    D = 225 mm
    │       ╲___╲    ╲___
    │           ╲___╲   ╲___   D = 200 mm
    │      ╭─────╮  ╲___╲  ╲
    │     ╱  70% ╲      ╲__╲     ← curvas de ISO-EFICIENCIA
    │    │  ╱75%╲ │
    │    │ │ 78%│ │
    └────┴─┴────┴─┴──────────► Q
```

---

## 6. Curva del sistema y punto de operación

### 6.1 La curva del sistema

La instalación también tiene una "curva": cuánta carga necesita para mover cada
caudal.

De la ecuación de energía:

```
     ┌──────────────────────────────────────────────────────────┐
     │   H_sistema = Δz + ΔP/γ + [f L/D + ΣK_L] V²/2g           │
     │                                                           │
     │            = H_estática  +  K Q²                          │
     └──────────────────────────────────────────────────────────┘
```

Con:
```
K = [f L/D + ΣK_L] · 8/(π² g D⁴)
```

- **`H_estática`** = `Δz + ΔP/γ` = la parte que **no depende del caudal** (elevar
  el agua y vencer la presión del tanque destino).
- **`K Q²`** = las pérdidas, **cuadráticas** con el caudal.

### 6.2 El punto de operación

```
   H
    │╲                       ╱  CURVA DEL SISTEMA
    │  ╲                   ╱     H = H_est + K Q²
    │    ╲               ╱
    │      ╲          ╱
    │        ╲    ╱ ●  ← PUNTO DE OPERACIÓN
    │          ╳
    │       ╱    ╲
    │    ╱          ╲  CURVA DE LA BOMBA
    │ ╱                ╲
  H_est ────────────────  ╲
    │                       ╲
    └───────────────────────────► Q
                            Q_op
```

> ⭐ **El punto de operación es donde se cruzan las dos curvas.** No lo eliges tú:
> lo determina la física. La bomba entrega exactamente el caudal para el cual su
> carga iguala la que el sistema demanda.

**Cómo encontrarlo analíticamente:**
1. Ajusta la curva de la bomba a `H_b = a − b Q²` (o `a + bQ + cQ²`) con datos del
   catálogo.
2. Escribe `H_sis = H_est + K Q²`.
3. Iguala: `a − bQ² = H_est + K Q²` → `Q_op = √((a − H_est)/(b + K))`.

### 6.3 Cómo mover el punto de operación

| Acción | Efecto |
|---|---|
| **Estrangular una válvula** | Sube `K` → la curva del sistema se empina → `Q` baja. **Desperdicia energía** (la válvula disipa la presión sobrante como calor). |
| **Variar la velocidad (VFD)** | La curva de la bomba baja según las leyes de afinidad. **Es lo eficiente.** |
| **Recortar el impulsor** | Baja la curva de la bomba permanentemente. |
| **Bombas en paralelo** | Más caudal a la misma carga. |
| **Bombas en serie** | Más carga al mismo caudal. |

> ⭐ **Estrangular vs VFD — el cálculo que vende variadores:**
>
> Para reducir el caudal al 70 %:
> - **Estrangulando:** la potencia baja solo a ~90 % (la bomba sigue dando casi la
>   misma carga, solo que la válvula la quema).
> - **Con VFD:** `N` al 70 % → `P = 0.7³ = 34 %`. **Ahorras 56 %.**
>
> 🔗 Esto conecta directo con *Máquinas eléctricas* y *Electrónica de potencia*.
> Es probablemente el mejor tema de proyecto integrador del semestre.

---

## 7. Bombas en serie y en paralelo

```
   EN SERIE                              EN PARALELO
   (para MÁS CARGA)                      (para MÁS CAUDAL)

   ──[B1]──[B2]──►                          ┌──[B1]──┐
                                         ───┤        ├───►
   Q igual en ambas                         └──[B2]──┘
   H se SUMAN
                                         H igual en ambas
   H_total(Q) = H₁(Q) + H₂(Q)            Q se SUMAN
                                         Q_total(H) = Q₁(H) + Q₂(H)
```

```
   H                SERIE                    H              PARALELO
    │╲ ╲                                      │╲   ╲
    │ ╲ ╲  ← suma vertical                    │ ╲   ╲  ← suma horizontal
    │  ╲ ╲                                    │  ╲   ╲
    │   ╲ ╲                                   │   ╲   ╲
    │    ╲ ╲ (2 bombas)                       │    ╲   ╲ (2 bombas)
    │  (1) ╲ ╲                                │ (1) ╲   ╲
    └──────────► Q                            └──────────► Q
```

> ⚠️ **La ganancia NUNCA es del 100 %.** Con dos bombas en paralelo **NO** obtienes
> el doble de caudal, porque al aumentar `Q` la curva del sistema sube (`KQ²`) y
> el punto de operación se mueve. Típicamente ganas 130–160 %, no 200 %.
>
> **En serie**, con una curva de sistema muy plana (`H_est` grande), la ganancia
> también es parcial.

**Cuándo usar cada una:**
- **Paralelo:** demanda variable (edificios, riego, sistemas contra incendio). Se
  van encendiendo bombas conforme sube la demanda. También da **redundancia**.
- **Serie:** cuando una sola bomba no alcanza la carga necesaria. En la práctica se
  prefiere una **bomba multietapa** (que es serie dentro de una sola carcasa).

---

## 8. Cavitación y NPSH

### 8.1 El problema

La zona de **menor presión** de todo el sistema es la **entrada del impulsor**. Si
ahí la presión absoluta cae por debajo de la **presión de vapor**, el líquido
hierve, se forman burbujas y colapsan violentamente contra el impulsor.

```
                  Zona de baja presión
   ═══════════════►  (ojo del impulsor)
                     ●●●● ← burbujas de vapor
                       ↓ el impulsor las comprime
                     💥💥💥 IMPLOSIÓN
                     → picadura del metal, ruido, vibración,
                       caída de carga y eficiencia
```

**Síntomas de cavitación:**
- Ruido como de "grava en la bomba"
- Vibración
- Caída de caudal y presión
- Picaduras (*pitting*) en el impulsor al desarmar

### 8.2 NPSH — Net Positive Suction Head (Carga Neta Positiva de Succión)

```
     ┌───────────────────────────────────────────────────────────────┐
     │   NPSH_disponible = P_atm/γ  ±  z_s  −  h_L,succión  −  P_v/γ │
     └───────────────────────────────────────────────────────────────┘
```

- `P_atm/γ` = carga atmosférica **absoluta** (10.33 m a nivel del mar, **7.9 m en
  CDMX**)
- `z_s` = altura del nivel del líquido respecto a la bomba.
  **`+` si el tanque está ARRIBA** (succión inundada); **`−` si está ABAJO**
  (succión negativa / aspiración).
- `h_L,succión` = pérdidas en la tubería de succión
- `P_v/γ` = carga de presión de vapor del líquido a su temperatura

**Condición de operación segura:**

```
     ┌────────────────────────────────────────────────┐
     │   NPSH_disponible  >  NPSH_requerido + margen  │
     │                                                 │
     │   Margen típico: 0.5 a 1.0 m  (o 10 % de NPSH_r)│
     └────────────────────────────────────────────────┘
```

`NPSH_requerido` es un **dato del fabricante** (curva vs caudal). Depende del
diseño del impulsor, **no** de la instalación.

### 8.3 Ejemplo resuelto

> Una bomba succiona agua a 25 °C de un cárcamo cuyo nivel está **3 m por debajo**
> de la bomba. Las pérdidas en la succión son 1.2 m. La instalación está en
> Guadalajara (`P_atm = 84 kPa`). El `NPSH_r` de la bomba es 3.5 m.
> ¿Va a cavitar?

```
DATOS: ρ = 997 kg/m³ → γ = 9781 N/m³
       P_v(25 °C) = 3.17 kPa
       P_atm = 84 000 Pa

P_atm/γ = 84000/9781 = 8.59 m
P_v/γ   = 3170/9781 = 0.32 m
z_s = −3 m  (el nivel está ABAJO de la bomba)
h_L,s = 1.2 m

NPSH_a = 8.59 − 3 − 1.2 − 0.32 = 4.07 m

Comparación:  NPSH_a (4.07 m)  >  NPSH_r (3.5 m)     ✅ NO cavita
Margen: 4.07 − 3.5 = 0.57 m   → aceptable, pero JUSTO.
```

**¿Qué pasaría en Ciudad de México?** (`P_atm = 77.5 kPa`)
```
P_atm/γ = 77500/9781 = 7.92 m
NPSH_a = 7.92 − 3 − 1.2 − 0.32 = 3.40 m  <  3.5 m    ❌ ¡CAVITA!
```

> ⭐ **Lección crítica:** la misma bomba, la misma instalación, **cavita en CDMX y
> no en Guadalajara**. La altitud importa muchísimo. Este es un error de diseño
> real y frecuente en México.

**Y si el agua estuviera a 70 °C** (`P_v = 31.2 kPa`), en Guadalajara:
```
P_v/γ = 31200/9781 = 3.19 m
NPSH_a = 8.59 − 3 − 1.2 − 3.19 = 1.20 m   ❌ CAVITA gravemente
```
**Bombear líquido caliente es mucho más difícil.**

### 8.4 Cómo aumentar el `NPSH_disponible`

| Acción | Efecto en `NPSH_a` |
|---|---|
| **Bajar la bomba** (o subir el tanque) | `z_s` mejora — **la más efectiva** |
| **Acortar la línea de succión** | Menos `h_L,s` |
| **Usar tubo de succión más grande** | Menos `h_L,s` (menor `V`) |
| **Quitar accesorios de la succión** | Menos `h_L,s` |
| **Bajar la temperatura del líquido** | Menos `P_v` |
| **Presurizar el tanque de succión** | Más `P_atm/γ` |
| **Reducir el caudal** | Menos `h_L,s` **y** menos `NPSH_r` |
| **Elegir bomba de menor `NPSH_r`** | Bomba de mayor tamaño girando más lento |

> 💡 **Regla de oro de instalación:** la tubería de **succión** siempre debe ser
> **un diámetro mayor** que la de descarga, lo más **corta y recta posible**, sin
> codos innecesarios, y **sin puntos altos** donde se acumule aire.

---

## 9. Leyes de afinidad y velocidad específica

### 9.1 Leyes de afinidad

Salen de la semejanza dinámica (Unidad 4):

```
     ┌────────────────────────────────────────────────────────────┐
     │   MISMA BOMBA, cambiando la velocidad N:                   │
     │                                                             │
     │        Q₂/Q₁ = N₂/N₁                                        │
     │        H₂/H₁ = (N₂/N₁)²                                     │
     │        P₂/P₁ = (N₂/N₁)³                                     │
     │        NPSH_r₂/NPSH_r₁ = (N₂/N₁)²                           │
     ├────────────────────────────────────────────────────────────┤
     │   BOMBAS SEMEJANTES, cambiando D (o recortando impulsor):  │
     │                                                             │
     │        Q₂/Q₁ = (D₂/D₁)³      [recorte: ≈ (D₂/D₁)]           │
     │        H₂/H₁ = (D₂/D₁)²                                     │
     │        P₂/P₁ = (D₂/D₁)⁵      [recorte: ≈ (D₂/D₁)³]          │
     └────────────────────────────────────────────────────────────┘
```

> ⚠️ Para **recorte de impulsor** dentro de la misma carcasa las exponentes son
> distintos (`Q ∝ D`, `H ∝ D²`, `P ∝ D³`), porque el ancho `b₂` no cambia. Usa la
> curva del fabricante cuando esté disponible.

### 9.2 El impacto de `P ∝ N³`

```
N reducida a:   90 %     80 %     70 %     60 %     50 %
Q:              90 %     80 %     70 %     60 %     50 %
H:              81 %     64 %     49 %     36 %     25 %
P:              73 %     51 %     34 %     22 %     13 %
```

> ⭐ **Bajar la velocidad al 80 % reduce el consumo a la MITAD.** Esta tabla es la
> justificación económica completa de los variadores de frecuencia. Memorízala.

### 9.3 Ejemplo

> Una bomba a 1750 rpm entrega 300 L/min a 25 m de carga, consumiendo 2.2 kW.
> ¿Qué pasa si se opera a 1200 rpm?

```
Relación: N₂/N₁ = 1200/1750 = 0.6857

Q₂ = 300 × 0.6857 = 205.7 L/min
H₂ = 25 × 0.6857² = 25 × 0.4702 = 11.75 m
P₂ = 2.2 × 0.6857³ = 2.2 × 0.3224 = 0.709 kW
```

Caudal −31 %, carga −53 %, **potencia −68 %**.

> ⚠️ **Ojo:** las leyes de afinidad mueven el punto sobre una **parábola de
> afinidad** (`H ∝ Q²`), que **no** es la curva del sistema real (que tiene
> `H_est`). El punto de operación real hay que hallarlo intersectando la nueva
> curva de la bomba con la curva del sistema. Las leyes de afinidad te dan la
> nueva **curva de la bomba**, no directamente el nuevo punto de operación.

### 9.4 Velocidad específica

Adimensional que elimina el tamaño y sirve para **elegir el tipo de máquina**:

```
     N_s = ω √Q / (g H)^(3/4)         [adimensional, ω en rad/s]
```

| `N_s` | Tipo | Característica |
|---|---|---|
| 0.2 – 1.0 | **Radial (centrífuga)** | Mucha `H`, poco `Q`. `D₂/D₁` grande. |
| 1.0 – 3.0 | **Flujo mixto** | Intermedio |
| 3.0 – 6.0 | **Axial (propela)** | Mucho `Q`, poca `H`. |

**Versión de catálogo americano** (¡diferente!):
```
N_s = N[rpm] √(Q[gpm]) / (H[ft])^0.75
Radial: 500–4000    Mixto: 4000–8000    Axial: 8000–15000
```

---

## 10. Cómo seleccionar una bomba (procedimiento completo)

```
╔═══════════════════════════════════════════════════════════════════════════╗
║ PASO 1 — DEFINIR EL CAUDAL DE DISEÑO Q                                    ║
║   Del proceso: cuántos L/s se necesitan. Añade 10 % de margen.            ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 2 — DIBUJAR EL SISTEMA Y CALCULAR H_TOTAL                            ║
║   H = Δz + (P₂−P₁)/γ + (V₂²−V₁²)/2g + h_L,total                          ║
║   h_L = [f L/D + ΣK_L] V²/2g          ← todo lo de la Unidad 5            ║
║   Calcula h_L para varios Q → construye la CURVA DEL SISTEMA.             ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 3 — ELEGIR EL TIPO DE BOMBA                                          ║
║   Calcula N_s → radial / mixto / axial                                    ║
║   Considera: viscosidad, sólidos, temperatura, corrosión                  ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 4 — BUSCAR EN EL CATÁLOGO                                            ║
║   Ubica (Q, H) en el mapa de curvas. Elige el modelo cuyo BEP quede       ║
║   más cerca del punto de diseño. Anota el diámetro de impulsor.           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 5 — VERIFICAR EL NPSH                                                ║
║   NPSH_a > NPSH_r + 0.5 m                                                 ║
║   ⚠️ Si no cumple: rediseña la SUCCIÓN (no cambies de bomba primero)      ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 6 — CALCULAR LA POTENCIA Y ELEGIR EL MOTOR                           ║
║   Ẇ_eje = γ Q H/η_bomba                                                   ║
║   Elige el motor comercial inmediato superior (1, 2, 3, 5, 7.5, 10, 15,   ║
║   20, 25, 30, 40, 50 HP...)                                               ║
║   Considera: potencia máxima en TODA la curva (no solo en el punto)       ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 7 — VERIFICAR CONDICIONES EXTREMAS                                   ║
║   ¿Qué pasa a caudal mínimo? ¿A caudal máximo?                            ║
║   ¿Golpe de ariete al arrancar/parar?                                     ║
║   ¿Se necesita válvula check? ¿Válvula de alivio?                         ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ PASO 8 — EVALUAR EL COSTO DE CICLO DE VIDA                                ║
║   Costo total = compra + instalación + ENERGÍA (× 10-20 años) +           ║
║                 mantenimiento                                             ║
║   ⭐ La energía suele ser el 80 % del costo total. Vale la pena pagar      ║
║      más por eficiencia.                                                  ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

---

## 11. Turbinas hidráulicas

Son bombas al revés: le quitan energía al fluido y la entregan como par en el eje.

```
     Potencia disponible:  Ẇ_disponible = γ Q H_neta
     Potencia al eje:      Ẇ_eje = η_turbina · γ Q H_neta
     η típica: 85 – 95 %
```

### 11.1 Los tres tipos

| | **PELTON** | **FRANCIS** | **KAPLAN** |
|---|---|---|---|
| Tipo | Impulso (acción) | Reacción | Reacción |
| Carga `H` | **Muy alta** (100–1800 m) | Media (30–500 m) | **Baja** (2–60 m) |
| Caudal `Q` | Bajo | Medio | **Muy alto** |
| `N_s` | Bajo (< 0.3) | Medio (0.3–2) | Alto (2–5) |
| Cómo funciona | Un chorro libre golpea cangilones a presión atmosférica | El agua fluye a presión a través de álabes fijos y móviles | Como una hélice de barco al revés |
| Regulación | Aguja del inyector | Álabes directrices móviles | Álabes directrices **y** paso variable de la propela |
| Ejemplo | Presas alpinas | La mayoría de las hidroeléctricas | Ríos caudalosos, mareomotriz |

```
   PELTON                      FRANCIS                   KAPLAN
   
   chorro ──►◄╣ cangilón       ╭─────╮ caracol          ═══════════
              ╣               ╱  ↻   ╲                  ↻ ↻ ↻ propela
            ╱ ╣ ↻            │ ▓▓▓▓▓▓ │ ← rodete        ═══════════
                              ╲  ↓   ╱                    ↓  tubo de
   H alta, Q bajo               ╰──┬──╯ tubo de aspiración   aspiración
                                H media               H baja, Q alto
```

### 11.2 Turbina Pelton — el caso que se calcula a mano

```
Velocidad del chorro:      V_j = C_v √(2 g H)         C_v ≈ 0.98
Velocidad óptima del rodete: U = V_j/2                ⭐
Potencia máxima:           Ẇ = ρ Q (V_j − U)(1 − cos β)·U

Con β = 165° (los cangilones no desvían 180° exactos para que el agua salga):
     Ẇ_max = ρ Q V_j²(1 − cos 165°)/4 ≈ 0.485 ρ Q V_j²
```

**¿Por qué `U = V_j/2`?** De la ecuación de momentum, la potencia
`Ẇ = ρQ(V_j − U)(1−cosβ)U` es máxima cuando `dẆ/dU = 0` → `U = V_j/2`. Es el
mismo resultado que la placa móvil de la Unidad 3, con el álabe curvo.

### 11.3 Tubo de aspiración (turbinas de reacción)

Las turbinas Francis y Kaplan llevan un **tubo de aspiración** (difusor) a la
salida. Su función:
1. **Recuperar** la energía cinética residual (lo desacelera → sube la presión).
2. **Aprovechar** la altura entre la turbina y el nivel de descarga (crea succión).

⚠️ Es el punto de menor presión de la turbina → **riesgo de cavitación**. Se
verifica con el **coeficiente de Thoma**: `σ = NPSH/H`.

---

## 12. Ventiladores y compresores

### 12.1 Clasificación por relación de presión

| Máquina | Relación `P_sal/P_ent` | `ΔP` típico |
|---|---|---|
| **Ventilador** (*fan*) | < 1.1 | < 10 kPa |
| **Soplador** (*blower*) | 1.1 – 3 | 10 – 200 kPa |
| **Compresor** | > 3 | > 200 kPa |

**Los ventiladores se tratan como incompresibles** (`Ma` bajo). Los compresores
requieren termodinámica (proceso politrópico).

### 12.2 Ventiladores: presión en Pa, no en metros

Como el aire es tan ligero, la carga en metros sería absurda (100 Pa ≈ 8.5 m de
aire). Se trabaja con **presión** directamente:

```
Presión total = presión estática + presión dinámica
P_t = P_s + ½ρV²

Potencia:  Ẇ = Q · ΔP_t / η        [W]  con Q en m³/s y ΔP en Pa
```

### 12.3 Tipos de ventilador

| Tipo | Característica |
|---|---|
| **Axial** | Mucho `Q`, poca `ΔP`. Ventiladores de gabinete, extractores. |
| **Centrífugo con álabes hacia atrás** | Buena eficiencia, potencia no sobrecargable. HVAC. |
| **Centrífugo con álabes hacia adelante** (*jaula de ardilla*) | Compacto, mucho `Q` y `ΔP` para su tamaño, baja eficiencia. Aire acondicionado doméstico. |
| **Radial** | Para aire sucio, robusto. |

> 🔗 **Mecatrónica:** el punto de operación de un ventilador de gabinete
> electrónico se calcula igual que el de una bomba: se cruza la curva del
> ventilador con la curva de resistencia del gabinete (filtros, rejillas,
> disipadores). Un ventilador "de 100 CFM" instalado en un gabinete restrictivo
> puede entregar 30 CFM reales. **Es un error de diseño clásico en electrónica de
> potencia.**

### 12.4 Compresores (breve)

```
Trabajo isotérmico (ideal, con enfriamiento perfecto):
     Ẇ = ṁ R T ln(P₂/P₁)

Trabajo isentrópico (adiabático reversible):
     Ẇ = ṁ (k/(k−1)) R T₁ [ (P₂/P₁)^((k−1)/k) − 1 ]
```

**Compresión multietapa con interenfriamiento** reduce el trabajo. La relación
de presión óptima por etapa es `√(P_final/P_inicial)` para dos etapas.

> 🔗 **Termodinámica (4° sem):** aquí se junta todo. Y es la base de la
> **neumática industrial** que verás en 6°.

---

## 13. Resumen de la unidad

### Fórmulas maestras

```
POTENCIA
  Ẇ_hidráulica = γ Q H                    [W]
  Ẇ_eje = γ Q H/η_bomba
  Ẇ_eléctrica = Ẇ_eje/η_motor
  Turbina: Ẇ_eje = η_t · γ Q H

EULER (turbomáquinas)
  H_teórica = (U₂V_t2 − U₁V_t1)/g         U = ωr
  Sin prerrotación: H = U₂V_t2/g

SISTEMA
  H_sis = H_estática + K Q²
  K = [f L/D + ΣK_L]·8/(π²gD⁴)
  Punto de operación = intersección curva bomba ∩ curva sistema

NPSH
  NPSH_a = P_atm/γ ± z_s − h_L,s − P_v/γ
  Requiere:  NPSH_a > NPSH_r + margen (0.5–1 m)

AFINIDAD (misma bomba, cambia N)
  Q ∝ N        H ∝ N²        P ∝ N³        NPSH_r ∝ N²

VELOCIDAD ESPECÍFICA
  N_s = ω√Q/(gH)^0.75      radial < 1 < mixto < 3 < axial

PELTON
  V_j = C_v√(2gH)          U_óptima = V_j/2

DESPLAZAMIENTO POSITIVO
  Q = V_desp × N × η_vol
  T = ΔP V_desp/(2π η_mec)

VENTILADORES
  Ẇ = Q ΔP_t/η            (todo en Pa y m³/s)
```

### Checklist de dominio ✅

- [ ] Clasificar máquinas de fluidos y saber cuándo usar cada tipo de bomba
- [ ] Explicar por qué una bomba de desplazamiento positivo necesita válvula de
      alivio y una centrífuga no
- [ ] Describir el funcionamiento de una bomba centrífuga paso a paso
- [ ] Dibujar los triángulos de velocidad y aplicar la ecuación de Euler
- [ ] Explicar por qué los álabes van curvados hacia atrás
- [ ] Interpretar las curvas `H-Q`, `η-Q`, `P-Q` y `NPSH_r-Q`
- [ ] Explicar qué es el BEP y por qué hay que operar cerca de él
- [ ] Construir la curva del sistema y hallar el punto de operación
- [ ] Analizar bombas en serie y en paralelo, y explicar por qué la ganancia no
      es del 100 %
- [ ] Calcular `NPSH_a` y decidir si hay cavitación
- [ ] Listar 5 formas de aumentar `NPSH_a`
- [ ] Aplicar las leyes de afinidad y cuantificar el ahorro de un VFD
- [ ] Calcular `N_s` y elegir el tipo de máquina
- [ ] Ejecutar el procedimiento completo de selección de bomba
- [ ] Distinguir Pelton, Francis y Kaplan por carga y caudal

### Errores frecuentes de esta unidad

| # | Error | Corrección |
|---|---|---|
| 1 | Usar presión manométrica en `NPSH_a` | **Todo en absolutas** |
| 2 | Signo de `z_s` invertido | `+` si el tanque está arriba, `−` si está abajo |
| 3 | Olvidar restar `P_v/γ` | Es el término que define la cavitación |
| 4 | Usar `P_atm = 101.3 kPa` en una ciudad alta | En CDMX son **77.5 kPa** |
| 5 | Creer que 2 bombas en paralelo dan el doble de `Q` | La curva del sistema sube: 130–160 % típico |
| 6 | Sumar caudales en serie o cargas en paralelo | **Serie: se suman `H`. Paralelo: se suman `Q`.** |
| 7 | Aplicar afinidad para hallar el nuevo punto de operación directo | Afinidad da la nueva **curva**; el punto sale de intersectar con el sistema |
| 8 | Elegir el motor con la potencia del punto de diseño solamente | Verifica la potencia **máxima de toda la curva** |
| 9 | Usar el mismo diámetro en succión y descarga | La succión debe ser **más grande** |
| 10 | Estrangular para regular caudal y decir que es eficiente | Desperdicia energía; usa VFD |
| 11 | Confundir `N_s` adimensional con el de catálogo | Verifica las unidades |

---

### 📝 Problemas de esta unidad

Ve a [`11-problemas-resueltos.md`](./11-problemas-resueltos.md) — sección de turbomaquinaria.

### 🧮 Herramienta

Simulador → pestaña **Bombas**: traza la curva de la bomba y la del sistema,
halla el punto de operación, calcula potencia y verifica NPSH.

---

[⬅ Índice](./README.md) · [Siguiente: U8 Medición e instrumentación ➡](./08-medicion-e-instrumentacion.md)
