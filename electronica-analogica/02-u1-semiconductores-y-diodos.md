# 02 · Unidad 1 — Dispositivos semiconductores y diodos

**Competencia oficial:** *Identificar las características de los materiales
semiconductores y su aplicación en la fabricación de componentes electrónicos.
Analiza las características de los diodos utilizando las hojas de datos.*

**Contenido**
1. [Materiales semiconductores](#1-materiales-semiconductores-tema-11)
2. [La unión PN](#2-la-unión-pn-el-corazón-de-todo)
3. [Polarización directa e inversa](#3-polarización-directa-e-inversa)
4. [La ecuación del diodo y su curva](#4-la-ecuación-del-diodo-shockley)
5. [Características generales del diodo](#5-características-generales-tema-121)
6. [Modelos del diodo](#6-los-tres-modelos-del-diodo)
7. [Recta de carga y punto Q](#7-recta-de-carga-y-punto-q)
8. [Cómo analizar cualquier circuito con diodos](#8-método-para-analizar-cualquier-circuito-con-diodos)
9. [Tipos de diodos](#9-tipos-de-diodos-tema-122)
10. [Circuitos recortadores y sujetadores](#10-recortadores-clippers-y-sujetadores-clampers)
11. [Multiplicadores de voltaje](#11-multiplicadores-de-voltaje)
12. [Hojas de datos y pruebas](#12-hojas-de-datos-y-pruebas-eléctricas-tema-13)
13. [Resumen y autoevaluación](#13-resumen-de-la-unidad-1)

---

## 1. Materiales semiconductores (tema 1.1)

### 1.1 Por qué el silicio

De **Química** (1º) recuerdas la tabla periódica y el enlace covalente. De
**Ciencia e ingeniería de materiales** (2º), la estructura cristalina y las
bandas de energía. Aquí se juntan las dos cosas.

Un material se clasifica eléctricamente por el **ancho de su banda prohibida**
($E_g$, *band gap*): la energía que hay que darle a un electrón de la banda de
valencia (donde está atrapado formando enlaces) para llevarlo a la banda de
conducción (donde puede moverse y conducir corriente).

```
   Energía
      ↑     ┌──────────┐   ┌──────────┐   ┌──────────┐
            │Conducción│   │Conducción│   │Conducción│
            └──────────┘   └────┬─────┘   └────┬─────┘
             ▓▓ se traslapan     │ Eg≈1.1 eV    │ Eg > 5 eV
            ┌──────────┐        │              │
            │ Valencia │   ┌────┴─────┐   ┌────┴─────┐
            └──────────┘   │ Valencia │   │ Valencia │
                           └──────────┘   └──────────┘
            CONDUCTOR      SEMICONDUCTOR   AISLANTE
```

| Material | $E_g$ (eV) a 300 K | Comportamiento |
|---|---|---|
| Germanio (Ge) | 0.67 | Semiconductor, se usó primero, muy sensible a la temperatura |
| **Silicio (Si)** | **1.12** | **El estándar de la industria** |
| Arseniuro de galio (GaAs) | 1.43 | Rápido, se usa en RF y optoelectrónica |
| Carburo de silicio (SiC) | 3.2 | Alta potencia y alta temperatura |
| Diamante / SiO₂ | > 5 | Aislante |

**El silicio ganó por cuatro razones prácticas** (no porque sea el mejor
semiconductor):
1. Es el segundo elemento más abundante de la corteza terrestre (arena).
2. Su óxido nativo, el SiO₂, es un aislante excelente y crece solo al calentarlo
   en oxígeno. Ningún otro semiconductor tiene eso, y es lo que hace posible el
   MOSFET y todos los circuitos integrados.
3. Aguanta hasta ~150 °C de temperatura de unión (el Ge se descontrola a 75 °C).
4. Se puede purificar a niveles de 1 impureza por cada 10¹⁰ átomos.

### 1.2 Semiconductor intrínseco (tema 1.1.1)

**Intrínseco = puro**, sin impurezas añadidas.

El silicio es del **grupo IV**: tiene 4 electrones de valencia. En el cristal,
cada átomo comparte sus 4 electrones con 4 vecinos formando **enlaces
covalentes**. Con todos los enlaces completos, a 0 K no hay portadores libres:
el Si puro sería un aislante perfecto.

```
        Si        Si        Si
          \      /  \      /
           ●────●    ●────●        ● = par de electrones
          /      \  /      \           compartido (enlace covalente)
        Si ─────── Si ────── Si
          \      /  \      /
           ●────●    ●────●
          /      \  /      \
        Si        Si        Si
```

A temperatura ambiente, la agitación térmica rompe algunos enlaces. Cada ruptura
crea **dos** portadores:
- un **electrón libre** (carga −q), que se va a la banda de conducción;
- un **hueco** (carga +q), que es el enlace vacío que dejó.

> **¿Qué es realmente un hueco?** No es una partícula. Es la *ausencia* de un
> electrón en un enlace. Cuando un electrón vecino salta a llenarlo, el hueco
> "se mueve" a donde estaba ese electrón. Es igual que la fila de asientos en
> el cine: si todos se recorren un lugar hacia el asiento vacío, el **hueco**
> se desplaza en dirección contraria. Matemáticamente conviene tratarlo como una
> partícula de carga positiva, y funciona.

En material intrínseco, por cada electrón libre hay exactamente un hueco:

$$n_i = p_i \qquad\text{y}\qquad n\,p = n_i^2$$

Para el Si a 300 K, $n_i \approx 1.5\times10^{10}$ portadores/cm³. Comparado con
la densidad atómica del Si ($5\times10^{22}$ átomos/cm³), es **1 portador por
cada 3 billones de átomos**. Por eso el Si puro casi no conduce.

**Efecto de la temperatura (importantísimo):** al subir $T$, se rompen más
enlaces, $n_i$ crece exponencialmente y la resistencia **baja**. El
semiconductor tiene **coeficiente térmico negativo de resistencia**, al revés
que un metal. Ésta es la causa raíz de casi todos los problemas térmicos del
curso, incluida la **deriva térmica** del punto Q del transistor y el
**embalamiento térmico** (*thermal runaway*).

### 1.3 Semiconductor extrínseco: dopado (tema 1.1.2)

**Dopar** = añadir impurezas controladas (1 átomo por cada 10⁶–10⁸ de Si) para
aumentar deliberadamente un tipo de portador.

#### Tipo N (tema 1.1.2.1) — impureza donadora

Se añade un elemento del **grupo V** (5 electrones de valencia): **fósforo (P)**,
**arsénico (As)** o antimonio (Sb).

Cuatro de sus electrones forman enlaces con los Si vecinos. **El quinto sobra**,
queda débilmente ligado y a temperatura ambiente se libera sin dejar hueco.

```
        Si        Si        Si
          \      /  \      /
           ●────●    ●────●
          /      \  /      \
        Si ─────── P ────── Si      ← el P aporta 5 e⁻
          \      /  \  ⁵ᵉ  \
           ●────●    ●───(e⁻) ← electrón libre "extra"
```

- **Portadores mayoritarios: electrones.** $n \approx N_D$ (concentración de donadores).
- **Portadores minoritarios: huecos.** $p = n_i^2/N_D$, poquísimos.
- El material **sigue siendo eléctricamente neutro**: el átomo de P conserva su
  protón extra en el núcleo. Sólo hay más portadores móviles negativos.
- Se le llama "tipo N" por *negativo*, refiriéndose al signo del portador
  mayoritario.

#### Tipo P (tema 1.1.2.2) — impureza aceptora

Se añade un elemento del **grupo III** (3 electrones de valencia): **boro (B)**,
galio o indio.

Sólo puede formar 3 enlaces; el cuarto queda incompleto: **un hueco**.

```
        Si        Si        Si
          \      /  \      /
           ●────●    ●────●
          /      \  /      \
        Si ─────── B ────── Si      ← el B sólo aporta 3 e⁻
          \      /  \      /
           ●────●    ○────●          ○ = HUECO (enlace incompleto)
```

- **Portadores mayoritarios: huecos.** $p \approx N_A$.
- **Portadores minoritarios: electrones.** $n = n_i^2/N_A$.
- También es eléctricamente neutro.

| | Tipo N | Tipo P |
|---|---|---|
| Impureza | Grupo V (P, As, Sb) | Grupo III (B, Ga, In) |
| Se llama | Donadora | Aceptora |
| Mayoritarios | Electrones | Huecos |
| Minoritarios | Huecos | Electrones |
| Ion fijo que queda | Positivo (+) | Negativo (−) |
| Carga neta del material | **Cero** | **Cero** |

> **Confusión clásica de examen:** "el material tipo N tiene carga negativa".
> **Falso.** Tiene *portadores* mayoritariamente negativos, pero es neutro. La
> carga sólo aparece en la zona de deplexión de la unión, donde los portadores
> se van y dejan iones fijos descubiertos.

### 1.4 Corriente en un semiconductor: arrastre y difusión

Dos mecanismos, y ambos importan:

- **Arrastre (drift):** un campo eléctrico externo empuja a los portadores.
  $J_{drift} = q(n\mu_n + p\mu_p)E$. Es lo mismo que la ley de Ohm.
  (Aquí entra **Electromagnetismo**: $E = -\nabla V$.)
- **Difusión:** los portadores se mueven espontáneamente de donde hay muchos a
  donde hay pocos, igual que una gota de tinta en agua. $J_{dif} = qD_n\frac{dn}{dx}$.
  **No hay analogía en circuitos lineales**, y es lo que hace funcionar la unión
  PN y el transistor bipolar.

### 1.5 Fabricación (contexto de Procesos de fabricación, 3º)

1. **Arena (SiO₂) → Si metalúrgico** (98 %) en horno de arco.
2. **Purificación** a Si de grado electrónico (99.9999999 %).
3. **Crecimiento de cristal** por el método de Czochralski: se saca un lingote
   monocristalino de un baño fundido con una semilla que gira.
4. **Rebanado** en obleas (*wafers*) de 200–300 mm y pulido.
5. **Dopado** por difusión térmica o **implantación iónica**.
6. **Fotolitografía**: se define el patrón con luz UV a través de máscaras.
7. **Metalización**, prueba, corte en dados y **encapsulado**.

---

## 2. La unión PN: el corazón de todo

Junta un cristal tipo P con uno tipo N (no pegados: fabricados en un mismo
cristal). Pasa lo siguiente, **espontáneamente y sin batería**:

**Paso 1 — Difusión.** Del lado N sobran electrones; del lado P sobran huecos.
Por difusión, los electrones cruzan hacia P y los huecos hacia N.

**Paso 2 — Recombinación.** Al cruzar, se recombinan y desaparecen como
portadores libres.

**Paso 3 — Aparecen iones fijos descubiertos.** El átomo donador que perdió su
electrón queda como **ion positivo inmóvil** (está amarrado a la red cristalina);
el aceptor que se quedó con un electrón queda como **ion negativo inmóvil**.

**Paso 4 — Se forma un campo eléctrico.** Esos iones crean un campo $E$ que
apunta de N hacia P, y ese campo **se opone** a que sigan cruzando más
portadores.

**Paso 5 — Equilibrio.** El proceso se detiene solo cuando el campo es
suficiente para frenar la difusión.

```
        P                      N
   ○ ○ ○ │ ⊖ ⊖ ⊖ │ ⊕ ⊕ ⊕ │ ● ● ●
   ○ ○ ○ │ ⊖ ⊖ ⊖ │ ⊕ ⊕ ⊕ │ ● ● ●
   huecos│ iones   iones  │electrones
   libres│  (−)     (+)   │ libres
         └───────┬────────┘
            ZONA DE DEPLEXIÓN
         (sin portadores libres,
          se comporta como aislante)
                 →  E  ←
         V_barrera ≈ 0.7 V (Si)
```

**La zona de deplexión** (o de agotamiento, *depletion region*, o zona de carga
espacial) es la región vaciada de portadores libres. Es fundamental que entiendas
tres cosas de ella:

1. **Es un aislante** (no hay portadores móviles), rodeado de dos regiones
   conductoras (P y N). Eso es literalmente un **capacitor**: por eso el diodo
   tiene **capacitancia de unión** $C_j$, y por eso existe el diodo varicap.
2. **Su ancho es variable** y depende del voltaje aplicado. Más voltaje inverso
   → más ancha → menos capacitancia.
3. **Contiene un potencial de barrera** $V_0$, que hay que vencer para que fluya
   corriente:

$$V_0 = V_T \ln\!\left(\frac{N_A N_D}{n_i^2}\right)$$

| Material | Potencial de barrera típico |
|---|---|
| Germanio | 0.3 V |
| **Silicio** | **0.7 V** |
| GaAs (LED rojo) | ~1.8 V |
| LED azul/blanco | 3.0–3.4 V |

> **Pregunta que siempre cae:** *¿por qué no puedes medir los 0.7 V con un
> voltímetro en un diodo desconectado?* Porque en las terminales aparecen dos
> uniones metal-semiconductor con potenciales de contacto que cancelan
> exactamente la barrera. Si no fuera así, un diodo suelto sería una batería
> gratis de 0.7 V, y eso violaría la segunda ley de la termodinámica.

---

## 3. Polarización directa e inversa

### 3.1 Polarización directa (*forward bias*)

**+ de la fuente al ánodo (P), − al cátodo (N).**

El campo externo se **opone** al campo interno de la barrera. La zona de
deplexión se **estrecha**. Cuando el voltaje externo supera $V_0$, los
mayoritarios cruzan masivamente y **circula corriente grande**.

```
   ──►│──          I grande
   A     K
   (+)   (−)       V_D ≈ 0.7 V (Si)
```

**Clave:** el voltaje en el diodo **se queda anclado en ~0.7 V** casi sin
importar la corriente (por la exponencial: para subir de 1 mA a 10 mA sólo hacen
falta 60 mV más). Por eso el diodo **no** limita la corriente: **siempre**
necesita una resistencia en serie, o se destruye.

### 3.2 Polarización inversa (*reverse bias*)

**+ al cátodo (N), − al ánodo (P).**

El campo externo **refuerza** al interno. La zona de deplexión se **ensancha**.
Los mayoritarios se alejan de la unión. **No circula corriente** (salvo una fuga
mínima).

```
   ──│◄──          I ≈ 0  (sólo I_S, de nA a µA)
   A     K
   (−)   (+)       V_R = todo el voltaje de la fuente
```

### 3.3 Ruptura (*breakdown*)

Si sigues subiendo el voltaje inverso, en algún punto el diodo **conduce
bruscamente en inversa**. Hay dos mecanismos físicos distintos (tema 1.2.1.6 y
1.2.1.7):

| | **Efecto avalancha** | **Efecto Zener** |
|---|---|---|
| Ocurre a | $V_R > 6$ V aprox. | $V_R < 5$ V aprox. |
| Dopado | Ligero (zona ancha) | **Fuerte** (zona muy delgada) |
| Mecanismo | Un portador minoritario se acelera tanto que **golpea** un átomo y arranca otro electrón; ambos aceleran y golpean más: reacción en cadena | El campo es tan intenso (>10⁸ V/m) que **arranca directamente** electrones de los enlaces covalentes (ionización por campo, efecto túnel) |
| Coeficiente térmico | **Positivo** (+): $V_{BR}$ sube con $T$ | **Negativo** (−): $V_{BR}$ baja con $T$ |
| Analogía | Bola de nieve | Jalar directamente |

> **Dato útil de diseño:** entre 5 y 6 V los dos efectos coexisten y sus
> coeficientes térmicos se cancelan. Por eso **los diodos Zener de 5.6 V son los
> más estables con la temperatura** y se usan como referencia de precisión.

**¿La ruptura destruye el diodo?** No necesariamente. Destruye si la potencia
$P = V_R I_R$ excede lo que el encapsulado puede disipar. Los **diodos Zener
están diseñados para trabajar permanentemente en ruptura**; los rectificadores no.

---

## 4. La ecuación del diodo (Shockley)

$$\boxed{\;i_D = I_S\left(e^{\,v_D/(nV_T)} - 1\right)\;}$$

| Símbolo | Nombre | Valor típico |
|---|---|---|
| $I_S$ | Corriente inversa de saturación | 1 pA – 1 nA (Si, señal); ~1 µA (potencia) |
| $n$ | Factor de idealidad (o $\eta$) | 1 a 2 (≈2 en diodos discretos de Si) |
| $V_T$ | **Voltaje térmico** | 25.9 mV a 300 K |

**El voltaje térmico** sale de la física estadística:

$$V_T = \frac{kT}{q} = \frac{(1.381\times10^{-23}\ \text{J/K})(300\ \text{K})}{1.602\times10^{-19}\ \text{C}} = 25.9\ \text{mV}$$

En el curso se usa **26 mV** a temperatura ambiente. Memorízalo: aparecerá otra
vez como $r_e = 26\,\text{mV}/I_E$ en el BJT.

### Lo que la ecuación te dice

**En directa** ($v_D \gg V_T$): el $-1$ es despreciable y queda
$i_D \approx I_S e^{v_D/nV_T}$: **exponencial pura**.

Consecuencia numérica: para multiplicar la corriente por 10 necesitas subir
$v_D$ apenas $2.3\,nV_T \approx 60$ mV (con $n=1$). Ésa es la razón de que el
diodo "parezca" tener un voltaje fijo de 0.7 V.

**En inversa** ($v_D$ negativo y $|v_D| \gg V_T$): $e^{v_D/nV_T}\to 0$, entonces
$i_D \approx -I_S$. Corriente constante y minúscula: la **corriente inversa de
saturación**.

### Curva característica $I$–$V$

```
              i_D (mA)
                │      ╱ región directa
             20 │     ╱    (exponencial)
                │    │
             10 │    │
                │   ╱
              0 │──●────────────  ← 0.7 V "codo"
   ───────┬─────┴────────────────► v_D (V)
     V_BR │  ↑ región inversa
          │  I_S ≈ nA (no se ve a esta escala)
          │
     ─────┤ ruptura (avalancha o Zener)
          │
```

### Efecto de la temperatura sobre la curva

Dos efectos simultáneos, y hay que tener claros los dos:

1. **En directa:** a corriente constante, $V_D$ **baja ~2 mV por cada °C** de
   aumento. La curva se corre a la izquierda.
   $$\frac{\Delta V_D}{\Delta T} \approx -2\ \frac{\text{mV}}{°\text{C}}$$
   *(Esto se aprovecha: un diodo polarizado a corriente constante es un sensor
   de temperatura lineal y barato. También es la causa de que el punto Q del BJT
   se corra con la temperatura.)*

2. **En inversa:** $I_S$ **se duplica aproximadamente cada 10 °C**.
   $$I_S(T_2) = I_S(T_1)\cdot 2^{(T_2-T_1)/10}$$

> **Ejemplo.** Un diodo con $I_S = 5$ nA a 25 °C, ¿cuánto vale a 85 °C?
> $I_S = 5\ \text{nA}\cdot 2^{(85-25)/10} = 5\cdot 2^{6} = 320$ nA.

---

## 5. Características generales (tema 1.2.1)

Éstos son exactamente los subtemas 1.2.1.1 a 1.2.1.7 del programa oficial:

| # | Parámetro | Símbolo | Qué es | Valor típico (Si) |
|---|---|---|---|---|
| 1.2.1.1 | **Tensión umbral, de codo o de partida** | $V_\gamma$, $V_K$, $V_F$ | Voltaje directo a partir del cual la corriente crece apreciablemente. Es donde "se dobla" la curva | 0.7 V (Si), 0.3 V (Ge), 0.2 V (Schottky) |
| 1.2.1.2 | **Corriente máxima** | $I_{F(max)}$, $I_O$ | Corriente directa continua máxima antes de que la unión exceda su temperatura límite | 1 A (1N4007), 200 mA (1N4148) |
| 1.2.1.3 | **Corriente inversa de saturación** | $I_S$ | Corriente por portadores **minoritarios** generados térmicamente en la unión. Independiente del voltaje, dependiente de $T$ | 1 pA – 1 µA |
| 1.2.1.4 | **Corriente superficial de fuga** | $I_{SL}$ | Corriente que se va por la **superficie** del encapsulado, no por la unión. **Sí** depende del voltaje aplicado y de la humedad/suciedad | nA |
| 1.2.1.5 | **Tensión de ruptura** | $V_{BR}$, **PIV**, PRV | Voltaje inverso máximo antes de la ruptura. *PIV = Peak Inverse Voltage* | 1000 V (1N4007), 75 V (1N4148) |
| 1.2.1.6 | **Efecto avalancha** | — | Ruptura por ionización por impacto en cadena (ver §3.3) | > 6 V |
| 1.2.1.7 | **Efecto Zener** | — | Ruptura por ionización directa por campo intenso (ver §3.3) | < 5 V |

> **Diferencia $I_S$ vs $I_{SL}$ (pregunta clásica de examen):** la corriente
> inversa de saturación $I_S$ atraviesa la unión, es de origen térmico y **no
> cambia con el voltaje inverso** (por eso "saturación"). La corriente
> superficial de fuga $I_{SL}$ va por fuera de la unión, por el encapsulado, y
> **sí crece proporcionalmente al voltaje**, como una resistencia enorme en
> paralelo. La corriente inversa total medida es la suma de ambas.

**Otros parámetros que verás en el datasheet:**

| Parámetro | Símbolo | Significado |
|---|---|---|
| Corriente de sobrecarga (*surge*) | $I_{FSM}$ | Pico no repetitivo de un ciclo (crítico al encender la fuente por la carga del capacitor) |
| Tiempo de recuperación inversa | $t_{rr}$ | Cuánto tarda en dejar de conducir al invertir la polaridad. Limita la frecuencia |
| Capacitancia de unión | $C_j$ | Capacitancia de la zona de deplexión |
| Resistencia térmica | $R_{\theta JA}$ | °C/W: cuánto se calienta por watt disipado |
| Disipación de potencia | $P_D$ | $P = V_F \cdot I_F$ |

---

## 6. Los tres modelos del diodo

Un diodo real es una exponencial. Pero resolver exponenciales a mano en cada
problema es absurdo. La ingeniería usa **el modelo más simple que dé un error
aceptable**.

### Modelo 1 — Diodo ideal (interruptor)

$$V_D = 0\ \text{V (directa)}, \qquad I_D = 0\ \text{(inversa)}$$

```
  Directa:  ─────────  (cable)
  Inversa:  ──   ──    (abierto)
```
**Se usa cuando:** $V_\text{fuente} \gg 0.7$ V (digamos >20 V), o en análisis
conceptual rápido.

### Modelo 2 — Caída constante (el que más usarás)

$$V_D = 0.7\ \text{V constante (directa)}, \qquad I_D = 0\ \text{(inversa)}$$

```
  Directa:  ──[0.7V]──  (batería ideal de 0.7 V)
  Inversa:  ──   ──     (abierto)
```
**Se usa cuando:** siempre, en el 90 % de los problemas de este curso.
Error típico < 2 %.

### Modelo 3 — Lineal por tramos (*piecewise linear*)

$$v_D = 0.7 + i_D\,r_{av}$$

Añade una **resistencia dinámica** en serie que modela la pendiente finita de la
curva. Se calcula de dos formas:

**(a) Resistencia dinámica de pequeña señal** — la derivada exacta de §11 del
archivo de prerrequisitos:

$$\boxed{r_d = \frac{nV_T}{I_D} \approx \frac{26\ \text{mV}}{I_D}}$$

*(Con $n=2$, algunos libros usan $52\ \text{mV}/I_D$. Boylestad usa
$r_d = 26\,\text{mV}/I_D$; sigue el criterio de tu profesor.)*

**(b) Resistencia promedio en CA** — para excursiones grandes, se toma la
pendiente entre dos puntos de la curva:
$$r_{prom} = \left.\frac{\Delta V_D}{\Delta I_D}\right|_{\text{pto a pto}}$$

**Se usa cuando:** hay señales pequeñas superpuestas al DC, o cuando la corriente
es alta y la caída extra importa.

### Comparación numérica de los tres modelos

Circuito: $V_{DD} = 5$ V en serie con $R = 1$ kΩ y un diodo de Si
($I_S = 10^{-14}$ A, $n = 1$).

| Modelo | $V_D$ | $I_D$ | Error en $I_D$ |
|---|---|---|---|
| Exacto (iterando la exponencial) | 0.6925 V | **4.3075 mA** | — |
| Ideal ($V_D = 0$) | 0 V | 5.000 mA | +16.1 % |
| Caída constante (0.7 V) | 0.7 V | 4.300 mA | **−0.17 %** |

**Conclusión:** el modelo de 0.7 V es excelente. El ideal sólo sirve si la fuente
es mucho mayor.

### Solución exacta por iteración (Métodos numéricos, 3º)

La ecuación $\frac{V_{DD}-v_D}{R} = I_S e^{v_D/nV_T}$ es trascendente: no se
despeja. Se itera:

1. Supón $v_D^{(0)} = 0.7$ V.
2. Calcula $i_D = (V_{DD} - v_D)/R = (5-0.7)/1000 = 4.300$ mA.
3. Recalcula $v_D = nV_T\ln(i_D/I_S) = 0.0259\ln(4.3\times10^{-3}/10^{-14}) = 0.6924$ V.
4. Repite. En **2 iteraciones** ya convergió a $v_D = 0.6925$ V, $i_D = 4.3075$ mA.

---

## 7. Recta de carga y punto Q

Éste es el concepto gráfico más importante del curso, y lo vas a reutilizar
idéntico con el BJT y el FET.

**El problema:** tienes dos ecuaciones que deben cumplirse a la vez.
- El **diodo** obedece su curva exponencial: $i_D = f(v_D)$.
- El **circuito externo** obedece LVK: $V_{DD} = v_D + i_D R$, es decir
  $$i_D = \frac{V_{DD}}{R} - \frac{v_D}{R}$$
  que es **la ecuación de una recta**. Ésa es la **recta de carga**.

**La solución simultánea es la intersección de la curva con la recta**, y a ese
punto se le llama **punto Q** (punto de operación en reposo).

```
   i_D
    │╲
    │ ╲     ← recta de carga: pendiente −1/R
 5mA├──╲───────────── intersección con eje i (v_D=0): V_DD/R
    │   ╲
    │    ●Q ← PUNTO Q  (V_DQ, I_DQ)
    │   ╱ ╲
    │  ╱   ╲
    │ ╱     ╲
    │╱       ╲
    └─────────╲──────► v_D
              5V  ← intersección con eje v (i_D=0): V_DD
```

**Cómo trazarla en 10 segundos** (sólo necesitas dos puntos):
- Si $i_D = 0$ ⟹ $v_D = V_{DD}$ (punto sobre el eje horizontal).
- Si $v_D = 0$ ⟹ $i_D = V_{DD}/R$ (punto sobre el eje vertical).
- Une con regla.

**Qué te dice cada cosa:**
- Cambiar $V_{DD}$ → la recta se desplaza **paralela** a sí misma.
- Cambiar $R$ → la recta **pivota** sobre el punto $V_{DD}$ del eje horizontal.
  Más $R$ ⟹ recta más acostada ⟹ menos corriente.

---

## 8. Método para analizar cualquier circuito con diodos

Cuando hay varios diodos, no sabes de antemano cuáles conducen. Se usa el
**método de suposición y verificación**:

> 1. **Supón** un estado para cada diodo (ON = corto con 0.7 V, u OFF = abierto).
> 2. **Analiza** el circuito resultante, que ya es lineal, con Kirchhoff.
> 3. **Verifica** la consistencia:
>    - Un diodo que supusiste **ON** debe dar $I_D > 0$ (en el sentido ánodo→cátodo).
>    - Un diodo que supusiste **OFF** debe dar $V_D < 0.7$ V (ánodo menos cátodo).
> 4. Si alguna verificación falla, **cambia la suposición** y repite.

**Atajo que casi siempre funciona con un solo diodo:** quita mentalmente el
diodo, calcula el voltaje en el hueco que dejó (voltaje de circuito abierto). Si
$V_{ánodo} - V_{cátodo} > 0.7$ V, el diodo conduce.

**Atajo para diodos en paralelo apuntando al mismo lado:** conduce el que tenga
el ánodo a mayor potencial (o el cátodo a menor). Al conducir, ancla el nodo y
**apaga a los demás**. Es la base de las **compuertas lógicas con diodos**:

```
   COMPUERTA OR con diodos       COMPUERTA AND con diodos
                                          +5V
   A ──►│──┬── salida                      │
           │                              [R]
   B ──►│──┤                    A ──◄│─────┼── salida
           │                              │
          [R]                  B ──◄│─────┘
           │
          GND
   Salida = ALTO si A o B es ALTO    Salida = BAJO si A o B es BAJO
```

*(Esto conecta directo con **Electrónica digital**, la materia que llevas este
mismo semestre: la lógica DL/DTL histórica se hacía justo así.)*

---

## 9. Tipos de diodos (tema 1.2.2)

### 9.1 Diodo rectificador (1.2.2.1)

El caballo de batalla. Optimizado para manejar corriente alta y soportar voltaje
inverso alto. Es lento ($t_{rr}$ de µs), pero eso no importa a 60 Hz.

| Modelo | $I_O$ | PIV | Uso |
|---|---|---|---|
| **1N4001** | 1 A | 50 V | Fuentes pequeñas |
| **1N4007** | 1 A | **1000 V** | El más usado; con PIV de sobra |
| 1N5408 | 3 A | 1000 V | Fuentes medianas |
| **1N4148** | 200 mA | 75 V | Señal, conmutación rápida ($t_{rr}$ = 4 ns) |
| Puente KBU4 / W04M | 4 A / 1.5 A | 400 V | Rectificador de onda completa integrado |

> **Regla de diseño:** elige el PIV con al menos **50 % de margen** sobre el
> voltaje inverso máximo que verá. Con el 1N4007 casi nunca te preocupas.

### 9.2 Diodo emisor de luz — LED (1.2.2.2)

Cuando un electrón se recombina con un hueco, libera energía. En el Si esa
energía sale como **calor** (transición indirecta); en materiales como GaAsP,
InGaN o AlGaInP sale como **fotón**. La longitud de onda depende de $E_g$:

$$\lambda = \frac{hc}{E_g} \approx \frac{1240}{E_g[\text{eV}]}\ \text{nm}$$

| Color | Material | $V_F$ típico |
|---|---|---|
| Infrarrojo | GaAs | 1.2–1.5 V |
| Rojo | GaAsP | 1.8–2.0 V |
| Amarillo/Ámbar | AlGaInP | 2.0–2.2 V |
| Verde | GaP / InGaN | 2.1–3.2 V |
| **Azul / Blanco** | InGaN | **3.0–3.4 V** |

**Diseño de la resistencia limitadora** (esto lo harás 100 veces en tu carrera):

$$\boxed{R = \frac{V_{fuente} - V_F}{I_F}}$$

> **Ejemplo.** LED rojo ($V_F = 2$ V, $I_F = 15$ mA) con fuente de 5 V:
> $R = (5-2)/0.015 = 200\ \Omega$ → comercial **220 Ω**.
> Recalculando: $I_F = (5-2)/220 = 13.6$ mA ✔.
> Potencia en R: $P = I^2R = (0.0136)^2(220) = 41$ mW → 1/4 W está de sobra.

**Nunca conectes un LED directo a la fuente.** Sin la resistencia, la exponencial
lleva la corriente a valores destructivos en microsegundos.

**El LED tiene PIV bajísimo (~5 V).** Si necesitas alimentarlo en AC, pon un
diodo rectificador en antiparalelo para protegerlo.

### 9.3 Fotodiodo (1.2.2.3)

Es el inverso del LED: la luz que incide en la unión genera pares
electrón-hueco, y produce corriente. **Se opera en polarización inversa**, donde
la corriente inversa es proporcional a la iluminación.

Dos modos:
- **Modo fotoconductivo** (inversa): rápido y lineal. Es el que se usa en
  comunicaciones y sensores.
- **Modo fotovoltaico** (sin polarización): genera su propio voltaje. Es una
  **celda solar**.

**Circuito estándar de lectura:** convertidor corriente-voltaje con AO
(transimpedancia), que verás en la [Unidad 4 §7.2](07-u4-amplificadores-operacionales.md).

**Parientes:** fototransistor (más sensible, más lento) y fotorresistencia LDR.

### 9.4 Diodo Schottky (1.2.2.4)

En vez de unión P-N, usa una unión **metal-semiconductor** (típicamente
aluminio o platino sobre Si tipo N).

| Ventaja | Consecuencia |
|---|---|
| $V_F$ bajísimo: **0.2–0.4 V** | Menos pérdidas ⟹ mayor eficiencia en fuentes conmutadas |
| **No hay portadores minoritarios almacenados** | $t_{rr}$ prácticamente cero ⟹ funciona a cientos de kHz o MHz |

| Desventaja | Consecuencia |
|---|---|
| PIV bajo (típico 20–100 V) | No sirve para rectificar la línea directamente |
| Corriente de fuga alta | Peor en aplicaciones de bajo consumo |

**Usos:** rectificación en fuentes conmutadas, protección de polaridad inversa
(pierde menos voltaje), anti-saturación en TTL Schottky, y protección de
entradas de microcontrolador.

### 9.5 Diodo Zener (1.2.2.5)

**Diseñado para trabajar en la región de ruptura inversa**, donde mantiene un
voltaje casi constante $V_Z$ independientemente de la corriente. Es la base de
las referencias de voltaje.

```
    Símbolo:   ──►|──      (el cátodo tiene "patitas")
                  ‾|
    Conexión:  SIEMPRE en INVERSA (cátodo al positivo)
```

| Parámetro | Símbolo | Significado |
|---|---|---|
| Voltaje Zener | $V_Z$ | El voltaje de regulación (2.4 V a 200 V) |
| Corriente de prueba | $I_{ZT}$ | Corriente a la que se especifica $V_Z$ |
| Corriente mínima | $I_{ZK}$ | Debajo de ella **deja de regular** (codo) |
| Corriente máxima | $I_{ZM}$ | $= P_{Z(max)}/V_Z$ |
| Impedancia Zener | $Z_Z$ | Pendiente inversa: $\Delta V_Z/\Delta I_Z$; idealmente 0 |
| Potencia | $P_{Z}$ | 0.5 W, 1 W, 5 W... |

**Serie común 1N47xx (1 W):** 1N4728 = 3.3 V, 1N4733 = **5.1 V**,
1N4740 = 10 V, 1N4742 = 12 V, 1N4744 = 15 V.

Todo el diseño con Zener está desarrollado en la
[Unidad 2 §5](03-u2-fuentes-lineales.md), porque ahí es donde se usa.

### 9.6 Diodo varicap / varactor (1.2.2.6)

Aprovecha que la zona de deplexión es un capacitor cuyo ancho depende del voltaje
inverso. **Es un capacitor controlado por voltaje**:

$$C_j = \frac{C_0}{\left(1 + \dfrac{V_R}{V_0}\right)^{m}} \qquad m = \tfrac12 \text{ (unión abrupta) o } \tfrac13$$

Más voltaje inverso ⟹ zona más ancha ⟹ **menos capacitancia**.

**Usos:** sintonía electrónica de radios y TV (ya no hay condensadores variables
mecánicos), osciladores controlados por voltaje (**VCO**), lazos de enganche de
fase (**PLL**), modulación de frecuencia.
**Ejemplos:** BB910, MV2109, 1SV149.

### 9.7 Diodo láser (1.2.2.7)

Un LED con dos agregados: una **cavidad resonante** (las caras del cristal,
pulidas y paralelas, forman espejos) y **alta densidad de corriente**. Por encima
de una **corriente umbral** $I_{th}$, la emisión pasa de espontánea a
**estimulada**: la luz es coherente, monocromática y colimada.

```
  Potencia
  óptica │        ╱ láser (pendiente alta)
         │      ╱
         │    ╱
         │  ╱
         │╱_____ LED (emisión espontánea)
         └──┴────────► I
           I_th
```

**Usos:** lectores CD/DVD/Blu-ray, fibra óptica, escáneres de código de barras,
**LIDAR y sensores de distancia en robótica**, punteros, corte láser.

⚠️ Son extremadamente sensibles a sobrecorriente y a ESD, y **la corriente umbral
cambia con la temperatura**: siempre requieren un driver de corriente constante,
no una simple resistencia.

### 9.8 Diodo PIN (1.2.2.8)

Estructura **P – Intrínseco – N**: se intercala una capa de Si no dopado entre P
y N.

**Consecuencias:**
- La capa intrínseca es ancha ⟹ **capacitancia de unión muy baja** y **PIV alto**.
- En directa, los portadores inyectados en la zona I hacen que se comporte como
  una **resistencia variable controlada por la corriente DC** — y a RF esa
  resistencia es lineal, sin distorsión.

**Usos:** atenuadores y conmutadores de RF/microondas, detectores de fotones
(mejor que el fotodiodo normal por su baja capacitancia y zona de absorción
ancha: se usa en receptores de fibra óptica y en detectores de rayos X).

### 9.9 Tabla resumen de tipos de diodo

| Tipo | Se opera en | Caracterizado por | Aplicación típica |
|---|---|---|---|
| Rectificador | Directa | $I_O$, PIV | Fuentes de alimentación |
| LED | Directa | $V_F$, $I_F$, $\lambda$ | Indicación, iluminación |
| Fotodiodo | Inversa | Responsividad (A/W) | Sensores ópticos |
| Schottky | Directa | $V_F$ bajo, $t_{rr}$ nulo | Conmutadas, protección |
| Zener | **Inversa (ruptura)** | $V_Z$, $P_Z$, $Z_Z$ | Referencia y regulación |
| Varicap | Inversa | $C_j(V_R)$ | Sintonía, VCO, PLL |
| Láser | Directa (> $I_{th}$) | $I_{th}$, potencia óptica | Óptica, LIDAR |
| PIN | Ambas | $C_j$ baja | RF, detectores |

---

## 10. Recortadores (clippers) y sujetadores (clampers)

Estos circuitos casi siempre aparecen en el primer parcial.

### 10.1 Recortador (clipper / limitador)

**Corta** parte de la señal. El diodo conduce y "amarra" la salida cuando la
señal rebasa cierto nivel.

```
  SERIE (recorta el semiciclo negativo)   PARALELO (recorta arriba de V_ref+0.7)

  in ──►│──┬── out                        in ──[R]──┬── out
           │                                        │
          [R]                                      ►│
           │                                        │
          GND                                     [V_ref]
                                                    │
                                                   GND
```

**Regla de análisis:** cuando el diodo conduce, la salida queda fija en
$V_{ref} + 0.7$ V (o $V_{ref} - 0.7$ V si el diodo está al revés). Cuando no
conduce, la salida sigue a la entrada.

**Usos reales:** protección de entradas (recortar picos que dañarían un
microcontrolador), conformación de ondas, limitadores de audio.

> **Protección de entrada estándar** (la vas a usar en Microcontroladores): dos
> diodos, uno a $V_{CC}$ y otro a GND, sujetan cualquier entrada al rango
> $[-0.7,\; V_{CC}+0.7]$ V.

### 10.2 Sujetador (clamper / fijador de nivel DC)

**No deforma** la señal: le **suma un nivel de DC**. Necesita capacitor + diodo
(+ opcionalmente una fuente).

```
        C
  in ───||───┬─── out
             │
            ►│      (diodo hacia arriba: sujeta el mínimo en −0.7 V)
             │
            GND
```

**Cómo funciona:** en el primer semiciclo, el diodo conduce y **carga el
capacitor al pico**. Después el diodo queda abierto y el capacitor, que ya
guarda esa carga, actúa como una **batería en serie** que desplaza toda la señal.

**Requisito de diseño:** $\tau = R_L C \gg T$ (al menos $5T$, con $T$ el periodo)
para que el capacitor no se descargue apreciablemente entre ciclos.

> **Ejemplo.** Entrada senoidal de ±10 V con el circuito de arriba: la salida es
> la misma senoidal pero desplazada, oscilando entre −0.7 V y +19.3 V. El valor
> **pico a pico no cambia** (20 V); sólo se movió el nivel de DC.

---

## 11. Multiplicadores de voltaje

Combinan sujetadores en cascada para obtener DC mayor que el pico de entrada, sin
transformador de más vueltas.

**Doblador de media onda:**
```
        C1
  ~ ────||──┬────►|────┬──── V_out = 2V_m
            │   D2     │
   V_m     ►│ D1      ===C2
            │          │
           GND        GND
```
- Semiciclo negativo: D1 conduce, **C1 se carga a $V_m$**.
- Semiciclo positivo: la fuente ($V_m$) + C1 ($V_m$) están en serie ⟹ D2
  conduce y **C2 se carga a $2V_m$**.

Encadenando etapas se obtienen triplicadores, cuadruplicadores, etc.
(**multiplicador de Cockcroft-Walton**).

| Concepto | Consecuencia |
|---|---|
| Ventaja | Alto voltaje DC sin transformador grande |
| Desventaja | **Muy poca corriente**; el rizo crece rápido con el número de etapas |
| Cada diodo debe soportar | PIV $= 2V_m$ |

**Usos:** tubos de rayos catódicos, generadores de alto voltaje, flashes,
fuentes para tubos fotomultiplicadores, ionizadores.

---

## 12. Hojas de datos y pruebas eléctricas (tema 1.3)

### 12.1 Cómo leer un datasheet de diodo (tema 1.3.1)

Un datasheet tiene tres bloques, y hay que saber cuál mirar:

**(a) *Absolute Maximum Ratings* — límites que NO debes rebasar.**
Rebasarlos **destruye** el componente. **No son valores de operación.**

| Símbolo | Nombre | Ejemplo 1N4007 |
|---|---|---|
| $V_{RRM}$ | Voltaje inverso pico repetitivo (PIV) | 1000 V |
| $I_{F(AV)}$ | Corriente directa promedio | 1.0 A |
| $I_{FSM}$ | Corriente pico no repetitiva (*surge*) | 30 A (8.3 ms) |
| $T_J$ | Temperatura de unión | −55 a +150 °C |

**(b) *Electrical Characteristics* — comportamiento típico bajo condiciones dadas.**

| Símbolo | Ejemplo 1N4007 | Condición |
|---|---|---|
| $V_F$ | 1.1 V máx | @ $I_F$ = 1 A |
| $I_R$ | 5 µA máx | @ $V_R$ = 1000 V, 25 °C |
| $I_R$ | 50 µA máx | @ $V_R$ = 1000 V, **100 °C** |
| $C_j$ | 15 pF | @ 4 V, 1 MHz |
| $t_{rr}$ | 2 µs | — |

**(c) Curvas** — derating de corriente vs temperatura, $V_F$ vs $I_F$, etc.

> **Tres advertencias que valen puntos en el reporte de práctica:**
> 1. **"Typ" no es garantía; "Max" sí lo es.** Diseña con los valores máximos.
> 2. Todo se especifica a 25 °C. Si trabajas a 80 °C, aplica el *derating* de la
>    curva correspondiente.
> 3. $V_F$ = 1.1 V en el 1N4007 **a 1 A**. A 10 mA es ~0.7 V. El "0.7 V" del
>    curso es una aproximación a corrientes de mA.

### 12.2 Pruebas con el multímetro (tema 1.3.2)

**Prueba de diodo (símbolo ►|— en el selector):** el multímetro inyecta ~1 mA y
**mide el voltaje directo en milivolts**. Es la prueba correcta.

| Conexión | Lectura esperada | Diagnóstico |
|---|---|---|
| Rojo→ánodo, negro→cátodo | 0.5–0.8 V (Si), 0.2–0.4 V (Schottky), 1.6–3.4 V (LED) | Unión sana |
| Invertido | `OL` / `1` (sobrerrango) | Bloquea bien |
| Ambos sentidos ~0 V | — | **Diodo en corto** |
| Ambos sentidos `OL` | — | **Diodo abierto** |

**Con esta prueba también identificas el cátodo:** es la terminal donde tocas con
la punta **negra** cuando obtienes lectura válida. Físicamente el cátodo está
marcado con una **banda**.

**Prueba con óhmetro (menos confiable, pero es lo que pide el temario):** en
directa debe dar resistencia baja (cientos de Ω a pocos kΩ), en inversa muy alta
(MΩ o `OL`). **El valor no significa nada físico**, porque el diodo no es óhmico:
la lectura depende del voltaje que aplique tu multímetro. Muchos multímetros
modernos ni siquiera llegan a 0.7 V en el modo de ohms, así que el diodo parece
abierto en ambos sentidos. **Usa siempre el modo de prueba de diodo.**

⚠️ **Nunca pruebes un diodo dentro del circuito** sin desenergizar y sin levantar
al menos una terminal: las resistencias en paralelo falsean toda lectura.

### 12.3 Trazar la curva con osciloscopio (práctica clásica)

Se obtiene la curva $I$–$V$ completa en la pantalla usando el **modo XY**:

```
  Transformador  ──[R_sensor 100Ω]──┬── al DIODO ── GND
   6.3 V AC                          │
                                     └─► CH2 (eje Y): v ∝ i_D
   Voltaje en el diodo ────────────────► CH1 (eje X): v_D
```
- CH1 (X) mide $v_D$.
- CH2 (Y) mide el voltaje en $R_{sensor}$, que es proporcional a $i_D$
  ($i_D = v_{CH2}/R_{sensor}$).
- Osciloscopio en **modo XY** ⟹ ves la curva característica en vivo.

Si además pones un potenciómetro, ves cómo se mueve el punto Q sobre la recta de
carga. **Esto es exactamente la práctica sugerida "Comprobar el funcionamiento
del diodo de manera simulada y práctica".**

---

## 13. Resumen de la Unidad 1

### Lo esencial en 10 líneas

1. Semiconductor = $E_g$ intermedio; Si tiene 1.12 eV.
2. Dopar tipo N (grupo V, donador, mayoritarios = electrones) o tipo P
   (grupo III, aceptor, mayoritarios = huecos). Ambos son **neutros**.
3. Unión PN ⟹ difusión ⟹ zona de deplexión ⟹ barrera de 0.7 V (Si).
4. Directa: zona se estrecha, conduce, $V_D\approx0.7$ V fijo.
5. Inversa: zona se ensancha, no conduce, sólo $I_S$ (nA).
6. Ruptura: Zener (< 5 V, coef. −) o avalancha (> 6 V, coef. +).
7. $i_D = I_S(e^{v_D/nV_T}-1)$, con $V_T = 26$ mV.
8. Modelos: ideal / 0.7 V / 0.7 V + $r_d$, con $r_d = 26\,\text{mV}/I_D$.
9. Punto Q = intersección de la curva del diodo con la recta de carga
   $i_D = (V_{DD}-v_D)/R$.
10. Temperatura: $V_D$ baja 2 mV/°C; $I_S$ se duplica cada 10 °C.

### Autoevaluación

1. ¿Por qué un material tipo N es eléctricamente neutro si tiene electrones de más?
2. Diferencia entre corriente inversa de saturación y corriente superficial de fuga.
3. ¿Por qué los Zener de 5.6 V son los más estables térmicamente?
4. En el circuito $V_{DD}=12$ V, $R = 2.2$ kΩ, un diodo de Si: halla $I_D$, $V_D$
   y $r_d$.
5. Un LED verde ($V_F = 2.1$ V) a 20 mA desde 12 V: calcula $R$ comercial y la
   potencia que disipa.
6. ¿Qué pasa si conectas un Zener de 5.1 V en polarización **directa**?
7. Dibuja la salida de un sujetador con diodo a tierra apuntando hacia abajo,
   entrada senoidal ±5 V.
8. Un diodo tiene $I_S = 2$ nA a 25 °C. ¿Cuánto vale a 75 °C?
9. ¿Por qué un Schottky no sirve para rectificar directamente los 127 V de la línea?
10. Tienes dos diodos en paralelo (mismo sentido) alimentando una carga. Uno tiene
    $V_F = 0.68$ V y el otro 0.72 V. ¿Se reparten la corriente por igual?

<details><summary><b>Respuestas</b></summary>

1. Porque el átomo donador aporta un electrón móvil **y** un protón fijo en su
   núcleo. La carga total sigue siendo cero; sólo cambió la movilidad.
2. $I_S$ atraviesa la unión, es térmica y **no depende del voltaje inverso**;
   $I_{SL}$ va por la superficie del encapsulado y **sí es proporcional al voltaje**.
3. Porque a ese voltaje coexisten los efectos Zener (coef. térmico negativo) y
   avalancha (positivo), y se cancelan.
4. $I_D = (12-0.7)/2200 = 5.14$ mA; $V_D = 0.7$ V;
   $r_d = 26\,\text{mV}/5.14\,\text{mA} = 5.06\ \Omega$.
5. $R = (12-2.1)/0.02 = 495\ \Omega$ → **470 Ω** comercial.
   $I_F$ real $= (12-2.1)/470 = 21.1$ mA. $P_R = (0.0211)^2(470) = 209$ mW →
   usa 1/4 W (justo) o mejor 1/2 W.
6. Se comporta como un diodo normal: conduce con ~0.7 V. Deja de regular; es un
   error de conexión frecuente.
7. Con el diodo del nodo de salida a tierra apuntando hacia abajo (cátodo a
   tierra), el pico positivo queda sujeto en +0.7 V y la señal oscila de +0.7 V
   a −9.3 V.
8. $I_S = 2\ \text{nA}\cdot2^{(75-25)/10} = 2\cdot2^5 = 64$ nA.
9. Porque su PIV típico es de 20–100 V y el pico de la línea es
   $127\sqrt2 = 180$ V: se destruiría en polarización inversa.
10. **No.** Al ser exponencial, el de menor $V_F$ toma la enorme mayoría de la
    corriente y puede sobrecalentarse (y al calentarse su $V_F$ baja aún más:
    realimentación positiva). Por eso los diodos en paralelo llevan **resistencias
    de balanceo** en serie.
</details>

---

**Anterior:** [← 01 · Prerrequisitos](01-prerrequisitos.md) ·
**Siguiente:** [03 · Unidad 2 — Fuentes lineales de alimentación →](03-u2-fuentes-lineales.md)
