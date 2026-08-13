# Módulo 11 — Dispositivos lógicos programables y HDL

> Aquí dejas de armar circuitos con chips sueltos y empiezas a **describirlos en
> código**. Es el salto que la industria dio hace 30 años y donde está hoy todo el
> diseño digital profesional.

---

## Índice
1. [Por qué existen los PLD](#1-por-qué-existen-los-pld)
2. [PLA y PAL](#2-pla-y-pal)
3. [GAL y CPLD](#3-gal-y-cpld)
4. [FPGA](#4-fpga)
5. [Flujo de diseño con HDL](#5-flujo-de-diseño-con-hdl)
6. [VHDL: fundamentos](#6-vhdl-fundamentos)
7. [VHDL combinacional](#7-vhdl-combinacional)
8. [VHDL secuencial](#8-vhdl-secuencial)
9. [Máquinas de estado en VHDL](#9-máquinas-de-estado-en-vhdl)
10. [Simulación y testbench](#10-simulación-y-testbench)
11. [Verilog: equivalencias](#11-verilog-equivalencias)
12. [Ejercicios](#-ejercicios)

---

## 1. Por qué existen los PLD

### El problema con la lógica discreta

```
Un diseño mediano necesita:
   - 15 chips 74xx
   - Una PCB de 20 × 15 cm
   - 200 soldaduras
   - Si te equivocas en una ecuación, hay que rediseñar la PCB
   - Si el cliente cambia un requisito, lo mismo
```

### La solución

```
Un solo chip PROGRAMABLE que puede convertirse en cualquiera de esos
15 chips. Si cambias el diseño, reprogramas: la PCB no se toca.

   Lógica discreta  →  PLD  →  CPLD  →  FPGA
   (fija)              (poca)  (media)  (enorme capacidad)
```

### Escala de los dispositivos programables

| Dispositivo | Compuertas equivalentes | Uso |
|---|---|---|
| **PAL/GAL** | 100–500 | Reemplazar 5–10 chips 74xx |
| **CPLD** | 500–10 000 | Lógica de pegamento, control simple |
| **FPGA pequeña** | 10 000–100 000 | Control complejo, procesamiento |
| **FPGA grande** | Millones | Procesadores completos, IA, video 4K |

---

## 2. PLA y PAL

### La estructura común: matriz AND + matriz OR

Recuerda del módulo 02: **cualquier función se expresa como suma de productos (SOP)**.
Los PLD implementan eso directamente en hardware.

```
   Entradas          MATRIZ AND              MATRIZ OR         Salidas
                  (genera productos)     (suma productos)
                  
   A ──┬──────────────●───○───●───○─┐
       │              │   │   │   │ │
   A'──┼──┬───────────○───●───○───●─┤
       │  │           │   │   │   │ │      ●───○───┐
   B ──┼──┼──┬────────●───●───○───○─┤      │   │   ├──── F1
       │  │  │        │   │   │   │ │      ○───●───┘
   B'──┼──┼──┼──┬─────○───○───●───●─┘      │   │
       │  │  │  │     P1  P2  P3  P4       ●───●───┐
                                            │   │   ├──── F2
                                            └───┴───┘
```

### Diferencia entre PLA y PAL

```
PLA (Programmable Logic Array):
   Matriz AND  → PROGRAMABLE
   Matriz OR   → PROGRAMABLE
   ✔ Máxima flexibilidad: cualquier producto puede ir a cualquier salida
   ✘ Lenta y cara (dos matrices programables)

PAL (Programmable Array Logic):
   Matriz AND  → PROGRAMABLE
   Matriz OR   → FIJA (cada salida tiene un número fijo de productos, típ. 7-8)
   ✔ Más rápida y barata
   ✘ Menos flexible
   → Fue la que dominó el mercado
```

### Ejemplo — Implementar dos funciones en una PAL

```
F1 = A·B + A'·C
F2 = A·B + B·C'

Productos necesarios:
   P1 = A·B
   P2 = A'·C
   P3 = B·C'

Programación de la matriz AND:
   P1: conectar A, B          (dejar sin conectar A', B', C, C')
   P2: conectar A', C
   P3: conectar B, C'

Matriz OR (fija en PAL, con 3 productos por salida):
   F1 = P1 + P2 + 0
   F2 = P1 + P3 + 0
   
   (los productos no usados se programan como 0, o se dejan
    con todas las entradas conectadas → producto siempre 0)
```

### Nomenclatura de las PAL

```
   PAL 16 L 8
       │  │ │
       │  │ └── 8 salidas
       │  └──── L = salida activa en bajo (Low)
       │        H = activa en alto,  R = registrada (con flip-flop)
       └─────── 16 entradas totales
       
   PAL16R8 → 16 entradas, 8 salidas REGISTRADAS (con flip-flop)
             → permite hacer circuitos SECUENCIALES ✔
```

---

## 3. GAL y CPLD

### GAL (Generic Array Logic)

```
Es una PAL pero:
   ✔ REPROGRAMABLE (EEPROM en vez de fusibles)  → se puede borrar y reusar
   ✔ Tiene una MACROCELDA de salida configurable:
       - salida combinacional o registrada
       - activa en alto o en bajo
       - realimentación al arreglo
       
   GAL16V8, GAL22V10  ← los clásicos, todavía se usan
```

### La macrocelda (el concepto clave)

```
                         ┌─────────────┐
   de la matriz OR ─────→│    MUX      │
                         │             │──→┌──────┐
                    ┌───→│  selección  │   │ FF-D ├──┬──→ [buffer] ──→ pin de salida
                    │    │  de modo    │   └──▲───┘  │        ▲
                    │    └─────────────┘      │      │        │
                    │                        CLK     │        OE'
                    └────────────────────────────────┘
                              realimentación
                              
   Configuraciones posibles:
     - Salida combinacional
     - Salida registrada (con FF)
     - Pin como entrada adicional
     - Realimentación al arreglo (para hacer FSM)
```

### CPLD (Complex PLD)

```
Son VARIOS bloques tipo GAL conectados por una matriz de interconexión:

   ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐
   │ Bloque │  │ Bloque │  │ Bloque │  │ Bloque │
   │ lógico │  │ lógico │  │ lógico │  │ lógico │
   └───┬────┘  └───┬────┘  └───┬────┘  └───┬────┘
       │           │           │           │
   ┌───┴───────────┴───────────┴───────────┴────┐
   │      MATRIZ DE INTERCONEXIÓN GLOBAL        │
   └────────────────────────────────────────────┘
   
   ✔ Retardos PREDECIBLES (todas las rutas pasan por la misma matriz)
   ✔ No volátil (arranca al instante)
   ✔ Bueno para lógica de control
   ✘ Capacidad limitada
   
   Familias: Xilinx CoolRunner, Intel/Altera MAX
```

---

## 4. FPGA

### Arquitectura

```
   ┌──┬──┬──┬──┬──┬──┬──┬──┐
   │IO│IO│IO│IO│IO│IO│IO│IO│  ← bloques de entrada/salida
   ├──┼──┼──┼──┼──┼──┼──┼──┤
   │IO│CL│CL│CL│CL│CL│CL│IO│
   ├──┼──┼──┼──┼──┼──┼──┼──┤  CL = bloque lógico configurable (CLB/LE)
   │IO│CL│CL│BR│BR│CL│CL│IO│  BR = bloque de RAM
   ├──┼──┼──┼──┼──┼──┼──┼──┤  DSP = multiplicador dedicado
   │IO│CL│CL│DSP│DSP│CL│CL│IO│
   ├──┼──┼──┼──┼──┼──┼──┼──┤
   │IO│CL│CL│CL│CL│CL│CL│IO│
   ├──┼──┼──┼──┼──┼──┼──┼──┤
   │IO│IO│IO│IO│IO│IO│IO│IO│
   └──┴──┴──┴──┴──┴──┴──┴──┘
   
   Entre todos los bloques hay una MALLA DE INTERCONEXIÓN PROGRAMABLE
```

### El bloque lógico básico: LUT + flip-flop

```
   ┌─────────────────┐
   │   LUT de 4      │       ┌────────┐
A ─┤   entradas      ├───┬──→│  MUX   │──→ salida
B ─┤                 │   │   │        │
C ─┤ (es una memoria │   │   └────▲───┘
D ─┤  de 16 × 1)     │   │        │
   └─────────────────┘   │   ┌────┴───┐
                         └──→│  FF-D  │
                             └────▲───┘
                                 CLK
```

**La LUT (Look-Up Table) es literalmente una ROM de 16×1** (módulo 10, sección 10):

```
Para implementar F = A·B + C·D en una LUT de 4 entradas:

   ABCD │ F        ABCD │ F
   -----|---       -----|---
   0000 │ 0        1000 │ 0
   0001 │ 0        1001 │ 0
   0010 │ 0        1010 │ 0
   0011 │ 1        1011 │ 1
   0100 │ 0        1100 │ 1
   0101 │ 0        1101 │ 1
   0110 │ 0        1110 │ 1
   0111 │ 1        1111 │ 1
   
   Se guardan esos 16 bits en la LUT. ¡Cualquier función de 4 variables
   cabe en una LUT, sin importar cuán compleja sea!  ✔
```

> **Consecuencia importante:** en una FPGA, **simplificar con Karnaugh casi no
> importa**. Una función de 4 variables ocupa exactamente una LUT, esté simplificada o
> no. Lo que importa es el **número de variables**, no el número de términos.

### CPLD vs. FPGA

| | CPLD | FPGA |
|---|---|---|
| Base | Matriz AND-OR (SOP) | LUT + flip-flops |
| Memoria de configuración | EEPROM/Flash (no volátil) | SRAM (se pierde al apagar) |
| Arranque | Instantáneo | Necesita cargar desde una Flash externa |
| Retardos | Predecibles | Dependen del ruteo |
| Capacidad | Baja | Muy alta |
| Flip-flops | Pocos | Miles |
| Uso | Lógica de control, glue logic | Procesamiento, DSP, SoC completos |

### Tarjetas de desarrollo comunes en la escuela

| Tarjeta | FPGA | Nota |
|---|---|---|
| **Basys 3** | Xilinx Artix-7 | La más usada en universidades |
| **DE10-Lite** | Intel MAX 10 | Buena para empezar |
| **Nexys A7** | Xilinx Artix-7 | Más recursos |
| **Tang Nano** | Gowin | Muy barata (~$20 USD) |
| **iCEstick** | Lattice iCE40 | Herramientas 100 % libres (Yosys) |

---

## 5. Flujo de diseño con HDL

```
   1. ESPECIFICACIÓN
      "Quiero un contador de 0 a 9 con salida a display"
              ↓
   2. DESCRIPCIÓN EN HDL (VHDL o Verilog)
      Escribes código que describe el comportamiento
              ↓
   3. SIMULACIÓN FUNCIONAL (testbench)
      Verificas que el código haga lo correcto, SIN considerar tiempos
              ↓
   4. SÍNTESIS
      La herramienta convierte tu código en compuertas y flip-flops
      (aquí se aplica internamente Quine-McCluskey del módulo 03)
              ↓
   5. IMPLEMENTACIÓN (place & route)
      Se decide QUÉ bloque físico usar y CÓMO conectarlos
              ↓
   6. ANÁLISIS DE TIEMPOS
      Se verifica setup/hold (módulo 07) con los retardos reales
              ↓
   7. GENERACIÓN DEL BITSTREAM
      Archivo binario que configura la FPGA
              ↓
   8. PROGRAMACIÓN Y PRUEBA EN HARDWARE
```

### Herramientas

| Fabricante | Herramienta | Nota |
|---|---|---|
| Xilinx/AMD | **Vivado** | Gratis (edición WebPACK) |
| Intel/Altera | **Quartus Prime Lite** | Gratis |
| Lattice | **Diamond / iCEcube2** | Gratis |
| Libre | **Yosys + nextpnr** | Open source, para iCE40/ECP5 |
| Simulación | **GHDL, ModelSim, Icarus Verilog** | |
| Online | **EDA Playground** | **Sin instalar nada — empieza aquí** |

---

## 6. VHDL: fundamentos

> **VHDL** = *VHSIC Hardware Description Language*. Fue creado por el Departamento de
> Defensa de EE.UU. en los 80. Es verboso pero muy explícito, y es el que más se
> enseña en universidades latinoamericanas.

### ⚠️ El error mental #1 al aprender VHDL

```
VHDL NO ES UN LENGUAJE DE PROGRAMACIÓN.
VHDL DESCRIBE CIRCUITOS.

   En C:      las líneas se ejecutan UNA DESPUÉS DE OTRA
   En VHDL:   todas las asignaciones ocurren AL MISMO TIEMPO (concurrentes)
   
   a <= b;      ┐
   c <= d;      ├─ estas 3 líneas describen 3 cables que existen simultáneamente
   e <= f;      ┘   NO son 3 instrucciones que se ejecutan en orden
   
Recuerda el módulo 00, sección 7: hardware = paralelismo real.
```

### Estructura básica de un archivo VHDL

```vhdl
-- 1. LIBRERÍAS
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;      -- tipos std_logic
use IEEE.NUMERIC_STD.ALL;         -- aritmética con signed/unsigned

-- 2. ENTIDAD: define la "caja negra" (los pines del circuito)
entity compuerta_and is
    Port (
        A : in  STD_LOGIC;
        B : in  STD_LOGIC;
        Y : out STD_LOGIC
    );
end compuerta_and;

-- 3. ARQUITECTURA: define QUÉ HACE por dentro
architecture Comportamiento of compuerta_and is
begin
    Y <= A and B;
end Comportamiento;
```

### Tipos de datos esenciales

| Tipo | Descripción | Ejemplo |
|---|---|---|
| `std_logic` | Un bit (con 9 estados posibles) | `'0'`, `'1'`, `'Z'`, `'X'`, `'U'` |
| `std_logic_vector` | Un bus de bits | `"1010"` |
| `integer` | Número entero | `42` |
| `unsigned` / `signed` | Vector con aritmética | Para sumar/restar |
| `boolean` | Verdadero/falso | `true`, `false` |

### Los 9 valores de `std_logic` (los que importan)

```
   '0'  →  cero lógico
   '1'  →  uno lógico
   'Z'  →  alta impedancia (tri-state, módulo 06)
   'X'  →  desconocido / conflicto (dos drivers peleando)
   'U'  →  no inicializado (el valor al arrancar la simulación)
   '-'  →  don't care (para síntesis)
   'L','H','W'  →  débil (rara vez se usan)
```

> **En simulación, si ves `'X'` en una señal, hay dos cosas manejando el mismo cable.
> Si ves `'U'`, algo no se inicializó.** Son tus dos pistas de depuración principales.

### Notación de vectores

```vhdl
signal dato : std_logic_vector(7 downto 0);   -- 8 bits, dato(7) es el MSB
signal otro : std_logic_vector(0 to 7);       -- 8 bits, otro(0) es el MSB

-- Usa SIEMPRE "downto". Es la convención universal.

dato <= "10110010";        -- asignación completa
dato(3) <= '1';            -- un solo bit
dato(7 downto 4) <= "1010"; -- una parte (slice)
```

### Operadores

```vhdl
-- Lógicos
and   or   not   nand   nor   xor   xnor

-- Relacionales
=    /=    <    <=    >    >=
--         ⚠️ ojo: <= también es el operador de ASIGNACIÓN de señales

-- Aritméticos (requieren numeric_std y tipos unsigned/signed)
+    -    *    /    mod    rem

-- Concatenación
&           -- ej:  "10" & "11"  =  "1011"
```

---

## 7. VHDL combinacional

### Ejemplo 1 — Las compuertas básicas

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity compuertas is
    Port ( A, B : in  STD_LOGIC;
           Y_AND, Y_OR, Y_NOT, Y_NAND, Y_NOR, Y_XOR : out STD_LOGIC );
end compuertas;

architecture dataflow of compuertas is
begin
    -- Todas estas líneas describen circuitos que existen SIMULTÁNEAMENTE
    Y_AND  <= A and B;
    Y_OR   <= A or B;
    Y_NOT  <= not A;
    Y_NAND <= A nand B;
    Y_NOR  <= A nor B;
    Y_XOR  <= A xor B;
end dataflow;
```

### Ejemplo 2 — Función booleana (del módulo 03)

```vhdl
-- F(A,B,C,D) = B'C' + B'D' + A'C'D
entity funcion is
    Port ( A, B, C, D : in  STD_LOGIC;
           F          : out STD_LOGIC );
end funcion;

architecture dataflow of funcion is
begin
    F <= ((not B) and (not C)) or
         ((not B) and (not D)) or
         ((not A) and (not C) and D);
end dataflow;
```

### Ejemplo 3 — Multiplexor 4:1 (tres formas de escribirlo)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity mux4a1 is
    Port ( I   : in  STD_LOGIC_VECTOR(3 downto 0);
           S   : in  STD_LOGIC_VECTOR(1 downto 0);
           Y   : out STD_LOGIC );
end mux4a1;

--------------------------------------------------
-- FORMA A: asignación concurrente con "when/else"
--------------------------------------------------
architecture forma_a of mux4a1 is
begin
    Y <= I(0) when S = "00" else
         I(1) when S = "01" else
         I(2) when S = "10" else
         I(3);
end forma_a;

--------------------------------------------------
-- FORMA B: with/select (más elegante para MUX)
--------------------------------------------------
architecture forma_b of mux4a1 is
begin
    with S select
        Y <= I(0) when "00",
             I(1) when "01",
             I(2) when "10",
             I(3) when others;    -- "others" es OBLIGATORIO
end forma_b;

--------------------------------------------------
-- FORMA C: proceso con case
--------------------------------------------------
architecture forma_c of mux4a1 is
begin
    process(I, S)                 -- lista de sensibilidad: TODAS las entradas
    begin
        case S is
            when "00"   => Y <= I(0);
            when "01"   => Y <= I(1);
            when "10"   => Y <= I(2);
            when others => Y <= I(3);
        end case;
    end process;
end forma_c;
```

> **⚠️ Error clásico en procesos combinacionales:** si olvidas alguna señal en la lista
> de sensibilidad, la simulación no coincide con el hardware sintetizado. **Regla:
> pon todas las entradas que se leen dentro del proceso.** (En VHDL-2008 puedes usar
> `process(all)`.)

### Ejemplo 4 — Decodificador 3 a 8

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity decod3a8 is
    Port ( A  : in  STD_LOGIC_VECTOR(2 downto 0);
           EN : in  STD_LOGIC;
           Y  : out STD_LOGIC_VECTOR(7 downto 0) );
end decod3a8;

architecture behavioral of decod3a8 is
begin
    process(A, EN)
    begin
        if EN = '0' then
            Y <= "00000000";
        else
            case A is
                when "000"  => Y <= "00000001";
                when "001"  => Y <= "00000010";
                when "010"  => Y <= "00000100";
                when "011"  => Y <= "00001000";
                when "100"  => Y <= "00010000";
                when "101"  => Y <= "00100000";
                when "110"  => Y <= "01000000";
                when others => Y <= "10000000";
            end case;
        end if;
    end process;
end behavioral;
```

### Ejemplo 5 — Sumador completo (módulo 05)

```vhdl
entity sumador_completo is
    Port ( A, B, Cin : in  STD_LOGIC;
           S, Cout   : out STD_LOGIC );
end sumador_completo;

architecture dataflow of sumador_completo is
begin
    S    <= A xor B xor Cin;
    Cout <= (A and B) or (A and Cin) or (B and Cin);
end dataflow;
```

### Ejemplo 6 — Sumador de 8 bits (con aritmética)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;          -- necesario para la aritmética

entity sumador8 is
    Port ( A, B  : in  STD_LOGIC_VECTOR(7 downto 0);
           Cin   : in  STD_LOGIC;
           S     : out STD_LOGIC_VECTOR(7 downto 0);
           Cout  : out STD_LOGIC );
end sumador8;

architecture behavioral of sumador8 is
    signal suma : unsigned(8 downto 0);     -- 9 bits para capturar el acarreo
begin
    suma <= ('0' & unsigned(A)) + ('0' & unsigned(B)) + ("" & Cin);
    S    <= std_logic_vector(suma(7 downto 0));
    Cout <= suma(8);
end behavioral;
```

> **Toda la lógica del módulo 05 (acarreo anticipado, etc.) la genera la herramienta
> de síntesis automáticamente.** Tú solo escribes `+`. Pero **necesitas entender qué
> hay debajo** para saber por qué el circuito tarda lo que tarda.

---

## 8. VHDL secuencial

### El patrón del proceso con reloj (memorízalo)

```vhdl
process(clk)
begin
    if rising_edge(clk) then
        -- todo lo que va aquí se implementa con FLIP-FLOPS
        Q <= D;
    end if;
end process;
```

**Regla de oro:** `rising_edge(clk)` **es** el flip-flop D del módulo 07. Cualquier
señal asignada dentro de ese `if` se convierte en un registro.

### Ejemplo 1 — Flip-flop D con reset asíncrono

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity ff_d is
    Port ( clk, reset, D : in  STD_LOGIC;
           Q             : out STD_LOGIC );
end ff_d;

architecture behavioral of ff_d is
begin
    process(clk, reset)             -- reset en la lista → asíncrono
    begin
        if reset = '1' then
            Q <= '0';               -- se aplica de INMEDIATO
        elsif rising_edge(clk) then
            Q <= D;
        end if;
    end process;
end behavioral;
```

### Reset síncrono vs. asíncrono

```vhdl
-- ASÍNCRONO: reset en la lista de sensibilidad, antes del rising_edge
process(clk, reset)
begin
    if reset = '1' then
        Q <= '0';
    elsif rising_edge(clk) then
        Q <= D;
    end if;
end process;

-- SÍNCRONO: reset DENTRO del rising_edge
process(clk)
begin
    if rising_edge(clk) then
        if reset = '1' then
            Q <= '0';
        else
            Q <= D;
        end if;
    end if;
end process;
```

**Cuál usar:** el síncrono es preferible en FPGA (mejor comportamiento en el análisis
de tiempos), pero necesitas al menos un reset asíncrono global para el arranque.

### Ejemplo 2 — Registro de 8 bits con habilitación

```vhdl
entity registro8 is
    Port ( clk, reset, load : in  STD_LOGIC;
           D                : in  STD_LOGIC_VECTOR(7 downto 0);
           Q                : out STD_LOGIC_VECTOR(7 downto 0) );
end registro8;

architecture behavioral of registro8 is
begin
    process(clk, reset)
    begin
        if reset = '1' then
            Q <= (others => '0');       -- forma idiomática de poner todo en 0
        elsif rising_edge(clk) then
            if load = '1' then
                Q <= D;
            end if;
            -- si load='0' no se asigna nada → el registro RETIENE su valor
        end if;
    end process;
end behavioral;
```

> **Nota:** aquí NO hay que poner un `else Q <= Q;`. En un proceso con reloj, no
> asignar significa retener. Eso se implementa como la habilitación de reloj del
> flip-flop, exactamente el MUX del módulo 08, sección 1.

### Ejemplo 3 — Contador de 0 a 9 (módulo 10)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity contador_decada is
    Port ( clk, reset, enable : in  STD_LOGIC;
           cuenta             : out STD_LOGIC_VECTOR(3 downto 0);
           tc                 : out STD_LOGIC );   -- terminal count
end contador_decada;

architecture behavioral of contador_decada is
    signal cnt : unsigned(3 downto 0) := (others => '0');
begin
    process(clk, reset)
    begin
        if reset = '1' then
            cnt <= (others => '0');
        elsif rising_edge(clk) then
            if enable = '1' then
                if cnt = 9 then
                    cnt <= (others => '0');    -- reinicia al llegar a 9
                else
                    cnt <= cnt + 1;
                end if;
            end if;
        end if;
    end process;

    cuenta <= std_logic_vector(cnt);
    tc     <= '1' when (cnt = 9 and enable = '1') else '0';
end behavioral;
```

### Ejemplo 4 — Registro de desplazamiento (módulo 08)

```vhdl
entity registro_desplaz is
    Port ( clk, reset, SI : in  STD_LOGIC;
           Q              : out STD_LOGIC_VECTOR(7 downto 0) );
end registro_desplaz;

architecture behavioral of registro_desplaz is
    signal reg : std_logic_vector(7 downto 0);
begin
    process(clk, reset)
    begin
        if reset = '1' then
            reg <= (others => '0');
        elsif rising_edge(clk) then
            reg <= reg(6 downto 0) & SI;    -- desplaza a la izquierda
            -- para desplazar a la derecha:  reg <= SI & reg(7 downto 1);
        end if;
    end process;
    Q <= reg;
end behavioral;
```

### Ejemplo 5 — Divisor de frecuencia (100 MHz → 1 Hz)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity divisor is
    Port ( clk_in  : in  STD_LOGIC;      -- 100 MHz
           reset   : in  STD_LOGIC;
           clk_out : out STD_LOGIC );    -- 1 Hz
end divisor;

architecture behavioral of divisor is
    -- Para 1 Hz desde 100 MHz: hay que contar 50 000 000 para cada semiciclo
    constant MAX : integer := 50_000_000;
    signal cnt   : integer range 0 to MAX := 0;
    signal salida: std_logic := '0';
begin
    process(clk_in, reset)
    begin
        if reset = '1' then
            cnt    <= 0;
            salida <= '0';
        elsif rising_edge(clk_in) then
            if cnt = MAX - 1 then
                cnt    <= 0;
                salida <= not salida;    -- invierte cada 0.5 s → periodo 1 s
            else
                cnt <= cnt + 1;
            end if;
        end if;
    end process;
    clk_out <= salida;
end behavioral;
```

> **⚠️ Advertencia profesional:** nunca uses la salida de este divisor como **reloj**
> de otros procesos (`rising_edge(clk_out)`). Eso crea un dominio de reloj derivado y
> problemas de tiempos. Lo correcto es usarla como **señal de habilitación (enable)**
> con el reloj original:
> ```vhdl
> if rising_edge(clk_100MHz) then
>     if tick_1Hz = '1' then
>         -- hacer algo una vez por segundo
>     end if;
> end if;
> ```

---

## 9. Máquinas de estado en VHDL

> **El patrón de tres procesos.** Es el estándar de la industria y lo que te van a
> pedir. Mapea exactamente la arquitectura del módulo 09, sección 1.

### Plantilla completa — detector de secuencia 1011 (Moore)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity detector_1011 is
    Port ( clk, reset, X : in  STD_LOGIC;
           Z             : out STD_LOGIC );
end detector_1011;

architecture fsm of detector_1011 is

    -- 1. DEFINICIÓN DE LOS ESTADOS (tipo enumerado)
    --    La herramienta elige la codificación (binaria, Gray, one-hot)
    type estado_t is (S0, S1, S2, S3, S4);
    signal estado_actual, estado_siguiente : estado_t;

begin

    ---------------------------------------------------------
    -- PROCESO 1: REGISTRO DE ESTADO (secuencial)
    --            Es el único con reloj. Son los flip-flops.
    ---------------------------------------------------------
    process(clk, reset)
    begin
        if reset = '1' then
            estado_actual <= S0;
        elsif rising_edge(clk) then
            estado_actual <= estado_siguiente;
        end if;
    end process;

    ---------------------------------------------------------
    -- PROCESO 2: LÓGICA DEL SIGUIENTE ESTADO (combinacional)
    --            Es el diagrama de estados, traducido literalmente.
    ---------------------------------------------------------
    process(estado_actual, X)
    begin
        estado_siguiente <= estado_actual;    -- valor por defecto (¡importante!)

        case estado_actual is
            when S0 =>
                if X = '1' then estado_siguiente <= S1;
                else            estado_siguiente <= S0;
                end if;

            when S1 =>
                if X = '0' then estado_siguiente <= S2;
                else            estado_siguiente <= S1;
                end if;

            when S2 =>
                if X = '1' then estado_siguiente <= S3;
                else            estado_siguiente <= S0;
                end if;

            when S3 =>
                if X = '1' then estado_siguiente <= S4;
                else            estado_siguiente <= S2;
                end if;

            when S4 =>
                if X = '1' then estado_siguiente <= S1;
                else            estado_siguiente <= S2;
                end if;
        end case;
    end process;

    ---------------------------------------------------------
    -- PROCESO 3: LÓGICA DE SALIDA (combinacional)
    --            En MOORE depende solo del estado.
    ---------------------------------------------------------
    process(estado_actual)
    begin
        case estado_actual is
            when S4     => Z <= '1';
            when others => Z <= '0';
        end case;
    end process;

end fsm;
```

### La misma FSM en versión Mealy

```vhdl
    -- PROCESO 3 (Mealy): depende del estado Y de la entrada
    process(estado_actual, X)
    begin
        Z <= '0';                         -- valor por defecto
        if estado_actual = S3 and X = '1' then
            Z <= '1';
        end if;
    end process;
```

### ⚠️ La asignación por defecto es obligatoria

```vhdl
process(estado_actual, X)
begin
    estado_siguiente <= estado_actual;    -- ← ESTA LÍNEA
    case ...
```

**Sin ella**, si algún caso no asigna `estado_siguiente`, VHDL infiere un **latch**
(el circuito debe "recordar" el valor). Un latch inferido accidentalmente es la
causa #1 de bugs raros en síntesis. La herramienta te avisará con un warning tipo
*"inferred latch"* — **nunca lo ignores**.

### Ejemplo — Controlador de semáforo (módulo 09, sección 7)

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity semaforo is
    Port ( clk, reset : in  STD_LOGIC;
           NS, EO     : out STD_LOGIC_VECTOR(2 downto 0) );  -- "RAV": rojo,amarillo,verde
end semaforo;

architecture fsm of semaforo is
    type estado_t is (NS_VERDE, NS_AMARILLO, EO_VERDE, EO_AMARILLO);
    signal estado : estado_t := NS_VERDE;

    constant T_VERDE    : integer := 40;    -- ciclos de reloj
    constant T_AMARILLO : integer := 10;
    signal   temporizador : integer range 0 to 100 := 0;
begin

    process(clk, reset)
    begin
        if reset = '1' then
            estado       <= NS_VERDE;
            temporizador <= 0;
        elsif rising_edge(clk) then
            case estado is
                when NS_VERDE =>
                    if temporizador = T_VERDE - 1 then
                        estado <= NS_AMARILLO;  temporizador <= 0;
                    else
                        temporizador <= temporizador + 1;
                    end if;

                when NS_AMARILLO =>
                    if temporizador = T_AMARILLO - 1 then
                        estado <= EO_VERDE;  temporizador <= 0;
                    else
                        temporizador <= temporizador + 1;
                    end if;

                when EO_VERDE =>
                    if temporizador = T_VERDE - 1 then
                        estado <= EO_AMARILLO;  temporizador <= 0;
                    else
                        temporizador <= temporizador + 1;
                    end if;

                when EO_AMARILLO =>
                    if temporizador = T_AMARILLO - 1 then
                        estado <= NS_VERDE;  temporizador <= 0;
                    else
                        temporizador <= temporizador + 1;
                    end if;
            end case;
        end if;
    end process;

    -- Salidas (Moore): "100"=rojo, "010"=amarillo, "001"=verde
    with estado select
        NS <= "001" when NS_VERDE,
              "010" when NS_AMARILLO,
              "100" when others;

    with estado select
        EO <= "100" when NS_VERDE,
              "100" when NS_AMARILLO,
              "001" when EO_VERDE,
              "010" when others;

end fsm;
```

---

## 10. Simulación y testbench

### Qué es un testbench
Es código VHDL que **no se sintetiza**: solo sirve para generar estímulos y verificar
tu diseño en el simulador. Es el equivalente a las pruebas unitarias en programación.

### Plantilla de testbench

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity tb_detector is
end tb_detector;                    -- el testbench NO tiene puertos

architecture prueba of tb_detector is

    -- 1. Declarar el componente que vas a probar (DUT: Device Under Test)
    component detector_1011
        Port ( clk, reset, X : in STD_LOGIC;
               Z             : out STD_LOGIC );
    end component;

    -- 2. Señales para conectarte al DUT
    signal clk   : STD_LOGIC := '0';
    signal reset : STD_LOGIC := '1';
    signal X     : STD_LOGIC := '0';
    signal Z     : STD_LOGIC;

    constant PERIODO : time := 10 ns;

begin

    -- 3. Instanciar el DUT
    DUT: detector_1011 port map (
        clk   => clk,
        reset => reset,
        X     => X,
        Z     => Z
    );

    -- 4. Generar el reloj
    gen_clk: process
    begin
        clk <= '0';  wait for PERIODO/2;
        clk <= '1';  wait for PERIODO/2;
    end process;

    -- 5. Aplicar estímulos
    estimulos: process
    begin
        -- Reset inicial
        reset <= '1';
        wait for PERIODO * 2;
        reset <= '0';
        wait for PERIODO;

        -- Enviar la secuencia 1 0 1 1 0 1 1
        X <= '1'; wait for PERIODO;
        X <= '0'; wait for PERIODO;
        X <= '1'; wait for PERIODO;
        X <= '1'; wait for PERIODO;     -- aquí debe detectarse
        X <= '0'; wait for PERIODO;
        X <= '1'; wait for PERIODO;
        X <= '1'; wait for PERIODO;     -- segunda detección (solapada)
        X <= '0'; wait for PERIODO;

        -- Terminar la simulación
        report "Simulacion terminada" severity note;
        wait;                            -- detiene este proceso para siempre
    end process;

end prueba;
```

### Cómo leer las formas de onda

```
   clk    ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐
        ──┘ └─┘ └─┘ └─┘ └─┘ └─┘ └─┘ └──
        
   X      ┌───┐   ┌───────┐   ┌───────┐
        ──┘   └───┘       └───┘       └──
        
   estado S0 │S1 │S2 │S3 │S4 │S2 │S3 │S4
   
   Z      ────────────────┌───┐───────┌──
                          └───┘       └──
                          
   Verifica: Z sube exactamente cuando el estado es S4  ✔
```

### Dónde practicar sin instalar nada

**EDA Playground** (edaplayground.com):

1. Pega tu código en `design.vhd`
2. Pega el testbench en `testbench.vhd`
3. Selecciona el simulador (GHDL o ModelSim)
4. Marca "Open EPWave after run" para ver las ondas
5. Click en Run

---

## 11. Verilog: equivalencias

> Verilog es el otro HDL principal. Sintaxis tipo C, más conciso. En la industria de
> EE.UU. y Asia domina Verilog; en Europa y en universidades latinoamericanas, VHDL.
> **Vale la pena conocer ambos.**

### Tabla de equivalencias

| Concepto | VHDL | Verilog |
|---|---|---|
| Módulo | `entity` + `architecture` | `module` ... `endmodule` |
| Cable | `signal x : std_logic;` | `wire x;` |
| Registro | `signal x : std_logic;` | `reg x;` |
| Bus de 8 bits | `std_logic_vector(7 downto 0)` | `[7:0]` |
| Asignación combinacional | `y <= a and b;` | `assign y = a & b;` |
| AND / OR / NOT | `and` / `or` / `not` | `&` / `\|` / `~` |
| XOR | `xor` | `^` |
| Proceso con reloj | `process(clk)` + `rising_edge(clk)` | `always @(posedge clk)` |
| Asignación no bloqueante | `<=` | `<=` |
| Comentario | `--` | `//` o `/* */` |
| Constante binaria | `"1010"` | `4'b1010` |
| Constante hex | `x"A"` | `4'hA` |

### Ejemplo comparado — Contador de 4 bits

```vhdl
-- VHDL
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity contador is
    Port ( clk, reset : in  STD_LOGIC;
           q          : out STD_LOGIC_VECTOR(3 downto 0) );
end contador;

architecture rtl of contador is
    signal cnt : unsigned(3 downto 0);
begin
    process(clk, reset)
    begin
        if reset = '1' then
            cnt <= (others => '0');
        elsif rising_edge(clk) then
            cnt <= cnt + 1;
        end if;
    end process;
    q <= std_logic_vector(cnt);
end rtl;
```

```verilog
// Verilog — el mismo circuito
module contador(
    input        clk,
    input        reset,
    output [3:0] q
);
    reg [3:0] cnt;

    always @(posedge clk or posedge reset) begin
        if (reset)
            cnt <= 4'b0000;
        else
            cnt <= cnt + 1;
    end

    assign q = cnt;
endmodule
```

### La regla de oro de Verilog (equivalente a la de VHDL)

```verilog
// SECUENCIAL: usa <= (no bloqueante) dentro de always @(posedge clk)
always @(posedge clk) begin
    q <= d;
end

// COMBINACIONAL: usa = (bloqueante) dentro de always @(*)
always @(*) begin
    y = a & b;
end

// Mezclarlos es la fuente #1 de bugs en Verilog.
```

---

## ⚠️ Errores típicos del módulo 11

1. **Pensar en VHDL como programación secuencial.** Las asignaciones concurrentes
   ocurren todas a la vez.
2. **Olvidar señales en la lista de sensibilidad** de un proceso combinacional.
3. **Latches inferidos accidentalmente** por no cubrir todos los casos de un `if` o
   `case` combinacional. Usa asignaciones por defecto.
4. **Olvidar `when others` en un `case`.** Es obligatorio con `std_logic`.
5. **Usar la salida de un divisor de frecuencia como reloj.** Usa enable.
6. **Mezclar `signal` y `variable`** sin entender la diferencia. (Usa `signal` casi
   siempre; `variable` se actualiza inmediatamente dentro del proceso.)
7. **No simular antes de sintetizar.** Encontrar un bug en hardware cuesta 100 veces
   más que en simulación.
8. **Asignar la misma señal desde dos procesos distintos.** Provoca `'X'`.
9. **Escribir código sin pensar en el hardware que genera.** Un `if` anidado 10 veces
   genera una cadena de MUX larguísima y lenta.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| VHDL/Verilog | Sistemas Digitales Avanzados, DSP, Control Digital |
| FSM en HDL | Programación de PLC (misma lógica), robótica |
| LUT | Es una ROM (módulo 10) — la misma idea |
| Testbench | Verificación de diseños, metodología profesional |
| Análisis de tiempos | Módulo 07 (setup/hold) aplicado a la realidad |

---

## 📝 Ejercicios

**Nivel 1 — PLD**

1. Explica la diferencia entre PLA, PAL y GAL en términos de qué matrices son
   programables.
2. ¿Cuántos productos necesitas para implementar `F = A'BC + AB'C + ABC' + ABC` en una
   PAL? ¿Y después de simplificar con Karnaugh?
3. Explica por qué en una FPGA la simplificación con Karnaugh es menos importante que
   en lógica discreta.

**Nivel 2 — VHDL combinacional**

4. Escribe el VHDL de un comparador de 4 bits con salidas `mayor`, `igual`, `menor`.
5. Escribe el VHDL de un decodificador BCD a 7 segmentos (cátodo común), usando `case`.
6. Escribe el VHDL de un MUX 8:1 de buses de 4 bits.
7. Escribe el VHDL de un codificador de prioridad de 8 a 3 con salida de validez.

**Nivel 3 — VHDL secuencial**

8. Escribe un contador ascendente/descendente de 8 bits con enable, reset y carga
   paralela.
9. Escribe un registro de desplazamiento universal de 4 bits (los 4 modos del 74194).
10. Escribe un divisor de frecuencia parametrizable con `generic`.
11. Escribe un antirrebote digital: una entrada se considera estable solo si mantiene
    el mismo valor durante 20 ms.

**Nivel 4 — FSM**

12. Escribe la FSM del control de cilindro neumático del módulo 09, sección 8.
13. Escribe la FSM de una máquina expendedora que acepta 5 y 10 pesos y entrega a los
    15.
14. Escribe la FSM de un controlador de motor paso a paso con 8 estados de medio paso,
    con entrada de dirección.

**Nivel 5 — Proyecto**

15. Diseña en VHDL un cronómetro de 0 a 59.99 segundos con: reloj de 100 MHz, salida a
    4 displays de 7 segmentos multiplexados, botones de start/stop y reset. Incluye
    testbench.
16. Diseña en VHDL un generador de PWM de 8 bits con ciclo de trabajo configurable.
17. Traduce a Verilog el detector de secuencia 1011 de la sección 9.

---

## ✅ Checklist del módulo 11

- [ ] Explicar la diferencia entre PLA, PAL, GAL, CPLD y FPGA
- [ ] Explicar qué es una LUT y por qué es una ROM
- [ ] Describir el flujo de diseño completo con HDL
- [ ] Escribir la estructura entity/architecture de memoria
- [ ] Explicar por qué VHDL es concurrente y no secuencial
- [ ] Escribir lógica combinacional con `when/else`, `with/select` y `case`
- [ ] Escribir un proceso con reloj y `rising_edge`
- [ ] Distinguir reset síncrono de asíncrono en código
- [ ] Escribir una FSM completa con el patrón de tres procesos
- [ ] Explicar qué es un latch inferido y cómo evitarlo
- [ ] Escribir un testbench básico y leer las formas de onda
- [ ] Traducir código básico entre VHDL y Verilog

**Siguiente:** [`12-interfaz-analogica.md`](12-interfaz-analogica.md)
