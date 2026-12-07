# 05 — Análisis de fuerzas y dinámica

> **La pregunta:** ¿qué motor necesito, qué tan gruesos deben ser los pasadores, y
> por qué vibra la máquina?
>
> **La idea:** ya tienes todas las aceleraciones del [capítulo 04](04-aceleracion.md).
> Multiplícalas por masa y aplica Newton. Este es el capítulo donde la cinemática se
> vuelve **diseño**.

---

## Índice

1. [Estático vs dinámico: cuándo importa la inercia](#1-estático-vs-dinámico)
2. [Análisis estático (cuasi-estático)](#2-análisis-estático)
3. [Análisis dinámico: Newton-Euler](#3-análisis-dinámico-newton-euler)
4. [Ejemplo maestro completo con masas](#4-ejemplo-maestro-completo)
5. [El efecto de la velocidad: el mismo mecanismo a 10× rpm](#5-el-efecto-de-la-velocidad)
6. [Método de D'Alembert](#6-método-de-dalembert)
7. [Modelo dinámicamente equivalente](#7-modelo-dinámicamente-equivalente)
8. [Fuerza de sacudimiento y balanceo](#8-fuerza-de-sacudimiento-y-balanceo)
9. [Volantes de inercia](#9-volantes-de-inercia)
10. [Código en Python](#10-código-en-python)
11. [Errores frecuentes](#errores-frecuentes)
12. [Problemas](#problemas)

---

## 1. Estático vs dinámico

| | Análisis **estático** | Análisis **dinámico** |
|---|---|---|
| Supone | La inercia es despreciable | Se incluye toda la inercia |
| Ecuaciones | $\sum F = 0$, $\sum M = 0$ | $\sum F = m\mathbf a_G$, $\sum M_G = I_G\alpha$ |
| Válido cuando | Baja velocidad, eslabones ligeros | Siempre |
| Ejemplo típico | Prensa manual, alicates, gato mecánico | Motor, robot rápido, máquina de empaque |

### El criterio cuantitativo

Compara la **fuerza de inercia** con la **carga externa**:

$$\frac{F_{\text{inercia}}}{F_{\text{externa}}} = \frac{m\,a_G}{F_{\text{ext}}} \sim \frac{m\,r\,\omega^2}{F_{\text{ext}}}$$

Como $a_G \propto \omega^2$, **la inercia crece con el cuadrado de la velocidad**.
Duplicar las rpm **cuadruplica** las fuerzas de inercia mientras la carga externa
no cambia.

> **Regla práctica:** si $m\,r\,\omega^2 < 0.05\,F_{\text{ext}}$, el análisis estático
> basta. Lo verás cuantificado en la [sección 5](#5-el-efecto-de-la-velocidad) con el
> ejemplo maestro.

---

## 2. Análisis estático

### Procedimiento

1. **Aísla cada eslabón** móvil (DCL).
2. Dibuja las fuerzas de pasador como componentes desconocidas $F_x$, $F_y$.
3. Escribe $\sum F_x = 0$, $\sum F_y = 0$, $\sum M = 0$ para cada uno.
4. Resuelve el sistema.

### Convención de subíndices (estándar en la materia)

$$\mathbf{F}_{ij} = \text{fuerza que el eslabón } i \text{ ejerce SOBRE el eslabón } j$$

Tercera ley de Newton: $\mathbf{F}_{ij} = -\mathbf{F}_{ji}$.

Para un cuatro barras, las incógnitas son:
$F_{12x}, F_{12y}, F_{32x}, F_{32y}, F_{43x}, F_{43y}, F_{14x}, F_{14y}$ y el par de
entrada $T_{12}$ → **9 incógnitas**.
Y hay 3 eslabones móviles × 3 ecuaciones = **9 ecuaciones**. ✓

### Atajo #1: el miembro de dos fuerzas

**Si el acoplador no tiene carga externa ni inercia**, es un miembro de dos fuerzas
→ la fuerza es **colineal con $AB$**.

```
       A ●━━━━━━━━━━━━━━● B
         ↖              ↘
          F              F    <- ambas a lo largo de AB
```

Esto reduce de 9 incógnitas a 3 y el problema se resuelve en un tercio del tiempo.
**Búscalo siempre antes de armar el sistema grande.**

### Atajo #2: balance de potencia

Para el par de entrada, **no necesitas resolver todas las fuerzas**:

$$\boxed{\ T_{12}\,\omega_2 + T_{\text{carga}}\,\omega_4 = 0 \quad\Longrightarrow\quad T_{12} = -T_{\text{carga}}\frac{\omega_4}{\omega_2}\ }$$

**Ejemplo maestro:** con un par resistente $T_4 = -20$ N·m en el balancín,

$$T_{12} = -(-20)\frac{4.5735}{10} = \boxed{9.147\ \text{N·m}}$$

En **una línea**, sin DCLs. La relación es exactamente la ventaja mecánica del
[capítulo 03 §8](03-velocidad.md#8-ventaja-mecánica): $MA = 20/9.147 = 2.187$ ✓

---

## 3. Análisis dinámico: Newton-Euler

### Las ecuaciones

Para **cada** eslabón móvil $i$:

$$\boxed{\ \sum F_x = m_i\,a_{G_i,x} \qquad \sum F_y = m_i\,a_{G_i,y} \qquad \sum M_{G_i} = I_{G_i}\,\alpha_i\ }$$

> **⚠️ Los momentos se toman respecto al CENTRO DE MASA $G_i$.** Si los tomas
> respecto a otro punto, la ecuación tiene términos adicionales
> ($\sum M_O = I_G\alpha + m\,\mathbf r_{G/O}\times\mathbf a_G$). Tomarlos respecto a
> $G$ y usar $I_G\alpha$ es lo más simple y lo menos propenso a error.

### Procedimiento completo (7 pasos)

1. **Cinemática primero.** Resuelve posición, velocidad y aceleración
   (caps. 02–04). Sin esto no puedes empezar.
2. **Ubica cada centro de masa $G_i$.**
3. **Calcula $\mathbf a_{G_i}$** para cada eslabón:
   $$\mathbf a_{G_i} = \mathbf a_{\text{punto de referencia}} + \boldsymbol\alpha_i\times\mathbf r_{G_i/\text{ref}} - \omega_i^2\,\mathbf r_{G_i/\text{ref}}$$
4. **Obtén $m_i$ e $I_{G_i}$** (dato, o de SolidWorks, o de las fórmulas del
   [cap. 00 §11](00-prerrequisitos.md#11-momento-de-inercia)).
5. **Escribe las 3 ecuaciones por eslabón.**
6. **Arma el sistema $[\,A\,]\{x\} = \{b\}$** y resuélvelo (9×9 para el cuatro barras).
7. **Verifica con el balance de potencia** (ver §4).

### Cómo se estructura la matriz 9×9

Con incógnitas
$\{F_{12x}, F_{12y}, F_{32x}, F_{32y}, F_{43x}, F_{43y}, F_{14x}, F_{14y}, T_{12}\}$:

| Ec. | Eslabón | Ecuación |
|---|---|---|
| 1 | 2 | $F_{12x} + F_{32x} = m_2\,a_{G_2 x}$ |
| 2 | 2 | $F_{12y} + F_{32y} = m_2\,a_{G_2 y}$ |
| 3 | 2 | $\mathbf r_{O_2/G_2}\times\mathbf F_{12} + \mathbf r_{A/G_2}\times\mathbf F_{32} + T_{12} = I_{G_2}\alpha_2$ |
| 4 | 3 | $-F_{32x} + F_{43x} = m_3\,a_{G_3 x}$ |
| 5 | 3 | $-F_{32y} + F_{43y} = m_3\,a_{G_3 y}$ |
| 6 | 3 | $\mathbf r_{A/G_3}\times(-\mathbf F_{32}) + \mathbf r_{B/G_3}\times\mathbf F_{43} = I_{G_3}\alpha_3$ |
| 7 | 4 | $-F_{43x} + F_{14x} = m_4\,a_{G_4 x}$ |
| 8 | 4 | $-F_{43y} + F_{14y} = m_4\,a_{G_4 y}$ |
| 9 | 4 | $\mathbf r_{B/G_4}\times(-\mathbf F_{43}) + \mathbf r_{O_4/G_4}\times\mathbf F_{14} + T_4 = I_{G_4}\alpha_4$ |

*(Los signos negativos vienen de $\mathbf F_{23} = -\mathbf F_{32}$ y
$\mathbf F_{34} = -\mathbf F_{43}$.)*

Recuerda que en 2D, $\mathbf r\times\mathbf F = r_xF_y - r_yF_x$.

---

## 4. Ejemplo maestro completo

Mismo mecanismo de siempre, ahora con propiedades másicas.

### Datos

**Geometría** (en **metros** — cambiamos de unidades para que las fuerzas salgan en N):

$$a = 0.040,\quad b = 0.120,\quad c = 0.080,\quad d = 0.100\ \text{m}$$
$$\theta_2 = 60°,\quad \omega_2 = 10\ \text{rad/s},\quad \alpha_2 = 0$$

**Masas:** los tres eslabones son **barras delgadas uniformes**, así que
$G_i$ está en el punto medio e $I_G = \frac{1}{12}mL^2$.

| Eslabón | $m$ [kg] | $L$ [m] | $I_G = \frac{1}{12}mL^2$ [kg·m²] |
|---|---|---|---|
| 2 (manivela) | 0.20 | 0.040 | $2.6667\times10^{-5}$ |
| 3 (acoplador) | 0.60 | 0.120 | $7.2000\times10^{-4}$ |
| 4 (balancín) | 0.40 | 0.080 | $2.1333\times10^{-4}$ |

**Carga externa:** par resistente $T_4 = -20$ N·m sobre el eslabón 4 (negativo =
se opone al giro CCW).

**Se desprecia la gravedad** (típico en estos problemas; si la incluyeras, agregas
$-m_ig\hat\jmath$ a cada ecuación de $\sum F_y$).

### Paso 1 — Cinemática (de los caps. 02-04)

$$\theta_3 = 18.376°,\quad \theta_4 = 64.943°,\quad \omega_3 = -0.3956,\quad \omega_4 = 4.5735$$
$$\alpha_3 = 26.677\ \text{rad/s}^2,\quad \alpha_4 = 31.990\ \text{rad/s}^2$$

### Paso 2 — Centros de masa

$$A = (0.020000,\ 0.034641)\ \text{m} \qquad B = (0.133881,\ 0.072471)\ \text{m}$$
$$G_2 = \tfrac{O_2 + A}{2} = (0.010000,\ 0.017321)$$
$$G_3 = \tfrac{A + B}{2} = (0.076940,\ 0.053556)$$
$$G_4 = \tfrac{O_4 + B}{2} = (0.116940,\ 0.036236)$$

### Paso 3 — Aceleraciones de los centros de masa

**$G_2$** (gira alrededor de $O_2$, $\alpha_2 = 0$):
$$\mathbf a_{G_2} = -\omega_2^2\,\mathbf r_{G_2/O_2} = -100(0.010000,\ 0.017321) = (-1.0000,\ -1.7321)\ \text{m/s}^2$$

**$G_3$** (usar $A$ como referencia). Con $\mathbf r_{G_3/A} = (0.056940,\ 0.018915)$:
$$\mathbf a_{G_3} = \underbrace{(-2.0000,\ -3.4641)}_{\mathbf a_A} + \underbrace{26.677(-0.018915,\ 0.056940)}_{\boldsymbol\alpha_3\times\mathbf r} - \underbrace{0.15646(0.056940,\ 0.018915)}_{\omega_3^2\mathbf r}$$
$$= (-2.0000,\ -3.4641) + (-0.5046,\ 1.5190) + (-0.0089,\ -0.0030) = (-2.5135,\ -1.9481)\ \text{m/s}^2$$

**$G_4$** (gira alrededor de $O_4$). Con $\mathbf r_{G_4/O_4} = (0.016940,\ 0.036236)$:
$$\mathbf a_{G_4} = 31.990(-0.036236,\ 0.016940) - 20.9168(0.016940,\ 0.036236)$$
$$= (-1.1592,\ 0.5419) + (-0.3543,\ -0.7579) = (-1.5135,\ -0.2160)\ \text{m/s}^2$$

| | $\lvert \mathbf a_G\rvert $ [m/s²] |
|---|---|
| $G_2$ | 2.000 |
| $G_3$ | 3.180 |
| $G_4$ | 1.529 |

### Paso 4 — Resolver el sistema 9×9

Resultados (verificados numéricamente):

| Incógnita | Valor |
|---|---|
| $\mathbf F_{12}$ | $(-328.773,\ -109.998)$ N, $\ \lvert F_{12}\rvert  = 346.69$ N |
| $\mathbf F_{32}$ | $(328.573,\ 109.652)$ N, $\ \lvert F_{32}\rvert  = 346.39$ N |
| $\mathbf F_{43}$ | $(327.065,\ 108.483)$ N, $\ \lvert F_{43}\rvert  = 344.59$ N |
| $\mathbf F_{14}$ | $(326.460,\ 108.396)$ N, $\ \lvert F_{14}\rvert  = 343.98$ N |
| $T_{12}$ | $\boxed{9.189\ \text{N·m}}$ |

### Paso 5 — Verificaciones

**(a) Comparación con el resultado estático:**

$$T_{12,\text{estático}} = 9.1470\ \text{N·m} \qquad T_{12,\text{dinámico}} = 9.1891\ \text{N·m}$$

**La inercia agregó solo 0.042 N·m (0.46%).** A 10 rad/s (95 rpm) con eslabones tan
ligeros, **el análisis estático habría bastado**. Esto justifica el criterio de la
§1. *(En la [sección 5](#5-el-efecto-de-la-velocidad) verás qué pasa a 955 rpm.)*

**(b) Balance de potencia** — la mejor verificación disponible:

$$\underbrace{T_{12}\,\omega_2 + T_4\,\omega_4}_{\text{potencia neta que entra}} = \underbrace{\frac{d}{dt}\left(\text{Energía cinética}\right)}_{\sum\left(m_i\,\mathbf v_{G_i}\!\cdot\mathbf a_{G_i} + I_{G_i}\omega_i\alpha_i\right)}$$

$$9.1891(10) + (-20)(4.5735) = 91.891 - 91.470 = 0.4209\ \text{W}$$
$$\sum\left(m_i\,\mathbf v_{G_i}\!\cdot\mathbf a_{G_i} + I_{G_i}\omega_i\alpha_i\right) = 0.4209\ \text{W}$$

**Diferencia: $6\times10^{-15}$ W.** ✓ El resultado es exacto.

> **Usa siempre esta verificación.** Es independiente de todo el sistema 9×9: si
> cuadra, tu solución es correcta. Si no cuadra, tienes un error de signo en algún
> DCL.

**(c) Chequeo del acoplador casi-dos-fuerzas:** nota que
$\mathbf F_{32} \approx \mathbf F_{43}$ (346.39 vs 344.59 N, 0.5% de diferencia).
Correcto: el acoplador es *casi* un miembro de dos fuerzas — la pequeña diferencia
**es** su fuerza de inercia $m_3\mathbf a_{G_3} = 0.6(3.180) = 1.91$ N.

$$|F_{32}| - |F_{43}| = 346.39 - 344.59 = 1.80\ \text{N} \approx 1.91\ \text{N}\ \checkmark$$

---

## 5. El efecto de la velocidad

Repitamos **exactamente el mismo problema** subiendo la velocidad de
$\omega_2 = 10$ a $\omega_2 = 100$ rad/s (de 95 a 955 rpm), sin cambiar nada más:

| Cantidad | $\omega_2 = 10$ rad/s | $\omega_2 = 100$ rad/s | Factor |
|---|---|---|---|
| $\lvert \mathbf F_{12}\rvert $ | 346.7 N | 591.0 N | 1.70× |
| $\lvert \mathbf F_{32}\rvert $ | 346.4 N | 558.4 N | 1.61× |
| $\lvert \mathbf F_{43}\rvert $ | 344.6 N | 376.7 N | 1.09× |
| $T_{12}$ | 9.189 N·m | **13.356 N·m** | **1.46×** |
| $T_{12}$ estático | 9.147 N·m | 9.147 N·m | 1.00× |
| **Fuerza de sacudimiento** | **2.81 N** | **281.38 N** | **100×** |

### Tres lecciones de esta tabla

**1. El par del motor sube 46%** aunque la carga útil no cambió. Ese exceso se gasta
**acelerando y frenando los propios eslabones** en cada ciclo. Si dimensionas el
motor con el análisis estático, se te quema.

**2. La fuerza de sacudimiento se multiplicó por exactamente 100 = $10^2$.** Escala
como $\omega^2$, tal como predice $F = m\,r\,\omega^2$. **Al doble de rpm, cuatro
veces la vibración.**

**3. La fuerza de sacudimiento es 100% inercial en este caso.** El par de carga
$T_4$ es un par puro (sin fuerza externa neta), así que las reacciones estáticas del
bastidor se cancelan entre sí. Todo lo que sacude la máquina viene de la inercia de
los eslabones — que es exactamente lo que el balanceo puede eliminar (§8).

> **Consecuencia de diseño en Mecatrónica:** en una máquina rápida, la inercia de los
> propios eslabones domina sobre la carga útil. Por eso los robots delta usan
> acopladores de fibra de carbono y motores en la base: **cada gramo que quitas del
> eslabón móvil vale mucho más que un motor más grande.**

---

## 6. Método de D'Alembert

Es una **reformulación** del método newtoniano que permite usar herramientas de
estática.

### La idea

Reescribe $\sum\mathbf F = m\mathbf a_G$ como:

$$\sum\mathbf F + \underbrace{(-m\,\mathbf a_G)}_{\text{"fuerza de inercia"}} = 0$$
$$\sum M_G + \underbrace{(-I_G\,\alpha)}_{\text{"par de inercia"}} = 0$$

Si **agregas al DCL** una fuerza ficticia $-m\mathbf a_G$ aplicada en $G$, y un par
ficticio $-I_G\alpha$, el problema **parece estático** y se resuelve con las mismas
técnicas (incluido el método gráfico de tres fuerzas concurrentes).

```
        DCL con D'Alembert:
        
                  ●  ← F32 (real)
                 ╱
               G ●━━━━━► −m·a_G  (fuerza de inercia, sentido OPUESTO a a_G)
               ╱      ↺ −I_G·α   (par de inercia, sentido OPUESTO a α)
              ●  ← F12 (real)
              
        Ahora: ΣF = 0 y ΣM = 0 como si fuera estatica
```

### ⚠️ La trampa

**La fuerza de inercia apunta en sentido OPUESTO a la aceleración.** Es el error
número uno de este método. Si $\mathbf a_G$ apunta hacia arriba, la fuerza de
inercia apunta hacia abajo.

Piénsalo con la intuición del auto: cuando aceleras hacia adelante, "sientes" que
te empujan hacia atrás. Esa sensación **es** la fuerza de inercia de D'Alembert.

### ¿Cuál método usar?

| | Newton–Euler | D'Alembert |
|---|---|---|
| Resolver a mano un eslabón | Igual | Igual |
| Método **gráfico** | ❌ Torpe | ✅ Excelente |
| Programar | ✅ Directo | ⚠️ Innecesario |
| Riesgo de error de signo | Bajo | **Alto** |

**Mi recomendación:** usa Newton–Euler. D'Alembert solo si tu profesor lo pide o si
resuelves gráficamente.

---

## 7. Modelo dinámicamente equivalente

Truco clásico: **sustituir un eslabón por dos masas puntuales** unidas por una barra
sin masa, de modo que la dinámica sea idéntica.

```
     ANTES:  eslabon real           DESPUES:  dos masas puntuales
     
     A ●━━━━━━●G━━━━━━● B           A ●━━━━━━●━━━━━━● B
       ┊  l₁  ┊  l₂   ┊              m₁      G      m₂
       ┊      ┊       ┊                 (barra sin masa)
       m, I_G
```

### Las tres condiciones

$$\boxed{
\begin{aligned}
m_1 + m_2 &= m &&\text{(misma masa total)}\\
m_1 l_1 &= m_2 l_2 &&\text{(mismo centro de masa)}\\
m_1 l_1^2 + m_2 l_2^2 &= I_G &&\text{(mismo momento de inercia)}
\end{aligned}}$$

**Tres ecuaciones, cuatro incógnitas** ($m_1, m_2, l_1, l_2$) → **un grado de
libertad**: puedes elegir libremente una, típicamente $l_1$ (poner una masa en un
pasador concreto).

Dadas $l_1$ y las propiedades, las otras salen de:
$$l_2 = \frac{I_G}{m\,l_1}, \qquad m_1 = \frac{m\,l_2}{l_1+l_2}, \qquad m_2 = \frac{m\,l_1}{l_1+l_2}$$

### Aplicación clásica: la biela de un motor

Se sustituye la biela por dos masas: una en el **muñón del cigüeñal** (que rota) y
otra en el **perno del pistón** (que se traslada). Así se separa limpiamente la masa
"rotatoria" (balanceable con contrapesos) de la "alternativa" (que no lo es
completamente).

**Aproximación de taller (2 condiciones en vez de 3):** poner las masas exactamente
en los dos pasadores. Entonces la tercera condición **no se cumple exactamente** y
queda un par de inercia residual $\Delta I\alpha$ que se desprecia. Para bielas
reales el error es <10% y todos los libros de motores lo usan.

---

## 8. Fuerza de sacudimiento y balanceo

### Fuerza de sacudimiento (*shaking force*)

$$\boxed{\ \mathbf F_s = -\sum_i m_i\,\mathbf a_{G_i}\ }$$

Es la **resultante de todas las fuerzas que el mecanismo transmite al bastidor**.
Equivalentemente, $\mathbf F_s = -(\mathbf F_{12} + \mathbf F_{14})$ para el cuatro
barras.

**Es la que hace que la máquina brinque, que los tornillos de anclaje se aflojen y
que el operador se queje del ruido.**

### En el ejemplo maestro

| $\omega_2$ | $\mathbf F_s$ | $\lvert \mathbf F_s\rvert $ | Dirección |
|---|---|---|---|
| 10 rad/s | $(2.314,\ 1.602)$ N | 2.81 N | 34.70° |
| 100 rad/s | $(231.35,\ 160.17)$ N | 281.38 N | 34.70° |

**Misma dirección, magnitud ×100.** La dirección no cambia porque toda la fuerza es
inercial y todos los términos escalan igual con $\omega^2$.

### Par de sacudimiento (*shaking moment*)

$$M_s = -\left(\sum_i I_{G_i}\alpha_i + \sum_i \mathbf r_{G_i}\times m_i\mathbf a_{G_i}\right) + T_{12}$$

Es el par neto que el mecanismo transmite al bastidor. Hace que la máquina quiera
**girar** sobre su base.

### Balanceo de rotores

Antes de balancear mecanismos, hay que entender el caso simple: un eje con masas.

| Tipo | Condición | Planos de corrección |
|---|---|---|
| **Estático** (de un plano) | $\sum m_i\mathbf r_i = 0$ | 1 |
| **Dinámico** (de dos planos) | $\sum m_i\mathbf r_i = 0$ **y** $\sum m_i\mathbf r_i z_i = 0$ | 2 |

Un rotor balanceado **estáticamente** puede seguir generando un **par** de
sacudimiento (dos masas iguales opuestas en planos distintos: no hay fuerza neta,
pero sí un par que hace bambolear el eje). Por eso los cigüeñales, ventiladores y
rotores de turbina se balancean **dinámicamente** en dos planos.

### Balanceo de mecanismos: método de Berkof-Lowen

Se pueden agregar **contrapesos** en los eslabones 2 y 4 para hacer que
$\mathbf F_s = 0$ **exactamente, en todas las posiciones**.

**Condición:** hacer que el **centro de masa global del mecanismo permanezca fijo**.
Si $\mathbf r_{G,\text{total}} = \text{constante}$, entonces
$\mathbf a_{G,\text{total}} = 0$ y por tanto $\mathbf F_s = 0$. ∎

**El costo:** los contrapesos **aumentan la masa total y el momento de inercia**, lo
que aumenta el **par** requerido del motor y el **par de sacudimiento**. Es un
compromiso clásico:

> **No se puede balancear todo a la vez.** En la práctica se elimina el ~60–80% de
> la fuerza de sacudimiento, aceptando algo de par de sacudimiento y de masa extra.
> El balanceo total (fuerza + par) requiere mecanismos duplicados en espejo — que es
> exactamente por qué existen los motores bóxer y los V12.

---

## 9. Volantes de inercia

### El problema

En un motor de un cilindro, el par disponible varía enormemente durante el ciclo:
positivo en la carrera de expansión, negativo en compresión. Sin nada que lo
suavice, la velocidad angular fluctuaría de forma inaceptable.

```
   T  │      ╱╲   expansion
      │     ╱  ╲
      │    ╱    ╲
   ───┼───╱──────╲────────╱──── T_prom
      │  ╱        ╲______╱
      │ ╱  compresion
      └────────────────────────→ θ
        ├─ E+ ─┤    ├─ E− ─┤
```

### La solución

Un **volante** (disco pesado) actúa como **acumulador de energía cinética**:
absorbe energía cuando sobra par y la devuelve cuando falta.

### Coeficiente de fluctuación

$$\boxed{\ C_s = \frac{\omega_{\max} - \omega_{\min}}{\omega_{\text{prom}}}\ }$$

| Aplicación | $C_s$ típico |
|---|---|
| Trituradoras, punzonadoras | 0.20 |
| Bombas, máquinas herramienta | 0.05 |
| Motores de automóvil | 0.01–0.02 |
| Generadores de CA | 0.003 |
| Maquinaria textil / hilado | 0.0025 |

### Dimensionamiento

La energía que el volante debe almacenar es $E$ = el **área máxima acumulada** entre
la curva de par y el par promedio:

$$E = \int_{\theta_1}^{\theta_2}\left(T(\theta) - T_{\text{prom}}\right)d\theta$$

Y como $E = \frac{1}{2}I(\omega_{\max}^2 - \omega_{\min}^2) = \frac{1}{2}I(\omega_{\max}+\omega_{\min})(\omega_{\max}-\omega_{\min}) \approx I\,\omega_{\text{prom}}^2 C_s$:

$$\boxed{\ I_{\text{volante}} = \frac{E}{C_s\,\omega_{\text{prom}}^2}\ }$$

### Ejemplo

Una punzonadora requiere $E = 3500$ J por golpe, opera a 120 rpm, y se acepta
$C_s = 0.15$.

$$\omega_{\text{prom}} = \frac{2\pi(120)}{60} = 12.566\ \text{rad/s}$$
$$I = \frac{3500}{0.15\,(12.566)^2} = \frac{3500}{23.687} = \boxed{147.8\ \text{kg·m}^2}$$

Si fuera un **disco macizo** de acero ($\rho = 7850$ kg/m³) de radio $R$ y espesor $t$:
$I = \frac{1}{2}mR^2$ con $m = \rho\pi R^2 t$ → $I = \frac{1}{2}\rho\pi R^4 t$.

Con $R = 0.6$ m: $t = \frac{2I}{\rho\pi R^4} = \frac{2(147.8)}{7850\pi(0.1296)} = 0.0925$ m.
Un disco de **1.2 m de diámetro y 93 mm de espesor**, con masa $m = 2\rho\pi R^2 t \cdot \frac{1}{2}$… mejor directo:
$m = \rho\pi R^2 t = 7850\pi(0.36)(0.0925) = 821$ kg.

> **Nota de diseño:** $I \propto R^4$ para un disco de espesor fijo. **Duplicar el
> radio multiplica $I$ por 16.** Por eso los volantes se hacen grandes y delgados, o
> mejor aún con la masa concentrada en el borde (anillo, $I = mR^2$, el doble de
> eficiente que un disco de la misma masa). El límite es el **esfuerzo centrífugo**
> — lo verás en Diseño de elementos de máquinas.

---

## 10. Código en Python

```python
import numpy as np

def analisis_dinamico_4barras(a, b, c, d, th2, w2, al2,
                              m, IG, T4=0.0, rama='abierta'):
    """
    Analisis dinamico completo de un cuatro barras con barras uniformes.

    m  = (m2, m3, m4)   [kg]
    IG = (I2, I3, I4)   [kg m^2] respecto a cada centro de masa
    T4 = par externo sobre el eslabon 4 [N m]

    Devuelve el vector de incognitas y la verificacion de potencia.
    """
    m2, m3, m4 = m
    I2, I3, I4 = IG

    # --- 1. Cinematica (caps. 02-04) ---
    r = cuatro_barras_completo(a, b, c, d, th2, w2, al2, rama)
    th3, th4 = r['th3'], r['th4']
    w3, w4, al3, al4 = r['w3'], r['w4'], r['al3'], r['al4']

    O2 = np.array([0., 0.]);  O4 = np.array([d, 0.])
    A  = np.array([a*np.cos(th2), a*np.sin(th2)])
    B  = O4 + c*np.array([np.cos(th4), np.sin(th4)])
    G2, G3, G4 = (O2+A)/2, (A+B)/2, (O4+B)/2

    def acel(w, al, rv):
        """alpha x r - w^2 r  (para 2D con alpha = al*k)"""
        return al*np.array([-rv[1], rv[0]]) - w**2*rv

    aA  = acel(w2, al2, A - O2)
    aG2 = acel(w2, al2, G2 - O2)
    aG3 = aA + acel(w3, al3, G3 - A)
    aG4 = acel(w4, al4, G4 - O4)

    # --- 2. Sistema 9x9 ---
    # x = [F12x,F12y, F32x,F32y, F43x,F43y, F14x,F14y, T12]
    M   = np.zeros((9, 9))
    rhs = np.zeros(9)
    cr  = lambda rv, s: (-s*rv[1], s*rv[0])   # coefs de r x F  ->  (para Fx, para Fy)

    # eslabon 2
    M[0, 0] = M[0, 2] = 1.0;  rhs[0] = m2*aG2[0]
    M[1, 1] = M[1, 3] = 1.0;  rhs[1] = m2*aG2[1]
    M[2, 0], M[2, 1] = cr(O2-G2, +1)
    M[2, 2], M[2, 3] = cr(A -G2, +1)
    M[2, 8] = 1.0;            rhs[2] = I2*al2

    # eslabon 3   (F23 = -F32)
    M[3, 2], M[3, 4] = -1.0, 1.0;  rhs[3] = m3*aG3[0]
    M[4, 3], M[4, 5] = -1.0, 1.0;  rhs[4] = m3*aG3[1]
    M[5, 2], M[5, 3] = cr(A-G3, -1)
    M[5, 4], M[5, 5] = cr(B-G3, +1);  rhs[5] = I3*al3

    # eslabon 4   (F34 = -F43)
    M[6, 4], M[6, 6] = -1.0, 1.0;  rhs[6] = m4*aG4[0]
    M[7, 5], M[7, 7] = -1.0, 1.0;  rhs[7] = m4*aG4[1]
    M[8, 4], M[8, 5] = cr(B -G4, -1)
    M[8, 6], M[8, 7] = cr(O4-G4, +1);  rhs[8] = I4*al4 - T4

    x = np.linalg.solve(M, rhs)
    T12 = x[8]

    # --- 3. Fuerza de sacudimiento ---
    Fs = -(x[0:2] + x[6:8])

    # --- 4. Verificacion por balance de potencia ---
    vA  = w2*np.array([-A[1], A[0]])
    vG2 = w2*np.array([-G2[1], G2[0]])
    vG3 = vA + w3*np.array([-(G3-A)[1], (G3-A)[0]])
    vG4 = w4*np.array([-(G4-O4)[1], (G4-O4)[0]])
    dKE = (m2*vG2@aG2 + I2*w2*al2 +
           m3*vG3@aG3 + I3*w3*al3 +
           m4*vG4@aG4 + I4*w4*al4)
    P_in = T12*w2 + T4*w4

    return dict(x=x, T12=T12, Fs=Fs, potencia=P_in, dKE=dKE, error=P_in-dKE)


# --- Ejemplo maestro (en METROS para que las fuerzas salgan en N) ---
a, b, c, d = 0.040, 0.120, 0.080, 0.100
m  = (0.20, 0.60, 0.40)
IG = (m[0]*a**2/12, m[1]*b**2/12, m[2]*c**2/12)

for w2 in (10., 100.):
    r = analisis_dinamico_4barras(a, b, c, d, np.radians(60.), w2, 0., m, IG, T4=-20.)
    print(f"w2 = {w2:5.0f} rad/s : T12 = {r['T12']:8.4f} N m   "
          f"|Fs| = {np.linalg.norm(r['Fs']):8.2f} N   "
          f"error potencia = {r['error']:.2e} W")

# w2 =    10 rad/s : T12 =   9.1891 N m   |Fs| =     2.81 N   error potencia = -6.33e-15 W
# w2 =   100 rad/s : T12 =  13.3564 N m   |Fs| =   281.38 N   error potencia =  1.14e-13 W
```

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | Tomar momentos respecto a un punto que no es $G$ y usar $I_G\alpha$ | Usa $G$, o agrega el término $m\,\mathbf r_{G/O}\times\mathbf a_G$ |
| 2 | Fuerza de inercia de D'Alembert en el **mismo** sentido que $\mathbf a_G$ | Va en sentido **opuesto** |
| 3 | Usar $I_O$ en vez de $I_G$ | Ojo con el teorema de ejes paralelos |
| 4 | Olvidar $\mathbf F_{ij} = -\mathbf F_{ji}$ | Los signos en las ecuaciones 4–9 |
| 5 | Mezclar mm con N | Trabaja en **metros** para fuerzas en N |
| 6 | Suponer que el acoplador es de dos fuerzas cuando hay inercia | Solo vale en el caso **estático** |
| 7 | Dimensionar el motor con el análisis estático a alta rpm | Ver la §5: 46% de diferencia |
| 8 | Creer que el balanceo estático elimina la vibración | Puede quedar un **par** de sacudimiento |
| 9 | Usar $C_s$ y $\omega$ en unidades inconsistentes | $\omega$ en rad/s, $E$ en J → $I$ en kg·m² |

---

## Problemas

### P5.1
En el ejemplo maestro a $\omega_2 = 10$ rad/s, ¿qué potencia entrega el motor y cuál
es la eficiencia instantánea de transmisión?

<details><summary>Solución</summary>

$$P_{\text{ent}} = T_{12}\,\omega_2 = 9.1891(10) = 91.891\ \text{W}$$
$$P_{\text{sal}} = |T_4\,\omega_4| = 20(4.5735) = 91.470\ \text{W}$$
$$\eta_{\text{inst}} = \frac{91.470}{91.891} = 0.99542 = \boxed{99.54\%}$$

El 0.46% "perdido" **no es fricción** (el modelo es ideal): es potencia que se está
almacenando como energía cinética en los eslabones que aceleran. En otra parte del
ciclo esa energía se devuelve y la "eficiencia" instantánea sería >100%. **Promediada
sobre un ciclo completo, es exactamente 100%.**
</details>

### P5.2
Un rotor de 5 kg tiene su centro de masa desplazado 0.2 mm del eje. Gira a 3600 rpm.
Calcula la fuerza de sacudimiento.

<details><summary>Solución</summary>

$$\omega = \frac{2\pi(3600)}{60} = 376.99\ \text{rad/s}$$
$$F_s = m\,e\,\omega^2 = 5(0.0002)(376.99)^2 = 5(0.0002)(142{,}122) = \boxed{142.1\ \text{N}}$$

**Contexto:** el peso del rotor es $5(9.81) = 49$ N. **La fuerza de desbalanceo es
casi 3 veces su propio peso**, y gira a 60 Hz. Con solo 0.2 mm de excentricidad —
menos que el grosor de dos hojas de papel.

Por eso los rotores se balancean con tolerancias de **gramo·milímetro** y por eso
existen las normas ISO 1940 de calidad de balanceo. Y por eso una llanta de auto
desbalanceada 10 g te sacude el volante a 100 km/h.
</details>

### P5.3
Una prensa requiere 8000 J por ciclo, opera a 90 rpm, y el volante debe mantener
$C_s = 0.10$. Se usa un **anillo** de acero de radio medio 0.5 m. ¿Qué masa necesita?

<details><summary>Solución</summary>

$$\omega_{\text{prom}} = \frac{2\pi(90)}{60} = 9.4248\ \text{rad/s}$$
$$I = \frac{E}{C_s\omega^2} = \frac{8000}{0.10(88.827)} = \frac{8000}{8.8827} = 900.6\ \text{kg·m}^2$$

Para un anillo delgado, $I = mR^2$:
$$m = \frac{900.6}{0.5^2} = \frac{900.6}{0.25} = \boxed{3602\ \text{kg}}$$

Con un **disco macizo** del mismo radio ($I = \frac12 mR^2$) harían falta 7205 kg —
**el doble**. De ahí que los volantes reales sean anillos con rayos, no discos.

Alternativa mejor: **subir el radio**. Con $R = 1.0$ m (anillo):
$m = 900.6/1.0 = 900.6$ kg, **cuatro veces menos masa**. $I \propto R^2$ manda.
</details>

### P5.4
Una barra uniforme de 0.6 m y 4 kg debe representarse con dos masas puntuales, una
de ellas en un extremo. Encuentra $m_1$, $m_2$ y $l_2$.

<details><summary>Solución</summary>

$G$ está en el centro, así que $l_1 = 0.3$ m (del centro al extremo).
$I_G = \frac{1}{12}(4)(0.6)^2 = 0.12$ kg·m²

$$l_2 = \frac{I_G}{m\,l_1} = \frac{0.12}{4(0.3)} = \boxed{0.1\ \text{m}}$$
$$m_1 = \frac{m\,l_2}{l_1+l_2} = \frac{4(0.1)}{0.4} = \boxed{1\ \text{kg}}$$
$$m_2 = \frac{m\,l_1}{l_1+l_2} = \frac{4(0.3)}{0.4} = \boxed{3\ \text{kg}}$$

**Verificación de las tres condiciones:**
- $m_1+m_2 = 1+3 = 4$ ✓
- $m_1l_1 = 1(0.3) = 0.3$; $m_2l_2 = 3(0.1) = 0.3$ ✓
- $m_1l_1^2 + m_2l_2^2 = 1(0.09) + 3(0.01) = 0.09+0.03 = 0.12 = I_G$ ✓

Nota que la segunda masa **no** queda en el otro extremo, sino a solo 0.1 m del
centro. Ese es el punto: el modelo equivalente exacto raramente cae en los pasadores.
</details>

### P5.5
En el ejemplo maestro, ¿a qué $\omega_2$ el par de inercia igualaría al par estático
(es decir, $T_{12}$ sería el doble del estático)?

<details><summary>Solución</summary>

El exceso de par sobre el estático escala como $\omega_2^2$. De los datos:

- $\omega_2 = 10$: exceso $= 9.1891 - 9.1470 = 0.0421$ N·m
- $\omega_2 = 100$: exceso $= 13.3564 - 9.1470 = 4.2094$ N·m

**Verificación del escalamiento:** $4.2094/0.0421 = 99.99 \approx 100 = (100/10)^2$ ✓

Queremos exceso $= 9.1470$ N·m:
$$\left(\frac{\omega_2}{10}\right)^2 = \frac{9.1470}{0.0421} = 217.3 \Rightarrow \frac{\omega_2}{10} = 14.74$$
$$\omega_2 = \boxed{147.4\ \text{rad/s} = 1408\ \text{rpm}}$$

**Interpretación:** por debajo de ~1400 rpm este mecanismo está dominado por la
carga; por encima, por su propia inercia. Ese número es la frontera de diseño entre
"máquina lenta" y "máquina rápida" **para este mecanismo específico**.
</details>

---

**Anterior:** [04 — Análisis de aceleración](04-aceleracion.md) · **Siguiente:** [06 — Levas](06-levas.md)
