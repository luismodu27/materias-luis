# Módulo 01 — Sistemas numéricos y códigos

> **Peso en la materia:** ~10 % de la calificación, pero el 100 % de los módulos
> siguientes lo usan. Si conviertes bases lento, sufres todo el semestre.

---

## Índice
1. [Qué es realmente un sistema posicional](#1-qué-es-realmente-un-sistema-posicional)
2. [Binario](#2-binario)
3. [Octal y hexadecimal](#3-octal-y-hexadecimal)
4. [Conversiones: todas las combinaciones](#4-conversiones-todas-las-combinaciones)
5. [Aritmética binaria](#5-aritmética-binaria)
6. [Números con signo](#6-números-con-signo)
7. [Números fraccionarios](#7-números-fraccionarios)
8. [Códigos: BCD, Gray, ASCII, paridad](#8-códigos)
9. [Ejercicios](#-ejercicios)

---

## 1. Qué es realmente un sistema posicional

### Idea central
Un número no es más que una suma de potencias de la base, donde cada dígito dice
"cuántas veces" va esa potencia. Esto es cierto en base 10, en base 2 y en cualquier
otra. Si entiendes esto, ya no necesitas memorizar reglas de conversión.

### Desarrollo

Cuando escribes **3506** en decimal, lo que realmente estás escribiendo es:

```
   3      5      0      6
   │      │      │      │
   ×10³   ×10²   ×10¹   ×10⁰
   │      │      │      │
  3000 + 500 +   0  +   6   = 3506
```

La regla general para cualquier base **b**:

```
N = dₙ·bⁿ + ... + d₂·b² + d₁·b¹ + d₀·b⁰
```

Y las reglas universales:

- Los dígitos válidos van de **0** hasta **b−1**. (En base 10: 0–9. En base 2: 0–1.
  En base 16: 0–15, y como no hay símbolos para 10–15, se usan A–F.)
- El dígito de más a la izquierda es el **más significativo (MSB)**.
- El de más a la derecha es el **menos significativo (LSB)**.

### Las cuatro bases que usarás

| Base | Nombre | Dígitos | Por qué existe |
|---|---|---|---|
| 2 | Binario | 0, 1 | Es lo que el hardware puede hacer físicamente |
| 8 | Octal | 0–7 | Legado; agrupa binario de 3 en 3 |
| 10 | Decimal | 0–9 | Es lo que los humanos usamos |
| 16 | Hexadecimal | 0–9, A–F | Agrupa binario de 4 en 4. **El más usado en la práctica** |

### Notación
Para no confundirte, indica siempre la base:

```
1010₂  = 1010 en binario  (también: 0b1010, o 1010B)
1010₁₀ = mil diez         (también: 1010D)
1010₁₆ = 1010 en hex      (también: 0x1010, o 1010H)
```

**Cuidado:** `10` significa cosas distintas en cada base. En binario `10₂` = 2. En
octal `10₈` = 8. En hex `10₁₆` = 16. Regla mnemotécnica: **"10" siempre vale la
base.**

---

## 2. Binario

### Por qué el hardware es binario
Un transistor (módulo 00, sección 6) solo tiene dos estados confiables: conduce o no
conduce. Distinguir 2 niveles es robusto ante el ruido; distinguir 10 niveles
(0.5 V de separación) sería una pesadilla de errores. Por eso la electrónica es
binaria: **es lo más fácil de hacer bien**.

### Vocabulario obligatorio

| Término | Significado |
|---|---|
| **bit** | Un dígito binario (BInary digiT). Vale 0 o 1. |
| **nibble** | 4 bits. Justo lo que cabe en un dígito hexadecimal. |
| **byte** | 8 bits. Representa 0–255 sin signo. |
| **word (palabra)** | Depende de la arquitectura: 16, 32 o 64 bits. |
| **MSB** | *Most Significant Bit* — el de la izquierda, el de mayor peso. |
| **LSB** | *Least Significant Bit* — el de la derecha, el de menor peso. |

### Los pesos de cada posición

```
Posición:   7    6    5    4    3    2    1    0
Peso:      128   64   32   16    8    4    2    1
           2⁷   2⁶   2⁵   2⁴   2³   2²   2¹   2⁰
           MSB                                LSB
```

**Memoriza esa fila de pesos.** `128 64 32 16 8 4 2 1`. Con eso conviertes cualquier
byte a decimal mentalmente.

---

## 3. Octal y hexadecimal

### Por qué existen
`11010110₂` es incómodo de leer, escribir y dictar. En hexadecimal es `D6`. Misma
información, 4 veces menos caracteres, y la traducción es **directa** (no hay que
hacer divisiones).

### Tabla maestra — memorízala completa

| Dec | Bin (4 bits) | Hex | Oct (3 bits) |
|---|---|---|---|
| 0 | 0000 | 0 | 000 → 0 |
| 1 | 0001 | 1 | 001 → 1 |
| 2 | 0010 | 2 | 010 → 2 |
| 3 | 0011 | 3 | 011 → 3 |
| 4 | 0100 | 4 | 100 → 4 |
| 5 | 0101 | 5 | 101 → 5 |
| 6 | 0110 | 6 | 110 → 6 |
| 7 | 0111 | 7 | 111 → 7 |
| 8 | 1000 | 8 | |
| 9 | 1001 | 9 | |
| 10 | 1010 | **A** | |
| 11 | 1011 | **B** | |
| 12 | 1100 | **C** | |
| 13 | 1101 | **D** | |
| 14 | 1110 | **E** | |
| 15 | 1111 | **F** | |

**Trucos para memorizar el hex:**

- `A = 10` (la A es la 1ª letra → 10)
- `C = 12` (**C**e = doce, o "**C**ount... 12 en un reloj")
- `F = 15` = `1111` (**F**ull, todos los bits en 1)
- `8 = 1000` (solo el MSB)

---

## 4. Conversiones: todas las combinaciones

Hay 6 pares de bases × 2 direcciones. Pero en realidad solo hay **3 técnicas**.

---

### 4.1 Binario → Decimal (suma de pesos)

**Técnica:** suma los pesos donde hay un 1.

**Ejemplo: `10110101₂` → decimal**

```
Bit:     1    0    1    1    0    1    0    1
Peso:  128   64   32   16    8    4    2    1
        ↓         ↓    ↓         ↓         ↓
       128   +   32 + 16   +    4    +    1   = 181

Resultado: 10110101₂ = 181₁₀
```

**Verificación rápida:** el número tiene 8 bits y el MSB está en 1, así que debe
estar entre 128 y 255. 181 cae ahí. ✔

---

### 4.2 Decimal → Binario (dos métodos)

#### Método A: divisiones sucesivas entre 2 (el formal, el que piden en examen)

**Ejemplo: `181₁₀` → binario**

```
181 ÷ 2 = 90   residuo 1   ← LSB (el primero que sale)
 90 ÷ 2 = 45   residuo 0
 45 ÷ 2 = 22   residuo 1
 22 ÷ 2 = 11   residuo 0
 11 ÷ 2 =  5   residuo 1
  5 ÷ 2 =  2   residuo 1
  2 ÷ 2 =  1   residuo 0
  1 ÷ 2 =  0   residuo 1   ← MSB (el último que sale)

Se lee DE ABAJO HACIA ARRIBA:  10110101₂  ✔
```

> **⚠️ Error clásico:** leer los residuos de arriba hacia abajo. Siempre es al revés.
> Mnemotecnia: *"el primer residuo es el bit menos importante"*.

#### Método B: restas de pesos (el rápido, para hacerlo mental)

**Ejemplo: `181₁₀` → binario**

```
¿Cabe 128 en 181?  SÍ  → bit=1,  181−128 = 53
¿Cabe  64 en  53?  NO  → bit=0
¿Cabe  32 en  53?  SÍ  → bit=1,   53−32  = 21
¿Cabe  16 en  21?  SÍ  → bit=1,   21−16  =  5
¿Cabe   8 en   5?  NO  → bit=0
¿Cabe   4 en   5?  SÍ  → bit=1,    5−4   =  1
¿Cabe   2 en   1?  NO  → bit=0
¿Cabe   1 en   1?  SÍ  → bit=1,    1−1   =  0  ✔ (llegó a cero, correcto)

Leyendo en orden:  1 0 1 1 0 1 0 1  =  10110101₂  ✔
```

El método B es **mucho más rápido** con práctica y se verifica solo (si no llegas
exactamente a 0, te equivocaste).

---

### 4.3 Binario ↔ Hexadecimal (agrupar de 4 en 4) — ¡Sin cuentas!

**Regla:** cada dígito hex = exactamente 4 bits. Agrupa **desde la derecha**.

**Binario → Hex. Ejemplo: `110110101₂`**

```
Paso 1 — Agrupar de 4 en 4 DESDE LA DERECHA:
         1 1011 0101
         
Paso 2 — Rellenar con ceros a la IZQUIERDA el grupo incompleto:
         0001 1011 0101
         
Paso 3 — Traducir cada grupo con la tabla maestra:
         0001 = 1     1011 = B     0101 = 5
         
Resultado:  1B5₁₆   ✔
```

**Hex → Binario. Ejemplo: `2F9₁₆`**

```
2 → 0010
F → 1111
9 → 1001

Resultado:  0010 1111 1001₂  =  1011111001₂  (quitando ceros a la izquierda)  ✔
```

> **Este es el motivo por el que existe el hexadecimal.** No hay divisiones, no hay
> multiplicaciones, es puro reemplazo de tabla. Por eso todo el mundo en la industria
> escribe las direcciones de memoria y los registros en hex.

---

### 4.4 Binario ↔ Octal (agrupar de 3 en 3)

Idéntico al anterior, pero con grupos de 3 bits (porque 8 = 2³).

```
110110101₂  →  agrupar de 3 en 3 desde la derecha:  110 110 101
               traducir:                              6   6   5
               Resultado:  665₈  ✔
```

---

### 4.5 Hexadecimal → Decimal

**Ejemplo: `2F9₁₆` → decimal**

```
   2       F        9
   ×16²    ×16¹     ×16⁰
   ×256    ×16      ×1
   
   2×256 + 15×16 + 9×1
   = 512  +  240  + 9
   = 761₁₀   ✔
```

Pesos de hex que conviene memorizar: `1, 16, 256, 4096, 65536`.

---

### 4.6 Decimal → Hexadecimal

**Ejemplo: `761₁₀` → hex**

```
761 ÷ 16 = 47   residuo 9   → 9      ← dígito menos significativo
 47 ÷ 16 =  2   residuo 15  → F
  2 ÷ 16 =  0   residuo 2   → 2      ← dígito más significativo

Leyendo de abajo hacia arriba:  2F9₁₆  ✔
```

**Método alternativo (más rápido y a prueba de errores):**
```
Decimal → Binario → Hex

761 → 1011111001₂ → 0010 1111 1001 → 2F9₁₆  ✔
```
Aprovecha que ya dominas las dos conversiones fáciles. Muchos exámenes aceptan este
camino y es más difícil equivocarse.

---

### 4.7 Mapa completo de rutas

```
                    (divisiones sucesivas)
       DECIMAL  ←──────────────────────────→  BINARIO
          ↑                                    ↑   ↑
          │ (pesos ×16)                        │   │ agrupa 3
          │                        agrupa 4    │   │
          ↓                                    ↓   ↓
         HEX  ←──────────────────────────→   (bin)  OCTAL

  REGLA PRÁCTICA: si dudas, pasa SIEMPRE por BINARIO.
  Binario ↔ Hex y Binario ↔ Octal no requieren cuentas.
```

---

## 5. Aritmética binaria

### 5.1 Suma binaria

Solo hay 4 casos que memorizar:

```
  0 + 0 = 0
  0 + 1 = 1
  1 + 0 = 1
  1 + 1 = 10    ← escribe 0, LLEVAS 1  (esto se llama ACARREO / carry)
  
  Y con acarreo previo:
  1 + 1 + 1 = 11   ← escribe 1, llevas 1
```

**Ejemplo resuelto: `1011₂ + 1101₂`**

```
Acarreos:  1 1 1 1
             1 0 1 1     (11 en decimal)
           + 1 1 0 1     (13 en decimal)
           ─────────
           1 1 0 0 0     (24 en decimal)  ✔ 11+13 = 24 ✔

Columna por columna, de derecha a izquierda:
  Col 0:  1+1 = 10  → escribo 0, llevo 1
  Col 1:  1+0+1(acarreo) = 10 → escribo 0, llevo 1
  Col 2:  0+1+1(acarreo) = 10 → escribo 0, llevo 1
  Col 3:  1+1+1(acarreo) = 11 → escribo 1, llevo 1
  Col 4:  el acarreo final → 1
```

**Verifica siempre en decimal.** Es gratis y detecta el 100 % de tus errores.

### 5.2 Resta binaria

```
  0 − 0 = 0
  1 − 0 = 1
  1 − 1 = 0
  0 − 1 = 1  con PRÉSTAMO (borrow) de la columna izquierda
```

**Ejemplo: `1101₂ − 1011₂`**

```
   1 1 0 1     (13)
 − 1 0 1 1     (11)
 ─────────
   0 0 1 0     ( 2)  ✔

  Col 0: 1−1 = 0
  Col 1: 0−1 → pido prestado a la col 2. Col 2 tiene 1, se vuelve 0.
              Ahora: 10−1 = 1
  Col 2: (ya es 0) 0−0 = 0
  Col 3: 1−1 = 0
```

> **En la práctica, el hardware NO resta.** Suma el complemento a 2 (sección 6). Un
> solo circuito sumador hace las dos operaciones. Esa es la razón por la que el
> complemento a 2 es tan importante.

### 5.3 Multiplicación binaria

Es más fácil que en decimal, porque solo multiplicas por 0 o por 1.

```
        1 0 1 1      (11)
      ×   1 1 0      ( 6)
      ───────────
        0 0 0 0      ← 1011 × 0
      1 0 1 1        ← 1011 × 1, desplazado 1
    1 0 1 1          ← 1011 × 1, desplazado 2
    ───────────
    1 0 0 0 0 1 0    (66)  ✔  11 × 6 = 66 ✔
```

**Atajo de oro:** multiplicar por 2 = **desplazar un lugar a la izquierda**.
Dividir entre 2 = **desplazar un lugar a la derecha**. Esto se usa constantemente en
microcontroladores porque es la operación más barata que existe.

```
  1011₂ (11)  <<1  =  10110₂ (22)
  1011₂ (11)  >>1  =   101₂  (5, se pierde el residuo)
```

---

## 6. Números con signo

> **Aquí es donde se cae más gente en el primer parcial.** Léelo con calma.

### El problema
Un cable solo tiene 0 o 1. No existe un "cable de signo menos". Hay que inventar una
convención para representar negativos usando solo bits.

### 6.1 Signo-magnitud (la forma ingenua)

El MSB es el signo: `0` = positivo, `1` = negativo. El resto es la magnitud.

```
Con 4 bits:
  0101 =  +5
  1101 =  −5
  
  Rango: −7 a +7
```

**Problemas que lo descartaron:**

1. Hay **dos ceros**: `0000` = +0 y `1000` = −0. Absurdo y problemático.
2. La suma no funciona directamente: `0101 + 1101` (5 + (−5)) da `10010`, no 0.
   Necesitarías circuitos separados para sumar y restar.

### 6.2 Complemento a 1

Se invierten todos los bits del número positivo.

```
  +5 = 0101
  −5 = 1010    (cada bit invertido)
```

Sigue teniendo dos ceros (`0000` y `1111`). También descartado.

### 6.3 Complemento a 2 — **el que se usa en el 100 % de las computadoras**

**Procedimiento para obtener el negativo:**

```
PASO 1: Invierte todos los bits (complemento a 1)
PASO 2: Súmale 1
```

**Ejemplo: representar −5 en 4 bits**
```
  +5           =  0101
  Invertir     =  1010
  Sumar 1      =  1011
  
  −5 = 1011₂ (en complemento a 2, 4 bits)  ✔
```

**Verificación (la prueba definitiva): si sumas +5 y −5 debe dar 0.**
```
    0 1 0 1    (+5)
  + 1 0 1 1    (−5)
  ─────────
  1 0 0 0 0    ← el acarreo final SE DESCARTA (solo tenemos 4 bits)
    0 0 0 0    = 0  ✔✔✔  ¡Funciona!
```

### El truco rápido para complemento a 2 (sin invertir bit por bit)

```
Desde la derecha: copia los bits tal cual HASTA el primer 1 inclusive.
                  A partir de ahí, invierte todo lo que queda.

Ejemplo: 0110 1000
         
         0110 1000
              ↑↑↑↑  copia "1000" tal cual (hasta el primer 1)
         ↑↑↑↑       invierte "0110" → "1001"
         
         Resultado: 1001 1000  ✔
```

### Tabla completa de 4 bits en complemento a 2

| Binario | Sin signo | Con signo (C2) |
|---|---|---|
| 0000 | 0 | 0 |
| 0001 | 1 | +1 |
| 0010 | 2 | +2 |
| 0011 | 3 | +3 |
| 0100 | 4 | +4 |
| 0101 | 5 | +5 |
| 0110 | 6 | +6 |
| 0111 | 7 | **+7 (máximo)** |
| 1000 | 8 | **−8 (mínimo)** |
| 1001 | 9 | −7 |
| 1010 | 10 | −6 |
| 1011 | 11 | −5 |
| 1100 | 12 | −4 |
| 1101 | 13 | −3 |
| 1110 | 14 | −2 |
| 1111 | 15 | −1 |

**Observaciones que se preguntan en examen:**

- Rango con n bits: **de −2ⁿ⁻¹ hasta +2ⁿ⁻¹−1**. Con 4 bits: −8 a +7.
- Hay **un solo cero**. ✔
- El rango es **asimétrico**: hay un negativo más que positivos.
- `1111` siempre es **−1** (en cualquier cantidad de bits). Buen dato de verificación.
- El MSB sigue indicando el signo (1 = negativo), pero **no es un bit de signo**: es
  un bit con peso **negativo** (−2ⁿ⁻¹).

### Cómo leer un número en complemento a 2

**Método del peso negativo (el más elegante):**
```
El MSB tiene peso NEGATIVO. Los demás son normales.

1011 con 4 bits:
   1      0     1     1
  ×(−8)   ×4    ×2    ×1
  = −8  +  0  + 2  +  1  =  −5   ✔
```

**Método alternativo:** si el MSB es 1, aplica complemento a 2 otra vez para obtener
la magnitud, y ponle el signo menos.
```
1011 → MSB=1 → es negativo
       Complemento a 2 de 1011: invertir=0100, +1 = 0101 = 5
       Por lo tanto 1011 = −5  ✔
```

### Suma y resta con complemento a 2

**La gran ventaja: A − B se calcula como A + (−B). Un solo circuito.**

**Ejemplo: `7 − 5` en 4 bits**
```
  +7 = 0111
  −5 = 1011   (calculado arriba)
  
    0 1 1 1
  + 1 0 1 1
  ─────────
  1 0 0 1 0   → descartar acarreo → 0010 = +2  ✔  (7−5=2)
```

### Desbordamiento (overflow) — pregunta obligada de examen

Ocurre cuando el resultado **no cabe** en los bits disponibles.

```
Ejemplo con 4 bits:  +5 + +4 = +9,  pero el máximo es +7

    0 1 0 1   (+5)
  + 0 1 0 0   (+4)
  ─────────
    1 0 0 1   → interpretado como C2 esto es −7,  ¡MAL!  ✘
```

**Reglas para detectar overflow (memorízalas):**

```
REGLA 1 (por signos):
  positivo + positivo = negativo   →  OVERFLOW
  negativo + negativo = positivo   →  OVERFLOW
  positivo + negativo              →  NUNCA hay overflow

REGLA 2 (por acarreos, la que implementa el hardware):
  OVERFLOW = acarreo_hacia_el_MSB  ⊕  acarreo_saliente_del_MSB
  
  Si son iguales     → no hay overflow
  Si son diferentes  → SÍ hay overflow
```

**Verificando el ejemplo con la Regla 2:**
```
    (1)← acarreo que ENTRA al MSB
    0 1 0 1
  + 0 1 0 0
  ─────────
   (0)1 0 0 1
    ↑
    acarreo que SALE del MSB = 0
    
  Entra 1, sale 0  →  1 ⊕ 0 = 1  →  ¡OVERFLOW!  ✔ (coincide)
```

> **⚠️ No confundas acarreo (carry) con desbordamiento (overflow).**
>
> - **Carry** importa en aritmética **sin signo**.
> - **Overflow** importa en aritmética **con signo**.
> - Un mismo resultado puede tener carry sin overflow y viceversa.

### Extensión de signo

Si necesitas pasar un número de 4 bits a 8 bits **conservando su valor con signo**,
repites el MSB:

```
  0101 (+5)  →  0000 0101  (rellenas con 0)
  1011 (−5)  →  1111 1011  (rellenas con 1)  ← ¡No con ceros!
  
Verificación de 1111 1011 con pesos:
  −128 + 64+32+16+8 + 0 + 2 + 1 = −128 + 123 = −5  ✔
```

---

## 7. Números fraccionarios

### Parte fraccionaria en binario

Los pesos a la derecha del punto son potencias negativas de 2:

```
Posición:    .  −1     −2      −3      −4
Peso:          2⁻¹    2⁻²     2⁻³     2⁻⁴
             = 0.5   0.25   0.125  0.0625
```

**Binario → Decimal. Ejemplo: `101.101₂`**
```
Parte entera:   1×4 + 0×2 + 1×1     = 5
Parte fracc.:   1×0.5 + 0×0.25 + 1×0.125 = 0.625

Resultado: 5.625₁₀  ✔
```

**Decimal → Binario (parte fraccionaria): multiplicaciones sucesivas por 2**

**Ejemplo: `0.625₁₀` → binario**
```
0.625 × 2 = 1.25   → parte entera 1  ← primer bit después del punto
0.25  × 2 = 0.50   → parte entera 0
0.5   × 2 = 1.00   → parte entera 1
0.0   → terminó ✔

Se lee DE ARRIBA HACIA ABAJO (¡al revés que la parte entera!):  0.101₂  ✔
```

> **⚠️ Doble trampa de examen:**
>
> - Parte **entera** → divisiones → residuos **de abajo hacia arriba**
> - Parte **fraccionaria** → multiplicaciones → enteros **de arriba hacia abajo**

**Ejemplo con fracción periódica: `0.1₁₀` → binario**
```
0.1 × 2 = 0.2 → 0
0.2 × 2 = 0.4 → 0
0.4 × 2 = 0.8 → 0
0.8 × 2 = 1.6 → 1
0.6 × 2 = 1.2 → 1
0.2 × 2 = 0.4 → 0   ← ¡ya se repitió el 0.2! Es PERIÓDICO
...

0.1₁₀ = 0.0001100110011..._2  (infinito)
```

**Esto explica algo que viste en Programación Básica y en Métodos Numéricos:**
```python
>>> 0.1 + 0.2
0.30000000000000004
```
No es un bug. Es que **0.1 no tiene representación binaria exacta**, igual que 1/3 no
la tiene en decimal. Es el origen del error de redondeo que estudiaste en Métodos
Numéricos.

### Punto fijo vs. punto flotante (nivel introductorio)

| | Punto fijo | Punto flotante (IEEE 754) |
|---|---|---|
| Idea | El punto siempre está en la misma posición | Notación científica binaria: `±M × 2^E` |
| Ejemplo | Q8.8: 8 bits enteros, 8 fraccionarios | float32: 1 signo, 8 exponente, 23 mantisa |
| Ventaja | Rápido, hardware simple | Rango enorme |
| Uso | Microcontroladores, DSP, control | PC, cálculo científico |

En Mecatrónica trabajarás mucho con **punto fijo** en microcontroladores sin FPU,
porque es mucho más rápido.

---

## 8. Códigos

Un *código* es una convención para representar información con bits. Binario puro es
solo uno de ellos.

### 8.1 BCD (Decimal Codificado en Binario)

**Idea:** cada dígito decimal se codifica por separado en 4 bits.

```
  Decimal:      4      9      2
  BCD:        0100   1001   0010
  
  492₁₀ en BCD = 0100 1001 0010
  492₁₀ en binario puro = 111101100   ← ¡Son distintos!
```

**Combinaciones prohibidas:** `1010` a `1111` (10 al 15) **no existen en BCD**. Solo
se usan 10 de las 16 combinaciones posibles, por eso BCD desperdicia espacio.

**¿Para qué sirve entonces?** Para **displays de 7 segmentos, relojes digitales,
multímetros y básculas**: cualquier cosa que muestre números a un humano. Convertir
binario puro a decimal para mostrarlo requiere divisiones; en BCD es directo.

**Suma en BCD (regla especial):**
```
Si al sumar dos dígitos BCD el resultado es > 9, hay que SUMAR 6 (0110)
para corregir.

Ejemplo: 7 + 5
    0111  (7)
  + 0101  (5)
  ──────
    1100  = 12 → ¡inválido en BCD!
  + 0110  ← corrección: sumar 6
  ──────
  1 0010  →  acarreo 1, dígito 2  →  "12" en BCD  ✔
```

### 8.2 Código Gray (código reflejado)

**Propiedad clave:** entre dos valores consecutivos **cambia exactamente un bit**.

| Decimal | Binario | Gray |
|---|---|---|
| 0 | 000 | 000 |
| 1 | 001 | 001 |
| 2 | 010 | 011 |
| 3 | 011 | 010 |
| 4 | 100 | 110 |
| 5 | 101 | 111 |
| 6 | 110 | 101 |
| 7 | 111 | 100 |

**Por qué importa (y mucho, en Mecatrónica):**

Imagina un **encoder absoluto** de un motor. En binario, pasar de 3 (`011`) a 4
(`100`) requiere que **los 3 bits cambien a la vez**. Físicamente eso nunca ocurre
simultáneamente; durante unos nanosegundos podrías leer `111` (=7) o `000` (=0). Tu
control creería que el eje saltó de golpe. Con Gray, solo cambia un bit → **nunca hay
lecturas intermedias falsas**.

**Conversión Binario → Gray:**
```
El MSB se copia igual.
Cada bit siguiente = XOR del bit binario actual con el bit binario anterior.

Binario:  1 0 1 1 0
          │ ╲ ╲ ╲ ╲
G3 = B3        = 1
G2 = B3 ⊕ B2 = 1⊕0 = 1
G1 = B2 ⊕ B1 = 0⊕1 = 1
G0 = B1 ⊕ B0 = 1⊕1 = 0
G(-1)=B0 ⊕ B(-1) = 1⊕0 = 1

Gray:     1 1 1 0 1
```

**Conversión Gray → Binario:**
```
El MSB se copia igual.
Cada bit siguiente = XOR del bit Gray actual con el bit BINARIO ya calculado.

Gray:    1 1 1 0 1
B4 = G4              = 1
B3 = B4 ⊕ G3 = 1⊕1 = 0
B2 = B3 ⊕ G2 = 0⊕1 = 1
B1 = B2 ⊕ G1 = 1⊕0 = 1
B0 = B1 ⊕ G0 = 1⊕1 = 0

Binario: 1 0 1 1 0   ✔ (coincide con el original)
```

**También lo usarás en:** los mapas de Karnaugh del módulo 03. El orden de las
columnas (`00, 01, 11, 10`) **es código Gray**, y esa es exactamente la razón por la
que el mapa funciona.

### 8.3 ASCII

Codifica caracteres en 7 bits (128 símbolos). Extendido a 8 bits (256).

**Los rangos que debes recordar:**

| Carácter | Decimal | Hex | Binario |
|---|---|---|---|
| `'0'` | 48 | 0x30 | 0011 0000 |
| `'9'` | 57 | 0x39 | 0011 1001 |
| `'A'` | 65 | 0x41 | 0100 0001 |
| `'Z'` | 90 | 0x5A | 0101 1010 |
| `'a'` | 97 | 0x61 | 0110 0001 |
| `'z'` | 122 | 0x7A | 0111 1010 |
| espacio | 32 | 0x20 | 0010 0000 |
| Enter (LF) | 10 | 0x0A | 0000 1010 |

**Trucos útiles que se preguntan:**
```
Convertir dígito ASCII a número:     valor = ascii − 48   (o − 0x30)
Convertir número a dígito ASCII:     ascii = valor + 48

Mayúscula → minúscula:  sumar 32     (o poner el bit 5 en 1)
Minúscula → mayúscula:  restar 32    (o poner el bit 5 en 0)

'A' = 0100 0001
'a' = 0110 0001
        ↑
     solo cambia el bit 5. Por eso 'A' XOR 0x20 = 'a'
```

### 8.4 Bit de paridad (detección de errores)

**Idea:** agregar un bit extra para que el total de unos sea par (paridad par) o
impar (paridad impar).

```
Dato: 1011001  (tiene cuatro 1s → par)

  Paridad PAR:   bit de paridad = 0  → se transmite 10110010
                 (total de unos sigue siendo par: 4)
                 
  Paridad IMPAR: bit de paridad = 1  → se transmite 10110011
                 (total de unos: 5, impar)
```

**Cómo se genera en hardware:** con compuertas **XOR** encadenadas. El XOR de varios
bits da 1 si hay una cantidad impar de unos. Lo verás en el módulo 02.

```
P_par = D6 ⊕ D5 ⊕ D4 ⊕ D3 ⊕ D2 ⊕ D1 ⊕ D0
```

**Limitación importante:** detecta un número **impar** de errores. Si se corrompen 2
bits, la paridad vuelve a cuadrar y el error pasa desapercibido. Para eso existen
códigos más potentes (Hamming, CRC), que se ven en Comunicaciones.

**Dónde lo usas:** la comunicación serial UART (que usarás con Arduino y PLC) tiene
un campo de paridad configurable: `8N1` significa 8 bits de datos, **N**o paridad,
1 bit de paro.

---

## ⚠️ Errores típicos del módulo 01

1. **Leer los residuos al revés** en decimal→binario. Siempre de abajo hacia arriba.
2. **Agrupar de izquierda a derecha** en binario→hex. Siempre desde la derecha.
3. **Rellenar con ceros a la derecha** al completar un grupo. Van a la izquierda.
4. **Olvidar que el complemento a 2 depende del número de bits.** `1011` es −5 en
   4 bits, pero `0000 1011` es +11 en 8 bits. **Siempre indica cuántos bits usas.**
5. **Confundir BCD con binario puro.** `1001 0010` no es 146, es "92" en BCD.
6. **Confundir carry con overflow.**
7. **Extender un negativo con ceros.** Se extiende repitiendo el MSB.
8. En la parte fraccionaria, **leer los enteros de abajo hacia arriba**. Van al revés
   que la parte entera.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Complemento a 2 | Módulo 05 (sumador/restador y ALU) |
| Código Gray | Módulo 03 (mapas de Karnaugh), encoders en Mecatrónica |
| BCD | Módulo 04 (display 7 segmentos con 7447) |
| Hexadecimal | Módulo 10 (direcciones de memoria), todo microcontrolador |
| Paridad | Módulo 02 (compuertas XOR), comunicación serial |
| Potencias de 2 | Módulo 12 (resolución del ADC) |

---

## 📝 Ejercicios

> Soluciones completas en [`14-problemas-resueltos.md`](14-problemas-resueltos.md).

**Nivel 1 — Conversiones**

1. Convierte a decimal: (a) `11001010₂` (b) `1F4₁₆` (c) `357₈`
2. Convierte `203₁₀` a: (a) binario (b) octal (c) hexadecimal
3. Convierte `10110111011₂` a hexadecimal y a octal (sin pasar por decimal).
4. Convierte `0.375₁₀` y `0.7₁₀` a binario (4 bits fraccionarios).
5. Convierte `1101.011₂` a decimal.

**Nivel 2 — Aritmética**

6. Suma en binario: `10110₂ + 1101₂`. Verifica en decimal.
7. Resta en binario directamente: `110010₂ − 10111₂`.
8. Multiplica: `1101₂ × 101₂`.
9. Suma en hexadecimal (sin convertir a decimal): `3A7₁₆ + 2F8₁₆`.

**Nivel 3 — Complemento a 2**

10. Representa en complemento a 2 de 8 bits: (a) −45 (b) −128 (c) −1
11. ¿Qué valor decimal con signo representa `11010110₂` en 8 bits?
12. Calcula `35 − 62` usando complemento a 2 de 8 bits. Muestra todos los pasos.
13. Realiza en 4 bits `0110 + 0101` e indica si hay overflow, usando ambas reglas.
14. ¿Cuál es el rango de un número con signo de 12 bits?

**Nivel 4 — Códigos**

15. Expresa `759₁₀` en BCD y en binario puro. ¿Cuántos bits usa cada uno?
16. Suma en BCD: `48 + 37`. Aplica la corrección donde haga falta.
17. Convierte `1011010₂` a código Gray.
18. Convierte el código Gray `1101101` a binario.
19. Escribe "Mec5" en ASCII: en hexadecimal y en binario.
20. Genera el bit de paridad PAR para `0110110` y escribe la trama completa.

**Nivel 5 — Aplicación**

21. Un encoder absoluto de 10 bits mide el ángulo de un eje. (a) ¿Cuántas posiciones
    distintas puede detectar? (b) ¿Cuál es su resolución angular en grados?
    (c) ¿Por qué usa Gray y no binario?
22. Un microcontrolador tiene un bus de direcciones de 16 bits. (a) ¿Cuántas
    localidades puede direccionar? (b) Si cada localidad guarda 1 byte, ¿cuántos KB
    de memoria son? (c) ¿Cuál es la última dirección, en hexadecimal?
23. Quieres representar temperaturas de −40 °C a +125 °C con resolución de 0.5 °C.
    ¿Cuántos bits necesitas como mínimo? Justifica.

---

## ✅ Checklist del módulo 01

- [ ] Convertir entre las 4 bases en cualquier dirección, sin calculadora
- [ ] Recitar la tabla hex 0–F en binario
- [ ] Sumar, restar y multiplicar en binario
- [ ] Obtener el complemento a 2 de cualquier número, con el truco rápido
- [ ] Leer un número en C2 usando el peso negativo del MSB
- [ ] Detectar overflow con las dos reglas
- [ ] Explicar la diferencia entre carry y overflow
- [ ] Convertir binario ↔ Gray en ambos sentidos
- [ ] Explicar para qué sirve BCD y por qué desperdicia combinaciones
- [ ] Generar un bit de paridad

**Siguiente:** [`02-algebra-booleana-compuertas.md`](02-algebra-booleana-compuertas.md)
