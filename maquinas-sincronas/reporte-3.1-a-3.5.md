# Unidad 3 – Máquinas síncronas

**Reporte breve: temas 3.1 a 3.5**

Una **máquina síncrona** es una máquina eléctrica de corriente alterna cuyo rotor gira exactamente a la **velocidad de sincronismo**, es decir, a la misma velocidad que el campo magnético giratorio del estator. Esa velocidad está fijada por la frecuencia de la red y por el número de polos. Es la máquina que genera casi toda la energía eléctrica del mundo (hidroeléctricas, termoeléctricas, nucleares) y también se usa como motor cuando se necesita velocidad constante o corrección del factor de potencia.

---

## 3.1 Componentes de las máquinas sincrónicas

La máquina tiene dos partes principales:

| Parte | Función | Detalles |
|---|---|---|
| **Estator (armadura)** | Parte fija donde se **induce** (generador) o se **aplica** (motor) la tensión alterna trifásica. | Núcleo de láminas de acero al silicio (reduce pérdidas por corrientes parásitas e histéresis) con ranuras donde se aloja un devanado trifásico distribuido, con las fases desfasadas 120° eléctricos. |
| **Rotor (campo)** | Parte giratoria que crea el **campo magnético principal**. | Lleva un devanado alimentado con **corriente directa** (corriente de campo o de excitación, *I<sub>f</sub>*). |

**Tipos de rotor:**

- **Polos salientes:** los polos "sobresalen" del eje. Tienen muchos polos y se usan a **baja velocidad** (turbinas hidráulicas). Diámetro grande y longitud corta.
- **Rotor cilíndrico (polos lisos):** el devanado va en ranuras de un cilindro macizo. Tienen 2 o 4 polos y se usan a **alta velocidad** (turbinas de vapor o de gas, 1800–3600 rpm). Diámetro pequeño y longitud grande.

**Otros componentes:**

- **Sistema de excitación:** suministra la CD al rotor. Puede ser:
  - con **anillos rozantes y escobillas** a partir de una fuente externa de CD;
  - **sin escobillas (brushless):** un pequeño generador de CA montado en el mismo eje cuya salida se rectifica con diodos giratorios;
  - **imanes permanentes** en máquinas pequeñas.
- **Devanados amortiguadores (jaula de amortiguamiento):** barras en las caras polares, en cortocircuito. Amortiguan las oscilaciones y sirven para arrancar los motores.
- **Eje, cojinetes, carcasa y sistema de enfriamiento** (aire o, en máquinas grandes, hidrógeno o agua).

---

## 3.2 Principio operacional: generador y motor

### Velocidad de sincronismo

La relación fundamental entre velocidad y frecuencia es:

$$
n_s = \frac{120\,f}{P}
$$

donde *n<sub>s</sub>* es la velocidad en rpm, *f* la frecuencia en Hz y *P* el número de polos.

> Ejemplo: para 60 Hz, una máquina de 2 polos gira a 3600 rpm, una de 4 polos a 1800 rpm y una de 24 polos a 300 rpm.

### Como generador (alternador)

1. Una máquina motriz (turbina) hace girar el rotor.
2. El rotor, excitado con CD, produce un campo magnético que **gira junto con él**.
3. Ese campo giratorio corta los conductores del estator y, por la **ley de Faraday**, induce en ellos una tensión alterna trifásica.
4. La frecuencia de la tensión depende de la velocidad: si gira más rápido, aumenta la frecuencia.

Energía **mecánica → eléctrica**.

### Como motor

1. Se conecta el estator a una red trifásica. Las corrientes trifásicas crean un **campo magnético giratorio** que gira a *n<sub>s</sub>*.
2. El rotor excitado con CD se comporta como un imán. Sus polos se "enganchan" con los polos opuestos del campo del estator y **lo siguen exactamente a la velocidad de sincronismo**.
3. El par se produce por la tendencia de los dos campos a alinearse. Al aumentar la carga, el rotor se retrasa un pequeño **ángulo δ (ángulo de par o de carga)**, pero **no cambia su velocidad**.
4. **No tiene par de arranque propio:** a velocidad cero el campo del estator gira demasiado rápido para que el rotor lo siga, por lo que necesita un método de arranque (tema 3.7).

Energía **eléctrica → mecánica**.

> **Idea clave:** es la misma máquina. Lo que define si trabaja como generador o como motor es si el campo del rotor va **adelantado** (generador, δ > 0) o **atrasado** (motor, δ < 0) respecto al campo resultante del estator.

---

## 3.3 Fuerza electromotriz inducida y frecuencia

### Frecuencia

$$
f = \frac{P\,n}{120}
$$

Como la frecuencia queda "atada" a la velocidad, un generador conectado a una red de 60 Hz debe girar exactamente a su velocidad de sincronismo.

### FEM inducida (tensión interna *E<sub>A</sub>*)

El valor eficaz de la tensión inducida por fase es:

$$
E_A = 4.44\, N\, f\, \phi\, k_w
$$

- *N*: número de vueltas por fase del estator
- *f*: frecuencia (Hz)
- *φ*: flujo por polo (Wb)
- *k<sub>w</sub>*: factor de devanado (*k<sub>w</sub>* = *k<sub>p</sub>* · *k<sub>d</sub>*, el factor de paso por el de distribución, normalmente entre 0.85 y 0.95)

Como *f* es proporcional a la velocidad, también se escribe de forma compacta:

$$
E_A = K\,\phi\,\omega
$$

**Conclusiones:**

- *E<sub>A</sub>* depende del **flujo** (que se controla con la **corriente de campo *I<sub>f</sub>***) y de la **velocidad**.
- Con velocidad constante, *E<sub>A</sub>* solo se ajusta variando *I<sub>f</sub>*.
- La relación *E<sub>A</sub>* vs. *I<sub>f</sub>* se llama **curva de magnetización o característica de vacío**. Es lineal al principio y luego se curva por la **saturación** del hierro.

---

## 3.4 Circuito equivalente y diagramas fasoriales

### ¿Por qué *V<sub>φ</sub>* ≠ *E<sub>A</sub>*?

La tensión en terminales (*V<sub>φ</sub>*) no es igual a la tensión interna (*E<sub>A</sub>*) por:

1. **Reacción de armadura:** la corriente del estator crea su propio campo, que distorsiona el campo del rotor. Se modela como una reactancia *X<sub>a</sub>*.
2. **Autoinductancia de las bobinas del estator** (reactancia de dispersión *X<sub>l</sub>*).
3. **Resistencia de las bobinas del estator** (*R<sub>A</sub>*).
4. En rotores de polos salientes, el efecto de la forma de los polos (aquí se ignora para simplificar).

Las dos reactancias se combinan en la **reactancia síncrona**:

$$
X_s = X_a + X_l
$$

### Circuito equivalente por fase

```
          R_A        jX_s
   ┌────/\/\/\────⌇⌇⌇⌇⌇────┬───── +
   │            I_A →      │
  (~) E_A                  V_φ   (terminales / carga)
   │                       │
   └───────────────────────┴───── −

   Circuito de campo (aparte):  V_F ── R_F ── L_F   →  I_F (CD)
```

**Ecuaciones:**

- Generador: **V<sub>φ</sub> = E<sub>A</sub> − jX<sub>s</sub>I<sub>A</sub> − R<sub>A</sub>I<sub>A</sub>**
- Motor (la corriente entra a la máquina): **V<sub>φ</sub> = E<sub>A</sub> + jX<sub>s</sub>I<sub>A</sub> + R<sub>A</sub>I<sub>A</sub>**

Normalmente *R<sub>A</sub>* ≪ *X<sub>s</sub>*, así que muchas veces se desprecia.

Como la máquina es trifásica, las tres fases son iguales y desfasadas 120°. Se conectan en **Y** (*V<sub>T</sub>* = √3·*V<sub>φ</sub>*) o en **Δ** (*V<sub>T</sub>* = *V<sub>φ</sub>*).

### Diagramas fasoriales (generador)

Se toma *V<sub>φ</sub>* como referencia (ángulo 0°). Después se suma la caída en *R<sub>A</sub>* (en fase con *I<sub>A</sub>*) y la caída *jX<sub>s</sub>I<sub>A</sub>* (adelantada 90° respecto a *I<sub>A</sub>*) para obtener *E<sub>A</sub>*. El ángulo entre *E<sub>A</sub>* y *V<sub>φ</sub>* es **δ**.

| Tipo de carga | Posición de *I<sub>A</sub>* | Resultado |
|---|---|---|
| **Resistiva (FP = 1)** | En fase con *V<sub>φ</sub>* | *E<sub>A</sub>* algo mayor que *V<sub>φ</sub>* |
| **Inductiva (FP en atraso)** | Atrasada respecto a *V<sub>φ</sub>* | Se necesita un *E<sub>A</sub>* **mucho mayor** que *V<sub>φ</sub>* |
| **Capacitiva (FP en adelanto)** | Adelantada respecto a *V<sub>φ</sub>* | *E<sub>A</sub>* puede ser **menor** que *V<sub>φ</sub>* |

> **Interpretación:** para la misma tensión en terminales y la misma corriente, una carga inductiva exige más corriente de campo que una resistiva, y una capacitiva exige menos.

---

## 3.5 Regulación de tensión con diferentes tipos de carga

La **regulación de voltaje** mide cuánto cambia la tensión en terminales desde vacío hasta plena carga, con velocidad y corriente de campo constantes:

$$
\%RV = \frac{V_{vacío} - V_{plena\ carga}}{V_{plena\ carga}} \times 100
$$

En vacío, *I<sub>A</sub>* = 0, por lo que *V<sub>vacío</sub>* = *E<sub>A</sub>*. Entonces:

$$
\%RV = \frac{E_A - V_\phi}{V_\phi} \times 100
$$

### Comportamiento según la carga (con *I<sub>f</sub>* constante)

| Carga | ¿Qué pasa con *V<sub>φ</sub>* al aumentar la carga? | Regulación |
|---|---|---|
| **Inductiva (FP atraso)** | **Disminuye mucho**: la reacción de armadura se opone al campo (desmagnetiza). | **Positiva y grande** |
| **Resistiva (FP = 1)** | Disminuye un poco. | **Positiva y pequeña** |
| **Capacitiva (FP adelanto)** | **Aumenta**: la reacción de armadura refuerza el campo (magnetiza). | **Negativa** |

### ¿Cómo se mantiene constante la tensión?

Como *E<sub>A</sub>* = *K φ ω* y la velocidad debe mantenerse constante para conservar la frecuencia, la única forma de regular es **variar la corriente de campo *I<sub>f</sub>***:

- Si la tensión **baja** (carga inductiva): se **aumenta** *I<sub>f</sub>*, con lo que suben *φ* y *E<sub>A</sub>*.
- Si la tensión **sube** (carga capacitiva): se **disminuye** *I<sub>f</sub>*.

En la práctica esto lo hace automáticamente el **regulador automático de voltaje (AVR)**.

### Ejemplo rápido

Un generador tiene *V<sub>φ</sub>* = 480 V a plena carga y, al retirar la carga sin tocar *I<sub>f</sub>*, la tensión sube a *E<sub>A</sub>* = 532 V:

$$
\%RV = \frac{532 - 480}{480}\times 100 \approx 10.8\%
$$

Es una regulación positiva, típica de una carga inductiva o resistiva.

---

## Resumen

- La máquina síncrona gira **siempre** a *n<sub>s</sub>* = 120*f*/*P*.
- **Estator:** devanado trifásico de CA. **Rotor:** devanado de CD que produce el campo (polos salientes o cilíndrico).
- **Generador:** el rotor gira e induce tensión en el estator. **Motor:** el campo giratorio del estator "arrastra" al rotor, pero no tiene par de arranque propio.
- **FEM:** *E<sub>A</sub>* = 4.44 *N f φ k<sub>w</sub>* = *Kφω*, y se controla con *I<sub>f</sub>*.
- **Circuito equivalente:** *E<sub>A</sub>* en serie con *R<sub>A</sub>* y *jX<sub>s</sub>*.
- **Regulación:** es grande con cargas inductivas, pequeña con resistivas y negativa con capacitivas. Se corrige ajustando *I<sub>f</sub>*.
