# Módulo 15 — Formulario y hoja de repaso

> **Imprime esto.** Es todo lo que necesitas tener a la mano en un examen o en el
> laboratorio, condensado.

---

## 1. Sistemas numéricos

### Potencias de 2

| n | 2ⁿ | n | 2ⁿ |
|---|---|---|---|
| 0 | 1 | 9 | 512 |
| 1 | 2 | 10 | **1 024** (1K) |
| 2 | 4 | 11 | 2 048 |
| 3 | 8 | 12 | 4 096 (4K) |
| 4 | 16 | 13 | 8 192 (8K) |
| 5 | 32 | 14 | 16 384 (16K) |
| 6 | 64 | 15 | 32 768 (32K) |
| 7 | 128 | 16 | **65 536** (64K) |
| 8 | **256** | 20 | 1 048 576 (1M) |

### Tabla maestra de conversión

| Dec | Bin | Hex | Oct | Gray | BCD |
|---|---|---|---|---|---|
| 0 | 0000 | 0 | 0 | 0000 | 0000 |
| 1 | 0001 | 1 | 1 | 0001 | 0001 |
| 2 | 0010 | 2 | 2 | 0011 | 0010 |
| 3 | 0011 | 3 | 3 | 0010 | 0011 |
| 4 | 0100 | 4 | 4 | 0110 | 0100 |
| 5 | 0101 | 5 | 5 | 0111 | 0101 |
| 6 | 0110 | 6 | 6 | 0101 | 0110 |
| 7 | 0111 | 7 | 7 | 0100 | 0111 |
| 8 | 1000 | 8 | 10 | 1100 | 1000 |
| 9 | 1001 | 9 | 11 | 1101 | 1001 |
| 10 | 1010 | A | 12 | 1111 | — |
| 11 | 1011 | B | 13 | 1110 | — |
| 12 | 1100 | C | 14 | 1010 | — |
| 13 | 1101 | D | 15 | 1011 | — |
| 14 | 1110 | E | 16 | 1001 | — |
| 15 | 1111 | F | 17 | 1000 | — |

### Conversiones — reglas rápidas
```
Bin → Dec:   suma los pesos donde hay 1  (128 64 32 16 8 4 2 1)
Dec → Bin:   divisiones sucesivas entre 2, residuos DE ABAJO HACIA ARRIBA
Bin → Hex:   agrupa de 4 en 4 DESDE LA DERECHA
Bin → Oct:   agrupa de 3 en 3 DESDE LA DERECHA
Fracción Dec → Bin: multiplicaciones por 2, enteros DE ARRIBA HACIA ABAJO

Bits necesarios para N valores:  n = ⌈log₂ N⌉
Valores con n bits:              2ⁿ
```

### Complemento a 2
```
OBTENER:  invierte todos los bits y suma 1
          (o: copia desde la derecha hasta el primer 1 inclusive,
              invierte lo demás)

LEER:     el MSB tiene peso NEGATIVO −2ⁿ⁻¹, los demás normales

RANGO con n bits:   de  −2ⁿ⁻¹  a  +2ⁿ⁻¹ − 1
   4 bits:   −8 a +7
   8 bits:   −128 a +127
   16 bits:  −32 768 a +32 767

EXTENSIÓN DE SIGNO: replica el MSB al ampliar

OVERFLOW (con signo):
   pos + pos = neg   →  overflow
   neg + neg = pos   →  overflow
   V = C_entra_MSB ⊕ C_sale_MSB

CARRY (sin signo):  el acarreo final del MSB
```

### Códigos
```
BINARIO → GRAY:  G_MSB = B_MSB;   G_i = B_{i+1} ⊕ B_i
GRAY → BINARIO:  B_MSB = G_MSB;   B_i = B_{i+1} ⊕ G_i

BCD:  cada dígito decimal en 4 bits, 1010-1111 prohibidos
      SUMA BCD: si el resultado > 9 o hay acarreo, SUMA 6 (0110)

PARIDAD PAR:   P = D7 ⊕ D6 ⊕ ... ⊕ D0
PARIDAD IMPAR: P = (D7 ⊕ ... ⊕ D0)'

ASCII:  '0'=48=0x30   'A'=65=0x41   'a'=97=0x61   espacio=32
        dígito→valor: restar 48;   may↔min: ±32 (bit 5)
```

---

## 2. Compuertas lógicas

| Compuerta | Símbolo | Ecuación | Vale 1 cuando... | CI |
|---|---|---|---|---|
| AND | `·` | `A·B` | todas son 1 | 7408 |
| OR | `+` | `A+B` | alguna es 1 | 7432 |
| NOT | `'` | `A'` | la entrada es 0 | 7404 |
| NAND | | `(A·B)'` | alguna es 0 | **7400** |
| NOR | | `(A+B)'` | todas son 0 | 7402 |
| XOR | `⊕` | `A⊕B` | son diferentes | 7486 |
| XNOR | `⊙` | `(A⊕B)'` | son iguales | 74266 |

### Propiedades del XOR
```
A ⊕ 0 = A          A ⊕ A  = 0
A ⊕ 1 = A'         A ⊕ A' = 1
A ⊕ B = B ⊕ A      (A⊕B)⊕C = A⊕(B⊕C)

XOR de N entradas = 1 si hay cantidad IMPAR de unos
```

---

## 3. Álgebra de Boole

| # | Teorema | Forma OR | Forma AND |
|---|---|---|---|
| 1 | Identidad | `A + 0 = A` | `A · 1 = A` |
| 2 | Elemento nulo | `A + 1 = 1` | `A · 0 = 0` |
| 3 | Idempotencia | `A + A = A` | `A · A = A` |
| 4 | Complemento | `A + A' = 1` | `A · A' = 0` |
| 5 | Involución | `(A')' = A` | — |
| 6 | Conmutativa | `A+B = B+A` | `AB = BA` |
| 7 | Asociativa | `A+(B+C)=(A+B)+C` | `A(BC)=(AB)C` |
| 8 | Distributiva | `A(B+C)=AB+AC` | `A+BC=(A+B)(A+C)` |
| 9 | Absorción | `A + AB = A` | `A(A+B) = A` |
| 10 | Absorción 2 | `A + A'B = A + B` | `A(A'+B) = AB` |
| 11 | **De Morgan** | `(A+B)' = A'B'` | `(AB)' = A'+B'` |
| 12 | Consenso | `AB+A'C+BC = AB+A'C` | `(A+B)(A'+C)(B+C)=(A+B)(A'+C)` |

### De Morgan — regla práctica
```
Para negar una expresión completa:
   1. Cambia todos los ·  por  +
   2. Cambia todos los +  por  ·
   3. Complementa cada variable individual

"ROMPE LA BARRA Y CAMBIA EL SIGNO"
```

### Formas canónicas
```
              MINTÉRMINO (m)         MAXTÉRMINO (M)
Se usa en:    SOP: Σm                POS: ΠM
Se toma de:   renglones con F=1      renglones con F=0
Variable=0 →  complementada          NO complementada
Variable=1 →  NO complementada       complementada

Si F = Σm(lista),  entonces  F = ΠM(los índices restantes)
Y además:  F' = Σm(los índices restantes) = ΠM(lista)
```

### Conversión a NAND / NOR
```
Con NAND:                        Con NOR:
   NOT: NAND(A,A)                   NOT: NOR(A,A)
   AND: NOT(NAND(A,B))              AND: NOR(A', B')
   OR:  NAND(A', B')                OR:  NOT(NOR(A,B))

SOP de 2 niveles → puras NAND: reemplaza CADA compuerta por una NAND
POS de 2 niveles → puras NOR:  reemplaza CADA compuerta por una NOR
```

---

## 4. Mapas de Karnaugh

### Plantillas

```
3 VARIABLES:                    4 VARIABLES:
              BC                                CD
         00  01  11  10                  00   01   11   10
       ┌───┬───┬───┬───┐              ┌────┬────┬────┬────┐
  A=0  │m0 │m1 │m3 │m2 │       AB=00  │ m0 │ m1 │ m3 │ m2 │
       ├───┼───┼───┼───┤              ├────┼────┼────┼────┤
  A=1  │m4 │m5 │m7 │m6 │       AB=01  │ m4 │ m5 │ m7 │ m6 │
       └───┴───┴───┴───┘              ├────┼────┼────┼────┤
                              AB=11  │m12 │m13 │m15 │m14 │
                                      ├────┼────┼────┼────┤
                              AB=10  │ m8 │ m9 │m11 │m10 │
                                      └────┴────┴────┴────┘
                                      
⚠️ El orden de columnas es GRAY: 00, 01, 11, 10 — NUNCA binario
```

### Reglas de agrupación
```
1. Grupos de 1, 2, 4, 8 o 16 casillas (potencias de 2 únicamente)
2. Rectangulares o cuadrados (NUNCA en L, T o Z)
3. Solo unos (para SOP). Solo ceros (para POS)
4. LO MÁS GRANDES POSIBLE
5. Se pueden sobreponer
6. Los bordes se ENVUELVEN (izq-der y arriba-abajo). Las 4 esquinas
   forman grupo
7. La MENOR cantidad de grupos que cubra todos los unos
8. Ningún 1 puede quedar sin cubrir

Grupo de 2^k casillas → elimina k variables

Escribir el término:
   variable constante en 1 → normal
   variable constante en 0 → complementada
   variable que cambia     → NO APARECE
```

### POS con Karnaugh
```
1. Agrupa CEROS  →  obtienes F'
2. Aplica De Morgan a F'  →  obtienes F en POS
```

### Vocabulario
```
IMPLICANTE PRIMO (IP):  grupo que no puede crecer más
IP ESENCIAL:            cubre al menos un 1 que ningún otro IP cubre
                        → es OBLIGATORIO tomarlo
```

### Hazards
```
Hay riesgo cuando dos unos ADYACENTES están cubiertos por grupos
DIFERENTES que no se traslapan.

SOLUCIÓN: agregar el término de consenso (un grupo redundante que
          cubra la frontera).
          
Ejemplo: F = AB + A'C  →  F = AB + A'C + BC  (BC elimina el hazard)
```

---

## 5. Circuitos combinacionales MSI

### Sumadores
```
SEMISUMADOR:     S = A ⊕ B
                 C = A · B

SUMADOR COMPLETO: S    = A ⊕ B ⊕ Cin
                  Cout = AB + A·Cin + B·Cin
                       = AB + (A⊕B)·Cin

SEMIRRESTADOR:   D  = A ⊕ B
                 Bo = A'·B

RESTADOR COMPLETO: D    = A ⊕ B ⊕ Bin
                   Bout = A'B + A'·Bin + B·Bin

ACARREO ANTICIPADO:
   Gi = Ai·Bi              (genera)
   Pi = Ai ⊕ Bi            (propaga)
   Ci+1 = Gi + Pi·Ci

SUMADOR/RESTADOR:  B pasa por XOR con M,  y  C0 = M
   M=0 → suma       M=1 → resta

BANDERAS:
   Z = (S3+S2+S1+S0)'      (cero)
   N = S_MSB               (negativo)
   C = C_out               (acarreo)
   V = C_n ⊕ C_{n−1}       (overflow)
```

### MUX / DEMUX / Decodificadores
```
MUX 2ⁿ:1     →  n líneas de selección, 1 salida
DEMUX 1:2ⁿ   →  n líneas de selección, 2ⁿ salidas
DECODIFICADOR n:2ⁿ → activa UNA de 2ⁿ salidas

MUX 4:1:  Y = S1'S0'·I0 + S1'S0·I1 + S1S0'·I2 + S1S0·I3

Un DECODIFICADOR con enable = un DEMUX (la entrada EN es el dato)

FUNCIONES CON MUX (método directo):
   n variables → MUX de 2ⁿ entradas
   Las variables van a la selección, la tabla de verdad a los datos

FUNCIONES CON MUX (método de reducción):
   n+1 variables → MUX de 2ⁿ entradas
   n variables a la selección, la última (D) a los datos:
      F=0,0 → conecta 0      F=0,1 → conecta D
      F=1,1 → conecta 1      F=1,0 → conecta D'
```

### Display 7 segmentos
```
        ── a ──
       │       │
       f       b
       │       │
        ── g ──
       │       │
       e       c
       │       │
        ── d ──   • dp

ÁNODO COMÚN  → enciende con 0 → usa 7447
CÁTODO COMÚN → enciende con 1 → usa 7448 o 4511

Códigos hex (cátodo común, orden dp-g-f-e-d-c-b-a):
   0=3F  1=06  2=5B  3=4F  4=66  5=6D  6=7D  7=07
   8=7F  9=6F  A=77  b=7C  C=39  d=5E  E=79  F=71
   
Resistencia por segmento: R = (VCC − 2V)/15mA ≈ 220-330 Ω
```

---

## 6. Familias lógicas

### Niveles y márgenes
```
NM_H = V_OH − V_IH        (margen de ruido en alto)
NM_L = V_IL − V_OL        (margen de ruido en bajo)

Margen crítico = el MENOR de los dos
```

| Parámetro | 74LS (TTL) | 74HC (CMOS 5V) |
|---|---|---|
| V_OH mín | 2.7 V | 4.4 V |
| V_OL máx | 0.5 V | 0.1 V |
| V_IH mín | 2.0 V | 3.5 V |
| V_IL máx | 0.8 V | 1.5 V |
| tPD | 9 ns | 8 ns |
| Fan-out | 20 | ~10 (por capacitancia) |

```
CMOS — regla 30/70:   V_IL ≈ 0.3·VCC     V_IH ≈ 0.7·VCC

FAN-OUT (TTL) = min( I_OL/I_IL , I_OH/I_IH )

POTENCIA CMOS:  P = C · V² · f     ← ¡el voltaje va al cuadrado!

f_max ≈ 1 / (2 × retardo_total)

Producto retardo-potencia: PDP = tPD × P   [pJ]
```

### Salidas especiales
```
COLECTOR ABIERTO:  necesita pull-up; varias salidas hacen AND cableado
   R_min = (VCC − V_OL)/I_OL_max
   R_max = (VCC − V_IH)/(n·I_IH + I_leak)
   Típico: 1 kΩ a 10 kΩ
   
TRES ESTADOS:  0, 1 y Z. Solo UNA salida habilitada a la vez.

SCHMITT TRIGGER: dos umbrales (histéresis). Limpia señales lentas
                 o ruidosas. Chip: 74HC14
```

### Interfaz de voltajes
```
5V → 3.3V:  divisor (1k + 2k), diodo + pull-up, o level shifter
3.3V → 5V:  directo si el destino es TTL o 74HCT (V_IH = 2.0 V)
            NO directo si el destino es 74HC (V_IH = 3.5 V)
```

---

## 7. Flip-flops

### Tablas características

| FF | Ecuación característica |
|---|---|
| **D** | `Q(t+1) = D` |
| **T** | `Q(t+1) = T ⊕ Q` |
| **JK** | `Q(t+1) = J·Q' + K'·Q` |
| **SR** | `Q(t+1) = S + R'·Q`  (con `S·R = 0`) |

### Tablas de excitación (para diseño)

| Q → Q⁺ | D | T | J K | S R |
|---|---|---|---|---|
| 0 → 0 | 0 | 0 | 0 X | 0 X |
| 0 → 1 | 1 | 1 | 1 X | 1 0 |
| 1 → 0 | 0 | 1 | X 1 | 0 1 |
| 1 → 1 | 1 | 0 | X 0 | X 0 |

```
D = Q(t+1)
T = Q ⊕ Q(t+1)
```

### JK — los 4 modos
```
J=0, K=0  →  RETIENE
J=0, K=1  →  RESET (Q=0)
J=1, K=0  →  SET (Q=1)
J=1, K=1  →  TOGGLE (Q=Q')
```

### Tiempos
```
ts  = setup time   (dato estable ANTES del flanco)
th  = hold time    (dato estable DESPUÉS del flanco)
tCO = clock-to-output

T_min = tCO + t_lógica_combinacional + ts
f_max = 1 / T_min

METAESTABILIDAD: si se viola setup/hold, la salida queda indefinida
SOLUCIÓN: sincronizador de 2 flip-flops para toda señal externa
```

### Entradas asíncronas
```
PRE' = 0  →  Q = 1 inmediatamente
CLR' = 0  →  Q = 0 inmediatamente
Ambas en 0 → PROHIBIDO

⚠️ SIEMPRE conéctalas a VCC (con 1kΩ en TTL) si no las usas
```

---

## 8. Contadores y registros

### Contador síncrono binario (con FF-T)
```
   T0 = 1
   T1 = Q0
   T2 = Q0·Q1
   T3 = Q0·Q1·Q2
   
REGLA: un bit se invierte cuando TODOS los bits menores están en 1
```

### Contador ascendente/descendente
```
   T_i (arriba) = Q0·Q1·...·Q_{i−1}
   T_i (abajo)  = Q0'·Q1'·...·Q_{i−1}'
   
   T_i = U·(producto de Q) + U'·(producto de Q')
```

### Contadores de módulo N
```
RESET ASÍNCRONO:  detecta el estado N y activa CLR'
                  CLR' = (bits en 1 del estado N)'
                  ⚠️ genera un estado fugaz
                  
RESET SÍNCRONO:   detecta el estado N−1 y activa la carga de 0
                  ✔ sin estados fugaces (74163)
```

### Registros de desplazamiento
```
SISO / SIPO / PISO / PIPO

ANILLO:    realimenta Q0 → SI.  Módulo = n.  Requiere inicialización.
JOHNSON:   realimenta Q0' → SI. Módulo = 2n. Solo cambia un bit.

<<1 = multiplicar por 2      >>1 = dividir entre 2
```

### Chips comunes

| Chip | Función |
|---|---|
| 7490 | Década asíncrona |
| 7493 | Binario 4 bits asíncrono |
| 74161 | Binario 4 bits, clear **asíncrono** |
| 74163 | Binario 4 bits, clear **síncrono** |
| 74192/193 | Década / binario up-down |
| 7495 | Registro de desplazamiento 4 bits |
| 74194 | Registro universal 4 bits |
| 4017 | Contador Johnson decodificado |

---

## 9. Máquinas de estado

```
MOORE:  salida = f(estado)           salida DENTRO del círculo
MEALY:  salida = f(estado, entrada)  salida SOBRE la flecha

Moore: más estados, salida síncrona, sin glitches
Mealy: menos estados, salida un ciclo antes, puede tener glitches
```

### Procedimiento de diseño (9 pasos)
```
1. Identificar entradas, salidas y qué debe recordar el sistema
2. DIAGRAMA DE ESTADOS
3. Tabla de estados (presente / siguiente / salida)
4. Minimizar estados (opcional)
5. Asignación de estados:  #FF = ⌈log₂(#estados)⌉
6. Tabla de transición con códigos binarios
7. Aplicar la tabla de EXCITACIÓN del flip-flop elegido
8. Simplificar con Karnaugh (usa los estados no usados como don't care)
9. Dibujar, verificar estados no usados y simular
```

### Asignación de estados
```
BINARIA:   mínimos flip-flops
GRAY:      menos glitches
ONE-HOT:   1 FF por estado; lógica mínima; ESTÁNDAR EN FPGA
```

---

## 10. Memorias

```
Organización:  N × M     (N localidades de M bits)

Localidades = 2^(líneas de dirección)
Capacidad total = N × M bits = (N × M)/8 bytes

Última dirección = N − 1  (en hex)

EXPANSIÓN DE ANCHO:    mismas direcciones y CS' a todos, datos concatenados
EXPANSIÓN DE CAPACIDAD: líneas bajas a todos, líneas altas al decodificador
```

### Señales de control

| CS' | OE' | WE' | Operación |
|---|---|---|---|
| 1 | X | X | Deshabilitado (alta Z) |
| 0 | 0 | 1 | Lectura |
| 0 | X | 0 | Escritura |

### Tipos

| Tipo | Volátil | Escribible | Uso |
|---|---|---|---|
| SRAM | Sí | Sí | Caché (6T/bit, rápida) |
| DRAM | Sí | Sí | RAM principal (1T1C, refresco) |
| ROM/PROM | No | No/1 vez | Firmware |
| EEPROM | No | Sí (byte) | Configuración |
| Flash | No | Sí (bloque) | Almacenamiento masivo |

---

## 11. VHDL — plantillas

### Estructura básica
```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity nombre is
    Port ( A, B : in  STD_LOGIC;
           Y    : out STD_LOGIC );
end nombre;

architecture rtl of nombre is
begin
    Y <= A and B;
end rtl;
```

### Combinacional
```vhdl
-- Concurrente
Y <= I0 when S = "00" else I1 when S = "01" else I2;

-- with/select
with S select
    Y <= I0 when "00", I1 when "01", I2 when others;

-- Proceso
process(A, B, S)          -- TODAS las entradas en la lista
begin
    Y <= '0';             -- valor por defecto (evita latches)
    case S is
        when "00"   => Y <= A;
        when others => Y <= B;
    end case;
end process;
```

### Secuencial
```vhdl
-- Reset ASÍNCRONO
process(clk, reset)
begin
    if reset = '1' then
        Q <= '0';
    elsif rising_edge(clk) then
        Q <= D;
    end if;
end process;

-- Reset SÍNCRONO
process(clk)
begin
    if rising_edge(clk) then
        if reset = '1' then  Q <= '0';
        else                 Q <= D;
        end if;
    end if;
end process;
```

### FSM (patrón de 3 procesos)
```vhdl
type estado_t is (S0, S1, S2);
signal actual, siguiente : estado_t;

-- 1. Registro de estado
process(clk, reset)
begin
    if reset = '1' then         actual <= S0;
    elsif rising_edge(clk) then actual <= siguiente;
    end if;
end process;

-- 2. Siguiente estado
process(actual, X)
begin
    siguiente <= actual;          -- ¡valor por defecto obligatorio!
    case actual is
        when S0 => if X='1' then siguiente <= S1; end if;
        when S1 => if X='0' then siguiente <= S2; end if;
        when S2 => siguiente <= S0;
    end case;
end process;

-- 3. Salida (Moore)
process(actual)
begin
    case actual is
        when S2     => Z <= '1';
        when others => Z <= '0';
    end case;
end process;
```

### Operadores
```
Lógicos:      and  or  not  nand  nor  xor  xnor
Relacionales: =  /=  <  <=  >  >=
Aritméticos:  +  -  *  /  mod  rem     (requieren numeric_std)
Concatenar:   &

Asignación de señal:  <=
Vectores:  std_logic_vector(7 downto 0)
Todo en cero:  (others => '0')
```

---

## 12. ADC / DAC

```
Niveles = 2ⁿ

                V_ref
RESOLUCIÓN = ──────────      (algunos fabricantes usan 2ⁿ)
               2ⁿ − 1
               
Error de cuantización = ± resolución/2 = ± ½ LSB

SNR ≈ 6.02·n + 1.76  [dB]

NYQUIST:  fs > 2 · f_max      (si no: ALIASING, irreversible)

               valor_decimal
DAC:  V_out = ─────────────── · V_ref
                    2ⁿ
                    
PWM:  D = t_alto/T          V_prom = D · V_alto
      Filtro:  f_c = 1/(2πRC),  con f_c ≈ f_PWM/100

ADC SAR: n ciclos, un comparador. El de los microcontroladores.
ADC FLASH: 1 ciclo, 2ⁿ−1 comparadores. El más rápido.

CALIBRACIÓN de 2 puntos:  V = m·código + b
   m = (V₂−V₁)/(cód₂−cód₁)      b = V₁ − m·cód₁
```

---

## 13. Fórmulas eléctricas útiles

```
LEY DE OHM:      V = I·R        I = V/R        R = V/I
POTENCIA:        P = V·I = I²·R = V²/R

DIVISOR DE VOLTAJE:   Vout = Vin · R2/(R1+R2)

SERIE:      R = R1 + R2                 (misma corriente)
PARALELO:   R = (R1·R2)/(R1+R2)         (mismo voltaje)

RESISTENCIA DE LED:   R = (V_fuente − V_LED)/I_LED
                        ≈ (5 − 2)/0.015 = 200 Ω  →  usa 220 Ω

RESISTENCIA DE BASE (BJT):
   I_B = 3 × I_C/β         R_B = (V_control − 0.7)/I_B

CONSTANTE DE TIEMPO:   τ = R·C
   1τ = 63.2 %   3τ = 95 %   5τ = 99.3 % (ya cargado)
   
   Vc(t) = V_final·(1 − e^(−t/RC))     carga
   Vc(t) = V_inicial·e^(−t/RC)         descarga

555 ASTABLE:
   t_alto = 0.693·(R1+R2)·C
   t_bajo = 0.693·R2·C
   f = 1.44/((R1 + 2·R2)·C)
   D = (R1+R2)/(R1+2·R2)

FRECUENCIA / PERIODO:   f = 1/T
```

---

## 14. Pinouts de los CI más usados

### Compuertas de 14 pines (pin 7 = GND, pin 14 = VCC)
```
7400 — Cuádruple NAND de 2 entradas
   1=1A  2=1B  3=1Y  4=2A  5=2B  6=2Y  7=GND
   8=3Y  9=3A  10=3B 11=4Y 12=4A 13=4B 14=VCC

7402 — Cuádruple NOR de 2 entradas  (⚠️ salidas en pines 1,4,10,13)
   1=1Y  2=1A  3=1B  4=2Y  5=2A  6=2B  7=GND
   8=3A  9=3B  10=3Y 11=4A 12=4B 13=4Y 14=VCC

7404 — Séxtuple inversor
   1=1A  2=1Y  3=2A  4=2Y  5=3A  6=3Y  7=GND
   8=4Y  9=4A  10=5Y 11=5A 12=6Y 13=6A 14=VCC

7408 (AND), 7432 (OR), 7486 (XOR) — mismo pinout que el 7400
```

### Secuenciales
```
7474 — Doble FF-D con preset y clear (flanco de SUBIDA)
   1=CLR1' 2=D1  3=CLK1 4=PRE1' 5=Q1  6=Q1'  7=GND
   8=Q2'   9=Q2  10=PRE2' 11=CLK2 12=D2 13=CLR2' 14=VCC

7476 — Doble FF-JK con preset y clear (16 pines)
   VCC = pin 5,  GND = pin 13   ⚠️ ¡NO son los pines habituales!
```

### MSI (16 pines: pin 8 = GND, pin 16 = VCC)
```
74138 — Decodificador 3:8, salidas activas en BAJO
   1=A  2=B  3=C  4=G2A' 5=G2B' 6=G1  7=Y7'  8=GND
   9=Y6' 10=Y5' 11=Y4' 12=Y3' 13=Y2' 14=Y1' 15=Y0' 16=VCC
   Habilitado si: G1=1, G2A'=0, G2B'=0

74151 — MUX 8:1
   1=D3 2=D2 3=D1 4=D0 5=Y 6=W' 7=E' 8=GND
   9=C 10=B 11=A 12=D7 13=D6 14=D5 15=D4 16=VCC
   (A = LSB de selección, C = MSB)

7483 — Sumador de 4 bits
   1=A4 2=S3 3=A3 4=B3 5=VCC 6=S2 7=B2 8=A2
   9=S1 10=A1 11=B1 12=GND 13=C0 14=C4 15=S4 16=B4
   ⚠️ VCC = pin 5, GND = pin 12

7485 — Comparador de 4 bits
   1=B3 2=A<Bin 3=A=Bin 4=A>Bin 5=A>Bout 6=A=Bout 7=A<Bout 8=GND
   9=B0 10=A0 11=B1 12=A1 13=A2 14=B2 15=A3 16=VCC
   Cascada: en el chip de bits BAJOS, A=Bin=1, los otros dos en 0

74163 — Contador binario 4 bits, clear SÍNCRONO
   1=CLR' 2=CLK 3=A 4=B 5=C 6=D 7=ENP 8=GND
   9=LOAD' 10=ENT 11=QD 12=QC 13=QB 14=QA 15=RCO 16=VCC

74193 — Contador up/down de 4 bits
   1=B 2=QB 3=QA 4=CPD 5=CPU 6=QC 7=QD 8=GND
   9=D 10=C 11=LOAD' 12=CO' 13=BO' 14=CLR 15=A 16=VCC

7447 — Decodificador BCD a 7 segmentos (ánodo común)
   1=B 2=C 3=LT' 4=BI'/RBO' 5=RBI' 6=D 7=A 8=GND
   9=e 10=d 11=c 12=b 13=a 14=g 15=f 16=VCC
```

### 555 (8 pines)
```
   1=GND  2=TRIG  3=OUT  4=RESET
   5=CTRL 6=THRESH 7=DISCH 8=VCC
   
   RESET (pin 4) → a VCC
   CTRL (pin 5) → a GND con un capacitor de 10 nF
```

---

## 15. Checklist de laboratorio

```
ANTES DE ENCENDER:
□ Todos los chips con la muesca hacia el mismo lado
□ Pin 7 (o el que corresponda) a GND en TODOS los chips
□ Pin 14 (o el que corresponda) a VCC en TODOS los chips
□ Capacitor de 100 nF junto a cada chip, entre VCC y GND
□ Ninguna entrada flotando
□ PRE' y CLR' de los flip-flops conectados a VCC si no se usan
□ Todas las tierras unidas
□ Ninguna salida conectada a otra salida
□ Resistencia en serie con cada LED

SI NO FUNCIONA (en este orden):
1. Mide 5 V entre VCC y GND de CADA chip
2. Verifica orientación de los chips
3. Mide cada entrada (¿2.4 V = flotando?)
4. Verifica continuidad de las tierras
5. Agrega/verifica capacitores de desacoplo
6. Toca los chips: ¿alguno se calienta? → apaga, hay un corto
7. Verifica la lógica compuerta por compuerta desde las entradas
8. Baja la frecuencia del reloj a 1 Hz
9. Sustituye el chip
```

---

## 16. Errores que más cuestan puntos en examen

```
1.  Columnas del mapa de Karnaugh en orden binario en vez de Gray
2.  Numerar mal los mintérminos (en 3 var. la fila es 0,1,3,2)
3.  Olvidar el envolvimiento de bordes y las 4 esquinas
4.  Grupos de 3, 5 o 6 casillas
5.  Leer los residuos de decimal→binario al revés
6.  Agrupar binario→hex de izquierda a derecha
7.  (A·B)' = A'·B'     ← ¡FALSO! Es A' + B'
8.  Confundir mintérmino con maxtérmino (la regla de complementar
    es INVERSA entre ellos)
9.  Extender un número negativo con ceros (va con el MSB repetido)
10. Confundir carry con overflow
11. Usar la tabla característica en vez de la de excitación al
    diseñar una FSM
12. Leer las entradas DESPUÉS del flanco en diagramas de tiempo
13. No verificar los estados no usados de un contador o FSM
14. Confundir V_OH (salida) con V_IH (entrada)
15. Olvidar que en Moore la salida aparece un ciclo después
```

---

## 17. Recursos

**Simuladores**

- **Logisim Evolution** — el mejor para aprender lógica digital
- **Digital (hneemann)** — alternativa moderna, muy rápida
- **Falstad Circuit Simulator** (falstad.com/circuit) — en el navegador
- **Proteus / Multisim** — con CI reales, lo que suelen pedir los profes
- **EDA Playground** (edaplayground.com) — VHDL/Verilog sin instalar

**Hojas de datos**

- alldatasheet.com · ti.com · onsemi.com

**Libros de referencia**

- Tocci, *Sistemas Digitales: Principios y Aplicaciones* — **el más usado en TecNM**
- Floyd, *Fundamentos de Sistemas Digitales* — muy didáctico
- Mano, *Diseño Digital* — el más riguroso, bueno para FSM
- Wakerly, *Diseño Digital: Principios y Prácticas* — el más completo

---

**Fin de la guía.** Vuelve al [índice](README.md).
