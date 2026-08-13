# Módulo 03 — Simplificación: mapas de Karnaugh

> **La herramienta más rentable de la materia.** Reduce circuitos de 12 compuertas a
> 3. Se pregunta en todos los parciales y en el examen final. Con práctica, un mapa
> de 4 variables se resuelve en menos de 2 minutos.

---

## Índice
1. [Por qué simplificar](#1-por-qué-simplificar)
2. [Qué es un mapa de Karnaugh](#2-qué-es-un-mapa-de-karnaugh)
3. [Mapa de 2 variables](#3-mapa-de-2-variables)
4. [Mapa de 3 variables](#4-mapa-de-3-variables)
5. [Mapa de 4 variables](#5-mapa-de-4-variables)
6. [Reglas completas de agrupación](#6-reglas-completas-de-agrupación)
7. [Implicantes primos y esenciales](#7-implicantes-primos-y-esenciales)
8. [Condiciones "no importa" (don't care)](#8-condiciones-no-importa)
9. [Obtener POS con el mapa](#9-obtener-pos-con-el-mapa)
10. [Mapa de 5 variables](#10-mapa-de-5-variables)
11. [Quine-McCluskey](#11-quine-mccluskey)
12. [Riesgos (hazards) y glitches](#12-riesgos-hazards)
13. [Ejercicios](#-ejercicios)

---

## 1. Por qué simplificar

Considera esta función:

```
F = A'B'C + A'BC + AB'C + ABC
```

**Sin simplificar:**

- 4 compuertas AND de 3 entradas
- 1 compuerta OR de 4 entradas
- 3 inversores
- **Total: 8 compuertas ≈ 3 chips**

**Simplificada:** `F = C` (¡nada más el cable C!)

```
Verificación: F = C(A'B' + A'B + AB' + AB)
                = C(A'(B'+B) + A(B'+B))
                = C(A' + A)
                = C · 1 = C   ✔
```

**Lo que ahorras al simplificar:**

| | Sin simplificar | Simplificado |
|---|---|---|
| Chips | 3 | 0 |
| Costo | $ | $0 |
| Consumo | ~30 mA | 0 |
| Retardo | ~30 ns | 0 ns |
| Espacio en PCB | 3 encapsulados | nada |
| Puntos de falla | 8 compuertas | ninguno |

En un diseño real con miles de funciones, esa diferencia decide si un producto es
viable o no.

---

## 2. Qué es un mapa de Karnaugh

### Idea central
Es una tabla de verdad **reacomodada** de forma que las casillas **adyacentes
difieren en un solo bit**. Cuando dos casillas adyacentes valen 1, esa variable que
cambia **se elimina**. El mapa hace visible lo que el álgebra hace a ciegas.

### El principio en el que se basa

```
Todo el método es una sola identidad aplicada muchas veces:

     X·Y + X·Y' = X(Y + Y') = X·1 = X

En palabras: si dos términos son idénticos salvo por UNA variable
             que aparece normal en uno y negada en el otro,
             esa variable DESAPARECE.
```

### El truco de la numeración Gray

Las columnas y renglones **no** van en orden binario (00, 01, 10, 11) sino en **código
Gray** (00, 01, **11**, 10) — el código del módulo 01, sección 8.2.

```
   ¿Por qué?  Porque en Gray, casillas vecinas difieren en 1 bit.
   
   Orden binario:  00 → 01 → 10 → 11
                          ↑    ↑
                     cambian DOS bits → no sirve
                     
   Orden Gray:     00 → 01 → 11 → 10
                    ↑    ↑    ↑    ↑
                  siempre cambia UN bit → ✔ perfecto
```

> **⚠️ El error #1 con los mapas de Karnaugh:** escribir las columnas en orden
> binario. Si haces eso, **todo el mapa está mal** y las agrupaciones no significan
> nada. Escribe `00 01 11 10` — memoriza esa secuencia.

---

## 3. Mapa de 2 variables

### Estructura

```
        B=0    B=1
      ┌──────┬──────┐
 A=0  │  m0  │  m1  │
      ├──────┼──────┤
 A=1  │  m2  │  m3  │
      └──────┴──────┘

  m0 = A'B'     m1 = A'B
  m2 = AB'      m3 = AB
```

### Ejemplo resuelto

**Simplifica `F(A,B) = Σm(1, 2, 3)`**

```
        B=0    B=1
      ┌──────┬──────┐
 A=0  │  0   │  1   │     ← m1 = 1
      ├──────┼──────┤
 A=1  │  1   │  1   │     ← m2 = 1, m3 = 1
      └──────┴──────┘

Grupo 1 (renglón inferior, m2+m3): A cambia? No, A=1 siempre.
                                    B cambia? Sí (0 y 1) → B se elimina
                                    → término:  A
                                    
Grupo 2 (columna derecha, m1+m3):  A cambia? Sí → A se elimina
                                    B=1 siempre
                                    → término:  B

F = A + B    ✔
```

Verificación: `A'B + AB' + AB` = `A'B + A(B'+B)` = `A'B + A` = `A + B` (absorción 2) ✔

---

## 4. Mapa de 3 variables

### Estructura (memorízala tal cual)

```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │ m0  │ m1  │ m3  │ m2  │
       ├─────┼─────┼─────┼─────┤
  A=1  │ m4  │ m5  │ m7  │ m6  │
       └─────┴─────┴─────┴─────┘
```

> **Nota crítica del orden de los mintérminos:** la fila superior va `0, 1, 3, 2` —
> **NO** `0, 1, 2, 3`. Es consecuencia del código Gray. La fila inferior va
> `4, 5, 7, 6`. Este es el segundo error más común.

### Adyacencias — la propiedad del "toroide"

```
El mapa se "envuelve": los bordes izquierdo y derecho SON ADYACENTES.

       00    01    11    10
     ┌─────┬─────┬─────┬─────┐
     │ m0  │ m1  │ m3  │ m2  │
     └─────┴─────┴─────┴─────┘
        ↑                 ↑
        └─────────────────┘
         m0 y m2 son vecinos
         (000 y 010 difieren en 1 bit) ✔

Imagina el mapa impreso en un cilindro: los extremos se tocan.
```

### Ejemplo resuelto 1

**Simplifica `F(A,B,C) = Σm(0, 1, 4, 5)`**

```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  1  │  1  │  0  │  0  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  1  │  0  │  0  │
       └─────┴─────┴─────┴─────┘
        └──────────┘
        Grupo de 4

Analizando el grupo de 4 (m0, m1, m4, m5):
   A vale 0 y 1  → A cambia → se ELIMINA
   B vale 0 en todas → B se queda como B'
   C vale 0 y 1  → C cambia → se ELIMINA

F = B'    ✔

Verificación algebraica:
  A'B'C' + A'B'C + AB'C' + AB'C
= A'B'(C'+C) + AB'(C'+C)
= A'B' + AB' = B'(A'+A) = B'  ✔
```

### Ejemplo resuelto 2 (con envolvimiento)

**Simplifica `F(A,B,C) = Σm(0, 2, 4, 6)`**

```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  1  │  0  │  0  │  1  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  1  │  0  │  0  │  1  │
       └─────┴─────┴─────┴─────┘
        └───┘             └───┘
          └─── se envuelven, forman UN grupo de 4 ───┘

Grupo (m0, m2, m4, m6):
   A cambia (0 y 1)     → se elimina
   B cambia (0 y 1)     → se elimina
   C vale 0 en las cuatro → queda C'

F = C'    ✔

(Tiene sentido: los mintérminos 0,2,4,6 son exactamente los pares,
 y un número binario es par cuando su LSB es 0.)
```

### Ejemplo resuelto 3 (varios grupos)

**Simplifica `F(A,B,C) = Σm(1, 3, 5, 6, 7)`**

```
              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  1  │  0  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  1  │  1  │  1  │
       └─────┴─────┴─────┴─────┘
              └──G1──┘
                    └──G2──┘  (vertical, m3+m7)
                    
Grupo G1 (m1,m3,m5,m7 — las dos columnas centrales completas):
   A cambia → se elimina
   B cambia (col 01 tiene B=0, col 11 tiene B=1) → se elimina
   C = 1 en las cuatro → queda C
   → término:  C

Grupo G2 (m6,m7 — renglón inferior, columnas 11 y 10):
   A = 1 → queda A
   B = 1 en ambas → queda B
   C cambia → se elimina
   → término:  AB

F = C + AB    ✔
```

**Comprobación rápida:** ¿está cubierto cada 1? m1✔(G1) m3✔(G1) m5✔(G1) m6✔(G2)
m7✔(ambos). Sí. ✔

---

## 5. Mapa de 4 variables

### Estructura completa (la más importante — memorízala)

```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  m0  │  m1  │  m3  │  m2  │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  m4  │  m5  │  m7  │  m6  │
         ├──────┼──────┼──────┼──────┤
  AB=11  │ m12  │ m13  │ m15  │ m14  │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  m8  │  m9  │ m11  │ m10  │
         └──────┴──────┴──────┴──────┘
```

**Truco para llenarla sin equivocarse:** la fila de arriba es `0 1 3 2`. Cada fila
siguiente le suma 4, **pero en orden Gray de filas** (00, 01, 11, 10):
```
Fila 00:  0  1  3  2
Fila 01:  4  5  7  6      (+4)
Fila 11: 12 13 15 14      (+8 respecto a la fila 01)
Fila 10:  8  9 11 10      (+4 respecto a la fila 00)
```

### Adyacencias en 4 variables

```
✔ Izquierda-derecha se envuelven:  m0↔m2,  m4↔m6,  m12↔m14,  m8↔m10
✔ Arriba-abajo se envuelven:       m0↔m8,  m1↔m9,  m3↔m11,  m2↔m10
✔ Las CUATRO ESQUINAS forman un grupo válido: m0, m2, m8, m10

  ┌──1──┬─────┬─────┬──1──┐
  │     │     │     │     │
  ├─────┼─────┼─────┼─────┤
  ├─────┼─────┼─────┼─────┤
  ├──1──┼─────┼─────┼──1──┤
  └─────┴─────┴─────┴─────┘
  
  Grupo de las 4 esquinas → B'D'
  (Piensa en el mapa como una dona/toroide: las esquinas se tocan.)
```

### Ejemplo resuelto completo — el típico de examen

**Simplifica `F(A,B,C,D) = Σm(0, 1, 2, 5, 8, 9, 10)`**

```
Paso 1 — Llenar el mapa:

                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  1   │   m0,m1,m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  0   │  0   │   m5
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  1   │   m8,m9,m10
         └──────┴──────┴──────┴──────┘

Paso 2 — Buscar grupos, EMPEZANDO POR LOS MÁS GRANDES:

  ¿Grupo de 8?  No hay.
  
  ¿Grupos de 4?
    G1: m0, m1, m8, m9  (columnas 00 y 01, filas 00 y 10 — se envuelven arriba-abajo)
        A cambia (0,1) → elimina
        B = 0 en todas → B'
        C = 0 en todas → C'
        D cambia (0,1) → elimina
        → término: B'C'
        
    G2: m0, m2, m8, m10 (las CUATRO ESQUINAS)
        A cambia → elimina
        B = 0    → B'
        C cambia → elimina
        D = 0    → D'
        → término: B'D'
        
    G3: m1, m5  ... solo 2. Pero ¿hay uno de 4 que cubra m5?
        m1, m5, m9, m13 → m13 = 0, no sirve.
        m5, m7, m13, m15 → todos 0 excepto m5, no sirve.
        m1, m3, m5, m7 → m3 y m7 son 0, no sirve.
        → m5 solo puede formar par: m1+m5
        G3: m1, m5
            A = 0 → A'
            B cambia → elimina
            C = 0 → C'
            D = 1 → D
            → término: A'C'D

Paso 3 — Verificar cobertura:
  m0 ✔(G1,G2)  m1 ✔(G1,G3)  m2 ✔(G2)  m5 ✔(G3)
  m8 ✔(G1,G2)  m9 ✔(G1)     m10 ✔(G2)
  Todos cubiertos. ✔

RESULTADO:  F = B'C' + B'D' + A'C'D
```

**Costo del circuito resultante:** 3 AND (de 2,2,3 entradas) + 1 OR de 3 entradas +
3 inversores. Contra la versión canónica: 7 AND de 4 entradas + 1 OR de 7 entradas.

---

## 6. Reglas completas de agrupación

> Estas 8 reglas son el algoritmo completo. Síguelas en orden y nunca fallarás.

```
REGLA 1 — Los grupos solo pueden tener 1, 2, 4, 8 o 16 casillas.
          NUNCA 3, 5, 6, 7... (potencias de 2 únicamente)

REGLA 2 — Los grupos deben ser rectangulares o cuadrados.
          NO se valen formas de L, T, Z ni diagonales.

REGLA 3 — Solo se agrupan unos (para SOP). Nunca incluyas un cero.

REGLA 4 — Cada grupo debe ser LO MÁS GRANDE POSIBLE.
          Un grupo de 8 elimina 3 variables.
          Un grupo de 4 elimina 2 variables.
          Un grupo de 2 elimina 1 variable.
          Un grupo de 1 no elimina ninguna.

REGLA 5 — Se pueden SOBREPONER los grupos. Un mismo 1 puede estar en varios.
          Eso no es un error, es deseable si permite grupos más grandes.

REGLA 6 — Los bordes se envuelven (izq-der y arriba-abajo). Las esquinas
          forman grupo entre sí.

REGLA 7 — Usa la MENOR CANTIDAD de grupos que cubra TODOS los unos.
          
REGLA 8 — Todo 1 debe estar en al menos un grupo. Ninguno puede quedar fuera.
```

### Tabla: tamaño de grupo → variables eliminadas

| Casillas del grupo | Variables eliminadas | Literales del término (en mapa de 4 var.) |
|---|---|---|
| 1 | 0 | 4 |
| 2 | 1 | 3 |
| 4 | 2 | 2 |
| 8 | 3 | 1 |
| 16 | 4 | 0 (F = 1) |

**Regla general:** un grupo de `2ᵏ` casillas elimina `k` variables.

### Procedimiento paso a paso (el algoritmo que debes seguir siempre)

```
1. Llena el mapa con los unos.
2. ¿Hay algún 1 aislado (sin vecinos)? Ese es un grupo de 1, es obligatorio.
3. Busca grupos de 16, luego de 8, luego de 4, luego de 2, luego de 1.
4. Para cada 1, pregúntate: ¿de cuántas formas puedo cubrirlo?
   Si solo hay UNA forma máxima → ese grupo es ESENCIAL, tómalo obligatoriamente.
5. Cubre los unos restantes con los grupos más grandes posibles.
6. Escribe el término de cada grupo:
     - variable constante en 1 → aparece normal
     - variable constante en 0 → aparece complementada
     - variable que cambia    → NO aparece
7. Suma (OR) todos los términos.
8. VERIFICA: sustituye 2 o 3 mintérminos en tu expresión final.
```

---

## 7. Implicantes primos y esenciales

> Vocabulario que **sí preguntan** en el examen teórico.

| Término | Definición | En el mapa |
|---|---|---|
| **Implicante** | Cualquier producto que implique F (donde el producto vale 1, F vale 1) | Cualquier grupo válido |
| **Implicante primo (IP)** | Un grupo que **no puede crecer más** | Grupo máximo |
| **Implicante primo esencial (IPE)** | Un IP que cubre **al menos un 1 que ningún otro IP cubre** | Grupo obligatorio |
| **Implicante primo redundante** | Un IP cuyos unos ya están todos cubiertos por otros | Se descarta |

### Ejemplo resuelto — identificando IPE

**`F(A,B,C,D) = Σm(0, 1, 2, 3, 4, 5, 10, 11, 14, 15)`**

```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  1   │  1   │   m0 m1 m3 m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  1   │  1   │  0   │  0   │   m4 m5
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  1   │  1   │   m15 m14
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  0   │  1   │  1   │   m11 m10
         └──────┴──────┴──────┴──────┘

Implicantes primos:
  IP1: fila superior completa (m0,m1,m3,m2) → A'B'
  IP2: m0,m1,m4,m5 (cuadro superior izquierdo) → A'C'
  IP3: m10,m11,m14,m15 (cuadro inferior derecho) → AC

Análisis de esencialidad:
  m2, m3  → SOLO los cubre IP1  →  IP1 es ESENCIAL ✔
  m4, m5  → SOLO los cubre IP2  →  IP2 es ESENCIAL ✔
  m10,m11,m14,m15 → SOLO los cubre IP3 → IP3 es ESENCIAL ✔

F = A'B' + A'C' + AC

Verifica cobertura: m0✔ m1✔ m2✔ m3✔ m4✔ m5✔ m10✔ m11✔ m14✔ m15✔
```

### Cuándo hay más de una solución mínima

A veces existen **dos o más expresiones igualmente mínimas**. Ambas son correctas.

```
Ejemplo: F(A,B,C) = Σm(0, 1, 5, 7, 6, 2)

Puedes obtener:   F = A'C' + AC + BC'   (una solución)
o bien:           F = A'C' + AC + A'B   (otra, igual de barata)

Si tu profesor pide "la" mínima y tú das otra con el mismo número de
compuertas y literales, es válida. Argumenta el conteo.
```

---

## 8. Condiciones "no importa"

### Idea central
A veces ciertas combinaciones de entrada **nunca ocurren** en el sistema real. Como no
te importa qué haga la salida ahí, puedes **elegir el valor que más te convenga** (0 o
1) para simplificar más. Se marcan con `X` o `d`.

### El caso clásico: entrada BCD

Un dígito BCD usa 4 bits pero solo llega hasta 9. Las combinaciones **10 a 15
(1010–1111) nunca se presentan**. Esos son 6 don't cares gratis.

### Ejemplo resuelto — Detector de número primo en BCD

**Diseña un circuito que reciba un dígito BCD (0–9) y active la salida si el número es
primo (2, 3, 5, 7).**

```
F = Σm(2, 3, 5, 7) + d(10, 11, 12, 13, 14, 15)

                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  0   │  0   │  1   │  1   │   m3, m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  0   │   m5, m7
         ├──────┼──────┼──────┼──────┤
  AB=11  │  X   │  X   │  X   │  X   │   m12..m15 (don't care)
         ├──────┼──────┼──────┼──────┤
  AB=10  │  0   │  0   │  X   │  X   │   m11, m10 (don't care)
         └──────┴──────┴──────┴──────┘

SIN usar don't cares (tratándolos como 0):
    Grupos: (m3,m7) → A'D... veamos: m3=0011, m7=0111 → A=0,C=1,D=1, B cambia → A'CD
            (m2,m3) → A'B'C
            (m5,m7) → A'BD
    F = A'CD + A'B'C + A'BD           (3 términos, 9 literales)

CON don't cares (eligiendo el valor conveniente):
    G1: m3, m7, m11, m15  (columna 11 completa) → C=1, D=1, A y B cambian → CD
    G2: m2, m3, m10, m11  (columnas 11 y 10, filas 00 y 10 — se envuelven) → B'C
    G3: m5, m7, m13, m15  (columna 01 y 11, filas 01 y 11) → BD
    
    F = CD + B'C + BD                 (3 términos, 6 literales) ✔ MEJOR
```

**Ahorro:** de 9 literales a 6, y las AND pasan de 3 entradas a 2 entradas.

### ⚠️ Reglas para los don't care

```
✔ Puedes INCLUIR un X en un grupo si te ayuda a hacerlo más grande.
✔ Puedes IGNORAR un X si no te sirve.
✘ NUNCA formes un grupo que contenga SOLO X (sería un término inútil que
   nunca se activa con entradas reales... y desperdicias hardware).
```

### Dónde aparecen los don't care en la vida real
- Entradas BCD (combinaciones 10–15)
- Estados de una máquina que nunca se alcanzan (módulo 09)
- Combinaciones de sensores físicamente imposibles
  (ej: un cilindro neumático no puede estar extendido Y retraído a la vez)
- Salidas que no se usan en cierto modo de operación

---

## 9. Obtener POS con el mapa

### El procedimiento (más simple de lo que parece)

```
1. Agrupa los CEROS en vez de los unos (mismas reglas).
2. Eso te da F' en forma SOP.
3. Aplica De Morgan a F' para obtener F en POS.
```

### Ejemplo resuelto

**`F(A,B,C,D) = Σm(0, 1, 2, 5, 8, 9, 10)`** (el mismo del ejemplo del §5)

```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  1   │
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  0   │  0   │
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  1   │
         └──────┴──────┴──────┴──────┘

Agrupando CEROS:
  G1: columna CD=11 completa (m3,m7,m15,m11) → C=1, D=1 → término CD
  G2: m4, m6, m12, m14 ... veamos qué ceros hay:
      Ceros: m3, m4, m6, m7, m11, m12, m13, m14, m15
      
  G1: m3,m7,m15,m11 (columna 11)        → CD
  G2: m12,m13,m15,m14 (fila AB=11)      → AB
  G3: m4,m6,m12,m14 (filas 01 y 11, columnas 00 y 10)
      A cambia, B=1, C cambia... esperemos: 
      m4=0100, m6=0110, m12=1100, m14=1110
      A: 0,0,1,1 cambia → elimina
      B: 1,1,1,1 → B
      C: 0,1,0,1 cambia → elimina
      D: 0,0,0,0 → D'
      → término BD'
      
F' = CD + AB + BD'

Aplicando De Morgan:
F = (F')' = (CD + AB + BD')'
          = (CD)' · (AB)' · (BD')'
          = (C' + D')(A' + B')(B' + D)      ← POS ✔
```

**¿Cuál conviene, SOP o POS?** La que dé menos compuertas. Aquí:
```
SOP: F = B'C' + B'D' + A'C'D   → 3 AND + 1 OR = 4 compuertas
POS: F = (C'+D')(A'+B')(B'+D)  → 3 OR + 1 AND = 4 compuertas
```
Empatan. Cuando eso pasa, elige SOP (se implementa directo con NAND).

---

## 10. Mapa de 5 variables

Para 5 variables se usan **dos mapas de 4 variables**, uno para `A=0` y otro para
`A=1`, colocados **uno junto al otro como si fueran hojas de un libro**.

```
        A = 0                              A = 1
              CD                                 CD
      00   01   11   10                  00   01   11   10
    ┌────┬────┬────┬────┐              ┌────┬────┬────┬────┐
 00 │ m0 │ m1 │ m3 │ m2 │           00 │m16 │m17 │m19 │m18 │
    ├────┼────┼────┼────┤              ├────┼────┼────┼────┤
 01 │ m4 │ m5 │ m7 │ m6 │           01 │m20 │m21 │m23 │m22 │
BC  ├────┼────┼────┼────┤          BC  ├────┼────┼────┼────┤
 11 │m12 │m13 │m15 │m14 │           11 │m28 │m29 │m31 │m30 │
    ├────┼────┼────┼────┤              ├────┼────┼────┼────┤
 10 │ m8 │ m9 │m11 │m10 │           10 │m24 │m25 │m27 │m26 │
    └────┴────┴────┴────┘              └────┴────┴────┴────┘
```

**Regla adicional de adyacencia:** casillas en la **misma posición** de ambos mapas
son adyacentes (difieren solo en A). Si agrupas `m5` y `m21`, la variable A se
elimina.

```
Ejemplo: F = Σm(0, 1, 16, 17)
   m0 y m1 están en el mapa A=0, posición (BC=00, CD=00 y 01)
   m16 y m17 están en el mapa A=1, MISMA posición
   
   Grupo de 4 que atraviesa ambos mapas:
     A cambia → elimina
     B = 0, C = 0 → B'C'
     D cambia → elimina
     E = 0 en... (aquí depende de la asignación de variables)
   
   → F = B'C'D'   (con variables ABCDE)
```

**Consejo práctico:** para 5 variables o más, ya conviene usar Quine-McCluskey o una
herramienta de software. El mapa de 6 variables (4 mapas) es técnicamente posible pero
muy propenso a errores.

---

## 11. Quine-McCluskey

### Para qué sirve
Es el método **tabular** y **algorítmico** de simplificación. Ventajas sobre Karnaugh:

- Funciona con cualquier número de variables
- Es programable (los sintetizadores de VHDL usan variantes de esto)
- No depende de la vista ni del ojo humano

Desventaja: es tedioso a mano.

### Procedimiento paso a paso

**Ejemplo: `F(A,B,C,D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14)`**

#### Paso 1 — Agrupar mintérminos por cantidad de unos

| Grupo | Mintérmino | Binario ABCD |
|---|---|---|
| 0 unos | m0 | 0000 |
| 1 uno | m1 | 0001 |
| | m2 | 0010 |
| | m8 | 1000 |
| 2 unos | m5 | 0101 |
| | m6 | 0110 |
| | m9 | 1001 |
| | m10 | 1010 |
| 3 unos | m7 | 0111 |
| | m14 | 1110 |

#### Paso 2 — Combinar términos de grupos adyacentes que difieran en 1 bit

Se marca la posición que cambia con `–`. Los términos combinados se marcan con ✓.

```
Grupo 0 vs Grupo 1:
  m0(0000) + m1(0001)  → (0,1)   000–   ✓✓
  m0(0000) + m2(0010)  → (0,2)   00–0   ✓✓
  m0(0000) + m8(1000)  → (0,8)   –000   ✓✓

Grupo 1 vs Grupo 2:
  m1(0001) + m5(0101)  → (1,5)   0–01   ✓✓
  m1(0001) + m9(1001)  → (1,9)   –001   ✓✓
  m2(0010) + m6(0110)  → (2,6)   0–10   ✓✓
  m2(0010) + m10(1010) → (2,10)  –010   ✓✓
  m8(1000) + m9(1001)  → (8,9)   100–   ✓✓
  m8(1000) + m10(1010) → (8,10)  10–0   ✓✓

Grupo 2 vs Grupo 3:
  m5(0101) + m7(0111)  → (5,7)   01–1   ✓✓
  m6(0110) + m7(0111)  → (6,7)   011–   ✓✓
  m6(0110) + m14(1110) → (6,14)  –110   ✓✓
  m10(1010)+ m14(1110) → (10,14) 1–10   ✓✓
```

#### Paso 3 — Segunda combinación (términos de 4)

Solo se combinan pares con el guion **en la misma posición**:

```
  (0,1)000–  + (8,9)100–   → (0,1,8,9)    –00–     ✓
  (0,2)00–0  + (8,10)10–0  → (0,2,8,10)   –0–0     ✓
  (0,8)–000  + (1,9)–001   → (0,1,8,9)    –00–     (duplicado)
  (0,8)–000  + (2,10)–010  → (0,2,8,10)   –0–0     (duplicado)
  (2,6)0–10  + (10,14)1–10 → (2,6,10,14)  ––10     ✓
  (2,10)–010 + (6,14)–110  → (2,6,10,14)  ––10     (duplicado)
  
Términos que NO se pudieron combinar (son IMPLICANTES PRIMOS):
  (1,5)  0–01  →  A'C'D
  (5,7)  01–1  →  A'BD
  (6,7)  011–  →  A'BC
```

#### Paso 4 — Tercera combinación
Los términos de 4 no se pueden combinar más (guiones en posiciones distintas).

**Lista final de implicantes primos:**

| IP | Cobertura | Binario | Expresión |
|---|---|---|---|
| P1 | (0,1,8,9) | –00– | `B'C'` |
| P2 | (0,2,8,10) | –0–0 | `B'D'` |
| P3 | (2,6,10,14) | ––10 | `CD'` |
| P4 | (1,5) | 0–01 | `A'C'D` |
| P5 | (5,7) | 01–1 | `A'BD` |
| P6 | (6,7) | 011– | `A'BC` |

#### Paso 5 — Tabla de cobertura

|  | 0 | 1 | 2 | 5 | 6 | 7 | 8 | 9 | 10 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|
| **P1** `B'C'` | X | X | | | | | X | X | | |
| **P2** `B'D'` | X | | X | | | | X | | X | |
| **P3** `CD'` | | | X | | X | | | | X | X |
| **P4** `A'C'D` | | X | | X | | | | | | |
| **P5** `A'BD` | | | | X | | X | | | | |
| **P6** `A'BC` | | | | | X | X | | | | |

**Busca columnas con una sola X → esos IP son esenciales:**
```
Columna 9  → solo P1  →  P1 ES ESENCIAL
Columna 14 → solo P3  →  P3 ES ESENCIAL
```

**Con P1 y P3 quedan cubiertos:** 0, 1, 2, 6, 8, 9, 10, 14
**Faltan:** 5 y 7

```
¿Quién cubre 5 y 7?
  P4 cubre 5 (no 7)
  P5 cubre 5 y 7  ← ¡uno solo basta!
  P6 cubre 6 y 7 (6 ya está cubierto)
  
  Elegimos P5 → cubre ambos con un solo término. ✔
```

**RESULTADO:** `F = B'C' + CD' + A'BD`

**Verificación con Karnaugh** (siempre vale la pena cruzar métodos):
```
                    CD
            00     01     11     10
         ┌──────┬──────┬──────┬──────┐
  AB=00  │  1   │  1   │  0   │  1   │  m0 m1 m2
         ├──────┼──────┼──────┼──────┤
  AB=01  │  0   │  1   │  1   │  1   │  m5 m7 m6
         ├──────┼──────┼──────┼──────┤
  AB=11  │  0   │  0   │  0   │  1   │  m14
         ├──────┼──────┼──────┼──────┤
  AB=10  │  1   │  1   │  0   │  1   │  m8 m9 m10
         └──────┴──────┴──────┴──────┘
         
  B'C' = filas 00 y 10, columnas 00 y 01 → m0,m1,m8,m9 ✔
  CD'  = columna 10 completa → m2,m6,m14,m10 ✔
  A'BD = fila 01, columnas 01 y 11 → m5,m7 ✔
  
  Coincide. ✔
```

---

## 12. Riesgos (hazards)

> Este tema separa a quien "sabe teoría" de quien **hace circuitos que funcionan**.
> Es probable que lo pregunten en el examen final o que te lo topes en el laboratorio
> sin saber qué está pasando.

### El problema

En el papel, un cambio de entrada produce instantáneamente el cambio de salida. En la
realidad **cada compuerta tarda entre 5 y 20 ns**. Si dos caminos distintos hacia la
salida tienen retardos distintos, durante unos nanosegundos la salida puede tomar un
valor **incorrecto**: un **glitch**.

### Ejemplo concreto — hazard estático 1

```
F = AB + A'C

Situación: B = 1, C = 1, y A cambia de 1 a 0.

Analíticamente:
   Antes:  A=1 → F = 1·1 + 0·1 = 1
   Después: A=0 → F = 0·1 + 1·1 = 1
   → F debería quedarse en 1 todo el tiempo.

En la realidad, con A' generado por un inversor que tarda 10 ns:

  A     ─────────┐
                 └────────────
                 
  A'    ──────────────┐
        (10 ns tarde)  └──────  ← ¡espera! A' sube 10 ns DESPUÉS
        
  AB    ─────────┐              ← baja inmediatamente cuando A baja
                 └────────────
                 
  A'C   ──────────────┐         ← sube 10 ns después
                      └────────
                      
  F     ─────────┐  ┌──────────
                 └──┘
                  ↑
              ¡GLITCH de 10 ns en 0!
```

**Consecuencia real:** si esa `F` alimenta la entrada de reloj de un contador o el
CLEAR de un flip-flop, el contador cuenta de más o se borra solo. Es la típica falla
"a veces funciona, a veces no" que te vuelve loco en el laboratorio.

### Tipos de riesgo

| Tipo | Descripción |
|---|---|
| **Estático-1** | La salida debía quedarse en 1 y hace un pulso a 0 |
| **Estático-0** | La salida debía quedarse en 0 y hace un pulso a 1 |
| **Dinámico** | La salida debía cambiar una vez y cambia 3 veces (0→1→0→1) |
| **De función** | Dos o más entradas cambian simultáneamente (no se puede eliminar con lógica) |

### Cómo detectarlos en el mapa de Karnaugh

```
REGLA: hay riesgo cuando DOS UNOS ADYACENTES están cubiertos por
       grupos DIFERENTES que no se traslapan.

F = AB + A'C  →  Σm(3, 5, 7)... veamos en el mapa de 3 variables:

              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  1  │  0  │   m1, m3   ← A'C cubre m1 y m3
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  0  │  1  │  1  │   m7, m6   ← AB cubre m6 y m7
       └─────┴─────┴─────┴─────┘
                └─┬─┘
            m3 y m7 son adyacentes (verticalmente)
            pero están en grupos DIFERENTES  →  ¡HAY RIESGO!
```

### Cómo eliminarlos: agregar el término de consenso

```
Se agrega un grupo REDUNDANTE que cubra la frontera:

              BC
         00    01    11    10
       ┌─────┬─────┬─────┬─────┐
  A=0  │  0  │  1  │  1  │  0  │
       ├─────┼─────┼─────┼─────┤
  A=1  │  0  │  0  │  1  │  1  │
       └─────┴─────┴─────┴─────┘
                  └─┬─┘
              grupo extra: m3 + m7 → BC

F_sin_riesgo = AB + A'C + BC        ← ¡el término de consenso!
```

**Nota la ironía:** en el módulo 02 aprendiste que `BC` es *redundante* por el teorema
del consenso. **Aquí lo agregas a propósito.** Cuando A cambia, el término `BC`
mantiene la salida en 1 sin depender de A ni de A'. El glitch desaparece.

```
Nueva forma de onda:

  BC    ──────────────────────   ← siempre 1 (B=1, C=1), no depende de A
  F     ──────────────────────   ← ¡ya no hay glitch!  ✔
```

### ⚠️ Cuándo importa y cuándo no

```
NO IMPORTA si:
  - La salida va a un circuito SÍNCRONO (el flip-flop solo mira en el flanco
    de reloj, y para entonces el glitch ya pasó). Módulo 07.
  - La salida va a un LED que un humano observa.

SÍ IMPORTA MUCHO si:
  - La salida va a un CLK, CLEAR o PRESET de un flip-flop (asíncrono)
  - La salida va a una señal de habilitación de memoria
  - La salida va a un circuito asíncrono
  - La salida dispara una interrupción
```

**Regla de oro de la industria:** por eso casi todo el diseño digital moderno es
**síncrono** — para que los hazards simplemente no importen.

---

## ⚠️ Errores típicos del módulo 03

1. **Escribir las columnas en orden binario** (00,01,10,11) en vez de Gray
   (00,01,11,10). Invalida todo el mapa.
2. **Numerar mal los mintérminos**. En 3 variables la fila es `0,1,3,2` no `0,1,2,3`.
3. **Olvidar el envolvimiento** de bordes y esquinas. Pierdes grupos grandes.
4. **Hacer grupos de 3, 5 o 6 casillas.** Solo potencias de 2.
5. **No hacer los grupos lo más grandes posible.** El resultado "funciona" pero no es
   mínimo, y te bajan puntos.
6. **Dejar un 1 sin cubrir.** El circuito no cumple la especificación.
7. **Formar un grupo de puros don't care.** Hardware desperdiciado.
8. **Al agrupar ceros para POS, olvidar aplicar De Morgan** y entregar F' como si
   fuera F.
9. **No verificar el resultado.** Sustituye al menos 2 mintérminos al final.

---

## 🔗 Dónde lo vas a volver a ver

| Concepto | Reaparece en |
|---|---|
| Simplificación SOP | 04 (diseño con MUX), 05 (ALU), 09 (lógica de excitación) |
| Don't care | 09 (estados no usados en máquinas de estado) |
| Hazards | 07 (por qué el diseño síncrono ganó), 08 (contadores) |
| Quine-McCluskey | 11 (es lo que hace el sintetizador de VHDL internamente) |

---

## 📝 Ejercicios

**Nivel 1 — Mapas de 3 variables**

1. Simplifica `F(A,B,C) = Σm(0, 2, 4, 5, 6)`
2. Simplifica `F(A,B,C) = Σm(1, 2, 3, 4, 5)`
3. Simplifica `F(A,B,C) = Σm(0, 1, 2, 3, 4, 5, 6, 7)` (¿qué esperas obtener?)

**Nivel 2 — Mapas de 4 variables**

4. Simplifica `F(A,B,C,D) = Σm(0, 2, 5, 7, 8, 10, 13, 15)`
5. Simplifica `F(A,B,C,D) = Σm(1, 3, 5, 7, 9, 11, 13, 15)` (¿qué observas?)
6. Simplifica `F(A,B,C,D) = Σm(0, 2, 8, 10)` (usa las esquinas)
7. Simplifica `F(A,B,C,D) = Σm(4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)`

**Nivel 3 — Don't cares**

8. `F(A,B,C,D) = Σm(1, 3, 7, 11, 15) + d(0, 2, 5)`
9. Diseña un circuito que reciba un dígito BCD y active la salida si el número es
   mayor o igual a 5. Usa los don't cares de 10 a 15.
10. Diseña un detector de "dígito BCD inválido": la salida vale 1 si la entrada de
    4 bits **no** es un dígito BCD válido.

**Nivel 4 — POS e implicantes**

11. Para `F(A,B,C,D) = Σm(0, 1, 4, 5, 10, 11, 14, 15)`, obtén la expresión mínima en
    SOP y en POS. ¿Cuál conviene implementar?
12. Para `F(A,B,C,D) = Σm(0, 1, 2, 4, 5, 6, 8, 9, 12, 13, 14)`, identifica todos los
    implicantes primos y señala cuáles son esenciales.

**Nivel 5 — Quine-McCluskey y hazards**

13. Resuelve con Quine-McCluskey: `F(A,B,C,D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14)`
    y compara con el resultado de Karnaugh.
14. La función `F = A'B + AC` tiene un hazard estático. (a) Identifícalo en el mapa.
    (b) Determina qué entradas lo provocan. (c) Agrega el término que lo elimina.
    (d) Dibuja el diagrama de tiempos antes y después.

**Nivel 6 — Aplicación integrada**

15. Un tanque tiene 3 sensores de nivel (bajo `L`, medio `M`, alto `H`), activos en 1
    cuando el líquido los cubre. Como el líquido cubre los sensores de abajo hacia
    arriba, ciertas combinaciones son imposibles. (a) Identifica cuáles y márcalas
    como don't care. (b) Diseña la lógica que encienda la bomba de llenado cuando el
    nivel esté por debajo de medio y la apague al llegar al alto. (c) Simplifica con
    Karnaugh e implementa con NAND.

---

## ✅ Checklist del módulo 03

- [ ] Dibujar de memoria un mapa de 4 variables con sus mintérminos correctos
- [ ] Explicar por qué el orden es Gray y no binario
- [ ] Aplicar las 8 reglas de agrupación
- [ ] Reconocer el grupo de las 4 esquinas
- [ ] Usar don't cares para mejorar la simplificación
- [ ] Obtener la POS agrupando ceros y aplicando De Morgan
- [ ] Identificar implicantes primos esenciales
- [ ] Resolver una función de 4 variables por Quine-McCluskey
- [ ] Detectar un hazard en el mapa y eliminarlo con el término de consenso

**Siguiente:** [`04-combinacionales-msi.md`](04-combinacionales-msi.md)
