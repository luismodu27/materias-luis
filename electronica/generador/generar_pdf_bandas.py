#!/usr/bin/env python3
"""Genera «protoboard_bandas_nand.pdf».

Práctica 3 de Electrónica Digital: circuitos combinacionales con
compuertas NAND para una planta de reciclaje con tres bandas
transportadoras. Tiene el diseño de los dos problemas del procedimiento
(1.1 alarma que suena si se atasca la banda 1 junto con otra y 1.2
trituradora que solo recibe material de una banda a la vez, con el
interruptor de encendido cerrado) y su armado en el protoboard, paso a
paso.

El 1.1 usa solo tres NAND de un 7400. El 1.2 usa las ocho NAND de dos
7400 y los seis inversores de un SN74LS04N. Los dos usan la misma base
(minidip con sus 10 kΩ, dos LEDs con 330 Ω y los tres chips
alimentados); de uno a otro solo se cambian los cables de colores.

Reutiliza el dibujo del protoboard y de las piezas de
generar_pdf_protoboard.py, generar_pdf_compuertas.py y
generar_pdf_nand.py.

Uso:
    python3 generar_pdf_bandas.py          # escribe el PDF en ../
    python3 generar_pdf_bandas.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import itertools
import subprocess
import tempfile
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_protoboard import (
    FL, NODE_FILL, NODE_INK, RAIL_Y, ROW_Y, bw, c, hx, ruta_riel, s_linea, s_punto, s_terminal, s_txt, svg,
    svg_badge, svg_etiquetas_rieles, svg_explicacion, svg_protoboard)
from generar_pdf_compuertas import (
    CSS_EXTRA, badge_auto, dibujar, g_nand, led, nand, recto, s_pin, sobre_ci, svg_7400, svg_ci)
from generar_pdf_nand import (
    CSS_NAND, barra_svg, cable, chip_grande, chips, encabezado, esquema_io, no, ov, pin_txt, s_entrada,
    s_salida_led, svg_7404, tabla, tabla_pasos)

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_bandas_nand.pdf"
TOTAL_PAGINAS = 10

NCOL = 43                                   # columnas dibujadas
W = bw(NCOL)
U1, DIP_COL, U2, U3 = 3, 13, 20, 31         # columna del pin 1 de U1 (7400), del minidip, de U2 (74LS04) y de U3 (7400)
LED_COL = {"AL": 39, "T": 42}               # LED de la alarma (1.1) y de la trituradora (1.2)

NODE_INK["U"] = "#3d444d"
# Qué es cada interruptor en cada problema
ENTRADAS = {"alarma": {1: "S1", 2: "S2", 3: "S3"},
            "tritu": {1: "B1", 2: "B2", 3: "B3", 4: "E"}}


def via(a, b, *seq):
    """Ruta de un cable del orificio a al b: seq alterna y, x, y, ... (empieza y termina con una y)."""
    (xa, ya), (xb, yb) = base.hole(a), base.hole(b)
    pts, x, y = [(xa, ya)], xa, ya
    for i, v in enumerate(seq):
        if i % 2:
            x = v
        else:
            y = v
        pts.append((x, y))
    return pts + [(xb, y), (xb, yb)]


# ─────────────────────────────────────────────────────────────────────────────
# Notación (barras en HTML y en los dibujos)
# ─────────────────────────────────────────────────────────────────────────────
NB1, NB2, NB3, NE = ov("B1"), ov("B2"), ov("B3"), ov("E")
NB1_SVG, NB2_SVG, NB3_SVG, NE_SVG = (barra_svg(t) for t in ("B1", "B2", "B3", "E"))


def neg(x):
    """Negación con prima, para texto chico donde dos barras juntas se confunden."""
    return f"({x})′"


# ─────────────────────────────────────────────────────────────────────────────
# Pasos del armado. «grupo»: base (los dos problemas), alarma (1.1) o tritu (1.2)
# ─────────────────────────────────────────────────────────────────────────────
def negro(ref):
    return dict(t="cable", color="negro", ruta=ruta_riel(ref, "B-", 1))


def rojo(ref):
    return dict(t="cable", color="rojo", ruta=ruta_riel(ref, "T+", -1))


BASE = dict(
    num=1, grupo="base", kicker="Paso 1 · base para los dos problemas",
    titulo="Entradas, LEDs y alimentación de los chips",
    chips=["Minidip + 4 × 10 kΩ", "2 × (330 Ω + LED)", "U1 = 7400 · U2 = 74LS04 · U3 = 7400"],
    items=[
        dict(t="fuente", n=1, badge=(-106, 68)),
        dict(t="dip", k=DIP_COL, n=2, badge=(hx(DIP_COL - 1), 101)),
        dict(t="res", valor="10 kΩ", pos=[(c_, RAIL_Y["T+"], ROW_Y["A"]) for c_ in range(DIP_COL, DIP_COL + 4)], n=3,
             badge=(hx(DIP_COL + 4) + 3, 25)),
        dict(negro(f"J{DIP_COL}"), n=4, badge=(hx(DIP_COL + 4) + 2, 176)),
        *[negro(f"J{c_}") for c_ in range(DIP_COL + 1, DIP_COL + 4)],
        dict(t="res", valor="330 Ω", pos=[(c_, ROW_Y["D"], ROW_Y["G"]) for c_ in LED_COL.values()], n=5,
             badge=(hx(40.5), 101)),
        dict(t="led", cols=list(LED_COL.values()), n=6, badge=(hx(40.5), 174)),
        dict(rojo(f"A{U1}"), n=7, badge=(hx(U1) + 5, 25)),
        rojo(f"A{U2}"), rojo(f"A{U3}"),
        dict(negro(f"J{U1 + 6}"), n=8, badge=(hx(U1 + 7) + 1, 176)),
        negro(f"J{U2 + 6}"), negro(f"J{U3 + 6}"),
        dict(t="ci", k=U1, nombre="U1", tipo="7400", n=9, badge=(hx(U1 + 7) + 1, 101)),
        dict(t="ci", k=U2, nombre="U2", tipo="74LS04"),
        dict(t="ci", k=U3, nombre="U3", tipo="7400"),
    ],
    pasos=[
        (1, "Fuente 5 V", f"<b>apagada</b>; terminal + {FL} riel rojo de arriba, terminal − {FL} riel azul de "
                          "abajo (GND)"),
        (2, "Minidip", f"patas en {c('E13')}–{c('E16')} y {c('F13')}–{c('F16')} (cruza el canal), con "
                       "<b>ON hacia arriba</b>"),
        (3, "4 × 10 kΩ", f"de pie: del riel rojo de arriba a {c('A13')}, {c('A14')}, {c('A15')} y {c('A16')}"),
        (4, cable("negro") + " × 4", f"{c('J13')}, {c('J14')}, {c('J15')} y {c('J16')} {FL} riel azul de abajo"),
        (5, "2 × 330 Ω", f"{c('D39')}–{c('G39')} y {c('D42')}–{c('G42')} (cruzan el canal)"),
        (6, "2 LEDs", f"pata larga (ánodo) en {c('J39')} y {c('J42')}; pata corta (lado plano) en el riel azul de "
                      "abajo"),
        (7, cable("rojo") + " × 3", f"{c('A3')}, {c('A20')} y {c('A31')} {FL} riel rojo de arriba (pines 14: +5 V)"),
        (8, cable("negro") + " × 3", f"{c('J9')}, {c('J26')} y {c('J37')} {FL} riel azul de abajo (pines 7: GND)"),
        (9, "U1, U2 y U3", f"<b>después de verificar</b> y con la fuente apagada, muesca a la izquierda: "
                           f"<b>7400</b> con el pin 1 en {c('F3')}, <b>74LS04</b> en {c('F20')} y <b>7400</b> en "
                           f"{c('F31')}"),
    ],
)

PASOS = [
    BASE,
    dict(
        num=2, grupo="alarma", kicker="Problema 1.1 · paso 2 · U1: 3 NAND",
        titulo="Alarma: ALARMA = S1·S2 + S1·S3",
        chips=["U1 (7400): 13, 12 → 11 · 10, 9 → 8 · 4, 5 → 6", "Interruptores 1, 2 y 3", "Salida en el LED 1.1"],
        items=[
            dict(t="cable", color="verde", ruta=via("C13", "C5", 61), n=1, badge=(hx(11), 61)),
            dict(t="cable", color="verde", ruta=via("A5", "A7", 40), n=2, badge=(hx(6), 40)),
            dict(t="cable", color="azul", ruta=via("B14", "B4", 51), n=3, badge=(hx(9), 51)),
            dict(t="cable", color="morado", ruta=via("D15", "D8", 71), n=4, badge=(hx(12), 71)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G6", "D6"), n=5, badge=(hx(6) - 6, 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G7", "D9"), n=6, badge=(hx(8) + 2, 101)),
            dict(t="cable", color="naranja", ruta=via("H8", "C39", 141, hx(38.5), 71), n=7, badge=(hx(24), 141)),
        ],
        pasos=[
            (1, cable("verde", "S1"), f"{c('C13')} {FL} {c('C5')} (pin 12 de U1)"),
            (2, cable("verde", "S1"), f"{c('A5')} {FL} {c('A7')} (pin 10 de U1)"),
            (3, cable("azul", "S2"), f"{c('B14')} {FL} {c('B4')} (pin 13 de U1)"),
            (4, cable("morado", "S3"), f"{c('D15')} {FL} {c('D8')} (pin 9 de U1)"),
            (5, cable("amarillo"), f"{c('D6')} (pin 11 = X) {FL} {c('G6')} (pin 4), sobre el chip"),
            (6, cable("amarillo"), f"{c('D9')} (pin 8 = Y) {FL} {c('G7')} (pin 5), sobre el chip"),
            (7, cable("naranja"), f"{c('H8')} (pin 6 de U1 = ALARMA) {FL} {c('C39')} (LED 1.1)"),
        ],
    ),
    dict(
        num=3, grupo="tritu", kicker="Problema 1.2 · paso 3 · U2: 3 inversores · U1: 1 NAND",
        titulo=f"Negaciones y Q = {ov('B1 + B2')}",
        chips=["Primero quita los cables del 1.1", "U2 (74LS04): 1 → 2 · 3 → 4 · 5 → 6 · U1: 1, 2 → 3",
               "Q en el pin 6 de U2"],
        items=[
            dict(t="cable", color="verde", ruta=via("D13", "G20", 81, hx(13.5), 121), n=1, badge=(hx(17.5), 121)),
            dict(t="cable", color="azul", ruta=via("D14", "G22", 81, hx(20.5), 121), n=2, badge=(hx(17.5), 81)),
            dict(t="cable", color="amarillo", ruta=via("G21", "G7", 131), n=3, badge=(hx(10.5), 131)),
            dict(t="cable", color="amarillo", ruta=via("J7", "J3", 161), n=4, badge=(hx(5), 161)),
            dict(t="cable", color="amarillo", ruta=via("H23", "H4", 141), n=5, badge=(hx(11.5), 141)),
            dict(t="cable", color="amarillo", ruta=via("I5", "I24", 151), n=6, badge=(hx(12.5), 151)),
        ],
        pasos=[
            (0, "Antes", "quita <b>todos</b> los cables de colores del 1.1; deja lo del paso 1"),
            (1, cable("verde", "B1"), f"{c('D13')} {FL} {c('G20')} (pin 1 de U2), pasando sobre el minidip"),
            (2, cable("azul", "B2"), f"{c('D14')} {FL} {c('G22')} (pin 3 de U2), pasando sobre U2"),
            (3, cable("amarillo"), f"{c('G21')} (pin 2 de U2 = {NB1}) {FL} {c('G7')} (pin 5 de U1)"),
            (4, cable("amarillo"), f"{c('J7')} {FL} {c('J3')} (pin 1 de U1)"),
            (5, cable("amarillo"), f"{c('H23')} (pin 4 de U2 = {NB2}) {FL} {c('H4')} (pin 2 de U1)"),
            (6, cable("amarillo"), f"{c('I5')} (pin 3 de U1 = R) {FL} {c('I24')} (pin 5 de U2)"),
        ],
    ),
    dict(
        num=4, grupo="tritu", kicker="Problema 1.2 · paso 4 · U1: 3 NAND",
        titulo=f"Una de B1 y B2: P = B1·{NB2} + {NB1}·B2",
        chips=["U1 (7400): 13, 12 → 11 · 4, 5 → 6 · 10, 9 → 8", "P = B1 ⊕ B2", "P en el pin 8 de U1"],
        items=[
            dict(t="cable", color="verde", ruta=via("C13", "C5", 61), n=1, badge=(hx(11), 61)),
            dict(t="cable", color="azul", ruta=via("C14", "G6", 71, hx(6.5), 121), n=2, badge=(hx(11), 71)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G4", "D4"), n=3, badge=(hx(2), 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G8", "D8"), n=4, badge=(hx(10), 101)),
            dict(t="cable", color="amarillo", ruta=recto("A6", "A7"), n=5, badge=(hx(6.5), 40)),
        ],
        pasos=[
            (1, cable("verde", "B1"), f"{c('C13')} {FL} {c('C5')} (pin 12 de U1)"),
            (2, cable("azul", "B2"), f"{c('C14')} {FL} {c('G6')} (pin 4 de U1), sobre el chip"),
            (3, cable("amarillo"), f"{c('G4')} (pin 2 = {NB2}) {FL} {c('D4')} (pin 13), sobre el chip"),
            (4, cable("amarillo"), f"{c('G8')} (pin 6 = L) {FL} {c('D8')} (pin 9), sobre el chip"),
            (5, cable("amarillo"), f"{c('A6')} (pin 11 = K) {FL} {c('A7')} (pin 10)"),
        ],
    ),
    dict(
        num=5, grupo="tritu", kicker="Problema 1.2 · paso 5 · U2: 1 inversor · U3: 3 NAND",
        titulo=f"Una sola banda: U = {NB3}·P + B3·Q",
        chips=["U2: 11 → 10 · U3 (7400): 13, 12 → 11 · 1, 2 → 3 · 4, 5 → 6", "U = 1 con una sola banda",
               "U en el pin 6 de U3"],
        items=[
            dict(t="cable", color="morado", ruta=via("D15", "C23", 71), n=1, badge=(hx(19), 71)),
            dict(t="cable", color="morado", ruta=via("D23", "G31", 81, hx(23.5), 121), n=2, badge=(hx(28), 121)),
            dict(t="cable", color="amarillo", ruta=via("D24", "D32", 81), n=3, badge=(hx(28), 81)),
            dict(t="cable", color="amarillo", ruta=via("B9", "B33", 51), n=4, badge=(hx(28), 51)),
            dict(t="cable", color="amarillo", ruta=via("H25", "H32", 141), n=5, badge=(hx(28), 141)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G34", "D34"), n=6, badge=(hx(34) - 6, 101)),
            dict(t="cable", color="amarillo", ruta=via("I33", "I35", 151), n=7, badge=(hx(34), 151)),
        ],
        pasos=[
            (1, cable("morado", "B3"), f"{c('D15')} {FL} {c('C23')} (pin 11 de U2)"),
            (2, cable("morado", "B3"), f"{c('D23')} {FL} {c('G31')} (pin 1 de U3), pasando sobre U2"),
            (3, cable("amarillo"), f"{c('D24')} (pin 10 de U2 = {NB3}) {FL} {c('D32')} (pin 13 de U3)"),
            (4, cable("amarillo"), f"{c('B9')} (pin 8 de U1 = P) {FL} {c('B33')} (pin 12 de U3)"),
            (5, cable("amarillo"), f"{c('H25')} (pin 6 de U2 = Q) {FL} {c('H32')} (pin 2 de U3)"),
            (6, cable("amarillo"), f"{c('D34')} (pin 11 = M) {FL} {c('G34')} (pin 4), sobre el chip"),
            (7, cable("amarillo"), f"{c('I33')} (pin 3 = N) {FL} {c('I35')} (pin 5)"),
        ],
    ),
    dict(
        num=6, grupo="tritu", kicker="Problema 1.2 · paso 6 · U2: 2 inversores · U3: 1 NAND",
        titulo=f"Encendido: T = {NE}·U",
        chips=["U2: 13 → 12 · 9 → 8 · U3: 10, 9 → 8", "Salida en el LED 1.2", "Solo con E en ON (cerrado)"],
        items=[
            dict(t="cable", color="cafe", ruta=via("C16", "C21", 61), n=1, badge=(hx(18.5), 61)),
            dict(t="cable", color="amarillo", ruta=via("C22", "C35", 61), n=2, badge=(hx(28), 61)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G36", "D36"), n=3, badge=(hx(36) - 6, 101)),
            dict(t="cable", color="amarillo", ruta=via("D37", "D25", 71), n=4, badge=(hx(28), 71)),
            dict(t="cable", color="naranja", ruta=via("A26", "A42", 40), n=5, badge=(hx(33.5), 40)),
        ],
        pasos=[
            (1, cable("cafe", "E"), f"{c('C16')} {FL} {c('C21')} (pin 13 de U2)"),
            (2, cable("amarillo"), f"{c('C22')} (pin 12 de U2 = {NE}) {FL} {c('C35')} (pin 10 de U3)"),
            (3, cable("amarillo"), f"{c('G36')} (pin 6 de U3 = U) {FL} {c('D36')} (pin 9), sobre el chip"),
            (4, cable("amarillo"), f"{c('D37')} (pin 8 de U3 = V) {FL} {c('D25')} (pin 9 de U2)"),
            (5, cable("naranja"), f"{c('A26')} (pin 8 de U2 = T) {FL} {c('A42')} (LED 1.2)"),
        ],
    ),
]

USADAS = [*range(U1, U1 + 7), *range(DIP_COL, DIP_COL + 4), *range(U2, U2 + 7), *range(U3, U3 + 7),
          *LED_COL.values()]


def franjas(grupo):
    n_int = 3 if grupo == "alarma" else 4
    return [(DIP_COL + i - 1, "arriba", f"I{i}") for i in range(1, n_int + 1)]


# ─────────────────────────────────────────────────────────────────────────────
# Dibujo del armado
# ─────────────────────────────────────────────────────────────────────────────
BH_TXT = 211
NOMBRE_LED = {"AL": ("LED 1.1", "alarma"), "T": ("LED 1.2", "trituradora")}


def svg_leyenda(grupo):
    """Etiquetas fijas: qué es cada LED y qué es cada interruptor."""
    o = []
    activos = {"base": ("AL", "T"), "alarma": ("AL",), "tritu": ("T",)}[grupo]
    for k, col in LED_COL.items():
        t1, t2 = NOMBRE_LED[k]
        cls = "" if k in activos else " nu"
        o.append(f'<text x="{hx(col)}" y="{BH_TXT}" class="ledt{cls}">{t1}</text>'
                 f'<text x="{hx(col)}" y="{BH_TXT + 6}" class="ledt2{cls}">{t2}</text>')
    x = W + 6
    o.append(f'<text x="{x}" y="46" class="legt">{"INTERRUPTORES" if grupo == "base" else "ENTRADAS"}</text>')
    for i in range(1, 5):
        y = 51 + (i - 1) * 8
        nodo = f"I{i}"
        if grupo == "base":
            nombre = f"{i}"
            nota = {1: "S1 · B1", 2: "S2 · B2", 3: "S3 · B3", 4: "E"}[i]
        elif i in ENTRADAS[grupo]:
            nombre = ENTRADAS[grupo][i]
            nota = f"col. {DIP_COL + i - 1}"
        else:
            nombre, nota = f"{i}", "no se usa"
        o.append(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1.5" fill="{NODE_FILL[nodo]}" '
                 f'stroke="{NODE_INK[nodo]}" stroke-width=".4"/>'
                 f'<text x="{x + 9}" y="{y + 2.6}" class="legi" fill="{NODE_INK[nodo]}">{nombre}</text>'
                 f'<text x="{x + 9 + 3.3 * len(nombre) + 2}" y="{y + 2.6}" class="leg2">{nota}</text>')
    o.append(f'<text x="{x}" y="88" class="leg2">ON = 0 · OFF = 1</text>')
    if grupo == "base":
        o.append(f'<text x="{x}" y="95" class="leg2">(1.1 · 1.2)</text>')
    o += [f'<text x="{x}" y="128" class="legt">LED</text>',
          f'<text x="{x}" y="135" class="leg2">encendido = 1</text>',
          f'<text x="{x}" y="141" class="leg2">apagado = 0</text>']
    return "".join(o)


def dibujar_pieza(it):
    if it["t"] == "ci":
        return svg_ci(it["k"], it["nombre"], it["tipo"])
    return dibujar(it)


def svg_armado(num, badges=True):
    """Protoboard con la base y los pasos de su mismo problema hasta «num»; lo anterior va en gris."""
    grupo = next(p for p in PASOS if p["num"] == num)["grupo"]
    pasos = [p for p in PASOS if p["num"] <= num and p["grupo"] in ("base", grupo)]
    o = [svg_protoboard(NCOL, usadas=USADAS, franjas=franjas(grupo)),
         svg_etiquetas_rieles(W, {"T+": "+5V", "B-": "GND"}), svg_leyenda(grupo)]
    capas = {"ci": [], "res": [], "cable": []}
    insignias = []
    for paso in pasos:
        actual = paso["num"] == num
        for it in paso["items"]:
            capa = "ci" if it["t"] in ("ci", "dip", "fuente") else "res" if it["t"] in ("res", "led") else "cable"
            capas[capa].append((actual, dibujar_pieza(it)))
            if actual and badges and "n" in it:
                x, y = it.get("badge") or badge_auto(it["ruta"])
                insignias.append(svg_badge(x, y, it["n"]))
    for capa in ("ci", "res", "cable"):
        previo = "".join(s for actual, s in capas[capa] if not actual or not badges)
        nuevo = "".join(s for actual, s in capas[capa] if actual and badges)
        if previo:
            o.append(f'<g class="{"previo" if badges else ""}">{previo}</g>')
        o.append(nuevo)
    o += insignias
    return svg(f"-112 -14 {W + 112 + 62} 236", o, "diag")


# ─────────────────────────────────────────────────────────────────────────────
# Diagramas lógicos con número de pin
# ─────────────────────────────────────────────────────────────────────────────
def pin_e(x, y, t):
    """Número de pin de una entrada: arriba a la izquierda de la línea."""
    return s_pin(x - 1.5, y - 2.5, t, "end")


def pin_e2(x, y, t):
    """Número de pin de la entrada de abajo: debajo a la izquierda de la línea."""
    return s_pin(x - 1.5, y + 7.5, t, "end")


def pin_s(sal, t, abajo=False):
    return s_pin(sal[0] + 3, sal[1] + (9 if abajo else -4), t, "start")


def nombre(x, y, t, anchor="start"):
    return s_txt(x, y, t, "sl", anchor)


def terminal_salida(sal, nombre_, nota, largo=12):
    """Línea de la salida, un terminal y su nombre (para medirla)."""
    xt = sal[0] + largo + 3.2
    return (s_linea(sal, (sal[0] + largo, sal[1])) + s_terminal(xt, sal[1])
            + s_txt(xt + 7, sal[1] + 3, nombre_, "sl", "start") + s_txt(xt, sal[1] + 16, nota, "sv"))


def parte_alarma(o, x0=12):
    """X = (S1·S2)′, Y = (S1·S3)′ y ALARMA = (X·Y)′ en U1. Devuelve la salida."""
    o += [s_entrada(x0, 16, "S2", "I2"), s_entrada(x0, 58, "S1", "I1"), s_entrada(x0, 100, "S3", "I3")]
    gx, (x1, x2), sx = g_nand(x0 + 58, 30, "U1")
    gy, (y1, y2), sy = g_nand(x0 + 58, 86, "U1")
    ga, (a1, a2), sa = g_nand(x0 + 118, 58, "U1")
    xs = x0 + 3.2
    o += [gx, gy, ga,
          s_linea((xs, 16), (x0 + 44, 16), (x0 + 44, x1[1]), x1),                 # S2 → pin 13
          s_linea((xs, 58), (x0 + 30, 58)), s_punto(x0 + 30, 58),
          s_linea((x0 + 30, 58), (x0 + 30, x2[1]), x2),                           # S1 → pin 12
          s_linea((x0 + 30, 58), (x0 + 30, y1[1]), y1),                           # S1 → pin 10
          s_linea((xs, 100), (x0 + 44, 100), (x0 + 44, y2[1]), y2),               # S3 → pin 9
          s_linea(sx, (x0 + 104, sx[1]), (x0 + 104, a1[1]), a1),
          s_linea(sy, (x0 + 104, sy[1]), (x0 + 104, a2[1]), a2),
          pin_e(x1[0], x1[1], "13"), pin_e2(x2[0], x2[1], "12"), pin_s(sx, "11"),
          pin_e(y1[0], y1[1], "10"), pin_e2(y2[0], y2[1], "9"), pin_s(sy, "8", abajo=True),
          pin_e(a1[0], a1[1], "4"), pin_e2(a2[0], a2[1], "5"), pin_s(sa, "6"),
          nombre(sx[0] + 4, sx[1] + 10, "X"), nombre(sy[0] + 4, sy[1] - 4, "Y")]
    return sa


def esquema_alarma():
    o = []
    sa = parte_alarma(o)
    o += [s_salida_led(sa[0], sa[1], "LED 1.1", 58)]
    return svg("-14 0 262 116", o, "esq")


def esquema_alarma_diseno():
    o = []
    sa = parte_alarma(o)
    o += [terminal_salida(sa, "ALARMA", "pin 6 de U1", 14)]
    return svg("-14 0 262 116", o, "esq")


def esquema_negaciones():
    """B̄1 y B̄2 (U2) y R, Q (U1, U2)."""
    nb1, s1 = no(42, 30, "U2", ("1", "2"), 15.2)
    nb2, s2 = no(42, 86, "U2", ("3", "4"), 15.2)
    gr, (r1, r2), sr = g_nand(104, 58, "U1")
    nq, sq = no(150, 58, "U2", ("5", "6"), sr[0])
    o = [s_entrada(12, 30, "B1", "I1"), s_entrada(12, 86, "B2", "I2"), nb1, nb2, gr, nq,
         s_linea(s1, (90, s1[1]), (90, r1[1]), r1), s_linea(s2, (90, s2[1]), (90, r2[1]), r2),
         pin_e(r1[0], r1[1], "1"), pin_e2(r2[0], r2[1], "2"), pin_s(sr, "3", abajo=True),
         s_txt(s1[0] + 5, s1[1] + 10, NB1_SVG, "sv", "start"), s_txt(s2[0] + 5, s2[1] + 10, NB2_SVG, "sv", "start"),
         nombre(sr[0] + 1, sr[1] - 4, "R"), terminal_salida(sq, "Q", "pin 6 de U2")]
    return svg("-14 0 262 116", o, "esq")


def esquema_xor():
    """K = (B1·B̄2)′, L = (B̄1·B2)′ y P = (K·L)′ en U1."""
    o = [s_entrada(30, 14, "B1", "I1"), s_entrada(30, 44, NB2_SVG, "U"), s_entrada(30, 74, "B2", "I2"),
         s_entrada(30, 104, NB1_SVG, "U"),
         s_txt(36, 53, "pin 4 de U2", "sv", "start"), s_txt(36, 113, "pin 2 de U2", "sv", "start")]
    gk, (k1, k2), sk = g_nand(84, 30, "U1")
    gl, (l1, l2), sl = g_nand(84, 88, "U1")
    gp, (p1, p2), sp = g_nand(146, 59, "U1")
    o += [gk, gl, gp,
          s_linea((33.2, 14), (70, 14), (70, k1[1]), k1), s_linea((33.2, 44), (70, 44), (70, k2[1]), k2),
          s_linea((33.2, 74), (70, 74), (70, l1[1]), l1), s_linea((33.2, 104), (70, 104), (70, l2[1]), l2),
          s_linea(sk, (130, sk[1]), (130, p1[1]), p1), s_linea(sl, (130, sl[1]), (130, p2[1]), p2),
          pin_e(k1[0], k1[1], "12"), pin_e2(k2[0], k2[1], "13"), pin_s(sk, "11"),
          pin_e(l1[0], l1[1], "4"), pin_e2(l2[0], l2[1], "5"), pin_s(sl, "6", abajo=True),
          pin_e(p1[0], p1[1], "10"), pin_e2(p2[0], p2[1], "9"), pin_s(sp, "8"),
          nombre(sk[0] + 4, sk[1] + 10, "K"), nombre(sl[0] + 4, sl[1] - 4, "L"),
          terminal_salida(sp, "P", "pin 8 de U1")]
    return svg("-10 0 262 120", o, "esq")


def esquema_una():
    """B̄3 (U2), M = (B̄3·P)′, N = (B3·Q)′ y U = (M·N)′ en U3."""
    o = [s_entrada(22, 14, "P", "U"), s_txt(22, 27, "pin 8 de U1", "sv", "middle"),
         s_entrada(22, 58, "B3", "I3"), s_entrada(22, 102, "Q", "U"), s_txt(22, 115, "pin 6 de U2", "sv", "middle")]
    nb3, s3 = no(44, 44, "U2", ("11", "10"), 34)
    gm, (m1, m2), sm = g_nand(102, 30, "U3")
    gn, (n1, n2), sn = g_nand(102, 88, "U3")
    gu, (u1, u2), su = g_nand(160, 59, "U3")
    o += [nb3, gm, gn, gu,
          s_linea((25.2, 58), (34, 58)), s_punto(34, 58), s_linea((34, 58), (34, 44)),
          s_linea((34, 58), (34, n1[1]), n1),                                       # B3 → pin 1
          s_linea(s3, (88, s3[1]), (88, m2[1]), m2),                                # B̄3 → pin 13
          s_linea((25.2, 14), (88, 14), (88, m1[1]), m1),                            # P → pin 12
          s_linea((25.2, 102), (92, 102), (92, n2[1]), n2),                          # Q → pin 2
          s_linea(sm, (146, sm[1]), (146, u1[1]), u1), s_linea(sn, (146, sn[1]), (146, u2[1]), u2),
          pin_e(m1[0], m1[1], "12"), pin_e2(m2[0], m2[1], "13"), pin_s(sm, "11"),
          pin_e(n1[0], n1[1], "1"), pin_e2(n2[0], n2[1], "2"), pin_s(sn, "3", abajo=True),
          pin_e(u1[0], u1[1], "4"), pin_e2(u2[0], u2[1], "5"), pin_s(su, "6"),
          s_txt(s3[0] + 5, s3[1] + 10, NB3_SVG, "sv", "start"),
          nombre(sm[0] + 4, sm[1] + 10, "M"), nombre(sn[0] + 4, sn[1] - 4, "N"),
          terminal_salida(su, "U", "pin 6 de U3")]
    return svg("0 0 262 120", o, "esq")


def esquema_encendido():
    """Ē (U2), V = (Ē·U)′ (U3) y T = V̄ (U2)."""
    ne, se = no(42, 78, "U2", ("13", "12"), 15.2)
    gv, (v1, v2), sv_ = g_nand(104, 50, "U3")
    nt, st = no(146, 50, "U2", ("9", "8"), sv_[0])
    o = [s_entrada(12, 26, "U", "U"), s_txt(12, 40, "pin 6 de U3", "sv", "start"), s_entrada(12, 78, "E", "I4"),
         ne, gv, nt,
         s_linea((15.2, 26), (92, 26), (92, v2[1] - 10), v1), s_linea(se, (92, se[1]), (92, v2[1]), v2),
         pin_e(v1[0], v1[1], "9"), pin_e2(v2[0], v2[1], "10"), pin_s(sv_, "8", abajo=True),
         s_txt(se[0] + 5, se[1] + 10, NE_SVG, "sv", "start"), nombre(sv_[0] + 1, sv_[1] - 4, "V"),
         s_salida_led(st[0], st[1], "LED 1.2", 52)]
    return svg("-8 0 262 100", o, "esq")


# ─────────────────────────────────────────────────────────────────────────────
# Lógica (las tablas y las ecuaciones salen de aquí)
# ─────────────────────────────────────────────────────────────────────────────
AB = list(itertools.product((0, 1), repeat=2))
C3 = list(itertools.product((0, 1), repeat=3))
C4 = list(itertools.product((0, 1), repeat=4))


def alarma(s1, s2, s3):
    return s1 & (s2 | s3)


def una(b1, b2, b3):
    return int(b1 + b2 + b3 == 1)


def tritu(e, b1, b2, b3):
    return (1 - e) & una(b1, b2, b3)


def senales_12(e, b1, b2, b3):
    """Todas las señales del 1.2, como las dan las compuertas."""
    k, l_ = nand(b1, 1 - b2), nand(1 - b1, b2)
    p, r = nand(k, l_), nand(1 - b1, 1 - b2)
    q = 1 - r
    m, n_ = nand(1 - b3, p), nand(b3, q)
    u = nand(m, n_)
    v = nand(1 - e, u)
    return dict(K=k, L=l_, P=p, R=r, Q=q, M=m, N=n_, U=u, V=v, T=1 - v)


def senales_11(s1, s2, s3):
    x, y = nand(s1, s2), nand(s1, s3)
    return dict(X=x, Y=y, AL=nand(x, y))


for _s1, _s2, _s3 in C3:
    assert senales_11(_s1, _s2, _s3)["AL"] == alarma(_s1, _s2, _s3)
for _e, _b1, _b2, _b3 in C4:
    assert senales_12(_e, _b1, _b2, _b3)["T"] == tritu(_e, _b1, _b2, _b3)
    assert senales_12(_e, _b1, _b2, _b3)["U"] == una(_b1, _b2, _b3)


# ─────────────────────────────────────────────────────────────────────────────
# Tablas de verdad de cada paso
# ─────────────────────────────────────────────────────────────────────────────
def tabla_2():
    filas = [(s1, s2, s3, *(senales_11(s1, s2, s3)[k] for k in ("X", "Y", "AL"))) for s1, s2, s3 in C3]
    return tabla(["S1", "S2", "S3", "X" + pin_txt(11), "Y" + pin_txt(8), "AL." + pin_txt(6)], filas, 3, 5)


def tabla_3():
    filas = [(b1, b2, 1 - b1, 1 - b2, nand(1 - b1, 1 - b2), 1 - nand(1 - b1, 1 - b2)) for b1, b2 in AB]
    return tabla(["B1", "B2", NB1 + pin_txt(2, "U2"), NB2 + pin_txt(4, "U2"), "R" + pin_txt(3, "U1"),
                  "Q" + pin_txt(6, "U2")], filas, 2, None)


def tabla_4():
    filas = []
    for b1, b2 in AB:
        s = senales_12(0, b1, b2, 0)
        filas.append((b1, b2, s["K"], s["L"], s["P"]))
    return tabla(["B1", "B2", "K" + pin_txt(11), "L" + pin_txt(6), "P" + pin_txt(8)], filas, 2, None)


def tabla_5():
    filas = []
    for b1, b2, b3 in C3:
        s = senales_12(0, b1, b2, b3)
        filas.append((b1, b2, b3, s["P"], s["Q"], s["M"], s["N"], s["U"]))
    return tabla(["B1", "B2", "B3", "P", "Q", "M" + pin_txt(11, "U3"), "N" + pin_txt(3, "U3"),
                  "U" + pin_txt(6, "U3")], filas, 3, None)


def tabla_6():
    filas = []
    for b1, b2, b3 in C3:
        s = senales_12(0, b1, b2, b3)
        filas.append((0, b1, b2, b3, s["U"], s["V"], s["T"]))
    filas.append((1, "x", "x", "x", "x", 1, 0))
    return tabla(["E", "B1", "B2", "B3", "U", "V" + pin_txt(8, "U3"), "T" + pin_txt(8, "U2")], filas, 4, 6,
                 clase="tv tv9")


CIRCUITOS = {
    2: dict(esquema=esquema_alarma, tabla=tabla_2,
            expresion=f"ALARMA = {ov('X·Y')} = S1·S2 + S1·S3",
            explica=f"X = {ov('S1·S2')} y Y = {ov('S1·S3')}. Por De Morgan, la NAND de X y Y es S1·S2 + S1·S3: suena "
                    "si la banda 1 está atascada y además la 2 o la 3 (o las dos).",
            mide=f"ALARMA: roja en {c('I8')} (pin 6 de U1) · X: {c('B6')} (pin 11) · Y: {c('B9')} (pin 8); negra en "
                 "GND.",
            led="LED 1.1",
            nota="Solo se usan tres NAND de U1; U2 y U3 se quedan puestos, sin cables. Lo ya armado aparece en gris. "
                 "Antes de mover cables, apaga la fuente.",
            prueba="Con el interruptor 1 en ON (banda 1 sin atasco) el LED nunca enciende. Con el 1 en OFF, enciende "
                   "si el 2 o el 3 (o los dos) también están en OFF."),
    3: dict(esquema=esquema_negaciones, tabla=tabla_3,
            expresion=f"R = {ov(NB1 + '·' + NB2)} = B1 + B2 · Q = {ov('R')} = {ov('B1 + B2')}",
            explica=f"El 74LS04 da {NB1} y {NB2}. Por De Morgan, la NAND de {NB1} y {NB2} es B1 + B2 (R), y otro "
                    "inversor la niega: Q = 1 solo cuando ni la banda 1 ni la 2 mandan material.",
            mide=f"Q: roja en {c('I25')} (pin 6 de U2) · R: {c('H5')} (pin 3 de U1) · {NB1}: {c('H21')} · {NB2}: "
                 f"{c('I23')}; negra en GND. Todavía no hay LED: se mide con el multímetro.",
            led="Q",
            nota="Sin los cables del 1.1 queda solo la base (en gris). Los cables 3 a 5 regresan de U2 a U1. Antes de "
                 "mover cables, apaga la fuente.",
            prueba="El pin 6 de U2 (Q) vale 1 solo con los interruptores 1 y 2 en ON; si cualquiera de los dos está en "
                   "OFF, vale 0."),
    4: dict(esquema=esquema_xor, tabla=tabla_4,
            expresion=f"P = {ov('K·L')} = B1·{NB2} + {NB1}·B2 = B1 ⊕ B2",
            explica=f"K = {neg('B1·' + NB2)} y L = {neg(NB1 + '·B2')}. Por De Morgan, la NAND de K y L es la suma "
                    "de los dos productos: P vale 1 cuando una sola de las bandas 1 y 2 manda material.",
            mide=f"P: roja en {c('C9')} (pin 8 de U1) · K: {c('B6')} (pin 11) · L: {c('H8')} (pin 6); negra en GND.",
            led="P",
            nota=f"{NB1} y {NB2} ya llegan a U1 desde el paso 3 (en gris). Antes de mover cables, apaga la fuente.",
            prueba="El pin 8 de U1 (P) vale 1 con un interruptor (1 o 2) en ON y el otro en OFF; con los dos iguales, "
                   "vale 0."),
    5: dict(esquema=esquema_una, tabla=tabla_5,
            expresion=f"U = {ov('M·N')} = {NB3}·P + B3·Q",
            explica="Con B3 = 0, U copia a P (una sola de B1 y B2); con B3 = 1, U copia a Q (ninguna de B1 y B2). U "
                    "vale 1 cuando exactamente una de las tres bandas manda material.",
            mide=f"U: roja en {c('H36')} (pin 6 de U3) · M: {c('B34')} (pin 11) · N: {c('H33')} (pin 3) · {NB3}: "
                 f"{c('B24')} (pin 10 de U2); negra en GND.",
            led="U",
            nota="El cable 4 lleva P de U1 a U3 por arriba de todo el protoboard. Lo ya armado aparece en gris. Antes "
                 "de mover cables, apaga la fuente.",
            prueba="Con un solo interruptor de los tres primeros en OFF, el pin 6 de U3 (U) vale 1; con ninguno, dos o "
                   "tres en OFF, vale 0."),
    6: dict(esquema=esquema_encendido, tabla=tabla_6,
            expresion=f"T = {ov('V')} = {ov(ov(NE + '·U'))} = {NE}·U",
            explica=f"{NE} sale del 74LS04 (pines 13 → 12). V = {neg(NE + '·U')} y otro inversor (pines 9 → 8) le "
                    "quita la barra: la trituradora funciona si E = 0 (interruptor cerrado) y una sola banda manda "
                    "material.",
            mide=f"T: roja en {c('C26')} (pin 8 de U2) · V: {c('B37')} (pin 8 de U3) · {NE}: {c('B22')} (pin 12 de "
                 "U2); negra en GND.",
            led="LED 1.2",
            nota="El cable 4 regresa de U3 a U2: el inversor final está en el 74LS04, y de ahí sale el cable 5 al LED. "
                 "Lo ya armado aparece en gris. Antes de mover cables, apaga la fuente.",
            prueba="Con E en OFF (interruptor 4 abierto) el LED nunca enciende. Con E en ON (cerrado), el LED hace lo "
                   "mismo que U: enciende con una sola banda en OFF."),
}


# ─────────────────────────────────────────────────────────────────────────────
# Mapas de Karnaugh
# ─────────────────────────────────────────────────────────────────────────────
GRAY = [(0, 0), (0, 1), (1, 1), (1, 0)]


def svg_karnaugh(filas, cols, f, nom_filas, nom_cols, grupos=()):
    """filas, cols: listas de tuplas de valores (en código Gray); f(fila, col) -> 0/1.
    grupos: (fila inicial, n filas, columna inicial, n columnas, clase)."""
    x0, y0, cw, ch = 50, 30, 30, 22
    o = [f'<line x1="{x0 - 34}" y1="{y0 - 24}" x2="{x0}" y2="{y0}" class="kml"/>',
         f'<text x="{x0 - 1}" y="{y0 - 17}" class="kmv" text-anchor="end">{nom_cols}</text>',
         f'<text x="{x0 - 46}" y="{y0 - 3}" class="kmv" text-anchor="start">{nom_filas}</text>']
    for j, cv in enumerate(cols):
        o.append(f'<text x="{x0 + cw * j + cw / 2}" y="{y0 - 5}" class="kmh">{"".join(map(str, cv))}</text>')
    for i, fv in enumerate(filas):
        o.append(f'<text x="{x0 - 6}" y="{y0 + ch * i + ch / 2 + 3}" class="kmh" text-anchor="end">'
                 f'{"".join(map(str, fv))}</text>')
        for j, cv in enumerate(cols):
            v = f(fv, cv)
            o.append(f'<rect x="{x0 + cw * j}" y="{y0 + ch * i}" width="{cw}" height="{ch}" class="kmc"/>'
                     f'<text x="{x0 + cw * j + cw / 2}" y="{y0 + ch * i + ch / 2 + 4}" '
                     f'class="kmn{" uno" if v else ""}">{v}</text>')
    for fi, nf, cj, nc, cls in grupos:
        o.append(f'<rect x="{x0 + cw * cj + 3}" y="{y0 + ch * fi + 3}" width="{cw * nc - 6}" height="{ch * nf - 6}" '
                 f'rx="8" class="{cls}"/>')
    return svg(f"0 0 {x0 + cw * len(cols) + 6} {y0 + ch * len(filas) + 4}", o, "kmap")


def karnaugh_11():
    # Filas S1, columnas S2 S3. Grupos: S1·S3 (columnas 01 y 11) y S1·S2 (columnas 11 y 10)
    return svg_karnaugh([(0,), (1,)], GRAY, lambda fv, cv: alarma(fv[0], cv[0], cv[1]), "S1", "S2 S3",
                        [(1, 1, 1, 2, "kg1"), (1, 1, 2, 2, "kg2")])


def karnaugh_12():
    # Filas E B1, columnas B2 B3: los tres unos quedan sueltos, no hay grupos
    return svg_karnaugh(GRAY, GRAY, lambda fv, cv: tritu(fv[0], fv[1], cv[0], cv[1]), "E B1", "B2 B3")


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_BANDAS = """
.dgrid.d11 { grid-template-columns: 250px 268px 1fr; }
.dgrid.d12 { grid-template-columns: 262px 236px 1fr; }
.cto4 { display: grid; grid-template-columns: 1fr 1fr; gap: 2px 12px; }
.cto4 > div { min-width: 0; }
.cto4 svg.esq { width: 100%; height: auto; display: block; }
.cto4 .lbl { font-size: 8.8px; font-weight: 700; color: #0f766e; letter-spacing: .04em; text-transform: uppercase; }
table.gates.g14 td { padding: 1.9px 4px; font-size: 10px; }
table.gates.g14 td.g { font-size: 9.6px; }
table.gates tr.sep td { border-top: 1.5px solid #8c959f; }
.eq.eq2 { font-size: 12.6px; line-height: 2.05; padding: 4px 9px 3px; margin: 4px 0; }
.eq.eq2 small { font-size: 9.4px; }
.kmap.km3 { max-width: 168px; }
.kmap.km4 { max-width: 172px; }
.interp { font-size: 10.4px; line-height: 1.4; margin: 0 0 8px; color: #3d444d; }
"""


def pie(pagina):
    return (f'<footer><span>Práctica 3 · Circuitos combinacionales con NAND · bandas transportadoras · diseño y armado '
            f'en protoboard</span><span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def fila_var(v, nodo, que, val):
    estilo = (f'style="background:{NODE_FILL[nodo]};color:{NODE_INK[nodo]};border-color:{NODE_INK[nodo]}"'
              if nodo else 'style="background:#fde2e1;color:#a51d1d;border-color:#a51d1d"')
    return f'<tr><td class="v"><span class="np2" {estilo}>{v}</span></td><td>{que}<br>{val}</td></tr>'


def pagina_intro():
    material = [("1", "Protoboard", "de 43 columnas o más"),
                ("2", "CI 7400 (U1, U3)", "4 NAND de 2 entradas cada uno (74LS00)"),
                ("1", "CI 74LS04 (U2)", "SN74LS04N: 6 inversores (NOT), para el 1.2"),
                ("1", "Minidip de 4 interruptores", "entradas (el 1.1 usa del 1 al 3)"),
                ("4", "Resistencias de 10 kΩ", "café-negro-naranja: una por interruptor"),
                ("2", "Resistencias de 330 Ω", "naranja-naranja-café: una por LED"),
                ("2", "LEDs", "alarma (1.1) y trituradora (1.2)"),
                ("1", "Fuente de 5 V", "y multímetro (en V⎓)"),
                ("≈ 33", "Cables", "rojo +5 V · negro GND · un color por interruptor · amarillo entre "
                                   "compuertas · naranja a los LEDs")]
    filas_mat = "".join(f'<tr><td class="q">{q}</td><td><b>{a}</b></td><td>{b}</td></tr>' for q, a, b in material)
    resumen = [
        ("1.1", "Alarma de atasco", "S1 (1) · S2 (2) · S3 (3)", "U1: 3 NAND", "LED 1.1 (col. 39)",
         "ALARMA = S1·S2 + S1·S3"),
        ("1.2", "Trituradora con una sola banda", "B1 (1) · B2 (2) · B3 (3) · E (4)",
         "U1 y U3: 8 NAND · U2: 6 inversores", "LED 1.2 (col. 42)",
         f"T = {NE}·({NB3}·(B1 ⊕ B2) + B3·{ov('B1 + B2')})"),
    ]
    filas_res = "".join(f"<tr><td><b>{p}</b></td><td>{q}</td><td>{g}</td><td>{k}</td><td>{l_}</td>"
                        f"<td class='x'>{e}</td></tr>" for p, q, g, k, l_, e in resumen)
    return f"""
<section class="page">
  <div class="kicker">Electrónica digital · Práctica 3</div>
  <h1 style="font-size:26px">Circuitos combinacionales con NAND · bandas transportadoras</h1>
  <p class="lead">Una planta de reciclaje tiene 3 bandas que surten material a una trituradora. 1.1: una alarma que
  suena si se atasca la banda 1 junto con otra (o con las dos). 1.2: la trituradora recibe material de <b>una sola
  banda</b> a la vez, con el interruptor de encendido cerrado. El 1.1 usa tres NAND de un <b>7400</b>; el 1.2, ocho
  NAND (dos 7400) y seis inversores de un <b>SN74LS04N</b>. Diseño en las páginas 2 y 3; armado desde la 4, sobre la
  <b>misma base</b>.</p>
  <div class="grid-i">
    <div class="card">
      <h2>Material</h2>
      <table class="t mat3">{filas_mat}</table>
    </div>
    <div class="card">
      <h2>7400 y 74LS04 por dentro</h2>
      <div class="chipsdentro">{chip_grande(svg_7400())}{chip_grande(svg_7404())}</div>
      <ul class="reglas" style="margin-top:4px">
        <li>Con la <b>muesca a la izquierda</b>, el pin 1 queda abajo a la izquierda. En los dos chips
          <b>pin&nbsp;14&nbsp;=&nbsp;+5&nbsp;V</b> y <b>pin&nbsp;7&nbsp;=&nbsp;GND</b>.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Cómo se lee el protoboard</h2>
      <div class="figrow2">
        {svg_explicacion()}
        <ol class="marcas">
          <li><span class="m">1</span><span>Cada orificio es <b>fila (letra) + columna (número)</b>: el marcado es
            {c("C7")}.</span></li>
          <li><span class="m">2</span><span>Los 5 orificios <b>A–E</b> de una columna están unidos.</span></li>
          <li><span class="m">3</span><span>Igual los 5 orificios <b>F–J</b>.</span></li>
          <li><span class="m">4</span><span>El canal central separa las dos mitades.</span></li>
          <li><span class="m">5</span><span>Cada riel va unido a lo largo. Aquí el <b>rojo de arriba es +5 V</b> y
            el <b>azul de abajo es GND</b>.</span></li>
        </ol>
      </div>
    </div>
  </div>
  <div class="card" style="margin-top:12px">
    <h2>Los dos circuitos</h2>
    <table class="res4"><tr><th>Problema</th><th>Qué hace</th><th>Entradas (interruptor)</th><th>Compuertas</th>
      <th>Se ve en</th><th>Ecuación</th></tr>{filas_res}</table>
    <p class="ord" style="margin-top:8px"><b>Antes de encender:</b> arma todo con la fuente apagada · U1 y U3 son
      7400 y U2 es el 74LS04, los tres con la muesca a la izquierda · revisa los pines 14 (+5 V) y 7 (GND) · la fuente
      debe dar 5 V (nunca más de 5.25 V) · nunca conectes una salida directo a +5 V, a GND o a otra salida.</p>
  </div>
  <div class="grid-b">
    <div class="card">
      <h2>Cómo medir con el multímetro</h2>
      <ul class="reglas">
        <li>Perilla en <b>V⎓</b> (escala de 20 V). Punta negra (COM) en el <b>riel azul de abajo</b> (GND) todo el
          tiempo; la roja en el orificio que indica cada página (cualquier orificio libre de esa columna y mitad
          sirve).</li>
        <li>En TTL, una entrada vale <b>1</b> con 2 V o más y <b>0</b> con 0.8 V o menos. Una salida en 1 marca
          ≈ 3 a 3.5 V y en 0, menos de 0.4 V.</li>
        <li>Interruptor en <b>ON</b> (cerrado) = <b>0</b>; en <b>OFF</b> (abierto) = <b>1</b>, como en la hoja.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Contenido</h2>
      <div class="indice2 ind9">
        <div><b>Pág. 2</b> Diseño 1.1 · alarma</div>
        <div><b>Pág. 3</b> Diseño 1.2 · trituradora</div>
        <div><b>Pág. 4</b> Paso 1 · base (entradas, LEDs, chips)</div>
        <div><b>Pág. 5</b> 1.1 · alarma (LED 1.1)</div>
        <div><b>Pág. 6</b> 1.2 · negaciones y Q</div>
        <div><b>Pág. 7</b> 1.2 · P = B1 ⊕ B2</div>
        <div><b>Pág. 8</b> 1.2 · una sola banda (U)</div>
        <div><b>Pág. 9</b> 1.2 · encendido (LED 1.2)</div>
        <div><b>Pág. 10</b> Tablas, fallas y niveles</div>
      </div>
    </div>
  </div>
  {pie(1)}
</section>"""


def literal(nombre_, v):
    return nombre_ if v else ov(nombre_)


def pagina_diseno_11():
    filas_tv = ""
    for s1, s2, s3 in C3:
        v = alarma(s1, s2, s3)
        prod = "·".join(literal(n_, x) for n_, x in (("S1", s1), ("S2", s2), ("S3", s3))) if v else ""
        filas_tv += (f'<tr><td class="e">{s1}</td><td class="e">{s2}</td><td class="e">{s3}</td>'
                     f'<td class="f{" uno" if v else ""}">{v}</td><td class="m">{prod}</td></tr>')
    variables = [("S1", "I1", "sensor de la banda 1 (interruptor 1)",
                  "<b>1</b> = atascada (OFF) · <b>0</b> = normal (ON)"),
                 ("S2", "I2", "sensor de la banda 2 (interruptor 2)", "<b>1</b> = atascada (OFF)"),
                 ("S3", "I3", "sensor de la banda 3 (interruptor 3)", "<b>1</b> = atascada (OFF)"),
                 ("ALARMA", None, "salida (LED 1.1)", "<b>1</b> = suena (LED encendido)")]
    filas_v = "".join(fila_var(*v) for v in variables)
    puertas = [("U1·4", f"X = {ov('S1·S2')}", "13, 12 → 11"), ("U1·3", f"Y = {ov('S1·S3')}", "10, 9 → 8"),
               ("U1·2", f"ALARMA = {ov('X·Y')}", "4, 5 → 6")]
    filas_g = "".join(f'<tr><td class="g">{g}</td><td>{f}</td><td>{p}</td></tr>' for g, f, p in puertas)
    return f"""
<section class="page">
  {encabezado("Problema 1.1 · diseño", "Alarma: banda 1 atascada junto con otra",
              '<span class="chip">Entradas: S1, S2 y S3</span><span class="chip">Salida: ALARMA</span>'
              '<span class="chip k">3 NAND · solo NAND</span>')}
  <div class="dgrid d11">
    <div class="dcol">
      <div class="card">
        <h2>1 · Variables</h2>
        <p class="interp">Cada banda tiene un sensor que detecta si se atasca. Los sensores se simulan con los
          interruptores 1 a 3 del minidip.</p>
        <table class="vars">{filas_v}</table>
      </div>
      <div class="card">
        <h2>2 · Tabla de verdad</h2>
        <table class="tvd"><tr><th>S1</th><th>S2</th><th>S3</th><th>AL.</th><th style="text-align:left">Producto
          (salida = 1)</th></tr>{filas_tv}</table>
        <p class="t" style="margin-top:6px">Suena si se atasca la banda 1 <b>y</b> una de las otras dos (o las dos):
          filas 6, 7 y 8. En cada una, la variable va negada si vale 0.</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>3 · Mapa de Karnaugh</h2>
        {karnaugh_11().replace('class="kmap"', 'class="kmap km3"')}
        <div class="eq">ALARMA = <span class="g2t">S1·S2</span> + <span class="g1t">S1·S3</span></div>
        <p class="t"><b class="g1t">Verde</b>: S1 = 1 y S3 = 1 (S2 no importa). <b class="g2t">Azul</b>: S1 = 1 y
          S2 = 1 (S3 no importa). Es lo mismo que S1·(S2 + S3): la banda 1 y al menos una de las otras.</p>
      </div>
      <div class="card">
        <h2>4 · Doble complemento y De Morgan</h2>
        <div class="eq">
          <span class="paso">Doble barra (no cambia nada)</span>
          <div>ALARMA = {ov(ov('S1·S2 + S1·S3'))}</div>
          <span class="paso">De Morgan en la barra de abajo: (P + Q)′ = P′·Q′</span>
          <div>ALARMA = {ov(ov('S1·S2') + '·' + ov('S1·S3'))}</div>
          <span class="paso">Cada producto negado es una NAND</span>
          <div>X = {ov('S1·S2')} · Y = {ov('S1·S3')} · ALARMA = {ov('X·Y')}</div></div>
        <p class="t">El circuito AND-OR queda como NAND-NAND: tres NAND de un solo 7400 y ningún inversor, así que
          cumple la hoja tal cual («únicamente compuertas NAND»).</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>5 · Circuito (chip · pines)</h2>
        {esquema_alarma_diseno()}
      </div>
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates"><tr><th>Compuerta</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
        <p class="t" style="margin:5px 0 0">U1 es un 7400 (NAND). Sobra su NAND 1 (pines 1, 2 → 3), y U2 y U3 no
          se usan en el 1.1: se quedan puestos para el 1.2.</p>
      </div>
      <div class="card">
        <h2>Comprobación con las compuertas</h2>
        {tabla_comprobacion_11()}
        <p class="t" style="margin-top:6px">ALARMA da la tabla de verdad en las 8 combinaciones.</p>
      </div>
    </div>
  </div>
  {pie(2)}
</section>"""


def tabla_comprobacion_11():
    filas = ""
    for s1, s2, s3 in C3:
        s = senales_11(s1, s2, s3)
        filas += (f'<tr><td class="e">{s1}</td><td class="e">{s2}</td><td class="e">{s3}</td>'
                  f'<td class="i">{s["X"]}</td><td class="i">{s["Y"]}</td><td class="f">{s["AL"]}</td></tr>')
    return (f'<table class="tvd cmp"><tr><th>S1</th><th>S2</th><th>S3</th><th>X</th><th>Y</th><th>AL.</th></tr>'
            f'{filas}</table>')


def pagina_diseno_12():
    filas_tv = ""
    for e, b1, b2, b3 in C4:
        v = tritu(e, b1, b2, b3)
        prod = ("·".join(literal(n_, x) for n_, x in (("E", e), ("B1", b1), ("B2", b2), ("B3", b3)))
                if v else "")
        sep = ' class="sep"' if (e, b1, b2, b3) == (1, 0, 0, 0) else ""
        filas_tv += (f'<tr{sep}><td class="e">{e}</td><td class="e">{b1}</td><td class="e">{b2}</td>'
                     f'<td class="e">{b3}</td><td class="f{" uno" if v else ""}">{v}</td>'
                     f'<td class="m">{prod}</td></tr>')
    variables = [("B1", "I1", "banda 1 (interruptor 1)", "<b>1</b> = manda material (OFF) · <b>0</b> = parada (ON)"),
                 ("B2", "I2", "banda 2 (interruptor 2)", "<b>1</b> = manda material (OFF)"),
                 ("B3", "I3", "banda 3 (interruptor 3)", "<b>1</b> = manda material (OFF)"),
                 ("E", "I4", "encendido (interruptor 4)", "<b>0</b> = cerrado (ON) · <b>1</b> = abierto (OFF)"),
                 ("T", None, "salida (LED 1.2)", "<b>1</b> = la trituradora funciona")]
    filas_v = "".join(fila_var(*v) for v in variables)
    puertas = [("U2·1", f"{NB1} (inv.)", "1 → 2"), ("U2·2", f"{NB2} (inv.)", "3 → 4"),
               ("U1·4", f"K = {neg('B1·' + NB2)}", "12, 13 → 11"), ("U1·2", f"L = {neg(NB1 + '·B2')}", "5, 4 → 6"),
               ("U1·3", f"P = {ov('K·L')}", "10, 9 → 8"), ("U1·1", f"R = {neg(NB1 + '·' + NB2)}", "1, 2 → 3"),
               ("U2·3", f"Q = {ov('R')} (inv.)", "5 → 6"), ("U2·5", f"{NB3} (inv.)", "11 → 10"),
               ("U3·4", f"M = {neg(NB3 + '·P')}", "13, 12 → 11"), ("U3·1", f"N = {ov('B3·Q')}", "1, 2 → 3"),
               ("U3·2", f"U = {ov('M·N')}", "4, 5 → 6"), ("U2·6", f"{NE} (inv.)", "13 → 12"),
               ("U3·3", f"V = {neg(NE + '·U')}", "10, 9 → 8"), ("U2·4", f"T = {ov('V')} (inv.)", "9 → 8")]
    filas_g = "".join(f'<tr{" class=sep" if i in (2, 7, 11) else ""}><td class="g">{g}</td><td>{f}</td>'
                      f'<td>{p}</td></tr>' for i, (g, f, p) in enumerate(puertas))
    cto = "".join(f'<div><div class="lbl">{t}</div>{f()}</div>' for t, f in (
        ("a · negaciones y Q", esquema_negaciones), ("b · P = B1 ⊕ B2", esquema_xor),
        ("c · una sola banda (U)", esquema_una), ("d · encendido y LED", esquema_encendido)))
    return f"""
<section class="page">
  {encabezado("Problema 1.2 · diseño", "Trituradora: una sola banda a la vez",
              '<span class="chip">Entradas: B1, B2, B3 y E</span><span class="chip">Salida: T</span>'
              '<span class="chip k">8 NAND + 6 inversores</span>')}
  <div class="dgrid d12">
    <div class="dcol">
      <div class="card">
        <h2>1 · Variables</h2>
        <p class="interp">T = 1 (la trituradora funciona) solo si <b>exactamente una</b> banda manda material y el
          encendido está cerrado.</p>
        <table class="vars">{filas_v}</table>
      </div>
      <div class="callout c2"><b class="t">¿Por qué funciona con E = 0?</b>
        Con el circuito de entrada de la hoja (10 kΩ a +5 V e interruptor a tierra), un interruptor
        <b>cerrado</b> pone la entrada en <b>0</b>. Por eso la trituradora funciona con E = 0 y en la ecuación
        aparece {NE}.</div>
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates g14"><tr><th>Comp.</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>2 · Tabla de verdad</h2>
        <table class="tvd c16"><tr><th>E</th><th>B1</th><th>B2</th><th>B3</th><th>T</th>
          <th style="text-align:left">Producto</th></tr>{filas_tv}</table>
      </div>
      <div class="card">
        <h2>3 · Mapa de Karnaugh</h2>
        {karnaugh_12().replace('class="kmap"', 'class="kmap km4"')}
        <p class="t" style="margin:4px 0 0">Ningún 1 tiene vecino: la suma de productos no se simplifica.</p>
      </div>
      <p class="nota2" style="margin-top:0">Si en tu clase toman E = 1 como «cerrado», quita el inversor U2·6 y
        lleva E directo al pin 10 de U3: T = E·U.</p>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>4 · Suma de productos y factorización</h2>
        <div class="eq eq2">T = {NE}·B1·{NB2}·{NB3} + {NE}·{NB1}·B2·{NB3} + {NE}·{NB1}·{NB2}·B3</div>
        <p class="t">El 7400 solo tiene NAND de 2 entradas: se factoriza {NE} y lo demás se separa según B3 (con
          B3 = 0, <b>una sola</b> de B1 y B2 vale 1; con B3 = 1, <b>ninguna</b>):</p>
        <div class="eq eq2"><div>T = {NE}·U · U = {NB3}·P + B3·Q</div>
          <div>P = B1·{NB2} + {NB1}·B2 = B1 ⊕ B2 · Q = {NB1}·{NB2} = {ov('B1 + B2')}</div></div>
      </div>
      <div class="card">
        <h2>5 · Doble complemento y De Morgan</h2>
        <div class="eq eq2">
          <div>P = {ov(ov('B1·' + NB2) + '·' + ov(NB1 + '·B2'))} = {ov('K·L')} <small>(3 NAND)</small></div>
          <div>Q = {ov(ov(NB1 + '·' + NB2))} = {ov('R')} <small>(1 NAND y un inversor)</small></div>
          <div>U = {ov(ov(NB3 + '·P') + '·' + ov('B3·Q'))} = {ov('M·N')} <small>(3 NAND)</small></div>
          <div>T = {ov(ov(NE + '·U'))} = {ov('V')} <small>(1 NAND y un inversor)</small></div></div>
        <p class="t">8 NAND (U1 y U3) y 6 inversores (U2): {NB1}, {NB2}, {NB3}, {NE}, Q y T. Solo con NAND, cada
          inversor sería una NAND con las dos entradas unidas (14 NAND, cuatro 7400).</p>
      </div>
      <div class="card">
        <h2>6 · Circuito (chip · pines)</h2>
        <div class="cto4">{cto}</div>
        <p class="t" style="margin:2px 0 0">P sale del pin 8 de U1, Q del pin 6 de U2 y U del pin 6 de U3.</p>
      </div>
    </div>
  </div>
  {pie(3)}
</section>"""


def pagina_paso1(pagina):
    paso = PASOS[0]
    filas = [
        ("Fuente", "roja en el riel rojo de arriba", "5.0 V"),
        ("Interruptor 1 a 4", f"roja en {c('C13')}, {c('C14')}, {c('C15')} o {c('C16')}", "OFF: 5 V · ON: 0 V"),
        ("U1 (aún sin chip)", f"roja en {c('B3')} (pin 14), negra en {c('I9')} (pin 7)", "5.0 V"),
        ("U2 (aún sin chip)", f"roja en {c('B20')} (pin 14), negra en {c('I26')} (pin 7)", "5.0 V"),
        ("U3 (aún sin chip)", f"roja en {c('B31')} (pin 14), negra en {c('I37')} (pin 7)", "5.0 V"),
        ("Cada LED", f"cable de prueba del riel rojo de arriba a {c('B39')} o {c('B42')}", "enciende"),
    ]
    ver = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="esp">{v}</td></tr>' for a, b, v in filas)
    return f"""
<section class="page">
  {encabezado(paso["kicker"], paso["titulo"], chips(paso))}
  {svg_armado(1)}
  <div class="bottom p1">
    <div class="panel">
      <h2>Entrada y salida (de la hoja)</h2>
      {esquema_io()}
      <p class="mide" style="margin-top:2px">Interruptor <b>abierto (OFF)</b>: la de 10 kΩ lleva la entrada a 5 V
        = <b>1</b>. <b>Cerrado (ON)</b>: la une a tierra = <b>0</b>. LED encendido = <b>1</b>.</p>
      <p class="mide">Interruptores: <b>1</b> = S1 o B1 · <b>2</b> = S2 o B2 · <b>3</b> = S3 o B3 · <b>4</b> = E
        (en el 1.1 el 4 no se usa).</p>
    </div>
    <div class="panel">
      <h2>Conexiones (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
    </div>
    <div class="panel">
      <h2>Verifica antes de seguir</h2>
      <table class="ver"><tr><th>Qué</th><th>Multímetro en V⎓</th><th>Debe dar</th></tr>{ver}</table>
      <p class="mide">La negra va en el riel azul de abajo, salvo al revisar U1, U2 y U3: ahí va en la columna del
        pin 7. Mide <b>antes</b> de poner los chips; luego apaga la fuente y colócalos. Si un LED no enciende, está
        al revés: la pata larga va hacia la resistencia.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_circuito(paso, pagina):
    ci = CIRCUITOS[paso["num"]]
    clase = "bottom pc p4" if paso["num"] == 5 else "bottom pc"
    return f"""
<section class="page">
  {encabezado(paso["kicker"], paso["titulo"], chips(paso))}
  {svg_armado(paso["num"])}
  <div class="{clase}">
    <div class="panel">
      <h2>Circuito con números de pin</h2>
      {ci["esquema"]()}
      <div class="expr">{ci["expresion"]}<small>{ci["explica"]}</small></div>
      <div class="callout"><b class="t">Prueba rápida</b>{ci["prueba"]}</div>
    </div>
    <div class="panel">
      <h2>Conexiones nuevas (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
      <p class="nota">{ci["nota"]}</p>
    </div>
    <div class="panel">
      <h2>Tabla de verdad · {ci["led"]}</h2>
      {ci["tabla"]()}
      <p class="mide"><b>0</b> = interruptor en ON · <b>1</b> = en OFF. {ci["mide"]}
        Un 1 marca ≈ 3 a 3.5 V y un 0, menos de 0.4 V.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_final(pagina):
    filas_a = ""
    for s1, s2, s3 in C3:
        v = alarma(s1, s2, s3)
        filas_a += (f'<tr><td class="e">{s1}</td><td class="e">{s2}</td><td class="e">{s3}</td>'
                    f'<td>{led(v)} <b>{v}</b></td><td class="m"></td></tr>')
    filas_t = ""
    for e, b1, b2, b3 in C4:
        v = tritu(e, b1, b2, b3)
        sep = ' class="sep"' if (e, b1, b2, b3) == (1, 0, 0, 0) else ""
        filas_t += (f'<tr{sep}><td class="e">{e}</td><td class="e">{b1}</td><td class="e">{b2}</td>'
                    f'<td class="e">{b3}</td><td>{led(v)} <b>{v}</b></td><td class="m"></td></tr>')
    niveles = [("Entrada con el interruptor en OFF (1)", "≥ 2 V (≈ 4 a 5 V)"),
               ("Entrada con el interruptor en ON (0)", "≤ 0.8 V (≈ 0 V)"),
               ("Salida en 1 (LED encendido)", "≥ 2.4 V (≈ 3 a 3.5 V)"),
               ("Salida en 0 (LED apagado)", "≤ 0.4 V (≈ 0.1 a 0.3 V)")]
    filas_niv = "".join(f'<tr><td>{a}</td><td class="esp">{b}</td><td class="m"></td></tr>' for a, b in niveles)
    demo = [((1, 1, 0, 0), "encendido abierto: no funciona aunque haya una banda"),
            ((0, 1, 0, 0), "encendido cerrado y solo la banda 1: funciona"),
            ((0, 1, 1, 0), "dos bandas a la vez: se detiene"),
            ((0, 0, 0, 1), "solo la banda 3: funciona"),
            ((0, 0, 0, 0), "ninguna banda: se detiene")]
    filas_demo = ""
    for (e, b1, b2, b3), que in demo:
        filas_demo += ("<tr>" + "".join(f'<td><b>{x}</b></td>' for x in (e, b1, b2, b3))
                       + f'<td>{led(tritu(e, b1, b2, b3))}</td><td class="q">{que}</td></tr>')
    return f"""
<section class="page">
  {encabezado("Para el reporte", "Tablas completas, fallas y niveles lógicos",
              '<span class="chip">1.1: interruptores 1 a 3</span><span class="chip">1.2: interruptores 1 a 4</span>'
              '<span class="chip k">0 = ON · 1 = OFF</span>')}
  <div class="grid-r">
    <div class="dcol">
      <div class="panel">
        <h2>1.1 · Alarma: las 8 combinaciones</h2>
        <table class="tv"><tr><th>S1</th><th>S2</th><th>S3</th><th>ALARMA</th><th>Medido</th></tr>{filas_a}</table>
        <p class="mide">Suena solo con el interruptor 1 en OFF y el 2 o el 3 (o los dos) también en OFF.</p>
      </div>
      <div class="panel">
        <h2>Niveles lógicos medidos (TTL)</h2>
        <table class="ver"><tr><th>Qué mides</th><th>TTL pide (típico)</th><th>Medido</th></tr>{filas_niv}</table>
        <p class="mide">Con un LED conectado, un 1 en la salida baja a unos 3 V; es normal.</p>
      </div>
      <div class="panel">
        <h2>Demostración rápida del 1.2</h2>
        <table class="demo"><tr><th>E</th><th>B1</th><th>B2</th><th>B3</th><th>LED</th>
          <th style="text-align:left">Qué muestra</th></tr>{filas_demo}</table>
      </div>
    </div>
    <div class="panel">
      <h2>1.2 · Trituradora: 16 combinaciones</h2>
      <table class="tv c16"><tr><th>E</th><th>B1</th><th>B2</th><th>B3</th><th>T</th><th>Medido</th></tr>
        {filas_t}</table>
      <p class="mide">Con E = 1 (interruptor 4 en OFF, abierto) la trituradora nunca funciona.</p>
    </div>
    <div class="panel">
      <h2>Si algo no funciona</h2>
      <ul class="reglas">
        <li><b>Ningún LED enciende:</b> mide la fuente (5 V entre el riel rojo de arriba y el azul de abajo) y revisa
          los cables de los pines 14 y 7 de cada chip.</li>
        <li><b>Un chip se calienta:</b> apaga la fuente; el chip está al revés (revisa la muesca), tiene el +5 V y
          la GND cambiados o el 74LS04 está en el lugar de un 7400 (va en U2, con el pin 1 en F20).</li>
        <li><b>Un LED nunca enciende:</b> está al revés (la pata larga va hacia la resistencia) o no le llega su
          cable naranja.</li>
        <li><b>Una salida no cambia con una entrada:</b> falta el cable de esa entrada; en TTL una entrada al aire
          (sin cable) vale 1.</li>
        <li><b>La alarma suena con el interruptor 1 en ON:</b> revisa los cables 1 y 2 del paso 2, que llevan S1 a
          los pines 12 y 10 de U1.</li>
        <li><b>La trituradora funciona con dos bandas en OFF:</b> mide P (pin 8 de U1) y Q (pin 6 de U2) con las
          tablas de los pasos 3 y 4. Si P se porta como una OR, falta {NB1} o {NB2}.</li>
        <li><b>La trituradora funciona con E en OFF:</b> revisa el inversor de E (U2, pines 13 → 12) y el cable de
          {c('C22')} a {c('C35')}.</li>
        <li><b>Una salida marca entre 0.4 V y 2.4 V:</b> una pata no entró bien o hay dos salidas unidas por un
          cable mal puesto; apaga y revisa ese cable.</li>
        <li><b>Un LED enciende muy débil:</b> revisa que su resistencia sea de 330 Ω (naranja-naranja-café) y no de
          3.3 kΩ (naranja-naranja-rojo).</li>
        <li><b>La tabla sale al revés:</b> recuerda que ON = 0 y OFF = 1.</li>
      </ul>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def documento():
    paginas = [pagina_intro(), pagina_diseno_11(), pagina_diseno_12(), pagina_paso1(4)]
    paginas += [pagina_circuito(paso, paso["num"] + 3) for paso in PASOS[1:]]
    paginas.append(pagina_final(TOTAL_PAGINAS))
    assert len(paginas) == TOTAL_PAGINAS
    cuerpo = "".join(paginas).replace("V⎓", "V" + base.DC).replace("⎓", base.DC)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Bandas transportadoras con NAND · protoboard</title>'
            f'<style>{base.CSS}{CSS_EXTRA}{CSS_NAND}{CSS_BANDAS}</style></head><body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "bandas.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "bandas.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
