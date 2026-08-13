# Módulo 02 — Álgebra booleana y compuertas lógicas

> **El corazón de la materia.** Todo lo demás —contadores, memorias, procesadores—
> está construido con lo de este módulo. Domínalo al 100 %.

---

## Índice
1. [Las 7 compuertas](#1-las-7-compuertas)
2. [Tablas de verdad: cómo construirlas bien](#2-tablas-de-verdad)
3. [Álgebra de Boole: postulados y teoremas](#3-álgebra-de-boole)
4. [Teoremas de De Morgan](#4-teoremas-de-de-morgan)
5. [De la tabla a la expresión: formas canónicas](#5-formas-canónicas)
6. [Universalidad de NAND y NOR](#6-universalidad-de-nand-y-nor)
7. [Lógica positiva y negativa](#7-lógica-positiva-y-negativa)
8. [Simplificación algebraica](#8-simplificación-algebraica)
9. [Ejercicios](#-ejercicios)

---

## 1. Las 7 compuertas

### Idea central
Una compuerta lógica es un circuito con una o más entradas y una salida, cuya salida
depende **únicamente** de las entradas actuales (no tiene memoria). Físicamente es un
puñado de transistores MOSFET (módulo 00, sección 6).

---

### 1.1 AND — "y"

**La salida es 1 solo si TODAS las entradas son 1.**

```
        ┌─────┐
   A ───┤     │
        │ AND ├─── Y
   B ───┤     │
        └─────┘
   
   Y = A · B      (también se escribe A∧B, A AND B, o simplemente AB)
```

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | **1** |

**Analogía física:** dos interruptores **en serie**. La lámpara enciende solo si
ambos están cerrados.
```
   5V ──[SW A]──[SW B]──(lámpara)── GND
```

**Uso característico:** *habilitación* (enable). `Y = Dato · Enable`. Si `Enable=0`,
la salida es 0 pase lo que pase. Si `Enable=1`, la salida sigue al dato.

**CI comercial:** `7408` (cuatro AND de 2 entradas).

---

### 1.2 OR — "o"

**La salida es 1 si AL MENOS UNA entrada es 1.**

```
        ┌─────┐
   A ───┤     │
        │ OR  ├─── Y
   B ───┤     │
        └─────┘
        
   Y = A + B      (también A∨B, A OR B)
```

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **1** |

**Analogía física:** dos interruptores **en paralelo**. La lámpara enciende si
cualquiera está cerrado.

**Uso característico:** *alarmas*. `Alarma = Sensor1 + Sensor2 + Sensor3`. Con que
uno se dispare, suena.

**CI comercial:** `7432`.

---

### 1.3 NOT — "no" (inversor)

**Invierte la entrada.**

```
        ┌────┐
   A ───┤ >o ├─── Y
        └────┘
        
   Y = A'      (también Ā, ¬A, /A)
```

| A | Y |
|---|---|
| 0 | 1 |
| 1 | 0 |

**El circulito (○) en la salida es lo que indica la inversión.** Vas a ver ese
símbolo en todas partes: en la salida significa "sale invertido", en la entrada
significa "esta entrada es activa en bajo".

**CI comercial:** `7404` (seis inversores).

---

### 1.4 NAND — "no y"

**AND seguido de NOT. La salida es 0 solo si TODAS las entradas son 1.**

```
        ┌─────┐
   A ───┤     │
        │ AND ├o─── Y      ← nota el círculo
   B ───┤     │
        └─────┘
        
   Y = (A · B)'
```

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | 0 |

**Es la compuerta más importante en la práctica** por dos razones:

1. Es **universal**: con puros NAND construyes cualquier función (sección 6).
2. En tecnología CMOS es **más barata que la AND** (una AND es literalmente una NAND
   con un inversor pegado, o sea 6 transistores contra 4).

**CI comercial:** `7400`. Es el chip digital más vendido de la historia.

---

### 1.5 NOR — "no o"

**OR seguido de NOT. La salida es 1 solo si TODAS las entradas son 0.**

```
        ┌─────┐
   A ───┤     │
        │ OR  ├o─── Y
   B ───┤     │
        └─────┘
        
   Y = (A + B)'
```

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

También es **universal**. Se usa mucho en el latch SR (módulo 07).

**CI comercial:** `7402`.

---

### 1.6 XOR — "o exclusiva"

**La salida es 1 si las entradas son DIFERENTES.**

```
        ┌─────┐
   A ───┤     │
        │ =1  ├─── Y
   B ───┤     │
        └─────┘
        
   Y = A ⊕ B = A'·B + A·B'
```

| A | B | Y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | 0 |

**Las tres interpretaciones que debes tener en la cabeza:**

```
1. DETECTOR DE DIFERENCIA:   Y = 1  ⟺  A ≠ B
2. SUMA SIN ACARREO:          0+0=0, 0+1=1, 1+0=1, 1+1=0 (con acarreo aparte)
                              → es la base del semisumador (módulo 05)
3. INVERSOR CONTROLADO:       A ⊕ 0 = A       (pasa igual)
                              A ⊕ 1 = A'      (pasa invertido)
                              → base del sumador/restador (módulo 05)
```

**Propiedades algebraicas útiles:**
```
A ⊕ A  = 0
A ⊕ A' = 1
A ⊕ 0  = A
A ⊕ 1  = A'
A ⊕ B  = B ⊕ A                    (conmutativa)
(A ⊕ B) ⊕ C = A ⊕ (B ⊕ C)        (asociativa)
```

**XOR de N entradas:** vale 1 si hay una **cantidad impar** de unos. Por eso genera
el bit de paridad (módulo 01, sección 8.4).

**CI comercial:** `7486`.

---

### 1.7 XNOR — "coincidencia"

**La salida es 1 si las entradas son IGUALES.**

```
   Y = (A ⊕ B)' = A⊙B = A·B + A'·B'
```

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | **1** |

**Uso característico:** comparadores de igualdad (módulo 04). Para comparar dos
números de 4 bits: XNOR bit a bit y luego AND de todos los resultados.

**CI comercial:** `74266`.

---

### 1.8 Tabla resumen de las 7 compuertas

| Compuerta | Expresión | Vale 1 cuando... | CI 74xx |
|---|---|---|---|
| AND | `A·B` | todas son 1 | 7408 |
| OR | `A+B` | alguna es 1 | 7432 |
| NOT | `A'` | la entrada es 0 | 7404 |
| NAND | `(A·B)'` | alguna es 0 | 7400 |
| NOR | `(A+B)'` | todas son 0 | 7402 |
| XOR | `A⊕B` | son diferentes (# impar de 1s) | 7486 |
| XNOR | `(A⊕B)'` | son iguales (# par de 1s) | 74266 |

---

## 2. Tablas de verdad

### Cómo construirlas sin equivocarte

**Regla 1 — Número de renglones:** con `n` entradas hay `2ⁿ` renglones.
```
2 entradas →  4 renglones
3 entradas →  8 renglones
4 entradas → 16 renglones
5 entradas → 32 renglones
```

**Regla 2 — Orden de las combinaciones:** siempre en orden binario ascendente
(0, 1, 2, 3...). Así nunca se te olvida ninguna.

**Regla 3 — El patrón de columnas (te ahorra tiempo y errores):**
```
La ÚLTIMA columna (LSB) alterna:      0,1,0,1,0,1,0,1...      (de 1 en 1)
La penúltima alterna:                 0,0,1,1,0,0,1,1...      (de 2 en 2)
La antepenúltima:                     0,0,0,0,1,1,1,1...      (de 4 en 4)
La siguiente:                         0×8, 1×8                (de 8 en 8)
```

**Ejemplo — tabla de 3 variables llena correctamente:**

| # | A | B | C |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 |
| 7 | 1 | 1 | 1 |

### Ejemplo resuelto — Tabla de verdad de un circuito

**Circuito:** `F = (A + B') · C`

```
Paso 1: identifica las variables → A, B, C → 8 renglones
Paso 2: agrega columnas AUXILIARES para cada operación intermedia.
        Es la clave para no equivocarte.
```

| A | B | C | B' | A+B' | **F = (A+B')·C** |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | **1** |
| 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 1 | **1** |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 1 | **1** |

**Nunca intentes evaluar la expresión completa de un jalón.** Columnas auxiliares
siempre. Es más lento en apariencia y muchísimo más rápido en la realidad, porque no
tienes que rehacerla.

---

## 3. Álgebra de Boole

> Inventada por George Boole en 1854, **80 años antes** de que existieran las
> computadoras. Claude Shannon la conectó con los circuitos eléctricos en 1937 en su
> tesis de maestría, y ahí nació la electrónica digital.

### Postulados fundamentales

Solo hay **dos elementos** (0 y 1) y **tres operaciones** (AND, OR, NOT).

```
POSTULADOS DE IDENTIDAD
  A + 0 = A                A · 1 = A

POSTULADOS DE DOMINANCIA (elemento nulo)
  A + 1 = 1                A · 0 = 0

POSTULADOS DE COMPLEMENTO
  A + A' = 1               A · A' = 0
```

### Los teoremas (los que se usan de verdad)

| # | Nombre | Forma OR | Forma AND |
|---|---|---|---|
| 1 | Identidad | `A + 0 = A` | `A · 1 = A` |
| 2 | Elemento nulo | `A + 1 = 1` | `A · 0 = 0` |
| 3 | **Idempotencia** | `A + A = A` | `A · A = A` |
| 4 | Complemento | `A + A' = 1` | `A · A' = 0` |
| 5 | Involución | `(A')' = A` | — |
| 6 | Conmutativa | `A + B = B + A` | `A·B = B·A` |
| 7 | Asociativa | `A+(B+C) = (A+B)+C` | `A(BC) = (AB)C` |
| 8 | Distributiva | `A(B+C) = AB + AC` | `A + BC = (A+B)(A+C)` ⚠️ |
| 9 | **Absorción** | `A + AB = A` | `A(A+B) = A` |
| 10 | **Absorción 2** | `A + A'B = A + B` | `A(A'+B) = AB` |
| 11 | **De Morgan** | `(A+B)' = A'·B'` | `(A·B)' = A' + B'` |
| 12 | Consenso | `AB + A'C + BC = AB + A'C` | `(A+B)(A'+C)(B+C) = (A+B)(A'+C)` |

### ⚠️ El teorema que rompe la intuición: la segunda distributiva

```
  A + BC = (A + B)(A + C)
```

**En álgebra normal esto es FALSO** (`2 + 3×4 ≠ (2+3)(2+4)`). En Boole es **cierto**.
Demostración por tabla de verdad (haz esto siempre que dudes de una identidad):

| A | B | C | BC | A+BC | A+B | A+C | (A+B)(A+C) |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 ✔ |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 ✔ |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 ✔ |
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 ✔ |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 ✔ |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 ✔ |
| 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 ✔ |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 ✔ |

Las dos columnas finales coinciden en los 8 renglones → **identidad demostrada**.

### Demostración de la absorción (para que veas cómo se hace)

```
  A + AB = A

  A + AB = A·1 + A·B          (identidad: A = A·1)
         = A·(1 + B)          (factorizando A)
         = A·1                (teorema 2: 1 + B = 1)
         = A                  ✔
```

### Demostración de la absorción 2 (la que más se usa)

```
  A + A'B = A + B

  A + A'B = (A + A')·(A + B)   (segunda distributiva)
          = 1·(A + B)          (complemento: A + A' = 1)
          = A + B              ✔
```

### El principio de dualidad

**Toda identidad booleana sigue siendo válida si intercambias `+` ↔ `·` y `0` ↔ `1`.**

```
  Si es cierto:   A + 0 = A
  También lo es:  A · 1 = A       ← el dual

  Si es cierto:   A + AB = A
  También lo es:  A(A + B) = A    ← el dual
```

Esto significa que **solo necesitas memorizar la mitad de la tabla de teoremas**.
Cuidado: la dualidad NO es lo mismo que el complemento; es una regla de
transformación, no una operación sobre la función.

---

## 4. Teoremas de De Morgan

> **Los teoremas más útiles de toda la materia.** Aparecen en cada examen y en cada
> circuito real.

### Enunciado

```
  (A · B)' = A' + B'        "el complemento del producto es la suma de complementos"
  (A + B)' = A' · B'        "el complemento de la suma es el producto de complementos"
```

### La regla práctica en 3 pasos (memorízala así)

```
Para negar una expresión completa:
   1. Cambia todos los AND (·) por OR (+)
   2. Cambia todos los OR (+) por AND (·)
   3. Complementa cada variable individual
   
"ROMPE LA BARRA Y CAMBIA EL SIGNO"
```

### Demostración por tabla de verdad

| A | B | A·B | **(A·B)'** | A' | B' | **A'+B'** |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | **1** | 1 | 1 | **1** ✔ |
| 0 | 1 | 0 | **1** | 1 | 0 | **1** ✔ |
| 1 | 0 | 0 | **1** | 0 | 1 | **1** ✔ |
| 1 | 1 | 1 | **0** | 0 | 0 | **0** ✔ |

### Interpretación en palabras (para que no lo olvides)

```
"NO es cierto que (llueve Y hace frío)"
   ≡  "NO llueve  O  NO hace frío"       ← (A·B)' = A' + B'

"NO es cierto que (llueve O hace frío)"
   ≡  "NO llueve  Y  NO hace frío"       ← (A+B)' = A'·B'
```

### Aplicación a más de 2 variables

```
  (A·B·C)' = A' + B' + C'
  (A+B+C)' = A' · B' · C'
```

### Ejemplo resuelto — Aplicar De Morgan a una expresión compleja

**Simplifica:** `F = ((A + B')·C)'`

```
Paso 1 — De Morgan sobre el producto exterior:
         ((A+B')·C)'  =  (A+B')' + C'

Paso 2 — De Morgan sobre (A+B'):
         (A+B')' = A'·(B')' = A'·B      (por involución, (B')'=B)

Paso 3 — Sustituyendo:
         F = A'·B + C'                  ✔
```

**Verificación por tabla** (siempre, siempre verifica):

| A | B | C | A+B' | (A+B')C | F=(...)' | A'B | A'B+C' |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | **1** | 0 | **1** ✔ |
| 0 | 0 | 1 | 1 | 1 | **0** | 0 | **0** ✔ |
| 0 | 1 | 0 | 0 | 0 | **1** | 1 | **1** ✔ |
| 0 | 1 | 1 | 0 | 0 | **1** | 1 | **1** ✔ |
| 1 | 0 | 0 | 1 | 0 | **1** | 0 | **1** ✔ |
| 1 | 0 | 1 | 1 | 1 | **0** | 0 | **0** ✔ |
| 1 | 1 | 0 | 1 | 0 | **1** | 0 | **1** ✔ |
| 1 | 1 | 1 | 1 | 1 | **0** | 0 | **0** ✔ |

### De Morgan en símbolos: los símbolos equivalentes

Esto es **muy importante para leer diagramas reales**:

```
     NAND                              es equivalente a          OR de entradas negadas
   ┌─────┐                                                    ┌─────┐
A ─┤ AND ├o── Y = (AB)'          ≡                      A ─o──┤ OR  ├── Y = A'+B'
B ─┤     │                                              B ─o──┤     │
   └─────┘                                                    └─────┘

     NOR                               es equivalente a          AND de entradas negadas
   ┌─────┐                                                    ┌─────┐
A ─┤ OR  ├o── Y = (A+B)'         ≡                      A ─o──┤ AND ├── Y = A'·B'
B ─┤     │                                              B ─o──┤     │
   └─────┘                                                    └─────┘
```

**Regla de lectura de diagramas profesionales:** cuando veas círculos (burbujas) en
las entradas de una compuerta, es De Morgan aplicado. Los diseñadores usan esta
notación para que **las burbujas se cancelen** visualmente:

```
   ──o──o──   dos burbujas juntas se cancelan (doble negación) → cable directo
```

---

## 5. Formas canónicas

### El problema que resuelven
Tienes una **tabla de verdad** (una especificación: "quiero que la alarma suene
cuando..."). ¿Cómo obtienes la **expresión booleana** y de ahí el circuito? Las formas
canónicas son el procedimiento mecánico para hacerlo.

---

### 5.1 Mintérminos y Suma de Productos (SOP)

**Un mintérmino** es un producto (AND) que incluye **todas** las variables, cada una
normal o complementada. Vale 1 en **exactamente un renglón** de la tabla.

**Regla de escritura:** si la variable vale **0** en ese renglón, va **complementada**.

**Tabla de mintérminos para 3 variables:**

| # | A | B | C | Mintérmino | Notación |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | `A'B'C'` | m₀ |
| 1 | 0 | 0 | 1 | `A'B'C` | m₁ |
| 2 | 0 | 1 | 0 | `A'BC'` | m₂ |
| 3 | 0 | 1 | 1 | `A'BC` | m₃ |
| 4 | 1 | 0 | 0 | `AB'C'` | m₄ |
| 5 | 1 | 0 | 1 | `AB'C` | m₅ |
| 6 | 1 | 1 | 0 | `ABC'` | m₆ |
| 7 | 1 | 1 | 1 | `ABC` | m₇ |

**Cómo obtener la SOP desde una tabla de verdad:**

```
1. Localiza todos los renglones donde F = 1
2. Escribe el mintérmino de cada uno
3. Súmalos (OR) todos
```

### Ejemplo resuelto — SOP

Dada esta tabla:

| # | A | B | C | F |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | **1** |
| 2 | 0 | 1 | 0 | 0 |
| 3 | 0 | 1 | 1 | **1** |
| 4 | 1 | 0 | 0 | 0 |
| 5 | 1 | 0 | 1 | 0 |
| 6 | 1 | 1 | 0 | **1** |
| 7 | 1 | 1 | 1 | **1** |

```
Renglones con F=1:  1, 3, 6, 7

F = m₁ + m₃ + m₆ + m₇
F = A'B'C + A'BC + ABC' + ABC

Notación compacta:  F(A,B,C) = Σm(1, 3, 6, 7)
```

---

### 5.2 Maxtérminos y Producto de Sumas (POS)

**Un maxtérmino** es una suma (OR) que incluye todas las variables. Vale 0 en
**exactamente un renglón**.

**Regla de escritura (¡invertida respecto al mintérmino!):** si la variable vale
**1** en ese renglón, va **complementada**.

| # | A | B | C | Maxtérmino | Notación |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | `A+B+C` | M₀ |
| 1 | 0 | 0 | 1 | `A+B+C'` | M₁ |
| 2 | 0 | 1 | 0 | `A+B'+C` | M₂ |
| 3 | 0 | 1 | 1 | `A+B'+C'` | M₃ |
| 4 | 1 | 0 | 0 | `A'+B+C` | M₄ |
| 5 | 1 | 0 | 1 | `A'+B+C'` | M₅ |
| 6 | 1 | 1 | 0 | `A'+B'+C` | M₆ |
| 7 | 1 | 1 | 1 | `A'+B'+C'` | M₇ |

**Cómo obtener la POS:**
```
1. Localiza los renglones donde F = 0
2. Escribe el maxtérmino de cada uno
3. Multiplícalos (AND) todos
```

**Con la misma tabla del ejemplo anterior:**
```
Renglones con F=0:  0, 2, 4, 5

F = M₀ · M₂ · M₄ · M₅
F = (A+B+C)(A+B'+C)(A'+B+C)(A'+B+C')

Notación compacta:  F(A,B,C) = ΠM(0, 2, 4, 5)
```

### Relación entre SOP y POS

```
Si   F = Σm(1,3,6,7)     entonces   F = ΠM(0,2,4,5)
                                          ↑
                            los índices que NO están en la lista de mintérminos

Y además:  F' = Σm(0,2,4,5) = ΠM(1,3,6,7)
```

**Regla mnemotécnica completa:**
```
              Mintérmino (m)          Maxtérmino (M)
Se usa en:    SOP (suma de prod)      POS (producto de sumas)
Se toma de:   renglones con F=1       renglones con F=0
Variable=0 →  complementada           NO complementada
Variable=1 →  NO complementada        complementada
Vale:         1 en su renglón          0 en su renglón
```

### ¿Cuándo usar SOP y cuándo POS?

```
Si la tabla tiene POCOS unos    → usa SOP (menos términos)
Si la tabla tiene POCOS ceros   → usa POS (menos términos)

En la práctica, el 90 % del tiempo se usa SOP porque se implementa
directamente con NAND (sección 6).
```

---

### 5.3 De la expresión al circuito

**`F = A'B'C + A'BC + ABC' + ABC`** se dibuja así:

```
Nivel 1: inversores        Nivel 2: AND           Nivel 3: OR
                          
A ──┬──[>o]── A' ──┐      ┌──────┐
    │              ├──────┤ AND  ├──┐
B ──┼──[>o]── B' ──┤      └──────┘  │
    │              │                │   ┌─────┐
C ──┴──[>o]── C'   │      ┌──────┐  ├───┤     │
                   └──────┤ AND  ├──┤   │ OR  ├─── F
                          └──────┘  │   │(4in)│
                          ┌──────┐  ├───┤     │
                          │ AND  ├──┤   └─────┘
                          └──────┘  │
                          ┌──────┐  │
                          │ AND  ├──┘
                          └──────┘
```

Esto se llama **implementación de dos niveles** (AND-OR) y es la forma estándar. El
retardo total es el de 2 compuertas (más el de los inversores), sin importar cuántas
variables haya. **Esa es la ventaja de la forma canónica: velocidad predecible.**

---

## 6. Universalidad de NAND y NOR

### Idea central
**Con puras compuertas NAND puedes construir cualquier circuito digital del mundo.**
Lo mismo con puras NOR. Esto no es una curiosidad académica: los fabricantes de chips
lo aprovechan porque fabricar un solo tipo de compuerta es más barato.

---

### 6.1 Las tres funciones básicas con NAND

**NOT con NAND** (unir las dos entradas):
```
   A ──┬──┤ NAND ├o── Y
       └──┤      │
   
   Y = (A·A)' = A'   ✔   (por idempotencia: A·A = A)
```

**AND con NAND** (NAND + inversor):
```
   A ──┤NAND├o──┬──┤NAND├o── Y
   B ──┤    │   └──┤    │
   
   Y = ((A·B)')' = A·B   ✔   (doble negación)
```

**OR con NAND** (invierte las entradas primero — puro De Morgan):
```
   A ──┤NAND├o──┐
       │    │   ├──┤NAND├o── Y
   A ──┤    │   │  │    │
                │  │    │
   B ──┤NAND├o──┘  │    │
       │    │      │    │
   B ──┤    │      └────┘
   
   Y = (A' · B')' = A + B   ✔   (De Morgan)
```

Total: **3 NAND para un OR**. Con NAND construyes todo, aunque no siempre sea lo más
eficiente en número de compuertas.

---

### 6.2 Las tres funciones básicas con NOR

**NOT:** unir entradas → `(A+A)' = A'`
**OR:** NOR + inversor → `((A+B)')' = A+B`
**AND:** invertir entradas primero → `(A' + B')' = A·B` (De Morgan)

---

### 6.3 Conversión directa SOP → solo NAND (la técnica que te van a pedir)

**Regla mágica:** una implementación AND-OR de dos niveles se convierte a puras NAND
**simplemente reemplazando cada compuerta por una NAND**. Sin cambiar nada más.

**¿Por qué funciona?** Porque agregas dos burbujas que se cancelan:

```
  F = AB + CD

  Implementación AND-OR:
     AB ──┐
          ├─OR─→ F
     CD ──┘

  Insertas dos inversores en cada rama (no cambian nada, se cancelan):
     AB ─[o]─[o]─┐
                 ├─OR─→ F
     CD ─[o]─[o]─┘

  El primer inversor + la AND  =  NAND
  El segundo inversor + la OR  =  NAND (por De Morgan: (X'+Y')' equivale...)
  
  Formalmente:
  F = AB + CD
    = ((AB + CD)')'            (doble negación)
    = ((AB)' · (CD)')'         (De Morgan)
    = NAND( NAND(A,B), NAND(C,D) )   ✔  ¡Puras NAND!
```

### Ejemplo resuelto completo

**Implementa `F = AB + A'C` usando solo compuertas NAND del tipo 7400.**

```
Paso 1 — Doble negación:
         F = ((AB + A'C)')'

Paso 2 — De Morgan:
         F = ((AB)' · (A'C)')'

Paso 3 — Identifica las NAND:
         N1 = (AB)'          ← NAND(A, B)
         N2 = (A'C)'         ← NAND(A', C)
         F  = (N1 · N2)'     ← NAND(N1, N2)
         
         Y A' se obtiene con:  NAND(A, A)

Paso 4 — Cuenta: 4 NAND de 2 entradas = UN SOLO chip 7400  ✔

Diagrama:
        ┌──────┐
   A ─┬─┤ NAND ├o──── A'  ──┐
      │ │      │             │  ┌──────┐
      ├─┤      │             └──┤ NAND ├o── N2 ──┐
      │ └──────┘   C ──────────┤      │           │
      │                        └──────┘           │  ┌──────┐
      │ ┌──────┐                                  ├──┤ NAND ├o── F
      └─┤ NAND ├o──────────── N1 ─────────────────┘  │      │
   B ───┤      │                                     └──────┘
        └──────┘
```

---

## 7. Lógica positiva y negativa

### El concepto que confunde a todos

```
LÓGICA POSITIVA:   voltaje ALTO  = 1 lógico    (lo normal, y lo que usamos)
LÓGICA NEGATIVA:   voltaje BAJO  = 1 lógico
```

**Un mismo circuito físico cumple funciones distintas según la convención.** Una AND
en lógica positiva es una OR en lógica negativa. Por eso los diagramas profesionales
usan burbujas: para dejar explícito qué nivel activa cada señal.

### Señales activas en bajo (activo-bajo)

Muchas señales reales se activan con **0**, no con 1. Se indican con una barra, un
apóstrofe, o el prefijo `n`/`/`:

```
   RESET'     RESET_n     /RESET     nRESET      ← todas significan lo mismo
```

**Ejemplos que vas a encontrar:**

- `CE'` (Chip Enable): el chip se habilita poniendo **0**.
- `OE'` (Output Enable): la salida se activa con **0**.
- `WE'` (Write Enable): se escribe con **0**.
- `CLR'` y `PRE'` en flip-flops (módulo 07).

**¿Por qué se hace así?** Por razones históricas (TTL maneja mejor el estado bajo) y
prácticas: si un cable se desconecta y queda flotando, en TTL tiende a leerse como
1 → la señal activa-bajo queda **desactivada**, que es el estado seguro.

### Cómo no equivocarte
```
Cuando veas una burbuja (○) en un pin:
   "esta señal hace su trabajo cuando está en 0"
   
Cuando NO haya burbuja:
   "esta señal hace su trabajo cuando está en 1"
```

---

## 8. Simplificación algebraica

> El método de Karnaugh (módulo 03) es más rápido y visual, pero **te van a pedir el
> método algebraico en el examen**, y para más de 5 variables es el único práctico.

### Estrategia general

```
1. Busca factores comunes                    → A·B + A·C = A(B + C)
2. Aplica X + X' = 1 para eliminar variables → AB + AB' = A(B+B') = A
3. Aplica absorción A + AB = A
4. Aplica absorción 2 A + A'B = A + B
5. Si te atoras: DUPLICA un término (A = A + A) o multiplica por (X + X') = 1
6. Verifica SIEMPRE con tabla de verdad
```

### Ejemplo resuelto 1 (básico)

```
F = A'BC + A'BC' + AB'C

  = A'B(C + C')  + AB'C          factorizando A'B
  = A'B(1)       + AB'C          complemento: C+C' = 1
  = A'B + AB'C                   ✔
  
De 3 términos de 3 literales (9 literales) a 2 términos con 5 literales.
```

### Ejemplo resuelto 2 (con absorción)

```
F = AB + A(B + C) + B(B + C)

  = AB + AB + AC + BB + BC       distribuyendo
  = AB + AB + AC + B + BC        idempotencia: BB = B
  = AB + AC + B + BC             idempotencia: AB + AB = AB
  = (AB + B) + AC + BC           agrupando
  = B + AC + BC                  absorción: AB + B = B
  = (B + BC) + AC                agrupando
  = B + AC                       absorción: B + BC = B     ✔
```

### Ejemplo resuelto 3 (el truco de duplicar términos)

```
F = A'B'C' + A'B'C + A'BC + ABC

Truco: DUPLICA A'B'C (es válido: X = X + X, idempotencia)

  = A'B'C' + A'B'C + A'B'C + A'BC + ABC
              └──────┬─────┘
  = A'B'(C' + C) + A'C(B' + B) + ABC       agrupando de dos formas distintas
  = A'B'(1)      + A'C(1)      + ABC
  = A'B' + A'C + ABC

Ahora sigue con A'C + ABC:
  = A'B' + C(A' + AB)
  = A'B' + C(A' + B)                       absorción 2: A' + AB = A' + B
  = A'B' + A'C + BC                        ✔
  
Y por el teorema del consenso, A'C es redundante si... (verifícalo tú)
Resultado final:  F = A'B' + BC            ✔
```

**Este ejemplo muestra por qué Karnaugh es mejor:** con el mapa, este resultado sale
en 30 segundos y sin trucos. Pero necesitas saber el método algebraico para
demostrarlo y para funciones grandes.

### Ejemplo resuelto 4 (teorema del consenso)

```
El teorema:    AB + A'C + BC = AB + A'C
               
               El término BC es REDUNDANTE (es el "consenso")

¿Cómo identificarlo? Busca dos términos donde una variable aparezca
normal en uno y complementada en el otro (aquí A y A'). El consenso es
el producto de las literales restantes (aquí B·C). Ese término se elimina.

Demostración:
  AB + A'C + BC
= AB + A'C + BC·1
= AB + A'C + BC(A + A')          multiplicando por 1
= AB + A'C + ABC + A'BC
= AB(1 + C) + A'C(1 + B)         factorizando
= AB + A'C                       ✔  (1 + X = 1)
```

> **⚠️ Cuidado:** aunque el término de consenso es algebraicamente redundante,
> a veces **hay que dejarlo** para eliminar *hazards* (glitches). Eso se explica en
> el módulo 03, sección de riesgos.

---

## ⚠️ Errores típicos del módulo 02

1. **`(A·B)' = A'·B'`** — ¡FALSO! De Morgan cambia el operador: `(A·B)' = A' + B'`.
2. **`A + A = 2A`** — no existe el 2 en Boole. `A + A = A`.
3. **`A · A = A²`** — tampoco. `A · A = A`.
4. **Confundir `A'B'` con `(AB)'`.** El primero es AND de dos negados, el segundo es
   la negación del AND. Son diferentes (justo lo que dice De Morgan).
5. **Escribir el mintérmino al revés.** En mintérmino: variable = 0 → complementada.
   En maxtérmino: variable = 1 → complementada. Se confunden constantemente.
6. **Perder un renglón de la tabla de verdad.** Con n variables son exactamente 2ⁿ.
   Cuéntalos.
7. **No verificar la simplificación.** Una simplificación mal hecha es un circuito
   que no funciona. Tabla de verdad, siempre.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Tabla de verdad | Absolutamente todos los módulos |
| De Morgan | 03 (K-map POS), 04 (decodificadores), 06 (símbolos con burbuja) |
| SOP canónica | 03 (Karnaugh), 04 (MUX y ROM), 11 (PLA/PAL) |
| Universalidad de NAND | 07 (latch SR con NAND), prácticas de laboratorio |
| XOR | 05 (sumador), 01 (paridad y Gray), 04 (comparador) |
| Activo-bajo | 04 (74138), 07 (CLR'/PRE'), 10 (memorias) |

---

## 📝 Ejercicios

**Nivel 1 — Tablas de verdad**

1. Construye la tabla de verdad completa de `F = A·B' + A'·C`.
2. Construye la tabla de `F = (A ⊕ B) · (B + C')`.
3. Un circuito tiene 4 entradas. ¿Cuántos renglones tiene su tabla? ¿Cuántas
   funciones distintas de 4 variables existen?

**Nivel 2 — Álgebra**

4. Demuestra por tabla de verdad: `A(A' + B) = AB`.
5. Simplifica: `F = AB'C + ABC + A'BC`
6. Simplifica: `F = (A + B)(A + B')(A' + C)`
7. Simplifica: `F = A'B'C' + A'B'C + AB'C' + AB'C + ABC`
8. Demuestra el teorema del consenso en su forma dual.

**Nivel 3 — De Morgan**

9. Aplica De Morgan a: `F = (AB + C'D)'`
10. Aplica De Morgan a: `F = ((A + B')(C' + D))'`
11. Expresa `F = A'B + AB'` usando solo NOR.

**Nivel 4 — Formas canónicas**

12. Dada `F(A,B,C) = Σm(0, 2, 5, 7)`: (a) escribe la SOP canónica desarrollada,
    (b) escribe la POS canónica, (c) construye la tabla de verdad.
13. Dada la tabla de `F = 1` para ABCD = 0011, 0110, 1001, 1100, 1111 (y 0 en el
    resto), escribe `F` en notación Σm y su SOP canónica.
14. Si `F(A,B,C) = ΠM(1, 3, 4)`, ¿cuál es `F'` en notación Σm?

**Nivel 5 — Implementación**

15. Implementa `F = A'B + AC` usando **solo** compuertas NAND. Dibuja el diagrama y
    di cuántos chips 7400 necesitas.
16. Implementa la misma función usando **solo** NOR.
17. Diseña, desde el enunciado hasta el circuito con NAND: *"Una alarma de auto suena
    si el motor está encendido Y (la puerta está abierta O el cinturón está
    desabrochado), pero nunca suena si el freno de mano está puesto."*
18. Diseña un circuito que reciba 3 bits y produzca 1 si la cantidad de unos es impar
    (generador de paridad). Simplifica al máximo. ¿Qué compuerta resulta?

---

## ✅ Checklist del módulo 02

- [ ] Dibujar de memoria las 7 compuertas con su símbolo y su tabla
- [ ] Construir una tabla de verdad de 4 variables sin saltarme renglones
- [ ] Recitar los 12 teoremas del álgebra de Boole
- [ ] Aplicar De Morgan a una expresión de 3 niveles
- [ ] Escribir la SOP y la POS canónicas desde una tabla de verdad
- [ ] Convertir entre `Σm` y `ΠM`
- [ ] Implementar cualquier SOP con puras NAND
- [ ] Simplificar algebraicamente usando absorción y consenso
- [ ] Explicar qué significa una señal activa-bajo

**Siguiente:** [`03-simplificacion-karnaugh.md`](03-simplificacion-karnaugh.md)
