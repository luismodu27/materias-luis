#!/usr/bin/env python3
"""
Lecture 2 · Filtros y Convolución — demo visual en la terminal.

Solo necesita NumPy:   pip install numpy
Uso:
    python convolucion_visual.py            # los 4 módulos seguidos
    python convolucion_visual.py 1          # solo el módulo 1 (también 2, 3, 4)
    python convolucion_visual.py 1 --pausa  # espera Enter entre pasos
    python convolucion_visual.py --sin-color

Módulos:
    1. Convolución paso a paso (5x5 * 3x3)
    2. Padding, Stride y Dilation
    3. Bordes y derivadas (diferencias finitas, Sobel, Prewitt, Laplaciano)
    4. De filtros hechos a mano a filtros aprendidos (mini "CNN" que descubre Sobel)
"""
import sys

import numpy as np

# ───────────────────────────── utilidades de dibujo ─────────────────────────────
COLOR = "--sin-color" not in sys.argv
PAUSA = "--pausa" in sys.argv


def c(txt, code):
    return f"\033[{code}m{txt}\033[0m" if COLOR else str(txt)


AMARILLO, CIAN, VERDE, ROJO, GRIS, NEGRITA, MAGENTA = "93", "96", "92", "91", "90", "1", "95"


def titulo(t):
    linea = "═" * (len(t) + 4)
    print("\n" + c(f"╔{linea}╗\n║  {t}  ║\n╚{linea}╝", CIAN))


def sub(t):
    print("\n" + c(f"▶ {t}", NEGRITA))


def pausa():
    if PAUSA:
        input(c("   [Enter para continuar]", GRIS))


def grid(M, resaltar=None, ancho=4, color_res=AMARILLO, color_cero=None, marco=None):
    """Devuelve las líneas de una matriz dibujada con cajas.
    resaltar: set de (fila, col) a pintar.  color_cero: pinta los 0 de padding.
    marco: (r0, c0, r1, c1) región 'original' cuando hay padding."""
    M = np.asarray(M)
    filas, cols = M.shape
    resaltar = resaltar or set()
    sep = "┼".join("─" * ancho for _ in range(cols))
    out = ["┌" + "┬".join("─" * ancho for _ in range(cols)) + "┐"]
    for i in range(filas):
        celdas = []
        for j in range(cols):
            v = M[i, j]
            if isinstance(v, (float, np.floating)) and np.isnan(v):
                s = f"{'·':>{ancho - 1}} "  # celda aún sin calcular
            elif isinstance(v, (float, np.floating)) and not float(v).is_integer():
                s = f"{v:>{ancho - 1}.1f} "
            else:
                s = f"{int(v):>{ancho - 1}} "
            if (i, j) in resaltar:
                s = c(s, color_res + ";1")
            elif marco and color_cero and not (marco[0] <= i < marco[2] and marco[1] <= j < marco[3]):
                s = c(s, color_cero)
            celdas.append(s)
        out.append("│" + "│".join(celdas) + "│")
        if i < filas - 1:
            out.append("├" + sep + "┤")
    out.append("└" + "┴".join("─" * ancho for _ in range(cols)) + "┘")
    return out


def lado_a_lado(*bloques, sep="   "):
    """Imprime varias listas de líneas una al lado de la otra (con etiqueta opcional)."""
    import re
    vis = lambda s: len(re.sub(r"\033\[[0-9;]*m", "", s))
    alto = max(len(b) for b in bloques)
    anchos = [max(vis(l) for l in b) for b in bloques]
    for k in range(alto):
        partes = []
        for b, w in zip(bloques, anchos):
            l = b[k] if k < len(b) else ""
            partes.append(l + " " * (w - vis(l)))
        print(sep.join(partes))


def etiquetar(nombre, lineas):
    return [c(nombre, NEGRITA)] + lineas


# ───────────────────────────── núcleo matemático ─────────────────────────────
def conv2d(I, K, stride=1, padding=0, dilation=1):
    """Correlación cruzada 2D (lo que CNNs y OpenCV llaman 'convolución').
    Devuelve la salida y la lista de posiciones (fila, col) de la esquina sup-izq de cada ventana."""
    I = np.pad(np.asarray(I, float), padding)
    K = np.asarray(K, float)
    k = K.shape[0]
    k_ef = dilation * (k - 1) + 1  # tamaño efectivo del kernel dilatado
    n_out = (I.shape[0] - k_ef) // stride + 1
    O = np.zeros((n_out, n_out))
    pos = []
    for i in range(n_out):
        for j in range(n_out):
            r, q = i * stride, j * stride
            parche = I[r:r + k_ef:dilation, q:q + k_ef:dilation]
            O[i, j] = (parche * K).sum()
            pos.append((r, q))
    return O, pos


def tam_salida(n, k, p=0, s=1, d=1):
    return (n + 2 * p - d * (k - 1) - 1) // s + 1


# Ejemplo clásico (Dumoulin & Visin, "A guide to convolution arithmetic")
IMG = np.array([[3, 3, 2, 1, 0],
                [0, 0, 1, 3, 1],
                [3, 1, 2, 2, 3],
                [2, 0, 0, 2, 2],
                [2, 0, 0, 0, 1]])
KER = np.array([[0, 1, 2],
                [2, 2, 0],
                [0, 1, 2]])


# ───────────────────────────── MÓDULO 1 ─────────────────────────────
def modulo1():
    titulo("MÓDULO 1 · Convolución paso a paso")
    print("Analogía: el kernel es una " + c("linterna con una plantilla de pesos", AMARILLO) +
          ". La pasas sobre la imagen;\nen cada parada multiplicas lo que ilumina por los pesos y lo sumas → 1 número.")
    lado_a_lado(etiquetar("Imagen I (5×5)", grid(IMG)), etiquetar("Kernel K (3×3)", grid(KER)))
    print(f"\nTamaño de salida = (5 − 3)/1 + 1 = {c('3', VERDE)}  →  salida 3×3")
    pausa()

    O, pos = conv2d(IMG, KER)
    salida = np.full((3, 3), np.nan)
    for paso, (r, q) in enumerate(pos):
        i, j = divmod(paso, 3)
        salida[i, j] = O[i, j]
        ventana = {(r + a, q + b) for a in range(3) for b in range(3)}
        sub(f"Paso {paso + 1}/9 — ventana en filas {r}–{r + 2}, columnas {q}–{q + 2}")
        parche = IMG[r:r + 3, q:q + 3]
        prod = parche * KER
        lado_a_lado(
            etiquetar("Imagen", grid(IMG, ventana)),
            ["", "", "", "", c("  ⊙ K  →", MAGENTA)],
            etiquetar("Parche ⊙ K", grid(prod, {(a, b) for a in range(3) for b in range(3)}, color_res=MAGENTA)),
            ["", "", "", "", c("  Σ  →", VERDE)],
            etiquetar("Salida", grid(salida, {(i, j)}, color_res=VERDE)),
        )
        terminos = " + ".join(f"{parche[a, b]}·{KER[a, b]}" for a in range(3) for b in range(3))
        print(f"  {terminos}\n  = {' + '.join(str(v) for v in prod.ravel())} = {c(int(O[i, j]), VERDE + ';1')}")
        pausa()

    sub("Resultado final")
    lado_a_lado(etiquetar("Salida (3×3)", grid(O.astype(int))))
    print(c("\n  Nota: en CNNs/OpenCV se usa la 'correlación cruzada' (sin voltear el kernel).\n"
            "  La convolución matemática estricta voltea K 180°. Con kernels simétricos da igual.", GRIS))


# ───────────────────────────── MÓDULO 2 ─────────────────────────────
def mapa_recorrido(n, k, p, s, d):
    """Matriz (n+2p)² con el nº de veces que cada píxel es 'la esquina' de una ventana,
    y otra con cuántas ventanas tocan cada píxel."""
    N = n + 2 * p
    k_ef = d * (k - 1) + 1
    n_out = (N - k_ef) // s + 1
    esquinas = np.full((N, N), np.nan)  # nan = el kernel nunca aterriza aquí
    cobertura = np.zeros((N, N), int)
    orden = 1
    for i in range(n_out):
        for j in range(n_out):
            esquinas[i * s, j * s] = orden
            orden += 1
            for a in range(k):
                for b in range(k):
                    cobertura[i * s + a * d, j * s + b * d] += 1
    return esquinas, cobertura, n_out


def modulo2():
    titulo("MÓDULO 2 · Parámetros espaciales")
    print("Fórmula maestra:   " + c("O = ⌊ (N + 2P − D·(K−1) − 1) / S ⌋ + 1", AMARILLO))

    # Padding
    sub("PADDING — el 'paspartú' de ceros alrededor de la foto")
    Ipad = np.pad(IMG, 1)
    lado_a_lado(etiquetar("Sin padding (5×5)", grid(IMG)),
                etiquetar("Zero-padding P=1 (7×7)", grid(Ipad, color_cero=GRIS, marco=(1, 1, 6, 6))))
    _, cob0, n0 = mapa_recorrido(5, 3, 0, 1, 1)
    _, cob1, n1 = mapa_recorrido(5, 3, 1, 1, 1)
    print("\n¿Cuántas ventanas 'ven' cada píxel original? (bordes = poca atención)")
    lado_a_lado(etiquetar(f"P=0 → salida {n0}×{n0}", grid(cob0, {(0, 0), (0, 4), (4, 0), (4, 4)}, color_res=ROJO)),
                etiquetar(f"P=1 → salida {n1}×{n1}", grid(cob1[1:6, 1:6], {(0, 0), (0, 4), (4, 0), (4, 4)},
                                                          color_res=VERDE)))
    print("  Sin padding la esquina se usa " + c("1 vez", ROJO) + " y el centro 9 → los bordes se 'pierden'.\n"
          "  Con P=1 la esquina sube a " + c("4 veces", VERDE) + " y la salida conserva el tamaño 5×5 ('same').")
    print(f"  Salida P=0: (5+0−2−1)/1+1 = {n0}     Salida P=1: (5+2−2−1)/1+1 = {n1}")
    lado_a_lado(etiquetar("I*K con P=0", grid(conv2d(IMG, KER, padding=0)[0].astype(int))),
                etiquetar("I*K con P=1", grid(conv2d(IMG, KER, padding=1)[0].astype(int))))
    pausa()

    # Stride
    sub("STRIDE — el tamaño del paso al caminar")
    e1, _, a = mapa_recorrido(7, 3, 0, 1, 1)
    e2, _, b = mapa_recorrido(7, 3, 0, 2, 1)
    ver = lambda E: grid(E, {(i, j) for i, j in zip(*np.nonzero(~np.isnan(E)))})
    lado_a_lado(etiquetar(f"S=1 en 7×7 → {a}×{a} = {a*a} paradas", ver(e1)),
                etiquetar(f"S=2 en 7×7 → {b}×{b} = {b*b} paradas", ver(e2)))
    print("  Los números marcan dónde 'aterriza' la esquina superior-izquierda del kernel (orden de recorrido).\n"
          "  S=2 salta de 2 en 2 → la salida mide ~la mitad (downsampling barato).")
    pausa()

    # Dilation
    sub("DILATION — abrir los dedos de la mano: mismos 9 pesos, más alcance")
    for d in (1, 2, 3):
        k_ef = d * 2 + 1
        M = np.zeros((k_ef, k_ef), int)
        M[::d, ::d] = 1
        lineas = []
        for fila in M:
            lineas.append("  " + " ".join(c("■", AMARILLO) if v else c("·", GRIS) for v in fila))
        print(f"\n  D={d}: campo receptivo {k_ef}×{k_ef} con solo 9 pesos (k_ef = D·(K−1)+1 = {k_ef})")
        print("\n".join(lineas))
    _, _, nd = mapa_recorrido(7, 3, 0, 1, 2)
    print(f"\n  En una imagen 7×7, D=2 (sin padding) → salida {nd}×{nd}; con D=1 sería 5×5.")
    pausa()


# ───────────────────────────── MÓDULO 3 ─────────────────────────────
def barras(v, alto=6, etiqueta=""):
    """Gráfico de barras ASCII vertical para señales con signo."""
    v = np.asarray(v, float)
    m = max(np.abs(v).max(), 1e-9)
    pos_h = np.round(np.clip(v, 0, None) / m * alto).astype(int)
    neg_h = np.round(np.clip(-v, 0, None) / m * alto).astype(int)
    hay_neg = neg_h.max() > 0
    print(c(f"  {etiqueta}", NEGRITA))
    for nivel in range(alto, 0, -1):
        print("   " + "".join(c(" ██ ", VERDE) if h >= nivel else "    " for h in pos_h))
    print("   " + "────" * len(v))
    if hay_neg:
        for nivel in range(1, alto + 1):
            print("   " + "".join(c(" ██ ", ROJO) if h >= nivel else "    " for h in neg_h))
    print("   " + "".join(f"{int(x):>4}" for x in v))


SOBEL_X = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
SOBEL_Y = SOBEL_X.T
PREWITT_X = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
PREWITT_Y = PREWITT_X.T
LAPLACE_4 = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])
LAPLACE_8 = np.array([[1, 1, 1], [1, -8, 1], [1, 1, 1]])


def imagen_sintetica(n=16):
    y, x = np.mgrid[:n, :n]
    img = np.zeros((n, n))
    img[3:13, 3:9] = 255                              # rectángulo
    img[((x - 11.5) ** 2 + (y - 8) ** 2) < 12] = 160  # círculo
    return img


def ascii_img(M, simetrico=False):
    rampa = " .:-=+*#%@"
    M = np.asarray(M, float)
    if simetrico:
        M = np.abs(M)
    m = M.max() if M.max() > 0 else 1
    return ["  " + "".join(rampa[int(v / m * (len(rampa) - 1))] * 2 for v in fila) for fila in M]


def modulo3():
    titulo("MÓDULO 3 · Detección de bordes = derivadas")
    print("Analogía: un borde es un " + c("escalón", AMARILLO) + ". La derivada mide la pendiente:\n"
          "plano → 0, escalón → pico. La 2ª derivada cambia de signo justo en el borde (zero-crossing).")
    s = np.array([0, 0, 0, 0, 255, 255, 255, 255])
    d1 = np.diff(s)                       # f(x+1) − f(x)   kernel [-1, 1]
    d2 = np.diff(s, 2)                    # f(x+1) − 2f(x) + f(x−1)   kernel [1, -2, 1]
    barras(s, 5, "Intensidad f(x)  (fila de píxeles: negro → blanco)")
    barras(d1, 5, "1ª derivada  f'(x) ≈ f(x+1) − f(x)   kernel [−1, +1]   → PICO en el borde")
    barras(d2, 5, "2ª derivada  f''(x) ≈ f(x+1) − 2f(x) + f(x−1)   kernel [1, −2, 1]   → +/− = ZERO-CROSSING")
    pausa()

    sub("Con ruido: la derivada pura amplifica el ruido → Sobel/Prewitt suavizan a la vez")
    rng = np.random.default_rng(0)
    ruido = s + rng.integers(-30, 31, size=s.size)
    barras(ruido, 5, "Señal con ruido")
    barras(np.diff(ruido), 5, "Derivada de la señal con ruido (picos falsos pequeños)")
    pausa()

    sub("Galería de filtros clásicos")
    lado_a_lado(etiquetar("Sobel X (bordes verticales)", grid(SOBEL_X)),
                etiquetar("Sobel Y (bordes horizontales)", grid(SOBEL_Y)))
    lado_a_lado(etiquetar("Prewitt X", grid(PREWITT_X)), etiquetar("Prewitt Y", grid(PREWITT_Y)))
    lado_a_lado(etiquetar("Laplaciano (4-vecinos)", grid(LAPLACE_4)),
                etiquetar("Laplaciano (8-vecinos)", grid(LAPLACE_8)))
    print("  Sobel = [1 2 1]ᵀ (suavizado, pesa más el centro) ⊗ [−1 0 1] (derivada)\n"
          "  Prewitt = [1 1 1]ᵀ (promedio plano) ⊗ [−1 0 1]\n"
          "  Laplaciano = ∂²/∂x² + ∂²/∂y² → isotrópico (no tiene dirección), muy sensible al ruido.")
    pausa()

    sub("Aplicados a una imagen sintética (rectángulo + círculo)")
    img = imagen_sintetica()
    gx, _ = conv2d(img, SOBEL_X, padding=1)
    gy, _ = conv2d(img, SOBEL_Y, padding=1)
    mag = np.hypot(gx, gy)
    lap, _ = conv2d(img, LAPLACE_4, padding=1)
    lado_a_lado(etiquetar("Original", ascii_img(img)), etiquetar("|Gx| Sobel X", ascii_img(gx, True)))
    print()
    lado_a_lado(etiquetar("|Gy| Sobel Y", ascii_img(gy, True)), etiquetar("|∇| = √(Gx²+Gy²)", ascii_img(mag)))
    print()
    lado_a_lado(etiquetar("|Laplaciano|", ascii_img(lap, True)))
    pausa()


# ───────────────────────────── MÓDULO 4 ─────────────────────────────
def modulo4():
    titulo("MÓDULO 4 · De visión tradicional a Deep Learning")
    print("""
  VISIÓN TRADICIONAL (hand-engineered)            DEEP LEARNING (CNN)
  ─────────────────────────────────────           ─────────────────────────────────
  Imagen                                          Imagen
    │                                               │
    ▼                                               ▼
  [Sobel] [Prewitt] [Laplace]  ← un humano        [W₁ W₂ … W₆₄]  ← pesos aprendidos
    │      elige los números                        │   por backprop (empiezan al azar)
    ▼                                               ▼
  Features (bordes, HOG, SIFT)                    Capa 1: bordes / colores  ≈ Sobel, Gabor
    │                                               ▼
    ▼                                             Capa 2: esquinas, texturas
  Clasificador (SVM)                                ▼
    │                                             Capa 3+: partes (ojos, ruedas)
    ▼                                               ▼
  "gato"                                          FC/Softmax → "gato"

  La operación es LA MISMA (Σ parche ⊙ K). Lo que cambia es QUIÉN pone los números de K.
""")
    sub("Experimento: una neurona convolucional aprende Sobel X sola (descenso de gradiente)")
    rng = np.random.default_rng(42)
    img = rng.random((20, 20))                  # textura variada = ejemplos ricos para aprender
    objetivo, _ = conv2d(img, SOBEL_X)          # "etiqueta": el mapa de bordes deseado
    W = rng.normal(0, 0.5, (3, 3))              # pesos aleatorios
    lr = 0.3
    parches = np.lib.stride_tricks.sliding_window_view(img, (3, 3)).reshape(-1, 9)
    y = objetivo.ravel()
    for epoca in range(301):
        pred = parches @ W.ravel()
        err = pred - y
        perdida = (err ** 2).mean()
        grad = 2 * parches.T @ err / len(y)     # ∂L/∂W
        if epoca in (0, 10, 50, 150, 300):
            print(f"\n  Época {epoca:>3}   pérdida MSE = {perdida:.4f}")
            print("\n".join("   " + l for l in grid(np.round(W, 1), ancho=6)))
        W -= lr * grad.reshape(3, 3)
    print(c(f"\n  Sobel X real:\n", NEGRITA) + "\n".join("   " + l for l in grid(SOBEL_X, ancho=6)))
    print(c("\n  ¡La red 'descubrió' Sobel a partir de ejemplos! En una CNN real nadie le da el objetivo\n"
            "  de bordes: los aprende porque le sirven para reducir el error de clasificación.", VERDE))


if __name__ == "__main__":
    mods = {"1": modulo1, "2": modulo2, "3": modulo3, "4": modulo4}
    pedidos = [a for a in sys.argv[1:] if a in mods] or list(mods)
    for m in pedidos:
        mods[m]()
    print()
