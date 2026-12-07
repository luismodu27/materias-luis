# Máquinas Eléctricas — Guía completa

**Ingeniería Mecatrónica · 5.º semestre · TecNM**

Esta guía está escrita con una regla de oro: **no se da por hecho nada.** Cada vez que
un tema se apoya en algo que viste en Electromagnetismo, Análisis de Circuitos
Eléctricos, Ecuaciones Diferenciales, Dinámica o Cálculo, ese tema se vuelve a
explicar aquí desde cero, en el punto donde se necesita. No tienes que ir a buscar
apuntes viejos.

---

## Cómo usar esta guía

Léela en orden. Cada módulo se apoya en el anterior:

| # | Archivo | Tema | ¿Por qué va aquí? |
|---|---------|------|-------------------|
| 0 | [`00-prerrequisitos.md`](00-prerrequisitos.md) | Fasores, potencia AC, trifásico, magnetismo, mecánica rotacional, por unidad | **No lo saltes.** El 80 % de los tropiezos en esta materia son de aquí, no de las máquinas. |
| 1 | [`01-circuitos-magneticos.md`](01-circuitos-magneticos.md) | Circuitos magnéticos, saturación, histéresis, pérdidas, fuerza y par de origen magnético | Es el "lenguaje" común de **todas** las máquinas. |
| 2 | [`02-transformadores.md`](02-transformadores.md) | Transformador ideal y real, pruebas, regulación, eficiencia, autotransformador, trifásicos | La máquina más simple: sin partes móviles. Aquí se aprende el método. |
| 3 | [`03-maquinas-cd.md`](03-maquinas-cd.md) | Generadores y motores de CD, conmutación, control de velocidad | La primera máquina rotatoria. La más intuitiva y la más usada en robótica. |
| 4 | [`04-maquinas-sincronas.md`](04-maquinas-sincronas.md) | Campo giratorio, alternadores, motor síncrono, corrección de FP | Aquí nace la generación eléctrica mundial. |
| 5 | [`05-maquinas-induccion.md`](05-maquinas-induccion.md) | Motor de inducción trifásico y monofásico, deslizamiento, par, arranque, VFD | El caballo de batalla industrial: ~85 % de los motores del planeta. |
| 6 | [`06-motores-especiales.md`](06-motores-especiales.md) | PaP, servo, BLDC/PMSM, SRM, selección y dimensionamiento | **El módulo más mecatrónico.** Aquí conecta todo con control y robótica. |

Material de apoyo:

| Archivo | Contenido |
|---------|-----------|
| [`07-formulario.md`](07-formulario.md) | Todas las fórmulas en una hoja, ordenadas por unidad, con unidades y condiciones de validez |
| [`08-problemas-resueltos.md`](08-problemas-resueltos.md) | 30 problemas tipo examen resueltos paso a paso |
| [`09-glosario-y-placa-de-datos.md`](09-glosario-y-placa-de-datos.md) | Glosario ES/EN y cómo leer una placa de datos real |
| [`10-plan-de-estudio.md`](10-plan-de-estudio.md) | Ruta de 16 semanas, errores frecuentes, checklist de examen |

---

## De qué trata realmente esta materia

En una sola frase:

> **Máquinas Eléctricas estudia los dispositivos que convierten energía eléctrica en
> energía mecánica (motores), energía mecánica en eléctrica (generadores), o energía
> eléctrica en energía eléctrica de otro nivel de voltaje (transformadores) — todos
> usando el campo magnético como intermediario.**

El campo magnético es el "engrane invisible". Es el único actor que aparece en las
tres conversiones. Por eso la Unidad 1 es de circuitos magnéticos: si dominas el campo,
las cinco unidades siguientes son variaciones del mismo tema.

Las **cuatro leyes** que sostienen la materia completa:

| Ley | Expresión | Qué hace en una máquina |
|-----|-----------|-------------------------|
| **Ampère** | $\oint \vec{H}\cdot d\vec{l} = N i$ | La corriente **crea** el campo magnético |
| **Faraday** | $e = -\dfrac{d\lambda}{dt}$ | El campo variable **crea** voltaje → efecto **generador** |
| **Lorentz / BLI** | $\vec{F} = i\,\vec{L}\times\vec{B}$ | El campo sobre una corriente **crea** fuerza → efecto **motor** |
| **Lenz** | el signo $(-)$ de Faraday | Todo se opone al cambio → de aquí sale la **conservación de energía** |

Toda máquina eléctrica es un arreglo de hierro y cobre diseñado para que estas cuatro
leyes trabajen juntas de forma útil.

---

## Mapa de conexiones con tus materias previas

No hace falta que las repases: lo necesario está reexplicado en el Módulo 0 y dentro de
cada unidad. Esta tabla es solo para que veas de dónde viene cada pieza.

| Materia que ya cursaste | Qué se reusa en Máquinas Eléctricas | Dónde se reexplica |
|---|---|---|
| **Cálculo diferencial e integral** | Derivada como razón de cambio ($e = -N\,d\Phi/dt$), integral como área (valor eficaz, energía en el campo) | §0.1, §1.7 |
| **Cálculo vectorial** | Producto cruz ($\vec{F}=i\vec{L}\times\vec{B}$), flujo de un campo a través de una superficie, integral de línea (Ampère) | §0.4 |
| **Álgebra lineal** | Números complejos como vectores, transformación de coordenadas (base para Park/Clarke en FOC) | §0.1, §6.4 |
| **Ecuaciones diferenciales** | Circuito RL de un devanado, respuesta transitoria de arranque, ecuación mecánica $J\dot\omega = \tau_e - \tau_L$ | §0.5, §3.9 |
| **Electromagnetismo** | $B$, $H$, $\mu$, flujo, Ampère, Faraday, Lenz, fuerza de Lorentz | §0.4 (completo) |
| **Análisis de circuitos eléctricos** | Fasores, impedancia, Thévenin, potencia compleja, trifásico Y-Δ | §0.1–§0.3 (completo) |
| **Estática y Dinámica** | Par = fuerza × brazo, $P=\tau\omega$, momento de inercia, equilibrio de pares | §0.5 |
| **Ciencia de materiales** | Ferromagnetismo, dominios, aleaciones Si-Fe, imanes de NdFeB y ferrita | §1.4, §6.4 |
| **Fundamentos de termodinámica** | Balance de energía, eficiencia, disipación de calor, clases de aislamiento | §2.9, §9 |
| **Estadística y control de calidad** | Tolerancias de placa, factor de servicio, ensayos normalizados | §9 |
| **Metrología** | Uso de wattímetro, método de los dos wattímetros, pruebas normalizadas | §0.3, §2.6 |

Materias que llevas **en paralelo** este semestre y que se cruzan con esta:

- **Electrónica analógica** → los drivers, el puente H, los IGBT/MOSFET que alimentan al motor.
- **Electrónica digital** → el PWM, la conmutación de un BLDC, el control de un PaP.
- **Mecanismos** → la carga mecánica que el motor debe mover (inercia reflejada, relación de transmisión). Se usa en §6.7.
- **Análisis de fluidos** → bombas y ventiladores, las cargas más comunes de un motor (par cuadrático). Se usa en §5.8.

---

## Convenciones que uso en toda la guía

- **Unidades SI** siempre. Cuando aparezca una unidad comercial (HP, rpm, °F) la convierto explícitamente.
- **1 HP = 746 W** (caballo de fuerza mecánico).
- **Mayúsculas = fasor o valor eficaz** ($V$, $I$); **minúsculas = valor instantáneo** ($v(t)$, $i(t)$).
- Subíndice $\phi$ = por fase; subíndice $L$ = de línea.
- Los ángulos de impedancia positivos son **inductivos**.
- Un factor de potencia **atrasado** (lagging) significa que la corriente atrasa al voltaje → carga inductiva.
- 🔴 marca un **error clásico de examen**.
- 🔧 marca una **aplicación mecatrónica** directa.
- 📐 marca una **demostración** que puedes saltarte en primera lectura y volver después.

---

## Cómo pedirme cosas en este chat

Este chat es **exclusivo de Máquinas Eléctricas**. Puedes pedirme:

- "Explícame otra vez §5.4 con otra analogía"
- "Ponme 10 problemas de transformadores nivel examen"
- "Hazme una herramienta interactiva de la curva par-velocidad del motor de inducción"
- "Revisa mi solución de este problema" (mándame foto o texto)
- "Simula qué pasa si subo la resistencia del rotor"
- "Prepárame un repaso rápido de 1 hora para el examen de la unidad 3"

Y también: "no entendí nada de esto, explícamelo como si tuviera 12 años". Esa petición
es completamente válida y la voy a tomar en serio.
