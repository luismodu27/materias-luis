# 07 — Engranes y trenes de engranes

> **La pregunta:** ¿cómo transmito rotación con una **relación exactamente constante**,
> sin resbalar?
>
> Un cuatro barras da relaciones variables. Dos ruedas de fricción resbalan. Un
> engrane resuelve ambos problemas — y la geometría que lo logra (la **involuta**) es
> una de las ideas más elegantes de la ingeniería mecánica.

---

## Índice

1. [La ley fundamental del engranaje](#1-la-ley-fundamental-del-engranaje)
2. [La involuta](#2-la-involuta)
3. [Nomenclatura y fórmulas](#3-nomenclatura-y-fórmulas)
4. [Relación de contacto](#4-relación-de-contacto)
5. [Interferencia y socavación](#5-interferencia-y-socavación)
6. [Tipos de engranes](#6-tipos-de-engranes)
7. [Trenes ordinarios](#7-trenes-ordinarios)
8. [Trenes revertidos](#8-trenes-revertidos)
9. [Trenes epicíclicos (planetarios)](#9-trenes-epicíclicos-planetarios)
10. [Diferenciales](#10-diferenciales)
11. [Código en Python](#11-código-en-python)
12. [Errores frecuentes](#errores-frecuentes)
13. [Problemas](#problemas)

---

## 1. La ley fundamental del engranaje

### El enunciado

> **Ley fundamental del engranaje:** para que la relación de velocidades angulares
> entre dos cuerpos en contacto sea **constante**, la **normal común** en el punto de
> contacto debe pasar **siempre por el mismo punto** de la línea de centros. Ese
> punto se llama **punto de paso** $P$.

### Por qué es cierto (con centros instantáneos)

Aquí conectamos directo con el [capítulo 03](03-velocidad.md#3-método-2-centros-instantáneos).

Dos engranes (cuerpos 2 y 3) en contacto. Su centro instantáneo $I_{23}$ está **sobre
la normal común** al contacto (regla de contacto rodante-deslizante). Y por Kennedy,
$I_{23}$ está en la línea $I_{12}I_{13}$, es decir, **la línea de centros**.

Entonces $I_{23} = P$ = intersección de la normal común con la línea de centros. Y
como $P$ tiene la misma velocidad en ambos cuerpos:

$$\omega_2\cdot\overline{O_2P} = \omega_3\cdot\overline{O_3P} \quad\Longrightarrow\quad \boxed{\ \frac{\omega_3}{\omega_2} = -\frac{\overline{O_2P}}{\overline{O_3P}} = -\frac{r_2}{r_3} = -\frac{N_2}{N_3}\ }$$

**Para que la relación sea constante, $P$ debe ser fijo.** ∎

*(El signo negativo es para engranes **externos**: giran en sentidos opuestos. Para
un engrane **interno** el signo es positivo.)*

```
                    O₃
                    ●
                    │
                    │  r₃
                    │
              ┄┄┄┄┄┄●┄┄┄┄┄┄  <- P (punto de paso)  ← NO SE MUEVE
                    │  ╲
                    │r₂ ╲  normal comun (linea de accion)
                    │    ╲
                    ●     ╲
                    O₂
```

### Consecuencia práctica

**Cualquier par de perfiles que cumplan la ley se llaman "perfiles conjugados".**
Hay infinitos. Los dos históricamente importantes son:

| Perfil | Estado |
|---|---|
| **Involuta** | El estándar universal desde ~1900 |
| **Cicloidal** | Solo en relojería y algunas bombas |

---

## 2. La involuta

### Definición

> La **involuta** es la curva que traza el extremo de una cuerda al desenrollarla,
> tensa, de un cilindro.

```
        cuerda desenrollandose
                    ╱─────● trayectoria = INVOLUTA
                  ╱     ╱
                ╱     ╱
        ╭─────╱─────╱
       ╱     │    ╱
      │   ⊙  │  ╱     <- circulo base, radio r_b
       ╲     │╱
        ╰────╯
```

### Sus tres propiedades mágicas

**1. La normal a la involuta es siempre tangente al círculo base.**
→ La normal común de dos involutas es una **línea fija**: la tangente común interior
a los dos círculos base. **Esa línea corta la línea de centros siempre en el mismo
punto** → cumple la ley fundamental automáticamente. ✓

Esa línea se llama **línea de acción** o **línea de presión**, y el ángulo que forma
con la perpendicular a la línea de centros es el **ángulo de presión $\phi$**:

$$\boxed{\ r_b = r\cos\phi\ }$$

**2. La relación se mantiene aunque varíe la distancia entre centros.**
Si separas los engranes, cambian $r$ y $\phi$, pero **$r_b$ y $N$ no cambian** — y
la relación depende solo de $N$. **Esto es enorme en la práctica:** tolerancias de
fabricación y desgaste de rodamientos no alteran la relación de transmisión.

> Ningún otro perfil tiene esta propiedad. Es **la** razón por la que la involuta
> ganó.

**3. Se maquina con herramienta de flancos rectos.**
La cremallera involuta (radio infinito) tiene **dientes con flancos rectos**. Eso
hace que la herramienta de tallado (fresa madre o *hob*) sea barata y precisa, y que
**una sola herramienta sirva para todos los números de dientes** de un módulo dado.

### Ángulos de presión estándar

| $\phi$ | Estado |
|---|---|
| **20°** | **El estándar actual.** Buen compromiso |
| 25° | Dientes más robustos, menos interferencia; más ruido y carga axial |
| 14.5° | Obsoleto (equipo antiguo). Muy propenso a interferencia |

---

## 3. Nomenclatura y fórmulas

```
                     ┊  ┊
              ─── ───┴──┴─── ───     circulo de addendum (exterior)
                    ╱ ╲╱ ╲
              ─────●───●───●─────    CIRCULO DE PASO  (diametro d)
                   │   │   │
              ─────┴───┴───┴─────    circulo de dedendum (raiz)
              ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄    circulo base (r_b = r cos φ)
              
              ├─a─┤ addendum        ├─p─┤ paso circular
              ├──b──┤ dedendum
```

### Las dos formas de especificar el tamaño del diente

| Sistema | Parámetro | Definición | Unidad |
|---|---|---|---|
| **Métrico** (México, Europa) | **Módulo** $m$ | $m = d/N$ | mm |
| Inglés (EUA) | **Paso diametral** $P_d$ | $P_d = N/d$ | dientes/pulgada |

$$\boxed{\ m = \frac{d}{N} \qquad P_d = \frac{N}{d} \qquad m\ [\text{mm}] = \frac{25.4}{P_d}\ }$$

> **Regla de oro:** **dos engranes solo pueden engranar si tienen el MISMO módulo y
> el MISMO ángulo de presión.** No hay excepciones. Es lo primero que se verifica.

**Módulos métricos preferidos (ISO 54):** 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10,
12, 16, 20 mm. Usa estos: las herramientas de tallado existen solo para estos valores.

### Formulario completo (dientes de altura completa, sistema métrico)

| Cantidad | Fórmula |
|---|---|
| Diámetro de paso | $d = m\,N$ |
| Radio base | $r_b = \dfrac{d}{2}\cos\phi$ |
| Paso circular | $p = \pi m = \dfrac{\pi d}{N}$ |
| Paso base | $p_b = \pi m\cos\phi$ |
| Addendum | $a = 1.00\,m$ |
| Dedendum | $b = 1.25\,m$ |
| Holgura (*clearance*) | $c = b - a = 0.25\,m$ |
| Altura total | $h_t = a + b = 2.25\,m$ |
| Diámetro exterior | $d_o = d + 2m = m(N+2)$ |
| Diámetro de raíz | $d_r = d - 2.5m = m(N - 2.5)$ |
| Espesor del diente | $t = \dfrac{p}{2} = \dfrac{\pi m}{2}$ |
| **Distancia entre centros** | $C = \dfrac{d_2 + d_3}{2} = \dfrac{m(N_2+N_3)}{2}$ |

### Ejemplo numérico de referencia

$m = 3$ mm, $N_2 = 20$ (piñón), $N_3 = 40$ (rueda), $\phi = 20°$:

| Cantidad | Piñón (2) | Rueda (3) |
|---|---|---|
| $d$ | 60 mm | 120 mm |
| $r_b = \frac{d}{2}\cos20°$ | 28.191 mm | 56.382 mm |
| $d_o = m(N+2)$ | 66 mm | 126 mm |
| $d_r = m(N-2.5)$ | 52.5 mm | 112.5 mm |

$$C = \frac{60+120}{2} = 90\ \text{mm}, \qquad p = \pi(3) = 9.425\ \text{mm}, \qquad p_b = \pi(3)\cos20° = 8.856\ \text{mm}$$

$$\text{Relación} = \frac{N_3}{N_2} = \frac{40}{20} = 2:1\ \text{(reductor)}$$

### Juego (*backlash*)

Espacio entre dientes engranados. **Necesario** para dilatación térmica, lubricación
y tolerancias. Se obtiene reduciendo levemente el espesor del diente o aumentando $C$.

⚠️ **En Mecatrónica el backlash es tu enemigo #1** en servocontrol: introduce una
**no linealidad de zona muerta** que causa oscilación de ciclo límite. Por eso los
robots de precisión usan reductores **armónicos** (*harmonic drive*) o **cicloidales**,
que tienen backlash casi nulo.

---

## 4. Relación de contacto

### El concepto

$$m_p = \frac{\text{longitud de acción}}{\text{paso base}} = \frac{Z}{p_b}$$

**Significa: cuántos pares de dientes están en contacto en promedio.**

| $m_p$ | Interpretación |
|---|---|
| $< 1$ | ❌ **Inaceptable** — hay instantes sin contacto. Los dientes se golpean |
| $= 1.4$ | Mínimo recomendado |
| $1.5 - 1.8$ | Típico de engranes rectos bien diseñados |
| $> 2$ | Excelente. Se logra con helicoidales o dientes cortos |

**$m_p = 1.6$ significa:** el 60% del tiempo hay **dos** pares de dientes cargados y
el 40% hay **uno**. Mayor $m_p$ = carga mejor repartida = más suave y silencioso.

### Fórmula

$$\boxed{\ Z = \sqrt{r_{a2}^2 - r_{b2}^2} + \sqrt{r_{a3}^2 - r_{b3}^2} - C\sin\phi\ }$$

$$m_p = \frac{Z}{p_b} = \frac{Z}{\pi m\cos\phi}$$

donde $r_a$ = radio de addendum (exterior) y $r_b$ = radio base.

### Ejemplo con los datos de la §3

$$Z = \sqrt{33^2 - 28.191^2} + \sqrt{63^2 - 56.382^2} - 90\sin 20°$$
$$= \sqrt{1089 - 794.73} + \sqrt{3969 - 3178.92} - 30.782$$
$$= \sqrt{294.27} + \sqrt{790.08} - 30.782 = 17.154 + 28.109 - 30.782 = 14.482\ \text{mm}$$

$$m_p = \frac{14.482}{8.856} = \boxed{1.635}\ \checkmark\ (> 1.4)$$

---

## 5. Interferencia y socavación

### El problema

Si el piñón tiene **pocos dientes**, el addendum de la rueda **choca contra el flanco
del piñón por debajo del círculo base**. Ahí el perfil ya no es involuta y no puede
haber contacto conjugado. Se llama **interferencia**.

Al tallarlo con fresa madre, la herramienta **se come material de la raíz del diente**
— **socavación** (*undercutting*). El diente queda debilitado en su sección más
cargada.

```
    SIN socavacion              CON socavacion
        ╱‾╲                        ╱‾╲
       │   │                      │   │
       │   │                      │   │
    ───┴───┴───                ──╲┴───┴╱──    <- raiz "comida"
                                   ↑ punto debil, falla por fatiga
```

### Número mínimo de dientes

**Piñón contra cremallera** (el caso más severo), addendum $= 1m$:

$$\boxed{\ N_{\min} = \frac{2}{\sin^2\phi}\ }$$

| $\phi$ | $N_{\min}$ calculado | En la práctica |
|---|---|---|
| 14.5° | 31.90 | **32 dientes** |
| **20°** | **17.10** | **18 dientes** |
| 25° | 11.20 | **12 dientes** |

**Piñón contra otro engrane del mismo tamaño** ($m_G = 1$) — menos severo:

$$N_{\min} = \frac{2k\left(m_G + \sqrt{m_G^2 + (1+2m_G)\sin^2\phi}\right)}{(1+2m_G)\sin^2\phi}$$

| $\phi$ | $N_{\min}$ ($m_G=1$) |
|---|---|
| 14.5° | 23 |
| **20°** | **13** |
| 25° | 9 |

> **Cómo usar esto:** la regla de "18 dientes mínimo para 20°" es el caso peor
> (cremallera). Si sabes con qué va a engranar, puedes bajar. Un piñón de 14 dientes
> engranando con uno de 20 está bien; con una cremallera, no.

### Cuatro soluciones a la interferencia

| Solución | Cómo | Costo |
|---|---|---|
| **Más dientes** | $N \ge N_{\min}$ | Engranes más grandes |
| **Mayor $\phi$** | Pasar de 20° a 25° | Más ruido, más carga en rodamientos |
| **Dientes cortos** (*stub*) | Addendum $= 0.8m$ | **Baja la relación de contacto** |
| **Corrimiento de perfil** (*profile shift*) | Tallar con la herramienta desplazada $x\cdot m$ | Ninguno real — **la mejor opción** |

El **corrimiento de perfil** (engranes "corregidos") es lo que se usa en la industria:
desplazas la fresa hacia afuera al tallar el piñón, y hacia adentro en la rueda. El
diente del piñón queda más grueso en la raíz y **no hay socavación aunque tenga
12 dientes**. Es gratis: la misma herramienta, distinta profundidad.

---

## 6. Tipos de engranes

### 6.1 Rectos (*spur*)

Dientes paralelos al eje. Los más simples, baratos y eficientes (98–99%).
**Desventaja:** el diente entra en contacto de golpe en toda su cara → **ruidosos**.

### 6.2 Helicoidales

Dientes en hélice, con **ángulo de hélice $\psi$** (típico 15°–30°).

**Ventaja:** el contacto empieza en un punto y progresa gradualmente → **mucho más
silenciosos** y con mayor relación de contacto (hay contacto axial además del
transversal).

**Desventaja:** generan **fuerza axial (empuje)** que hay que soportar con rodamientos
adecuados.

$$\boxed{\ m_n = m_t\cos\psi \qquad \tan\phi_n = \tan\phi_t\cos\psi \qquad F_a = F_t\tan\psi\ }$$

(Subíndice $n$ = plano **normal** al diente; $t$ = plano **transversal**, perpendicular
al eje.)

**Número virtual de dientes** (para cálculo de resistencia — es el número de dientes
del engrane recto equivalente):

$$N_v = \frac{N}{\cos^3\psi}$$

**Ejemplo:** $m_n = 3$ mm, $\psi = 30°$, $\phi_n = 20°$, $N = 20$:
- $m_t = 3/\cos30° = 3.464$ mm → $d = 3.464(20) = 69.28$ mm
- $\tan\phi_t = \tan20°/\cos30° = 0.42028 \Rightarrow \phi_t = 22.80°$
- $N_v = 20/\cos^3 30° = 20/0.6495 = 30.79$ → se calcula la resistencia como si
  tuviera 31 dientes
- $F_a/F_t = \tan30° = 0.577$ → **la fuerza axial es el 58% de la tangencial.**
  Nada despreciable

**Doble helicoidal (espina de pescado / herringbone):** dos hélices opuestas en el
mismo engrane → las fuerzas axiales **se cancelan**. Caro de fabricar, se usa en
reductores grandes de alta potencia.

### 6.3 Cónicos (*bevel*)

Transmiten entre ejes que **se cruzan** (usualmente a 90°). Conos de paso en vez de
cilindros.

$$\tan\gamma_p = \frac{N_p}{N_g} \qquad \tan\gamma_g = \frac{N_g}{N_p} \qquad (\gamma_p + \gamma_g = 90°)$$

- **Rectos:** simples, ruidosos
- **Espirales:** dientes curvos, más silenciosos y fuertes
- **Hipoidales:** los ejes **no se intersecan** (offset). Es el diferencial trasero de
  un auto — permite bajar el eje cardán y el piso del vehículo

### 6.4 Tornillo sin fin y corona (*worm*)

Ejes perpendiculares que **no se cruzan**. Da **relaciones enormes en una sola etapa**
(hasta 100:1).

$$\boxed{\ m_G = \frac{N_g}{N_w} \qquad L = p_x\,N_w \qquad \tan\lambda = \frac{L}{\pi d_w}\ }$$

donde $N_w$ = **número de entradas o hilos** del tornillo (no dientes), $L$ = avance,
$\lambda$ = ángulo de avance.

> **⚠️ El error clásico:** un tornillo sin fin de 2 entradas con una corona de
> 40 dientes da **20:1, no 40:1**. La relación es $N_g/N_w$, no $N_g/1$.

**Autobloqueo:** si $\lambda <$ ángulo de fricción ($\approx 5°$ para acero–bronce
lubricado), **no se puede mover desde la corona**. Es una característica de seguridad
(elevadores, portones) y a la vez un problema (no se puede backdrive).

**Eficiencia:** **baja**, 40–90%, porque hay mucho deslizamiento. Es el precio de la
relación alta.

**Ejemplo:** $N_w = 2$, $p_x = 10$ mm, $d_w = 40$ mm, $N_g = 40$:
- $L = 2(10) = 20$ mm
- $\tan\lambda = 20/(\pi\cdot 40) = 0.15915 \Rightarrow \lambda = 9.04°$
- $m_G = 40/2 = 20:1$
- **No** es autobloqueante ($9.04° > 5°$)
- Con $f = 0.05$ y $\phi_n = 20°$:
  $\eta = \dfrac{\cos\phi_n - f\tan\lambda}{\cos\phi_n + f\cot\lambda} = \dfrac{0.9397 - 0.0080}{0.9397 + 0.3142} = \boxed{74.3\%}$

### 6.5 Cremallera y piñón

Engrane recto contra una "rueda de radio infinito". Convierte **rotación en
traslación**. Es lo que mueve la dirección de tu auto y los ejes de muchas CNC.

$$v_{\text{cremallera}} = \omega_{\text{piñón}}\cdot r_{\text{piñón}}$$

---

## 7. Trenes ordinarios

**Ordinario** = todos los ejes están **fijos** al bastidor. (En contraste con los
epicíclicos, donde un eje se mueve.)

### Valor del tren

$$\boxed{\ e = \frac{\prod \text{dientes de los engranes CONDUCTORES}}{\prod \text{dientes de los engranes CONDUCIDOS}}\ }$$

$$\omega_{\text{salida}} = e\cdot\omega_{\text{entrada}}$$

- $|e| < 1$ → **reductor** (lo normal)
- $|e| > 1$ → **multiplicador**

### Signos

**Cada engranaje externo invierte el sentido.** Regla rápida:

$$\text{signo} = (-1)^{\#\text{mallas externas}}$$

Las mallas **internas** (engrane dentro de corona) **no** invierten.

### Engranes locos (*idlers*)

Un engrane que es a la vez conducido y conductor **se cancela** de la ecuación:

$$e = \frac{N_2}{N_3}\cdot\frac{N_3}{N_4} = \frac{N_2}{N_4}$$

> **Un engrane loco NO cambia la magnitud de la relación — solo el signo (y la
> distancia entre ejes).** Se usa para: invertir el sentido de giro, o salvar una
> distancia grande sin hacer engranes gigantes.

### Trenes compuestos

Cuando **dos engranes van montados en el mismo eje**, giran juntos y **sí** multiplican
la relación. Es la única forma de lograr reducciones grandes en poco espacio.

```
   TREN SIMPLE (con loco)          TREN COMPUESTO
   
   ●2 ── ●3 ── ●4                  ●2 ── ●3
        (loco)                           ║       <- 3 y 4 en el MISMO eje
   e = N2/N4                            ●4 ── ●5
                                   
                                   e = (N2/N3)(N4/N5)
```

**Regla práctica:** una etapa de engranes rectos se limita a ~6:1 (más allá, los
tamaños se vuelven absurdos). Para 30:1 necesitas dos etapas compuestas de ~5.5:1.

---

## 8. Trenes revertidos

**Tren compuesto donde la entrada y la salida son COAXIALES** (mismo eje).

```
        ┌──────────────────┐
   ent ─┤ ●2      ●4       ├─ sal      2 y 5 en el MISMO eje geometrico
        │  ╲      ║        │           3 y 4 en el mismo eje intermedio
        │   ●3════●5       │
        └──────────────────┘
```

Se usa en transmisiones de automóvil, cajas de velocidades de torno y relojes.

### La restricción geométrica

Los dos pares deben tener **la misma distancia entre centros**:

$$r_2 + r_3 = r_4 + r_5$$

Y si todos tienen el **mismo módulo**:

$$\boxed{\ N_2 + N_3 = N_4 + N_5\ }$$

> Si los módulos son distintos ($m_a$ para el par 2-3, $m_b$ para el 4-5), la
> restricción es $m_a(N_2+N_3) = m_b(N_4+N_5)$.

### Ejemplo de diseño

> **Problema:** diseñar un tren revertido con relación **12:1**, mismo módulo,
> mínimo 17 dientes por engrane.

**Estrategia:** factoriza $12 = r_1\times r_2$ y busca $N_2+N_3 = N_4+N_5 = S$.

Con $N_3 = r_1N_2$: $N_2(1+r_1) = S$. Con $N_5 = r_2N_4$: $N_4(1+r_2) = S$.

Probando $S = 100$ con $r_1 = 4$ y $r_2 = 3$:

$$N_2 = \frac{100}{1+4} = 20, \quad N_3 = 80 \qquad N_4 = \frac{100}{1+3} = 25, \quad N_5 = 75$$

**Verificación:**
- $e = \frac{20}{80}\cdot\frac{25}{75} = \frac{1}{4}\cdot\frac{1}{3} = \frac{1}{12}$ ✓ **12:1 exacto**
- $N_2+N_3 = 100 = N_4+N_5$ ✓ **coaxial**
- Todos $\ge 17$ dientes ✓ **sin interferencia**
- Signo: 2 mallas externas → $(-1)^2 = +$ → **entrada y salida giran igual** ✓

$$\boxed{N_2 = 20,\quad N_3 = 80,\quad N_4 = 25,\quad N_5 = 75}$$

*(Nota: $S = 96$ con $r_1=3$ daría $N_2=24$, $N_3=72$, pero $N_4 = 96/5 = 19.2$ no es
entero. Por eso hay que probar varios $S$: la solución debe dar **enteros en ambos
pares**.)*

---

## 9. Trenes epicíclicos (planetarios)

### Por qué son especiales

$$M = 3(L-1) - 2J_1 - J_2 = \boxed{2}$$

**Tienen DOS grados de libertad.** Necesitas **dos entradas** (o una entrada más un
miembro fijo) para determinar el movimiento.

**Eso es su superpoder:** con la misma caja obtienes relaciones distintas según qué
miembro fijes. Es la base de las transmisiones automáticas.

### Componentes

```
                  ┌─────────────────┐
                  │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │  <- CORONA / ANILLO (ring), dientes internos
                  │  ╭───────────╮  │
                  │  │    ●P     │  │  <- PLANETA(S) (planet)
                  │  │   ╱ ╲     │  │
                  │  │  ╱   ●S   │  │  <- SOL (sun)
                  │  │ ╱     ╲   │  │
                  │  │●P      ●P │  │
                  │  ╰─────┬─────╯  │
                  │ ▓▓▓▓▓▓▓│▓▓▓▓▓▓▓ │
                  └────────┼────────┘
                        PORTADOR (carrier / arm)  <- conecta los ejes de los planetas
```

### Restricción geométrica

$$\boxed{\ N_{\text{corona}} = N_{\text{sol}} + 2\,N_{\text{planeta}}\ }$$

*(Porque el radio de la corona = radio del sol + 2 radios de planeta.)*

**Para $k$ planetas igualmente espaciados**, además se requiere que
$\frac{N_{\text{sol}} + N_{\text{corona}}}{k}$ sea **entero** — si no, los planetas no
caben con los dientes alineados.

### La fórmula de Willis (ecuación del tren)

> **La idea:** desde el marco de referencia del **portador**, el planetario se ve
> como un tren **ordinario**. Así que restamos la velocidad del portador de todo.

$$\boxed{\ \frac{\omega_L - \omega_A}{\omega_F - \omega_A} = e\ }$$

| Símbolo | Significado |
|---|---|
| $\omega_F$ | Velocidad del **primer** engrane del tren |
| $\omega_L$ | Velocidad del **último** engrane del tren |
| $\omega_A$ | Velocidad del **portador (brazo)** |
| $e$ | Valor del tren **calculado como si el portador estuviera fijo** |

**Los tres pasos:**
1. **Ignora que el portador se mueve** y calcula $e$ como tren ordinario, con signos.
2. Identifica cuál es $F$ y cuál es $L$ (elección libre, pero **$e$ debe calcularse en
   ese mismo orden**).
3. Sustituye los dos valores conocidos y despeja el tercero.

> ⚠️ **Errores fatales:** (a) usar $e$ con el portador incluido — el portador **nunca**
> entra en el cálculo de $e$; (b) invertir $F$ y $L$ al calcular $e$ pero no en la
> fórmula.

### Ejemplo completo

> **Datos:** sol $N_s = 30$, planeta $N_p = 20$, corona $N_r = 70$.
> **Corona fija**, sol de entrada a **100 rpm CCW**.
> **Encuentra:** velocidad del portador y de los planetas.

**Verificación geométrica:** $N_r = N_s + 2N_p = 30 + 40 = 70$ ✓

**Paso 1 — Calcular $e$** (con $F$ = sol, $L$ = corona, portador fijo):

Del sol al planeta: **malla externa** → $-N_s/N_p$
Del planeta a la corona: **malla interna** → $+N_p/N_r$

$$e = \left(-\frac{N_s}{N_p}\right)\left(+\frac{N_p}{N_r}\right) = -\frac{N_s}{N_r} = -\frac{30}{70} = -0.428571$$

*(Fíjate: $N_p$ se cancela — **el planeta es un engrane loco** en cuanto a magnitud.
Solo importa para el signo y la geometría.)*

**Paso 2 — Aplicar Willis** con $\omega_L = \omega_{\text{corona}} = 0$,
$\omega_F = \omega_{\text{sol}} = 100$:

$$\frac{0 - \omega_A}{100 - \omega_A} = -0.428571$$
$$-\omega_A = -42.8571 + 0.428571\,\omega_A$$
$$-1.428571\,\omega_A = -42.8571$$
$$\boxed{\omega_A = 30.0\ \text{rpm CCW}}$$

**Verificación con la fórmula conocida** para corona fija:
$$\frac{\omega_A}{\omega_s} = \frac{N_s}{N_s + N_r} = \frac{30}{100} = 0.30 \Rightarrow \omega_A = 30\ \text{rpm}\ \checkmark$$

**Paso 3 — Velocidad del planeta.** Willis con $F$ = sol, $L$ = planeta:
$$e' = -\frac{N_s}{N_p} = -\frac{30}{20} = -1.5$$
$$\frac{\omega_p - 30}{100 - 30} = -1.5 \Rightarrow \omega_p - 30 = -105$$
$$\boxed{\omega_p = -75\ \text{rpm (CW)}}$$

**Verificación física (rodadura):** el planeta rueda entre el sol y la corona.
Con radios proporcionales a los dientes ($r_s = 15$, $r_p = 10$, $r_r = 35$):
- Centro del planeta: a $r_s + r_p = 25$ del eje → $v_{\text{centro}} = 30(25) = 750$
- En el contacto **con el sol** (10 hacia adentro del centro):
  $v = 750 - 10(-75) = 750 + 750 = 1500$. Y el sol da $100(15) = 1500$ ✓
- En el contacto **con la corona** (10 hacia afuera):
  $v = 750 + 10(-75) = 750 - 750 = 0$. Y la corona está fija ✓

**Ambos contactos cuadran perfectamente.** ✓

### Método tabular (superposición)

Alternativa a Willis. Se basa en descomponer el movimiento en **dos movimientos
simples que se suman**:

1. **Bloquear todo el conjunto** (como si fuera un solo cuerpo) y girarlo $+1$ vuelta
   junto con el portador. Todos los miembros giran $+1$.
2. **Fijar el portador** y girar el sol $x$ vueltas. Ahora es un **tren ordinario**:
   las demás velocidades se propagan con las relaciones de dientes.
3. **Sumar** las dos filas y ajustar $x$ para cumplir la condición de frontera.

Para nuestro caso ($N_s=30$, $N_p=20$, $N_r=70$, **corona fija**):

| Paso | Portador | Sol (30) | Planeta (20) | Corona (70) |
|---|---|---|---|---|
| **1.** Todo bloqueado, $+1$ vuelta | $+1$ | $+1$ | $+1$ | $+1$ |
| **2.** Portador fijo, sol $+x$ | $0$ | $+x$ | $-1.5\,x$ | $-0.42857\,x$ |
| **Suma** | $1$ | $1+x$ | $1-1.5x$ | $1-0.42857x$ |

En el paso 2: del sol al planeta la malla es **externa** → $-N_s/N_p = -1.5$;
del planeta a la corona es **interna** → $\times(+N_p/N_r)$, dando en total
$-N_s/N_r = -0.42857$ para la corona.

**Condición: la corona está fija** → $1 - 0.42857x = 0 \Rightarrow x = 2.3333$

| | Portador | Sol | Planeta | Corona |
|---|---|---|---|---|
| **Resultado** | $1$ | $3.3333$ | $-2.5$ | $0$ |

$$\frac{\omega_{\text{portador}}}{\omega_{\text{sol}}} = \frac{1}{3.3333} = 0.30 \Rightarrow \omega_A = 0.30(100) = 30\ \text{rpm}\ \checkmark$$
$$\frac{\omega_{\text{planeta}}}{\omega_{\text{sol}}} = \frac{-2.5}{3.3333} = -0.75 \Rightarrow \omega_p = -75\ \text{rpm}\ \checkmark$$

**Coincide con Willis exactamente.** ✓

> **Cuál usar:** Willis es más rápido y menos propenso a error de signo. El método
> tabular es útil cuando hay **varios engranes encadenados** o cuando quieres ver de
> un vistazo todas las velocidades a la vez. Si tu profesor pide uno específico, usa
> ese; si no, **Willis**.

### Eficiencia de los planetarios

⚠️ **Contraintuitivo pero importante:** un planetario con relación muy alta puede
tener **eficiencia baja** por la **potencia circulante** — potencia que da vueltas
internamente entre los engranes sin salir. Un planetario de 100:1 en una etapa puede
tener 50% de eficiencia, mientras que uno de 5:1 tiene 98%.

**Regla:** planetarios simples hasta ~10:1 son muy eficientes. Más allá, usa etapas
en serie.

---

## 10. Diferenciales

Un **diferencial** es un tren epicíclico (usualmente cónico) que aprovecha
directamente que $M = 2$.

```
              rueda izq                    rueda der
                 ●═══════╗          ╔═══════●
                         ║  ╭───╮   ║
                    ═════╬══│ ▓ │═══╬═════        <- corona, movida por
                         ║  ╰───╯   ║                el eje cardan
                         ╚══════════╝
                          (portador)
```

**La ecuación clave:**

$$\boxed{\ \omega_{\text{izq}} + \omega_{\text{der}} = 2\,\omega_{\text{corona}}\ }$$

**Interpretación:** la corona impone el **promedio** de las velocidades de las ruedas.
Cada rueda puede girar distinto (al tomar una curva, la exterior gira más rápido) sin
que nada se fuerce.

**Casos:**
- Recta: $\omega_{izq} = \omega_{der} = \omega_{corona}$
- Curva: una sube y la otra baja, pero el promedio se mantiene
- **Una rueda en el hielo:** $\omega_{\text{hielo}} = 2\omega_{corona}$ y
  $\omega_{\text{otra}} = 0$. **El auto no avanza.** Por eso existen los diferenciales
  de deslizamiento limitado y los bloqueos.

> **Nota mecatrónica:** un diferencial es un **sumador mecánico**. La misma estructura
> se usa en robótica (muñecas diferenciales de 2 GDL con motores en la base) y en
> sistemas de dirección asistida.

---

## 11. Código en Python

```python
import numpy as np

# ---------- Engranes rectos ----------
def engrane_recto(m, N, phi_deg=20.0):
    """Geometria completa de un engrane recto de altura completa."""
    phi = np.radians(phi_deg)
    d = m*N
    return dict(d=d, r=d/2, rb=(d/2)*np.cos(phi), ra=d/2 + m, rf=d/2 - 1.25*m,
                do=m*(N+2), dr=m*(N-2.5), p=np.pi*m, pb=np.pi*m*np.cos(phi))

def relacion_contacto(m, N2, N3, phi_deg=20.0):
    phi = np.radians(phi_deg)
    g2, g3 = engrane_recto(m, N2, phi_deg), engrane_recto(m, N3, phi_deg)
    C = (g2['d'] + g3['d'])/2
    Z = (np.sqrt(g2['ra']**2 - g2['rb']**2) +
         np.sqrt(g3['ra']**2 - g3['rb']**2) - C*np.sin(phi))
    return Z/g2['pb'], Z, C

def N_min_cremallera(phi_deg=20.0, k=1.0):
    return 2*k/np.sin(np.radians(phi_deg))**2

def N_min_par(phi_deg=20.0, mG=1.0, k=1.0):
    s2 = np.sin(np.radians(phi_deg))**2
    return 2*k*(mG + np.sqrt(mG**2 + (1 + 2*mG)*s2)) / ((1 + 2*mG)*s2)


# ---------- Trenes epiciclicos: formula de Willis ----------
def willis(e, wF=None, wL=None, wA=None):
    """
    (wL - wA)/(wF - wA) = e.   Da exactamente UNO de los tres como None.
    """
    if wA is None:   return (wL - e*wF)/(1 - e)
    if wL is None:   return wA + e*(wF - wA)
    if wF is None:   return wA + (wL - wA)/e
    raise ValueError("deja exactamente una incognita en None")


# --- Ejemplo de engranes rectos ---
m, N2, N3 = 3., 20, 40
mp, Z, C = relacion_contacto(m, N2, N3)
print(f"C = {C:.1f} mm   Z = {Z:.4f} mm   mp = {mp:.4f}  {'OK' if mp > 1.4 else 'BAJA'}")
# C = 90.0 mm   Z = 14.4819 mm   mp = 1.6352  OK

for phi in (14.5, 20., 25.):
    print(f"phi = {phi:4.1f} deg -> N_min(cremallera) = {N_min_cremallera(phi):5.2f}"
          f"   N_min(par igual) = {N_min_par(phi):5.2f}")
# phi = 14.5 deg -> N_min(cremallera) = 31.90   N_min(par igual) = 22.23
# phi = 20.0 deg -> N_min(cremallera) = 17.10   N_min(par igual) = 12.32
# phi = 25.0 deg -> N_min(cremallera) = 11.20   N_min(par igual) =  8.36


# --- Planetario: sol 30, planeta 20, corona 70, corona fija, sol a 100 rpm ---
Ns, Np, Nr = 30, 20, 70
assert Nr == Ns + 2*Np, "no cumple la restriccion geometrica"

e_sol_corona = (-Ns/Np) * (Np/Nr)          # externa * interna
w_arm = willis(e_sol_corona, wF=100., wL=0., wA=None)
w_pla = willis(-Ns/Np,       wF=100., wA=w_arm, wL=None)
print(f"\ne(sol->corona) = {e_sol_corona:.6f}")
print(f"w_portador = {w_arm:.4f} rpm     w_planeta = {w_pla:.4f} rpm")
# e(sol->corona) = -0.428571
# w_portador = 30.0000 rpm     w_planeta = -75.0000 rpm

# Verificacion por velocidades tangenciales (rodadura del planeta)
rs, rp = Ns/2., Np/2.
v_centro = w_arm*(rs + rp)
print(f"contacto con el sol   : {v_centro - rp*w_pla:8.2f}  vs  sol   = {100*rs:8.2f}")
print(f"contacto con la corona: {v_centro + rp*w_pla:8.2f}  vs  corona = {0*Nr/2:8.2f}")
# contacto con el sol   :  1500.00  vs  sol   =  1500.00
# contacto con la corona:     0.00  vs  corona =     0.00


# --- Buscar trenes revertidos con relacion dada ---
def trenes_revertidos(ratio, Nmin=17, Smax=200):
    sols = []
    for S in range(2*Nmin, Smax+1):
        for N2 in range(Nmin, S-Nmin+1):
            N3 = S - N2
            for N4 in range(Nmin, S-Nmin+1):
                N5 = S - N4
                if abs((N3/N2)*(N5/N4) - ratio) < 1e-9:
                    sols.append((N2, N3, N4, N5, S))
    return sols

for s in trenes_revertidos(12)[:5]:
    print(f"N2={s[0]:3d} N3={s[1]:3d} N4={s[2]:3d} N5={s[3]:3d}  (S={s[4]})")
```

---

## Errores frecuentes

| # | Error | Corrección |
|---|---|---|
| 1 | Engranar módulos distintos | **Imposible.** Mismo $m$ y mismo $\phi$ |
| 2 | Contar el engrane loco en la magnitud de $e$ | Se cancela; solo afecta el signo |
| 3 | Incluir el portador al calcular $e$ en Willis | **Nunca.** $e$ es con el portador fijo |
| 4 | Tornillo de $N_w$ entradas: usar $N_g/1$ | Es $N_g/N_w$ |
| 5 | Olvidar el signo de las mallas externas | $(-1)^{\#\text{externas}}$ |
| 6 | Confundir $r$ con $r_b$ | $r_b = r\cos\phi$ |
| 7 | Diseñar un piñón de 12 dientes a 20° contra cremallera | Interferencia. Mínimo 18 |
| 8 | Olvidar $N_2+N_3 = N_4+N_5$ en trenes revertidos | Si no, los ejes no son coaxiales |
| 9 | Suponer que un planetario de relación alta es eficiente | Potencia circulante |
| 10 | Confundir signo de malla interna | Las internas **no** invierten |

---

## Problemas

### P7.1
Un tren tiene $N_2 = 18$, $N_3 = 45$ (loco), $N_4 = 54$. Calcula $e$ y el sentido de
giro de la salida si la entrada gira CW.

<details><summary>Solución</summary>

$$e = \frac{N_2}{N_3}\cdot\frac{N_3}{N_4} = \frac{N_2}{N_4} = \frac{18}{54} = \frac{1}{3}$$

$N_3$ es **loco** → se cancela. La reducción es 3:1.

**Signo:** hay **2 mallas externas** → $(-1)^2 = +1$ → la salida gira **en el mismo
sentido** que la entrada, o sea **CW**.

$$\boxed{e = +1/3,\quad \text{salida CW}}$$

Sin el loco (2 engranando directo con 4) la salida giraría CCW. **Ese es el único
efecto real del loco.**
</details>

### P7.2
Un par de engranes con $m = 4$ mm, $\phi = 20°$, $N_2 = 22$, $N_3 = 55$. Calcula
$C$, $p_b$ y la relación de contacto.

<details><summary>Solución</summary>

$d_2 = 88$ mm, $d_3 = 220$ mm → $C = 154$ mm
$r_{b2} = 44\cos20° = 41.346$ mm; $r_{b3} = 110\cos20° = 103.366$ mm
$r_{a2} = 44+4 = 48$ mm; $r_{a3} = 110+4 = 114$ mm
$p_b = \pi(4)\cos20° = 11.808$ mm

$$Z = \sqrt{48^2 - 41.346^2} + \sqrt{114^2 - 103.366^2} - 154\sin20°$$
$$= \sqrt{2304 - 1709.5} + \sqrt{12996 - 10684.6} - 52.671$$
$$= 24.382 + 48.077 - 52.671 = 19.788\ \text{mm}$$

$$m_p = \frac{19.788}{11.809} = \boxed{1.676}\ \checkmark\ (>1.4)$$

Interferencia: $N_2 = 22 > 18$ ✓ sin problema.
</details>

### P7.3
En un planetario, $N_{\text{sol}} = 24$, $N_{\text{corona}} = 72$. (a) ¿Cuántos
dientes tiene el planeta? (b) Si se fija el **sol** y la corona gira a 200 rpm,
¿cuál es la velocidad del portador?

<details><summary>Solución</summary>

**(a)** $N_r = N_s + 2N_p \Rightarrow 72 = 24 + 2N_p \Rightarrow \boxed{N_p = 24}$

**(b)** $F$ = corona, $L$ = sol (o al revés, con $e$ consistente).
Con el portador fijo, de la **corona al sol**:
$$e = \left(+\frac{N_r}{N_p}\right)\left(-\frac{N_p}{N_s}\right) = -\frac{N_r}{N_s} = -\frac{72}{24} = -3$$
*(interna, luego externa)*

Willis con $\omega_F = \omega_r = 200$, $\omega_L = \omega_s = 0$:
$$\frac{0 - \omega_A}{200 - \omega_A} = -3 \Rightarrow -\omega_A = -600 + 3\omega_A$$
$$-4\omega_A = -600 \Rightarrow \boxed{\omega_A = 150\ \text{rpm}}$$

**Verificación con la fórmula conocida** (sol fijo):
$$\frac{\omega_A}{\omega_r} = \frac{N_r}{N_s+N_r} = \frac{72}{96} = 0.75 \Rightarrow \omega_A = 150\ \checkmark$$

Nota: reducción de solo 1.33:1. **Fijar el sol da mucho menos reducción que fijar la
corona** (que daría $\omega_A/\omega_s = 24/96 = 0.25$, o sea 4:1). Esa es
precisamente la razón de ser de las transmisiones automáticas: la misma caja, tres
relaciones distintas según qué frenes.
</details>

### P7.4
Diseña un tren revertido con relación **exactamente 9:1**, mismo módulo, con todos los
engranes de al menos 17 dientes.

<details><summary>Solución</summary>

$9 = 3\times3$. Con $N_2+N_3 = N_4+N_5 = S$ y ambos pares 3:1:
$$N_2 = \frac{S}{4}, \quad N_3 = \frac{3S}{4}$$

Necesitamos $S$ divisible entre 4 y $S/4 \ge 17 \Rightarrow S \ge 68$.

Con $S = 72$: $N_2 = N_4 = 18$, $N_3 = N_5 = 54$.

**Verificación:**
- $e = \frac{18}{54}\cdot\frac{18}{54} = \frac{1}{3}\cdot\frac{1}{3} = \frac{1}{9}$ ✓
- $18+54 = 72 = 18+54$ ✓ coaxial
- Todos $\ge 17$ ✓

$$\boxed{N_2 = N_4 = 18,\qquad N_3 = N_5 = 54}$$

**Alternativa asimétrica** ($9 = 4.5\times 2$): con $S = 66$, $r_1 = 2$:
$N_2 = 22$, $N_3 = 44$; $r_2 = 4.5$: $N_4 = 12$ ✗ (menos de 17). Descartada.
Con $S = 110$: $r_1=4.5 \Rightarrow N_2 = 20$, $N_3 = 90$; $r_2=2 \Rightarrow N_4 = 36.67$ ✗.
**La solución simétrica es la más limpia.**
</details>

### P7.5
Un reductor de tornillo sin fin tiene 3 entradas, corona de 60 dientes, paso axial
8 mm y diámetro de paso del tornillo 50 mm. Calcula la relación, el ángulo de avance,
y determina si es autobloqueante.

<details><summary>Solución</summary>

$$m_G = \frac{N_g}{N_w} = \frac{60}{3} = \boxed{20:1}$$

$$L = p_x\,N_w = 8(3) = 24\ \text{mm}$$
$$\tan\lambda = \frac{L}{\pi d_w} = \frac{24}{\pi(50)} = \frac{24}{157.08} = 0.152789$$
$$\lambda = \boxed{8.69°}$$

**Autobloqueo:** $\lambda = 8.69° > 5°$ (ángulo de fricción típico) →
**NO es autobloqueante.** Se puede mover desde la corona.

> **Advertencia de diseño:** si esto fuera el reductor de un montacargas o un portón,
> **la carga bajaría sola al quitar la energía.** Necesitarías un freno
> electromagnético. Para autobloqueo habría que usar **una sola entrada**
> ($N_w = 1$): entonces $L = 8$, $\tan\lambda = 8/157.08 = 0.0509$, $\lambda = 2.92°$
> → **sí autobloqueante**, y de paso la relación sube a 60:1.
</details>

---

**Anterior:** [06 — Levas](06-levas.md) · **Siguiente:** [08 — Síntesis de mecanismos](08-sintesis.md)
