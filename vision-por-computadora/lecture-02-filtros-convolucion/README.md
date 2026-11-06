# Lecture 2 · Introducción a Filtros y Convolución

> Guía visual en 4 módulos. Cada idea viene con **un diagrama**, **una analogía** y **una frase para recordar**.

| Archivo | Qué es | Cómo usarlo |
|---|---|---|
| `README.md` | Esta guía (Mermaid + ASCII) | Léela en GitHub: los diagramas Mermaid se dibujan solos |
| `guia_interactiva.html` | Versión interactiva con animaciones | Ábrela con doble clic en cualquier navegador (no necesita internet) |
| `convolucion_visual.py` | Demo en la terminal con colores | `pip install numpy` → `python convolucion_visual.py` (o `1`, `2`, `3`, `4`, `--pausa`) |

```mermaid
flowchart LR
    A["1 · Convolución<br/>paso a paso"] --> B["2 · Padding<br/>Stride · Dilation"]
    B --> C["3 · Bordes =<br/>derivadas"]
    C --> D["4 · Filtros a mano<br/>→ CNN"]
```

---

## Módulo 1 · Convolución paso a paso

> 🔦 **Analogía:** el kernel es una **linterna con una plantilla de pesos**. La apoyas sobre un trozo de la imagen, multiplicas cada píxel iluminado por su peso, sumas todo y anotas **un solo número**. Luego mueves la linterna un paso y repites.

### Los ingredientes

```
        Imagen I (5×5)                 Kernel K (3×3)
   ┌────┬────┬────┬────┬────┐        ┌────┬────┬────┐
   │  3 │  3 │  2 │  1 │  0 │        │  0 │  1 │  2 │
   ├────┼────┼────┼────┼────┤        ├────┼────┼────┤
   │  0 │  0 │  1 │  3 │  1 │        │  2 │  2 │  0 │
   ├────┼────┼────┼────┼────┤        ├────┼────┼────┤
   │  3 │  1 │  2 │  2 │  3 │        │  0 │  1 │  2 │
   ├────┼────┼────┼────┼────┤        └────┴────┴────┘
   │  2 │  0 │  0 │  2 │  2 │
   ├────┼────┼────┼────┼────┤      Tamaño de salida:
   │  2 │  0 │  0 │  0 │  1 │      (5 − 3) / 1 + 1 = 3  →  3×3
   └────┴────┴────┴────┴────┘
```

### Paso 1: el kernel se apoya en la esquina superior izquierda

```
   Imagen (ventana ╔═╗)              Parche              Kernel           Parche ⊙ Kernel
   ╔════╤════╤════╗────┬────┐      ┌───┬───┬───┐      ┌───┬───┬───┐      ┌───┬───┬───┐
   ║  3 │  3 │  2 ║  1 │  0 │      │ 3 │ 3 │ 2 │      │ 0 │ 1 │ 2 │      │ 0 │ 3 │ 4 │
   ╟────┼────┼────╢────┼────┤      ├───┼───┼───┤      ├───┼───┼───┤      ├───┼───┼───┤
   ║  0 │  0 │  1 ║  3 │  1 │  →   │ 0 │ 0 │ 1 │  ⊙   │ 2 │ 2 │ 0 │  =   │ 0 │ 0 │ 0 │
   ╟────┼────┼────╢────┼────┤      ├───┼───┼───┤      ├───┼───┼───┤      ├───┼───┼───┤
   ║  3 │  1 │  2 ║  2 │  3 │      │ 3 │ 1 │ 2 │      │ 0 │ 1 │ 2 │      │ 0 │ 1 │ 4 │
   ╚════╧════╧════╝────┼────┤      └───┴───┴───┘      └───┴───┴───┘      └───┴───┴───┘
   │  2 │  0 │  0 │  2 │  2 │
   ├────┼────┼────┼────┼────┤      Σ = 0+3+4 + 0+0+0 + 0+1+4 = 12   ──►  Salida[0,0] = 12
   │  2 │  0 │  0 │  0 │  1 │
   └────┴────┴────┴────┴────┘
```

### El recorrido completo (de izquierda a derecha, de arriba a abajo)

```
 Paso 1        Paso 2        Paso 3            Paso 4 … Paso 9
 ▓▓▓░░         ░▓▓▓░         ░░▓▓▓             (baja una fila y repite)
 ▓▓▓░░   →     ░▓▓▓░   →     ░░▓▓▓   →   ↓
 ▓▓▓░░         ░▓▓▓░         ░░▓▓▓
 ░░░░░         ░░░░░         ░░░░░
 ░░░░░         ░░░░░         ░░░░░

  Cálculo de cada celda de salida:
  ┌──────┬─────────────────────────────────────────────┬──────┐
  │ Paso │ Parche ⊙ K  (productos)                     │  Σ   │
  ├──────┼─────────────────────────────────────────────┼──────┤
  │  1   │ 0+3+4 + 0+0+0 + 0+1+4                       │  12  │
  │  2   │ 0+2+2 + 0+2+0 + 0+2+4                       │  12  │
  │  3   │ 0+1+0 + 2+6+0 + 0+2+6                       │  17  │
  │  4   │ 0+0+2 + 6+2+0 + 0+0+0                       │  10  │
  │  5   │ 0+1+6 + 2+4+0 + 0+0+4                       │  17  │
  │  6   │ 0+3+2 + 4+4+0 + 0+2+4                       │  19  │
  │  7   │ 0+1+4 + 4+0+0 + 0+0+0                       │   9  │
  │  8   │ 0+2+4 + 0+0+0 + 0+0+0                       │   6  │
  │  9   │ 0+2+6 + 0+4+0 + 0+0+2                       │  14  │
  └──────┴─────────────────────────────────────────────┴──────┘

                     Salida (3×3)
                  ┌────┬────┬────┐
                  │ 12 │ 12 │ 17 │
                  ├────┼────┼────┤
                  │ 10 │ 17 │ 19 │
                  ├────┼────┼────┤
                  │  9 │  6 │ 14 │
                  └────┴────┴────┘
```

```mermaid
flowchart LR
    P["Parche 3×3<br/>de la imagen"] --> M["⊙ multiplicar<br/>elemento a elemento"]
    K["Kernel 3×3<br/>(pesos)"] --> M
    M --> S["Σ sumar los 9<br/>productos"]
    S --> O["1 píxel<br/>de salida"]
    O -.->|"mover el kernel<br/>y repetir"| P
```

**Fórmula:** `Y[i, j] = Σₘ Σₙ I[i+m, j+n] · K[m, n]`

> ⚠️ **Detalle de examen:** lo que CNNs y OpenCV llaman "convolución" es **correlación cruzada** (no voltean el kernel). La convolución matemática estricta voltea K 180° antes de deslizarlo. Con kernels simétricos (caja, Gauss, Laplaciano) da igual; con Sobel cambia el signo.

✅ **En una frase:** cada píxel de salida = producto punto entre el kernel y el parche que tiene debajo.

---

## Módulo 2 · Parámetros espaciales

Una sola fórmula une las tres perillas:

```
              ┌                              ┐
              │  N + 2P − D·(K − 1) − 1      │
   O   =   ⌊  │ ───────────────────────────  │ ⌋  + 1
              │            S                 │
              └                              ┘
   N = lado de la imagen   K = lado del kernel   P = padding   S = stride   D = dilation
```

```mermaid
flowchart TB
    subgraph perillas["Las 3 perillas"]
      P["Padding P ↑"] --> P2["salida MÁS GRANDE<br/>bordes rescatados"]
      S["Stride S ↑"] --> S2["salida MÁS PEQUEÑA<br/>(downsampling)"]
      D["Dilation D ↑"] --> D2["campo receptivo MÁS GRANDE<br/>mismos pesos"]
    end
```

### 2.1 Padding: el "paspartú" de ceros

> 🖼️ **Analogía:** como el marco blanco alrededor de una foto. Con un borde de ceros, el kernel puede **centrarse en los píxeles de la orilla**.

```
   SIN PADDING (P = 0, "valid")                ZERO-PADDING (P = 1, "same")

   ┌───┬───┬───┬───┬───┐                       ┌┄┄┄┬┄┄┄┬┄┄┄┬┄┄┄┬┄┄┄┬┄┄┄┬┄┄┄┐
   │ 3 │ 3 │ 2 │ 1 │ 0 │                       ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆
   ├───┼───┼───┼───┼───┤                       ├┄┄┄╆━━━┿━━━┿━━━┿━━━┿━━━╅┄┄┄┤
   │ 0 │ 0 │ 1 │ 3 │ 1 │                       ┆ 0 ┃ 3 │ 3 │ 2 │ 1 │ 0 ┃ 0 ┆
   ├───┼───┼───┼───┼───┤                       ├┄┄┄╂───┼───┼───┼───┼───╂┄┄┄┤
   │ 3 │ 1 │ 2 │ 2 │ 3 │                       ┆ 0 ┃ 0 │ 0 │ 1 │ 3 │ 1 ┃ 0 ┆
   ├───┼───┼───┼───┼───┤                       ├┄┄┄╂───┼───┼───┼───┼───╂┄┄┄┤
   │ 2 │ 0 │ 0 │ 2 │ 2 │                       ┆ 0 ┃ 3 │ 1 │ 2 │ 2 │ 3 ┃ 0 ┆
   ├───┼───┼───┼───┼───┤                       ├┄┄┄╂───┼───┼───┼───┼───╂┄┄┄┤
   │ 2 │ 0 │ 0 │ 0 │ 1 │                       ┆ 0 ┃ 2 │ 0 │ 0 │ 2 │ 2 ┃ 0 ┆
   └───┴───┴───┴───┴───┘                       ├┄┄┄╂───┼───┼───┼───┼───╂┄┄┄┤
                                               ┆ 0 ┃ 2 │ 0 │ 0 │ 0 │ 1 ┃ 0 ┆
   5×5 * 3×3  →  salida 3×3  😢 se encoge       ├┄┄┄╄━━━┷━━━┷━━━┷━━━┷━━━╃┄┄┄┤
   O = (5 + 0 − 2 − 1)/1 + 1 = 3               ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆ 0 ┆
                                               └┄┄┄┴┄┄┄┴┄┄┄┴┄┄┄┴┄┄┄┴┄┄┄┴┄┄┄┘
                                               7×7 * 3×3  →  salida 5×5  😀 mismo tamaño
                                               O = (5 + 2 − 2 − 1)/1 + 1 = 5
```

**¿Por qué "rescata" los bordes?** Cuenta cuántas ventanas usan cada píxel original:

```
   P = 0                         P = 1
   ┌───┬───┬───┬───┬───┐         ┌───┬───┬───┬───┬───┐
   │ 1 │ 2 │ 3 │ 2 │ 1 │ ◄─      │ 4 │ 6 │ 6 │ 6 │ 4 │ ◄─ la esquina pasa
   ├───┼───┼───┼───┼───┤  esquina├───┼───┼───┼───┼───┤    de 1 a 4 usos
   │ 2 │ 4 │ 6 │ 4 │ 2 │  usada  │ 6 │ 9 │ 9 │ 9 │ 6 │
   ├───┼───┼───┼───┼───┤  1 vez  ├───┼───┼───┼───┼───┤
   │ 3 │ 6 │ 9 │ 6 │ 3 │         │ 6 │ 9 │ 9 │ 9 │ 6 │
   ├───┼───┼───┼───┼───┤         ├───┼───┼───┼───┼───┤
   │ 2 │ 4 │ 6 │ 4 │ 2 │         │ 6 │ 9 │ 9 │ 9 │ 6 │
   ├───┼───┼───┼───┼───┤         ├───┼───┼───┼───┼───┤
   │ 1 │ 2 │ 3 │ 2 │ 1 │         │ 4 │ 6 │ 6 │ 6 │ 4 │
   └───┴───┴───┴───┴───┘         └───┴───┴───┴───┴───┘
   centro 9 vs esquina 1         centro 9 vs esquina 4
   → el borde casi "no existe"   → el borde sí cuenta
```

Resultado con el kernel del Módulo 1:

```
   P = 0 → 3×3            P = 1 → 5×5
   ┌────┬────┬────┐       ┌────┬────┬────┬────┬────┐
   │ 12 │ 12 │ 17 │       │  6 │ 14 │ 17 │ 11 │  3 │
   ├────┼────┼────┤       ├────┼────┼────┼────┼────┤
   │ 10 │ 17 │ 19 │       │ 14 │ 12 │ 12 │ 17 │ 11 │
   ├────┼────┼────┤       ├────┼────┼────┼────┼────┤
   │  9 │  6 │ 14 │       │  8 │ 10 │ 17 │ 19 │ 13 │   ← el centro 3×3 es
   └────┴────┴────┘       ├────┼────┼────┼────┼────┤     idéntico a P = 0
                          │ 11 │  9 │  6 │ 14 │ 12 │
                          ├────┼────┼────┼────┼────┤
                          │  6 │  4 │  4 │  6 │  4 │
                          └────┴────┴────┴────┴────┘
```

### 2.2 Stride: el largo del paso

> 👣 **Analogía:** caminar revisando baldosas. Con **S = 1** pisas todas; con **S = 2** una sí y una no: terminas antes, pero tu mapa es más pequeño.

Números = dónde aterriza la esquina superior-izquierda del kernel (imagen 7×7, kernel 3×3, P = 0):

```
   STRIDE 1 → 25 paradas → salida 5×5          STRIDE 2 → 9 paradas → salida 3×3

    1   2   3   4   5   ·   ·                    1   ·   2   ·   3   ·   ·
    6   7   8   9  10   ·   ·                    ·   ·   ·   ·   ·   ·   ·
   11  12  13  14  15   ·   ·                    4   ·   5   ·   6   ·   ·
   16  17  18  19  20   ·   ·                    ·   ·   ·   ·   ·   ·   ·
   21  22  23  24  25   ·   ·                    7   ·   8   ·   9   ·   ·
    ·   ·   ·   ·   ·   ·   ·                    ·   ·   ·   ·   ·   ·   ·
    ·   ·   ·   ·   ·   ·   ·                    ·   ·   ·   ·   ·   ·   ·

   O = (7 − 2 − 1)/1 + 1 = 5                     O = ⌊(7 − 2 − 1)/2⌋ + 1 = 3
```

### 2.3 Dilation: abrir los dedos

> 🖐️ **Analogía:** la mano tiene 5 dedos esté abierta o cerrada, pero abierta **abarca más**. El kernel dilatado usa los **mismos 9 pesos** con huecos entre ellos.

```
   DILATION 1                  DILATION 2                        DILATION 3
   campo receptivo 3×3         campo receptivo 5×5               campo receptivo 7×7

     ■ ■ ■                       ■ · ■ · ■                         ■ · · ■ · · ■
     ■ ■ ■                       · · · · ·                         · · · · · · ·
     ■ ■ ■                       ■ · ■ · ■                         · · · · · · ·
                                 · · · · ·                         ■ · · ■ · · ■
                                 ■ · ■ · ■                         · · · · · · ·
                                                                   · · · · · · ·
   9 pesos                     9 pesos (¡mismo costo!)             ■ · · ■ · · ■

   ■ = píxel que se multiplica por un peso      · = hueco que se salta
   tamaño efectivo  k_ef = D·(K − 1) + 1
```

```mermaid
flowchart LR
    K["Kernel 3×3<br/>9 pesos"] --> D1["D = 1<br/>ve 3×3"]
    K --> D2["D = 2<br/>ve 5×5"]
    K --> D3["D = 3<br/>ve 7×7"]
    D3 --> U["Uso típico:<br/>segmentación (DeepLab),<br/>audio (WaveNet)"]
```

✅ **En una frase:** Padding ↑ → salida más grande y bordes rescatados · Stride ↑ → salida más pequeña · Dilation ↑ → ve más lejos con los mismos pesos.

---

## Módulo 3 · Detección de bordes = derivadas

> ⛰️ **Analogía:** la intensidad es el **perfil de un terreno**; un borde es un **acantilado**. La 1ª derivada es la **pendiente** (pico en el acantilado). La 2ª derivada dice si la pendiente acelera o frena: **cruza por cero** justo en el borde.

### Una fila de píxeles, tres lecturas

```
   x:              0     1     2     3     4     5     6     7
   Intensidad f:   0     0     0     0    255   255   255   255
                  ███   ███   ███   ███   ░░░   ░░░   ░░░   ░░░      (negro → blanco)

                                    255 ┤          ┌─────────────────
   f(x)                                 │          │  ← acantilado
                                      0 ┼──────────┘

   1ª derivada  f′(x) ≈ f(x+1) − f(x)      kernel [−1, +1]
                   0     0     0    255    0     0     0
                                   ███
                                   ███   ◄── PICO = aquí está el borde
                  ───────────────────────────────────────

   2ª derivada  f″(x) ≈ f(x+1) − 2f(x) + f(x−1)      kernel [1, −2, 1]
                         0     0    255  −255    0     0
                                    ███
                                    ███
                  ──────────────────────●──────────────────  ◄── ZERO-CROSSING
                                         ███                     (cambia de + a −)
                                         ███
```

### ¿Por qué Sobel y no la derivada "pura"? El ruido

```
   señal ruidosa             derivada pura [−1, 1]          Sobel = suavizar × derivar
   ▁▂▁▃▁▂ ████████          ▂ ▃ ▂ ▃ █ ▂ ▃ ▂ ▃               ▁ ▁ ▁ ▁ █ ▁ ▁ ▁ ▁
                            picos falsos 😕                  un solo pico claro 😀
```

```mermaid
flowchart LR
    I["Imagen"] --> G["Suavizar<br/>[1 2 1] Sobel<br/>[1 1 1] Prewitt"]
    G --> Dv["Derivar<br/>[−1 0 1]"]
    Dv --> Gx["Gx / Gy"]
    Gx --> Mg["Magnitud<br/>√(Gx² + Gy²)"]
    I --> L["Gauss + Laplaciano<br/>(LoG)"]
    L --> Z["Zero-crossings<br/>= bordes"]
```

### Galería de filtros clásicos

```
   SOBEL X (bordes verticales)        SOBEL Y (bordes horizontales)
   ┌────┬────┬────┐                   ┌────┬────┬────┐
   │ −1 │  0 │ +1 │                   │ −1 │ −2 │ −1 │
   ├────┼────┼────┤                   ├────┼────┼────┤
   │ −2 │  0 │ +2 │  ◄ centro pesa 2  │  0 │  0 │  0 │
   ├────┼────┼────┤                   ├────┼────┼────┤
   │ −1 │  0 │ +1 │                   │ +1 │ +2 │ +1 │
   └────┴────┴────┘                   └────┴────┴────┘
   = [1 2 1]ᵀ · [−1 0 1]              = [−1 0 1]ᵀ · [1 2 1]
     suavizado   derivada

   PREWITT X                          PREWITT Y
   ┌────┬────┬────┐                   ┌────┬────┬────┐
   │ −1 │  0 │ +1 │                   │ −1 │ −1 │ −1 │
   ├────┼────┼────┤                   ├────┼────┼────┤
   │ −1 │  0 │ +1 │  ◄ promedio plano │  0 │  0 │  0 │
   ├────┼────┼────┤                   ├────┼────┼────┤
   │ −1 │  0 │ +1 │                   │ +1 │ +1 │ +1 │
   └────┴────┴────┘                   └────┴────┴────┘
   = [1 1 1]ᵀ · [−1 0 1]

   LAPLACIANO (4 vecinos)             LAPLACIANO (8 vecinos)
   ┌────┬────┬────┐                   ┌────┬────┬────┐
   │  0 │  1 │  0 │                   │  1 │  1 │  1 │
   ├────┼────┼────┤                   ├────┼────┼────┤
   │  1 │ −4 │  1 │  ◄ suma = 0       │  1 │ −8 │  1 │
   ├────┼────┼────┤    (zona plana    ├────┼────┼────┤
   │  0 │  1 │  0 │     → salida 0)   │  1 │  1 │  1 │
   └────┴────┴────┘                   └────┴────┴────┘
   = ∂²/∂x² + ∂²/∂y²  → [1 −2 1] en X  +  [1 −2 1] en Y
```

> 💡 Truco: **todos estos kernels suman 0**. Por eso en una zona plana (sin borde) la respuesta es 0 y solo "se encienden" donde hay cambios.

Qué ve cada filtro sobre un cuadrado blanco:

```
   Original          |Sobel X|           |Sobel Y|           |∇| magnitud
   ░░░░░░░░░░        ░░░░░░░░░░          ░░░░░░░░░░          ░░░░░░░░░░
   ░░██████░░        ░░█░░░░█░░          ░░██████░░          ░░██████░░
   ░░██████░░        ░░█░░░░█░░          ░░░░░░░░░░          ░░█░░░░█░░
   ░░██████░░        ░░█░░░░█░░          ░░░░░░░░░░          ░░█░░░░█░░
   ░░██████░░        ░░█░░░░█░░          ░░██████░░          ░░██████░░
   ░░░░░░░░░░        ░░░░░░░░░░          ░░░░░░░░░░          ░░░░░░░░░░
                     solo verticales     solo horizontales   todos los bordes
```

| Filtro | Derivada | Dirección | Ruido | Idea clave |
|---|---|---|---|---|
| **Prewitt** | 1ª | X o Y | Medio | promedio plano × derivada |
| **Sobel** | 1ª | X o Y | Mejor | suavizado `[1 2 1]` × derivada |
| **Magnitud** | 1ª | Todas | — | `√(Gx² + Gy²)`, ángulo `atan2(Gy, Gx)` |
| **Laplaciano** | 2ª | Isotrópico | Muy sensible | bordes = zero-crossings |
| **LoG** | 2ª | Isotrópico | Controlado | Gauss primero, luego Laplaciano (Marr–Hildreth) |

✅ **En una frase:** borde = cambio brusco; la 1ª derivada lo marca con un **pico** (Sobel/Prewitt) y la 2ª con un **cruce por cero** (Laplaciano). Suavizar antes = menos falsos bordes.

---

## Módulo 4 · De visión tradicional a Deep Learning

> 🍳 **Analogía:** la visión tradicional es una **receta escrita a mano** (un experto decide que Sobel = −1, 0, 1…). Una CNN es un **chef que aprende probando**: empieza con números al azar y los ajusta con backpropagation hasta que el resultado "sabe bien". La operación —deslizar y hacer producto punto— **es la misma**.

```mermaid
flowchart TB
    subgraph T["🧑‍🔬 Visión tradicional (hand-engineered)"]
      direction LR
      T0["Imagen"] --> T1["Sobel · Prewitt · Laplace<br/>pesos fijos elegidos por humanos"]
      T1 --> T2["Features<br/>bordes, HOG, SIFT"]
      T2 --> T3["Clasificador<br/>SVM / k-NN"]
      T3 --> T4["'gato'"]
    end
    subgraph C["🤖 CNN (filtros aprendidos)"]
      direction LR
      C0["Imagen"] --> C1["Conv 1<br/>bordes, colores<br/>≈ Sobel, Gabor"]
      C1 --> C2["Conv 2<br/>esquinas, texturas"]
      C2 --> C3["Conv 3+<br/>partes: ojos, ruedas"]
      C3 --> C4["FC + Softmax<br/>'gato' 92%"]
      C4 -.->|"backprop: el error<br/>ajusta todos los W"| C1
    end
    T1 ==>|"misma operación:<br/>Σ (parche ⊙ W) + b"| C1
```

### Lo único que cambia: quién escribe los números del kernel

```
   A MANO (Sobel X)                 CNN, época 0 (al azar, ej.)       CNN, época 300 (aprendido)
   ┌────┬────┬────┐                 ┌──────┬──────┬──────┐          ┌────┬────┬────┐
   │ −1 │  0 │ +1 │                 │  0.2 │  0.3 │  0.1 │          │ −1 │  0 │ +1 │
   ├────┼────┼────┤    ¿puede una   ├──────┼──────┼──────┤  descenso├────┼────┼────┤
   │ −2 │  0 │ +2 │    red llegar   │ −0.7 │ −1.2 │  0.0 │  ──────► │ −2 │  0 │ +2 │
   ├────┼────┼────┤    aquí sola?   ├──────┼──────┼──────┤  gradiente├────┼────┼────┤
   │ −1 │  0 │ +1 │                 │ −0.1 │  0.1 │  0.2 │          │ −1 │  0 │ +1 │
   └────┴────┴────┘                 └──────┴──────┴──────┘          └────┴────┴────┘
                                       W ← W − η · ∂L/∂W              ¡Sí! (pruébalo en el
                                                                      .py o en el .html)
```

```mermaid
flowchart LR
    R["W aleatorio"] --> F["Forward:<br/>y = Σ parche ⊙ W"]
    F --> L["Pérdida<br/>L = (y − y*)²"]
    L --> B["Backward:<br/>∂L/∂W"]
    B --> U["W ← W − η·∂L/∂W"]
    U --> F
    U --> Done["W ≈ Sobel ✓"]
```

### La jerarquía de features (lo que aprende cada capa)

```
   píxeles ──► BORDES ──────► ESQUINAS / TEXTURAS ──► PARTES ──────► OBJETOS
               │ ─ / \ │      ┌─  ╳  ▒▒              👁  ⚙          🐱  🚗
               ≈ Sobel,       combinaciones          combinaciones   combinaciones
                 Gabor        de bordes              de texturas     de partes
               (capa 1)       (capa 2)               (capa 3-4)      (capa final)
```

| | Visión tradicional | CNN |
|---|---|---|
| ¿Quién diseña el kernel? | Un humano (Sobel, Prewitt, Laplace) | El descenso de gradiente |
| ¿Cuántos kernels? | Unos pocos | Miles, en muchas capas |
| ¿Operación? | Convolución | **La misma** convolución (+ bias + ReLU) |
| Padding / stride / dilation | Se eligen a mano | Se eligen a mano (hiperparámetros) |
| Capa 1 aprendida | — | Se parece a Sobel/Gabor 🤯 |

✅ **En una frase:** Sobel, Prewitt y el Laplaciano son kernels 3×3 con números fijos; una CNN usa la misma convolución pero **aprende** miles de kernels apilados en capas, y la primera capa termina pareciéndose justamente a esos detectores de bordes.

---

## Resumen para el examen

```
 ┌───────────────────────────────────────────────────────────────────────────────┐
 │  CONVOLUCIÓN   salida = Σ (parche ⊙ kernel)      (CNN = correlación cruzada)  │
 │  TAMAÑO        O = ⌊(N + 2P − D(K−1) − 1)/S⌋ + 1                              │
 │  PADDING       +ceros alrededor → misma talla ("same"), bordes rescatados     │
 │  STRIDE        pasos más largos → salida más pequeña (downsampling)           │
 │  DILATION      huecos en el kernel → más campo receptivo, mismos pesos        │
 │  1ª DERIVADA   [−1 0 1] → pico en el borde       (Sobel, Prewitt)             │
 │  2ª DERIVADA   [1 −2 1] → zero-crossing          (Laplaciano, LoG)            │
 │  CNN           mismos kernels, pero APRENDIDOS por backprop                   │
 └───────────────────────────────────────────────────────────────────────────────┘
```
