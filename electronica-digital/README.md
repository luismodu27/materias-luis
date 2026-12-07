# Guía Completa — Electrónica Digital

**Ingeniería Mecatrónica · 5º Semestre · TecNM**

Esta guía está escrita **desde cero**. No asume que recuerdes nada de semestres
anteriores: cada vez que se necesita algo de Cálculo, Electromagnetismo, Análisis
de Circuitos Eléctricos, Programación Básica o Metrología, se explica aquí mismo
antes de usarlo. Si ya lo sabes, sáltate el recuadro y sigue.

---

## Cómo usar esta guía

Cada módulo tiene la misma estructura:

| Sección | Para qué sirve |
|---|---|
| **Idea central** | El concepto en 3–4 líneas, sin fórmulas. Léelo aunque no leas nada más. |
| **Desarrollo** | La teoría completa, con deducciones paso a paso. |
| **Ejemplos resueltos** | Problemas trabajados renglón por renglón, sin saltos. |
| **Errores típicos** | Lo que reprueba exámenes. Léelo antes de cada parcial. |
| **Ejercicios** | Para resolver tú. Las soluciones están en `14-problemas-resueltos.md`. |
| **Checklist** | Autoevaluación honesta antes de pasar al siguiente módulo. |

**Regla de oro de esta materia:** Electrónica Digital no se aprende leyendo, se
aprende **construyendo tablas de verdad y armando circuitos**. Si un tema no te
queda claro, haz la tabla de verdad completa a mano. Siempre funciona.

---

## Índice

### Bloque 0 — Puesta a punto
- [`00-prerrequisitos.md`](00-prerrequisitos.md) — Todo lo que necesitas de materias
  previas, explicado desde cero: voltaje, corriente, Ley de Ohm, divisor de tensión,
  capacitor, transitorio RC, semiconductores, lógica de programación, osciloscopio.

### Bloque 1 — Fundamentos
- [`01-sistemas-numericos.md`](01-sistemas-numericos.md) — Binario, octal, hexadecimal,
  BCD, Gray, ASCII. Conversiones en ambos sentidos. Números con signo.
- [`02-algebra-booleana-compuertas.md`](02-algebra-booleana-compuertas.md) — Las 7
  compuertas, álgebra de Boole, teoremas, De Morgan, formas canónicas SOP/POS.
- [`03-simplificacion-karnaugh.md`](03-simplificacion-karnaugh.md) — Mapas de Karnaugh
  de 2 a 5 variables, condiciones "no importa", Quine-McCluskey, riesgos (hazards).

### Bloque 2 — Lógica combinacional
- [`04-combinacionales-msi.md`](04-combinacionales-msi.md) — Multiplexores,
  demultiplexores, codificadores, decodificadores, comparadores, display 7 segmentos.
- [`05-aritmetica-binaria.md`](05-aritmetica-binaria.md) — Sumadores, restadores, ALU,
  acarreo anticipado, multiplicadores, complemento a 2 en hardware.

### Bloque 3 — La parte eléctrica (donde se caen los exámenes)
- [`06-familias-logicas.md`](06-familias-logicas.md) — TTL, CMOS, niveles lógicos,
  márgenes de ruido, fan-out, colector abierto, tres estados, interfaz 5 V ↔ 3.3 V.

### Bloque 4 — Lógica secuencial
- [`07-latches-flipflops.md`](07-latches-flipflops.md) — Latch SR, latch D, flip-flops
  D/JK/T, disparo por flanco, tiempos de setup y hold, metaestabilidad.
- [`08-registros-contadores.md`](08-registros-contadores.md) — Registros de
  desplazamiento, contadores asíncronos y síncronos, módulo N, divisores de frecuencia.
- [`09-maquinas-de-estado.md`](09-maquinas-de-estado.md) — Moore y Mealy, diagrama de
  estados, tabla de transición, asignación de estados, diseño completo paso a paso.

### Bloque 5 — Sistemas digitales completos
- [`10-memorias.md`](10-memorias.md) — ROM, RAM estática y dinámica, EEPROM, Flash,
  mapas de memoria, decodificación de direcciones.
- [`11-pld-fpga-vhdl.md`](11-pld-fpga-vhdl.md) — PAL, GAL, CPLD, FPGA. Introducción a
  VHDL y Verilog con código listo para simular.
- [`12-interfaz-analogica.md`](12-interfaz-analogica.md) — ADC, DAC, muestreo, Nyquist,
  resolución, cuantización, PWM. El puente hacia Mecatrónica.

### Bloque 6 — Práctica y repaso
- [`13-practicas-laboratorio.md`](13-practicas-laboratorio.md) — 12 prácticas con lista
  de material, diagramas y qué reportar.
- [`14-problemas-resueltos.md`](14-problemas-resueltos.md) — Soluciones completas de
  todos los ejercicios + banco de problemas tipo examen.
- [`15-formulario.md`](15-formulario.md) — Hoja de repaso: tablas, identidades,
  pinouts de los CI más usados, tabla de conversión rápida.

---

## Ruta de estudio sugerida (16 semanas)

| Semanas | Módulos | Meta |
|---|---|---|
| 1 | 00, 01 | Convertir entre bases sin calculadora |
| 2–3 | 02, 03 | Simplificar cualquier función de 4 variables en < 5 min |
| 4–5 | 04 | Diseñar con MUX y decodificadores |
| 6 | 05 | Sumador/restador completo de 4 bits |
| 7 | 06 | **Primer parcial** + entender por qué un circuito "funciona en papel" y no en el protoboard |
| 8–9 | 07 | Flip-flops y diagramas de tiempo |
| 10–11 | 08 | Contadores de cualquier módulo |
| 12–13 | 09 | **Segundo parcial** + máquina de estados completa |
| 14 | 10, 11 | Memorias y primer código VHDL |
| 15–16 | 12 | ADC/DAC + proyecto final |

---

## Materiales que te van a pedir

**Software (todo gratuito):**

- **Logisim Evolution** — simulador de circuitos digitales. El mejor para aprender.
- **Proteus / Multisim** — simulación con CI reales (TTL/CMOS). Suele pedirlo el profe.
- **Digital (hneemann)** — alternativa moderna y ligera a Logisim.
- **EDA Playground** — VHDL/Verilog en el navegador, sin instalar nada.
- **Falstad Circuit Simulator** — para ver el comportamiento eléctrico.

**Hardware mínimo para el laboratorio:**

- Protoboard, fuente de 5 V, cables Dupont / alambre calibre 22 AWG rígido
- Multímetro (ya lo usaste en Análisis de Circuitos)
- LEDs + resistencias de 330 Ω, push-buttons, resistencias de 10 kΩ
- CI de la serie 74LS o 74HC: `7400`, `7404`, `7408`, `7432`, `7486`, `7474`, `7476`,
  `7447`, `74151`, `74138`, `74193`, `7495`, `555`
- Display de 7 segmentos ánodo común y cátodo común
- Cristal o generador de señales para el reloj (o un `555`)

---

## Notación usada en toda la guía

| Símbolo | Significado |
|---|---|
| `A'` o `A̅` | NOT A (complemento) |
| `A·B` o `AB` | AND |
| `A + B` | OR |
| `A ⊕ B` | XOR |
| `Σm(...)` | Suma de mintérminos |
| `ΠM(...)` | Producto de maxtérminos |
| `d(...)` | Condiciones "no importa" (don't care) |
| `↑` / `↓` | Flanco de subida / bajada |
| `0b1010` | Número binario |
| `0x3F` | Número hexadecimal |

---

## Preguntas frecuentes antes de empezar

**¿Necesito saber programar para esta materia?**
No para la parte central. Sí ayuda muchísimo en el módulo 11 (VHDL/Verilog). Lo que
viste en Programación Básica sobre `if`, `and`, `or`, `not` es exactamente el mismo
concepto — se explica la conexión en el módulo 00.

**¿Cuánta matemática hay?**
Muy poca comparada con Cálculo o Ecuaciones Diferenciales. Aritmética en distintas
bases, un poco de álgebra abstracta (Boole) y logaritmos base 2. Nada de derivadas ni
integrales, excepto un momento puntual en el transitorio RC del módulo 00 y en el
muestreo del módulo 12, y ahí se explica desde cero.

**¿Esto para qué sirve en Mecatrónica?**
Es la base de: microcontroladores, PLC, control digital, adquisición de datos,
comunicación entre sensores y actuadores, y del semestre que viene completo. Cada
módulo cierra con una sección **"Dónde lo vas a volver a ver"**.
