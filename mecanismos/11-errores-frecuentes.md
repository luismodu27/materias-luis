# 11 — Los 25 errores que más cuestan puntos

> Lista consolidada de todo lo que sale mal en esta materia, ordenada por **cuánto
> daño hace**. Léela la noche antes del examen.

---

## 🔴 Categoría 1: errores que arruinan TODO el problema

Estos no te quitan un punto — te quitan el problema completo, porque todo lo que
sigue depende de ellos.

### 1. `atan(y/x)` en lugar de `atan2(y, x)`

**Qué pasa:** al dividir se pierde el signo. Un vector en el segundo cuadrante te sale
en el cuarto. **Error de exactamente 180°.**

**Cómo detectarlo:** dibuja el mecanismo a escala. Si tu $\theta_4$ apunta al lado
contrario de donde lo ves, es esto.

**Regla de bolsillo:** si $x < 0$, súmale 180° al resultado de `atan`.

→ [cap. 00 §6](00-prerrequisitos.md#6-atan2)

---

### 2. Mezclar la rama abierta con la cruzada

**Qué pasa:** calculas $\theta_4$ con la rama abierta y $\theta_3$ con la cruzada.
El mecanismo "no cierra" y todo lo demás está mal.

**Cómo evitarlo:** decide el signo **al inicio** ($\theta_4 = \gamma - \psi$ para
abierta) y **no lo cambies**. Escríbelo en la hoja.

**Cómo detectarlo:** $|B - A| \ne b$.

→ [cap. 02 §5](02-posicion.md#5-las-dos-ramas)

---

### 3. Calculadora en grados dentro de fórmulas con $\pi$

**Qué pasa:** en $s = h\left[\frac{\theta}{\beta} - \frac{1}{2\pi}\sin\frac{2\pi\theta}{\beta}\right]$
el argumento del seno está **en radianes**. Si la calculadora está en grados,
$\sin(2\pi(0.5)) = \sin(3.1416°) = 0.0548$ en vez de $0$.

**Regla:** ponla en **RAD al inicio del curso y déjala ahí**. Convierte a grados solo
para leer el resultado.

→ [cap. 00 §12](00-prerrequisitos.md#12-chequeo-de-unidades)

---

### 4. Olvidar la aceleración de Coriolis

**Qué pasa:** en un mecanismo de retorno rápido, Coriolis es el **20–30%** de la
aceleración total. Omitirlo no es aproximar: es equivocarse.

**La regla de oro:**
$$\text{Hay Coriolis} \iff \text{hay DESLIZAMIENTO sobre un eslabón que ROTA}$$

**Ambas condiciones.** El pistón desliza pero el bastidor no rota → no hay Coriolis.
El cuatro barras rota pero no desliza → no hay Coriolis.

→ [cap. 04 §7](04-aceleracion.md#7-aceleración-de-coriolis)

---

### 5. Incluir el portador al calcular $e$ en la fórmula de Willis

**Qué pasa:** en $\frac{\omega_L-\omega_A}{\omega_F-\omega_A} = e$, el valor $e$ se
calcula **como si el portador estuviera fijo**. El portador **nunca** aparece en $e$.

**Cómo detectarlo:** aplica el caso conocido (corona fija, $\omega_A/\omega_s =
\frac{N_s}{N_s+N_r}$). Si no coincide, revisa $e$.

→ [cap. 07 §9](07-engranes.md#9-trenes-epicíclicos-planetarios)

---

## 🟠 Categoría 2: errores conceptuales

Estos indican que no entendiste la idea, y en un examen bien hecho cuestan más que un
error aritmético.

### 6. "Si $\omega$ es constante, no hay aceleración"

**FALSO.** Si $\omega$ es constante no hay aceleración **tangencial**, pero
**siempre** hay **aceleración normal** $a^n = \omega^2 r$, porque la *dirección* de
la velocidad cambia.

En el ejemplo maestro, $\alpha_2 = 0$ pero $|\mathbf a_A| = 4000$ mm/s².

→ [cap. 04 §1](04-aceleracion.md#1-las-dos-componentes)

---

### 7. Aplicar $\mathbf v_B = \mathbf v_A + \boldsymbol\omega\times\mathbf r_{B/A}$ entre eslabones distintos

Esa fórmula **solo vale dentro del mismo cuerpo rígido**. Si $A$ y $B$ están en
cuerpos que deslizan, necesitas
$\mathbf v_{P_3} = \mathbf v_{P_2} + \mathbf v_{\text{rel}}$.

→ [cap. 03 §7](03-velocidad.md#7-deslizamiento-entre-eslabones)

---

### 8. Creer que el centro instantáneo es un pivote fijo

Es **instantáneo**: se mueve en cada posición del mecanismo. La curva que traza se
llama centrodo. No es un pasador.

→ [cap. 03 §3](03-velocidad.md#3-método-2-centros-instantáneos)

---

### 9. Confundir $ds/d\theta$ con $ds/dt$ en levas

$$s' = \frac{ds}{d\theta}\ \text{[mm/rad]} \ \text{= geometría de la leva}$$
$$v = \frac{ds}{dt} = s'\omega\ \text{[mm/s]} \ \text{= lo que siente el seguidor}$$

La primera **no cambia** si giras la leva más rápido. La segunda sí.

→ [cap. 06 §3](06-levas.md#3-el-diagrama-svaj)

---

### 10. Usar armónico o parabólico en *dwell-rise-dwell*

Ambos tienen $a \ne 0$ en los extremos del tramo → salto de aceleración contra el
detenimiento (donde $a=0$) → **jerk infinito** → violan la ley fundamental.

Usa **cicloidal** o **3-4-5**.

→ [cap. 06 §4](06-levas.md#4-la-ley-fundamental)

---

### 11. Suponer que Grashof garantiza un buen mecanismo

Grashof solo dice **si algo gira 360°**. No dice nada del ángulo de transmisión, ni
del tamaño, ni de las fuerzas. Un mecanismo Grashof con $\mu_{\min} = 15°$ es
inservible.

**Siempre verifica $\mu$ además de Grashof.**

→ [cap. 01 §8](01-fundamentos.md#8-ángulo-de-transmisión-y-toggle)

---

### 12. Pensar que la síntesis "resuelve" el diseño

La síntesis de 3 posiciones **siempre da una respuesta**, pero el circuncentro puede
caer lejísimos y darte un eslabón de 2 metros. **El resultado hay que evaluarlo**
(Grashof, proporciones, $\mu$) y casi siempre iterar.

→ [cap. 08 §4](08-sintesis.md#4-síntesis-de-tres-posiciones)

---

## 🟡 Categoría 3: errores de conteo y clasificación

### 13. Contar mal una junta múltiple

Si concurren $n$ eslabones en un pasador, son $(n-1)$ juntas. Tres eslabones = **2**
juntas, no 1.

→ [cap. 01 §2](01-fundamentos.md#2-clasificación-de-juntas)

---

### 14. Olvidar el bastidor en $L$

En $M = 3(L-1) - 2J_1 - J_2$, la $L$ **incluye el bastidor**. Un cuatro barras tiene
$L = 4$, no 3. (El $-1$ ya descuenta el bastidor.)

---

### 15. Reportar $M = 2$ en una leva con rodillo sin explicar

Es correcto que Kutzbach dé 2, pero **uno es un GDL redundante** (la rotación libre
del rodillo, que no afecta al seguidor). Dilo explícitamente: *"$M=2$, de los cuales
uno es pasivo; movilidad efectiva 1."*

→ [cap. 01 §3](01-fundamentos.md#3-grados-de-libertad)

---

### 16. "El eslabón más corto siempre es la manivela"

**Falso.** Depende de dónde esté:

| $S$ es… | Mecanismo |
|---|---|
| Bastidor | Doble manivela |
| Adyacente al bastidor | Manivela–balancín |
| Acoplador | **Doble balancín** |

→ [cap. 01 §5](01-fundamentos.md#5-la-ley-de-grashof)

---

### 17. Contar el engrane loco en la magnitud del tren

Un engrane loco **se cancela**: $e = \frac{N_2}{N_3}\cdot\frac{N_3}{N_4} = \frac{N_2}{N_4}$.
Solo cambia el **signo** y la distancia entre ejes.

→ [cap. 07 §7](07-engranes.md#7-trenes-ordinarios)

---

### 18. Tornillo sin fin: usar $N_g/1$ en vez de $N_g/N_w$

Un sin fin de 3 entradas con corona de 60 dientes da **20:1**, no 60:1.

→ [cap. 07 §6.4](07-engranes.md#64-tornillo-sin-fin-y-corona-worm)

---

## 🟢 Categoría 4: errores de signo y dirección

### 19. Aceleración normal apuntando hacia afuera

$\mathbf a^n_{B/A} = -\omega^2\mathbf r_{B/A}$ apunta **de $B$ hacia $A$**, es decir
**hacia el centro de giro**. El signo menos está en la fórmula por algo.

---

### 20. Coriolis sin el factor 2, o rotado al revés

$$|\mathbf a^{cor}| = 2\,\omega\,v_{\text{rel}}$$

- El **2** viene de que son dos efectos que suman
- La **dirección** es $\mathbf v_{\text{rel}}$ rotado 90° **en el sentido de $\omega$**
- La $\omega$ es la del eslabón **sobre el que se desliza**, no la de entrada

→ [cap. 04 §7](04-aceleracion.md#7-aceleración-de-coriolis)

---

### 21. Fuerza de inercia de D'Alembert en el mismo sentido que $\mathbf a_G$

Va en sentido **opuesto**: $-m\mathbf a_G$. Piénsalo como cuando aceleras en el auto
y "sientes" que te empujan hacia atrás.

→ [cap. 05 §6](05-fuerzas.md#6-método-de-dalembert)

---

### 22. "Corregir" a mano el signo de $\omega_3$

Si la fórmula te da $\omega_3 = -0.396$, ese signo **es el resultado** (giro horario).
No lo cambies porque "se ve raro". Ese signo se propaga a $\alpha_3$ y a Coriolis.

---

### 23. Valor absoluto en $(a-b)$ al calcular el toggle plegado

$$\cos\theta_{2,\text{tog}} = \frac{(a\pm b)^2 + d^2 - c^2}{2d(a\pm b)}$$

Si $b > a$, la cantidad $(a-b)$ es **negativa**. Déjala negativa — el signo del
denominador es lo que ubica el ángulo en el cuadrante correcto. Con $|b-a|$ obtienes
el resultado espejeado.

→ [cap. 01 §8](01-fundamentos.md#8-ángulo-de-transmisión-y-toggle)

---

## 🔵 Categoría 5: errores de unidades y método

### 24. Mezclar mm con N

Si trabajas en mm, las fuerzas salen en N·mm/… incoherentes. **Para análisis de
fuerzas, pásalo todo a metros.** Longitudes en m, masas en kg → fuerzas en N y pares
en N·m.

---

### 25. No verificar

El error más caro de todos, porque es el que deja pasar a los otros 24.

**Las cinco verificaciones que debes hacer siempre:**

| Etapa | Verificación | Costo |
|---|---|---|
| Posición | $\lvert B - A\rvert  = b$ y el lazo suma cero | 20 s |
| Velocidad | Resolver también por centros instantáneos | 2 min |
| Velocidad | $\mathbf v_A \perp O_2A$ (producto punto = 0) | 15 s |
| Aceleración | Sustituir $\alpha_3,\alpha_4$ en la ecuación original | 1 min |
| Fuerzas | **Balance de potencia** $T_{12}\omega_2 + T_4\omega_4 = \frac{dE_c}{dt}$ | 2 min |

> **En el ejemplo maestro, los tres métodos de velocidad coinciden a 6 cifras y el
> balance de potencia cierra a $10^{-15}$ W.** Si tu verificación no cierra, tienes
> un error — y sabes exactamente en qué etapa buscarlo.

---

## Protocolo de examen (checklist de 2 minutos)

Antes de entregar cualquier problema de esta materia:

1. [ ] ¿La calculadora está en **radianes**?
2. [ ] ¿Usé `atan2` donde tocaba?
3. [ ] ¿Declaré qué **rama** (abierta/cruzada) estoy usando?
4. [ ] ¿Verifiqué el **cierre del lazo**?
5. [ ] ¿Los **signos** de $\omega$ y $\alpha$ tienen sentido físico (comparar con el dibujo)?
6. [ ] ¿Hay **deslizamiento sobre algo que rota**? → Coriolis
7. [ ] ¿Las **unidades** son coherentes?
8. [ ] ¿Las **magnitudes** son razonables? (una $\omega_4 = 5000$ rad/s con
       $\omega_2 = 10$ es sospechosa)
9. [ ] ¿Verifiqué por un **segundo método**?
10. [ ] ¿**Interpreté** el resultado, o solo escribí un número?

> El punto 10 vale más de lo que crees. Un profesor da más crédito a
> *"$\mu_{\min} = 26°$, por debajo del criterio de 40°, así que el mecanismo tendrá
> mala transmisión cerca de $\theta_2 = 0°$"* que a un `μ = 26°` suelto — aunque el
> número sea el mismo.

---

**Anterior:** [10 — Problemas resueltos](10-problemas-resueltos.md) · **Volver al [índice](README.md)**
