# Módulo 13 — Prácticas de laboratorio

> 12 prácticas ordenadas en dificultad creciente, con lista de material, diagramas,
> procedimiento y qué reportar. Cada una cubre uno o dos módulos de la guía.

---

## Antes de empezar: kit de supervivencia

### Material base (para todas las prácticas)

| Cantidad | Componente |
|---|---|
| 1 | Protoboard de 830 puntos (mínimo) |
| 1 | Fuente regulada de 5 V (o un regulador 7805 + adaptador de 9 V) |
| 1 | Multímetro |
| 20 | Cables Dupont macho-macho + alambre calibre 22 AWG rígido |
| 10 | LEDs (5 rojos, 3 verdes, 2 amarillos) |
| 10 | Resistencias de 330 Ω (¼ W) |
| 10 | Resistencias de 10 kΩ |
| 5 | Resistencias de 1 kΩ |
| 4 | Push-buttons (4 patas) |
| 1 | Dip-switch de 8 posiciones |
| 10 | Capacitores cerámicos de 100 nF (**desacoplo — no los omitas**) |
| 3 | Capacitores electrolíticos de 10 µF |

### Chips (compra estos desde el principio)

```
   Compuertas:     7400 (NAND), 7402 (NOR), 7404 (NOT), 7408 (AND),
                   7432 (OR), 7486 (XOR), 74LS14 (Schmitt)
   MSI:            74138 (decod), 74151 (MUX), 7485 (comparador),
                   7483 (sumador), 7447 (7 seg ánodo común)
   Secuencial:     7474 (FF-D), 7476 (FF-JK), 7495 (registro),
                   7490 (década), 74163 (contador síncrono), 74193 (up/down)
   Otros:          NE555 (temporizador)
   Displays:       2× 7 segmentos ÁNODO COMÚN, 1× cátodo común
```

### Las 6 reglas que evitan el 90 % de los problemas

```
1. VERIFICA la alimentación de CADA chip con el multímetro antes de nada.
2. Un capacitor de 100 nF entre VCC y GND JUNTO A CADA CHIP.
3. NINGUNA entrada flotando. Todas van a VCC (con 1kΩ) o a GND.
4. Todas las tierras UNIDAS.
5. Arma por bloques y prueba cada bloque antes de conectar el siguiente.
6. Nunca insertes ni saques chips con la fuente encendida.
```

### Cómo identificar el pin 1

```
        ┌───∪───┐         La muesca semicircular (o el punto grabado)
   1 ───┤       ├─── 14   marca el extremo del pin 1.
   2 ───┤       ├─── 13   
   3 ───┤ 74LS  ├─── 12   Los pines se numeran EN SENTIDO ANTIHORARIO
   4 ───┤  00   ├─── 11   vistos desde arriba.
   5 ───┤       ├─── 10
   6 ───┤       ├───  9   En casi todos los 74xx de 14 pines:
   7 ───┤       ├───  8      pin 7  = GND
        └───────┘             pin 14 = VCC
```

---

## Práctica 1 — Comprobación de compuertas lógicas
**Cubre:** módulo 02 · **Duración:** 2 h

### Objetivo
Verificar experimentalmente las tablas de verdad de las 7 compuertas básicas y
comprobar la universalidad de la NAND.

### Material
`7400`, `7404`, `7408`, `7432`, `7486`, 2 push-buttons, 2 resistencias de 10 kΩ,
1 LED, 1 resistencia de 330 Ω.

### Circuito de entrada (repítelo para A y B)

```
              5V
               │
             [10 kΩ]      ← pull-up
               │
               ├────────────→ a la entrada del chip
               │
             [botón]
               │
              GND
              
   Botón SIN presionar → entrada = 1  (el pull-up la sube)
   Botón presionado    → entrada = 0  (se conecta a GND)
   
   ⚠️ Nota que la lógica está INVERTIDA respecto a lo intuitivo.
      Es la configuración estándar y evita entradas flotantes.
```

### Circuito de salida

```
   salida del chip ──[330 Ω]──|>|── GND
                              LED
                              
   (Si usas TTL y el LED brilla poco, conéctalo así:
    VCC ──[330Ω]──|>|── salida     y el LED enciende con 0)
```

### Procedimiento
1. Alimenta el `7408` (pin 14 a 5 V, pin 7 a GND). Pon el capacitor de 100 nF.
2. Conecta A y B a los pines 1 y 2; el LED al pin 3.
3. Recorre las 4 combinaciones y llena la tabla.
4. Repite con `7432`, `7486` y `7400`.
5. Con el `7404`, comprueba el NOT.
6. **Universalidad:** construye AND, OR y NOT usando **solo** el `7400`.

### Qué reportar
- Las 7 tablas de verdad medidas
- El diagrama de las 3 compuertas construidas con NAND
- **Medición de niveles:** con el multímetro, mide el voltaje exacto de la salida en
  estado alto y en estado bajo. ¿Coincide con V_OH ≥ 2.7 V y V_OL ≤ 0.5 V?
- Responde: ¿qué pasa si desconectas una entrada? Mide su voltaje y explícalo con el
  módulo 06.

---

## Práctica 2 — Verificación de teoremas de De Morgan
**Cubre:** módulo 02 · **Duración:** 2 h

### Objetivo
Comprobar experimentalmente que `(A·B)' = A' + B'` y `(A+B)' = A'·B'`.

### Procedimiento
1. Arma el circuito de la izquierda de cada identidad y registra su tabla.
2. Arma el circuito de la derecha y registra su tabla.
3. Compara renglón por renglón.
4. Arma la función `F = ((A + B')·C)'` de dos formas: (a) tal cual, (b) simplificada
   como `A'B + C'` (ver módulo 02, sección 4). Verifica que dan lo mismo.

### Qué reportar
- Las tablas de ambas implementaciones lado a lado
- **Conteo de chips** de cada versión: ¿cuánto ahorraste al simplificar?
- Una foto del protoboard con ambas versiones

---

## Práctica 3 — Simplificación con Karnaugh
**Cubre:** módulos 02, 03 · **Duración:** 3 h

### Objetivo
Diseñar un circuito desde una especificación verbal, simplificarlo y comprobar que la
versión simplificada es funcionalmente idéntica.

### Problema a resolver
*Un sistema de riego activa la bomba (`P=1`) si se cumplen las tres condiciones:*

- el sensor de humedad indica suelo seco (`H=0`), **y**
- el tanque tiene agua (`T=1`), **y**
- es horario permitido (`R=1`) **o** el modo manual está activo (`M=1`)

*Además, la bomba nunca debe activarse si el tanque está vacío, sin importar nada más.*

### Procedimiento
1. Construye la tabla de verdad de 4 variables (16 renglones).
2. Obtén la SOP canónica.
3. Simplifica con Karnaugh.
4. Implementa la versión **canónica** y mide cuántos chips usa.
5. Implementa la versión **simplificada** y compara.
6. Verifica que ambas tienen la misma tabla de verdad medida.

### Qué reportar
- Tabla de verdad, mapa de Karnaugh con los grupos marcados
- Ecuación canónica y ecuación simplificada
- Comparación: chips, compuertas, literales
- **Extra:** convierte la versión simplificada a puras NAND e impleméntala.

---

## Práctica 4 — Sumador completo de 4 bits
**Cubre:** módulo 05 · **Duración:** 3 h

### Objetivo
Construir un sumador de 4 bits, primero con compuertas y luego con el `7483`.

### Parte A — Sumador completo con compuertas
```
Material: 7486 (2 XOR), 7408 (2 AND), 7432 (1 OR)

   S    = A ⊕ B ⊕ Cin
   Cout = A·B + (A⊕B)·Cin
```

1. Arma **un** sumador completo.
2. Verifica sus 8 renglones.

### Parte B — Sumador de 4 bits con 7483
1. Conecta A0–A3 y B0–B3 a dip-switches.
2. Conecta C0 a GND.
3. Conecta S0–S3 y C4 a LEDs.
4. Verifica al menos 10 sumas, incluyendo casos con acarreo.

### Parte C — Sumador/restador
```
Agrega 4 compuertas XOR (7486) entre B y el 7483, con la señal M
conectada al otro terminal de cada XOR y también a C0.

   M = 0 → suma
   M = 1 → resta (complemento a 2)
```

1. Verifica: `9+5`, `9−5`, `5−9`, `7+7`.
2. Para cada caso anota S, C4 y determina si hubo overflow con
   `V = C4 ⊕ C3`.

### Qué reportar
- Diagramas de las tres partes
- Tabla con al menos 12 operaciones: A, B, M, resultado esperado, resultado medido,
  C4, overflow
- Explicación de por qué `5−9` da un resultado que hay que interpretar en complemento
  a 2

---

## Práctica 5 — Multiplexores y decodificadores
**Cubre:** módulo 04 · **Duración:** 3 h

### Parte A — Implementar una función con MUX
1. Elige `F(A,B,C) = Σm(0, 2, 3, 5, 7)`.
2. Impleméntala con un `74151` (método directo: conecta cada entrada de datos a VCC o
   GND según la tabla).
3. Verifica los 8 casos.

### Parte B — Función de 4 variables con MUX 8:1
1. Implementa `F(A,B,C,D) = Σm(0,1,5,6,8,9,13,14)` con el método de reducción
   (módulo 04, sección 4.2).
2. Necesitarás un inversor para D'.
3. Verifica los 16 casos.

### Parte C — Decodificador
1. Con un `74138`, implementa dos funciones simultáneas usando NAND para sumar las
   salidas.
2. Comprueba el efecto de las entradas de habilitación: pon `G1=0` y verifica que
   **todas** las salidas quedan en 1.

### Qué reportar
- Tabla de conexiones de datos del MUX en cada parte
- Tabla de emparejamiento del método de reducción
- Comparación: ¿cuántos chips ahorraste contra implementar con compuertas?

---

## Práctica 6 — Display de 7 segmentos
**Cubre:** módulo 04 · **Duración:** 3 h

### Parte A — Manejo directo
1. Identifica si tu display es ánodo o cátodo común (con el multímetro en modo diodo).
2. Conecta cada segmento con su resistencia de 330 Ω y enciende manualmente los
   dígitos 0 a 9 con cables.

### Parte B — Con decodificador 7447
```
   Dip-switch (4 bits) ──→ 7447 ──[330Ω × 7]──→ display ÁNODO COMÚN
```

1. Recorre las 16 combinaciones. Anota qué muestra en 10–15.
2. Prueba el pin `LT'` (lamp test): ponlo en 0 y verifica que enciendan todos los
   segmentos.
3. Prueba `BI'`: ponlo en 0 y verifica que se apague todo.

### Parte C — Diseño de un segmento con compuertas
1. Toma la tabla del módulo 04, sección 7.
2. Obtén con Karnaugh la ecuación del segmento `g` usando los don't cares.
3. Impleméntala con compuertas y compárala con la salida `g` del 7447.

### Qué reportar
- Tipo de display identificado y cómo lo determinaste
- Tabla de lo que muestra el 7447 en 10–15
- Mapa de Karnaugh y ecuación del segmento `g`
- Cálculo de la resistencia limitadora y medición de la corriente real por segmento

---

## Práctica 7 — Generador de reloj con 555 y antirrebote
**Cubre:** módulos 00, 06, 07 · **Duración:** 3 h

### Parte A — El 555 en astable

```
              5V
               │
              [R1]
               │
   pin 7 ──────┤
              [R2]
               │
   pin 6 ──────┼────── pin 2
               │
              ═╪═ C
               │
              GND

   ┌─────────┐
   │ 1  ∪  8 │  1=GND    8=VCC
   │ 2     7 │  2=TRIG   7=DISCH
   │ 3     6 │  3=OUT    6=THRESH
   │ 4     5 │  4=RESET  5=CTRL
   └─────────┘
   
   Conecta el pin 4 (RESET) a VCC
   Conecta el pin 5 (CTRL) a GND a través de un capacitor de 10 nF

   FÓRMULAS:
      t_alto = 0.693 × (R1 + R2) × C
      t_bajo = 0.693 × R2 × C
      T = t_alto + t_bajo = 0.693 × (R1 + 2·R2) × C
      f = 1.44 / ((R1 + 2·R2) × C)
      Ciclo de trabajo D = (R1 + R2)/(R1 + 2·R2)
```

1. Diseña un reloj de **1 Hz** (para ver los LEDs) y otro de **1 kHz**.
   ```
   Para 1 Hz con C = 10 µF:
      R1 + 2R2 = 1.44/(1 × 10×10⁻⁶) = 144 000 Ω
      Eligiendo R1 = 10 kΩ:  R2 = (144000 − 10000)/2 = 67 kΩ  →  usa 68 kΩ
   ```
2. Mide la frecuencia real con el osciloscopio y compárala con la calculada.
3. Mide el ciclo de trabajo.

### Parte B — Antirrebote
1. Conecta un botón **sin** antirrebote a la entrada de reloj de un contador
   (`7490` o `74163`) y presiona 10 veces. **Anota qué cuenta.**
2. Agrega el filtro RC (10 kΩ + 1 µF) + `74LS14` y repite.
3. Si tienes osciloscopio, captura la señal con y sin antirrebote.

### Qué reportar
- Cálculo de R1, R2, C y frecuencia medida vs. calculada (con % de error)
- Cuenta obtenida con y sin antirrebote tras 10 pulsaciones
- Captura o dibujo de la señal rebotando
- Explicación con la constante de tiempo RC

---

## Práctica 8 — Flip-flops
**Cubre:** módulo 07 · **Duración:** 3 h

### Parte A — Latch SR con NAND
1. Arma el latch S'R' con dos compuertas del `7400`.
2. Verifica los 4 casos. **Documenta qué pasa con S'=R'=0** y luego al liberar ambos.

### Parte B — Flip-flop D (7474)
1. Conecta el reloj del 555 (1 Hz) al CLK.
2. Conecta D a un dip-switch, y Q y Q' a LEDs.
3. **Conecta PRE' y CLR' a VCC con resistencias de 1 kΩ.**
4. Verifica que Q solo cambia en el flanco de subida.
5. Prueba PRE' y CLR': ponlos en 0 y verifica que actúan **inmediatamente**, sin
   esperar al reloj.

### Parte C — Divisor de frecuencia
1. Conecta `Q'` a `D` en el mismo flip-flop.
2. Observa que Q cambia a la mitad de la frecuencia del reloj.
3. Encadena el segundo flip-flop del 7474 para dividir entre 4.
4. Mide ambas frecuencias con el osciloscopio.

### Parte D — Flip-flop JK (7476)
1. Verifica los 4 modos: retención, set, reset, toggle.
2. Con J=K=1, comprueba que también divide la frecuencia entre 2.

### Qué reportar
- Tablas de verdad medidas de latch SR, FF-D y FF-JK
- Diagrama de tiempos dibujado a partir de lo observado
- Medición de frecuencias en la cadena de división
- Explicación de qué pasó con S'=R'=0 y por qué se llama estado prohibido

---

## Práctica 9 — Contadores
**Cubre:** módulo 08 · **Duración:** 4 h

### Parte A — Contador asíncrono
1. Con dos `7476` (4 flip-flops JK), arma un contador asíncrono de 4 bits.
2. Con reloj de 1 Hz, verifica la secuencia 0–15 en LEDs.
3. **Con el osciloscopio**, captura Q0 y Q3 y mide el retardo entre el flanco de reloj
   y el cambio de Q3. Compáralo con `4 × tPD`.

### Parte B — Contador de década con 7490
1. Conecta el `7490` como contador de década (une QA al pin CKB).
2. Conecta la salida al `7447` y al display.
3. Verifica que cuenta de 0 a 9 y reinicia.

### Parte C — Contador módulo N
1. Con un `74163`, diseña un contador de **módulo 6** (0 a 5) usando la carga síncrona.
2. Diseña el mismo con **reset asíncrono** y, si tienes osciloscopio, captura el
   estado fugaz.

### Parte D — Contador de 0 a 99
1. Dos contadores de década en cascada.
2. Dos `7447` y dos displays.
3. Verifica el arrastre de decenas.

### Qué reportar
- Diagramas de las 4 partes
- Medición del retardo de propagación acumulado (parte A)
- Comparación entre reset síncrono y asíncrono, con evidencia del estado fugaz si la
  capturaste
- Cálculo de la frecuencia máxima de operación del contador asíncrono

---

## Práctica 10 — Registro de desplazamiento
**Cubre:** módulo 08 · **Duración:** 3 h

### Parte A — Registro con 7495
1. Modo serie: introduce el patrón `1011` bit por bit y observa cómo avanza.
2. Modo paralelo: carga los 4 bits de golpe.

### Parte B — Contador en anillo
1. Realimenta Q3 → entrada serie.
2. Precarga `1000` con la carga paralela.
3. Verifica la secuencia `1000 → 0100 → 0010 → 0001 → 1000`.
4. **Prueba qué pasa si arrancas en 0000.** Documenta el resultado.

### Parte C — Contador Johnson
1. Realimenta `Q3'` → entrada serie.
2. Verifica los 8 estados.
3. Diseña e implementa la decodificación de dos de los estados con compuertas AND de
   2 entradas.

### Parte D — Motor paso a paso (si tienes uno)
1. Usa las 4 salidas del contador en anillo para manejar 4 transistores (2N2222) con
   sus diodos de retorno (1N4007).
2. Conecta las bobinas del motor.
3. Varía la frecuencia del reloj y observa cómo cambia la velocidad.

### Qué reportar
- Secuencias medidas de anillo y Johnson
- Qué pasó al arrancar el anillo en 0000, y por qué
- Ecuaciones de decodificación del contador Johnson
- Si hiciste la parte D: cálculo de la resistencia de base y explicación del diodo de
  retorno

---

## Práctica 11 — Máquina de estados
**Cubre:** módulo 09 · **Duración:** 4 h

### Objetivo
Diseñar e implementar una FSM completa, desde el diagrama hasta el circuito.

### Problema — Detector de secuencia
*Implementa un detector de la secuencia `101` con solapamiento, tipo Moore.*

### Procedimiento
1. Dibuja el diagrama de estados (3 o 4 estados).
2. Tabla de estados y asignación binaria (2 flip-flops).
3. Tabla de transición y de excitación (usa FF-D del `7474`).
4. Simplifica D1, D0 y Z con Karnaugh.
5. Implementa con `7474` + compuertas.
6. La entrada `X` viene de un dip-switch; el reloj del 555 a 1 Hz; `Z` a un LED.
7. Prueba la secuencia `1 0 1 0 1 1 0 1` y verifica las detecciones.
8. **Fuerza un estado no usado** con PRE'/CLR' y comprueba si el circuito se recupera.

### Alternativa (si el profesor lo prefiere)
*Controlador de semáforo* de dos vías con temporización, usando un contador para los
tiempos (módulo 09, sección 7).

### Qué reportar
- Diagrama de estados, tabla de estados, tabla de transición
- Mapas de Karnaugh y ecuaciones finales
- Diagrama del circuito
- Traza de al menos 10 ciclos: entrada, estado, salida
- Resultado de la prueba de estados no usados

---

## Práctica 12 — Proyecto integrador
**Cubre:** todo · **Duración:** 3–4 semanas

### Elige uno (o el que asigne tu profesor)

#### Opción A — Reloj digital de 6 dígitos
```
Bloques:
  555 o cristal → divisor a 1 Hz → contador de segundos (mod 60)
  → contador de minutos (mod 60) → contador de horas (mod 24)
  → 6× 7447 → 6× display
  + botones de ajuste de hora y minutos
  
Módulos aplicados: 04, 06, 07, 08, 13
```

#### Opción B — Frecuencímetro digital
```
Bloques:
  base de tiempo de 1 s (555 + divisores)
  → compuerta de habilitación → contador de 4 dígitos
  → latch → display
  
Módulos aplicados: 04, 05, 07, 08, 09
```

#### Opción C — Termómetro digital
```
Bloques:
  LM35 → filtro → amplificador → ADC0804
  → conversión binario a BCD → 7447 → displays
  
Módulos aplicados: 04, 10, 12
```

#### Opción D — Control secuencial neumático/electromecánico
```
Bloques:
  FSM (con flip-flops o con un CPLD/FPGA)
  → drivers de potencia → electroválvulas o motores
  ← fines de carrera con antirrebote y sincronizador
  
Módulos aplicados: 06, 07, 09, 13
```

#### Opción E — Implementación en FPGA
```
Cualquiera de las anteriores, descrita en VHDL sobre una tarjeta
Basys 3 o DE10-Lite.

Módulos aplicados: 09, 11, 12
```

### Requisitos del reporte del proyecto

```
1. PORTADA e índice
2. OBJETIVO y planteamiento del problema
3. MARCO TEÓRICO — los conceptos de la materia que aplicas
4. DIAGRAMA DE BLOQUES general
5. DISEÑO DETALLADO de cada bloque:
     - tablas de verdad / diagramas de estado
     - mapas de Karnaugh
     - ecuaciones
     - cálculos de componentes (resistencias, capacitores, frecuencias)
6. DIAGRAMA ESQUEMÁTICO completo (usa KiCad, Proteus, EasyEDA o Fritzing)
7. SIMULACIÓN (capturas de Logisim/Proteus/GHDL)
8. LISTA DE MATERIALES con costos
9. FOTOS del circuito armado y funcionando
10. PRUEBAS realizadas y RESULTADOS medidos
11. PROBLEMAS ENCONTRADOS y cómo los resolviste  ← lo que más valoran los profesores
12. CONCLUSIONES
13. BIBLIOGRAFÍA (incluye las hojas de datos de todos los chips)
```

### Consejos que marcan la diferencia

```
✔ Empieza 3 semanas antes. Los proyectos siempre tardan el doble.
✔ Arma y prueba BLOQUE POR BLOQUE. Nunca armes todo y luego pruebes.
✔ Simula primero (Logisim / Proteus). Encontrar un error en simulación
  cuesta minutos; en el protoboard, horas.
✔ Documenta MIENTRAS trabajas, no al final. Toma fotos de cada etapa.
✔ Compra chips de repuesto. Vas a quemar alguno.
✔ Usa alambre rígido calibre 22 de colores: rojo=VCC, negro=GND,
  otros colores para señales. Un protoboard ordenado se depura 5 veces
  más rápido.
✔ Etiqueta con cinta los grupos de cables.
✔ La sección de "problemas encontrados" es la que más te sube la
  calificación: demuestra que entendiste, no solo que copiaste.
```

---

## Plantilla de reporte de práctica

```markdown
# Práctica N — [Título]

## 1. Objetivo
[Qué se busca comprobar o construir]

## 2. Marco teórico
[Los conceptos necesarios, con las fórmulas relevantes. Media cuartilla.]

## 3. Material y equipo
| Cantidad | Descripción |
|---|---|

## 4. Desarrollo
### 4.1 Diseño
[Tablas de verdad, Karnaugh, ecuaciones]
### 4.2 Diagrama
[Esquemático]
### 4.3 Procedimiento
[Pasos realizados]

## 5. Resultados
[Tablas de mediciones, capturas, fotos]

## 6. Análisis de resultados
[¿Coincidió con lo esperado? Si no, ¿por qué? Calcula % de error.]

## 7. Problemas encontrados
[Qué falló y cómo lo resolviste]

## 8. Conclusiones
[Qué aprendiste, relación con la teoría]

## 9. Bibliografía
[Libros y hojas de datos consultadas]
```

---

## Solución de problemas: el diagnóstico en orden

> Cuando "no funciona", sigue **exactamente** este orden. No brinques pasos.

```
1. ¿HAY 5 V?
   Mide entre el pin VCC y el pin GND de CADA chip. No supongas.
   Un pin de alimentación mal insertado es la causa #1.

2. ¿ESTÁ EL CHIP AL DERECHO?
   Busca la muesca. El pin 1 arriba a la izquierda.

3. ¿HAY ENTRADAS FLOTANDO?
   Mide cada entrada. Si lees ~1.5 V o ~2.4 V, está flotando.
   Debe leer < 0.8 V o > 2.0 V.

4. ¿ESTÁN LAS TIERRAS UNIDAS?
   Continuidad entre el GND de la fuente y el GND de cada chip.

5. ¿HAY CAPACITORES DE DESACOPLO?
   Si el circuito funciona a veces sí y a veces no, casi siempre es esto.

6. ¿SE CALIENTA ALGÚN CHIP?
   Toca cada uno (con cuidado). Si quema → apaga YA. Hay un corto o dos
   salidas conectadas entre sí.

7. VERIFICA LA LÓGICA POR ETAPAS.
   Empieza en las entradas y avanza compuerta por compuerta con el
   multímetro. Compara con tu tabla de verdad en cada punto.

8. ¿HAY DOS SALIDAS CONECTADAS?
   Revisa el diagrama contra el protoboard, cable por cable.

9. ¿ES UN PROBLEMA DE TIEMPOS?
   Baja la frecuencia del reloj a 1 Hz. Si a baja frecuencia funciona y
   a alta no, es un problema de retardos (módulo 06 / 07).

10. SUSTITUYE EL CHIP.
    Es el último recurso, pero a veces sí está quemado. Prueba con otro.
```

### Los 5 síntomas más comunes y su causa

| Síntoma | Causa más probable |
|---|---|
| "No hace nada" | Alimentación mal conectada, o chip al revés |
| "Funciona a veces" | Falta capacitor de desacoplo, o entrada flotante |
| "El contador cuenta de más" | Rebote del botón sin filtrar |
| "El contador cuenta mal / se atora" | PRE'/CLR' sin conectar |
| "Funciona lento pero falla rápido" | Retardos de propagación, fan-out excedido |
| "El display muestra dígitos raros" | Glitches de decodificación (contador asíncrono) |
| "El chip se calienta" | Corto, entrada CMOS flotante, o dos salidas unidas |

---

**Siguiente:** [`14-problemas-resueltos.md`](14-problemas-resueltos.md)
