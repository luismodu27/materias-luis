# Unidad 5 — Máquinas de inducción (asíncronas)

> **La unidad más importante del curso.** Cerca del **85 % de los motores instalados en el
> mundo** son motores de inducción trifásicos de jaula de ardilla, y consumen alrededor del
> **45 % de toda la electricidad del planeta**. Si en tu vida profesional vas a especificar,
> arrancar, controlar o diagnosticar un motor, casi seguro será uno de estos.

**Contenido**

- [§5.1 Construcción](#51-construcción)
- [§5.2 Principio de funcionamiento](#52-principio-de-funcionamiento)
- [§5.3 Deslizamiento: el concepto central](#53-deslizamiento-el-concepto-central)
- [§5.4 Circuito equivalente](#54-circuito-equivalente)
- [§5.5 Flujo de potencia y par](#55-flujo-de-potencia-y-par)
- [§5.6 Ejemplo integrador completo](#56-ejemplo-integrador-completo)
- [§5.7 Curva par-velocidad y par máximo](#57-curva-par-velocidad-y-par-máximo)
- [§5.8 Clases NEMA y selección](#58-clases-nema-y-selección)
- [§5.9 Arranque](#59-arranque)
- [§5.10 Control de velocidad y variadores de frecuencia](#510-control-de-velocidad-y-variadores-de-frecuencia)
- [§5.11 Determinación de parámetros: las tres pruebas](#511-determinación-de-parámetros-las-tres-pruebas)
- [§5.12 Motores de inducción monofásicos](#512-motores-de-inducción-monofásicos)
- [§5.13 Otros modos y variantes](#513-otros-modos-y-variantes)
- [§5.14 Problemas propuestos](#514-problemas-propuestos)

---

## 5.1 Construcción

### Estator

Idéntico al de la máquina síncrona: núcleo laminado con ranuras y **tres devanados a 120°**
que producen el **campo magnético giratorio** (§4.3). Nada nuevo aquí.

### Rotor — dos variantes

**(a) Jaula de ardilla (*squirrel cage*)** — el 95 % de los motores

Barras conductoras (aluminio fundido o cobre) alojadas en las ranuras del rotor y
**cortocircuitadas en ambos extremos por dos anillos**. Sin escobillas, sin anillos
rozantes, sin conexiones al exterior. Literalmente parece una jaula de hámster.

> 🔑 **La genialidad del diseño:** este rotor **no tiene ninguna conexión eléctrica con
> nada**. La energía llega por **inducción** (de ahí el nombre). Es la máquina eléctrica más
> simple, más barata y más robusta jamás construida: **nada que se desgaste** salvo los dos
> rodamientos. Un motor de inducción bien instalado dura 20–30 años.

Detalles reales:
- Las barras suelen ir **inclinadas (*skewed*)** respecto al eje: reduce el ruido magnético,
  el *cogging* (par pulsante) y las armónicas.
- Las **ranuras profundas o de doble jaula** cambian la resistencia efectiva con la
  frecuencia (efecto piel) para mejorar el arranque. Es la base de las clases NEMA (§5.8).

**(b) Rotor devanado (*wound rotor*) o de anillos rozantes**

Tres devanados trifásicos reales en el rotor, conectados en Y y sacados por **tres anillos
rozantes** a un reóstato externo.

**Ventaja:** se puede **meter resistencia externa al rotor**, lo que cambia dramáticamente
la curva de par (§5.7). Da par de arranque enorme con corriente moderada y permite control
de velocidad.
**Desventaja:** caro, con escobillas y mantenimiento. **Hoy casi obsoleto** — un variador de
frecuencia hace lo mismo y mejor. Sobrevive en grúas antiguas, molinos y en el
**generador de inducción doblemente alimentado (DFIG)** de los aerogeneradores. 🔧

---

## 5.2 Principio de funcionamiento

**Los cinco pasos.** Léelos despacio; toda la unidad sale de aquí:

1. El estator trifásico crea un **campo giratorio** $B_S$ que gira a $n_s=120f/P$ (§4.3).
2. El rotor está inicialmente **quieto**. Por lo tanto **hay movimiento relativo** entre el
   campo y las barras del rotor.
3. Ese movimiento relativo **induce voltaje** en las barras (Faraday, $e=BLv$ con $v$ =
   **velocidad relativa**).
4. Como las barras están **cortocircuitadas**, ese voltaje hace circular **corrientes
   grandes** en el rotor.
5. Esas corrientes, dentro del campo $B_S$, sienten **fuerza** ($F=BiL$) → **par** → el rotor
   **acelera en el mismo sentido del campo** (Lenz: el rotor "persigue" al campo tratando de
   anular el movimiento relativo que lo genera).

### 🔑 Por qué NUNCA puede alcanzar la velocidad síncrona

Supón que sí la alcanza: $n=n_s$.
→ **No hay movimiento relativo** entre el campo y las barras.
→ Por Faraday, **no hay voltaje inducido**.
→ **No hay corriente en el rotor**.
→ Por $F=BiL$, **no hay par**.
→ Sin par no puede vencer ni la fricción → **se frena**.
→ Al frenarse, vuelve a haber movimiento relativo → vuelve el par.

**El motor se estabiliza justo por debajo de $n_s$**, en el punto donde el par producido
iguala exactamente al par de la carga. Por eso se llama **asíncrono**.

> 💡 **La analogía perfecta:** un perro persiguiendo un auto. Si alcanzara el auto, dejaría
> de correr. Solo corre **porque** el auto va más rápido. El motor de inducción solo produce
> par **porque** va más lento que el campo.

---

## 5.3 Deslizamiento: el concepto central

```math
\boxed{s=\frac{n_s-n}{n_s}=\frac{\omega_s-\omega}{\omega_s}}\qquad\qquad n=n_s(1-s)
```

También se define la **velocidad de deslizamiento**: $n_{desl}=n_s-n=s\,n_s$.

| Situación | $n$ | $s$ | Modo |
|---|---|---|---|
| Rotor bloqueado (arranque) | 0 | **1.0** | motor (arranque) |
| Plena carga (típico) | 0.95–0.99 $n_s$ | **0.01–0.05** | **motor normal** |
| Vacío | ≈ $n_s$ | ≈ 0.001–0.01 | motor en vacío |
| Velocidad síncrona | $n_s$ | 0 | (imposible con carga) |
| Impulsado **por encima** de $n_s$ | $>n_s$ | **negativo** | **GENERADOR** |
| Girando **al revés** del campo | $<0$ | $>1$ | **frenado por contracorriente** |

### La frecuencia del rotor (esto se pregunta mucho)

```math
\boxed{f_r=s\,f}
```

📐 **Por qué:** la frecuencia inducida en el rotor es proporcional a la velocidad
**relativa** entre campo y rotor, que es $n_s-n=s\,n_s$. Y $f_r = \dfrac{P(n_s-n)}{120}=\dfrac{P\,s\,n_s}{120}=s\,f$.

**Ejemplo:** motor de 4 polos, 60 Hz, girando a 1750 rpm.

```math
n_s=1800\ \text{rpm}\qquad s=\frac{1800-1750}{1800}=0.0278=2.78\ \%
```

```math
f_r=0.0278(60)=\mathbf{1.67\ Hz}
```

**En arranque** ($s=1$): $f_r=60$ Hz.
**En operación normal**: $f_r$ de 1 a 3 Hz. 🔧 Esta bajísima frecuencia del rotor es la
razón de que **las pérdidas en el núcleo del rotor sean despreciables** (recuerda
$P_h\propto f$ y $P_e\propto f^2$, §1.6) y por eso el circuito equivalente **no lleva
resistencia de núcleo en el rotor**.

> 🔴 **Reconocer un motor por su placa:** si dice **1750 rpm** → inducción de 4 polos
> ($n_s=1800$). Si dice **1160 rpm** → inducción de 6 polos ($n_s=1200$). Si dice
> **3450 rpm** → inducción de 2 polos ($n_s=3600$). Los fabricantes ponen la velocidad **a
> plena carga**, nunca la síncrona.

---

## 5.4 Circuito equivalente

### 5.4.1 La idea: el motor de inducción ES un transformador

Compara:

| Transformador | Motor de inducción |
|---|---|
| Primario | **Estator** |
| Secundario | **Rotor** |
| Secundario en cortocircuito | Jaula (siempre en corto) |
| Flujo mutuo en el núcleo | Flujo giratorio en el entrehierro |
| Relación de vueltas $a$ | Relación efectiva $a_{ef}$ |

**Es un transformador cuyo secundario gira.** Todo el circuito equivalente de §2.5 aplica,
con **una sola modificación**: hay que dar cuenta del movimiento.

### 5.4.2 El truco de $R_2/s$ (esta es la parte importante)

📐 **Deducción.** En el rotor, dos cosas cambian con la velocidad:

- El voltaje inducido: $E_R=s\,E_{R0}$ (proporcional al movimiento relativo).
- La reactancia: $X_R=2\pi f_r L_R=s\,X_{R0}$ (porque $f_r=sf$).

La corriente del rotor es:

```math
I_2=\frac{E_R}{\sqrt{R_2^2+X_R^2}}=\frac{s\,E_{R0}}{\sqrt{R_2^2+(sX_{R0})^2}}
```

Dividiendo numerador y denominador entre $s$:

```math
I_2=\frac{E_{R0}}{\sqrt{\left(\dfrac{R_2}{s}\right)^2+X_{R0}^2}}
```

### 🔑 Lo que acaba de pasar

> **Un circuito real con voltaje variable ($sE_{R0}$) y reactancia variable ($sX_{R0}$) es
> matemáticamente equivalente a un circuito con voltaje y reactancia FIJOS, pero con una
> resistencia variable $R_2/s$.**
>
> **Toda la mecánica del motor quedó encerrada en un solo símbolo: $R_2/s$.**

Esto convierte un problema electromecánico en un problema de circuitos de CA ordinario.
Es de las ideas más elegantes de la ingeniería eléctrica.

### 5.4.3 El circuito equivalente por fase

```
      I₁ →  R₁     jX₁              I₂' →  jX₂'
   ○───[/\/\]──[≈≈≈]────┬──────────[≈≈≈]───┐
   │                    │                   │
   │                   ┌┴┐                 ┌┴┐
  V_φ                 jX_M                 │R₂'/s
   │                   └┬┘                 └┬┘
   │                    │                   │
   ○────────────────────┴───────────────────┘
```

| Elemento | Qué representa |
|---|---|
| $R_1$ | resistencia del devanado del **estator** |
| $X_1$ | reactancia de dispersión del estator |
| $X_M$ | reactancia **magnetizante** (crea el flujo del entrehierro) |
| $X_2'$ | reactancia de dispersión del rotor, **referida al estator** |
| $R_2'/s$ | resistencia del rotor referida, **dividida entre el deslizamiento** |

> 💡 $X_M$ es mucho menor que en un transformador (típicamente 15–30 Ω contra cientos de kΩ)
> **por culpa del entrehierro** (§1.3.2). Esa es la razón física de que un motor de inducción
> tenga un factor de potencia mediocre: necesita mucha corriente magnetizante.
> $R_C$ (pérdidas del núcleo) muchas veces se omite o se agrupa con las pérdidas
> rotacionales, porque el núcleo del rotor casi no pierde (§5.3).

### 5.4.4 La separación clave de $R_2/s$

```math
\frac{R_2}{s}=R_2+R_2\frac{1-s}{s}
```

| Término | Qué es | Se convierte en |
|---|---|---|
| $R_2$ | resistencia real del cobre del rotor | **calor** (pérdidas en el rotor) |
| $R_2\dfrac{1-s}{s}$ | **resistencia de carga mecánica** (ficticia) | **potencia mecánica** ⚙️ |

> 🔑 **Esta separación es la más útil de la unidad.** Toda la potencia que "se disipa" en la
> resistencia ficticia $R_2\frac{1-s}{s}$ **es la potencia mecánica que sale por el eje.**
> El motor convierte energía porque una parte de su "resistencia" no es resistencia: es el
> trabajo.

Comprobación en los extremos:
- $s=1$ (parado): $R_2\frac{1-1}{1}=0$ → **cero potencia mecánica** ✔ (está detenido).
- $s\to0$ (síncrono): $R_2\frac{1-s}{s}\to\infty$ → no circula corriente → cero par ✔

---

## 5.5 Flujo de potencia y par

### El diagrama de potencia (dibújalo en cada examen)

```
  P_ent = √3·V_L·I_L·cosφ
     │
     ├──► P_SCL = 3·I₁²·R₁              (cobre del ESTATOR)
     ├──► P_núcleo                      (hierro del estator)
     ▼
  P_AG = POTENCIA DEL ENTREHIERRO  = 3·I₂'²·(R₂'/s)
     │
     ├──► P_RCL = 3·I₂'²·R₂' = s·P_AG   (cobre del ROTOR)
     ▼
  P_conv = (1−s)·P_AG                   (potencia mecánica desarrollada)
     │
     ├──► P_roz+vent  ├──► P_dispersas
     ▼
  P_sal = potencia en el eje
```

### Las tres relaciones de oro

```math
\boxed{P_{RCL}=s\,P_{AG}}\qquad \boxed{P_{conv}=(1-s)\,P_{AG}}\qquad \boxed{P_{RCL}:P_{conv}=s:(1-s)}
```

📐 Salen directamente de la separación de §5.4.4:
$P_{AG}=3I_2'^2\frac{R_2'}{s}$, $P_{RCL}=3I_2'^2R_2'=sP_{AG}$, y la diferencia es $P_{conv}$.

### 🔑 Consecuencia gigante: el deslizamiento ES la ineficiencia del rotor

```math
\eta_{rotor}=\frac{P_{conv}}{P_{AG}}=1-s
```

**Un motor operando con $s=0.03$ tiene 97 % de eficiencia en el rotor.**
**Un motor operando con $s=0.5$ tiene 50 %: la mitad de la potencia del entrehierro se
convierte en calor dentro del rotor.**

> 🔴 **Por eso NO se controla la velocidad de un motor de inducción aumentando el
> deslizamiento** (con resistencias rotóricas o bajando el voltaje): funciona, pero
> **quemas la energía en el rotor**. A media velocidad tiras la mitad. Este único hecho
> justifica la existencia de la industria de los variadores de frecuencia. 🔧

### El par inducido

```math
\boxed{\tau_{ind}=\frac{P_{AG}}{\omega_s}}
```

> 🔴 **El error #1 de esta unidad:** dividir entre $\omega$ (la velocidad real) en lugar de
> $\omega_s$ (la síncrona). **El par inducido siempre se calcula con $P_{AG}$ y $\omega_s$.**
> Por eso a $P_{AG}$ también se le llama **"potencia de entrehierro" o "par-sincrónico"**.
>
> 📐 *Por qué:* $\tau_{ind}=\dfrac{P_{conv}}{\omega}=\dfrac{(1-s)P_{AG}}{(1-s)\omega_s}=\dfrac{P_{AG}}{\omega_s}$.
> **Los $(1-s)$ se cancelan.** Las dos formas son correctas, pero la de $\omega_s$ es más
> directa y menos propensa a error.

```math
\tau_{carga}=\frac{P_{sal}}{\omega}\quad(\text{este SÍ va con }\omega\text{ real, porque es el par en el eje})
```

---

## 5.6 Ejemplo integrador completo

> **Guarda este ejemplo. Es exactamente el formato del examen de la unidad 5.**

**Datos.** Motor de inducción trifásico, **460 V, 60 Hz, 4 polos, conexión Y**. Parámetros
por fase referidos al estator:

```math
R_1=0.641\ \Omega,\quad R_2'=0.332\ \Omega,\quad X_1=1.106\ \Omega,\quad X_2'=0.464\ \Omega,\quad X_M=26.3\ \Omega
```

Pérdidas rotacionales (fricción + ventilación + núcleo) = **1100 W**, constantes.
Opera con **s = 0.022**.

---

**Paso 1 — Velocidades**

```math
n_s=\frac{120(60)}{4}=1800\ \text{rpm}\qquad \omega_s=\frac{2\pi(1800)}{60}=188.5\ \text{rad/s}
```

```math
n=1800(1-0.022)=\mathbf{1760.4\ \text{rpm}}\qquad \omega=184.3\ \text{rad/s}
```

**Paso 2 — Impedancia de la rama de campo** (paralelo de $jX_M$ con la rama del rotor)

```math
\mathbf Z_2=\frac{R_2'}{s}+jX_2'=\frac{0.332}{0.022}+j0.464=15.09+j0.464\ \Omega
```

```math
\mathbf Z_f=\frac{(j26.3)(15.09+j0.464)}{15.09+j26.764}=\mathbf{11.057+j6.690\ \Omega}
```

**Paso 3 — Impedancia total y corriente**

```math
\mathbf Z_{tot}=(0.641+j1.106)+(11.057+j6.690)=11.698+j7.796=14.058\angle33.68^\circ\ \Omega
```

```math
V_\phi=\frac{460}{\sqrt3}=265.6\ \text{V}
```

```math
\mathbf I_1=\frac{265.6\angle0^\circ}{14.058\angle33.68^\circ}=\mathbf{18.89\angle{-33.68^\circ}\ A}
```

```math
\text{fp}=\cos(33.68^\circ)=\mathbf{0.832\ \text{atrasado}}
```

**Paso 4 — Potencias** (¡en cascada, siguiendo el diagrama!)

```math
P_{ent}=3V_\phi I_1\cos\varphi=3(265.6)(18.89)(0.832)=\mathbf{12\,525\ W}
```

```math
P_{SCL}=3I_1^2R_1=3(18.89)^2(0.641)=\mathbf{686\ W}
```

```math
P_{AG}=3I_1^2\,\text{Re}(\mathbf Z_f)=3(18.89)^2(11.057)=\mathbf{11\,839\ W}
```

✔ Verificación: $12\,525-686=11\,839$ ✔

```math
P_{RCL}=s\,P_{AG}=0.022(11\,839)=\mathbf{260\ W}
```

```math
P_{conv}=(1-s)P_{AG}=0.978(11\,839)=\mathbf{11\,578\ W}
```

```math
P_{sal}=P_{conv}-P_{rot}=11\,578-1100=\mathbf{10\,478\ W}=\mathbf{14.05\ HP}
```

**Paso 5 — Pares**

```math
\tau_{ind}=\frac{P_{AG}}{\omega_s}=\frac{11\,839}{188.5}=\mathbf{62.81\ \text{N}\cdot\text{m}}
```

```math
\tau_{carga}=\frac{P_{sal}}{\omega}=\frac{10\,478}{184.3}=\mathbf{56.84\ \text{N}\cdot\text{m}}
```

*(La diferencia de 6 N·m es el par que consumen las pérdidas rotacionales.)*

**Paso 6 — Eficiencia**

```math
\eta=\frac{10\,478}{12\,525}=\mathbf{83.7\ \%}
```

> 💡 **Truco de $\mathbf Z_f$:** una vez calculada $\mathbf Z_f$, se tiene
> $P_{AG}=3I_1^2\,\text{Re}(\mathbf Z_f)$ **sin necesidad de calcular $I_2'$**. Ahorra un
> paso completo y es menos propenso a error. Úsalo siempre.

---

## 5.7 Curva par-velocidad y par máximo

### 5.7.1 La curva

```
  τ │
    │      ╭──╮ ← τ_max (par de desenganche, breakdown)
    │     ╱    ╲
    │   ╱       ╲
    │ ╱          ╲   ← ZONA DE OPERACIÓN NORMAL
    │╱  τ_arranque╲     (casi lineal, muy inclinada)
    ●              ╲
    │               ╲
    └────────────────●──────► n
   n=0             n_s
   s=1              s=0
```

**Tres puntos que hay que saber nombrar:**

| Punto | Nombre en español | Nombre en inglés |
|---|---|---|
| $s=1$ | par de **arranque** | *locked-rotor torque* / *starting torque* |
| pico | par **máximo** o de **desenganche** | *breakdown torque* / *pull-out torque* |
| $s\approx0.03$ | par **nominal** (a plena carga) | *full-load torque* |
| valle antes del pico | par **mínimo** | *pull-up torque* |

**La zona de operación normal** es el tramo casi recto entre $s=0$ y $s\approx0.05$. Ahí la
curva es tan **inclinada** que grandes cambios de par producen pequeños cambios de
velocidad: por eso un motor de inducción se comporta como un motor de **velocidad casi
constante**, igual que el shunt de CD (§3.8.1).

### 5.7.2 Ecuación del par (con equivalente de Thévenin)

Se aplica Thévenin al circuito visto desde la rama del rotor:

```math
\mathbf V_{TH}=\mathbf V_\phi\frac{jX_M}{R_1+j(X_1+X_M)} \qquad \mathbf Z_{TH}=R_{TH}+jX_{TH}=\frac{jX_M(R_1+jX_1)}{R_1+j(X_1+X_M)}
```

```math
\boxed{\tau_{ind}=\frac{3\,V_{TH}^2\,\dfrac{R_2'}{s}}{\omega_s\left[\left(R_{TH}+\dfrac{R_2'}{s}\right)^2+(X_{TH}+X_2')^2\right]}}
```

**Con los datos del §5.6:**

```math
V_{TH}=254.8\ \text{V},\qquad \mathbf Z_{TH}=0.590+j1.075\ \Omega
```

### 5.7.3 Par máximo y deslizamiento de par máximo

Derivando e igualando a cero (o por máxima transferencia de potencia: ocurre cuando
$\frac{R_2'}{s}=\lvert Z_{TH}+jX_2' \rvert$):

```math
\boxed{s_{max}=\frac{R_2'}{\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}}}
```

```math
\boxed{\tau_{max}=\frac{3\,V_{TH}^2}{2\,\omega_s\left[R_{TH}+\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}\right]}}
```

**Con los datos del §5.6:**

```math
s_{max}=\frac{0.332}{\sqrt{0.590^2+1.539^2}}=\mathbf{0.201}\quad\Rightarrow\quad n=1437\ \text{rpm}
```

```math
\tau_{max}=\mathbf{230.8\ \text{N}\cdot\text{m}}\qquad \tau_{arranque}=\mathbf{106.6\ \text{N}\cdot\text{m}}\qquad \tau_{nom}=62.8\ \text{N}\cdot\text{m}
```

**Relaciones características:** $\dfrac{\tau_{max}}{\tau_{nom}}=3.67$ y
$\dfrac{\tau_{arr}}{\tau_{nom}}=1.70$. Valores muy típicos de un motor NEMA clase B.

### 🔑 Los dos resultados más importantes de la unidad

#### (1) $\tau_{max}$ NO depende de $R_2'$ — pero $s_{max}$ SÍ

Mira las fórmulas: $R_2'$ aparece en $s_{max}$ pero **no aparece en $\tau_{max}$**.

> **Aumentar la resistencia del rotor MUEVE el pico de par hacia deslizamientos mayores
> (velocidades menores) sin cambiar su altura.**

**Demostración numérica con nuestro motor:**

| Resistencia del rotor | $s_{max}$ | $n$ del pico | $\tau_{max}$ | $\tau_{arranque}$ |
|---|---|---|---|---|
| $R_2'$ (original) | 0.201 | 1437 rpm | **230.8 N·m** | 106.6 N·m |
| $2R_2'$ | 0.403 | 1075 rpm | **230.8 N·m** | **174.1 N·m** |
| $3R_2'$ | 0.604 | 712 rpm | **230.8 N·m** | **210.7 N·m** |

**Triplicar $R_2'$ casi duplicó el par de arranque sin cambiar el par máximo.**

🔧 **Esto explica dos tecnologías completas:**
- El **rotor devanado con reóstato**: se arranca con resistencia máxima (par de arranque
  enorme, corriente moderada) y se va quitando conforme acelera.
- Las **clases NEMA** (§5.8): las de alto par de arranque simplemente tienen barras de
  rotor más resistivas o de doble jaula.

#### (2) El par es proporcional al CUADRADO del voltaje

```math
\tau\propto V_{TH}^2\propto V_\phi^2
```

| Voltaje aplicado | Par disponible |
|---|---|
| 100 % | 100 % |
| 80 % | **64 %** |
| 65 % | **42 %** |
| 57.7 % (arranque Y-Δ) | **33 %** |

> 🔴 **Consecuencias prácticas gravísimas:**
> - Un motor alimentado con **10 % de bajo voltaje pierde 19 % de su par máximo** y puede
>   no arrancar su carga, o calarse bajo pico de carga. La caída de voltaje en cables largos
>   es una causa común de motores quemados.
> - **Todo método de arranque a voltaje reducido paga con par de arranque reducido al
>   cuadrado** (§5.9). No hay comida gratis.

---

## 5.8 Clases NEMA y selección

Las clases NEMA (letras A, B, C, D) definen la **forma de la curva par-velocidad** mediante
el diseño de las barras del rotor.

| Clase | $\tau_{arranque}$ | $I_{arranque}$ | Deslizamiento nominal | Rotor | Aplicación típica |
|---|---|---|---|---|---|
| **A** | normal (1.5–1.75×) | **alta** | < 5 % | barras de baja resistencia, ranura poco profunda | máquinas-herramienta; poco usada |
| **B** | normal (1.5×) | **normal** | < 5 % | ranura profunda | **EL ESTÁNDAR** — bombas, ventiladores, compresores (≈ 80 % del mercado) |
| **C** | **alto** (2–2.5×) | normal | < 5 % | **doble jaula** | bandas transportadoras cargadas, trituradoras, compresores de pistón |
| **D** | **muy alto** (2.75–3×) | baja | **5–13 %** (¡alto!) | barras de **alta resistencia** | punzonadoras, cizallas, malacates, cargas con volante de inercia |

**Cómo se logra físicamente** (conecta con §1.6 y con el efecto piel de tu Electrónica):

En el **arranque**, $f_r=60$ Hz. A esa frecuencia el **efecto piel** empuja la corriente a la
parte **superior** de la barra (la más cercana al entrehierro), donde la sección es menor →
**resistencia efectiva alta** → buen par de arranque.
En **marcha**, $f_r\approx1.7$ Hz. Sin efecto piel, la corriente usa **toda** la barra →
**resistencia baja** → poco deslizamiento y alta eficiencia.

> 🔑 **La doble jaula (clase C) es un motor que ajusta automáticamente su propia resistencia
> rotórica según la velocidad.** Consigue lo mejor de los dos mundos sin escobillas ni
> control. Es ingeniería preciosa.

### Cómo elegir un motor (checklist práctico) 🔧

1. **Par requerido por la carga** en todo el rango de velocidad, incluyendo el arranque.
   Recuerda §0.5.5: una bomba centrífuga arranca casi sin par ($\tau\propto n^2$); una banda
   cargada arranca con par pleno.
2. **Potencia:** $P=\tau\omega$ en el punto de operación. Deja margen (factor de servicio).
3. **Ciclo de trabajo:** ¿arranca 2 veces al día o 20 por hora? Los arranques son lo que
   calienta un motor.
4. **Ambiente:** grado IP, temperatura, altitud (sobre 1000 msnm hay que **derratear**),
   atmósfera explosiva.
5. **Método de arranque disponible** según lo que permita la red y el proveedor de energía.
6. **Inercia de la carga** referida al eje del motor (conecta con **Mecanismos**): si $J$ es
   grande, el arranque es largo y el motor se calienta.

---

## 5.9 Arranque

### El problema

En el arranque $s=1$, luego $R_2'/s=R_2'$: la impedancia total es **mínima**.

**Con el motor del §5.6:** $I_{arranque}=144.5\ \text{A}$ contra $I_{nom}=18.9$ A
→ **7.65 veces la corriente nominal**. Valores de 5 a 8× son la norma.

**Los tres daños:**
1. **Caída de voltaje en la red** (parpadeo de luces, otros equipos que fallan). CFE lo
   limita contractualmente.
2. **Calentamiento del motor** (si el arranque es largo o repetido).
3. **Golpe mecánico**: el par de arranque llega de golpe y castiga acoplamientos, bandas,
   engranes y la carga.

### Letra de código NEMA

La placa trae una **letra de código** que indica los **kVA de rotor bloqueado por HP**:

| Letra | kVA/HP |
|---|---|
| B | 3.15 – 3.55 |
| F | 5.0 – 5.6 |
| **G** | 5.6 – 6.3 |
| J | 7.1 – 8.0 |

```math
S_{arranque}=(\text{HP})\times(\text{kVA/HP})\qquad I_{arranque}=\frac{S_{arranque}}{\sqrt3\,V_L}
```

### Los métodos de arranque

| Método | Voltaje al motor | **Par** (rel.) | **Corriente de línea** (rel.) | Comentario |
|---|---|---|---|---|
| **Directo (DOL)** | 100 % | **100 %** | **100 %** | el más simple y barato; solo si la red aguanta |
| **Estrella-Triángulo (Y-Δ)** | 57.7 % | **33 %** | **33 %** | clásico, barato; **exige motor con 6 terminales y que opere en Δ**; hay un transitorio al conmutar |
| **Autotransformador** | 50/65/80 % (tap) | $x^2$ | $x^2$ | mejor relación par/corriente que Y-Δ; más caro |
| **Resistencias/reactancias estatóricas** | $x$ | $x^2$ | $x$ | **peor**: la corriente solo baja $x$ pero el par baja $x^2$ |
| **Arrancador suave (*soft starter*)** | rampa continua con tiristores | rampa | rampa | electrónico, sin escalones; muy usado hoy |
| **Variador de frecuencia (VFD)** | $V$ **y** $f$ variables | **hasta 150 % con corriente nominal** | ≈ **100 %** | 🏆 **el mejor**: arranque suave con par pleno, y además control de velocidad |

### 📐 Por qué el arranque Y-Δ da exactamente 1/3

Un motor diseñado para operar en **Δ** a 460 V se arranca conectado en **Y**:

1. En Y, cada devanado recibe $V_L/\sqrt3=57.7\%$ de lo que recibiría en Δ.
2. La corriente **de fase** baja en $\sqrt3$ (porque el voltaje bajó en $\sqrt3$).
3. Y además, en Y la corriente de línea **es igual** a la de fase, mientras que en Δ era
   $\sqrt3$ veces mayor. **Otro factor $\sqrt3$.**
4. Total: $I_{L,Y}=\dfrac{I_{L,\Delta}}{\sqrt3\cdot\sqrt3}=\dfrac{I_{L,\Delta}}{3}$ ✔
5. Y el par, que va con $V^2$: $\tau_Y=(0.577)^2\tau_\Delta=\dfrac{\tau_\Delta}{3}$ ✔

> 🔴 **Limitación fatal de Y-Δ:** con solo 33 % del par de arranque, **no sirve para cargas
> que arrancan con par alto** (bandas cargadas, compresores de pistón, trituradoras). Solo
> para cargas que arrancan casi en vacío: **bombas centrífugas y ventiladores**. Elegirlo
> mal significa que el motor nunca acelera y se quema. Es un error real y caro.

### Protecciones obligatorias 🔧

- **Térmica / sobrecarga** (relé bimetálico o electrónico): protege el aislamiento del
  devanado. Se ajusta al $I_{nom}$ × factor de servicio.
- **Cortocircuito** (fusibles o interruptor magnético): actúa en milisegundos.
- **Falta de fase (*single phasing*)**: si se pierde una fase, el motor sigue girando pero
  las otras dos toman ~$\sqrt3$ veces más corriente y **se quema en minutos**. Es la falla
  más común y destructiva.
- **Bajo voltaje**: recuerda $\tau\propto V^2$.

---

## 5.10 Control de velocidad y variadores de frecuencia

De $n=\dfrac{120f}{P}(1-s)$ hay exactamente **tres** perillas: $f$, $P$ y $s$.

### (a) Cambio del número de polos

- Devanado **Dahlander** (conmutación de polos): da relación 2:1 (por ejemplo 1800/900 rpm).
- Solo **velocidades discretas**, pero simple y eficiente.
- Uso: ventiladores de 2 velocidades, lavadoras antiguas.

### (b) Control por deslizamiento — **los métodos malos**

- **Bajar el voltaje**: baja el par ($\propto V^2$) y sube $s$ para el mismo par. La energía
  extra se quema en el rotor. Solo sirve con cargas de par cuadrático (ventiladores) y en
  potencias pequeñas.
- **Resistencia rotórica** (solo rotor devanado): funciona bien pero **quema la energía en
  el reóstato**. A media velocidad, $s=0.5$ → **50 % de la potencia del entrehierro se
  disipa** (§5.5).
- **Recuperación de deslizamiento (*Scherbius* estático)**: en vez de quemar la potencia del
  rotor, se rectifica y se **devuelve a la red**. Es la idea del **DFIG** eólico. 🔧

### (c) 🏆 Variación de frecuencia (VFD / variador / inversor) — el método correcto

**Estructura de un VFD:**

```
   Red 3φ ──►[RECTIFICADOR]──►[BUS CD + capacitor]──►[INVERSOR IGBT]──► Motor
              (diodos)          (filtro)              (PWM, V y f variables)
```

#### Control escalar V/f = constante

Recuerda §2.3: $B_{max}\propto V/f$. Para que el flujo (y con él el par disponible) no cambie
al variar la frecuencia, hay que variar $V$ **proporcionalmente**:

```math
\boxed{\frac{V}{f}=\text{constante}}
```

**Ejemplo:** un motor de 460 V / 60 Hz tiene $V/f=7.67$ V/Hz. Para operar a 30 Hz
(900 rpm síncronas) hay que aplicarle $30\times7.67=230$ V.

**Las dos zonas de operación:**

```
  V, τ │
       │  ZONA DE PAR CONSTANTE  │  ZONA DE POTENCIA CONSTANTE
   V_n ┤            ___________──┼──────────────  V saturado en V_nom
       │      _____/             │
       │  ___/     τ = cte       │╲   τ ∝ 1/f  (debilitamiento de campo)
       │ /                       │ ╲___
       └─────────────────────────┴──────────────► f
      0                        f_nom (60 Hz)
```

- **Debajo de $f_{nom}$:** $V/f$ constante → **par constante disponible**.
- **Arriba de $f_{nom}$:** no se puede subir más el voltaje (ya está en el nominal) →
  $V/f$ baja → el flujo baja → **par disponible cae como $1/f$** → **potencia constante**.
  Se llama **debilitamiento de campo** (*field weakening*).

> 🔑 **¿Te suena?** Es exactamente el mismo diagrama de dos zonas del motor de CD (§3.9.2).
> **Control por voltaje de armadura ↔ control $V/f$ debajo de la base;
> control por reóstato de campo ↔ debilitamiento de campo arriba de la base.**
> La analogía es completa, y no es casualidad.

**Compensación de par a baja frecuencia (*boost*):** a 2–5 Hz, la caída $I_1R_1$ ya no es
despreciable comparada con $V$, y el flujo real cae. Los VFD aplican un **refuerzo de
voltaje** (*torque boost*) en baja frecuencia para compensarlo.

#### Control vectorial (FOC — *Field Oriented Control*)

El control V/f es "de lazo abierto": bueno para bombas y ventiladores, pero no da par
preciso a velocidad cero ni respuesta dinámica rápida.

**El FOC** descompone la corriente del estator en dos componentes ortogonales usando las
transformaciones de **Clarke** ($abc\to\alpha\beta$) y **Park** ($\alpha\beta\to dq$),
referidas al **flujo del rotor**:

- $i_d$ → controla el **flujo** (equivale a la corriente de campo $I_F$ de una máquina de CD)
- $i_q$ → controla el **par** (equivale a la corriente de armadura $I_A$)

> 🔑 **Qué logra el FOC, dicho sin matemáticas:** hace que un motor de inducción o un PMSM
> **se comporte exactamente como un motor de CD de excitación separada**, donde par y flujo
> se controlan de forma independiente.
> **Todo el control moderno de motores de CA es el intento — exitoso — de recuperar la
> controlabilidad que tenía el motor de CD, sin sus escobillas.** Es la frase que resume
> §3.11, §5.10 y §6.4.

🔧 Esto lo implementarás si llevas **Control** o **Robótica**: las transformaciones de Clarke
y Park son **álgebra lineal pura** (cambios de base con matrices de rotación), justo lo que
viste en Álgebra Lineal.

**Cuidados con VFD:** armónicas hacia la red (se mitigan con reactores de línea), $dv/dt$
alto que estresa el aislamiento del motor, **corrientes de eje** que dañan rodamientos (se
usan rodamientos aislados o anillos de puesta a tierra), y necesidad de **ventilación
forzada** si el motor opera mucho tiempo a baja velocidad (su ventilador propio gira lento).

---

## 5.11 Determinación de parámetros: las tres pruebas

**Analogía directa con §2.7:** el motor de inducción es un transformador, así que sus
pruebas son las mismas + una de CD.

### (1) Prueba de CD → $R_1$

Se aplica **CD** entre dos terminales del estator y se mide $V$ e $I$.

```math
R_1=\frac{V_{CD}}{2\,I_{CD}}\ \ (\text{si es Y}) \qquad\qquad R_1=\frac{3V_{CD}}{2I_{CD}}\ \ (\text{si es }\Delta)
```

📐 En Y se miden **dos** devanados en serie: $R_{medida}=2R_1$.
En Δ se mide un devanado en paralelo con los otros dos en serie:
$R_{medida}=\frac{R_1(2R_1)}{3R_1}=\frac{2}{3}R_1$.

**Por qué CD:** sin frecuencia no hay reactancia, ni voltaje inducido en el rotor. Se aísla
la resistencia pura.

### (2) Prueba de vacío → $X_1+X_M$ y pérdidas rotacionales

Motor girando **sin carga**, a voltaje y frecuencia nominales. Se mide $V$, $I$, $P$.

- $s\approx0$ → $R_2'/s\to\infty$ → la rama del rotor está prácticamente **abierta**.
- Se ve $R_1+jX_1+jX_M$, dominado por $X_M$.

```math
\lvert Z_{vacío} \rvert=\frac{V_\phi}{I_\phi}\approx X_1+X_M
```

```math
P_{vacío}=3I^2R_1+P_{rot}\quad\Rightarrow\quad P_{rot}=P_{vacío}-3I^2R_1
```

**Equivale a la prueba de circuito abierto del transformador.**

### (3) Prueba de rotor bloqueado → $R_2'$ y $X_1+X_2'$

Se **traba el rotor** mecánicamente ($s=1$) y se aplica voltaje reducido hasta corriente
nominal.

> ⚠️ Se hace a **frecuencia reducida (típicamente 25 % de $f_{nom}$, o sea 15 Hz)** para que
> la distribución de corriente en las barras sea la de operación normal y no la del efecto
> piel de arranque. Luego se escalan las reactancias: $X_{60Hz}=\dfrac{60}{f_{prueba}}X_{prueba}$.

```math
\lvert Z_{RB} \rvert=\frac{V_\phi}{I_\phi}\qquad R_{RB}=\frac{P_{RB}}{3I^2}=R_1+R_2'\ \Rightarrow\ \boxed{R_2'=R_{RB}-R_1}
```

```math
X_{RB}=\sqrt{\lvert Z_{RB} \rvert^2-R_{RB}^2}=X_1+X_2'\ \ (\text{corregida a 60 Hz})
```

**Equivale a la prueba de cortocircuito del transformador.**

### Reparto de $X_1$ y $X_2'$ (regla empírica de NEMA)

La prueba solo da la **suma**. El reparto se hace por clase:

| Clase NEMA | $X_1$ | $X_2'$ |
|---|---|---|
| Rotor devanado | 50 % | 50 % |
| A | 50 % | 50 % |
| **B** | **40 %** | **60 %** |
| C | 30 % | 70 % |
| D | 50 % | 50 % |

Finalmente, con $X_1$ conocida se despeja $X_M=\lvert Z_{vacío} \rvert-X_1$.

---

## 5.12 Motores de inducción monofásicos

🔧 **Todos los motores de tu casa** son de este tipo: refrigerador, licuadora, lavadora,
bomba de agua, ventilador de techo, extractor.

### 🔴 El problema: no arrancan solos

Un solo devanado monofásico produce un campo **pulsante**, no giratorio: crece, se anula,
crece al revés — **siempre sobre el mismo eje**.

### 📐 Teoría del doble campo giratorio

Un campo pulsante se descompone en **dos campos giratorios de mitad de amplitud girando en
sentidos opuestos**:

```math
B_M\sin(\omega t)\cos(\theta)=\underbrace{\tfrac12 B_M\sin(\omega t-\theta)}_{\text{gira hacia }+}+\underbrace{\tfrac12 B_M\sin(\omega t+\theta)}_{\text{gira hacia }-}
```

*(Es la identidad $\sin A\cos B=\tfrac12[\sin(A-B)+\sin(A+B)]$.)*

**Consecuencias:**
- **En reposo:** cada campo produce el mismo par en sentido contrario → **par neto = CERO**.
  El motor zumba pero no arranca.
- **Si lo empujas** (con la mano, en un ventilador viejo): ahora el deslizamiento respecto al
  campo directo es pequeño ($s$) y respecto al inverso es grande ($2-s$). El par directo
  gana ampliamente y el motor **acelera solo, en el sentido en que lo empujaste**.
- **En marcha** el campo inverso sigue existiendo: produce **par de frenado, pérdidas extra
  y un par pulsante a $2f$** (el zumbido y la vibración característicos de estos motores).

**Por eso un motor monofásico siempre es menos eficiente, más ruidoso y más grande que un
trifásico de la misma potencia.**

### Los métodos de arranque

Todos hacen lo mismo: **crear artificialmente una segunda fase** para tener un campo
giratorio (aunque sea imperfecto) durante el arranque.

| Tipo | Cómo arranca | Par de arranque | Uso típico |
|---|---|---|---|
| **Fase partida** (*split-phase*) | segundo devanado (auxiliar) **más resistivo y con menos vueltas** → su corriente se desfasa ~30° | bajo (1.5–2×) | ventiladores pequeños, esmeriles, bombas ligeras |
| **Capacitor de arranque** (CSIR) | capacitor en serie con el devanado auxiliar → desfase cercano a **90°** | **alto (3–4.5×)** | compresores de refrigerador, bombas, con carga al arrancar |
| **Capacitor permanente** (PSC) | capacitor pequeño que **queda conectado siempre** | bajo (0.5–1×) | ventiladores de techo, extractores, manejadoras de aire |
| **Capacitor de arranque y marcha** (CSCR) | **dos** capacitores: uno grande que se desconecta y uno pequeño permanente | alto | lo mejor: alto par + buen fp + poca vibración |
| **Polo sombreado** (*shaded pole*) | espira de cobre en cortocircuito en parte del polo, que retrasa el flujo local | **muy bajo** | ventiladores de microondas, hornos, relojes. Muy barato, muy ineficiente (<30 %) |

**El interruptor centrífugo:** en los tipos con devanado de arranque, un interruptor
mecánico (o un relé de corriente/voltaje) **desconecta el devanado auxiliar al ~75 % de la
velocidad**. Si ese interruptor falla cerrado, el devanado auxiliar **se quema en minutos**.
🔧 *Es la falla #1 de los motores monofásicos y la razón del clásico "clic" al arrancar y al
parar un motor de bomba.*

**Inversión de giro:** se invierten las conexiones **del devanado auxiliar solamente** (no
las del principal). En un polo sombreado **no se puede invertir** el giro: lo define la
posición física de la espira de sombra.

---

## 5.13 Otros modos y variantes

### Generador de inducción

Si se hace girar el rotor **por encima** de $n_s$ (con una turbina, un motor de combustión o
el viento), entonces $s<0$: el par se invierte y la máquina **entrega** potencia activa.

**Requisito crítico:** necesita una fuente externa de **potencia reactiva** para magnetizarse
(la red, o un banco de capacitores en el caso aislado). **Un generador de inducción no puede
arrancar solo en isla** sin capacitores y magnetismo remanente.

🔧 **Uso:** minihidráulicas, recuperación de energía y, sobre todo, **aerogeneradores**
(directamente o como DFIG). Ventaja: es un motor de inducción común, barato y sin
sincronización.

### Motor de inducción lineal (LIM)

Si "desenrollas" el estator en una línea recta, el campo ya no gira: **se traslada**. El
"rotor" (una placa de aluminio o cobre) es empujado linealmente.

🔧 Uso: trenes **Maglev**, catapultas de portaaviones (EMALS), transportadores de equipaje,
puertas automáticas. Es exactamente la misma física de esta unidad, en coordenadas
cartesianas en vez de polares.

### Cómo leer una placa de datos 🔧

Ver [`09-glosario-y-placa-de-datos.md`](09-glosario-y-placa-de-datos.md) para el detalle
completo, pero lo esencial:

```
  HP: 25          V: 460/230        FLA: 30.8/61.6      Hz: 60
  RPM: 1760       PH: 3             SF: 1.15            CODE: G
  NEMA DESIGN: B  INSUL CLASS: F    AMB: 40°C           DUTY: CONT
  EFF: 93.6 %     PF: 0.85          FRAME: 284T         IP: 55
```

- **RPM 1760** con 60 Hz → $n_s=1800$ → **4 polos**, $s=2.2$ % ✔
- **460/230 V**: puede conectarse en serie (alta) o paralelo (baja). La corriente se duplica
  en 230 V.
- **SF 1.15**: puede entregar 15 % más de potencia continua sin dañarse, **pero con menor
  vida del aislamiento**. No es margen para diseñar; es margen de emergencia.
- **CODE G**: 5.6–6.3 kVA/HP en rotor bloqueado → $I_{arr}\approx\dfrac{25\times6\times1000}{\sqrt3(460)}\approx188$ A ≈ 6.1× la nominal.
- **INSUL F**: soporta 155 °C de temperatura total. Ver §9.

---

## 5.14 Problemas propuestos

**P5.1** Un motor de inducción de 6 polos, 60 Hz, gira a 1164 rpm a plena carga. Halla
$n_s$, $s$, $f_r$ y la velocidad de deslizamiento.

**P5.2** Un motor de 460 V, 4 polos, 60 Hz, tiene $P_{AG}=48$ kW con $s=0.03$. Halla
$P_{RCL}$, $P_{conv}$, $\tau_{ind}$, y si $P_{rot}=1.2$ kW, halla $P_{sal}$ y $\tau_{carga}$.

**P5.3** Motor trifásico de 208 V, 4 polos, Y, 60 Hz. Parámetros por fase:
$R_1=0.20\ \Omega$, $R_2'=0.12\ \Omega$, $X_1=0.41\ \Omega$, $X_2'=0.41\ \Omega$,
$X_M=15.0\ \Omega$, $P_{rot}=300$ W. Con $s=0.05$, halla: $\mathbf I_1$, fp, $P_{ent}$,
$P_{AG}$, $\tau_{ind}$, $P_{sal}$ y $\eta$.

**P5.4** Para el motor de P5.3, halla $V_{TH}$, $Z_{TH}$, $s_{max}$, $\tau_{max}$ y
$\tau_{arranque}$.

**P5.5** 🔴 Un motor de inducción opera a 460 V y su par máximo es 250 N·m. Por una caída de
voltaje en la línea, opera a 414 V. (a) ¿Cuál es el nuevo par máximo? (b) Si su carga exige
200 N·m, ¿qué pasa? (c) ¿Cambia el $s_{max}$?

**P5.6** Un motor de 50 HP, 460 V, código G, se va a arrancar en Y-Δ. Halla la corriente de
arranque en DOL y en Y-Δ, y el par relativo en cada caso. Si la carga necesita 60 % del par
nominal para arrancar y $\tau_{arr,DOL}=1.5\,\tau_{nom}$, ¿funcionará el arranque Y-Δ?

**P5.7** Pruebas sobre un motor de 220 V, 3φ, 4 polos, Y, 60 Hz, clase B:
- CD: 13.6 V, 28.0 A (entre dos terminales)
- Vacío: 220 V, 8.17 A, 420 W
- Rotor bloqueado (a 15 Hz): 24.6 V, 27.9 A, 720 W

Halla $R_1$, $R_2'$, $X_1$, $X_2'$, $X_M$ y $P_{rot}$.

**P5.8** 🔧 Un ventilador consume 15 kW a 1750 rpm. Se quiere bajar a 1400 rpm.
(a) ¿Qué potencia consumirá? (b) ¿Cuánto ahorras al año operando 6000 h a 2.50 MXN/kWh?
(c) ¿Por qué hacerlo con un VFD y no con una compuerta de estrangulación?

**P5.9** 🔴 ¿Por qué un motor monofásico no arranca solo, y por qué SÍ sigue girando si lo
empujas con la mano? Explica con la teoría del doble campo giratorio.

<details>
<summary><b>Respuestas</b></summary>

**P5.1** $n_s=120(60)/6=1200$ rpm. $s=(1200-1164)/1200=\mathbf{0.03}$ (3 %).
$f_r=0.03(60)=\mathbf{1.8\ Hz}$. $n_{desl}=1200-1164=\mathbf{36\ \text{rpm}}$.

**P5.2** $P_{RCL}=sP_{AG}=0.03(48\,000)=\mathbf{1440\ W}$.
$P_{conv}=0.97(48\,000)=\mathbf{46\,560\ W}$.
$\omega_s=188.5$ rad/s → $\tau_{ind}=48\,000/188.5=\mathbf{254.6\ \text{N}\cdot\text{m}}$.
$P_{sal}=46\,560-1200=\mathbf{45\,360\ W}$ (60.8 HP).
$n=1800(0.97)=1746$ rpm → $\omega=182.8$ rad/s → $\tau_{carga}=45\,360/182.8=\mathbf{248.1\ \text{N}\cdot\text{m}}$.

**P5.3** $V_\phi=208/\sqrt3=120.1$ V; $\omega_s=188.5$ rad/s.
$\mathbf Z_2=0.12/0.05+j0.41=2.40+j0.41$.
$\mathbf Z_f=\dfrac{(j15)(2.40+j0.41)}{2.40+j15.41}=2.220+j0.7449\ \Omega$.
$\mathbf Z_{tot}=(0.20+j0.41)+(2.220+j0.7449)=2.420+j1.1549=2.682\angle25.51^\circ$.
$\mathbf I_1=120.1/2.682=\mathbf{44.78\angle{-25.51^\circ}\ A}$, **fp $=0.903$ atrasado**.
$P_{ent}=3(120.1)(44.78)(0.903)=\mathbf{14\,561\ W}$.
$P_{AG}=3(44.78)^2(2.220)=\mathbf{13\,358\ W}$.
$\tau_{ind}=13\,358/188.5=\mathbf{70.86\ \text{N}\cdot\text{m}}$.
$P_{conv}=0.95(13\,358)=12\,690$ W → $P_{sal}=12\,690-300=\mathbf{12\,390\ W}$ (16.6 HP).
$\eta=12\,390/14\,561=\mathbf{85.1\ \%}$.

**P5.4** $V_{TH}=120.1\dfrac{15.0}{\sqrt{0.20^2+15.41^2}}=\mathbf{116.88\ V}$.
$\mathbf Z_{TH}=\dfrac{(j15)(0.20+j0.41)}{0.20+j15.41}=\mathbf{0.1895+j0.4016\ \Omega}$.
$s_{max}=\dfrac{0.12}{\sqrt{0.1895^2+(0.4016+0.41)^2}}=\dfrac{0.12}{0.8334}=\mathbf{0.1440}$ ($n=1541$ rpm).
$\tau_{max}=\dfrac{3(116.88)^2}{2(188.5)(0.1895+0.8334)}=\mathbf{106.3\ \text{N}\cdot\text{m}}$.
$\tau_{arr}=\dfrac{3(116.88)^2(0.12)}{188.5[(0.1895+0.12)^2+0.8116^2]}=\mathbf{34.6\ \text{N}\cdot\text{m}}$.
*(Relación $\tau_{max}/\tau_{nom}=106.3/70.86=1.50$: este motor tiene poco margen de par.)*

**P5.5** (a) $\tau\propto V^2$: $250(414/460)^2=250(0.81)=\mathbf{202.5\ \text{N}\cdot\text{m}}$.
(b) La carga pide 200 N·m y el máximo disponible es 202.5 N·m: **está al borde del
desenganche**. Cualquier pico de carga, o una caída de voltaje un poco mayor, hará que el
motor **se cale**, la corriente suba a valores de rotor bloqueado y se **queme** si la
protección térmica no actúa. *Este es el mecanismo real por el que mueren muchos motores.*
(c) **No.** $s_{max}=\dfrac{R_2'}{\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}}$ **no contiene el
voltaje**. El pico baja de altura pero se queda en el mismo deslizamiento.

**P5.6** Código G ≈ 6.0 kVA/HP → $S_{arr}=50(6.0)=300$ kVA.
$I_{arr,DOL}=\dfrac{300\,000}{\sqrt3(460)}=\mathbf{376.5\ A}$.
En Y-Δ: $I_{arr}=376.5/3=\mathbf{125.5\ A}$ y $\tau=\dfrac{1}{3}(1.5\tau_{nom})=\mathbf{0.50\,\tau_{nom}}$.
**La carga necesita 0.60 $\tau_{nom}$ y el arranque Y-Δ solo da 0.50 $\tau_{nom}$ → NO
arranca.** El motor se quedaría zumbando en Y hasta que la protección lo dispare.
**Solución:** autotransformador al 80 % ($\tau=0.64\times1.5=0.96\,\tau_{nom}$ ✔) o un VFD.

**P5.7** *CD:* $R_1=13.6/(2\times28.0)=\mathbf{0.243\ \Omega}$.
*Rotor bloqueado:* $V_\phi=24.6/\sqrt3=14.20$ V; $\lvert Z_{RB} \rvert=14.20/27.9=0.5091\ \Omega$;
$R_{RB}=720/(3\times27.9^2)=0.3083\ \Omega$ → $R_2'=0.3083-0.243=\mathbf{0.065\ \Omega}$.
$X_{RB,15Hz}=\sqrt{0.5091^2-0.3083^2}=0.4053\ \Omega$ →
$X_{RB,60Hz}=\dfrac{60}{15}(0.4053)=1.621\ \Omega$.
Clase B → $X_1=0.40(1.621)=\mathbf{0.649\ \Omega}$, $X_2'=0.60(1.621)=\mathbf{0.973\ \Omega}$.
*Vacío:* $V_\phi=127.0$ V; $\lvert Z_{vac} \rvert=127.0/8.17=15.54\ \Omega=X_1+X_M$ →
$X_M=15.55-0.648=\mathbf{14.90\ \Omega}$.
$P_{rot}=420-3(8.17)^2(0.243)=420-48.7=\mathbf{371\ W}$.

**P5.8** (a) Ley de afinidad de un ventilador: $P\propto n^3$.
$P_2=15\left(\dfrac{1400}{1750}\right)^3=15(0.512)=\mathbf{7.68\ kW}$ — **casi la mitad**.
(b) Ahorro $=(15-7.68)(6000)=43\,920$ kWh/año → $\times\,2.50=\mathbf{109\,800}$ **MXN/año**.
(c) Con una compuerta el motor **sigue consumiendo casi lo mismo** (solo se le agrega
resistencia al flujo, como frenar un coche con el freno de mano y el acelerador a fondo).
Con el VFD **realmente se reduce la potencia entregada**. Por eso los VFD en bombas y
ventiladores se pagan solos en meses. 🔧

**P5.9** Un solo devanado produce un campo **pulsante**, que matemáticamente equivale a
**dos campos giratorios de amplitud mitad girando en sentidos opuestos**. En reposo, cada
uno ve el mismo deslizamiento ($s=1$ para ambos) y produce el mismo par en sentido
contrario → **par neto cero**.
Si lo empujas hasta una velocidad $n$, el campo directo pasa a tener un deslizamiento
pequeño $s$, mientras el inverso tiene $2-s$ (casi 2). Como el par crece mucho al bajar el
deslizamiento en la zona de operación, el par del campo directo **supera ampliamente** al
del inverso → **par neto en el sentido del empujón** → el motor acelera solo y se queda
girando. Los métodos de arranque (§5.12) solo automatizan ese "empujón" creando una segunda
fase artificial.

</details>

---

**Anterior:** [← Unidad 4](04-maquinas-sincronas.md) · **Siguiente:** [Unidad 6 — Motores especiales →](06-motores-especiales.md)
