# 00 · Cómo usar esta guía, mapa de la materia y plan de 16 semanas

---

## 1. Qué es realmente Electrónica Analógica

Hasta ahora, en **Análisis de circuitos eléctricos**, todos tus componentes eran
**lineales**: resistencias, capacitores, inductores, fuentes. Un componente lineal
cumple que si duplicas la entrada, se duplica la salida, y valen superposición,
Thévenin y los fasores.

Electrónica Analógica introduce el **componente no lineal y activo**: el
semiconductor. Esto rompe dos cosas y a cambio te regala una tercera:

| | Circuitos lineales | Circuitos con semiconductores |
|---|---|---|
| Superposición | Siempre válida | **No válida** en general |
| Relación $i$–$v$ | Recta ($v = Ri$) | Curva (exponencial, cuadrática) |
| Ganancia de potencia | Imposible ($P_\text{sal} \le P_\text{ent}$) | **Posible**: el dispositivo controla la energía de una fuente externa |

Esa tercera fila es la razón de existir de la materia. Un transistor no "crea"
energía: usa una señal pequeña para **modular** la corriente que entrega la
fuente de alimentación. Eso es amplificar.

**La estrategia central del curso** —y si entiendes esto entiendes el 70 % de la
materia— es:

> **Divide y vencerás: análisis DC + análisis AC.**
>
> 1. **DC (polarización):** apagas la señal y calculas en qué punto de su curva
>    está trabajando el dispositivo. Ese es el **punto Q** (quiescent = en
>    reposo). Aquí el circuito es no lineal y usas modelos aproximados.
> 2. **AC (pequeña señal):** alrededor del punto Q, la curva se parece a una
>    recta (esto es literalmente la derivada del cálculo diferencial). Sustituyes
>    el dispositivo por un **modelo lineal equivalente** y vuelves a usar todas
>    las herramientas de Análisis de Circuitos.
> 3. **Superpones** los dos resultados: la señal real es $v_{TOTAL} = V_{DC} + v_{ac}$.

Todo el curso es aplicar ese ciclo a: diodo → BJT → FET → amplificador operacional.

---

## 2. Mapa mental de la materia

```
                    MATERIAL SEMICONDUCTOR (Si dopado)
                               │
                    ┌──────────┴──────────┐
                    │    UNIÓN P-N        │  ← U1
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
          1 unión          2 uniones      campo eléctrico
              │                │                │
           DIODO             BJT               FET
            U1              U3a               U3b
              │                │                │
    ┌─────────┴────┐      ┌────┴────┐      ┌────┴────┐
 rectificar    regular  amplificar interruptor  amplificar/switch
    │             │         │          │            │
    └──── FUENTE ─┘         └──── multietapa ───────┘
          U2                        U3c
                                     │
                            par diferencial
                                     │
                    ┌────────────────┴────────────────┐
                    │  AMPLIFICADOR OPERACIONAL (U4)  │
                    │  = todo lo anterior en un chip  │
                    └────────────────┬────────────────┘
                                     │
              inversor · no inversor · comparador · sumador
              restador · integrador · derivador · convertidores
```

**La historia que cuenta el curso:** el par diferencial de la Unidad 3 es
literalmente la etapa de entrada del amplificador operacional de la Unidad 4. No
son cuatro temas sueltos: son un solo edificio construido de abajo hacia arriba.

---

## 3. Cómo se conecta con lo que YA cursaste

> Esta guía **no da por hecho** nada de lo siguiente. Cada concepto se vuelve a
> explicar donde se usa, y el archivo [01 · Prerrequisitos](01-prerrequisitos.md)
> los desarrolla todos desde cero. Esta tabla es sólo para que veas de dónde
> viene cada pieza.

| Materia cursada | Qué aporta exactamente | Dónde aparece |
|---|---|---|
| **Química** (1º) | Enlace covalente, tabla periódica: el Si es grupo IV (4 electrones de valencia); el dopado usa grupo V (donadores) y grupo III (aceptores) | U1 §1 |
| **Cálculo diferencial** (1º) | La **derivada** es el análisis de pequeña señal: $r_d = \frac{dv_D}{di_D}$, $g_m = \frac{di_D}{dv_{GS}}$. La **serie de Taylor** justifica por qué podemos linealizar | U1, U3, [01 §9](01-prerrequisitos.md) |
| **Metrología y normalización** (1º) | Incertidumbre, calibración, uso correcto de multímetro y osciloscopio, efecto de carga del instrumento, simbología normalizada | [10 · Laboratorio](10-laboratorio-simulacion-datasheets.md) |
| **Dibujo asistido por computadora** (1º) | Esquemático y PCB de la fuente (KiCad, Proteus, EasyEDA): capas, huellas, ancho de pista | U2 §7 |
| **Cálculo integral** (2º) | **Valor promedio** $\Rightarrow V_{DC}$ de un rectificador; **valor eficaz (RMS)**; $v_o = -\frac{1}{RC}\int v_i\,dt$ del integrador | U2 §2, U4 §7 |
| **Ciencia e ingeniería de materiales** (2º) | Estructura cristalina, red de Si, **bandas de energía**, por qué un semiconductor no es ni conductor ni aislante, efecto de la temperatura | U1 §1 |
| **Estadística y control de calidad** (2º) | $\beta$ varía 3:1 entre transistores del mismo modelo; resistencias con tolerancia ±5 %. Por eso se diseña por **peor caso**, no por valor nominal | U3a §5 |
| **Programación básica** (2º) | Scripts para barrer curvas, simulación, y más adelante leer el ADC del micro | [10](10-laboratorio-simulacion-datasheets.md) |
| **Álgebra lineal** (3º) | Sistemas de ecuaciones de mallas/nodos; los **parámetros $h$** del transistor son una matriz $2\times2$ | U3a §8 |
| **Electromagnetismo** (3º) | Campo eléctrico y potencial en la zona de deplexión (ley de Gauss); capacitancia de unión; **inducción mutua** = transformador | U1 §2, U2 §1 |
| **Métodos numéricos** (3º) | La ecuación del diodo es trascendente: se resuelve **iterando** o con Newton-Raphson; también la solución gráfica es un método numérico | U1 §6 |
| **Procesos de fabricación** (3º) | Cómo se fabrica físicamente un chip: crecimiento de cristal, difusión, fotolitografía, encapsulado | U1 §1.5 |
| **Ecuaciones diferenciales** (4º) | Carga/descarga RC del filtro ($\tau = RC$); integrador y derivador con AO **son** operadores diferenciales; condición de oscilación | U2 §3, U4 §7 |
| **Análisis de circuitos eléctricos** (4º) | **La herramienta diaria:** Kirchhoff, divisores, Thévenin/Norton, superposición, fasores, impedancia, RMS, potencia, Bode | Todo el curso |
| **Mecánica de materiales** (4º) | La **galga extensométrica** (strain gauge) cambia su resistencia con la deformación → puente de Wheatstone → amplificador de instrumentación | U4 §9 |
| **Fundamentos de termodinámica** (4º) | Conducción de calor: el modelo $T_J = T_A + P_D\,\theta_{JA}$ es la **ley de Ohm térmica**. Sirve para elegir disipador | U2 §8 |

**Materias del mismo 5º semestre (para que veas el puente, pero cada una en su chat):**

| Materia concurrente | Punto de contacto |
|---|---|
| **Electrónica digital** | El comparador y el Schmitt trigger convierten analógico → digital; los niveles TTL/CMOS; el CMOS es un par de MOSFET; el ADC del temario (4.5) |
| **Máquinas eléctricas** | El transformador reductor de la Unidad 2; rectificación trifásica; el MOSFET/BJT manejando un motor |
| **Análisis de fluidos** | Sensores de presión y caudal dan mV: hay que amplificarlos con un AO de instrumentación |
| **Mecanismos** | Sensores de posición (potenciómetro, encoder, LVDT) y su acondicionamiento |

**Hacia dónde va (6º–8º):** Electrónica de potencia aplicada, Instrumentación,
Control analógico, Microcontroladores, Sistemas embebidos, Robótica. **Todas**
dependen de que domines la Unidad 4.

---

## 4. Cómo estudiar esta guía (método concreto)

Para **cada** tema, en este orden:

1. **Entiende el dispositivo físicamente** antes de tocar una fórmula. Si no
   puedes explicar con palabras por qué el diodo conduce en directa, la fórmula
   no te va a salvar en el examen.
2. **Dibuja la curva característica.** Cada dispositivo es una curva. La memoria
   visual aquí vale más que la algebraica.
3. **Ubica el punto Q sobre la curva.** ¿Está en la zona útil? ¿Se recorta?
4. **Aplica el modelo más simple que funcione.** No uses la exponencial si el
   modelo de 0.7 V te da 2 % de error. Los ingenieros trabajan con el modelo más
   burdo que sea suficiente.
5. **Simula** (LTspice o Falstad). Compara con tu cálculo. Si difieren >10 %,
   uno de los dos está mal y tienes que saber cuál.
6. **Arma el circuito** en protoboard. La realidad tiene la última palabra.

**Regla de oro para el examen:** casi todos los problemas del curso se resuelven
con la misma receta de cuatro pasos —(a) identifica el dispositivo y su estado,
(b) haz DC y encuentra el punto Q, (c) calcula los parámetros de pequeña señal a
partir del punto Q, (d) haz AC. Si te aprendes esa receta, no necesitas memorizar
cada circuito.

---

## 5. Plan de 16 semanas

El programa oficial son 4 h de teoría + 2 h de práctica por semana. Este plan
supone **6 h de estudio propio por semana** (2 sesiones de 3 h o 4 de 1.5 h).

### Bloque 1 — Unidad 1 (semanas 1–3)

| Semana | Tema | Entregable propio |
|---|---|---|
| 1 | Prerrequisitos ([archivo 01](01-prerrequisitos.md)) + materiales semiconductores, dopado | Resolver 10 ejercicios de Thévenin/RMS/fasores hasta que salgan sin pensar |
| 2 | Unión PN, ecuación de Shockley, curva $I$–$V$, modelos del diodo, recta de carga | 15 problemas de circuitos con diodos; tabla comparativa de los 3 modelos |
| 3 | Tipos de diodos (Zener, LED, Schottky, fotodiodo, varicap, PIN, láser) + lectura de hojas de datos + pruebas con multímetro | Ficha resumen de 1 hoja con los 8 tipos de diodo; medir 3 diodos reales |

### Bloque 2 — Unidad 2 (semanas 4–6)

| Semana | Tema | Entregable propio |
|---|---|---|
| 4 | Transformador, rectificador de media onda y onda completa (puente y toma central), PIV | Formas de onda dibujadas a mano de los 3 rectificadores, con escalas |
| 5 | Filtro capacitivo, voltaje de rizo, factor de rizo, regulación con Zener | Diseño en papel de una fuente de 12 V / 500 mA con rizo < 5 % |
| 6 | Reguladores integrados (78xx, 79xx, LM317), protección térmica, **diseño y PCB de la fuente dual** | Esquemático + PCB de la fuente dual ±12 V y ±5 V |

> **La fuente dual es el proyecto formal de la Unidad 2 en el programa oficial**
> (subtema 2.5). Empieza el PCB en la semana 5, no en la 6.

### Bloque 3 — Unidad 3 (semanas 7–12) — **la unidad más pesada**

| Semana | Tema | Entregable propio |
|---|---|---|
| 7 | BJT: física, curvas, regiones de operación, $\alpha$, $\beta$, hojas de datos | Trazar curvas de salida de un 2N2222 por tabulación (práctica oficial) |
| 8 | Polarización BJT: fija, emisor, **divisor de voltaje**, realimentación de colector. Recta de carga DC, estabilidad ante $\beta$ | 12 problemas de polarización; comparar estabilidad de las 4 redes |
| 9 | BJT como interruptor (LED, relevador, motor). Saturación forzada. **Parcial 1 típico aquí** | Driver de relevador de 12 V diseñado y armado |
| 10 | Pequeña señal: $r_e$, modelo $h$, recta de carga AC. Amplificador EC | Amplificador EC de $A_v \approx -100$ calculado, simulado y armado |
| 11 | Seguidor emisor (CC), base común (BC). Comparativa de las 3 configuraciones | Tabla comparativa EC/CC/BC con $A_v$, $A_i$, $Z_i$, $Z_o$ |
| 12 | FET: JFET y MOSFET, polarización, $g_m$, configuraciones SC/DC/GC. MOSFET de potencia | Amplificador SC + driver MOSFET con PWM |

### Bloque 4 — Unidad 3c + Unidad 4 (semanas 13–16)

| Semana | Tema | Entregable propio |
|---|---|---|
| 13 | Multietapa, Darlington, par diferencial, CMRR, optoacopladores y optointerruptores | Amplificador de 2 etapas; medir CTR de un 4N25 |
| 14 | AO ideal, esquema interno, tierra virtual, parámetros reales (offset, $I_B$, CMRR, slew rate, GBW) | Medir offset y slew rate de un LM741 vs TL081 |
| 15 | Configuraciones: inversor, no inversor, comparador, sumador, restador, integrador, derivador | Armar las 7 configuraciones y verificar ganancias |
| 16 | Convertidores V→I, I→V, V→F, F→V. Filtros activos. **ADC con AO y resistencias** (práctica oficial). Repaso final | Proyecto integrador: acondicionador de sensor completo |

---

## 6. Sistema de evaluación típico y cómo atacarlo

El programa oficial sugiere evaluar con: prácticas de laboratorio con reporte,
examen teórico, trabajo en equipo, investigación documental y problemarios
resueltos. En la práctica, un desglose común es:

| Rubro | Peso típico | Cómo asegurarlo |
|---|---|---|
| Examen | 40–50 % | El problemario ([archivo 09](09-problemario.md)) resuelto **a mano y cronometrado** |
| Prácticas + reportes | 25–30 % | Simular **antes** de armar; el reporte con cálculo teórico vs simulado vs medido y su % de error |
| Proyecto (fuente, amplificador) | 15–20 % | Empezar 2 semanas antes; comprar componentes con anticipación |
| Tareas / problemario | 10 % | No acumular |

**Los 5 errores que más reprueban esta materia:**
1. Saltarse el análisis DC y querer calcular ganancia directamente. Sin punto Q
   no hay $r_e$ ni $g_m$, y sin eso no hay ganancia.
2. Confundir la notación: $V_{CE}$ (DC total), $v_{ce}$ (sólo la señal),
   $v_{CE}$ (instantáneo total). Ver [01 §1](01-prerrequisitos.md).
3. Usar el valor de $\beta$ del datasheet como si fuera exacto.
4. Olvidar que los capacitores de acoplamiento son **abiertos en DC** y
   **cortos en AC** (y que el circuito equivalente cambia por completo).
5. No verificar la región de operación al terminar: si te da $V_{CE} = -3$ V, el
   transistor está saturado y todo tu análisis de activa es inválido.

---

## 7. Herramientas que vas a necesitar

| Tipo | Recomendación | Costo |
|---|---|---|
| Simulador rápido en navegador | [Falstad Circuit Simulator](https://www.falstad.com/circuit/) | Gratis |
| Simulador serio (SPICE) | **LTspice** (Analog Devices) | Gratis |
| Simulador con instrumentos virtuales | Multisim / Proteus | Licencia escolar |
| Diseño de PCB | **KiCad** (gratis) o EasyEDA (en línea) | Gratis |
| Cálculo y gráficas | Python + NumPy/Matplotlib, o GeoGebra | Gratis |
| Multímetro | Cualquiera con prueba de diodo y hFE | \$300–800 MXN |
| Osciloscopio | El del laboratorio; en casa, un DSO138 o Hantek USB | Opcional |
| Componentes | Kit de resistencias 1/4 W, capacitores, 1N4007, 1N4148, 1N4733 (5.1 V), LEDs, 2N2222, 2N3904, 2N3906, TIP41, IRF540N, LM741, TL081/TL084, LM358, 7805/7812/7912, LM317 | ~\$500 MXN |

---

**Siguiente:** [01 · Prerrequisitos explicados desde cero →](01-prerrequisitos.md)
