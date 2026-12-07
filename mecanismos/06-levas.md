# 06 — Levas

> **La idea que hace distinto a este capítulo:** en los capítulos 01–05 te daban el
> mecanismo y calculabas el movimiento. **Aquí es al revés.** Tú *decides* el
> movimiento que quieres, punto por punto, y luego calculas la forma de la leva que
> lo produce.
>
> Una leva es un **mecanismo programable mecánicamente**. Es el ancestro directo del
> servo con perfil de trayectoria — y por eso este capítulo conecta con todo lo que
> vas a hacer en control de movimiento.

---

## Índice

1. [Anatomía y clasificación](#1-anatomía-y-clasificación)
2. [Nomenclatura](#2-nomenclatura)
3. [El diagrama SVAJ](#3-el-diagrama-svaj)
4. [La ley fundamental del diseño de levas](#4-la-ley-fundamental)
5. [Las leyes de movimiento, una por una](#5-las-leyes-de-movimiento)
6. [Tabla comparativa](#6-tabla-comparativa)
7. [Ángulo de presión](#7-ángulo-de-presión)
8. [Radio de curvatura y socavación](#8-radio-de-curvatura-y-socavación)
9. [Seguidor de cara plana](#9-seguidor-de-cara-plana)
10. [Trazado del perfil](#10-trazado-del-perfil)
11. [Ejemplo de diseño completo](#11-ejemplo-de-diseño-completo)
12. [Código en Python](#12-código-en-python)
13. [Errores frecuentes](#errores-frecuentes)
14. [Problemas](#problemas)

---

## 1. Anatomía y clasificación

Una leva tiene dos piezas: la **leva** (cam), que gira, y el **seguidor**
(follower), que reproduce el movimiento programado en el perfil de la leva.

```
              seguidor
                 ║
                 ║
                 ○  <- rodillo
               ╱   ╲
          ╭───●─────╮
         ╱           ╲
        │      ⊙      │   <- leva (gira alrededor de ⊙)
         ╲           ╱
          ╰─────────╯
```

### Tipos de leva

| Tipo | Descripción | Uso típico |
|---|---|---|
| **De disco (radial)** | Perfil en el contorno de un disco plano | El 90% de los casos. Árbol de levas |
| **De cuña** | Leva que se traslada en vez de rotar | Movimiento lineal a lineal |
| **Cilíndrica (de tambor)** | Ranura sobre un cilindro | Máquinas textiles, cambio de marchas |
| **De cara** | Ranura en la cara de un disco | Cierre de forma sin resorte |
| **Globoidal** | Superficie cóncava; salida oscilante | Indexadores de alta precisión |

### Tipos de seguidor

**Por la forma del contacto:**

| Forma | Ventaja | Desventaja |
|---|---|---|
| **De cuña** (knife-edge) | Sigue cualquier perfil | Se desgasta rapidísimo. Solo teórico |
| **De rodillo** | Baja fricción, alta carga | Puede haber socavación; el rodillo es una pieza más |
| **De cara plana** | Sin ángulo de presión, compacto | La leva debe ser **convexa en todo el perfil** |
| **Esférico** (hongo) | Tolera desalineación | Esfuerzo de contacto alto |

**Por el tipo de movimiento:**
- **Traslacional radial** (el eje pasa por el centro de la leva)
- **Traslacional con offset** (excéntrico) — sirve para reducir el ángulo de presión
- **Oscilante** (pivotado en un brazo)

**Por el método de cierre:**
- **Cierre de fuerza:** un **resorte** mantiene el contacto.
  ⚠️ **A alta velocidad el seguidor puede "despegarse" (*follower jump*)** si la
  aceleración negativa requerida supera lo que el resorte puede dar. Es el límite de
  rpm de un motor con árbol de levas convencional.
- **Cierre de forma:** una **ranura** o **levas conjugadas** capturan al seguidor.
  Sin riesgo de despegue, pero hay que dejar juego (*backlash*) → golpeteo.

> **Conexión con Mecatrónica:** un motor moderno con *valvetronic* o distribución
> variable electrónica está reemplazando la leva por un actuador con perfil
> programable. Todo lo de este capítulo (perfiles con jerk limitado, aceleración
> continua) **es exactamente lo que se programa en el firmware**. La física no
> cambió; solo se movió del acero al software.

---

## 2. Nomenclatura

```
                          ●  centro del rodillo
                        ╱ │ ╲
                      ╱   │   ╲       <- rodillo, radio R_r
                    ╱     │     ╲
        ┄┄┄┄┄┄┄┄┄┄╱┄┄┄┄┄┄┄●┄┄┄┄┄┄╲┄┄┄┄  curva de paso
                 ╱      ╱   ╲     ╲     (trayectoria del centro del rodillo)
                │     ╱       ╲    │
                │   ╱     ⊙     ╲  │
                │ ╱  R_b ┄┄┄┄┄┄┄  ╲│    <- circulo base (menor radio del PERFIL)
                 ╲                ╱
        R_p = R_b + R_r  <- circulo primario (menor radio de la CURVA DE PASO)
```

| Término | Símbolo | Definición |
|---|---|---|
| **Círculo base** | $R_b$ | El **menor** radio del **perfil real** de la leva |
| **Círculo primario** | $R_p = R_b + R_r$ | El menor radio de la **curva de paso** |
| **Curva de paso** | — | Trayectoria del **centro del rodillo** relativa a la leva |
| **Radio del rodillo** | $R_r$ | |
| **Elevación** | $h$ | Desplazamiento total del seguidor en un tramo |
| **Ángulo del tramo** | $\beta$ | Cuántos grados de leva dura el tramo |
| **Ángulo de presión** | $\phi$ | Entre la normal de contacto y el movimiento del seguidor |
| **Excentricidad / offset** | $e$ | Desplazamiento lateral del eje del seguidor |
| **Detenimiento** | *dwell* | Tramo donde el seguidor **no se mueve** |

> **⚠️ Confusión clásica:** la leva se diseña sobre la **curva de paso** (que es lo
> que sigue el *centro* del rodillo), y el **perfil real** que se maquina se obtiene
> desplazando esa curva $R_r$ hacia adentro. **No son la misma curva.** Si maquinas
> la curva de paso, tu leva queda $R_r$ demasiado grande en todas partes.

---

## 3. El diagrama SVAJ

Es **el documento de diseño** de una leva. Cuatro gráficas apiladas contra el ángulo
de leva $\theta$:

| Símbolo | Nombre | Unidades |
|---|---|---|
| **s** | desplazamiento (*displacement*) | mm |
| **v** | velocidad | mm/s |
| **a** | aceleración | mm/s² |
| **j** | sacudimiento (*jerk*) | mm/s³ |

```
   s │      ___________            <- sube, se detiene, baja
     │     ╱           ╲
     │____╱             ╲______
     └───────────────────────────→ θ
   v │    ╱‾╲             ╱‾╲
     │___╱   ╲___________╱   ╲___
     └───────────────────────────→
   a │   ╱╲                 ╱╲
     │__╱  ╲__╱‾╲________╱‾╲  ╲__
     └───────────────────────────→
   j │  ╱╲    ╱╲          ╱╲   ╱╲
     │_╱  ╲__╱  ╲________╱  ╲_╱  ╲
     └───────────────────────────→
```

### La distinción crítica: $\theta$ vs $t$

> **Este es EL error del capítulo. Léelo dos veces.**

Hay dos "velocidades" distintas y hay que tener clarísima la diferencia:

$$\underbrace{s' = \frac{ds}{d\theta}}_{\text{[mm/rad] — pura GEOMETRÍA}} \qquad\text{vs}\qquad \underbrace{v = \frac{ds}{dt} = \frac{ds}{d\theta}\cdot\omega = s'\,\omega}_{\text{[mm/s] — depende de las rpm}}$$

- **$s'$, $s''$, $s'''$** describen la **forma de la leva**. Si maquinas la leva y la
  guardas en un cajón, esos valores no cambian.
- **$v$, $a$, $j$** son lo que **realmente experimenta el seguidor**, y dependen de
  qué tan rápido gires la leva.

Por regla de la cadena ([cap. 00 §7](00-prerrequisitos.md#7-derivadas-la-regla-de-la-cadena-es-todo)),
con $\omega$ constante:

$$\boxed{\ v = s'\,\omega \qquad a = s''\,\omega^2 \qquad j = s'''\,\omega^3\ }$$

**Consecuencia enorme:** $a \propto \omega^2$. **Duplicar las rpm cuadruplica la
aceleración y por tanto las fuerzas.** Por eso el árbol de levas es lo primero que
limita las rpm de un motor.

---

## 4. La ley fundamental

> ### La ley fundamental del diseño de levas
>
> **La función de desplazamiento $s(\theta)$ debe ser continua, junto con sus
> derivadas primera y segunda ($v$ y $a$), a lo largo de TODO el intervalo de 360°
> — incluyendo las fronteras entre tramos.**
>
> **Corolario:** el sacudimiento $j$ debe ser **finito** en todo el ciclo (puede ser
> discontinuo, pero no infinito).

### Por qué

- **$s$ discontinua** → el seguidor tendría que teletransportarse. Imposible.
- **$v$ discontinua** → aceleración infinita → **fuerza infinita**. La leva se
  destruye.
- **$a$ discontinua** → jerk infinito → **impacto**. Ruido, vibración, fatiga,
  desgaste acelerado. La leva sobrevive, pero mal y poco.

```
   MAL:  a discontinua                BIEN: a continua
   
   a │  ┌────┐                        a │    ╱╲
     │  │    │                          │   ╱  ╲
     │──┘    └──                        │__╱    ╲__
     └───────────→ θ                    └────────────→ θ
       ↑      ↑                       jerk finito ✓
     jerk = ∞  (golpe)
```

### La trampa de las fronteras

**Lo más importante:** la ley se aplica **entre tramos**, no solo dentro de cada uno.

Si tienes `detenimiento → subida → detenimiento`, entonces en la frontera:
- Durante el detenimiento: $s = $ cte, $v = 0$, $a = 0$
- Por tanto la subida **debe empezar y terminar con $v = 0$ Y $a = 0$**

**Esto descalifica inmediatamente al movimiento armónico simple** (que tiene $a\ne0$
en los extremos) para el caso detenimiento–subida–detenimiento. Es el error que más
se comete.

> **Regla mnemotécnica de Norton:** para un caso *dwell–rise–dwell*, **usa cicloidal
> o polinomial 3-4-5**. Punto. El armónico y el parabólico están descalificados.

---

## 5. Las leyes de movimiento

En todas: $x = \theta/\beta \in [0, 1]$ es la fracción del tramo recorrida, $h$ es la
elevación.

---

### 5.1 Uniforme (velocidad constante)

$$s = h\,x \qquad s' = \frac{h}{\beta} \qquad s'' = 0$$

```
   s │      ╱                v │  ┌────┐         a │  ↑        ↓
     │    ╱                    │  │    │           │  │        │
     │  ╱                      │──┘    └──         │──┴────────┴──
     └─────→                   └─────────→         └──────────────→
                                                    a = ∞ en los extremos
```

**Veredicto: ❌ INACEPTABLE por sí sola.** La velocidad salta de 0 a $h/\beta$ de
golpe → aceleración infinita en los extremos.

**Cuándo sí se usa:** cuando el proceso *exige* velocidad constante (una banda
transportadora, un troquel que debe cortar a velocidad uniforme). Entonces se
**empalma** con tramos de aceleración suave (parabólicos o polinomiales) en los
extremos.

---

### 5.2 Parabólico (aceleración constante)

Dos mitades simétricas:

$$0 \le x \le \tfrac12: \quad s = 2h\,x^2, \qquad s' = \frac{4h\,x}{\beta}, \qquad s'' = \frac{4h}{\beta^2}$$
$$\tfrac12 \le x \le 1: \quad s = h\big[1 - 2(1-x)^2\big], \qquad s'' = -\frac{4h}{\beta^2}$$

```
   a │ ┌──────┐
     │ │      │
     │─┤      ├─────┐
     │ │      │     │
     │ └──────┴─────┘
     └──────────────→   3 saltos de aceleracion -> jerk infinito 3 veces
```

**Veredicto: ❌ MALO.** Tiene $a_{\max}$ pequeña (es su único mérito: $C_a = 4.0$, el
mínimo teórico posible), pero **tres discontinuidades de aceleración** por tramo
(inicio, medio, final) → **jerk infinito tres veces**.

**Se enseña por motivos históricos y porque aparece en exámenes.** No lo uses en un
diseño real.

---

### 5.3 Armónico simple (MAS)

$$s = \frac{h}{2}\left[1 - \cos(\pi x)\right]$$
$$s' = \frac{\pi h}{2\beta}\sin(\pi x) \qquad s'' = \frac{\pi^2 h}{2\beta^2}\cos(\pi x) \qquad s''' = -\frac{\pi^3 h}{2\beta^3}\sin(\pi x)$$

```
   a │╲                              a(0) = +π²h/2β²   ≠ 0  ✗
     │ ╲                             a(1) = −π²h/2β²   ≠ 0  ✗
     │  ╲___
     │      ╲___
     │          ╲
     └────────────→
```

**Veredicto: ⚠️ CONDICIONAL.**
- ❌ **Prohibido** para *dwell–rise–dwell*: $a \ne 0$ en los extremos → salto de
  aceleración → jerk infinito.
- ✅ **Perfecto** para *rise–return* sin detenimientos (el llamado "movimiento
  armónico de doble efecto"), porque ahí las aceleraciones de los tramos adyacentes
  empalman continuamente.

**Origen del nombre:** es la proyección de un movimiento circular uniforme sobre un
diámetro — exactamente el mismo MAS de un resorte–masa de Ecuaciones diferenciales.

---

### 5.4 Cicloidal ⭐

$$\boxed{\ s = h\left[x - \frac{1}{2\pi}\sin(2\pi x)\right]\ }$$
$$s' = \frac{h}{\beta}\left[1 - \cos(2\pi x)\right] \qquad s'' = \frac{2\pi h}{\beta^2}\sin(2\pi x) \qquad s''' = \frac{4\pi^2 h}{\beta^3}\cos(2\pi x)$$

```
   s │        ╱‾              a │   ╱╲
     │      ╱                   │  ╱  ╲
     │   ╱                      │─╱────╲──
     │_╱                        │       ╲  ╱
     └──────→                   │        ╲╱
                                └──────────→
                                a(0) = a(1) = 0  ✓✓
```

**Veredicto: ✅ EXCELENTE.** Cumple la ley fundamental:
- $s'(0) = s'(1) = 0$ ✓ (velocidad nula en los extremos)
- $s''(0) = s''(1) = 0$ ✓ **(aceleración nula en los extremos)**
- Jerk **finito y continuo** ✓ (única de las clásicas con jerk continuo)

**El precio:** $a_{\max}$ es 27% mayor que la del armónico. Más aceleración = más
fuerza = pasadores más gruesos.

**Por qué se llama cicloidal:** el desplazamiento es el que produce un punto de un
círculo rodante — una **cicloide**. Su derivada es $1-\cos$, que es la forma de la
"campana" suave.

**Uso:** es la **opción por defecto** para *dwell–rise–dwell* en maquinaria de
producción.

---

### 5.5 Polinomial 3-4-5 ⭐

$$\boxed{\ s = h\left[10x^3 - 15x^4 + 6x^5\right]\ }$$
$$s' = \frac{h}{\beta}\left[30x^2 - 60x^3 + 30x^4\right] \qquad s'' = \frac{h}{\beta^2}\left[60x - 180x^2 + 120x^3\right]$$
$$s''' = \frac{h}{\beta^3}\left[60 - 360x + 360x^2\right]$$

**De dónde sale:** se propone $s = C_0 + C_1x + \dots + C_5x^5$ y se imponen
**6 condiciones de frontera**:

$$s(0)=0,\ s'(0)=0,\ s''(0)=0,\ s(1)=h,\ s'(1)=0,\ s''(1)=0$$

Seis ecuaciones, seis coeficientes → solución única. $C_0=C_1=C_2=0$,
$C_3=10h$, $C_4=-15h$, $C_5=6h$. **Esa es toda la derivación.**

> **Esto es lo elegante del método polinomial:** puedes imponer **exactamente las
> condiciones que necesites**. ¿Quieres empalmar con un tramo de velocidad constante?
> Impones $s'(1) = v_{\text{const}}$ en vez de 0. ¿Quieres jerk cero en las
> fronteras? Agregas dos condiciones más y usas un polinomio de grado 7.

**Veredicto: ✅ EXCELENTE, y mejor que cicloidal en aceleración.**
- Cumple la ley fundamental ✓
- $a_{\max} = 5.7735\,h/\beta^2$ vs $6.2832$ del cicloidal → **8% menos aceleración**
- ❌ Jerk **discontinuo** en las fronteras (salta de 0 a $60h/\beta^3$), aunque finito

**Valores exactos:** $a_{\max} = \frac{10}{\sqrt3}\frac{h}{\beta^2} = 5.7735\frac{h}{\beta^2}$,
alcanzado en $x = \frac12 - \frac{\sqrt3}{6} = 0.21132$ (y su simétrico).

---

### 5.6 Polinomial 4-5-6-7

$$s = h\left[35x^4 - 84x^5 + 70x^6 - 20x^7\right]$$

Impone **ocho** condiciones: además de las seis anteriores, $s'''(0) = s'''(1) = 0$.

**Veredicto: ✅ El más suave de todos — jerk continuo.**
- $j(0) = j(1) = 0$ ✓ → sin ningún golpe
- ❌ Pero $a_{\max} = 7.5132\,h/\beta^2$ — **30% más que cicloidal**

**Valor exacto:** $a_{\max} = \frac{84\sqrt5}{25}\frac{h}{\beta^2} = 3.36\sqrt5\,\frac{h}{\beta^2} = 7.51319\frac{h}{\beta^2}$
en $x = \frac{5-\sqrt5}{10} = 0.276393$.

**Uso:** solo cuando el ruido y la vibración son críticos y puedes pagar el precio
en fuerza (equipo médico, instrumentación, maquinaria de precisión).

---

## 6. Tabla comparativa

Coeficientes adimensionales, tales que:

$$v_{\max} = C_v\frac{h\,\omega}{\beta}, \qquad a_{\max} = C_a\frac{h\,\omega^2}{\beta^2}, \qquad j_{\max} = C_j\frac{h\,\omega^3}{\beta^3}$$

| Ley | $C_v$ | $C_a$ | $C_j$ | $a$ en extremos | ¿*Dwell-rise-dwell*? |
|---|---|---|---|---|---|
| Uniforme | 1.000 | $\infty$ | $\infty$ | $\infty$ | ❌ Nunca |
| **Parabólico** | 2.000 | **4.000** | $\infty$ | $\ne 0$ | ❌ No |
| **Armónico** | **1.5708** | 4.9348 | $\infty$ | $\ne 0$ | ❌ No |
| **3-4-5** | 1.8750 | **5.7735** | 60.00 | $= 0$ ✓ | ✅ **Sí** |
| **Cicloidal** | 2.0000 | 6.2832 | **39.478** | $= 0$ ✓ | ✅ **Sí** |
| **4-5-6-7** | 2.1875 | 7.5132 | 52.50 | $= 0$ ✓ | ✅ **Sí (el más suave)** |

*(Valores calculados numéricamente con 2×10⁶ puntos y verificados analíticamente.)*

### Cómo leer esta tabla

- **$C_a$ bajo es bueno** → menos fuerza, pasadores más chicos, menos desgaste
- **$C_j$ bajo es bueno** → menos vibración y ruido
- **$C_v$ bajo es bueno** → menor velocidad de deslizamiento, menos desgaste

**El compromiso central:** el parabólico y el armónico tienen la menor aceleración
**pero no sirven** para *dwell-rise-dwell*. De las que sí sirven, **3-4-5 tiene la
menor aceleración** y **cicloidal el menor jerk**.

> ### 🎯 Regla de decisión práctica
>
> | Situación | Elige |
> |---|---|
> | *Dwell–rise–dwell*, caso general | **3-4-5** (menor fuerza) |
> | *Dwell–rise–dwell*, prioriza silencio | **Cicloidal** (menor jerk) |
> | Máxima suavidad, fuerza no crítica | **4-5-6-7** |
> | *Rise–return* sin detenimientos | **Armónico** (aquí sí es válido y es el mejor) |
> | El proceso exige velocidad constante | **Uniforme empalmada** con tramos polinomiales |

---

## 7. Ángulo de presión

### Definición

$\phi$ = ángulo entre la **dirección del movimiento del seguidor** y la **normal
común** en el punto de contacto (que es la línea de acción de la fuerza).

```
             ↑ direccion del seguidor
             │
             │ ) φ
             │╱  normal comun = linea de accion de la fuerza
             ●
           ╱   ╲   rodillo
```

**Por qué importa:** la fuerza que la leva ejerce sobre el seguidor va **a lo largo
de la normal**. Se descompone en:
- $F\cos\phi$ → **útil**, mueve el seguidor
- $F\sin\phi$ → **lateral**, solo carga la guía del seguidor y genera fricción

**Si $\phi$ es grande, el seguidor se atasca en su guía.** Es exactamente el mismo
problema que el ángulo de transmisión del [capítulo 01](01-fundamentos.md#8-ángulo-de-transmisión-y-toggle),
con $\phi = 90° - \mu$.

### Fórmula (seguidor de rodillo traslacional)

Con offset $e$:

$$\boxed{\ \tan\phi = \frac{s' - e}{s + \sqrt{R_p^2 - e^2}}\ }$$

Sin offset ($e = 0$):

$$\boxed{\ \tan\phi = \frac{s'}{s + R_b + R_r}\ }$$

donde $s' = ds/d\theta$ **en mm/rad** (no en mm/grado — error clásico).

### Criterio de diseño

| Tipo de seguidor | $\phi_{\max}$ recomendado |
|---|---|
| Traslacional | **30°** |
| Oscilante | 35°–45° (tolera más porque pivota) |

### Cómo reducir $\phi$

1. **Aumentar $R_b$** (el círculo base). Es lo más efectivo — $R_b$ está en el
   denominador. **Costo:** leva más grande y pesada.
2. **Aumentar $\beta$** (dar más grados de leva al tramo). Reduce $s'$.
   **Costo:** menos tiempo para el resto del ciclo.
3. **Agregar offset $e$**. Reduce $\phi$ en un sentido de giro y lo **aumenta** en el
   otro. Solo sirve si la leva gira siempre en el mismo sentido.
4. **Cambiar a seguidor de cara plana**: $\phi = 0$ siempre (§9).

---

## 8. Radio de curvatura y socavación

### El problema de la socavación (*undercutting*)

Si el radio del rodillo es **mayor** que el radio de curvatura de la curva de paso en
una zona convexa, el rodillo **no cabe** — el perfil se auto-interseca y la leva
maquinada **no reproduce el movimiento diseñado**.

```
     BIEN: R_r < ρ                    MAL: R_r > ρ  (socavacion)
     
        ╭───────╮                        ╭───────╮
       ╱  ○ ○ ○  ╲                      ╱ ⊗⊗⊗⊗⊗   ╲   <- el rodillo "se come"
      │           │                    │  ╲___╱    │      parte del perfil
       ╲         ╱                      ╲         ╱
        ╰───────╯                        ╰───────╯
     el rodillo sigue el perfil       el movimiento real ≠ el disenado
```

### Fórmula del radio de curvatura de la curva de paso

Para seguidor de rodillo traslacional radial:

$$\rho = \frac{\left[(R_p + s)^2 + (s')^2\right]^{3/2}}{(R_p+s)^2 + 2(s')^2 - (R_p+s)\,s''}$$

Y el radio del **perfil real** de la leva:

$$\rho_{\text{leva}} = \rho - R_r$$

### Criterio

$$\boxed{\ \rho_{\min} \ge 2\ \text{a}\ 3\ \times R_r\ }$$

(La condición estricta es $\rho > R_r$; el margen de 2–3× es por esfuerzo de contacto
hertziano, no solo por geometría.)

**Signo de $\rho$:** positivo = perfil convexo; negativo = cóncavo. **La socavación
solo ocurre en zonas convexas.** En zonas cóncavas el límite es distinto: el radio de
la **fresa** de maquinado debe ser menor que $|\rho|$.

### Cómo evitar la socavación

1. **Aumentar $R_b$** (otra vez — es la palanca de diseño principal)
2. **Reducir $R_r$** — pero eso aumenta el esfuerzo de contacto
3. Suavizar el movimiento (reducir $s''$)

> **Fíjate en el patrón:** aumentar $R_b$ arregla **tanto el ángulo de presión como
> la socavación**. Por eso el flujo de diseño real es: *elige el movimiento →
> calcula $\phi_{\max}$ y $\rho_{\min}$ → si alguno falla, sube $R_b$ e itera.*

---

## 9. Seguidor de cara plana

Tiene dos propiedades notables que lo hacen atractivo:

### Propiedad 1: $\phi = 0$ **siempre**

La normal a una cara plana es siempre perpendicular a la cara, o sea **paralela al
movimiento del seguidor**. Sin fuerza lateral. Nunca se atasca.

### Propiedad 2: la leva **debe ser convexa en todo el perfil**

$$\boxed{\ \rho = R_b + s + s'' > 0 \quad \text{para todo } \theta\ }$$

Si en algún punto $s''$ es muy negativa, la leva sería cóncava ahí — y una cara plana
**no puede entrar en una concavidad**. Esto impone un mínimo a $R_b$:

$$R_b > \max_\theta\left[-(s + s'')\right]$$

### Propiedad 3: la cara debe ser suficientemente ancha

El punto de contacto se desplaza lateralmente sobre la cara una distancia igual a
$s'$:

$$\boxed{\ \text{Ancho de cara} \ge 2\,|s'|_{\max} + \text{margen}\ }$$

**Ejemplo con el diseño de la §11** ($h=25$ mm, $\beta=90°$, cicloidal):

$$|s'|_{\max} = \frac{2h}{\beta} = \frac{2(25)}{\pi/2} = 31.83\ \text{mm}$$
$$\text{Ancho} \ge 2(31.83) = 63.66\ \text{mm}$$
$$R_b > \max\left[-(s+s'')\right] = 41.07\ \text{mm}$$

Compara: con seguidor de rodillo bastaba $R_b = 40$ mm. **El seguidor de cara plana
exige una leva ligeramente mayor pero elimina el ángulo de presión.** Ese es el
compromiso, y es por eso que los motores de automóvil usan seguidores de cara plana
(o "taqués") mientras que la maquinaria industrial usa rodillos.

---

## 10. Trazado del perfil

### El principio de inversión

> **Truco conceptual:** en lugar de girar la leva, **fija la leva y gira el
> seguidor alrededor de ella** en sentido contrario. Es la misma inversión
> cinemática del [capítulo 01 §6](01-fundamentos.md#6-inversión-cinemática): el
> movimiento *relativo* no cambia.

### Procedimiento gráfico

1. Traza el círculo primario de radio $R_p = R_b + R_r$.
2. Divide la circunferencia en incrementos (cada 10° o 15°).
3. Para cada ángulo $\theta_i$, mide $s(\theta_i)$ del diagrama de desplazamiento y
   márcalo **radialmente hacia afuera** desde el círculo primario. Ese punto es el
   centro del rodillo.
4. Une todos los puntos con una curva suave → **curva de paso**.
5. En cada punto, dibuja un círculo de radio $R_r$.
6. **La envolvente interior de todos esos círculos es el perfil real de la leva.**

### Forma analítica (para CNC)

Perfil de la leva en coordenadas de la leva, para giro CCW:

$$x_{\text{paso}}(\theta) = (R_p + s)\sin\theta \qquad y_{\text{paso}}(\theta) = (R_p + s)\cos\theta$$

Y el perfil real se obtiene desplazando $R_r$ a lo largo de la normal:

$$x_{\text{leva}} = x_{\text{paso}} - R_r\,n_x \qquad y_{\text{leva}} = y_{\text{paso}} - R_r\,n_y$$

donde $(n_x, n_y)$ es el vector unitario normal a la curva de paso.

**En la práctica:** exportas la curva de paso a SolidWorks o Fusion, aplicas un
*offset* de $R_r$, y de ahí sale el G-code. **No se traza a mano en la industria** —
pero saber el método de inversión te permite verificar que el software hizo lo
correcto.

---

## 11. Ejemplo de diseño completo

> **Especificación:** una leva de disco con seguidor de rodillo traslacional radial
> debe elevar 25 mm en 90° de giro, con **detenimientos antes y después**. Gira a
> $\omega = 20$ rad/s (191 rpm). Radio del rodillo $R_r = 10$ mm.
>
> Diseña el movimiento y verifica el ángulo de presión y la curvatura.

---

### Paso 1 — Elegir la ley de movimiento

Es **dwell–rise–dwell** → por la ley fundamental (§4), necesitamos $a = 0$ en ambos
extremos. Descartamos armónico y parabólico.

**Elegimos cicloidal** (buscamos mínimo jerk; si la fuerza fuera crítica, 3-4-5).

### Paso 2 — Datos

$$h = 25\ \text{mm}, \qquad \beta = 90° = \frac{\pi}{2} = 1.5708\ \text{rad}, \qquad \omega = 20\ \text{rad/s}$$

### Paso 3 — Cinemática del seguidor

$$v_{\max} = C_v\frac{h\omega}{\beta} = 2.0\,\frac{25(20)}{1.5708} = \boxed{636.6\ \text{mm/s}}$$
$$a_{\max} = C_a\frac{h\omega^2}{\beta^2} = 6.2832\,\frac{25(400)}{2.4674} = \boxed{25{,}465\ \text{mm/s}^2 = 25.46\ \text{m/s}^2}$$
$$j_{\max} = C_j\frac{h\omega^3}{\beta^3} = 39.478\,\frac{25(8000)}{3.8758} = 2.038\times10^6\ \text{mm/s}^3$$

$a_{\max} = 25.46$ m/s² son **2.6 g**. Si el seguidor pesa 0.5 kg, la fuerza de
inercia pico es $0.5(25.46) = 12.7$ N — el resorte debe dar al menos eso para que
el seguidor no se despegue.

**Comparación con otras leyes** (mismos $h$, $\beta$, $\omega$):

| Ley | $a_{\max}$ [m/s²] | ¿Válida aquí? |
|---|---|---|
| Parabólico | 16.21 | ❌ jerk ∞ |
| Armónico | 20.00 | ❌ jerk ∞ |
| 3-4-5 | **23.40** | ✅ |
| **Cicloidal** | **25.46** | ✅ (elegida) |
| 4-5-6-7 | 30.45 | ✅ |

*(Nota: cambiando a 3-4-5 se ahorraría 8% de aceleración. Válido si prefieres fuerza
sobre suavidad.)*

### Paso 4 — Proponer $R_b$ y verificar el ángulo de presión

**Prueba 1: $R_b = 40$ mm** → $R_p = 40 + 10 = 50$ mm.

Barriendo $\theta$ de 0° a 90° y evaluando $\tan\phi = s'/(s + R_p)$:

$$\boxed{\phi_{\max} = 27.37°\ \text{en}\ \theta = 41.3°}$$

**$27.37° < 30°$** ✓ **Cumple.**

*(Los valores en ese punto: $s = 10.46$ mm, $s' = 31.31$ mm/rad →
$\tan\phi = 31.31/60.46 = 0.5178$.)*

### Paso 5 — Verificar la curvatura

Con $R_b = 40$ mm, evaluando $\rho$ en todo el tramo:

$$\rho_{\min,\text{convexo}} = 39.51\ \text{mm en } \theta = 66.2°$$
$$\frac{\rho_{\min}}{R_r} = \frac{39.51}{10} = 3.95$$

**$3.95 > 3$** ✓ **Cumple con margen.** No hay socavación.

Radio del perfil real ahí: $\rho_{\text{leva}} = 39.51 - 10 = 29.51$ mm.

### Paso 6 — Alternativa más conservadora

Si quisieras $\phi_{\max} = 20°$ (por ejemplo, para una guía de seguidor barata con
mucha fricción), iterando sobre $R_b$:

| $R_b$ [mm] | $\phi_{\max}$ | $\rho_{\min}/R_r$ |
|---|---|---|
| 40.0 | 27.37° | 3.95 |
| 50.0 | 23.96° | 4.73 |
| **65.6** | **20.02°** | **6.00** |
| 80.0 | 17.35° | 7.11 |

$$\boxed{R_b = 65.6\ \text{mm da } \phi_{\max} = 20.0°}$$

**El costo:** el diámetro de la leva pasa de 80 mm a 131 mm. Más material, más
inercia rotacional, más espacio. **Ese es el compromiso de diseño real.**

### Paso 7 — Resumen del diseño

| Parámetro | Valor |
|---|---|
| Ley de movimiento | Cicloidal |
| $h$ | 25 mm |
| $\beta$ | 90° |
| $R_b$ | 40 mm |
| $R_r$ | 10 mm |
| $R_p$ | 50 mm |
| $v_{\max}$ | 636.6 mm/s |
| $a_{\max}$ | 25.46 m/s² |
| $\phi_{\max}$ | 27.37° ✓ (<30°) |
| $\rho_{\min}$ | 39.5 mm = 3.95 $R_r$ ✓ (>3) |

---

## 12. Código en Python

```python
import numpy as np
import matplotlib.pyplot as plt

# ---------- Leyes de movimiento ----------
# Cada una devuelve (s, s', s'', s''') en funcion de x = theta/beta in [0,1]
# s'  esta en unidades de h/beta   (mm/rad)
# s'' esta en unidades de h/beta^2
# s'''esta en unidades de h/beta^3

def cicloidal(x, h, beta):
    s   = h*(x - np.sin(2*np.pi*x)/(2*np.pi))
    s1  = (h/beta)     * (1 - np.cos(2*np.pi*x))
    s2  = (2*np.pi*h/beta**2) * np.sin(2*np.pi*x)
    s3  = (4*np.pi**2*h/beta**3) * np.cos(2*np.pi*x)
    return s, s1, s2, s3

def poly345(x, h, beta):
    s   = h*(10*x**3 - 15*x**4 + 6*x**5)
    s1  = (h/beta)    * (30*x**2 - 60*x**3 + 30*x**4)
    s2  = (h/beta**2) * (60*x - 180*x**2 + 120*x**3)
    s3  = (h/beta**3) * (60 - 360*x + 360*x**2)
    return s, s1, s2, s3

def poly4567(x, h, beta):
    s   = h*(35*x**4 - 84*x**5 + 70*x**6 - 20*x**7)
    s1  = (h/beta)    * (140*x**3 - 420*x**4 + 420*x**5 - 140*x**6)
    s2  = (h/beta**2) * (420*x**2 - 1680*x**3 + 2100*x**4 - 840*x**5)
    s3  = (h/beta**3) * (840*x - 5040*x**2 + 8400*x**3 - 4200*x**4)
    return s, s1, s2, s3

def armonico(x, h, beta):
    s   = (h/2)*(1 - np.cos(np.pi*x))
    s1  = (np.pi*h/(2*beta))     * np.sin(np.pi*x)
    s2  = (np.pi**2*h/(2*beta**2)) * np.cos(np.pi*x)
    s3  = -(np.pi**3*h/(2*beta**3)) * np.sin(np.pi*x)
    return s, s1, s2, s3


def analizar_leva(ley, h, beta, w, Rb, Rr, n=20001):
    """Devuelve el diccionario de diseno: v/a/j maximos, phi_max, rho_min."""
    x = np.linspace(1e-12, 1.0, n)
    s, s1, s2, s3 = ley(x, h, beta)
    Rp = Rb + Rr

    # cinematica real (multiplicar por potencias de omega)
    v, a, j = s1*w, s2*w**2, s3*w**3

    # angulo de presion (sin offset)
    phi = np.degrees(np.arctan(s1/(s + Rp)))

    # radio de curvatura de la curva de paso
    num = ((Rp + s)**2 + s1**2)**1.5
    den = (Rp + s)**2 + 2*s1**2 - (Rp + s)*s2
    rho = num/den
    rho_convexo = rho[rho > 0]

    return dict(v_max=np.abs(v).max(), a_max=np.abs(a).max(), j_max=np.abs(j).max(),
                phi_max=phi.max(), theta_phi=x[phi.argmax()]*np.degrees(beta),
                rho_min=rho_convexo.min() if rho_convexo.size else np.nan,
                a_ini=s2[0]*w**2, a_fin=s2[-1]*w**2)


# --- Ejemplo de diseno de la seccion 11 ---
h, beta, w, Rr = 25., np.pi/2, 20., 10.

print(f"{'Ley':<12}{'a_max [m/s2]':>14}{'phi_max':>10}{'rho_min/Rr':>12}"
      f"{'a(0)':>10}{'a(1)':>10}")
for nombre, ley in [('armonico', armonico), ('3-4-5', poly345),
                    ('cicloidal', cicloidal), ('4-5-6-7', poly4567)]:
    r = analizar_leva(ley, h, beta, w, 40., Rr)
    print(f"{nombre:<12}{r['a_max']/1000:>14.2f}{r['phi_max']:>9.2f}°"
          f"{r['rho_min']/Rr:>12.2f}{r['a_ini']/1000:>10.2f}{r['a_fin']/1000:>10.2f}")

# Fijate en las columnas a(0) y a(1):
# el armonico NO es cero en los extremos -> viola la ley fundamental para
# dwell-rise-dwell. Las otras tres si cumplen.

# --- Iterar Rb para cumplir phi_max <= 20 grados ---
for Rb in (40., 50., 65.6, 80.):
    r = analizar_leva(cicloidal, h, beta, w, Rb, Rr)
    print(f"Rb = {Rb:5.1f} mm -> phi_max = {r['phi_max']:6.2f}°  "
          f"rho_min/Rr = {r['rho_min']/Rr:.2f}")

# --- Diagrama SVAJ ---
x = np.linspace(0, 1, 1000)
s, s1, s2, s3 = cicloidal(x, h, beta)
th = x*np.degrees(beta)
fig, ax = plt.subplots(4, 1, figsize=(8, 10), sharex=True)
for k, (y, lab) in enumerate([(s, 's [mm]'), (s1*w, 'v [mm/s]'),
                              (s2*w**2, 'a [mm/s2]'), (s3*w**3, 'j [mm/s3]')]):
    ax[k].plot(th, y); ax[k].set_ylabel(lab); ax[k].grid(alpha=.3)
    ax[k].axhline(0, color='k', lw=.5)
ax[-1].set_xlabel('theta [grados]')
fig.suptitle('Diagrama SVAJ - subida cicloidal, h=25mm, beta=90 grados')
plt.tight_layout(); plt.show()
```

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | Confundir $ds/d\theta$ con $ds/dt$ | $v = s'\omega$. Uno es geometría, el otro depende de las rpm |
| 2 | Usar armónico o parabólico en *dwell–rise–dwell* | Violan la ley fundamental. Usa cicloidal o 3-4-5 |
| 3 | Calculadora en grados en las fórmulas de $s$ | Los argumentos van en **radianes**; $\beta$ también |
| 4 | Maquinar la **curva de paso** en vez del perfil | El perfil está $R_r$ hacia adentro |
| 5 | Confundir $R_b$ (círculo base) con $R_p$ (primario) | $R_p = R_b + R_r$ |
| 6 | Verificar $\phi$ solo en un punto | Hay que **barrer todo el tramo**; el máximo no está donde crees |
| 7 | Olvidar verificar la socavación | $\phi$ y $\rho$ son **dos** criterios independientes |
| 8 | Usar $s'$ en mm/grado en la fórmula de $\phi$ | Debe ir en **mm/rad** |
| 9 | Creer que aumentar $R_b$ no tiene costo | Leva más grande, más pesada, más inercia |
| 10 | Diseñar el tramo de subida aislado | La ley aplica **entre tramos**, no solo dentro |

---

## Problemas

### P6.1
Una leva con seguidor de rodillo debe subir 40 mm en 120° con movimiento **3-4-5**,
girando a 300 rpm. Calcula $v_{\max}$, $a_{\max}$ y $j_{\max}$.

<details><summary>Solución</summary>

$$\omega = \frac{2\pi(300)}{60} = 31.416\ \text{rad/s}, \qquad \beta = 120° = 2.0944\ \text{rad}$$

$$v_{\max} = 1.8750\,\frac{40(31.416)}{2.0944} = 1.8750(600.0) = \boxed{1125.0\ \text{mm/s}}$$
$$a_{\max} = 5.7735\,\frac{40(987.0)}{4.3865} = 5.7735(9000.0) = \boxed{51{,}962\ \text{mm/s}^2 = 51.96\ \text{m/s}^2}$$
$$j_{\max} = 60.00\,\frac{40(31006)}{9.1880} = 60.00(135{,}000) = \boxed{8.100\times10^6\ \text{mm/s}^3}$$

$a_{\max} = 5.3$ g. Si el seguidor pesa 0.8 kg, hace falta un resorte que provea al
menos $0.8(51.96) = 41.6$ N de precarga en el punto crítico, o el seguidor se
despega.
</details>

### P6.2
Para el mismo caso de P6.1, ¿cuál sería $a_{\max}$ si se usara cicloidal? ¿Y a qué
porcentaje sube?

<details><summary>Solución</summary>

$$a_{\max} = 6.2832(9000.0) = 56{,}549\ \text{mm/s}^2 = \boxed{56.55\ \text{m/s}^2}$$

$$\text{Aumento} = \frac{6.2832 - 5.7735}{5.7735} = \boxed{8.83\%}$$

A cambio, el jerk baja de $C_j = 60$ a $C_j = 39.478$, es decir **34% menos jerk**.

> **El compromiso en una frase:** cicloidal cambia 8.8% más fuerza por 34% menos
> golpeteo. Si el problema es la fatiga de los pasadores, usa 3-4-5. Si el problema
> es el ruido, usa cicloidal.
</details>

### P6.3
Una leva con $R_b = 30$ mm, $R_r = 8$ mm, sube 20 mm en 60° con movimiento cicloidal.
Calcula el ángulo de presión en $\theta = 30°$ (a la mitad del tramo).

<details><summary>Solución</summary>

$x = 0.5$, $\beta = 60° = 1.0472$ rad, $R_p = 30+8 = 38$ mm.

$$s = 20\left[0.5 - \frac{\sin\pi}{2\pi}\right] = 20(0.5) = 10\ \text{mm}$$
$$s' = \frac{20}{1.0472}\left[1 - \cos\pi\right] = 19.099(2) = 38.197\ \text{mm/rad}$$

$$\tan\phi = \frac{38.197}{10 + 38} = \frac{38.197}{48} = 0.79577$$
$$\phi = \boxed{38.51°}$$

**❌ Excede los 30°.** El diseño **no es aceptable**. Habría que aumentar $R_b$.

*(Nota: $x=0.5$ **no** es donde $\phi$ es máximo. Barriendo todo el tramo, el
máximo real es $\phi_{\max} = 39.01°$ en $\theta = 27.44°$ ($x = 0.457$) — todavía
peor. Con más razón el diseño falla.)*
</details>

### P6.4
¿Qué $R_b$ mínimo necesita la leva de P6.3 para cumplir $\phi \le 30°$ en $x=0.5$?

<details><summary>Solución</summary>

$$\tan 30° = 0.57735 = \frac{38.197}{10 + R_b + 8}$$
$$10 + R_b + 8 = \frac{38.197}{0.57735} = 66.16$$
$$R_b = \boxed{48.16\ \text{mm}}$$

Hay que **subir el círculo base de 30 a ~48 mm**, es decir, la leva pasa de 60 mm
a 96 mm de diámetro. Y para cubrir el máximo real (no solo $x=0.5$) habría que
subir un poco más, iterando numéricamente.

**Alternativa más barata:** aumentar $\beta$ de 60° a 90°. Eso reduce $s'$ en un
factor 1.5 ($s' \propto 1/\beta$), y entonces
$\tan\phi = 25.465/(10+38) = 0.5305 \Rightarrow \phi = 27.95°$ ✓ **sin agrandar la
leva.** Si el ciclo tiene grados de sobra, esta es siempre la mejor opción.
</details>

### P6.5
Demuestra que el polinomio 3-4-5 es la solución **única** de menor grado que satisface
las seis condiciones de frontera del caso *dwell–rise–dwell*.

<details><summary>Solución</summary>

Proponemos $s(x) = C_0 + C_1x + C_2x^2 + C_3x^3 + C_4x^4 + C_5x^5$ (6 coeficientes).

**Condiciones en $x=0$:**
- $s(0) = 0 \Rightarrow C_0 = 0$
- $s'(0) = 0 \Rightarrow C_1 = 0$
- $s''(0) = 0 \Rightarrow 2C_2 = 0 \Rightarrow C_2 = 0$

**Condiciones en $x=1$:**
- $s(1) = h \Rightarrow C_3 + C_4 + C_5 = h$
- $s'(1) = 0 \Rightarrow 3C_3 + 4C_4 + 5C_5 = 0$
- $s''(1) = 0 \Rightarrow 6C_3 + 12C_4 + 20C_5 = 0$

Sistema $3\times3$:
$$\begin{bmatrix}1&1&1\\3&4&5\\6&12&20\end{bmatrix}\begin{Bmatrix}C_3\\C_4\\C_5\end{Bmatrix} = \begin{Bmatrix}h\\0\\0\end{Bmatrix}$$

Determinante $= 1(80-60) - 1(60-30) + 1(36-24) = 20 - 30 + 12 = 2 \ne 0$ →
**solución única**.

Resolviendo: $C_3 = 10h$, $C_4 = -15h$, $C_5 = 6h$.

$$s = h(10x^3 - 15x^4 + 6x^5)\quad\blacksquare$$

**Sobre la minimalidad:** con 6 condiciones necesitas al menos 6 coeficientes, o sea
grado ≥ 5. Y como el determinante no se anula, grado 5 basta y da solución única.
Un polinomio de grado 4 tendría 5 coeficientes < 6 condiciones → sistema
sobredeterminado, sin solución en general. ∎
</details>

---

**Anterior:** [05 — Análisis de fuerzas](05-fuerzas.md) · **Siguiente:** [07 — Engranes y trenes](07-engranes.md)
