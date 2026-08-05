# Módulo 14 — Problemas resueltos

> **Cómo usar este archivo:** resuelve primero, compara después. Si ves la solución
> antes de intentarlo, no aprendes nada.
>
> **Cobertura:** están resueltos **completos** todos los ejercicios de los módulos 01,
> 02 y 03 (los más mecánicos y donde más ayuda ver el procedimiento), una selección
> de los ejercicios clave de los módulos 04 a 12, y tres exámenes tipo con solución.
> Los ejercicios no resueltos aquí tienen su método completo explicado en el módulo
> correspondiente; si te atoras en alguno, pídemelo.

---

## Índice
- [Módulo 01 — Sistemas numéricos](#módulo-01--sistemas-numéricos) (23 ejercicios)
- [Módulo 02 — Álgebra booleana](#módulo-02--álgebra-booleana) (18 ejercicios)
- [Módulo 03 — Karnaugh](#módulo-03--karnaugh) (15 ejercicios)
- [Módulos 04–12 — Selección](#módulos-0412--selección)
- [Exámenes tipo](#exámenes-tipo)

---

# Módulo 01 — Sistemas numéricos

### 1. Convertir a decimal

**(a) `11001010₂`**
```
Pesos:  128  64  32  16   8   4   2   1
Bits:     1   1   0   0   1   0   1   0
         128 +64 + 0 + 0 + 8 + 0 + 2 + 0 = 202₁₀
```

**(b) `1F4₁₆`**
```
1 × 16² + F × 16¹ + 4 × 16⁰
= 1×256 + 15×16 + 4×1
= 256 + 240 + 4 = 500₁₀
```

**(c) `357₈`**
```
3 × 8² + 5 × 8¹ + 7 × 8⁰
= 3×64 + 5×8 + 7
= 192 + 40 + 7 = 239₁₀
```

---

### 2. Convertir `203₁₀`

**(a) Binario** (método de restas):
```
¿128 ≤ 203? SÍ → 1,  203−128 = 75
¿ 64 ≤  75? SÍ → 1,   75−64  = 11
¿ 32 ≤  11? NO → 0
¿ 16 ≤  11? NO → 0
¿  8 ≤  11? SÍ → 1,   11−8   =  3
¿  4 ≤   3? NO → 0
¿  2 ≤   3? SÍ → 1,    3−2   =  1
¿  1 ≤   1? SÍ → 1,    1−1   =  0 ✔

203₁₀ = 11001011₂
```

**(b) Octal** (agrupando de 3 en 3 desde la derecha):
```
11001011 → 011 001 011 → 3 1 3 = 313₈
```

**(c) Hexadecimal** (agrupando de 4 en 4):
```
11001011 → 1100 1011 → C B = CB₁₆
```

**Verificación:** `C×16 + B = 12×16 + 11 = 192 + 11 = 203` ✔

---

### 3. `10110111011₂` a hex y octal

```
HEX — agrupar de 4 en 4 DESDE LA DERECHA:
   101 1011 1011
   → rellenar el grupo incompleto con ceros a la IZQUIERDA:
   0101 1011 1011
   →  5    B    B
   
   = 5BB₁₆

OCTAL — agrupar de 3 en 3 desde la derecha:
   10 110 111 011
   → 010 110 111 011
   →  2   6   7   3
   
   = 2673₈

Verificación cruzada:
   5BB₁₆ = 5×256 + 11×16 + 11 = 1280 + 176 + 11 = 1467
   2673₈ = 2×512 + 6×64 + 7×8 + 3 = 1024 + 384 + 56 + 3 = 1467  ✔
```

---

### 4. Fracciones a binario

**(a) `0.375₁₀`**
```
0.375 × 2 = 0.75  → 0
0.75  × 2 = 1.50  → 1
0.50  × 2 = 1.00  → 1
0.00  → terminó

Se lee de ARRIBA HACIA ABAJO:  0.011₂

Verificación: 0×0.5 + 1×0.25 + 1×0.125 = 0.375  ✔
```

**(b) `0.7₁₀`** (4 bits fraccionarios)
```
0.7 × 2 = 1.4  → 1
0.4 × 2 = 0.8  → 0
0.8 × 2 = 1.6  → 1
0.6 × 2 = 1.2  → 1
0.2 × 2 = 0.4  → (continúa infinitamente)

0.7₁₀ ≈ 0.1011₂

Verificación: 0.5 + 0 + 0.125 + 0.0625 = 0.6875
Error: 0.7 − 0.6875 = 0.0125  (limitación de 4 bits)
```

---

### 5. `1101.011₂` a decimal
```
Parte entera:  1×8 + 1×4 + 0×2 + 1×1 = 13
Parte fracc.:  0×0.5 + 1×0.25 + 1×0.125 = 0.375

= 13.375₁₀
```

---

### 6. Suma `10110₂ + 1101₂`
```
Acarreos:  1 1 1
           1 0 1 1 0     (22)
        +  0 1 1 0 1     (13)
        ───────────
        1 0 0 0 1 1      (35)

Verificación: 22 + 13 = 35  ✔
```

---

### 7. Resta `110010₂ − 10111₂`
```
   1 1 0 0 1 0     (50)
 − 0 1 0 1 1 1     (23)
 ─────────────
   0 1 1 0 1 1     (27)

Columna por columna (de derecha a izquierda):
  Col 0: 0−1 → pide prestado. Las columnas 1,2 son 0, así que el préstamo
         viene de la columna 3. Resultado: 10−1 = 1
  Col 1: (ahora 1) 1−1 = 0... 
  
Más simple: verificar en decimal. 50 − 23 = 27 = 011011₂  ✔
```

---

### 8. Multiplicar `1101₂ × 101₂`
```
        1 1 0 1      (13)
      ×   1 0 1      ( 5)
      ───────────
        1 1 0 1      ← ×1
      0 0 0 0        ← ×0, desplazado
    1 1 0 1          ← ×1, desplazado 2
    ─────────────
    1 0 0 0 0 0 1    (65)

Verificación: 13 × 5 = 65  ✔
```

---

### 9. Suma en hexadecimal `3A7₁₆ + 2F8₁₆`
```
Columna por columna, recordando que se lleva cuando pasa de 15 (F):

  Col 0:  7 + 8 = 15 = F,  sin acarreo      →  F
  Col 1:  A + F = 10 + 15 = 25
          25 − 16 = 9,  llevo 1             →  9
  Col 2:  3 + 2 + 1(acarreo) = 6            →  6

  3A7 + 2F8 = 69F₁₆

Verificación:
  3A7₁₆ = 3×256 + 10×16 + 7 = 768 + 160 + 7 = 935
  2F8₁₆ = 2×256 + 15×16 + 8 = 512 + 240 + 8 = 760
  935 + 760 = 1695
  69F₁₆ = 6×256 + 9×16 + 15 = 1536 + 144 + 15 = 1695  ✔
```

---

### 10. Complemento a 2 de 8 bits

**(a) −45**
```
+45 = 00101101
Invertir: 11010010
Sumar 1:  11010011

−45 = 11010011₂

Verificación con pesos (MSB negativo):
  −128 + 64 + 0 + 16 + 0 + 0 + 2 + 1 = −128 + 83 = −45  ✔
```

**(b) −128**
```
+128 NO cabe en 8 bits con signo (el máximo positivo es +127).
Pero −128 SÍ existe: es el mínimo del rango.

−128 = 10000000₂

Verificación: −128 + 0 = −128  ✔

Curiosidad: si aplicas el complemento a 2 a 10000000 obtienes
10000000 de nuevo. Es el único número que es su propio complemento
(y por eso −(−128) provoca overflow).
```

**(c) −1**
```
+1 = 00000001
Invertir: 11111110
Sumar 1:  11111111

−1 = 11111111₂

(Regla: en complemento a 2, todos unos = −1, en cualquier cantidad de bits)
```

---

### 11. ¿Qué representa `11010110₂` en 8 bits con signo?
```
MSB = 1 → es negativo.

Método del peso negativo:
  −128 + 64 + 0 + 16 + 0 + 4 + 2 + 0
  = −128 + 86 = −42

Método alternativo (complemento a 2 de vuelta):
  11010110 → invertir → 00101001 → +1 → 00101010 = 42
  → el original es −42  ✔
```

---

### 12. `35 − 62` en complemento a 2 de 8 bits
```
Paso 1 — Representar +35:
   35 = 00100011

Paso 2 — Representar −62:
   62 = 00111110
   invertir: 11000001
   sumar 1:  11000010
   −62 = 11000010

Paso 3 — Sumar:
        1 1        ← acarreos
      0 0 1 0 0 0 1 1    (+35)
    + 1 1 0 0 0 0 1 0    (−62)
    ─────────────────
      1 1 1 0 0 1 0 1

Paso 4 — Interpretar el resultado:
   MSB = 1 → negativo
   11100101 → invertir → 00011010 → +1 → 00011011 = 27
   → el resultado es −27

Verificación: 35 − 62 = −27  ✔

Paso 5 — ¿Overflow?
   positivo + negativo → NUNCA hay overflow  ✔
```

---

### 13. `0110 + 0101` en 4 bits, ¿overflow?
```
      0 1 1 0    (+6)
    + 0 1 0 1    (+5)
    ─────────
      1 0 1 1    → interpretado como C2 = −5   ✘ ¡MAL! 6+5 = 11, no −5

REGLA 1 (por signos):
   positivo + positivo = negativo  →  ¡OVERFLOW!  ✔

REGLA 2 (por acarreos):
      Acarreos: 1 1 0 0
                  0 1 1 0
                + 0 1 0 1
                ─────────
              (0) 1 0 1 1
              
   Acarreo que ENTRA al MSB (col 3) = 1
   Acarreo que SALE del MSB         = 0
   V = 1 ⊕ 0 = 1  →  ¡OVERFLOW!  ✔  (coinciden ambas reglas)

Explicación: +11 no cabe en 4 bits con signo (rango: −8 a +7).
```

---

### 14. Rango de 12 bits con signo
```
Rango = de −2^(n−1)  a  +2^(n−1) − 1
      = de −2¹¹      a  +2¹¹ − 1
      = de −2048     a  +2047

Total: 4096 valores distintos (= 2¹²)  ✔
```

---

### 15. `759₁₀` en BCD y binario puro
```
BCD (cada dígito por separado en 4 bits):
   7 = 0111
   5 = 0101
   9 = 1001
   → 0111 0101 1001    (12 bits)

BINARIO PURO:
   759 = 1011110111    (10 bits)
   Verificación: 512+128+64+32+16+4+2+1 = 759 ✔

BCD usa 12 bits, binario puro usa 10.
BCD desperdicia 2 bits (17 % más) porque solo usa 10 de las 16
combinaciones posibles de cada nibble.
```

---

### 16. Suma en BCD `48 + 37`
```
Dígito de UNIDADES:  8 + 7
      1000  (8)
    + 0111  (7)
    ──────
      1111  = 15 > 9  →  INVÁLIDO, hay que corregir
    + 0110  (sumar 6)
    ──────
    1 0101  →  acarreo = 1,  dígito = 0101 = 5

Dígito de DECENAS:  4 + 3 + 1(acarreo)
      0100  (4)
    + 0011  (3)
    + 0001  (acarreo)
    ──────
      1000  = 8 ≤ 9  →  válido, sin corrección

RESULTADO: 1000 0101 = "85" en BCD  ✔
Verificación: 48 + 37 = 85  ✔
```

---

### 17. `1011010₂` a código Gray
```
El MSB se copia. Cada bit siguiente = XOR del bit binario actual
con el bit binario anterior.

Binario:  1  0  1  1  0  1  0

G6 = B6                = 1
G5 = B6 ⊕ B5 = 1 ⊕ 0 = 1
G4 = B5 ⊕ B4 = 0 ⊕ 1 = 1
G3 = B4 ⊕ B3 = 1 ⊕ 1 = 0
G2 = B3 ⊕ B2 = 1 ⊕ 0 = 1
G1 = B2 ⊕ B1 = 0 ⊕ 1 = 1
G0 = B1 ⊕ B0 = 1 ⊕ 0 = 1

Gray: 1110111
```

---

### 18. Gray `1101101` a binario
```
El MSB se copia. Cada bit siguiente = XOR del bit GRAY actual
con el bit BINARIO ya calculado.

Gray:  1  1  0  1  1  0  1

B6 = G6                = 1
B5 = B6 ⊕ G5 = 1 ⊕ 1 = 0
B4 = B5 ⊕ G4 = 0 ⊕ 0 = 0
B3 = B4 ⊕ G3 = 0 ⊕ 1 = 1
B2 = B3 ⊕ G2 = 1 ⊕ 1 = 0
B1 = B2 ⊕ G1 = 0 ⊕ 0 = 0
B0 = B1 ⊕ G0 = 0 ⊕ 1 = 1

Binario: 1001001 = 73₁₀
```

---

### 19. "Mec5" en ASCII
```
'M' = 77  = 0x4D = 0100 1101
'e' = 101 = 0x65 = 0110 0101
'c' = 99  = 0x63 = 0110 0011
'5' = 53  = 0x35 = 0011 0101

HEX:     4D 65 63 35
BINARIO: 01001101 01100101 01100011 00110101
```

---

### 20. Bit de paridad PAR para `0110110`
```
Contar unos: 0,1,1,0,1,1,0 → hay CUATRO unos (par)

Para paridad PAR, el total debe quedar par.
Ya es par → el bit de paridad = 0

Trama completa: 0110110 0   (o 0 0110110, según la convención de posición)

Verificación con XOR:
  0⊕1⊕1⊕0⊕1⊕1⊕0 = 0  →  P = 0  ✔
```

---

### 21. Encoder absoluto de 10 bits
```
(a) Posiciones distintas:
    2¹⁰ = 1024 posiciones

(b) Resolución angular:
    360° / 1024 = 0.3516° por posición
    (≈ 21.1 minutos de arco)

(c) ¿Por qué Gray y no binario?
    En binario, la transición de 0111111111 a 1000000000 requiere que
    los 10 bits cambien SIMULTÁNEAMENTE. Físicamente, los sensores
    ópticos no conmutan exactamente al mismo tiempo (hay tolerancias
    mecánicas de micrómetros). Durante ese instante podrías leer
    cualquier valor intermedio, por ejemplo 1111111111 (=1023) o
    0000000000 (=0). El sistema de control interpretaría un salto
    instantáneo del eje, y en un lazo de control eso genera una
    corrección violenta que puede dañar el mecanismo.
    
    Con Gray, entre posiciones consecutivas solo cambia UN bit.
    En el peor caso, lees la posición anterior o la siguiente:
    un error de 1 LSB, no de 1023.  ✔
```

---

### 22. Bus de direcciones de 16 bits
```
(a) Localidades direccionables:
    2¹⁶ = 65 536 localidades

(b) Si cada localidad es 1 byte:
    65 536 bytes = 65 536/1024 = 64 KB

(c) Última dirección:
    65 535 = 1111 1111 1111 1111₂ = FFFF₁₆
    
    Rango completo: 0000H a FFFFH
```

---

### 23. Temperaturas de −40 °C a +125 °C con resolución 0.5 °C
```
Paso 1 — Rango total:
    125 − (−40) = 165 °C

Paso 2 — Número de niveles necesarios:
    165 / 0.5 = 330 niveles
    (+1 si cuentas ambos extremos: 331)

Paso 3 — Bits:
    2⁸ = 256  < 331   ✘ no alcanza
    2⁹ = 512  ≥ 331   ✔ alcanza
    
    → se necesitan 9 bits como mínimo.

Nota práctica: en un sistema real usarías 10 o 12 bits (los ADC vienen
en esas resoluciones) y guardarías el dato en 16 bits, con signo si
manejas el valor de temperatura directamente.
```

---

# Módulo 02 — Álgebra booleana

### 1. Tabla de `F = A·B' + A'·C`

| A | B | C | B' | AB' | A' | A'C | **F** |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | **1** |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 1 | 1 | **1** |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 | **1** |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | **1** |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

`F = Σm(1, 3, 4, 5)`

---

### 2. Tabla de `F = (A ⊕ B)·(B + C')`

| A | B | C | A⊕B | C' | B+C' | **F** |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | **1** |
| 0 | 1 | 1 | 1 | 0 | 1 | **1** |
| 1 | 0 | 0 | 1 | 1 | 1 | **1** |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 | 0 |

`F = Σm(2, 3, 4)`

---

### 3. Circuito de 4 entradas
```
(a) Renglones de la tabla: 2⁴ = 16

(b) Funciones distintas de 4 variables:
    Cada renglón puede tener salida 0 o 1, y hay 16 renglones.
    Número de funciones = 2^16 = 65 536
    
    (Fórmula general: con n variables hay 2^(2ⁿ) funciones distintas.
     Con 2 variables: 2⁴ = 16 funciones. Con 3: 2⁸ = 256.)
```

---

### 4. Demostrar `A(A' + B) = AB`

| A | B | A' | A'+B | **A(A'+B)** | **AB** |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | **0** | **0** ✔ |
| 0 | 1 | 1 | 1 | **0** | **0** ✔ |
| 1 | 0 | 0 | 0 | **0** | **0** ✔ |
| 1 | 1 | 0 | 1 | **1** | **1** ✔ |

Las dos columnas coinciden en los 4 renglones → identidad demostrada.

**Demostración algebraica:**
```
A(A' + B) = A·A' + A·B      (distributiva)
          = 0 + A·B         (complemento: A·A' = 0)
          = AB              ✔
```

---

### 5. Simplificar `F = AB'C + ABC + A'BC`
```
F = AB'C + ABC + A'BC
  = AC(B' + B) + A'BC        factorizando AC en los dos primeros
  = AC(1) + A'BC
  = AC + A'BC
  = C(A + A'B)               factorizando C
  = C(A + B)                 absorción 2:  A + A'B = A + B
  = AC + BC                  ✔
  
Verificación: F = Σm(3, 5, 7)
  m3 = 011 → A'BC ✔    m5 = 101 → AB'C ✔    m7 = 111 → ABC ✔
  
  AC + BC:  vale 1 cuando (A=1 y C=1) o (B=1 y C=1)
     m3(011): A=0,B=1,C=1 → BC=1 ✔
     m5(101): A=1,B=0,C=1 → AC=1 ✔
     m7(111): ambos ✔
     m1(001): A=0,B=0,C=1 → ninguno ✔ (F=0, correcto)
```

---

### 6. Simplificar `F = (A + B)(A + B')(A' + C)`
```
Primero los dos primeros factores:
  (A + B)(A + B') = A + B·B'        (segunda distributiva: A + XY = (A+X)(A+Y))
                  = A + 0
                  = A

Entonces:
  F = A(A' + C)
    = A·A' + A·C
    = 0 + AC
    = AC     ✔
```

---

### 7. Simplificar `F = A'B'C' + A'B'C + AB'C' + AB'C + ABC`
```
Agrupando los primeros dos:
  A'B'(C' + C) = A'B'

Agrupando el tercero y cuarto:
  AB'(C' + C) = AB'

F = A'B' + AB' + ABC
  = B'(A' + A) + ABC
  = B' + ABC
  = B' + AC              absorción 2:  B' + B·(AC) = B' + AC
  
  (Detalle: ABC = B·(AC), y B' + B·X = B' + X)

F = B' + AC     ✔

Verificación: F = Σm(0,1,4,5,7)
  B' + AC vale 1 cuando B=0, o cuando A=1 y C=1
     m0(000): B=0 ✔    m1(001): B=0 ✔
     m4(100): B=0 ✔    m5(101): B=0 ✔
     m7(111): A=1,C=1 ✔
     m2(010): B=1, A=0 → 0 ✔ (correcto, no está en la lista)
     m6(110): B=1, A=1, C=0 → AC=0 → 0 ✔
```

---

### 8. Teorema del consenso — forma dual
```
Forma original:  AB + A'C + BC = AB + A'C

Forma DUAL (intercambiando · ↔ + ):
   (A + B)(A' + C)(B + C) = (A + B)(A' + C)

Demostración:
  (A+B)(A'+C)(B+C)
  
  Primero (A+B)(A'+C):
     = A·A' + A·C + B·A' + B·C
     = 0 + AC + A'B + BC
     = AC + A'B + BC
     = AC + A'B              ← por el teorema del consenso original
                               (con las variables A, C, B en el rol adecuado)
  
  Ahora multiplicando por (B+C):
     (AC + A'B)(B + C)
     = ACB + ACC + A'BB + A'BC
     = ABC + AC + A'B + A'BC       (CC=C, BB=B)
     = AC(B + 1) + A'B(1 + C)
     = AC + A'B
     
  Y AC + A'B = (A+B)(A'+C)  ✔  (se comprueba expandiendo)
  
  Por lo tanto (A+B)(A'+C)(B+C) = (A+B)(A'+C)  ✔
```

---

### 9. De Morgan a `F = (AB + C'D)'`
```
F = (AB + C'D)'
  = (AB)' · (C'D)'          De Morgan sobre la suma
  = (A' + B') · (C'' + D')  De Morgan sobre cada producto
  = (A' + B')(C + D')       involución: C'' = C
  
F = (A' + B')(C + D')   ✔
```

---

### 10. De Morgan a `F = ((A + B')(C' + D))'`
```
F = ((A + B')(C' + D))'
  = (A + B')' + (C' + D)'      De Morgan sobre el producto
  = (A'·B'') + (C''·D')        De Morgan sobre cada suma
  = A'B + CD'                  involución
  
F = A'B + CD'   ✔
```

---

### 11. `F = A'B + AB'` usando solo NOR
```
F = A'B + AB' = A ⊕ B

Estrategia: expresar todo en términos de NOR.

Recordando las construcciones con NOR:
   NOT(A)   = NOR(A, A)
   OR(A,B)  = NOT(NOR(A,B)) = NOR(NOR(A,B), NOR(A,B))
   AND(A,B) = NOR(A', B')

Desarrollo:
   F = A'B + AB'
   
   Aplicando De Morgan a cada producto:
   A'B  = (A + B')'      →  NOR(A, B')
   AB'  = (A' + B)'      →  NOR(A', B)
   
   Y la suma:
   F = NOR(A,B') + NOR(A',B) = NOR( NOR(NOR(A,B'), NOR(A',B)), same )
   
Implementación con 5 NOR:
   N1 = NOR(A, A) = A'
   N2 = NOR(B, B) = B'
   N3 = NOR(A, N2) = (A + B')' = A'B
   N4 = NOR(N1, B) = (A' + B)' = AB'
   N5 = NOR(N3, N4) = (A'B + AB')' = F'
   N6 = NOR(N5, N5) = F          ← se necesita un inversor final
   
Total: 6 compuertas NOR (un chip 7402 tiene 4; necesitas 2 chips)
```

---

### 12. `F(A,B,C) = Σm(0, 2, 5, 7)`

**(a) SOP canónica:**
```
m0 = A'B'C'
m2 = A'BC'
m5 = AB'C
m7 = ABC

F = A'B'C' + A'BC' + AB'C + ABC
```

**(b) POS canónica** (los índices que faltan: 1, 3, 4, 6):
```
M1 = A + B + C'
M3 = A + B' + C'
M4 = A' + B + C
M6 = A' + B' + C

F = (A+B+C')(A+B'+C')(A'+B+C)(A'+B'+C)
```

**(c) Tabla de verdad:**

| # | A | B | C | F |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | **1** |
| 1 | 0 | 0 | 1 | 0 |
| 2 | 0 | 1 | 0 | **1** |
| 3 | 0 | 1 | 1 | 0 |
| 4 | 1 | 0 | 0 | 0 |
| 5 | 1 | 0 | 1 | **1** |
| 6 | 1 | 1 | 0 | 0 |
| 7 | 1 | 1 | 1 | **1** |

**Extra — simplificación (usando Karnaugh):**
```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  1  │  0  │  0  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  1  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
       
Grupos: (m0,m2) → A'C'      (m5,m7) → AC

F = A'C' + AC = (A ⊕ C)'   ← ¡es un XNOR entre A y C!
```

---

### 13. `F = 1` para ABCD = 0011, 0110, 1001, 1100, 1111
```
Convertir cada combinación a su índice decimal:
   0011 = 3
   0110 = 6
   1001 = 9
   1100 = 12
   1111 = 15

F(A,B,C,D) = Σm(3, 6, 9, 12, 15)

SOP canónica:
F = A'B'CD + A'BCD' + AB'C'D + ABC'D' + ABCD
```

---

### 14. Si `F(A,B,C) = ΠM(1, 3, 4)`, ¿cuál es `F'` en Σm?
```
F = ΠM(1,3,4)  significa que F = 0 en los renglones 1, 3 y 4.
                Por lo tanto F = 1 en los renglones 0, 2, 5, 6, 7.
                
F  = Σm(0, 2, 5, 6, 7)

F' es el complemento: vale 1 donde F vale 0.

F' = Σm(1, 3, 4)     ✔

(Regla general: F = ΠM(S)  ⟺  F' = Σm(S) )
```

---

### 15. `F = A'B + AC` con solo NAND
```
Paso 1 — Doble negación:
   F = ((A'B + AC)')'

Paso 2 — De Morgan:
   F = ((A'B)' · (AC)')'

Paso 3 — Identificar las NAND:
   N1 = NAND(A, A) = A'
   N2 = NAND(N1, B) = (A'B)'
   N3 = NAND(A, C) = (AC)'
   F  = NAND(N2, N3) = ((A'B)'·(AC)')' = A'B + AC   ✔

Total: 4 NAND de 2 entradas  →  UN chip 7400 (que tiene 4)  ✔

Diagrama:
        ┌──────┐
   A ─┬─┤ NAND ├o─── A' ──┐
      │ │      │           │  ┌──────┐
      ├─┤      │           └──┤ NAND ├o── N2 ──┐
      │ └──────┘   B ─────────┤      │          │
      │                       └──────┘          │  ┌──────┐
      │ ┌──────┐                                ├──┤ NAND ├o── F
      └─┤ NAND ├o───────────── N3 ──────────────┘  │      │
   C ───┤      │                                    └──────┘
        └──────┘
```

---

### 16. La misma función con solo NOR
```
F = A'B + AC

Paso 1 — Expresar en POS. Primero la tabla de verdad:
   F = Σm(2, 3, 5, 7)
   
   Karnaugh:
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  0  │  1  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  1  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
   
   Agrupando CEROS: (m0,m1,m4) ... 
   Ceros: m0(000), m1(001), m4(100), m6(110)
   
   G1: m0,m1 → A'B'      G2: m0,m4 → B'C'      G3: m4,m6 → AC'
   
   F' = A'B' + B'C' + AC'
   F = (F')' = (A+B)(B+C)(A'+C)      ← POS

Paso 2 — Doble negación y De Morgan:
   F = (((A+B)(B+C)(A'+C))')'
     = ((A+B)' + (B+C)' + (A'+C)')'
     
   Cada (X+Y)' es un NOR:
   N1 = NOR(A,A) = A'
   N2 = NOR(A,B)
   N3 = NOR(B,C)
   N4 = NOR(N1,C)
   F  = NOR(N2, N3, N4)      ← NOR de 3 entradas
   
Total: 5 NOR (una de 3 entradas). Con 7402 (NOR de 2 entradas)
necesitarías descomponer la de 3 entradas: 6 compuertas.
```

---

### 17. Diseño de la alarma de auto
```
ENUNCIADO: "Suena si el motor está encendido Y (la puerta está abierta
O el cinturón está desabrochado), pero nunca suena si el freno de mano
está puesto."

PASO 1 — Definir variables:
   M = motor encendido (1 = encendido)
   P = puerta abierta (1 = abierta)
   C = cinturón desabrochado (1 = desabrochado)
   F = freno de mano puesto (1 = puesto)
   A = alarma (1 = suena)

PASO 2 — Ecuación directa del enunciado:
   A = M · (P + C) · F'

PASO 3 — Verificar con casos:
   M=1, P=1, C=0, F=0  →  1·(1+0)·1 = 1  ✔ suena
   M=1, P=1, C=0, F=1  →  1·1·0 = 0      ✔ freno puesto, no suena
   M=0, P=1, C=1, F=0  →  0·...  = 0     ✔ motor apagado, no suena

PASO 4 — Forma SOP:
   A = M·P·F' + M·C·F'

PASO 5 — Implementación con NAND:
   A = ((MPF')' · (MCF')')'
   
   N1 = NAND(F,F) = F'
   N2 = NAND(M,P,N1) = (MPF')'      ← NAND de 3 entradas (74LS10)
   N3 = NAND(M,C,N1) = (MCF')'
   A  = NAND(N2, N3)
   
   Chips: 1× 74LS10 (3 NAND de 3 entradas) + 1× 7400 para N1 y la final
   
   Alternativa más económica implementando A = M·(P+C)·F' directamente:
   1× 7432 (OR), 1× 7404 (NOT), 1× 74LS11 (AND de 3 entradas) = 3 chips
```

---

### 18. Generador de paridad de 3 bits
```
Salida = 1 si la cantidad de unos es IMPAR.

Tabla de verdad:
   A B C │ #unos │ P
   ------|-------|---
   0 0 0 │   0   │ 0
   0 0 1 │   1   │ 1
   0 1 0 │   1   │ 1
   0 1 1 │   2   │ 0
   1 0 0 │   1   │ 1
   1 0 1 │   2   │ 0
   1 1 0 │   2   │ 0
   1 1 1 │   3   │ 1

P = Σm(1, 2, 4, 7)

Mapa de Karnaugh:
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  0  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  0  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
       
   ← PATRÓN DE AJEDREZ: no se puede agrupar nada.
     Esa es la firma inconfundible del XOR.

P = A'B'C + A'BC' + AB'C' + ABC
  = A'(B'C + BC') + A(B'C' + BC)
  = A'(B ⊕ C) + A(B ⊕ C)'
  = A ⊕ (B ⊕ C)
  
P = A ⊕ B ⊕ C     ✔

IMPLEMENTACIÓN: dos compuertas XOR encadenadas (un solo 7486, que tiene 4).
```

---

# Módulo 03 — Karnaugh

### 1. `F(A,B,C) = Σm(0, 2, 4, 5, 6)`
```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  1  │  0  │  0  │  1  │   m0, m2
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  1  │  0  │  1  │   m4, m5, m6
       └─────┴─────┴─────┴─────┘

Grupos:
  G1: m0, m2, m4, m6 (columnas 00 y 10, ambas filas — se envuelven)
      A cambia → elimina;  B cambia → elimina;  C=0 → C'
      → C'
      
  G2: m4, m5 (fila A=1, columnas 00 y 01)
      A=1 → A;  B=0 → B';  C cambia → elimina
      → AB'

F = C' + AB'
```

---

### 2. `F(A,B,C) = Σm(1, 2, 3, 4, 5)`
```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  1  │  1  │   m1, m3, m2
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  1  │  0  │  0  │   m4, m5
       └─────┴─────┴─────┴─────┘

Grupos:
  G1: m1, m3 (fila A=0, columnas 01 y 11) → A'C
  G2: m2, m3 (fila A=0, columnas 11 y 10) → A'B
  G3: m1, m5 (columna 01, ambas filas)    → B'C
  G4: m4, m5 (fila A=1, columnas 00 y 01) → AB'

Cobertura mínima: necesitamos cubrir m1,m2,m3,m4,m5
  m2 → solo G2 lo cubre → G2 ESENCIAL (cubre m2, m3)
  m4 → solo G4 lo cubre → G4 ESENCIAL (cubre m4, m5)
  Falta m1 → lo cubren G1 o G3, cualquiera sirve

F = A'B + AB' + A'C      (una solución)
o  F = A'B + AB' + B'C   (otra, igual de mínima)

Ambas tienen 3 términos de 2 literales. Las dos son correctas.
```

---

### 3. `F(A,B,C) = Σm(0,1,2,3,4,5,6,7)`
```
Todos los mintérminos son 1 → todo el mapa está lleno de unos.

              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  1  │  1  │  1  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  1  │  1  │  1  │
       └─────┴─────┴─────┴─────┘

Un solo grupo de 8 = todo el mapa.
Las tres variables cambian → las tres se eliminan.

F = 1     ✔  (la función es constante; no necesita ni un cable)
```

---

### 4. `F(A,B,C,D) = Σm(0, 2, 5, 7, 8, 10, 13, 15)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  0   │  0   │  1   │   m0, m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  0   │   m5, m7
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  1   │  1   │  0   │   m13, m15
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  0   │  0   │  1   │   m8, m10
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: m0, m2, m8, m10 (LAS CUATRO ESQUINAS)
      A cambia, B=0, C cambia, D=0  →  B'D'
      
  G2: m5, m7, m13, m15 (columnas 01 y 11, filas 01 y 11)
      A cambia, B=1, C cambia, D=1  →  BD

F = B'D' + BD = (B ⊕ D)'     ← ¡es un XNOR entre B y D!
```

---

### 5. `F(A,B,C,D) = Σm(1, 3, 5, 7, 9, 11, 13, 15)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  1   │  1   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  1   │  1   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  1   │  1   │  0   │
         └──────┴──────┴──────┴──────┘

Un solo grupo de 8: las dos columnas centrales completas.
   A cambia, B cambia, C cambia, D = 1 en todas
   
F = D

¿Qué se observa? Los mintérminos 1,3,5,...,15 son todos los IMPARES.
Un número binario es impar ⟺ su LSB (D) es 1.  ✔ Tiene sentido.
```

---

### 6. `F(A,B,C,D) = Σm(0, 2, 8, 10)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  0   │  0   │  1   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  0   │  0   │  1   │
         └──────┴──────┴──────┴──────┘

Las CUATRO ESQUINAS forman un grupo de 4:
   A cambia (0 y 1) → elimina
   B = 0 en todas   → B'
   C cambia         → elimina
   D = 0 en todas   → D'

F = B'D'
```

---

### 7. `F(A,B,C,D) = Σm(4,5,6,7,8,9,10,11,12,13,14,15)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  1   │  1   │  1   │  1   │   m4-m7
         ├──────┼──────┼──────┼──────┤
  AB=11  │  1   │  1   │  1   │  1   │   m12-m15
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  1   │  1   │   m8-m11
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: filas AB=10 y AB=11 completas (m8-m15) → A
  G2: filas AB=01 y AB=11 completas (m4-m7, m12-m15) → B

F = A + B

Interpretación: la función vale 1 para todos los números ≥ 4,
que en 4 bits son exactamente aquellos donde A=1 o B=1.  ✔
```

---

### 8. `F(A,B,C,D) = Σm(1, 3, 7, 11, 15) + d(0, 2, 5)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  X   │  1   │  1   │  X   │   d0, m1, m3, d2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  X   │  1   │  0   │   d5, m7
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  1   │  0   │   m15
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  0   │  1   │  0   │   m11
         └──────┴──────┴──────┴──────┘

Grupos (aprovechando los don't care):
  G1: columna CD=11 completa (m3, m7, m15, m11) → CD
  G2: fila AB=00 completa (d0, m1, m3, d2) → A'B'

F = CD + A'B'

Verificación de que cubre todos los unos REALES:
  m1 ✔(G2)  m3 ✔(ambos)  m7 ✔(G1)  m11 ✔(G1)  m15 ✔(G1)   ✔
  
Sin los don't cares habría salido:
  F = CD + A'B'C'D + A'C D... más términos y más literales.
```

---

### 9. Detector BCD ≥ 5
```
F = 1 para los dígitos 5, 6, 7, 8, 9
F = Σm(5,6,7,8,9) + d(10,11,12,13,14,15)

Variables: A(MSB) B C D(LSB)

                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  1   │   m5, m7, m6
         ├──────┼──────┼──────┼──────┤
  AB=11  │  X   │  X   │  X   │  X   │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  X   │  X   │   m8, m9
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: filas AB=10 y AB=11 completas (m8,m9,d11,d10,d12,d13,d15,d14) → A
  G2: m5, m7, d13, d15 (columnas 01 y 11, filas 01 y 11) → BD
  G3: m6, m7, d14, d15 (columnas 11 y 10, filas 01 y 11) → BC

F = A + BD + BC
  = A + B(C + D)          ← factorizado

Verificación:
   5 (0101): A=0, B=1, D=1 → BD=1 ✔
   6 (0110): A=0, B=1, C=1 → BC=1 ✔
   7 (0111): B=1, C=1, D=1 ✔
   8 (1000): A=1 ✔
   9 (1001): A=1 ✔
   4 (0100): A=0, B=1, C=0, D=0 → 0 ✔ (correcto, 4 < 5)
   3 (0011): A=0, B=0 → 0 ✔
```

---

### 10. Detector de BCD inválido
```
F = 1 para las combinaciones 10 a 15 (que NO son BCD válido)
F = Σm(10, 11, 12, 13, 14, 15)

Aquí NO hay don't cares: las 16 combinaciones son posibles como entrada
(justamente queremos detectar las inválidas).

                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=11  │  1   │  1   │  1   │  1   │   m12-m15
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  0   │  1   │  1   │   m11, m10
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: fila AB=11 completa → AB
  G2: m10, m11, m14, m15 (columnas 11 y 10, filas 11 y 10) → AC

F = AB + AC = A(B + C)

Verificación:
   10 (1010): A=1, C=1 → AC=1 ✔
   12 (1100): A=1, B=1 → AB=1 ✔
    9 (1001): A=1, B=0, C=0 → 0 ✔ (9 sí es BCD válido)
    8 (1000): A=1, B=0, C=0 → 0 ✔
    
Nota: es exactamente la lógica que usaste en el módulo 08 para el reset
de un contador de década (CLR' = (Q3·Q1)' detecta el 10). Aquí sale
A(B+C), que detecta desde el 10 en adelante.
```

---

### 11. SOP y POS de `F(A,B,C,D) = Σm(0,1,4,5,10,11,14,15)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  0   │   m0, m1
         ├──────┼──────┼──────┼──────┤
  AB=01  │  1   │  1   │  0   │  0   │   m4, m5
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  1   │  1   │   m15, m14
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  0   │  1   │  1   │   m11, m10
         └──────┴──────┴──────┴──────┘

SOP (agrupando UNOS):
  G1: m0,m1,m4,m5 (filas 00 y 01, columnas 00 y 01) → A'C'
  G2: m10,m11,m14,m15 (filas 11 y 10, columnas 11 y 10) → AC
  
  F = A'C' + AC = (A ⊕ C)'      ← XNOR

POS (agrupando CEROS):
  Ceros: m2,m3,m6,m7 y m8,m9,m12,m13
  G1': m2,m3,m6,m7 (filas 00 y 01, columnas 11 y 10) → A'C
  G2': m8,m9,m12,m13 (filas 11 y 10, columnas 00 y 01) → AC'
  
  F' = A'C + AC'  = A ⊕ C
  F = (A'C + AC')' = (A'C)'·(AC')' = (A + C')(A' + C)

¿Cuál conviene?
  SOP: 2 AND de 2 entradas + 1 OR = 3 compuertas + 2 inversores
  POS: 2 OR de 2 entradas + 1 AND = 3 compuertas + 2 inversores
  
  EMPATAN. Pero la respuesta más elegante es reconocer que
  F = (A ⊕ C)' = XNOR(A, C)  →  ¡UNA SOLA COMPUERTA (74266)!  ✔
```

---

### 12. Implicantes primos de `F(A,B,C,D) = Σm(0,1,2,4,5,6,8,9,12,13,14)`
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  1   │   m0, m1, m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  1   │  1   │  0   │  1   │   m4, m5, m6
         ├──────┼──────┼──────┼──────┤
  AB=11  │  1   │  1   │  0   │  1   │   m12, m13, m14
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  0   │   m8, m9
         └──────┴──────┴──────┴──────┘

IMPLICANTES PRIMOS (grupos máximos):
  IP1: columnas 00 y 01 completas (m0,m1,m4,m5,m12,m13,m8,m9) → C'
       (8 casillas: elimina A, B y D)
  IP2: m0,m2,m4,m6 (columnas 00 y 10, filas 00 y 01) → A'D'
  IP3: m4,m6,m12,m14 (columnas 00 y 10, filas 01 y 11) → BD'
  IP4: m0,m2 ... ya está dentro de IP2
  
  Revisando la columna 10 (m2, m6, m14):
  IP2 cubre m2 y m6.  IP3 cubre m6 y m14.
  ¿Hay un grupo de 4 que incluya m2 y m14? m2=0010, m14=1110.
  Serían m2, m6, m14, m10 — pero m10=0. No sirve.

ANÁLISIS DE ESENCIALIDAD:
  m8, m9 → SOLO los cubre IP1  →  IP1 ES ESENCIAL
  m2     → SOLO lo cubre IP2   →  IP2 ES ESENCIAL
  m14    → SOLO lo cubre IP3   →  IP3 ES ESENCIAL

F = C' + A'D' + BD'

Cobertura: m0✔ m1✔ m2✔ m4✔ m5✔ m6✔ m8✔ m9✔ m12✔ m13✔ m14✔   ✔ todos
```

---

### 13. Quine-McCluskey de `Σm(0,1,2,5,6,7,8,9,10,14)`
```
Este es exactamente el ejemplo desarrollado en el módulo 03, sección 11.
Resultado: F = B'C' + CD' + A'BD

VERIFICACIÓN CON KARNAUGH:
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  1   │   m0, m1, m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  1   │   m5, m7, m6
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  0   │  1   │   m14
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  1   │   m8, m9, m10
         └──────┴──────┴──────┴──────┘

  B'C' = filas 00 y 10, columnas 00 y 01 → m0,m1,m8,m9  ✔
  CD'  = columna 10 completa → m2,m6,m14,m10  ✔
  A'BD = fila 01, columnas 01 y 11 → m5,m7  ✔
  
  Cobertura completa: 0,1,2,5,6,7,8,9,10,14  ✔ COINCIDE
```

---

### 14. Hazard en `F = A'B + AC`
```
(a) IDENTIFICACIÓN EN EL MAPA:
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  0  │  1  │  1  │   m3, m2  ← cubiertos por A'B
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  1  │  1  │  0  │   m5, m7  ← cubiertos por AC
       └─────┴─────┴─────┴─────┘
                └─┬─┘
          m3 (011) y m7 (111) son ADYACENTES
          pero están en grupos DIFERENTES  →  HAY RIESGO

(b) ENTRADAS QUE LO PROVOCAN:
   La frontera entre m3 y m7 es cuando B=1 y C=1, y A cambia.
   
   Con B=1, C=1:
      A=0 → F = A'B = 1·1 = 1
      A=1 → F = AC = 1·1 = 1
      F debería quedarse en 1.
      
   Pero al cambiar A de 1 a 0:
      El término AC baja INMEDIATAMENTE (A baja)
      El término A'B sube CON RETARDO (A' tarda lo que tarda el inversor)
      → Durante ese lapso, ambos términos valen 0  →  GLITCH a 0

(c) TÉRMINO QUE LO ELIMINA:
   Agregar el grupo (m3, m7) → BC
   
   F_sin_hazard = A'B + AC + BC
   
   Con B=1 y C=1, el término BC vale 1 SIEMPRE, sin depender de A.
   La salida se mantiene en 1 durante toda la transición.  ✔

(d) DIAGRAMAS DE TIEMPO:

   ANTES (con hazard, B=1, C=1, A cambia 1→0):
   
     A     ─────┐
                └──────────────
     A'    ──────────┐          ← retardo del inversor
                     └──────────  (¡espera, A' SUBE con retardo!)
                     
     Nota: A' pasa de 0 a 1 con retardo:
     A'    ───────────┌──────────
           ───────────┘
                     
     AC    ─────┐                ← baja inmediato
                └──────────────
     A'B   ───────────┌──────────  ← sube tarde
           ───────────┘
                     
     F     ─────┐     ┌──────────
                └─────┘
                  ↑
              GLITCH (F cae a 0 durante ~10 ns)

   DESPUÉS (con BC agregado):
   
     BC    ─────────────────────  ← constante en 1 (B=1, C=1)
     F     ─────────────────────  ← nunca cae  ✔
```

---

### 15. Sistema de tanque con 3 sensores
```
(a) COMBINACIONES IMPOSIBLES:
    El líquido cubre los sensores de abajo hacia arriba. Por lo tanto:
    - Si M=1 (medio cubierto), necesariamente L=1
    - Si H=1 (alto cubierto), necesariamente M=1 y L=1
    
    Combinaciones VÁLIDAS (L M H):
       000  → tanque vacío
       100  → nivel bajo
       110  → nivel medio
       111  → tanque lleno
       
    Combinaciones IMPOSIBLES (don't care):
       001, 010, 011, 101   ← 4 don't cares

(b) LÓGICA DE LA BOMBA:
    "Enciende cuando el nivel esté por debajo de medio y se apaga al
     llegar al alto."
     
    Esto describe HISTÉRESIS, que requiere memoria (un latch SR o un
    flip-flop). La parte COMBINACIONAL es:
    
       SET (encender)  = M'        (nivel por debajo de medio)
       RESET (apagar)  = H         (llegó al alto)
       
    Con un latch SR:
       S = M'  (o más preciso: L'·M'  para "por debajo de medio")
       R = H
       
    Salida BOMBA = Q del latch

    Si el ejercicio pide solo lógica combinacional (bomba encendida
    mientras M=0), entonces:
    
    BOMBA = Σm(000, 100) + d(001, 010, 011, 101)
          = Σm(0, 4) + d(1, 2, 3, 5)      [con L M H como A B C]

(c) SIMPLIFICACIÓN CON KARNAUGH:
              M H
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  L=0  │  1  │  X  │  X  │  X  │   m0, d1, d3, d2
       ├─────┼─────┼─────┼─────┤
  L=1  │  1  │  X  │  0  │  0  │   m4, d5, m7=0, m6=0
       └─────┴─────┴─────┴─────┘

  Grupo: columna 00 completa + los don't care de la fila L=0
     G1: m0, m4 (columna MH=00) → M'H'
     Ampliando con don't cares: fila L=0 completa → L'
     
  BOMBA = M'      (usando los don't cares: si M=0, la bomba enciende)
  
  Verificación con estados válidos:
     000 (vacío):     M=0 → BOMBA=1  ✔ llenar
     100 (bajo):      M=0 → BOMBA=1  ✔ llenar
     110 (medio):     M=1 → BOMBA=0  ✔ parar
     111 (lleno):     M=1 → BOMBA=0  ✔ parar
     
  IMPLEMENTACIÓN CON NAND:
     BOMBA = M' = NAND(M, M)     ← ¡una sola compuerta!  ✔
     
  Nota de ingeniería: en un sistema real querrías la versión con
  histéresis (latch SR), porque si el nivel oscila justo en el sensor M,
  la bomba prendería y apagaría constantemente ("chattering"), dañando
  el motor. Ese es el diseño correcto:
  
     S (encender) = L'      (llenar cuando baje del sensor bajo)
     R (apagar)   = H       (parar cuando llegue al alto)
     BOMBA = Q del latch SR
```

---

# Módulos 04–12 — Selección

### Módulo 04, ej. 4 — `F(A,B,C) = Σm(0, 3, 5, 6)` con MUX 8:1
```
Tabla de verdad:
   # │ A B C │ F  →  Entrada del MUX
   --|-------|---
   0 │ 0 0 0 │ 1  →  D0 = 1 (VCC)
   1 │ 0 0 1 │ 0  →  D1 = 0 (GND)
   2 │ 0 1 0 │ 0  →  D2 = 0 (GND)
   3 │ 0 1 1 │ 1  →  D3 = 1 (VCC)
   4 │ 1 0 0 │ 0  →  D4 = 0 (GND)
   5 │ 1 0 1 │ 1  →  D5 = 1 (VCC)
   6 │ 1 1 0 │ 1  →  D6 = 1 (VCC)
   7 │ 1 1 1 │ 0  →  D7 = 0 (GND)

Conexiones del 74151:
   A → pin C (MSB de selección)
   B → pin B
   C → pin A (LSB de selección)
   E' → GND (habilitado)
   
Nota: F = Σm(0,3,5,6) es la función de PARIDAD PAR de 3 bits
      (vale 1 cuando hay un número par de unos).
      F = (A ⊕ B ⊕ C)'  → también se haría con dos XOR y un NOT.
```

---

### Módulo 04, ej. 5 — `F(A,B,C,D) = Σm(0,2,4,7,10,12,14)` con MUX 8:1
```
Usando A, B, C en la selección y D como variable residual:

  ABC │ D=0      D=1     │ Análisis     │ Entrada MUX
  ----|-------------------|--------------|-------------
  000 │ m0=1     m1=0    │ F = D'       │ D0 = D'
  001 │ m2=1     m3=0    │ F = D'       │ D1 = D'
  010 │ m4=1     m5=0    │ F = D'       │ D2 = D'
  011 │ m6=0     m7=1    │ F = D        │ D3 = D
  100 │ m8=0     m9=0    │ F = 0        │ D4 = 0
  101 │ m10=1    m11=0   │ F = D'       │ D5 = D'
  110 │ m12=1    m13=0   │ F = D'       │ D6 = D'
  111 │ m14=1    m15=0   │ F = D'       │ D7 = D'

Conexiones:
   A → C del MUX, B → B, C → A
   D0,D1,D2,D5,D6,D7 = D'  (todos al mismo inversor)
   D3 = D
   D4 = GND
   
Chips: 1× 74151 + 1× 7404 (solo se usa un inversor)  ✔
```

---

### Módulo 05, ej. 4 — Semirrestador (half subtractor)
```
Entradas: A (minuendo), B (sustraendo)
Salidas:  D (diferencia), Bo (préstamo, borrow out)

Tabla de verdad:
   A │ B │ D │ Bo
   --|---|---|----
   0 │ 0 │ 0 │ 0
   0 │ 1 │ 1 │ 1     ← 0−1: pido prestado, queda 1
   1 │ 0 │ 1 │ 0
   1 │ 1 │ 0 │ 0

Ecuaciones:
   D  = A'B + AB' = A ⊕ B        ← igual que la suma del semisumador
   Bo = A'B                       ← distinto del acarreo (que era AB)

Observación: la diferencia es idéntica al XOR. Lo único que cambia
entre sumar y restar es el término de acarreo/préstamo.
```

---

### Módulo 05, ej. 5 — Restador completo
```
Entradas: A, B, Bin (préstamo de entrada)
Salidas:  D, Bout

Tabla de verdad:
   A │ B │Bin│ D │Bout
   --|---|---|---|-----
   0 │ 0 │ 0 │ 0 │ 0
   0 │ 0 │ 1 │ 1 │ 1
   0 │ 1 │ 0 │ 1 │ 1
   0 │ 1 │ 1 │ 0 │ 1
   1 │ 0 │ 0 │ 1 │ 0
   1 │ 0 │ 1 │ 0 │ 0
   1 │ 1 │ 0 │ 0 │ 0
   1 │ 1 │ 1 │ 1 │ 1

Ecuaciones:
   D    = A ⊕ B ⊕ Bin          ← igual que la suma del full adder
   
   Bout = Σm(1,2,3,7)
   Mapa:
              B Bin
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  1  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  0  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
   
   Grupos: (m1,m3) → A'Bin    (m2,m3) → A'B    (m3,m7) → B·Bin
   
   Bout = A'B + A'Bin + B·Bin
   
   Compárala con el sumador: Cout = AB + A·Cin + B·Cin
   La única diferencia: A aparece complementada.  ✔
```

---

### Módulo 05, ej. 6 — Operaciones con el sumador/restador
```
(a) 6 + 3  (M=0)
    A = 0110, B = 0011, B pasa igual, C0 = 0
       0 1 1 0
     + 0 0 1 1
     ─────────
       1 0 0 1  = 9 ✔
    C4 = 0,  C3 = 1  →  V = 0⊕1 = 1  →  ¡OVERFLOW!
    (En efecto: +9 no cabe en 4 bits con signo. 1001 se leería como −7.)
    Sin signo (0 a 15), el resultado 9 es correcto.

(b) 6 − 3  (M=1)
    A = 0110, B invertido = 1100, C0 = 1
       0 1 1 0
     + 1 1 0 0
     + 0 0 0 1
     ─────────
     1 0 0 1 1  →  S = 0011 = 3 ✔,  C4 = 1
    C4 = 1, C3 = 1  →  V = 0  →  sin overflow ✔

(c) 3 − 6  (M=1)
    A = 0011, B invertido = 1001, C0 = 1
       0 0 1 1
     + 1 0 0 1
     + 0 0 0 1
     ─────────
       1 1 0 1  →  S = 1101,  C4 = 0
    1101 en C2 = −3  ✔  (3 − 6 = −3)
    C4 = 0 → indica resultado negativo en aritmética sin signo
    C3 = 0, C4 = 0  →  V = 0  →  sin overflow ✔

(d) 7 + 5  (M=0)
       0 1 1 1
     + 0 1 0 1
     ─────────
       1 1 0 0  = 12 (sin signo) o −4 (con signo)
    C4 = 0, C3 = 1  →  V = 1  →  ¡OVERFLOW!
    (+12 no cabe en 4 bits con signo, cuyo máximo es +7)
```

---

### Módulo 06, ej. 1 — Márgenes de ruido
```
V_OH = 3.8 V, V_OL = 0.35 V, V_IH = 2.4 V, V_IL = 0.9 V

NM_H = V_OH − V_IH = 3.8 − 2.4 = 1.4 V
NM_L = V_IL − V_OL = 0.9 − 0.35 = 0.55 V

MARGEN CRÍTICO = 0.55 V  (el menor de los dos manda)

Interpretación: este chip tolera hasta 0.55 V de ruido antes de
que una señal en estado bajo pueda ser interpretada erróneamente
como alta. Es peor en el estado bajo que en el alto.
```

---

### Módulo 06, ej. 4 — Fan-out
```
I_OL = 8 mA,  I_IL = 0.4 mA
I_OH = 400 µA, I_IH = 20 µA

Fan-out en nivel BAJO  = 8 mA / 0.4 mA = 20
Fan-out en nivel ALTO  = 400 µA / 20 µA = 20

FAN-OUT = min(20, 20) = 20 entradas

En la práctica: se recomienda no exceder el 80 % del fan-out nominal
para conservar margen, o sea ~16 entradas. Y hay que considerar la
capacitancia acumulada, que degrada la velocidad mucho antes de que
la corriente sea un problema.
```

---

### Módulo 06, ej. 7-8 — Potencia dinámica
```
(7) C_L = 80 pF, V = 5 V, f = 20 MHz

    P = C·V²·f = 80×10⁻¹² × 5² × 20×10⁶
      = 80×10⁻¹² × 25 × 2×10⁷
      = 80 × 25 × 2 × 10⁻¹²⁺⁷
      = 4000 × 10⁻⁵
      = 0.04 W = 40 mW

(8) A 3.3 V:
    P = 80×10⁻¹² × 3.3² × 20×10⁶
      = 80×10⁻¹² × 10.89 × 2×10⁷
      = 17.42 mW
      
    Ahorro = (40 − 17.42)/40 = 56.4 %  ✔
    
    Razón: la potencia va con V², así que reducir V en un factor
    de 5/3.3 = 1.515 reduce P en un factor de 1.515² = 2.30.
```

---

### Módulo 07, ej. 7 — Convertir FF-D en FF-T
```
Ecuación característica del FF-T:  Q(t+1) = T ⊕ Q
Ecuación característica del FF-D:  Q(t+1) = D

Igualando:  D = T ⊕ Q

Circuito:
        ┌─────┐    ┌────────┐
   T ───┤ XOR ├────┤D      Q├──┬─── Q
     ┌──┤     │    │        │  │
     │  └─────┘  ▷─┤        │  │
     │        CLK  └────────┘  │
     └────────────────────────┘
              (realimentación de Q)

Verificación:
   T=0:  D = 0 ⊕ Q = Q      →  Q(t+1) = Q      ✔ retiene
   T=1:  D = 1 ⊕ Q = Q'     →  Q(t+1) = Q'     ✔ toggle
```

---

### Módulo 07, ej. 14 — Frecuencia máxima
```
ts = 15 ns, th = 3 ns, tCO = 18 ns
Lógica combinacional: 3 niveles × 7 ns = 21 ns

T_min = tCO + t_lógica + ts
      = 18 + 21 + 15
      = 54 ns

f_max = 1/54 ns = 18.5 MHz

Verificación del HOLD (el otro requisito):
   El dato debe permanecer estable th = 3 ns después del flanco.
   El camino más CORTO desde un FF al siguiente es tCO(mín) + t_lógica(mín).
   Si tCO_min = 18 ns > th = 3 ns, no hay problema de hold.  ✔
   
   (Los problemas de hold aparecen cuando hay caminos combinacionales
    muy cortos o mucho clock skew.)
```

---

### Módulo 08, ej. 11 — Contador síncrono de 3 bits con FF-T
```
Secuencia: 000 → 001 → 010 → 011 → 100 → 101 → 110 → 111 → 000

Regla del conteo binario: un bit se invierte cuando TODOS los bits
menores están en 1.

   T0 = 1                 (el LSB siempre se invierte)
   T1 = Q0                (se invierte cuando Q0=1)
   T2 = Q0 · Q1           (se invierte cuando Q0=1 y Q1=1)

Verificación con la transición 011 → 100:
   Q2Q1Q0 = 011
   T0 = 1        → Q0: 1→0 ✔
   T1 = Q0 = 1   → Q1: 1→0 ✔
   T2 = Q0·Q1 = 1·1 = 1 → Q2: 0→1 ✔
   Resultado: 100  ✔

Implementación con FF-JK (uniendo J y K):
   J0 = K0 = 1        (a VCC)
   J1 = K1 = Q0
   J2 = K2 = Q0·Q1    (una AND de 2 entradas)
```

---

### Módulo 09, ej. 4 — Detector `110` con solapamiento (Moore)
```
ESTADOS:
   S0: nada reconocido
   S1: llevo "1"
   S2: llevo "11"
   S3: llevo "110"  →  Z = 1

DIAGRAMA (transiciones):
   S0: X=0 → S0    X=1 → S1
   S1: X=0 → S0    X=1 → S2
   S2: X=0 → S3    X=1 → S2   (el "11" se mantiene)
   S3: X=0 → S0    X=1 → S1   (el "0" final no sirve como inicio)

TABLA DE ESTADOS:
   Presente │ X=0 │ X=1 │ Z
   ---------|-----|-----|---
      S0    │ S0  │ S1  │ 0
      S1    │ S0  │ S2  │ 0
      S2    │ S3  │ S2  │ 0
      S3    │ S0  │ S1  │ 1

ASIGNACIÓN: S0=00, S1=01, S2=10, S3=11  (2 flip-flops)

TABLA DE TRANSICIÓN:
   Q1 Q0 │ X │ Q1⁺ Q0⁺ │ Z
   ------|---|---------|---
   0  0  │ 0 │  0   0  │ 0
   0  0  │ 1 │  0   1  │ 0
   0  1  │ 0 │  0   0  │ 0
   0  1  │ 1 │  1   0  │ 0
   1  0  │ 0 │  1   1  │ 0
   1  0  │ 1 │  1   0  │ 0
   1  1  │ 0 │  0   0  │ 1
   1  1  │ 1 │  0   1  │ 1

ECUACIONES (con FF-D):
   D1 = Q1⁺:  vale 1 en (01,X=1), (10,X=0), (10,X=1)
   
              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  Q1=0 │  0  │  0  │  1  │  0  │
       ├─────┼─────┼─────┼─────┤
  Q1=1 │  1  │  1  │  0  │  0  │
       └─────┴─────┴─────┴─────┘
   
   Grupos: (Q1=1, Q0=0) → Q1·Q0'
           (Q1=0, Q0=1, X=1) → Q1'·Q0·X
   
   D1 = Q1·Q0' + Q1'·Q0·X

   D0 = Q0⁺:  vale 1 en (00,X=1), (10,X=0), (11,X=1)
   
              Q0 X
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  Q1=0 │  0  │  1  │  0  │  0  │
       ├─────┼─────┼─────┼─────┤
  Q1=1 │  1  │  0  │  1  │  0  │
       └─────┴─────┴─────┴─────┘
   
   Grupos: (Q1'Q0'X) , (Q1Q0'X') , (Q1Q0X)
   
   D0 = Q1'·Q0'·X + Q1·Q0'·X' + Q1·Q0·X

   Z = Q1·Q0        (solo en el estado S3 = 11)

TRAZA DE VERIFICACIÓN con la entrada 1 1 0 1 1 0:
   Ciclo │ X │ Estado │ Siguiente │ Z
   ------|---|--------|-----------|---
     0   │ - │  S0    │           │ 0
     1   │ 1 │  S0    │  S1       │ 0
     2   │ 1 │  S1    │  S2       │ 0
     3   │ 0 │  S2    │  S3       │ 0
     4   │ 1 │  S3    │  S1       │ 1  ← ¡DETECTADO "110"!
     5   │ 1 │  S1    │  S2       │ 0
     6   │ 0 │  S2    │  S3       │ 0
     7   │ - │  S3    │           │ 1  ← ¡DETECTADO otra vez!
```

---

### Módulo 10, ej. 1 — Memoria de 4096 × 8
```
(a) Líneas de dirección:
    4096 = 2¹²  →  12 líneas (A0 a A11)

(b) Líneas de datos:
    8 bits por localidad  →  8 líneas (D0 a D7)

(c) Capacidad:
    4096 × 8 = 32 768 bits = 32 Kbit
    32 768 / 8 = 4096 bytes = 4 KByte

(d) Última dirección:
    4095 = 1111 1111 1111₂ = FFF₁₆
    Rango: 000H a FFFH
```

---

### Módulo 10, ej. 8 — Memoria de 16K×8 con chips de 4K×8
```
Chips necesarios: 16K / 4K = 4 chips

Líneas de dirección:
   4K = 2¹²  →  cada chip usa A0..A11 (12 líneas)
   16K = 2¹⁴ →  el sistema necesita A0..A13 (14 líneas)
   
   → A0..A11 van a TODOS los chips (en paralelo)
   → A12 y A13 van al DECODIFICADOR (74139, decodificador 2:4)

MAPA DE DIRECCIONES:
   Chip │ A13 A12 │ Rango decimal  │ Rango hex
   -----|---------|----------------|-------------
    #1  │  0   0  │     0 -  4095  │ 0000H - 0FFFH
    #2  │  0   1  │  4096 -  8191  │ 1000H - 1FFFH
    #3  │  1   0  │  8192 - 12287  │ 2000H - 2FFFH
    #4  │  1   1  │ 12288 - 16383  │ 3000H - 3FFFH

DIAGRAMA:
   A13 ──┐ ┌──────┐ Y0'──→ CS' chip#1
   A12 ──┤ │74139 │ Y1'──→ CS' chip#2
         └─┤2:4   │ Y2'──→ CS' chip#3
           └──────┘ Y3'──→ CS' chip#4
           
   A0-A11 ────┬────┬────┬────  (a los 4 chips)
   D0-D7  ────┴────┴────┴────  (bus común, tri-state)
```

---

### Módulo 12, ej. 4 — ADC de 12 bits con V_ref = 3.3 V
```
(a) Niveles:  2¹² = 4096  (códigos de 0 a 4095)

(b) Resolución:
    3.3 V / (4096 − 1) = 3.3/4095 = 0.8059 mV
    (o 3.3/4096 = 0.8057 mV, según la convención)

(c) Código para 1.65 V:
    código = (1.65/3.3) × 4095 = 0.5 × 4095 = 2047.5
    → 2047 o 2048 (redondeando: 2048 = 0x800)
    
    Tiene sentido: 1.65 V es exactamente la mitad de 3.3 V,
    y 2048 es la mitad de 4096.  ✔

(d) Error máximo de cuantización:
    ± resolución/2 = ± 0.403 mV
```

---

### Módulo 12, ej. 5 — Bits para presión de 0-200 kPa con 0.05 kPa
```
Niveles necesarios = 200 / 0.05 = 4000

2¹¹ = 2048  < 4000   ✘
2¹² = 4096  ≥ 4000   ✔

Se necesitan 12 bits.

Resolución real con 12 bits:  200/4095 = 0.0488 kPa  ✔ (mejor que 0.05)
```

---

### Módulo 12, ej. 12 — SAR de 6 bits, V_ref=5V, V_in=1.8V
```
Resolución = 5/64 = 0.078125 V

Paso 1 — bit 5 (MSB): código 100000 = 32
   V_DAC = 5 × 32/64 = 2.500 V
   ¿2.500 ≤ 1.8?  NO  →  bit 5 = 0
   Parcial: 000000

Paso 2 — bit 4: código 010000 = 16
   V_DAC = 5 × 16/64 = 1.250 V
   ¿1.250 ≤ 1.8?  SÍ  →  bit 4 = 1
   Parcial: 010000

Paso 3 — bit 3: código 011000 = 24
   V_DAC = 5 × 24/64 = 1.875 V
   ¿1.875 ≤ 1.8?  NO  →  bit 3 = 0
   Parcial: 010000

Paso 4 — bit 2: código 010100 = 20
   V_DAC = 5 × 20/64 = 1.5625 V
   ¿1.5625 ≤ 1.8?  SÍ  →  bit 2 = 1
   Parcial: 010100

Paso 5 — bit 1: código 010110 = 22
   V_DAC = 5 × 22/64 = 1.71875 V
   ¿1.71875 ≤ 1.8?  SÍ  →  bit 1 = 1
   Parcial: 010110

Paso 6 — bit 0: código 010111 = 23
   V_DAC = 5 × 23/64 = 1.796875 V
   ¿1.796875 ≤ 1.8?  SÍ  →  bit 0 = 1
   
RESULTADO: 010111 = 23
   Voltaje representado: 23 × 0.078125 = 1.796875 V
   Error: 1.8 − 1.796875 = 3.125 mV  (menor que 1 LSB = 78 mV)  ✔
```

---

# Exámenes tipo

## Examen 1 — Primer parcial (módulos 01–05)
**Tiempo: 90 minutos**

---

### Problema 1 (20 pts)
```
(a) Convierte 173₁₀ a binario, octal y hexadecimal.
(b) Representa −173 en complemento a 2 de 9 bits.
(c) Realiza 173 − 96 en complemento a 2 de 9 bits e indica si hay
    overflow.
```

**Solución:**
```
(a) 173 a binario (restas):
    128 ≤ 173 → 1, resto 45
     64 ≤  45 → 0
     32 ≤  45 → 1, resto 13
     16 ≤  13 → 0
      8 ≤  13 → 1, resto 5
      4 ≤   5 → 1, resto 1
      2 ≤   1 → 0
      1 ≤   1 → 1, resto 0 ✔
    
    173₁₀ = 10101101₂
    
    Octal: 010 101 101 → 255₈
    Hex:   1010 1101 → AD₁₆
    
    Verificación: A×16 + D = 10×16 + 13 = 173 ✔

(b) −173 en 9 bits:
    +173 = 0 1010 1101
    Invertir: 1 0101 0010
    Sumar 1:  1 0101 0011
    
    −173 = 101010011₂
    
    Verificación (peso negativo del MSB): 
    −256 + 64 + 16 + 2 + 1 = −256 + 83 = −173 ✔

(c) 173 − 96:
    +173 = 0 1010 1101
    +96  = 0 0110 0000
    −96:  invertir 1 1001 1111, +1 → 1 1010 0000
    
        0 1010 1101
      + 1 1010 0000
      ─────────────
     1  0 0100 1101   → descartar acarreo → 001001101 = 77 ✔
     
    Verificación: 173 − 96 = 77 ✔
    
    Overflow: positivo + negativo → NUNCA hay overflow ✔
```

---

### Problema 2 (20 pts)
```
Simplifica usando álgebra de Boole (muestra cada paso):
   F = A'BC' + A'BC + AB'C' + AB'C + ABC'
```

**Solución:**
```
F = A'BC' + A'BC + AB'C' + AB'C + ABC'

Agrupando los dos primeros:
  A'B(C' + C) = A'B

Agrupando el tercero y cuarto:
  AB'(C' + C) = AB'

F = A'B + AB' + ABC'
  = A'B + A(B' + BC')                  factorizando A
  = A'B + A(B' + C')                   absorción 2: B' + BC' = B' + C'
  = A'B + AB' + AC'
  
¿Se puede más? Verifiquemos si algún término es redundante (consenso):
  A'B y AB' → consenso sobre A: el término restante sería B·B' = 0, no aplica
  A'B y AC' → consenso sobre A: BC'
  ¿Es AC' redundante? No, cubre m4 (100) que ningún otro cubre.
  
F = A'B + AB' + AC'      (forma mínima)

VERIFICACIÓN por mintérminos:
  Original: Σm(2, 3, 4, 5, 6)
  A'B  = m2, m3  ✔
  AB'  = m4, m5  ✔
  AC'  = m4, m6  ✔
  Unión: {2,3,4,5,6}  ✔ COINCIDE
```

---

### Problema 3 (25 pts)
```
Un sistema de seguridad para una máquina tiene 4 sensores:
   G = guarda cerrada
   B = ambos botones presionados
   E = paro de emergencia activado
   P = pieza en posición

La máquina opera (M=1) si: la guarda está cerrada, ambos botones están
presionados, hay pieza en posición y NO está activado el paro de
emergencia.

(a) Construye la tabla de verdad.
(b) Obtén la expresión canónica en Σm.
(c) Simplifica con Karnaugh.
(d) Implementa con puras compuertas NAND. Cuenta los chips.
```

**Solución:**
```
(a) M = 1 únicamente cuando G=1, B=1, E=0, P=1

    Con el orden de variables G B E P:
    Solo el renglón GBEP = 1101 da M=1.
    1101₂ = 13
    
    Todos los demás renglones dan M = 0.

(b) M = Σm(13) = G·B·E'·P

(c) Karnaugh: un solo mintérmino → no hay nada que agrupar.
              La función YA está mínima.
    
    M = G·B·E'·P

(d) Implementación con NAND:
    
    M = G·B·E'·P
      = ((G·B·E'·P)')'
      = NAND( NAND(G, B, E', P) , same )
      
    Se necesita:
      N1 = NAND(E, E) = E'                    ← 7400
      N2 = NAND(G, B, E', P)                  ← 74LS20 (NAND de 4 entradas)
      M  = NAND(N2, N2)                       ← 7400
      
    CHIPS: 1× 7400 (usas 2 de las 4 compuertas)
           1× 74LS20 (usas 1 de las 2)
           
    TOTAL: 2 chips  ✔
    
    Alternativa más simple con AND directa:
      M = AND(G, B, E', P)
      1× 7404 (inversor) + 1× 74LS21 (AND de 4 entradas) = 2 chips
```

---

### Problema 4 (20 pts)
```
Simplifica con Karnaugh:
   F(A,B,C,D) = Σm(1, 3, 5, 7, 8, 9, 12, 13) 
   
Implementa el resultado con el mínimo número de compuertas.
```

**Solución:**
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  1   │  1   │  0   │   m1, m3
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  0   │   m5, m7
         ├──────┼──────┼──────┼──────┤
  AB=11  │  1   │  1   │  0   │  0   │   m12, m13
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  0   │   m8, m9
         └──────┴──────┴──────┴──────┘

Grupos:
  G1: m1, m3, m5, m7 (filas 00 y 01, columnas 01 y 11)
      A=0, B cambia, C cambia, D=1  →  A'D
      
  G2: m8, m9, m12, m13 (filas 11 y 10, columnas 00 y 01)
      A=1, B cambia, C=0, D cambia  →  AC'

F = A'D + AC'

IMPLEMENTACIÓN:
  2 compuertas AND de 2 entradas (7408)
  1 compuerta OR de 2 entradas (7432)
  2 inversores (7404)
  
  Total: 5 compuertas, 3 chips.
  
  Con NAND: 
     N1 = NAND(A,A) = A'
     N2 = NAND(C,C) = C'
     N3 = NAND(A', D)
     N4 = NAND(A, C')
     F  = NAND(N3, N4)
     → 5 NAND = 2 chips 7400  ✔ (mejor)
```

---

### Problema 5 (15 pts)
```
(a) Diseña un sumador completo y obtén sus ecuaciones.
(b) Con cuatro sumadores completos y compuertas XOR, dibuja un
    sumador/restador de 4 bits. Explica el papel de la señal M.
(c) ¿Qué resultado da tu circuito con A=0101, B=0111, M=1? Interprétalo.
```

**Solución:**
```
(a) S    = A ⊕ B ⊕ Cin
    Cout = AB + A·Cin + B·Cin
    (Ver la deducción completa en el módulo 05, sección 2.)

(b) Ver el diagrama del módulo 05, sección 5.
    
    Papel de M:
      - Cada bit de B pasa por un XOR con M:  B ⊕ M
        M=0 → B pasa igual (suma)
        M=1 → B se invierte (complemento a 1)
      - M también se conecta a C0:
        M=1 aporta el "+1" que completa el complemento a 2
      → una sola señal controla toda la conversión A−B = A + B' + 1  ✔

(c) A = 0101 (5), B = 0111 (7), M = 1 (resta)
    
    B invertido = 1000
    
        0 1 0 1
      + 1 0 0 0
      + 0 0 0 1   (C0 = M = 1)
      ─────────
        1 1 1 0    C4 = 0
        
    Resultado: S = 1110, C4 = 0
    
    INTERPRETACIÓN:
      Como C4 = 0, en aritmética sin signo el resultado es negativo.
      1110 en complemento a 2 = −2
      Verificación: 5 − 7 = −2  ✔
      
    OVERFLOW:
      C4 = 0, C3 = 0  →  V = 0 ⊕ 0 = 0  →  sin overflow ✔
      (Correcto: −2 sí cabe en 4 bits con signo)
```

---

## Examen 2 — Segundo parcial (módulos 06–09)
**Tiempo: 90 minutos**

---

### Problema 1 (15 pts)
```
(a) Explica por qué una entrada CMOS flotante puede destruir el chip.
(b) Un chip tiene V_OH=4.2 V, V_OL=0.2 V. Alimenta entradas con
    V_IH=3.0 V, V_IL=1.2 V. Calcula ambos márgenes de ruido e indica
    el crítico.
(c) Explica la diferencia entre una salida de colector abierto y una
    de tres estados, y da una aplicación de cada una.
```

**Solución:**
```
(a) Una entrada CMOS es la compuerta aislada de dos MOSFET (uno P y uno N).
    Si queda flotando, adopta un voltaje indefinido, típicamente cerca de
    VCC/2. En ese punto AMBOS transistores conducen parcialmente, creando
    un camino directo de VCC a GND. La corriente resultante (decenas de mA)
    disipa potencia dentro del chip y lo sobrecalienta hasta destruirlo.
    En operación normal solo uno de los dos conduce, y por eso el consumo
    estático de CMOS es prácticamente cero.

(b) NM_H = 4.2 − 3.0 = 1.2 V
    NM_L = 1.2 − 0.2 = 1.0 V
    Margen crítico: 1.0 V (el menor)

(c) COLECTOR ABIERTO: solo tiene el transistor inferior. Puede poner la
    línea en BAJO o dejarla desconectada. Necesita resistencia de pull-up
    externa. Varias salidas pueden unirse (hacen un AND cableado).
    Aplicación: bus I²C, líneas de interrupción compartidas.
    
    TRES ESTADOS: tiene ambos transistores más un control OE'. Estados:
    0, 1 y alta impedancia. No necesita pull-up. Solo UNA salida puede
    estar habilitada a la vez.
    Aplicación: bus de datos de un microprocesador con varias memorias.
```

---

### Problema 2 (25 pts)
```
Diseña un contador síncrono que siga la secuencia:
   0 → 2 → 3 → 6 → 7 → 0 → ...
usando flip-flops JK.

(a) Tabla de estados y de excitación.
(b) Mapas de Karnaugh para cada entrada.
(c) Ecuaciones finales.
(d) Verifica los estados no usados.
```

**Solución:**
```
(a) La secuencia en binario (3 bits):
    000 → 010 → 011 → 110 → 111 → 000
    
    Estados usados: 0, 2, 3, 6, 7
    Estados NO usados: 1 (001), 4 (100), 5 (101)

    TABLA DE ESTADOS Y EXCITACIÓN:
    
    Presente  │ Siguiente │ J2 K2 │ J1 K1 │ J0 K0
    Q2 Q1 Q0  │ Q2 Q1 Q0  │       │       │
    ----------|-----------|-------|-------|-------
    0  0  0   │ 0  1  0   │ 0  X  │ 1  X  │ 0  X
    0  0  1   │ d  d  d   │ X  X  │ X  X  │ X  X
    0  1  0   │ 0  1  1   │ 0  X  │ X  0  │ 1  X
    0  1  1   │ 1  1  0   │ 1  X  │ X  0  │ X  1
    1  0  0   │ d  d  d   │ X  X  │ X  X  │ X  X
    1  0  1   │ d  d  d   │ X  X  │ X  X  │ X  X
    1  1  0   │ 1  1  1   │ X  0  │ X  0  │ 1  X
    1  1  1   │ 0  0  0   │ X  1  │ X  1  │ X  1
    
    (Recordatorio de la tabla de excitación JK:
       0→0: J=0,K=X   0→1: J=1,K=X   1→0: J=X,K=1   1→1: J=X,K=0)

(b) MAPAS DE KARNAUGH:

    J2:                          K2:
          Q1Q0                        Q1Q0
        00  01  11  10              00  01  11  10
   Q2=0 │0│ X │ 1 │ 0 │        Q2=0 │X│ X │ X │ X │
   Q2=1 │X│ X │ X │ X │        Q2=1 │X│ X │ 1 │ 0 │
   
   J2 = Q1·Q0                    K2 = Q1·Q0
   
   (Con los don't care, J2 se puede agrupar como Q1Q0; 
    K2 igual: solo vale 1 en Q2Q1Q0=111)

    J1:                          K1:
        00  01  11  10              00  01  11  10
   Q2=0 │1│ X │ X │ X │        Q2=0 │X│ X │ 0 │ 0 │
   Q2=1 │X│ X │ X │ X │        Q2=1 │X│ X │ 1 │ 0 │
   
   J1 = 1                        K1 = Q2·Q0

    J0:                          K0:
        00  01  11  10              00  01  11  10
   Q2=0 │0│ X │ X │ 1 │        Q2=0 │X│ X │ 1 │ X │
   Q2=1 │X│ X │ X │ 1 │        Q2=1 │X│ X │ 1 │ X │
   
   J0 = Q1                       K0 = 1

(c) ECUACIONES FINALES:
    J2 = Q1·Q0      K2 = Q1·Q0
    J1 = 1          K1 = Q2·Q0
    J0 = Q1         K0 = 1
    
    (Nota: J2 = K2 significa que el FF2 funciona en modo T con T=Q1Q0)

(d) VERIFICACIÓN DE ESTADOS NO USADOS:

    Estado 001 (Q2=0,Q1=0,Q0=1):
       J2 = 0·1 = 0,  K2 = 0  →  Q2 retiene = 0
       J1 = 1,        K1 = 0·1 = 0  →  Q1 se pone en 1
       J0 = Q1 = 0,   K0 = 1  →  Q0 se pone en 0
       Siguiente: 010 = estado 2  ✔ RECUPERA
       
    Estado 100 (Q2=1,Q1=0,Q0=0):
       J2 = 0, K2 = 0  →  Q2 retiene = 1
       J1 = 1, K1 = 1·0 = 0  →  Q1 → 1
       J0 = 0, K0 = 1  →  Q0 → 0
       Siguiente: 110 = estado 6  ✔ RECUPERA
       
    Estado 101 (Q2=1,Q1=0,Q0=1):
       J2 = 0·1 = 0, K2 = 0  →  Q2 retiene = 1
       J1 = 1, K1 = 1·1 = 1  →  Q1 toggle: 0 → 1
       J0 = 0, K0 = 1  →  Q0 → 0
       Siguiente: 110 = estado 6  ✔ RECUPERA
       
    CONCLUSIÓN: los tres estados no usados regresan a la secuencia
                en un solo ciclo de reloj. El contador es
                AUTO-CORRECTIVO.  ✔
```

---

### Problema 3 (25 pts)
```
Diseña una máquina de estados de Moore que controle una banda
transportadora:
  - Estado INICIAL: banda detenida.
  - Al presionar START (S=1), la banda avanza (B=1).
  - Cuando el sensor de pieza (P=1) detecta una pieza, la banda se
    detiene y se activa el actuador (A=1) durante un ciclo.
  - Después regresa a avanzar.
  - En cualquier momento, STOP (T=1) regresa al estado inicial.

(a) Diagrama de estados.
(b) Tabla de estados.
(c) Asignación y ecuaciones con FF-D.
```

**Solución:**
```
(a) DIAGRAMA DE ESTADOS:

    ESTADOS:
      S0 = DETENIDA   (B=0, A=0)
      S1 = AVANZANDO  (B=1, A=0)
      S2 = ACTUANDO   (B=0, A=1)
      
    TRANSICIONES:
      S0: T=1 → S0    S=1 y T=0 → S1    S=0 y T=0 → S0
      S1: T=1 → S0    P=1 y T=0 → S2    P=0 y T=0 → S1
      S2: T=1 → S0    T=0 → S1          (dura solo un ciclo)

    Diagrama:
                 T=1
        ┌──────────────────────┐
        │                      │
        ▼        S=1,T=0       │
     ┌─────┐ ───────────────► ┌┴────┐
     │ S0  │                  │ S1  │
     │ B=0 │ ◄─────────────── │ B=1 │ ◄────┐
     │ A=0 │      T=1         │ A=0 │      │ T=0
     └─────┘                  └──┬──┘      │
        ▲                        │ P=1,T=0 │
        │        T=1             ▼         │
        └───────────────────  ┌─────┐──────┘
                              │ S2  │
                              │ B=0 │
                              │ A=1 │
                              └─────┘

(b) TABLA DE ESTADOS:

    Presente │ Condición      │ Siguiente │ B │ A
    ---------|----------------|-----------|---|---
       S0    │ T=1            │    S0     │ 0 │ 0
       S0    │ T=0, S=1       │    S1     │ 0 │ 0
       S0    │ T=0, S=0       │    S0     │ 0 │ 0
       S1    │ T=1            │    S0     │ 1 │ 0
       S1    │ T=0, P=1       │    S2     │ 1 │ 0
       S1    │ T=0, P=0       │    S1     │ 1 │ 0
       S2    │ T=1            │    S0     │ 0 │ 1
       S2    │ T=0            │    S1     │ 0 │ 1

(c) ASIGNACIÓN: S0=00, S1=01, S2=10   (2 flip-flops; 11 no se usa)

    TABLA DE TRANSICIÓN:
    Q1 Q0 │ T │ S │ P │ Q1⁺ Q0⁺
    ------|---|---|---|--------
    0  0  │ 1 │ X │ X │  0   0
    0  0  │ 0 │ 1 │ X │  0   1
    0  0  │ 0 │ 0 │ X │  0   0
    0  1  │ 1 │ X │ X │  0   0
    0  1  │ 0 │ X │ 1 │  1   0
    0  1  │ 0 │ X │ 0 │  0   1
    1  0  │ 1 │ X │ X │  0   0
    1  0  │ 0 │ X │ X │  0   1
    1  1  │ X │ X │ X │  d   d   (estado no usado)

    ECUACIONES (con FF-D, D = Q⁺):
    
    D1 = Q1⁺:  vale 1 solo en (Q1Q0=01, T=0, P=1)
       D1 = Q1'·Q0·T'·P
       
    D0 = Q0⁺:  vale 1 en:
         (00, T=0, S=1)  →  Q1'Q0'T'S
         (01, T=0, P=0)  →  Q1'Q0 T'P'
         (10, T=0)       →  Q1 Q0' T'
         
       D0 = T'·( Q1'·Q0'·S + Q1'·Q0·P' + Q1·Q0' )
       
       Simplificando con los don't care del estado 11:
       El término Q1·Q0' se puede ampliar a Q1 (usando d de 11):
       
       D0 = T'·( Q1'·Q0'·S + Q1'·Q0·P' + Q1 )

    SALIDAS (Moore):
       B = Q1'·Q0        (solo en S1)
       A = Q1·Q0'        (solo en S2)
       Con don't cares: A = Q1  (más simple)  ✔
       
    VERIFICACIÓN DEL ESTADO NO USADO (11):
       D1 = 1'·1·T'·P = 0  →  Q1⁺ = 0
       D0 = T'·(0 + 0 + 1) = T'
       
       Si T=0 → siguiente = 01 = S1  ✔ recupera
       Si T=1 → siguiente = 00 = S0  ✔ recupera
       AUTO-CORRECTIVO  ✔
```

---

### Problema 4 (20 pts)
```
(a) Explica qué es la metaestabilidad y cuándo ocurre.
(b) Un flip-flop tiene ts=12 ns, th=4 ns, tCO=15 ns. Entre etapas hay
    lógica combinacional de 4 niveles con 6 ns cada uno. Calcula la
    frecuencia máxima.
(c) Diseña un sincronizador para el botón de STOP del problema 3 y
    explica por qué es necesario.
```

**Solución:**
```
(a) La metaestabilidad ocurre cuando la entrada D de un flip-flop cambia
    dentro de la ventana de setup/hold alrededor del flanco de reloj.
    El latch interno queda en un punto de equilibrio inestable, y la
    salida se queda en un voltaje intermedio (ni 0 ni 1) durante un
    tiempo IMPREDECIBLE antes de resolverse aleatoriamente a 0 o a 1.
    
    Consecuencias: la lógica que lee esa salida ve un valor inválido, y
    distintas compuertas pueden interpretarlo de forma distinta (una lee
    0 y otra lee 1), llevando al sistema a un estado inconsistente.
    
    Ocurre siempre que una señal ASÍNCRONA (que no está sincronizada con
    el reloj del sistema) entra directamente a un flip-flop.

(b) T_min = tCO + t_lógica + ts
          = 15 + (4 × 6) + 12
          = 15 + 24 + 12
          = 51 ns
          
    f_max = 1/51 ns = 19.6 MHz
    
    Verificación de hold: el camino más corto es tCO(15 ns) + al menos
    un nivel de lógica (6 ns) = 21 ns > th (4 ns).  ✔ Sin problema.

(c) SINCRONIZADOR DE DOS ETAPAS:

         ┌────┐        ┌────┐
   T ────┤D  Q├────────┤D  Q├──── T_sync (usar esta en la FSM)
   (botón│    │        │    │
    con  │    │        │    │
    anti-│    │        │    │
   rebote)    │        │    │
       ┌─▷│   │     ┌─▷│    │
       │  └────┘     │  └────┘
       │             │
   CLK ┴─────────────┘

    POR QUÉ ES NECESARIO:
    El botón se presiona en un instante completamente aleatorio respecto
    al reloj del sistema. Existe una probabilidad no despreciable de que
    la transición ocurra justo en la ventana de setup/hold del primer
    flip-flop, dejándolo metaestable.
    
    El segundo flip-flop resuelve el problema porque le da al primero un
    ciclo de reloj COMPLETO para estabilizarse antes de leerlo. La
    probabilidad de que la metaestabilidad dure más de un ciclo completo
    es astronómicamente baja (se reduce exponencialmente con el tiempo).
    
    Además, antes del sincronizador hay que poner un ANTIRREBOTE
    (filtro RC + Schmitt trigger, o un contador digital), porque los
    contactos mecánicos del botón rebotan durante 1-10 ms y generarían
    decenas de transiciones falsas.
    
    Cadena completa:  botón → antirrebote → sincronizador → FSM  ✔
```

---

### Problema 5 (15 pts)
```
Dibuja el diagrama de tiempos de Q para:
(a) Un flip-flop D con flanco de subida
(b) Un flip-flop JK con flanco de bajada, J=1 constante

dadas las siguientes formas de onda:

   CLK  ─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─
         └─┘ └─┘ └─┘ └─┘ └─┘ └─┘
         
   D/K  ────┐       ┌───────┐
            └───────┘       └─────
```

**Solución:**
```
(a) FF-D, flanco de SUBIDA (↑). Estado inicial Q=0.
    Marcamos los flancos ↑ y leemos D justo ANTES de cada uno:
    
    Flanco 1: D = 1  →  Q = 1
    Flanco 2: D = 0  →  Q = 0
    Flanco 3: D = 0  →  Q = 0
    Flanco 4: D = 1  →  Q = 1
    Flanco 5: D = 1  →  Q = 1
    Flanco 6: D = 0  →  Q = 0
    
    Q    ───┬────┐          ┌────────┐
            │    └──────────┘        └───
          (sube en ↑1, baja en ↑2, sube en ↑4, baja en ↑6)

(b) FF-JK, flanco de BAJADA (↓), J = 1 constante, K = la señal dada.
    Estado inicial Q=0.
    
    Con J=1:
       K=0 → J=1,K=0 → SET   → Q = 1
       K=1 → J=1,K=1 → TOGGLE → Q = Q'
    
    Leemos K justo ANTES de cada flanco ↓:
    
    Flanco ↓1: K = 1  →  toggle:  Q: 0 → 1
    Flanco ↓2: K = 0  →  set:     Q = 1  (ya estaba)
    Flanco ↓3: K = 0  →  set:     Q = 1
    Flanco ↓4: K = 1  →  toggle:  Q: 1 → 0
    Flanco ↓5: K = 1  →  toggle:  Q: 0 → 1
    Flanco ↓6: K = 0  →  set:     Q = 1
    
    Q    ──┬───────────────┐   ┌────────────
           │               └───┘
           
    (Nota: con J=1 fijo, el flip-flop nunca se queda en 0 salvo
     inmediatamente después de un toggle desde 1 con K=1.)
```

---

## Examen 3 — Final (todos los módulos)
**Tiempo: 2 horas**

---

### Problema 1 (15 pts) — Sistemas numéricos y códigos
```
(a) Convierte 2AF₁₆ a decimal, binario y octal.
(b) Expresa 687₁₀ en BCD.
(c) Convierte 1101101₂ a código Gray.
(d) ¿Cuántos bits necesitas para direccionar 100 000 localidades?
```

**Solución:**
```
(a) 2AF₁₆:
    Decimal: 2×256 + 10×16 + 15 = 512 + 160 + 15 = 687₁₀
    Binario: 2=0010, A=1010, F=1111 → 001010101111₂ = 1010101111₂
    Octal:   agrupando de 3 en 3: 001 010 101 111 → 1257₈

(b) 687 en BCD:
    6 = 0110,  8 = 1000,  7 = 0111
    → 0110 1000 0111

(c) 1101101₂ a Gray:
    G6 = B6              = 1
    G5 = B6⊕B5 = 1⊕1 = 0
    G4 = B5⊕B4 = 1⊕0 = 1
    G3 = B4⊕B3 = 0⊕1 = 1
    G2 = B3⊕B2 = 1⊕1 = 0
    G1 = B2⊕B1 = 1⊕0 = 1
    G0 = B1⊕B0 = 0⊕1 = 1
    
    Gray: 1011011

(d) 2¹⁶ = 65 536  < 100 000  ✘
    2¹⁷ = 131 072 ≥ 100 000  ✔
    → 17 bits
```

---

### Problema 2 (20 pts) — Combinacional
```
Diseña un circuito que reciba un número BCD (0-9) y produzca su
complemento a 9 (9−N). Ejemplo: entrada 3 → salida 6.

(a) Tabla de verdad con don't cares.
(b) Simplifica las 4 salidas con Karnaugh.
(c) Implementa con el mínimo de compuertas.
```

**Solución:**
```
(a) TABLA DE VERDAD (entrada ABCD, salida WXYZ = 9 − ABCD):

    N │ A B C D │ 9−N │ W X Y Z
    --|---------|-----|--------
    0 │ 0 0 0 0 │  9  │ 1 0 0 1
    1 │ 0 0 0 1 │  8  │ 1 0 0 0
    2 │ 0 0 1 0 │  7  │ 0 1 1 1
    3 │ 0 0 1 1 │  6  │ 0 1 1 0
    4 │ 0 1 0 0 │  5  │ 0 1 0 1
    5 │ 0 1 0 1 │  4  │ 0 1 0 0
    6 │ 0 1 1 0 │  3  │ 0 0 1 1
    7 │ 0 1 1 1 │  2  │ 0 0 1 0
    8 │ 1 0 0 0 │  1  │ 0 0 0 1
    9 │ 1 0 0 1 │  0  │ 0 0 0 0
   10-15 │ ... │  X  │ X X X X   (don't care)

(b) MAPAS DE KARNAUGH:

    W = Σm(0,1) + d(10..15)
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  0   │
  AB=01  │  0   │  0   │  0   │  0   │
  AB=11  │  X   │  X   │  X   │  X   │
  AB=10  │  0   │  0   │  X   │  X   │
         └──────┴──────┴──────┴──────┘
    Grupo: m0, m1 (fila 00, columnas 00 y 01) → A'B'C'
    W = A'B'C'

    X = Σm(2,3,4,5) + d(10..15)
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  1   │  1   │   m3, m2
  AB=01  │  1   │  1   │  0   │  0   │   m4, m5
  AB=11  │  X   │  X   │  X   │  X   │
  AB=10  │  0   │  0   │  X   │  X   │
         └──────┴──────┴──────┴──────┘
    Grupos: m2,m3 → A'B'C
            m4,m5 → A'BC'
    X = A'B'C + A'BC' = A'(B ⊕ C)

    Y = Σm(2,3,6,7) + d(10..15)
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  1   │  1   │
  AB=01  │  0   │  0   │  1   │  1   │
  AB=11  │  X   │  X   │  X   │  X   │
  AB=10  │  0   │  0   │  X   │  X   │
         └──────┴──────┴──────┴──────┘
    Grupo: columnas 11 y 10, todas las filas (con don't cares) → C
    Y = C

    Z = Σm(0,2,4,6,8) + d(10..15)
        (todos los pares → D=0)
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  0   │  0   │  1   │
  AB=01  │  1   │  0   │  0   │  1   │
  AB=11  │  X   │  X   │  X   │  X   │
  AB=10  │  1   │  0   │  X   │  X   │
         └──────┴──────┴──────┴──────┘
    Grupo: columnas 00 y 10 (D=0) → D'
    Z = D'

(c) ECUACIONES FINALES:
    W = A'·B'·C'
    X = A'·(B ⊕ C)
    Y = C
    Z = D'
    
    IMPLEMENTACIÓN:
      Y  → cable directo (0 compuertas)
      Z  → 1 inversor
      W  → 3 inversores + 1 AND de 3 entradas
      X  → 1 XOR + 1 AND de 2 entradas (reusando A')
      
    Chips: 1× 7404 (inversores), 1× 7486 (XOR), 1× 74LS11 (AND de 3),
           1× 7408 (AND de 2)
    Total: 4 chips
    
    Observación elegante: el complemento a 9 de un dígito BCD también
    se puede obtener sumando el complemento a 2 con un 7483. Pero esta
    versión con compuertas es más barata.
```

---

### Problema 3 (25 pts) — Secuencial
```
Diseña un sistema de control de un elevador de 2 pisos:
  - Botón LLAMADA_1 (L1) y LLAMADA_2 (L2)
  - Sensores de posición PISO_1 (P1) y PISO_2 (P2)
  - Salidas: SUBIR (S), BAJAR (B), PUERTA (D)

Comportamiento:
  - En reposo en un piso, la puerta está abierta (D=1).
  - Al recibir una llamada del otro piso: cierra la puerta, se mueve,
    llega y abre la puerta.

(a) Diagrama de estados de Moore.
(b) Tabla de estados y asignación.
(c) Ecuaciones con FF-D.
```

**Solución:**
```
(a) ESTADOS:
    E0 = EN_PISO_1  (S=0, B=0, D=1)
    E1 = SUBIENDO   (S=1, B=0, D=0)
    E2 = EN_PISO_2  (S=0, B=0, D=1)
    E3 = BAJANDO    (S=0, B=1, D=0)

    DIAGRAMA:
                       L2=1
        ┌──────────────────────────────┐
        │                              ▼
    ┌───┴────┐                    ┌─────────┐
    │  E0    │                    │   E1    │
    │EN PISO1│                    │ SUBIENDO│
    │ D=1    │                    │  S=1    │
    └───▲────┘                    └────┬────┘
        │                              │ P2=1
        │ P1=1                         ▼
    ┌───┴────┐                    ┌─────────┐
    │  E3    │        L1=1        │   E2    │
    │BAJANDO │◄───────────────────│EN PISO2 │
    │ B=1    │                    │  D=1    │
    └────────┘                    └─────────┘

    TRANSICIONES:
      E0: L2=1 → E1     else → E0
      E1: P2=1 → E2     else → E1
      E2: L1=1 → E3     else → E2
      E3: P1=1 → E0     else → E3

(b) TABLA DE ESTADOS Y ASIGNACIÓN (Q1Q0):
    E0 = 00,  E1 = 01,  E2 = 11,  E3 = 10
    (Se elige asignación GRAY: solo cambia un bit entre estados
     consecutivos → menos glitches y lógica más simple)

    Presente │ Cond. │ Siguiente │ S │ B │ D
    ---------|-------|-----------|---|---|---
    00 (E0)  │ L2=1  │  01 (E1)  │ 0 │ 0 │ 1
    00 (E0)  │ L2=0  │  00 (E0)  │ 0 │ 0 │ 1
    01 (E1)  │ P2=1  │  11 (E2)  │ 1 │ 0 │ 0
    01 (E1)  │ P2=0  │  01 (E1)  │ 1 │ 0 │ 0
    11 (E2)  │ L1=1  │  10 (E3)  │ 0 │ 0 │ 1
    11 (E2)  │ L1=0  │  11 (E2)  │ 0 │ 0 │ 1
    10 (E3)  │ P1=1  │  00 (E0)  │ 0 │ 1 │ 0
    10 (E3)  │ P1=0  │  10 (E3)  │ 0 │ 1 │ 0

(c) ECUACIONES CON FF-D:

    D1 = Q1⁺:  vale 1 en:
        (01, P2=1) → 11    →  Q1'·Q0·P2
        (11, L1=1) → 10    →  Q1·Q0·L1
        (11, L1=0) → 11    →  Q1·Q0·L1'
        (10, P1=0) → 10    →  Q1·Q0'·P1'
        
        D1 = Q1'·Q0·P2 + Q1·Q0·(L1 + L1') + Q1·Q0'·P1'
           = Q1'·Q0·P2 + Q1·Q0 + Q1·Q0'·P1'
           
        Simplificando: Q1·Q0 + Q1·Q0'·P1' = Q1·(Q0 + Q0'·P1') 
                                          = Q1·(Q0 + P1')
        
        D1 = Q1'·Q0·P2 + Q1·(Q0 + P1')

    D0 = Q0⁺:  vale 1 en:
        (00, L2=1) → 01    →  Q1'·Q0'·L2
        (01, P2=1) → 11    →  Q1'·Q0·P2
        (01, P2=0) → 01    →  Q1'·Q0·P2'
        (11, L1=0) → 11    →  Q1·Q0·L1'
        
        D0 = Q1'·Q0'·L2 + Q1'·Q0·(P2 + P2') + Q1·Q0·L1'
           = Q1'·Q0'·L2 + Q1'·Q0 + Q1·Q0·L1'
           
        D0 = Q1'·(Q0'·L2 + Q0) + Q1·Q0·L1'
           = Q1'·(Q0 + L2) + Q1·Q0·L1'      (absorción 2)

    SALIDAS (Moore):
        S = Q1'·Q0        (solo en E1 = 01)
        B = Q1·Q0'        (solo en E3 = 10)
        D = (Q1 ⊙ Q0)     (en E0=00 y E2=11, donde Q1 y Q0 coinciden)
          = (Q1 ⊕ Q0)'    ← ¡un XNOR!

    NOTAS DE INGENIERÍA:
      - L1, L2, P1 y P2 deben pasar por antirrebote y sincronizador.
      - S y B nunca deben activarse simultáneamente. Con esta asignación
        es imposible por construcción, pero conviene agregar el
        enclavamiento: S_real = S·B',  B_real = B·S'.
      - Falta manejar la llamada al piso donde ya está el elevador
        (no hace nada, correcto) y las llamadas pendientes durante el
        movimiento (requeriría estados adicionales o un registro de
        llamadas).
```

---

### Problema 4 (20 pts) — Memorias
```
Un sistema con bus de 16 bits de dirección requiere:
   ROM de 8K en 0000H
   RAM de 8K en 2000H
   RAM de 8K en 4000H
   2 puertos de E/S en 8000H y 8001H

(a) Determina las condiciones de selección de cada dispositivo.
(b) Diseña la decodificación con un 74138.
(c) Da el mapa de memoria completo.
```

**Solución:**
```
(a) 8K = 2¹³ → cada chip usa A0..A12 (13 líneas)
    El sistema tiene A0..A15, así que A13, A14, A15 quedan libres
    para decodificar.

    ROM (0000H - 1FFFH):
       0000H = 0000 0000 0000 0000
       1FFFH = 0001 1111 1111 1111
       A15=0, A14=0, A13=0  →  condición:  A15'·A14'·A13'

    RAM1 (2000H - 3FFFH):
       2000H = 0010 0000 0000 0000
       3FFFH = 0011 1111 1111 1111
       A15=0, A14=0, A13=1  →  condición:  A15'·A14'·A13

    RAM2 (4000H - 5FFFH):
       4000H = 0100 0000 0000 0000
       5FFFH = 0101 1111 1111 1111
       A15=0, A14=1, A13=0  →  condición:  A15'·A14·A13'

    PUERTOS (8000H y 8001H):
       8000H = 1000 0000 0000 0000
       A15=1, A14=0, A13=0  →  condición: A15·A14'·A13'
       El bit A0 distingue entre los dos puertos.

(b) DECODIFICACIÓN CON 74138:
    Conectando A15→C, A14→B, A13→A
    G1=1, G2A'=0, G2B'=0 (habilitado)

    Salida │ A15 A14 A13 │ Rango         │ Dispositivo
    -------|-------------|---------------|-------------
      Y0'  │  0   0   0  │ 0000H - 1FFFH │  ROM        ✔
      Y1'  │  0   0   1  │ 2000H - 3FFFH │  RAM1       ✔
      Y2'  │  0   1   0  │ 4000H - 5FFFH │  RAM2       ✔
      Y3'  │  0   1   1  │ 6000H - 7FFFH │  (libre)
      Y4'  │  1   0   0  │ 8000H - 9FFFH │  PUERTOS    ✔
      Y5'  │  1   0   1  │ A000H - BFFFH │  (libre)
      Y6'  │  1   1   0  │ C000H - DFFFH │  (libre)
      Y7'  │  1   1   1  │ E000H - FFFFH │  (libre)

    Para los DOS puertos se necesita decodificación adicional:
       CS_puerto0' = Y4' + A0        (activo cuando Y4'=0 y A0=0)
       CS_puerto1' = Y4' + A0'       (activo cuando Y4'=0 y A0=1)
       
       (Se implementa con dos compuertas OR, o con un 74139 
        habilitado por Y4'.)
        
    ⚠️ Nota: esta es DECODIFICACIÓN PARCIAL para los puertos.
       El puerto 0 responde en 8000H, 8002H, 8004H, ..., 9FFEH
       (todas las direcciones pares del rango). Es aceptable en
       sistemas pequeños donde sobra espacio de direcciones.

(c) MAPA DE MEMORIA:

    ┌──────────────────────────────────┐ FFFFH
    │                                  │
    │           LIBRE (24K)            │
    │                                  │
    ├──────────────────────────────────┤ A000H
    │        PUERTOS (imágenes)        │
    │       Puerto0: direcc. pares     │
    │       Puerto1: direcc. impares   │
    ├──────────────────────────────────┤ 8000H
    │                                  │
    │           LIBRE (8K)             │
    ├──────────────────────────────────┤ 6000H
    │           RAM2 (8K)              │
    ├──────────────────────────────────┤ 4000H
    │           RAM1 (8K)              │
    ├──────────────────────────────────┤ 2000H
    │           ROM (8K)               │
    └──────────────────────────────────┘ 0000H
```

---

### Problema 5 (20 pts) — Conversión A/D
```
Se desea medir la posición de un cilindro neumático de 500 mm de
carrera con un potenciómetro lineal que entrega 0-5 V.

(a) ¿Cuántos bits necesita el ADC para tener resolución de 0.5 mm?
(b) Con un ADC de 10 bits y V_ref = 5 V, ¿cuál es la resolución real
    en mm?
(c) Si el cilindro se mueve a 1 m/s, ¿a qué frecuencia mínima hay que
    muestrear para no perder más de 1 mm de posición entre muestras?
(d) Simula una conversión SAR de 4 bits para V_in = 3.0 V.
```

**Solución:**
```
(a) Niveles necesarios = 500 mm / 0.5 mm = 1000 niveles
    
    2⁹  = 512  < 1000  ✘
    2¹⁰ = 1024 ≥ 1000  ✔
    
    → 10 bits mínimo

(b) Con 10 bits: 1024 niveles (códigos 0 a 1023)
    
    Resolución = 500 mm / 1023 = 0.4888 mm  ✔ (mejor que los 0.5 mm pedidos)
    
    Resolución en voltaje = 5 V / 1023 = 4.888 mV

(c) A 1 m/s = 1000 mm/s.
    Para que entre muestras no se mueva más de 1 mm:
    
    Δt = 1 mm / 1000 mm/s = 0.001 s = 1 ms
    
    f_muestreo ≥ 1/0.001 = 1000 Hz = 1 kHz
    
    → El ADC debe convertir en menos de 1 ms (es fácil: un SAR de
      10 bits con reloj de 1 MHz tarda ~10 µs).
      
    Nota sobre Nyquist: la señal de posición no es senoidal, pero
    el criterio de "no perder más de X de resolución entre muestras"
    es el que gobierna en sistemas de control, y es más restrictivo
    que Nyquist en este caso.

(d) SAR de 4 bits, V_ref = 5 V, V_in = 3.0 V
    Resolución = 5/16 = 0.3125 V
    
    Paso 1 — bit 3: código 1000 = 8
       V_DAC = 5 × 8/16 = 2.500 V
       ¿2.500 ≤ 3.0?  SÍ  →  bit 3 = 1
       Parcial: 1000
       
    Paso 2 — bit 2: código 1100 = 12
       V_DAC = 5 × 12/16 = 3.750 V
       ¿3.750 ≤ 3.0?  NO  →  bit 2 = 0
       Parcial: 1000
       
    Paso 3 — bit 1: código 1010 = 10
       V_DAC = 5 × 10/16 = 3.125 V
       ¿3.125 ≤ 3.0?  NO  →  bit 1 = 0
       Parcial: 1000
       
    Paso 4 — bit 0: código 1001 = 9
       V_DAC = 5 × 9/16 = 2.8125 V
       ¿2.8125 ≤ 3.0?  SÍ  →  bit 0 = 1
       
    RESULTADO: 1001 = 9
       Voltaje representado: 9 × 0.3125 = 2.8125 V
       Error: 3.0 − 2.8125 = 0.1875 V  (menor que 1 LSB = 0.3125 V)  ✔
       
       Posición correspondiente: (9/15) × 500 = 300 mm
       (Posición real: (3.0/5) × 500 = 300 mm)  ✔
```

---

**Siguiente:** [`15-formulario.md`](15-formulario.md)
