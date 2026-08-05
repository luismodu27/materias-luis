# 10 · Laboratorio, simulación y hojas de datos

**Contenido**
1. [Las prácticas oficiales](#1-las-prácticas-oficiales-del-programa)
2. [Instrumentos: cómo medir sin equivocarte](#2-instrumentos-cómo-medir-sin-equivocarte)
3. [Protoboard y montaje](#3-protoboard-y-montaje)
4. [Simulación](#4-simulación)
5. [Cómo leer un datasheet](#5-cómo-leer-un-datasheet-de-verdad)
6. [Errores clásicos de laboratorio](#6-los-20-errores-clásicos-de-laboratorio)
7. [Cómo escribir el reporte](#7-cómo-escribir-el-reporte-de-práctica)
8. [Lista de compras](#8-lista-de-compras-para-todo-el-semestre)

---

## 1. Las prácticas oficiales del programa

El programa MTJ-1011 propone estas seis. Aquí está lo que realmente hay que hacer
en cada una y dónde está el contenido de esta guía.

### P1 · Comprobar el funcionamiento del diodo de manera simulada y práctica

**Objetivo:** obtener la curva característica $I$–$V$ y comparar con la teoría.

**Montaje A (punto por punto):** fuente variable + resistencia de 1 kΩ + diodo.
Barre la fuente de 0 a 5 V en pasos y tabula $V_D$ e $I_D$ (mide $V_R$ y divide).

| $V_{fuente}$ | $V_D$ medido | $V_R$ medido | $I_D = V_R/R$ |
|---|---|---|---|
| 0.5 V | | | |
| 1.0 V | | | |
| … | | | |

**Montaje B (curva completa en el osciloscopio, modo XY):** ver
[02 §12.3](02-u1-semiconductores-y-diodos.md).

**Qué reportar:** la curva medida vs la simulada vs la ecuación de Shockley;
$V_\gamma$ obtenido por extrapolación de la parte recta; $r_d$ calculada de la
pendiente en dos puntos, comparada con $26\ \text{mV}/I_D$.

**Guía:** [Unidad 1](02-u1-semiconductores-y-diodos.md) §4–§7 y §12.

### P2 · Obtener las curvas características del BJT por tabulación

**Objetivo:** trazar la familia $I_C$ vs $V_{CE}$ para varios $I_B$.

**Procedimiento:** ver [04 §14.3](04-u3-bjt.md). Fija $I_B$ (10, 20, 30, 40,
50 µA) con una fuente y $R_B$; barre $V_{CC}$ de 0 a 15 V midiendo $V_{CE}$ e
$I_C$.

**Qué reportar:** la familia de curvas; identificación de las regiones de corte,
saturación y activa; $\beta$ calculada en la zona plana para cada $I_B$
(¡verás que $\beta$ **no** es constante!); comparación con el datasheet; recta
de carga superpuesta.

### P3 · Diseñar y construir circuitos amplificadores con BJT

**Objetivo:** un amplificador EC funcionando y medido.

**Procedimiento:**
1. Diseña para $A_v = -100$ con $V_{CC}=12$ V (usa los criterios de
   [04 §5.3](04-u3-bjt.md)).
2. **Simula** primero. Verifica el punto Q y la ganancia.
3. Arma. **Mide primero el DC** ($V_B$, $V_E$, $V_C$) y compáralos con el
   cálculo **antes** de meter señal. Si el punto Q está mal, la señal no servirá
   de nada.
4. Inyecta 10 mV pico a 1 kHz y mide la salida con el osciloscopio.
5. **Sube la entrada hasta que se recorte** y anota dónde: eso te da la
   excursión máxima real, que comparas con
   $\min[V_{CEQ}, I_{CQ}R_C']$.
6. Barre la frecuencia para encontrar $f_L$ y $f_H$ (donde cae 3 dB) y traza el
   Bode.

**Qué reportar:** tabla de teórico / simulado / medido con % de error para
$I_{CQ}$, $V_{CEQ}$, $A_v$, $Z_i$, $Z_o$, $f_L$, $f_H$; capturas del
osciloscopio mostrando la inversión de fase de 180° y el recorte.

### P4 · Comprobar las configuraciones del AO

**Objetivo:** armar y verificar inversor, no inversor, seguidor, sumador,
restador, comparador, integrador y derivador.

**Procedimiento:** un solo TL084 o LM324 (4 AO por chip) te alcanza. Alimenta con
±12 V de tu fuente de la Unidad 2. Para cada configuración: calcula, simula,
arma, mide.

**Qué reportar:** para cada circuito, la ganancia teórica vs medida; las formas
de onda del integrador (cuadrada → triangular) y del derivador (triangular →
cuadrada); la histéresis medida del Schmitt trigger.

### P5 · Implementar una fuente de poder lineal de 5 y 12 Vcc en baquelita

**Es el proyecto de la Unidad 2.** Todo el procedimiento, cálculos, BOM, reglas
de PCB y protocolo de encendido están en
[03 §7](03-u2-fuentes-lineales.md).

**Qué reportar:** esquemático, diseño de PCB, cálculos de $C$ y del disipador,
mediciones de rizo con y sin carga, regulación de línea y de carga, eficiencia,
y fotos del proceso.

### P6 · Operar un convertidor A/D con AO y resistencias

**Objetivo:** armar un ADC tipo flash de 2 o 3 bits.

**Procedimiento:** ver [07 §12](07-u4-amplificadores-operacionales.md). Con un
**LM339** (4 comparadores) armas 2 bits; con dos chips, 3 bits. La escalera de
resistencias genera los umbrales y un codificador de prioridad (74LS148) o unas
compuertas convierten a binario.

**Qué reportar:** tabla de verdad medida (voltaje de entrada vs código de
salida), resolución en volts por LSB, error de cuantización, y comparación con
el ADC del microcontrolador.

---

## 2. Instrumentos: cómo medir sin equivocarte

### 2.1 Multímetro

| Función | Cuándo | Cuidado |
|---|---|---|
| **VDC** | Polarización, punto Q | En paralelo. Su $Z_{in}$ (10 MΩ) puede cargar circuitos de alta impedancia |
| **VAC** | Secundario del transformador, señales | Mide **RMS**. Los baratos sólo miden bien senoidales (no *true RMS*) |
| **A** | Corrientes | **En serie**: hay que abrir el circuito. ⚠️ Si dejas las puntas en "A" y mides voltaje, **cortocircuitas** y quemas el fusible |
| **Ω** | Resistencias, continuidad | **Sólo con el circuito desenergizado** y con al menos una terminal levantada |
| **Prueba de diodo** | Diodos, uniones de transistores | **La forma correcta**, no el óhmetro |
| **hFE** | Verificar un BJT | Sólo indicativo: mide a una corriente fija que no es la de tu circuito |
| **Capacitancia** | Verificar capacitores | Descárgalos primero |

> **Truco para medir corriente sin abrir el circuito:** mide el voltaje en una
> resistencia conocida y aplica la ley de Ohm. Es más rápido, más seguro y no
> introduce la resistencia del amperímetro.

### 2.2 Osciloscopio

**Los cinco controles que importan:**

| Control | Qué hace |
|---|---|
| **Volts/div** (vertical) | Escala de amplitud. Ajusta para que la onda ocupe 4–6 divisiones |
| **Time/div** (horizontal) | Escala de tiempo. Ajusta para ver 2–3 ciclos |
| **Acoplamiento (DC/AC/GND)** | **DC** = ves todo (señal + nivel DC). **AC** = bloquea el DC, sólo ves la variación |
| **Trigger** | Estabiliza la imagen. Si la onda "corre", ajusta el nivel de disparo |
| **Sonda ×1 / ×10** | ×10 atenúa 10 veces pero **carga menos el circuito** y da más ancho de banda |

> ### ⚠️ Los tres errores que arruinan una medición
>
> **1. Olvidar que el osciloscopio está en acoplamiento AC.** Si mides el punto Q
> (un valor DC) en acoplamiento AC, verás cero. Para el punto Q usa **DC**; para
> el rizo de una fuente usa **AC** (así puedes ampliar a 10 mV/div sin que se
> salga de pantalla).
>
> **2. Olvidar que la sonda está en ×10.** Todas tus lecturas estarán 10 veces
> mal. Los osciloscopios buenos lo detectan; los del laboratorio, a veces no.
> **Verifica siempre el ajuste del menú del canal contra el interruptor físico de
> la sonda.**
>
> **3. ⚡ LA MÁS PELIGROSA: el cocodrilo de tierra del osciloscopio está
> conectado a la tierra física del enchufe.** Si lo conectas a un nodo que no sea
> tierra, **cortocircuitas ese nodo contra tierra**. En un circuito alimentado por
> la red, eso puede volar componentes, disparar el interruptor termomagnético o
> darte una descarga.
>
> **Consecuencias prácticas:**
> - Todos los canales del osciloscopio comparten la misma tierra: **no puedes
>   medir dos señales flotantes independientes**.
> - Para medir un voltaje **diferencial** (por ejemplo, en $R_E$ o entre dos
>   puntos que no son tierra), usa **dos canales y la función MATH: CH1 − CH2**.
> - **Nunca** conectes el cocodrilo al lado de 127 V de tu fuente. Para trabajar
>   ahí se necesita un transformador de aislamiento o una sonda diferencial.

**Cómo medir un desfase (útil en la Unidad 3):** pon las dos señales en CH1 y
CH2, mide el desplazamiento horizontal $\Delta t$ entre cruces por cero y el
periodo $T$:
$$\phi = \frac{\Delta t}{T}\times360°$$

**Cómo medir la frecuencia de corte:** ajusta la amplitud de entrada, sube la
frecuencia hasta que la salida caiga a **0.707** de su valor en banda media. Esa
es $f_H$.

### 2.3 Generador de funciones

| Control | Nota |
|---|---|
| Forma de onda | Senoidal, cuadrada, triangular |
| Frecuencia | Verifica en el osciloscopio, no confíes en el display |
| Amplitud | ⚠️ **Muchos generadores muestran la amplitud suponiendo carga de 50 Ω.** Si tu circuito tiene alta impedancia, la amplitud real es **el doble** |
| **Offset DC** | Súmale un nivel DC a la señal. Útil para alimentación simple |
| Impedancia de salida | Típicamente **50 Ω**: puede cargar circuitos de baja $Z_{in}$ (como el base común) |

### 2.4 Fuente de alimentación de laboratorio

- **Usa siempre el límite de corriente.** Ajústalo antes de conectar: pon la
  salida en corto, fija el límite al valor esperado + 20 %, y luego conecta. Si
  hay un error de cableado, la fuente limita en vez de quemar tu circuito.
- Para **fuente dual**, usa dos canales en serie: el punto de unión es tu tierra.
  Muchas fuentes tienen modo *tracking* que los ajusta juntos.
- Verifica el voltaje **con el multímetro**, no con el display de la fuente.

---

## 3. Protoboard y montaje

### 3.1 Cómo está conectada por dentro

```
  ┌─ + ────────────────────────────────────── ─┐  ← bus de alimentación (horizontal)
  ├─ − ────────────────────────────────────── ─┤
  │                                            │
  │  a b c d e   ┌─canal central─┐   f g h i j │
  │  ● ● ● ● ●   │  (para DIP)   │   ● ● ● ● ● │  ← columnas de 5, conectadas
  │  ● ● ● ● ●   │               │   ● ● ● ● ● │     verticalmente entre sí
  │  ● ● ● ● ●   └───────────────┘   ● ● ● ● ● │
  │                                            │
  ├─ + ────────────────────────────────────── ─┤
  └─ − ────────────────────────────────────── ─┘
```

- Cada grupo de **5 orificios en columna** está conectado internamente.
- El **canal central** separa los dos lados: ahí van los circuitos integrados,
  a caballo.
- Los **buses horizontales** de arriba y abajo son para alimentación y tierra.
  ⚠️ **En muchas protoboards los buses están cortados a la mitad**: verifica con
  el óhmetro y puentea si hace falta.

### 3.2 Reglas de montaje que evitan horas de depuración

1. **Cablea la alimentación primero**, con colores: rojo = $V_{CC}$, negro = GND,
   azul o blanco = $-V_{EE}$.
2. **Capacitor de 100 nF entre $V_{CC}$ y GND, junto a cada CI.** Siempre.
3. **Cables cortos y pegados a la placa.** Las "antenas" captan ruido y hacen
   oscilar los amplificadores.
4. **Un solo punto de tierra** (tierra en estrella) para las etapas sensibles.
5. **Verifica con el óhmetro antes de energizar:** que no haya corto entre
   $V_{CC}$ y GND.
6. **Energiza y mide inmediatamente el DC** en cada nodo. Compara con lo
   calculado. Si algo está mal, apaga.
7. **Huele.** El olor a plástico caliente es tu primera alarma.
8. **Toca los componentes** (con cuidado) tras un minuto: nada debe quemar.

### 3.3 Limitaciones de la protoboard que hay que conocer

| Limitación | Consecuencia |
|---|---|
| Capacitancia parásita entre líneas (~2–5 pF) | Amplificadores de alta frecuencia oscilan o pierden ganancia |
| Inductancia y resistencia de contacto | No sirve para corrientes > 1 A ni para conmutación rápida |
| Contactos que se desgastan | Fallas intermitentes: si algo funciona a veces, cambia de fila |

**Por eso el proyecto de la fuente se pide en baquelita**, no en protoboard.

---

## 4. Simulación

### 4.1 Qué simulador usar para qué

| Herramienta | Fortaleza | Cuándo |
|---|---|---|
| **[Falstad](https://www.falstad.com/circuit/)** | Animación de la corriente **en vivo**, en el navegador | **Entender** cómo funciona un circuito. Excelente para diodos, rectificadores y AO |
| **LTspice** (gratis, Analog Devices) | SPICE real, precisión industrial, modelos de fabricantes | **Verificar** un diseño antes de armarlo |
| Multisim / Proteus | Instrumentos virtuales que se parecen a los del laboratorio | Cuando el profesor lo pide; reportes de práctica |
| **KiCad** | Esquemático + PCB profesional, gratis | El **proyecto de la fuente** |
| Python + NumPy | Barridos, gráficas, resolver cuadráticas de FET | Tareas y verificación de cálculos |

### 4.2 LTspice: lo mínimo para ser productivo

**Atajos esenciales:**

| Tecla | Acción |
|---|---|
| `R` | Colocar resistencia |
| `C` | Colocar capacitor |
| `F2` | Biblioteca de componentes (diodos, transistores, AO) |
| `G` | **Tierra** — ⚠️ sin tierra la simulación falla siempre |
| `F3` | Cable |
| `F4` | Etiqueta de nodo |
| `S` | Directiva SPICE (`.tran`, `.dc`, `.ac`) |
| `Espacio` | Ajustar la vista |

**Las cuatro simulaciones que necesitas:**

```spice
.op                              ← punto de operación (DC): TE DA EL PUNTO Q
.tran 0 20m 0 10u                ← transitorio: formas de onda en el tiempo
.ac dec 100 1 10Meg              ← barrido en frecuencia: DIAGRAMA DE BODE
.dc V1 0 5 0.01                  ← barrido DC: CURVA CARACTERÍSTICA
.step param Rb 10k 100k 10k      ← repetir variando un parámetro
```

**Fuentes:**
- DC: coloca `voltage`, y en `DC value` pon el valor.
- Senoidal: clic derecho → *Advanced* → `SINE(offset amplitud frecuencia)`.
  Ejemplo: `SINE(0 0.01 1k)` = 10 mV pico a 1 kHz.
- Para `.ac`: en *Small signal AC analysis*, pon `AC amplitude = 1`.

**Flujo recomendado para cualquier amplificador:**
1. `.op` → lee $I_C$, $V_{CE}$, $V_B$, $V_E$ y compáralos con tu cálculo a mano.
   **Si no coinciden, uno de los dos está mal: encuéntralo antes de seguir.**
2. `.tran` con una señal pequeña → mide la ganancia y verifica que no se recorte.
3. Sube la amplitud hasta que se recorte → confirma la excursión máxima.
4. `.ac` → obtén el Bode, $f_L$ y $f_H$.

> **Modelos de componentes que no vienen:** descarga el `.lib` o `.mod` del
> fabricante, ponlo junto a tu archivo `.asc` y agrega la directiva
> `.include archivo.lib`.

### 4.3 Regla de oro de la simulación

> **La simulación no sustituye al cálculo: lo verifica.**
>
> Haz el cálculo a mano **primero**. Luego simula. Si difieren más del 10 %,
> **encuentra por qué** — casi siempre es un error de captura del esquemático
> (un cable suelto, una resistencia en kΩ que quedó en Ω) o una suposición mala
> en tu cálculo. Ese proceso de reconciliación es donde realmente aprendes.
>
> Y la simulación tampoco sustituye al montaje real: no simula contactos malos,
> ruido de 60 Hz, tolerancias, ni el calor.

---

## 5. Cómo leer un datasheet de verdad

### 5.1 El orden en que hay que leerlo

1. **Primera página:** descripción, *features* y **el diagrama de pines**. El 80 %
   de las veces sólo necesitas esto.
2. **Absolute Maximum Ratings:** los límites que **destruyen** el componente.
   **No son valores de operación**: son el precipicio.
3. **Recommended Operating Conditions:** dónde el fabricante garantiza el
   comportamiento.
4. **Electrical Characteristics:** la tabla de parámetros. **Mira las condiciones
   de prueba de cada renglón** (a qué corriente, a qué temperatura).
5. **Curvas:** parámetro vs temperatura, vs corriente, vs voltaje. Aquí está la
   información real de cómo se degrada todo.
6. **Application Information:** circuitos recomendados por el propio fabricante.
   Es la mejor parte y casi nadie la lee.
7. **Package / Mechanical:** dimensiones y huella para el PCB.

### 5.2 Las cinco trampas

| Trampa | Ejemplo |
|---|---|
| **Confundir "Typ" con "Max"** | El $\beta$ típico del 2N2222 es 200, pero el **mínimo garantizado** es 35. **Diseña con el mínimo** |
| **Ignorar las condiciones de prueba** | $V_{CE(sat)}=0.3$ V se especifica a $I_C/I_B=10$. Con menos base, es mucho mayor |
| **Tomar los máximos como valores de trabajo** | El IRF540N dice 33 A, pero eso es con $T_C=25$ °C y disipador infinito. En la realidad, 10–15 A |
| **Olvidar el *derating*** | Todo se especifica a 25 °C. A 80 °C, $P_D$ puede caer a la mitad |
| **Suponer el pinout** | El 2N2222 y el BC547 tienen el pinout **invertido**. El 78xx y el 79xx también |

### 5.3 Traducción de términos frecuentes

| Inglés | Español |
|---|---|
| *Forward voltage* | Voltaje directo ($V_F$) |
| *Reverse recovery time* | Tiempo de recuperación inversa ($t_{rr}$) |
| *Peak inverse voltage* | Voltaje inverso pico (PIV) |
| *Surge current* | Corriente de irrupción / sobrecarga ($I_{FSM}$) |
| *Bias current* | Corriente de polarización ($I_B$) |
| *Offset voltage* | Voltaje de desnivel / desviación ($V_{OS}$) |
| *Slew rate* | Velocidad de respuesta / de cambio |
| *Gain-bandwidth product* | Producto ganancia-ancho de banda |
| *Dropout voltage* | Voltaje de caída mínimo |
| *Thermal resistance* | Resistencia térmica ($\theta$) |
| *Derating* | Reducción de especificación con la temperatura |
| *Rail-to-rail* | De riel a riel (salida llega a las alimentaciones) |
| *Quiescent current* | Corriente en reposo |

---

## 6. Los 20 errores clásicos de laboratorio

| # | Error | Síntoma | Solución |
|---|---|---|---|
| 1 | Pinout de transistor invertido | No funciona, se calienta | Consultar el datasheet **cada vez** |
| 2 | Electrolítico al revés | Explota | Verificar la banda antes de soldar |
| 3 | Falta el diodo volante | El transistor se quema al apagar el relevador | 1N4007 en antiparalelo |
| 4 | Falta capacitor de desacoplo | El AO oscila | 100 nF pegado a cada CI |
| 5 | Osciloscopio en acoplamiento AC | "No hay DC" | Cambiar a acoplamiento DC |
| 6 | Sonda en ×10 sin ajustar el menú | Todo mide 10× menos | Verificar sonda y menú |
| 7 | Cocodrilo del osciloscopio en un nodo que no es tierra | Chispas, componentes quemados | Usar CH1−CH2 (MATH) |
| 8 | Multímetro en "A" midiendo voltaje | Fusible quemado | Regresar las puntas a "V" |
| 9 | Medir resistencia con el circuito energizado | Lecturas absurdas | Desenergizar y levantar una pata |
| 10 | Tierras separadas entre generador y fuente | Ruido, comportamiento errático | Unir todas las tierras |
| 11 | Punto Q en saturación | Salida recortada por un lado | Recalcular la polarización |
| 12 | Amplitud de entrada demasiado grande | Salida distorsionada | Bajar a mV; verificar $v_{be}<10$ mV |
| 13 | Capacitor de acoplamiento muy chico | Se atenúan las frecuencias bajas | Recalcular con $f_{min}$ |
| 14 | Falta disipador | Se apaga sola (protección térmica) | Calcular $T_J$ |
| 15 | MOSFET no *logic level* con 5 V | Se calienta muchísimo | Usar IRLZ44N u otro logic level |
| 16 | Compuerta de MOSFET flotando | El motor arranca solo | Pull-down de 10 kΩ |
| 17 | Entrada de AO no usada, flotando | Todo el chip se comporta raro | Conectarla como seguidor a tierra |
| 18 | Generador cargando el circuito | Menos amplitud de la esperada | Considerar los 50 Ω de salida |
| 19 | Resistencia de potencia insuficiente | Huele y se decolora | Calcular $P=I^2R$ |
| 20 | Protoboard con contacto malo | Falla intermitente | Cambiar de fila; en dudas, soldar |

---

## 7. Cómo escribir el reporte de práctica

El programa oficial pide *"prácticas de laboratorio y su reporte de resultados con
conclusiones valorativas y conclusivas"*. Ésta es la estructura que casi siempre
se califica bien:

### Estructura

1. **Portada** — nombre, materia, práctica, fecha, profesor.
2. **Objetivo** — una o dos frases, en infinitivo.
3. **Marco teórico** — **breve** (media página). Las fórmulas que usarás y su
   justificación. **No copies el libro.**
4. **Material y equipo** — lista con valores y modelos exactos.
5. **Desarrollo / procedimiento** — qué hiciste, con el diagrama del circuito.
6. **Cálculos teóricos** — desarrollados paso a paso, no sólo el resultado.
7. **Simulación** — capturas con los valores medidos en el simulador.
8. **Resultados experimentales** — **tablas** y capturas del osciloscopio.
9. **Análisis de resultados** — ← **la sección que decide tu calificación**
10. **Conclusiones** — qué aprendiste, qué falló, qué harías distinto.
11. **Referencias** — libro, datasheets con su URL.

### La tabla que hay que incluir SIEMPRE

| Parámetro | Teórico | Simulado | Medido | % error |
|---|---|---|---|---|
| $I_{CQ}$ | 1.232 mA | 1.240 mA | 1.19 mA | 3.4 % |
| $V_{CEQ}$ | 12.08 V | 12.02 V | 12.3 V | 1.8 % |
| $A_v$ | −132.3 | −128.5 | −119 | 10.1 % |

$$\%\ \text{error} = \left|\frac{\text{medido}-\text{teórico}}{\text{teórico}}\right|\times100$$

### Cómo escribir el análisis (esto es lo que separa un 8 de un 10)

**No escribas:** *"Los resultados fueron satisfactorios y se cumplió el objetivo."*

**Escribe:** *"La ganancia medida (−119) fue 10 % menor que la teórica (−132.3).
La causa principal es que el cálculo usó $\beta=120$ (valor típico del datasheet)
mientras que el transistor real, medido con la función hFE, tiene $\beta=98$; eso
reduce $Z_i$ y aumenta el efecto de carga del generador, cuya impedancia de
salida de 50 Ω no se consideró. Adicionalmente, la resistencia $R_C$ medida es de
3.54 kΩ (nominal 3.6 kΩ, tolerancia ±5 %). Corrigiendo el cálculo con los valores
reales medidos, la ganancia teórica baja a −124, con lo que el error residual es
de 4 %, atribuible a la tolerancia de las demás resistencias y a la resistencia
de salida $r_o$ del transistor, despreciada en el modelo."*

**La receta:** (1) cuantifica la discrepancia, (2) **atribúyela a una causa
física concreta**, (3) demuestra la atribución recalculando, (4) reconoce lo que
queda sin explicar.

---

## 8. Lista de compras para todo el semestre

### Semiconductores

| Cant. | Componente | Para qué |
|---|---|---|
| 20 | **1N4007** | Rectificador, diodo volante |
| 20 | **1N4148** | Señal, conmutación |
| 5 | **1N4733A** (5.1 V, 1 W) | Zener |
| 5 | 1N4742A (12 V, 1 W) | Zener |
| 1 | Puente **W04M** o **KBU4J** | Fuente |
| 20 | LED 3 mm y 5 mm (rojo, verde, amarillo) | Indicadores |
| 20 | **2N2222A** o 2N3904 | BJT NPN de propósito general |
| 10 | **2N3906** | BJT PNP |
| 5 | **TIP41C** / TIP42C | BJT de potencia |
| 3 | **TIP120** | Darlington |
| 5 | **2N5457** o MPF102 | JFET |
| 5 | **2N7000** | MOSFET-E pequeño |
| 3 | **IRLZ44N** | MOSFET de potencia **logic level** |
| 5 | **LM741** | AO del temario |
| 5 | **TL081** / 2 **TL084** | AO rápido, entrada JFET |
| 3 | **LM358** | AO de alimentación simple |
| 2 | **LM339** | Comparador cuádruple (ADC flash) |
| 3 | **NE555** | Temporizador |
| 5 | **4N35** o PC817 | Optoacoplador |
| 2 | **CNY70** o TCRT5000 | Optointerruptor reflectivo |
| 1 | H21A1 | Optointerruptor de ranura |
| 2 c/u | **7805, 7812, 7912, LM317** | Reguladores |

### Pasivos y varios

| Cant. | Componente |
|---|---|
| 1 | Kit de resistencias 1/4 W, serie E12, 10 Ω a 1 MΩ |
| 10 | Resistencias de 1 W: 100 Ω, 220 Ω, 470 Ω, 1 kΩ |
| 5 | Resistencias de potencia 5 W: 10 Ω, 22 Ω, 47 Ω (cargas de prueba) |
| 1 | Kit de capacitores cerámicos: 100 pF a 100 nF |
| 10 | Electrolíticos: 1, 10, 47, 100, 470 µF / 25 V |
| 4 | Electrolíticos 2200 µF / 35 V (filtro de la fuente) |
| 20 | Cerámicos de 100 nF (desacoplo — **compra muchos**) |
| 5 | Potenciómetros: 1 kΩ, 10 kΩ, 100 kΩ |
| 3 | Trimpots multivuelta de 10 kΩ |
| 1 | Transformador **12-0-12 V, 2 A** con toma central |
| 4 | Disipadores TO-220 + pasta térmica + micas |
| 1 | Protoboard grande + kit de cables |
| 2 | Baquelita perforada / placa fenólica virgen |
| 1 | Portafusible + fusibles de 0.5 A y 1 A |
| 1 | Cable de alimentación con clavija + interruptor |
| 1 | Cautín 30–40 W + soldadura + malla desoldadora |
| 1 | Multímetro con prueba de diodo y hFE |

**Costo aproximado total: \$800–1200 MXN**, y te sirve también para Electrónica
Digital, Electrónica de Potencia, Microcontroladores e Instrumentación.

**Dónde comprar (México):** Steren, AG Electrónica, Electrónica Vagos, Sandoval
Electrónica, Cinvestav (electrónica de barrio en cada ciudad), o en línea:
MercadoLibre, UNIT Electronics, HeTPro, Naylamp.

---

## Recursos en línea

| Recurso | Para qué |
|---|---|
| [alldatasheet.com](https://www.alldatasheet.com) | Hojas de datos de casi todo |
| [octopart.com](https://octopart.com) | Buscar componentes y equivalencias |
| [falstad.com/circuit](https://www.falstad.com/circuit/) | Simulador visual en el navegador |
| [LTspice (Analog Devices)](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Simulador SPICE gratuito |
| [KiCad](https://www.kicad.org/) | Esquemático y PCB, gratis |
| [Electronics Tutorials](https://www.electronics-tutorials.ws/) | Explicaciones claras tema por tema |
| [TI Analog Engineer's Pocket Reference](https://www.ti.com/analog-circuit-design) | Formulario profesional gratuito |

---

**Anterior:** [← 09 · Problemario](09-problemario.md) ·
**Volver al índice:** [README](README.md)
