# Mini-Proyecto, Parte 1: Categoría, velocidad y aceleración (mecanismos a–e)

Resolución de los puntos 2 a 9 del pizarrón para los cinco mecanismos de cuatro barras de la diapositiva.

- Figuras: [`figuras/`](figuras) (una por mecanismo).
- Tablas completas: [`resultados.md`](resultados.md).
- Script que genera todo: [`mecanismos.py`](mecanismos.py). Se ejecuta con `python3 mecanismos.py` (requiere `numpy` y `matplotlib`).

## Supuestos y convención

| Símbolo | Significado |
|---|---|
| **A** | eslabón izquierdo (pivote fijo **O2**, en el origen) |
| **B** | acoplador |
| **C** | eslabón derecho (pivote fijo **O4**, en (D, 0)) |
| **D** | bancada, la línea punteada entre los pivotes |
| **P** | junta A–B · **Q** = junta B–C |

- **Entrada:** es el eslabón que lleva la flecha en la diapositiva: **C** en a) y c), **A** en b), d) y e).
- **Sentido:** se toma horario para todas las entradas, por eso Δθ es negativo.
- **Δt:** es el tiempo de cada cambio de posición y viene de la diapositiva: a) 0.5 s, b) 0.9 s, c) 1.2 s, d) 1.6 s y e) 2.2 s. En b) el número está sobrescrito; si en realidad dice 0.8 s, basta cambiar `dt` en el script.
- **Unidades:** las longitudes se toman en m. Si la clase las usa en cm, los números quedan iguales pero en cm/s y cm/s².
- **Fórmulas del método gráfico, con 3 posiciones separadas por Δθ:**
  - ω = Δφ / Δt
  - V_t = r · |Δφ| / Δt (velocidad tangencial media en cada tramo 1→2 y 2→3)
  - a_t = (V₂₃ − V₁₂) / Δt (positiva si el punto acelera y negativa si frena)
  - a_n ≈ V² / r (se incluye como referencia)
- **Cómo leer las figuras:**
  - **Panel izquierdo:** las 3 posiciones, las trayectorias (círculos punteados y arcos recorridos), los vectores de velocidad tangencial en cada arco y el vector a_t punteado en la posición 2.
  - **Paneles derechos:** el hodógrafo, es decir la "trayectoria de la velocidad". Ahí se dibujan V₁₂ y V₂₃ desde un origen común. El vector ΔV (punteado) da la dirección de la aceleración: su componente a lo largo de la trayectoria es a_t y su componente hacia el pivote es a_n.

## Cómo se calcularon los vectores de velocidad tangencial

Cada vector tiene magnitud r·|Δφ|/Δt, es perpendicular al eslabón (tangente al arco) y apunta en el sentido del giro. Se dibuja en el punto medio del arco de cada tramo.

1. **Medir los ángulos:** en cada posición se mide el ángulo φ de cada eslabón desde su pivote fijo (O2 para A, O4 para C).
2. **Cambio de ángulo por tramo:** Δφ₁₂ = φ₂ − φ₁ y Δφ₂₃ = φ₃ − φ₂. Negativo es horario y positivo antihorario.
3. **Magnitud:** V = r·|Δφ|/Δt = r·ω, con Δφ en radianes y r igual a la longitud del eslabón.
4. **Dirección:** perpendicular al eslabón, tomada en el ángulo medio φm = (φ₁ + φ₂)/2.
5. **Componentes:** si el giro es antihorario, V·(−sen φm, cos φm); si es horario, V·(sen φm, −cos φm).

**Ejemplo, mecanismo a), tramo 1→2:**

| Junta | φ₁ (°) | φ₂ (°) | Δφ (° / rad) | V (m/s) | φm (°) | (Vx, Vy) (m/s) |
|---|---|---|---|---|---|---|
| Q (C, r = 2.5) | 100.0 | 70.0 | −30.00 / 0.5236 | 2.5 × 0.5236 / 0.5 = 2.618 | 85.0 | (2.608, −0.228) |
| P (A, r = 1.5) | 129.4 | 88.3 | −41.09 / 0.7171 | 1.5 × 0.7171 / 0.5 = 2.151 | 108.8 | (2.036, 0.695) |

ΔV = V₂₃ − V₁₂. Su componente a lo largo de la trayectoria entre Δt es a_t y su componente hacia el pivote corresponde a a_n.

## Punto 1: equipo

El equipo es de máximo 3 integrantes.

| # | Nombre |
|---|---|
| 1 | |
| 2 | |
| 3 | |

## Resumen (puntos 2, 3 y 4)

| Mec. | A | B | C | D | S + L | P + Q | Criterio de Grashof | Categoría | Rango de movimiento |
|---|---|---|---|---|---|---|---|---|---|
| a) | 1.5 | 2.0 | 2.5 | 1.0 | 1.0+2.5 = **3.5** | 1.5+2.0 = **3.5** | S+L = P+Q → caso especial | **SCCC**: doble manivela con punto de cambio (la bancada D es la más corta) | C (entrada) y A giran **360°**. Punto de cambio en θC = 0°, donde todo queda colineal. |
| b) | 1.0 | 3.5 | 2.0 | 2.5 | 1.0+3.5 = **4.5** | 2.0+2.5 = **4.5** | S+L = P+Q → caso especial | **SCRR**: manivela-balancín con punto de cambio (A es el más corto) | A (entrada) gira **360°**. C oscila de **0° a 113.6°** (113.6°). |
| c) | 3.0 | 0.5 | 2.0 | 1.5 | 0.5+3.0 = **3.5** | 2.0+1.5 = **3.5** | S+L = P+Q → caso especial | **SRCR**: doble balancín con punto de cambio (el acoplador B es el más corto y gira 360°) | C (entrada) oscila de **0° a 90°**. A oscila de **0° a 56.2°**. |
| d) | 1.0 | 2.0 | 1.0 | 2.0 | 1.0+2.0 = **3.0** | 1.0+2.0 = **3.0** | S+L = P+Q → caso especial | **S2X**: paralelogramo, doble manivela | A y C giran **360°** con la misma velocidad y B se traslada sin girar. Puntos de cambio en 0° y 180°. |
| e) | 2.0 | 1.0 | 2.0 | 1.5 | 1.0+2.0 = **3.0** | 2.0+1.5 = **3.5** | S+L < P+Q → **Grashof** | **GRCR**: doble balancín Grashof (el acoplador B es el más corto y gira 360°) | A (entrada) oscila de **29.0° a 117.2°** (88.2°). C oscila de **62.8° a 151.0°** (88.2°). |

> En los casos especiales (S+L = P+Q), el mecanismo puede quedar con todos los eslabones alineados (punto de cambio). Ahí puede seguir en cualquiera de sus dos configuraciones, así que el rango de los balancines se reporta sólo sobre un circuito.

---

## a) A = 1.5, B = 2.0, C = 2.5, D = 1.0, Δt = 0.5 s

![Mecanismo a](figuras/mecanismo_a.png)

- **Punto 2, criterio de Grashof:** S = D = 1.0, L = C = 2.5, P = A = 1.5 y Q = B = 2.0. S + L = 3.5 = P + Q, así que es un caso especial de Grashof.
- **Punto 3, categoría:** SCCC, doble manivela con punto de cambio. El eslabón más corto es la bancada.
- **Punto 4, rango de movimiento:** C y A giran 360°. En θC = 0° todo queda alineado (punto de cambio).
- **Posiciones (5):** se eligió **Δθ = −30°**. La entrada C pasa por θC = 100° → 70° → 40°. Resultado: θA = 129.4° → 88.3° → 49.7°, y θB = 40.6° → 25.1° → 13.4°.
- **Velocidades tangenciales (6 y 7):**
  - Entrada C: ω = (30° = 0.5236 rad) / 0.5 s = **1.047 rad/s**. V_Q = 2.5 · 1.047 = **2.618 m/s** en los dos tramos.
  - Eslabón A: Δφ₁₂ = −41.09° y Δφ₂₃ = −38.55°. ω₁₂ = 1.434 rad/s y ω₂₃ = 1.346 rad/s. **V_P12 = 2.151 m/s** y **V_P23 = 2.018 m/s**.
  - Acoplador B: ω₁₂ = 0.541 rad/s y ω₂₃ = 0.411 rad/s.
- **Aceleración tangencial (8 y 9):**
  - Junta Q: a_tQ = 0, porque la entrada va a velocidad constante. Sólo tiene a_nQ = 2.618² / 2.5 = 2.74 m/s².
  - Junta P: a_tP = (2.018 − 2.151) / 0.5 = **−0.266 m/s²**. P frena y el vector apunta contra el movimiento.
  - Aceleración angular de A: α_A = 0.177 rad/s².

## b) A = 1.0, B = 3.5, C = 2.0, D = 2.5, Δt = 0.9 s

![Mecanismo b](figuras/mecanismo_b.png)

- **Punto 2, criterio de Grashof:** S = A = 1.0, L = B = 3.5, P = C = 2.0 y Q = D = 2.5. S + L = 4.5 = P + Q, así que es un caso especial de Grashof.
- **Punto 3, categoría:** SCRR, manivela-balancín con punto de cambio. El más corto es A.
- **Punto 4, rango de movimiento:** A gira 360° y C oscila de 0° a 113.6°.
- **Posiciones (5):** se eligió **Δθ = −30°**. La entrada A pasa por θA = 90° → 60° → 30°. Resultado: θC = 62.9° → 42.9° → 21.7°, y θB = 12.9° → 8.1° → 3.9°.
- **Velocidades tangenciales (6 y 7):**
  - Entrada A: ω = 0.5236 / 0.9 = **0.582 rad/s**. V_P = 1.0 · 0.582 = **0.582 m/s**.
  - Salida C: Δφ₁₂ = −19.95° y Δφ₂₃ = −21.17°. ω₁₂ = 0.387 rad/s y ω₂₃ = 0.411 rad/s. **V_Q12 = 0.774 m/s** y **V_Q23 = 0.821 m/s**.
- **Aceleración tangencial (8 y 9):**
  - Junta P: a_tP = 0 (sólo tiene a_nP = 0.34 m/s²).
  - Junta Q: a_tQ = (0.821 − 0.774) / 0.9 = **+0.053 m/s²**. Q acelera.
  - Aceleración angular de C: α_C = 0.026 rad/s².

## c) A = 3.0, B = 0.5, C = 2.0, D = 1.5, Δt = 1.2 s

![Mecanismo c](figuras/mecanismo_c.png)

- **Punto 2, criterio de Grashof:** S = B = 0.5, L = A = 3.0, P = D = 1.5 y Q = C = 2.0. S + L = 3.5 = P + Q, así que es un caso especial de Grashof.
- **Punto 3, categoría:** SRCR, doble balancín con punto de cambio. El acoplador es el más corto y gira 360°.
- **Punto 4, rango de movimiento:** C oscila de 0° a 90° y A de 0° a 56.2°.
- **Posiciones (5):** se eligió **Δθ = −15°**. Es más chico porque C sólo oscila 90°. La entrada C pasa por θC = 80° → 65° → 50°. Resultado: θA = 54.9° → 47.3° → 37.5°, y θB = −75.8° → −51.6° → −35.9°.
- **Velocidades tangenciales (6 y 7):**
  - Entrada C: ω = 0.2618 / 1.2 = **0.218 rad/s**. V_Q = 2.0 · 0.218 = **0.436 m/s**.
  - Salida A: Δφ₁₂ = −7.61° y Δφ₂₃ = −9.81°. **V_P12 = 0.332 m/s** y **V_P23 = 0.428 m/s**.
  - Acoplador B: gira en sentido contrario, con ω₁₂ = 0.353 rad/s y ω₂₃ = 0.228 rad/s.
- **Aceleración tangencial (8 y 9):**
  - Junta Q: a_tQ = 0.
  - Junta P: a_tP = (0.428 − 0.332) / 1.2 = **+0.080 m/s²**. P acelera porque se aleja de su posición límite (A = 56.2°).

## d) A = C = 1.0, B = D = 2.0, Δt = 1.6 s

![Mecanismo d](figuras/mecanismo_d.png)

- **Punto 2, criterio de Grashof:** S = A = C = 1.0 y L = B = D = 2.0. S + L = 3.0 = P + Q, así que es un caso especial de Grashof.
- **Punto 3, categoría:** S2X, paralelogramo (doble manivela).
- **Punto 4, rango de movimiento:** A y C giran 360°. Hay puntos de cambio en 0° y 180°.
- **Posiciones (5):** se eligió **Δθ = −30°**. La entrada A pasa por θA = 90° → 60° → 30°. Se evitó θ = 0°, que es un punto de cambio. Resultado: θC = θA en todo momento y θB = 0°, así que el acoplador se traslada sin girar.
- **Velocidades tangenciales (6 y 7):** ω_A = ω_C = 0.5236 / 1.6 = **0.327 rad/s**. **V_P = V_Q = 1.0 · 0.327 = 0.327 m/s**, iguales y paralelas.
- **Aceleración tangencial (8 y 9):**
  - **a_tP = a_tQ = 0**. Sólo hay aceleración normal, a_n = 0.327² / 1.0 = 0.107 m/s², dirigida hacia O2 y O4.
  - En el hodógrafo, ΔV resulta perpendicular a la trayectoria.

## e) A = C = 2.0, B = 1.0, D = 1.5, Δt = 2.2 s

![Mecanismo e](figuras/mecanismo_e.png)

- **Punto 2, criterio de Grashof:** S = B = 1.0, L = 2.0, P = D = 1.5 y Q = 2.0. S + L = 3.0 < P + Q = 3.5, así que sí es Grashof.
- **Punto 3, categoría:** GRCR, doble balancín Grashof. El acoplador es el más corto y gira 360°.
- **Punto 4, rango de movimiento:** A oscila de 29.0° a 117.2° y C de 62.8° a 151.0°.
- **Posiciones (5):** se eligió **Δθ = −10°**. La entrada A pasa por θA = 80° → 70° → 60°. Resultado: θC = 94.4° → 84.9° → 76.2°, y θB = 1.4° → 6.5° → 12.1°.
- **Velocidades tangenciales (6 y 7):**
  - Entrada A: ω = 0.1745 / 2.2 = **0.0793 rad/s**. V_P = 2.0 · 0.0793 = **0.159 m/s**.
  - Salida C: Δφ₁₂ = −9.48° y Δφ₂₃ = −8.72°. **V_Q12 = 0.150 m/s** y **V_Q23 = 0.138 m/s**.
- **Aceleración tangencial (8 y 9):**
  - Junta P: a_tP = 0.
  - Junta Q: a_tQ = (0.138 − 0.150) / 2.2 = **−0.0055 m/s²**. Q frena.
  - Aceleración angular de C: α_C = 0.0027 rad/s².

---

### Conclusiones

- Cuando el eslabón de entrada gira a Δθ constante, **su** junta no tiene aceleración tangencial y sólo tiene aceleración normal (V²/r).
- La aceleración tangencial aparece en la junta del eslabón de **salida**, porque en intervalos de tiempo iguales recorre ángulos distintos: Δφ₁₂ ≠ Δφ₂₃.
- El paralelogramo (d) es la excepción: la salida copia exactamente a la entrada, así que tampoco tiene aceleración tangencial.
