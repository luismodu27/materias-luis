#!/usr/bin/env python3
"""Genera «protoboard_bandas_nand.pdf».

Práctica 3 de Electrónica Digital: circuitos combinacionales con
compuertas NAND para una planta de reciclaje con tres bandas
transportadoras. Tiene el diseño de los dos problemas del procedimiento
y su armado en el protoboard, paso a paso:

1.1 Alarma que suena si se atasca la banda 1 junto con otra (o con las
    dos). Entradas: los sensores de atasco S1, S2 y S3.
1.2 Alimentación de la trituradora con una sola banda a la vez, con el
    interruptor de encendido cerrado. El circuito controla las bandas:
    un selector de 2 bits (A, B) elige la banda y el interruptor E
    enciende. Salidas: el motor de cada banda (M1, M2, M3) y la
    trituradora (T).

El 1.1 usa tres NAND de un 7400. El 1.2 usa las ocho NAND de dos 7400 y
tres inversores de un SN74LS04N. Los dos usan la misma base (minidip con
sus 10 kΩ, cuatro LEDs con 330 Ω y los tres chips alimentados); de uno a
otro solo se cambian los cables de colores.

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

NCOL = 47                                   # columnas dibujadas
W = bw(NCOL)
DIP_COL, U1, U2, U3 = 3, 10, 20, 30         # columna del minidip y del pin 1 de U1 (7400), U2 (7400) y U3 (74LS04)
LED_COL = {"M1": 39, "M2": 41, "M3": 43, "T": 46}   # LEDs del 1.2; el 1.1 usa el de la columna 39 (alarma)
SALIDAS_12 = tuple(LED_COL)

NODE_INK["U"] = "#3d444d"
# Qué es cada interruptor en cada problema (el 4 no se usa)
ENTRADAS = {"alarma": {1: "S1", 2: "S2", 3: "S3"},
            "tritu": {1: "A", 2: "B", 3: "E"}}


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
NE, NA, NB, NP, NQ = (ov(t) for t in ("E", "A", "B", "P", "Q"))
NM1, NM2, NM3 = (ov(t) for t in ("M1", "M2", "M3"))
NE_SVG, NP_SVG, NQ_SVG, NM1_SVG, NM2_SVG, NM3_SVG = (barra_svg(t) for t in ("E", "P", "Q", "M1", "M2", "M3"))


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
    chips=["Minidip + 3 × 10 kΩ", "4 × (330 Ω + LED)", "U1 = 7400 · U2 = 7400 · U3 = 74LS04"],
    items=[
        dict(t="fuente", n=1, badge=(-106, 68)),
        dict(t="dip", k=DIP_COL, n=2, badge=(hx(DIP_COL - 1), 101)),
        dict(t="res", valor="10 kΩ", pos=[(c_, RAIL_Y["T+"], ROW_Y["A"]) for c_ in range(DIP_COL, DIP_COL + 3)], n=3,
             badge=(hx(DIP_COL + 3) + 3, 25)),
        dict(negro(f"J{DIP_COL}"), n=4, badge=(hx(DIP_COL + 3) + 2, 176)),
        *[negro(f"J{c_}") for c_ in range(DIP_COL + 1, DIP_COL + 3)],
        dict(t="res", valor="330 Ω", pos=[(c_, ROW_Y["D"], ROW_Y["G"]) for c_ in LED_COL.values()], n=5,
             badge=(hx(44.5), 101)),
        dict(t="led", cols=list(LED_COL.values()), n=6, badge=(hx(44.5), 174)),
        dict(rojo(f"A{U1}"), n=7, badge=(hx(U1) + 5, 25)),
        rojo(f"A{U2}"), rojo(f"A{U3}"),
        dict(negro(f"J{U1 + 6}"), n=8, badge=(hx(U1 + 7) + 1, 176)),
        negro(f"J{U2 + 6}"), negro(f"J{U3 + 6}"),
        dict(t="ci", k=U1, nombre="U1", tipo="7400", n=9, badge=(hx(U1 + 7) + 1, 101)),
        dict(t="ci", k=U2, nombre="U2", tipo="7400"),
        dict(t="ci", k=U3, nombre="U3", tipo="74LS04"),
    ],
    pasos=[
        (1, "Fuente 5 V", f"<b>apagada</b>; terminal + {FL} riel rojo de arriba, terminal − {FL} riel azul de "
                          "abajo (GND)"),
        (2, "Minidip", f"patas en {c('E3')}–{c('E6')} y {c('F3')}–{c('F6')} (cruza el canal), con "
                       "<b>ON hacia arriba</b>"),
        (3, "3 × 10 kΩ", f"de pie: del riel rojo de arriba a {c('A3')}, {c('A4')} y {c('A5')} (interruptores 1 a "
                         "3; el 4 no se usa)"),
        (4, cable("negro") + " × 3", f"{c('J3')}, {c('J4')} y {c('J5')} {FL} riel azul de abajo"),
        (5, "4 × 330 Ω", f"{c('D39')}–{c('G39')}, {c('D41')}–{c('G41')}, {c('D43')}–{c('G43')} y "
                         f"{c('D46')}–{c('G46')} (cruzan el canal)"),
        (6, "4 LEDs", f"pata larga (ánodo) en {c('J39')}, {c('J41')}, {c('J43')} y {c('J46')}; pata corta (lado "
                      "plano) en el riel azul de abajo"),
        (7, cable("rojo") + " × 3", f"{c('A10')}, {c('A20')} y {c('A30')} {FL} riel rojo de arriba (pines 14: "
                                    "+5 V)"),
        (8, cable("negro") + " × 3", f"{c('J16')}, {c('J26')} y {c('J36')} {FL} riel azul de abajo (pines 7: "
                                     "GND)"),
        (9, "U1, U2 y U3", f"<b>después de verificar</b> y con la fuente apagada, muesca a la izquierda: "
                           f"<b>7400</b> con el pin 1 en {c('F10')}, otro <b>7400</b> en {c('F20')} y el "
                           f"<b>74LS04</b> en {c('F30')}"),
    ],
)

PASOS = [
    BASE,
    dict(
        num=2, grupo="alarma", kicker="Problema 1.1 · paso 2 · U1: 3 NAND",
        titulo="Alarma: ALARMA = S1·S2 + S1·S3",
        chips=["U1 (7400): 13, 12 → 11 · 10, 9 → 8 · 4, 5 → 6", "Interruptores 1, 2 y 3", "Salida en el LED 1"],
        items=[
            dict(t="cable", color="verde", ruta=via("C3", "C12", 61), n=1, badge=(hx(8), 61)),
            dict(t="cable", color="verde", ruta=via("A12", "A14", 40), n=2, badge=(hx(13), 40)),
            dict(t="cable", color="azul", ruta=via("B4", "B11", 51), n=3, badge=(hx(6.5), 51)),
            dict(t="cable", color="morado", ruta=via("D5", "D15", 71), n=4, badge=(hx(9.5), 71)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G13", "D13"), n=5, badge=(hx(13.5) - 7, 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G14", "D16"), n=6, badge=(hx(14.5) + 7, 101)),
            dict(t="cable", color="naranja", ruta=via("H15", "C39", 141, hx(38.5), 71), n=7, badge=(hx(27), 141)),
        ],
        pasos=[
            (1, cable("verde", "S1"), f"{c('C3')} {FL} {c('C12')} (pin 12 de U1)"),
            (2, cable("verde", "S1"), f"{c('A12')} {FL} {c('A14')} (pin 10 de U1)"),
            (3, cable("azul", "S2"), f"{c('B4')} {FL} {c('B11')} (pin 13 de U1)"),
            (4, cable("morado", "S3"), f"{c('D5')} {FL} {c('D15')} (pin 9 de U1)"),
            (5, cable("amarillo"), f"{c('D13')} (pin 11 = X) {FL} {c('G13')} (pin 4), sobre el chip"),
            (6, cable("amarillo"), f"{c('D16')} (pin 8 = Y) {FL} {c('G14')} (pin 5), sobre el chip"),
            (7, cable("naranja"), f"{c('H15')} (pin 6 de U1 = ALARMA) {FL} {c('C39')} (LED 1)"),
        ],
    ),
    dict(
        num=3, grupo="tritu", kicker="Problema 1.2 · paso 3 · U1: 4 NAND",
        titulo=f"Encendido y habilitación: {NE}, P = {NE}·A y {NQ}",
        chips=["Primero quita los cables del 1.1", "U1 (7400): 1, 2 → 3 · 4, 5 → 6 · 9, 10 → 8 · 12, 13 → 11",
               f"LED T = {NE}"],
        items=[
            dict(t="cable", color="morado", ruta=via("D5", "H10", 81, hx(7.5), 141), n=1, badge=(hx(7.5), 101)),
            dict(t="cable", color="morado", ruta=recto("I10", "I11"), n=2, badge=(hx(10.5), 152)),
            dict(t="cable", color="verde", ruta=via("D3", "G14", 71, hx(8.5), 131), n=3, badge=(hx(11), 131)),
            dict(t="cable", color="azul", ruta=via("C4", "C11", 61), n=4, badge=(hx(7.5), 61)),
            dict(t="cable", color="amarillo", ruta=recto("H12", "H13"), n=5, badge=(hx(12.5), 141)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G12", "D12"), n=6, badge=(hx(12.5) - 7, 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G15", "D15"), n=7, badge=(hx(15.5) + 7, 101)),
            dict(t="cable", color="amarillo", ruta=recto("C14", "C15"), n=8, badge=(hx(14.5), 61)),
            dict(t="cable", color="naranja", ruta=via("B12", "B46", 51), n=9, badge=(hx(35), 51)),
        ],
        pasos=[
            (0, "Antes", "quita <b>todos</b> los cables de colores del 1.1; deja lo del paso 1"),
            (1, cable("morado", "E"), f"{c('D5')} {FL} {c('H10')} (pin 1 de U1), cruza el canal"),
            (2, cable("morado", "E"), f"{c('I10')} {FL} {c('I11')} (une los pines 1 y 2)"),
            (3, cable("verde", "A"), f"{c('D3')} {FL} {c('G14')} (pin 5 de U1), cruza el canal"),
            (4, cable("azul", "B"), f"{c('C4')} {FL} {c('C11')} (pin 13 de U1)"),
            (5, cable("amarillo"), f"{c('H12')} (pin 3 = {NE}) {FL} {c('H13')} (pin 4)"),
            (6, cable("amarillo"), f"{c('G12')} (pin 3 = {NE}) {FL} {c('D12')} (pin 12), sobre el chip"),
            (7, cable("amarillo"), f"{c('G15')} (pin 6 = {NP}) {FL} {c('D15')} (pin 9), sobre el chip"),
            (8, cable("amarillo"), f"{c('C14')} {FL} {c('C15')} (une los pines 10 y 9)"),
            (9, cable("naranja", "T"), f"{c('B12')} (pin 12 = {NE}) {FL} {c('B46')} (LED T)"),
        ],
    ),
    dict(
        num=4, grupo="tritu", kicker="Problema 1.2 · paso 4 · U2: 4 NAND",
        titulo=f"Una sola banda: {NM1}, {NM2} y {NM3}",
        chips=["U2 (7400): 13, 12 → 11 · 4, 5 → 6 · 10, 9 → 8 · 2, 1 → 3", f"Q = {NE}·B en el pin 11 de U2",
               "0 = banda elegida"],
        items=[
            dict(t="cable", color="amarillo", ruta=via("C13", "C21", 71), n=1, badge=(hx(17.5), 71)),
            dict(t="cable", color="amarillo", ruta=recto("B21", "B22"), n=2, badge=(hx(21.5), 61)),
            dict(t="cable", color="amarillo", ruta=recto("C23", "C24"), n=3, badge=(hx(23.5), 61)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G23", "D23"), n=4, badge=(hx(23.5) - 7, 101)),
            dict(t="cable", color="verde", ruta=via("I14", "I24", 151), n=5, badge=(hx(19), 151)),
            dict(t="cable", color="amarillo", ruta=via("D16", "G20", 81, hx(18.5), 121), n=6, badge=(hx(18.5), 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G25", "D25"), n=7, badge=(hx(25.5) - 7, 101)),
            dict(t="cable", color="amarillo", ruta=via("H25", "H21", 141), n=8, badge=(hx(23), 141)),
        ],
        pasos=[
            (1, cable("amarillo"), f"{c('C13')} (pin 11 de U1 = {NQ}) {FL} {c('C21')} (pin 13 de U2)"),
            (2, cable("amarillo"), f"{c('B21')} {FL} {c('B22')} (une los pines 13 y 12)"),
            (3, cable("amarillo"), f"{c('C23')} (pin 11 = Q) {FL} {c('C24')} (pin 10)"),
            (4, cable("amarillo"), f"{c('D23')} (pin 11 = Q) {FL} {c('G23')} (pin 4), sobre el chip"),
            (5, cable("verde", "A"), f"{c('I14')} (pin 5 de U1) {FL} {c('I24')} (pin 5 de U2)"),
            (6, cable("amarillo"), f"{c('D16')} (pin 8 de U1 = P) {FL} {c('G20')} (pin 1 de U2), cruza el canal"),
            (7, cable("amarillo"), f"{c('G25')} (pin 6 = {NM3}) {FL} {c('D25')} (pin 9), sobre el chip"),
            (8, cable("amarillo"), f"{c('H25')} (pin 6 = {NM3}) {FL} {c('H21')} (pin 2)"),
        ],
    ),
    dict(
        num=5, grupo="tritu", kicker="Problema 1.2 · paso 5 · U3: 3 inversores",
        titulo="Motores M1, M2 y M3 en los LEDs",
        chips=["U3 (74LS04): 13 → 12 · 1 → 2 · 3 → 4", "LEDs M1, M2, M3 y T", "Nunca dos bandas"],
        items=[
            dict(t="cable", color="amarillo", ruta=via("D26", "D31", 81), n=1, badge=(hx(28.5), 81)),
            dict(t="cable", color="naranja", ruta=via("A32", "A39", 40), n=2, badge=(hx(35.5), 40)),
            dict(t="cable", color="amarillo", ruta=via("G22", "G30", 131), n=3, badge=(hx(27), 131)),
            dict(t="cable", color="naranja", ruta=via("H31", "C41", 141, hx(38.5), 71), n=4, badge=(hx(35), 141)),
            dict(t="cable", color="amarillo", ruta=via("I25", "I32", 151), n=5, badge=(hx(28.5), 151)),
            dict(t="cable", color="naranja", ruta=via("G33", "C43", 131, hx(37.5), 61), n=6, badge=(hx(40.5), 61)),
        ],
        pasos=[
            (1, cable("amarillo"), f"{c('D26')} (pin 8 de U2 = {NM1}) {FL} {c('D31')} (pin 13 de U3)"),
            (2, cable("naranja", "M1"), f"{c('A32')} (pin 12 de U3) {FL} {c('A39')} (LED M1)"),
            (3, cable("amarillo"), f"{c('G22')} (pin 3 de U2 = {NM2}) {FL} {c('G30')} (pin 1 de U3)"),
            (4, cable("naranja", "M2"), f"{c('H31')} (pin 2 de U3) {FL} {c('C41')} (LED M2)"),
            (5, cable("amarillo"), f"{c('I25')} (pin 6 de U2 = {NM3}) {FL} {c('I32')} (pin 3 de U3)"),
            (6, cable("naranja", "M3"), f"{c('G33')} (pin 4 de U3) {FL} {c('C43')} (LED M3)"),
        ],
    ),
]

USADAS = [*range(DIP_COL, DIP_COL + 4), *range(U1, U1 + 7), *range(U2, U2 + 7), *range(U3, U3 + 7),
          *LED_COL.values()]


def franjas(grupo):
    return [(DIP_COL + i - 1, "arriba", f"I{i}") for i in range(1, 4)]


# ─────────────────────────────────────────────────────────────────────────────
# Dibujo del armado
# ─────────────────────────────────────────────────────────────────────────────
BH_TXT = 211
NOMBRE_LED = {   # (nombre, nota) de cada LED; el 1.1 solo usa el de la columna 39
    "base": {"M1": ("LED 1", "AL · M1"), "M2": ("LED 2", "M2"), "M3": ("LED 3", "M3"), "T": ("LED 4", "T")},
    "alarma": {"M1": ("LED 1", "alarma"), "M2": ("LED 2", ""), "M3": ("LED 3", ""), "T": ("LED 4", "")},
    "tritu": {"M1": ("M1", "banda 1"), "M2": ("M2", "banda 2"), "M3": ("M3", "banda 3"), "T": ("T", "trituradora")},
}


def svg_leyenda(grupo):
    """Etiquetas fijas: qué es cada LED y qué es cada interruptor."""
    o = []
    for k, col in LED_COL.items():
        t1, t2 = NOMBRE_LED[grupo][k]
        cls = " nu" if grupo == "alarma" and k != "M1" else ""
        o.append(f'<text x="{hx(col)}" y="{BH_TXT}" class="ledt{cls}">{t1}</text>'
                 f'<text x="{hx(col)}" y="{BH_TXT + 6}" class="ledt2{cls}">{t2}</text>')
    x = W + 6
    o.append(f'<text x="{x}" y="46" class="legt">{"INTERRUPTORES" if grupo == "base" else "ENTRADAS"}</text>')
    for i in range(1, 5):
        y = 51 + (i - 1) * 8
        nodo = f"I{i}"
        if grupo == "base":
            nom = f"{i}"
            nota = {1: "S1 · A", 2: "S2 · B", 3: "S3 · E", 4: "no se usa"}[i]
        elif i in ENTRADAS[grupo]:
            nom = ENTRADAS[grupo][i]
            nota = f"col. {DIP_COL + i - 1}"
        else:
            nom, nota = f"{i}", "no se usa"
        o.append(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1.5" fill="{NODE_FILL[nodo]}" '
                 f'stroke="{NODE_INK[nodo]}" stroke-width=".4"/>'
                 f'<text x="{x + 9}" y="{y + 2.6}" class="legi" fill="{NODE_INK[nodo]}">{nom}</text>'
                 f'<text x="{x + 9 + 3.3 * len(nom) + 2}" y="{y + 2.6}" class="leg2">{nota}</text>')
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
    o += [s_salida_led(sa[0], sa[1], "LED 1", 58)]
    return svg("-14 0 262 116", o, "esq")


def esquema_alarma_diseno():
    o = []
    sa = parte_alarma(o)
    o += [terminal_salida(sa, "ALARMA", "pin 6 de U1", 14)]
    return svg("-14 0 262 116", o, "esq")


def esquema_habilitacion():
    """Ē = (E·E)′, P̄ = (Ē·A)′, P = (P̄·P̄)′ y Q̄ = (Ē·B)′ en U1; Ē también va al LED T."""
    o = [s_entrada(14, 15, "A", "I1"), s_entrada(14, 60, "E", "I3"), s_entrada(14, 105, "B", "I2")]
    ge, (e1, e2), se = g_nand(40, 60, "U1")
    gp, (p1, p2), sp = g_nand(100, 20, "U1")
    gq, (q1, q2), sq = g_nand(152, 20, "U1")
    gr, (r1, r2), sr = g_nand(100, 100, "U1")
    xe, xp = 84, 141                                     # uniones de Ē y de P̄
    o += [ge, gp, gq, gr,
          s_linea((17.2, 60), (30, 60)), s_punto(30, 60),
          s_linea((30, 60), (30, e1[1]), e1), s_linea((30, 60), (30, e2[1]), e2),          # E → pines 1 y 2
          s_linea(se, (xe, se[1])), s_punto(xe, se[1]),
          s_linea((xe, se[1]), (xe, p2[1]), p2), s_linea((xe, se[1]), (xe, r1[1]), r1),    # Ē → pines 4 y 12
          s_linea((17.2, 15), p1), s_linea((17.2, 105), r2),                              # A → pin 5, B → pin 13
          s_linea(sp, (xp, sp[1])), s_punto(xp, sp[1]),
          s_linea((xp, sp[1]), (xp, q1[1]), q1), s_linea((xp, sp[1]), (xp, q2[1]), q2),    # P̄ → pines 9 y 10
          pin_e(e1[0], e1[1], "1"), pin_e2(e2[0], e2[1], "2"), pin_s(se, "3"),
          pin_e(p1[0], p1[1], "5"), pin_e2(p2[0], p2[1], "4"), pin_s(sp, "6"),
          pin_e(q1[0], q1[1], "9"), pin_e2(q2[0], q2[1], "10"), pin_s(sq, "8"),
          pin_e(r1[0], r1[1], "12"), pin_e2(r2[0], r2[1], "13"), pin_s(sr, "11"),
          s_txt(se[0] + 3, se[1] + 11, NE_SVG, "sv", "start"), s_txt(sp[0] + 2, sp[1] + 11, NP_SVG, "sv", "start"),
          terminal_salida(sq, "P", "pin 8 de U1", 9), terminal_salida(sr, NQ_SVG, "pin 11 de U1", 10),
          s_linea((xe, se[1]), (150, se[1])), s_salida_led(150, se[1], "LED T", 54)]
    return svg("0 0 262 122", o, "esq")


def esquema_decodificador():
    """Q = (Q̄·Q̄)′, M̄3 = (Q·A)′, M̄1 = (Q·M̄3)′ y M̄2 = (M̄3·P)′ en U2."""
    o = [s_entrada(16, 18, NQ_SVG, "U"), s_txt(4, 32, "pin 11 de U1", "sv", "start"),
         s_entrada(16, 65, "A", "I1"),
         s_entrada(16, 102, "P", "U"), s_txt(4, 116, "pin 8 de U1", "sv", "start")]
    gq, (q1, q2), sq = g_nand(66, 18, "U2")
    g3, (a1, a2), s3 = g_nand(116, 60, "U2")
    g1, (b1, b2), s1 = g_nand(176, 23, "U2")
    g2, (c1, c2), s2 = g_nand(176, 97, "U2")
    xj, xq, xm = 54, 104, 155                            # uniones de Q̄, Q y M̄3
    o += [gq, g3, g1, g2,
          s_linea((19.2, 18), (xj, 18)), s_punto(xj, 18),
          s_linea((xj, 18), (xj, q1[1]), q1), s_linea((xj, 18), (xj, q2[1]), q2),          # Q̄ → pines 13 y 12
          s_linea(sq, b1), s_punto(xq, sq[1]), s_linea((xq, sq[1]), (xq, a1[1]), a1),      # Q → pines 10 y 4
          s_linea((19.2, 65), a2), s_linea((19.2, 102), c2),                              # A → pin 5, P → pin 1
          s_linea(s3, (xm, s3[1])), s_punto(xm, s3[1]),
          s_linea((xm, s3[1]), (xm, b2[1]), b2), s_linea((xm, s3[1]), (xm, c1[1]), c1),    # M̄3 → pines 9 y 2
          pin_e(q1[0], q1[1], "13"), pin_e2(q2[0], q2[1], "12"), pin_s(sq, "11"),
          pin_e(a1[0], a1[1], "4"), pin_e2(a2[0], a2[1], "5"), pin_s(s3, "6"),
          pin_e(b1[0], b1[1], "10"), pin_e2(b2[0], b2[1], "9"), pin_s(s1, "8"),
          pin_e(c1[0], c1[1], "2"), pin_e2(c2[0], c2[1], "1"), pin_s(s2, "3"),
          nombre((xq + b1[0]) / 2, 14, "Q", "middle"),
          terminal_salida(s1, NM1_SVG, "pin 8 de U2"), terminal_salida(s2, NM2_SVG, "pin 3 de U2"),
          s_linea((xm, s3[1]), (s1[0] + 12, s3[1])), s_terminal(s1[0] + 15.2, s3[1]),
          s_txt(s1[0] + 22.2, s3[1] + 3, NM3_SVG, "sl", "start"), s_txt(s1[0] + 15.2, s3[1] + 16, "pin 6 de U2", "sv")]
    return svg("0 0 262 122", o, "esq")


def esquema_salidas():
    """M1, M2 y M3: tres inversores del 74LS04 (U3) a sus LEDs. T = Ē llega al LED T desde el paso 3."""
    o = []
    for y, nom, nota, pins, sal, a_led in ((14, NM1_SVG, "pin 8 de U2", ("13", "12"), "M1", "LED M1 · col. 39"),
                                           (46, NM2_SVG, "pin 3 de U2", ("1", "2"), "M2", "LED M2 · col. 41"),
                                           (78, NM3_SVG, "pin 6 de U2", ("3", "4"), "M3", "LED M3 · col. 43")):
        inv, s = no(76, y, "U3", pins, 19.2)
        o += [s_entrada(16, y, nom, "U"), s_txt(16, y + 13, nota, "sv", "middle"), inv,
              terminal_salida(s, sal, a_led, 40)]
    xt = 96.6 + 40 + 3.2
    o += [s_entrada(16, 110, NE_SVG, "U"), s_txt(16, 123, "pin 3 de U1", "sv", "middle"),
          s_linea((19.2, 110), (xt - 3.2, 110)), s_terminal(xt, 110), s_txt(xt + 7, 113, "T", "sl", "start"),
          s_txt(xt, 126, "LED T · col. 46 (paso 3)", "sv")]
    return svg("-4 0 262 130", o, "esq")


def flecha_der(x, y):
    return f'<path d="M{x - 5},{y - 3.5} L{x},{y} L{x - 5},{y + 3.5}" class="sw"/>'


def esquema_bloques():
    """El 1.2 como caja negra: tres entradas (interruptores) y cuatro salidas (motores y trituradora)."""
    o = ['<rect x="110" y="8" width="80" height="128" rx="7" class="blk"/>',
         s_txt(150, 60, "Control de", "sl"), s_txt(150, 73, "las bandas", "sl"),
         s_txt(150, 90, "una sola", "sv"), s_txt(150, 101, "banda a la vez", "sv")]
    for y, nom, nodo, nota in ((30, "A", "I1", "selector · int. 1"), (72, "B", "I2", "selector · int. 2"),
                               (114, "E", "I3", "encendido · int. 3")):
        o += [s_txt(9, y + 3.5, nom, "sn", "middle", NODE_INK[nodo]), s_linea((19, y), (110, y)), flecha_der(110, y),
              s_txt(21, y - 5, nota, "sv", "start")]
    for y, nom, nota in ((22, "M1", "motor banda 1"), (55, "M2", "motor banda 2"), (88, "M3", "motor banda 3"),
                         (121, "T", "trituradora")):
        o += [s_linea((190, y), (220, y)), flecha_der(220, y), s_txt(225, y + 3.5, nom, "sl", "start"),
              s_txt(225, y + 15, nota, "sv", "start")]
    return svg("0 0 300 144", o, "esq blq")


# ─────────────────────────────────────────────────────────────────────────────
# Lógica (las tablas y las ecuaciones salen de aquí)
# ─────────────────────────────────────────────────────────────────────────────
C3 = list(itertools.product((0, 1), repeat=3))


def alarma(s1, s2, s3):
    return s1 & (s2 | s3)


def bandas(e, a, b):
    """Salidas del 1.2. Con E = 0 (encendido cerrado), el número AB es la banda que surte (00 = ninguna)."""
    en = 1 - e
    return dict(M1=en & (1 - a) & b, M2=en & a & (1 - b), M3=en & a & b, T=en)


def senales_12(e, a, b):
    """Todas las señales del 1.2, como las dan las compuertas."""
    ne = nand(e, e)
    np_, nq = nand(ne, a), nand(ne, b)
    p, q = nand(np_, np_), nand(nq, nq)
    nm3 = nand(q, a)
    nm1, nm2 = nand(q, nm3), nand(p, nm3)
    return dict(NE=ne, NP=np_, P=p, NQ=nq, Q=q, NM3=nm3, NM1=nm1, NM2=nm2,
                M1=1 - nm1, M2=1 - nm2, M3=1 - nm3, T=ne)


def senales_11(s1, s2, s3):
    x, y = nand(s1, s2), nand(s1, s3)
    return dict(X=x, Y=y, AL=nand(x, y))


for _s1, _s2, _s3 in C3:
    assert senales_11(_s1, _s2, _s3)["AL"] == alarma(_s1, _s2, _s3)
for _e, _a, _b in C3:
    _s = senales_12(_e, _a, _b)
    assert all(_s[k] == v for k, v in bandas(_e, _a, _b).items())
    assert _s["P"] == (1 - _e) & _a and _s["Q"] == (1 - _e) & _b
    assert sum(_s[k] for k in ("M1", "M2", "M3")) <= 1                # nunca dos bandas a la vez


# ─────────────────────────────────────────────────────────────────────────────
# Tablas de verdad de cada paso
# ─────────────────────────────────────────────────────────────────────────────
def tabla_2():
    filas = [(s1, s2, s3, *(senales_11(s1, s2, s3)[k] for k in ("X", "Y", "AL"))) for s1, s2, s3 in C3]
    return tabla(["S1", "S2", "S3", "X" + pin_txt(11), "Y" + pin_txt(8), "AL." + pin_txt(6)], filas, 3, 5)


def tabla_3():
    filas = []
    for e, a, b in C3:
        s = senales_12(e, a, b)
        filas.append((e, a, b, s["NE"], s["NP"], s["P"], s["NQ"]))
    return tabla(["E", "A", "B", NE + pin_txt(3), NP + pin_txt(6), "P" + pin_txt(8), NQ + pin_txt(11)], filas, 3, 3,
                 clase="tv tv9")


def tabla_4():
    filas = []
    for e, a, b in C3:
        s = senales_12(e, a, b)
        filas.append((e, a, b, s["Q"], s["NM1"], s["NM2"], s["NM3"]))
    return tabla(["E", "A", "B", "Q" + pin_txt(11), NM1 + pin_txt(8), NM2 + pin_txt(3), NM3 + pin_txt(6)],
                 filas, 3, None, clase="tv tv9")


def tabla_5():
    th = "".join(f"<th>{t}</th>" for t in ("E", "A", "B", *SALIDAS_12, "Medido"))
    cuerpo = ""
    for e, a, b in C3:
        s = bandas(e, a, b)
        sep = ' class="sep"' if (e, a, b) == (1, 0, 0) else ""
        cuerpo += (f'<tr{sep}>' + "".join(f'<td class="e">{x}</td>' for x in (e, a, b))
                   + "".join(f'<td class="f">{led(s[k])} {s[k]}</td>' for k in SALIDAS_12)
                   + '<td class="m"></td></tr>')
    return f'<table class="tv tv9 sal4"><tr>{th}</tr>{cuerpo}</table>'


CIRCUITOS = {
    2: dict(esquema=esquema_alarma, tabla=tabla_2,
            expresion=f"ALARMA = {ov('X·Y')} = S1·S2 + S1·S3",
            explica=f"X = {ov('S1·S2')} y Y = {ov('S1·S3')}. Por De Morgan, la NAND de X y Y es S1·S2 + S1·S3: suena "
                    "si la banda 1 está atascada y además la 2 o la 3 (o las dos).",
            mide=f"ALARMA: roja en {c('I15')} (pin 6 de U1) · X: {c('B13')} (pin 11) · Y: {c('B16')} (pin 8); negra "
                 "en GND.",
            led="LED 1",
            nota="Solo se usan tres NAND de U1; U2 y U3 se quedan puestos, sin cables. Lo ya armado aparece en gris. "
                 "Antes de mover cables, apaga la fuente.",
            prueba="Con el interruptor 1 en ON (banda 1 sin atasco) el LED nunca enciende. Con el 1 en OFF, enciende "
                   "si el 2 o el 3 (o los dos) también están en OFF."),
    3: dict(esquema=esquema_habilitacion, tabla=tabla_3,
            expresion=f"{NE} = {ov('E·E')} · P = {ov(NP + '·' + NP)} = {NE}·A · {NQ} = {ov(NE + '·B')}",
            explica=f"Una NAND con sus dos entradas unidas es un inversor: así salen {NE} (pines 1, 2 → 3) y P (pines "
                    f"9, 10 → 8, que niega a {NP} = {neg(NE + '·A')}). Con el encendido cerrado (E = 0), P copia a A y "
                    f"{NQ} es lo contrario de B; con E = 1, P = 0 y {NQ} = 1.",
            mide=f"{NE}: roja en {c('I12')} (pin 3 de U1) · {NP}: {c('H15')} (pin 6) · P: {c('B16')} (pin 8) · "
                 f"{NQ}: {c('B13')} (pin 11); negra en GND.",
            led="LED T",
            nota="Sin los cables del 1.1 queda solo la base (en gris). Los cables 2 y 8 unen las dos entradas de una "
                 "NAND. Antes de mover cables, apaga la fuente.",
            prueba="Con E (interruptor 3) en ON el LED T enciende; en OFF, se apaga. Con E en ON, el pin 8 (P) vale lo "
                   "mismo que A y el pin 11 lo contrario de B."),
    4: dict(esquema=esquema_decodificador, tabla=tabla_4,
            expresion=f"{NM3} = {ov('Q·A')} · {NM1} = {ov('Q·' + NM3)} · {NM2} = {ov('P·' + NM3)}",
            explica=f"Q = {ov(NQ + '·' + NQ)} = {NE}·B. {NM3} vale 0 solo con E = 0, A = 1 y B = 1. Multiplicar por "
                    f"{NM3} quita ese caso: Q·{NM3} = {NE}·{NA}·B y P·{NM3} = {NE}·A·{NB}. Cada salida vale <b>0</b> "
                    "cuando su banda es la elegida; el paso 5 las invierte.",
            mide=f"{NM1}: roja en {c('B26')} (pin 8 de U2) · {NM2}: {c('I22')} (pin 3) · {NM3}: {c('J25')} (pin 6) · "
                 f"Q: {c('B23')} (pin 11); negra en GND. Todavía sin LEDs: se mide con el multímetro.",
            led=f"{NM1}, {NM2} y {NM3}",
            nota="El cable 5 lleva A del pin 5 de U1 al pin 5 de U2 y el 6 lleva P de U1 a U2. Lo ya armado aparece "
                 "en gris. Antes de mover cables, apaga la fuente.",
            prueba=f"Con E en ON, AB = 01 pone en 0 el pin 8 ({NM1}), AB = 10 el pin 3 ({NM2}) y AB = 11 el pin 6 "
                   f"({NM3}); los demás quedan en 1. Con E en OFF los tres quedan en 1."),
    5: dict(esquema=esquema_salidas, tabla=tabla_5,
            expresion=f"M1 = {ov(NM1)} · M2 = {ov(NM2)} · M3 = {ov(NM3)}",
            explica=f"Tres inversores del 74LS04 quitan la barra: M1 = {NE}·{NA}·B, M2 = {NE}·A·{NB} y M3 = "
                    f"{NE}·A·B. Enciende solo el LED de la banda elegida; el LED T (T = {NE}) ya estaba conectado "
                    "desde el paso 3.",
            mide=f"M1: roja en {c('C32')} (pin 12 de U3) · M2: {c('I31')} (pin 2) · M3: {c('I33')} (pin 4); negra en "
                 "GND.",
            led="LEDs",
            nota="Los cables naranja van de U3 a los LEDs M1, M2 y M3. Lo ya armado aparece en gris. Antes de mover "
                 "cables, apaga la fuente.",
            prueba="Con E en ON: con los interruptores 1 y 2 en ON (00) solo enciende T; 01, 10 y 11 encienden además "
                   "M1, M2 o M3. Nunca hay dos bandas encendidas. Con E en OFF todo se apaga."),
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


def karnaugh_12(k):
    # Filas E, columnas A B. Cada M tiene un solo 1 (columna 01, 10 u 11 de la fila E = 0); T, toda esa fila
    grupos = {"M1": (0, 1, 1, 1, "kg2"), "M2": (0, 1, 3, 1, "kg2"), "M3": (0, 1, 2, 1, "kg2"), "T": (0, 1, 0, 4, "kg1")}
    return svg_karnaugh([(0,), (1,)], GRAY, lambda fv, cv: bandas(fv[0], cv[0], cv[1])[k], "E", "A B", [grupos[k]])


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_BANDAS = """
.dgrid.d11 { grid-template-columns: 250px 268px 1fr; }
.dgrid.d12a { grid-template-columns: 300px 286px 1fr; }
.dgrid.d12b { grid-template-columns: 290px 1fr 270px; }
.cto3 { display: flex; flex-direction: column; gap: 3px; }
.cto3 svg.esq { width: 100%; height: auto; display: block; }
.cto3 .lbl, .km4g .lbl { font-size: 8.8px; font-weight: 700; color: #0f766e; letter-spacing: .04em;
                         text-transform: uppercase; }
.km4g { display: grid; grid-template-columns: 1fr 1fr; gap: 0 10px; }
.km4g .kmap { max-width: 150px; }
table.gates.g14 td { padding: 2.4px 4px; font-size: 10px; }
table.gates.g14 td.g { font-size: 9.6px; }
table.gates tr.sep td { border-top: 1.5px solid #8c959f; }
.eq.eq2 { font-size: 12.6px; line-height: 2.05; padding: 4px 9px 3px; margin: 4px 0; }
.eq.eq2 small { font-size: 9.4px; }
.kmap.km3 { max-width: 168px; }
.interp { font-size: 10.4px; line-height: 1.4; margin: 0 0 8px; color: #3d444d; }
.cita { font-size: 11.2px; line-height: 1.45; font-style: italic; color: #3d444d; margin: 0;
        border-left: 3px solid #8c959f; padding-left: 8px; }
ul.plan { margin: 0; padding-left: 15px; }
ul.plan li { font-size: 11px; line-height: 1.42; margin-bottom: 6px; }
svg.blq { max-width: 290px; margin: 0 auto; }
svg.blq .sl, svg.blq .sn { font-size: 10.5px; }
svg.blq .sv { font-size: 9.2px; }
.blk { fill: #f6f8fa; stroke: #57606a; stroke-width: 1.2; }
table.tvd.sel td { padding: 2.6px 3px; font-size: 11px; }
table.tv.sal4 td.f { white-space: nowrap; }
"""


def pie(pagina):
    return (f'<footer><span>Práctica 3 · Circuitos combinacionales con NAND · bandas transportadoras · diseño y armado '
            f'en protoboard</span><span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def fila_var(v, nodo, que, val):
    estilo = (f'style="background:{NODE_FILL[nodo]};color:{NODE_INK[nodo]};border-color:{NODE_INK[nodo]}"'
              if nodo else 'style="background:#fde2e1;color:#a51d1d;border-color:#a51d1d"')
    return f'<tr><td class="v"><span class="np2" {estilo}>{v}</span></td><td>{que}<br>{val}</td></tr>'


def pagina_intro():
    material = [("1", "Protoboard", "de 47 columnas o más"),
                ("2", "CI 7400 (U1, U2)", "4 NAND de 2 entradas cada uno (74LS00)"),
                ("1", "CI 74LS04 (U3)", "SN74LS04N: 6 inversores (NOT), para el 1.2"),
                ("1", "Minidip de 4 interruptores", "entradas: se usan del 1 al 3"),
                ("3", "Resistencias de 10 kΩ", "café-negro-naranja: una por interruptor"),
                ("4", "Resistencias de 330 Ω", "naranja-naranja-café: una por LED"),
                ("4", "LEDs", "alarma (1.1) · M1, M2, M3 y T (1.2)"),
                ("1", "Fuente de 5 V", "y multímetro (en V⎓)"),
                ("≈ 32", "Cables", "rojo +5 V · negro GND · un color por interruptor · amarillo entre "
                                   "compuertas · naranja a los LEDs")]
    filas_mat = "".join(f'<tr><td class="q">{q}</td><td><b>{a}</b></td><td>{b}</td></tr>' for q, a, b in material)
    resumen = [
        ("1.1", "Alarma de atasco", "S1 (1) · S2 (2) · S3 (3)", "U1: 3 NAND", "LED 1",
         "ALARMA = S1·S2 + S1·S3"),
        ("1.2", "Una sola banda a la vez", "A (1) · B (2) · E (3)", "U1, U2: 8 NAND · U3: 3 NOT", "M1, M2, M3 y T",
         f"M1 = {NE}·{NA}·B · M2 = {NE}·A·{NB} · M3 = {NE}·A·B · T = {NE}"),
    ]
    filas_res = "".join(f"<tr><td><b>{p}</b></td><td>{q}</td><td>{g}</td><td>{k}</td><td>{l_}</td>"
                        f"<td class='x'>{e}</td></tr>" for p, q, g, k, l_, e in resumen)
    return f"""
<section class="page">
  <div class="kicker">Electrónica digital · Práctica 3</div>
  <h1 style="font-size:26px">Circuitos combinacionales con NAND · bandas transportadoras</h1>
  <p class="lead">Una planta de reciclaje tiene 3 bandas que surten material a una trituradora. 1.1: alarma si se
  atasca la banda 1 junto con otra. 1.2: el circuito <b>controla las bandas</b>; un selector de 2 bits elige la única
  banda que alimenta a la trituradora, con el encendido cerrado. El 1.1 usa tres NAND de un <b>7400</b>; el 1.2, ocho
  NAND (dos 7400) y tres inversores de un <b>SN74LS04N</b>. Diseño en las páginas 2 a 4; armado desde la 5, sobre la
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
      <th>Salidas (LED)</th><th>Ecuaciones</th></tr>{filas_res}</table>
    <p class="ord" style="margin-top:8px"><b>Antes de encender:</b> arma todo con la fuente apagada · U1 y U2 son
      7400 y U3 es el 74LS04, los tres con la muesca a la izquierda · revisa los pines 14 (+5 V) y 7 (GND) · la fuente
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
        <div><b>Pág. 3</b> Planteamiento 1.2</div>
        <div><b>Pág. 4</b> Diseño 1.2 con NAND</div>
        <div><b>Pág. 5</b> Paso 1 · base</div>
        <div><b>Pág. 6</b> 1.1 · alarma (LED 1)</div>
        <div><b>Pág. 7</b> 1.2 · encendido (LED T)</div>
        <div><b>Pág. 8</b> 1.2 · una sola banda</div>
        <div><b>Pág. 9</b> 1.2 · motores M1 a M3</div>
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
                 ("ALARMA", None, "salida (LED 1)", "<b>1</b> = suena (LED encendido)")]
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


QUE_PASA = {(0, 0, 0): "solo la trituradora", (0, 0, 1): "surte la banda 1", (0, 1, 0): "surte la banda 2",
            (0, 1, 1): "surte la banda 3"}


def pagina_planteamiento_12():
    filas_tv = ""
    for e, a, b in C3:
        s = bandas(e, a, b)
        sep = ' class="sep"' if (e, a, b) == (1, 0, 0) else ""
        celdas = "".join(f'<td class="f{" uno" if s[k] else ""}">{s[k]}</td>' for k in SALIDAS_12)
        filas_tv += (f'<tr{sep}><td class="e">{e}</td><td class="e">{a}</td><td class="e">{b}</td>{celdas}'
                     f'<td class="m">{QUE_PASA.get((e, a, b), "todo apagado")}</td></tr>')
    variables = [("A", "I1", "selector, bit de más peso (interruptor 1)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("B", "I2", "selector, bit de menos peso (interruptor 2)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("E", "I3", "encendido (interruptor 3)", "<b>0</b> = cerrado (ON) · <b>1</b> = abierto (OFF)"),
                 ("M1", None, "motor de la banda 1 (LED M1)", "<b>1</b> = la banda 1 surte material"),
                 ("M2", None, "motor de la banda 2 (LED M2)", "<b>1</b> = la banda 2 surte material"),
                 ("M3", None, "motor de la banda 3 (LED M3)", "<b>1</b> = la banda 3 surte material"),
                 ("T", None, "trituradora (LED T)", "<b>1</b> = funciona")]
    filas_v = "".join(fila_var(*v) for v in variables)
    banda = {(0, 0): "ninguna", (0, 1): "banda 1", (1, 0): "banda 2", (1, 1): "banda 3"}
    filas_sel = "".join(f'<tr><td class="e">{a} {b}</td><td>{"OFF" if a else "ON"}</td><td>{"OFF" if b else "ON"}</td>'
                        f'<td>{banda[(a, b)]}</td></tr>' for a, b in banda)
    mapas = "".join(f'<div><div class="lbl">{k}</div>{karnaugh_12(k)}</div>' for k in SALIDAS_12)
    return f"""
<section class="page">
  {encabezado("Problema 1.2 · planteamiento", "Trituradora: una sola banda a la vez",
              '<span class="chip">Entradas: A, B y E</span><span class="chip">Salidas: M1, M2, M3 y T</span>'
              '<span class="chip k">3 entradas · 4 salidas</span>')}
  <div class="dgrid d12a">
    <div class="dcol">
      <div class="card">
        <h2>El enunciado</h2>
        <p class="cita">«Una planta de reciclaje tiene 3 bandas transportadoras que surten de material a una máquina
          trituradora. Se desea alimentar a la máquina trituradora con una sola de las 3 bandas cada vez, siempre y
          cuando el interruptor de encendido esté cerrado.»</p>
      </div>
      <div class="card">
        <h2>1 · Cómo se plantea</h2>
        <ul class="plan">
          <li><b>Qué hace el circuito.</b> Decide qué banda <b>alimenta</b> a la trituradora. Por eso las bandas (sus
            motores M1, M2 y M3) y la trituradora (T) son <b>salidas</b>: el circuito las enciende; no son
            sensores.</li>
          <li><b>Quién decide.</b> El operador, con interruptores: el de <b>encendido</b> (E) y un <b>selector</b>
            que dice qué banda debe surtir.</li>
          <li><b>Una sola banda.</b> Hay 4 casos (banda 1, 2, 3 o ninguna), así que bastan 2 bits: A y B. El número
            AB en binario es la banda: 01 = 1, 10 = 2, 11 = 3 y 00 = ninguna.</li>
          <li><b>Encendido.</b> Con el interruptor abierto todo queda apagado. Cerrado, la trituradora funciona y
            solo la banda elegida le manda material.</li>
        </ul>
      </div>
      <div class="callout c2"><b class="t">¿Por qué un selector y no un interruptor por banda?</b>
        Con un interruptor por banda se podrían pedir dos o tres bandas a la vez, y el enunciado no dice cuál debe
        surtir. Con el selector, cada combinación nombra <b>una sola</b> banda: «una sola de las 3 bandas cada vez»
        se cumple siempre, por construcción.</div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>2 · Entradas y salidas</h2>
        {esquema_bloques()}
      </div>
      <div class="card">
        <h2>3 · Variables</h2>
        <table class="vars">{filas_v}</table>
      </div>
      <div class="card">
        <h2>El selector en el minidip</h2>
        <table class="tvd sel"><tr><th>A B</th><th>Interruptor 1</th><th>Interruptor 2</th><th>Banda</th></tr>
          {filas_sel}</table>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>4 · Tabla de verdad</h2>
        <table class="tvd"><tr><th>E</th><th>A</th><th>B</th><th>M1</th><th>M2</th><th>M3</th><th>T</th>
          <th style="text-align:left">Qué pasa</th></tr>{filas_tv}</table>
      </div>
      <div class="card">
        <h2>5 · Mapas de Karnaugh y ecuaciones</h2>
        <div class="km4g">{mapas}</div>
        <div class="eq eq2">M1 = {NE}·{NA}·B · M2 = {NE}·A·{NB}<br>M3 = {NE}·A·B · T = {NE}</div>
        <p class="t">Cada M tiene un solo 1: su ecuación es ese producto y no se simplifica. En T, los cuatro 1 de la
          fila E = 0 forman un grupo: T = {NE}.</p>
      </div>
      <div class="callout c2"><b class="t">¿Por qué con E = 0?</b>
        Con el circuito de entrada de la hoja (10 kΩ a +5 V e interruptor a tierra), un interruptor <b>cerrado</b>
        pone la entrada en <b>0</b>. Por eso el encendido cerrado es E = 0 y en las ecuaciones aparece {NE}.</div>
    </div>
  </div>
  {pie(3)}
</section>"""


def tabla_comprobacion_12():
    cab = "".join(f"<th>{t}</th>" for t in ("E", "A", "B", "P", "Q", NM1, NM2, NM3, "M1", "M2", "M3"))
    filas = ""
    for e, a, b in C3:
        s = senales_12(e, a, b)
        sep = ' class="sep"' if (e, a, b) == (1, 0, 0) else ""
        filas += (f'<tr{sep}>' + "".join(f'<td class="e">{x}</td>' for x in (e, a, b))
                  + "".join(f'<td class="i">{s[k]}</td>' for k in ("P", "Q", "NM1", "NM2", "NM3"))
                  + "".join(f'<td class="f{" uno" if s[k] else ""}">{s[k]}</td>' for k in ("M1", "M2", "M3"))
                  + "</tr>")
    return f'<table class="tvd cmp"><tr>{cab}</tr>{filas}</table>'


def pagina_diseno_12():
    puertas = [("U1·1", f"{NE} = {neg('E·E')}", "1, 2 → 3"), ("U1·2", f"{NP} = {neg(NE + '·A')}", "4, 5 → 6"),
               ("U1·3", f"P = {neg(NP + '·' + NP)}", "9, 10 → 8"), ("U1·4", f"{NQ} = {neg(NE + '·B')}", "12, 13 → 11"),
               ("U2·4", f"Q = {neg(NQ + '·' + NQ)}", "13, 12 → 11"), ("U2·2", f"{NM3} = {neg('Q·A')}", "4, 5 → 6"),
               ("U2·3", f"{NM1} = {neg('Q·' + NM3)}", "10, 9 → 8"), ("U2·1", f"{NM2} = {neg('P·' + NM3)}", "2, 1 → 3"),
               ("U3·6", f"M1 = {neg(NM1)} (inv.)", "13 → 12"), ("U3·1", f"M2 = {neg(NM2)} (inv.)", "1 → 2"),
               ("U3·2", f"M3 = {neg(NM3)} (inv.)", "3 → 4")]
    filas_g = "".join(f'<tr{" class=sep" if i in (4, 8) else ""}><td class="g">{g}</td><td>{f}</td>'
                      f'<td>{p}</td></tr>' for i, (g, f, p) in enumerate(puertas))
    cto = "".join(f'<div><div class="lbl">{t}</div>{f()}</div>' for t, f in (
        ("a · encendido y habilitación (U1) · paso 3", esquema_habilitacion),
        ("b · una sola banda (U2) · paso 4", esquema_decodificador),
        ("c · motores y LEDs (U3) · paso 5", esquema_salidas)))
    return f"""
<section class="page">
  {encabezado("Problema 1.2 · diseño con NAND", "Una sola banda con 8 NAND y 3 inversores",
              '<span class="chip">U1 y U2: 7400</span><span class="chip">U3: 74LS04</span>'
              f'<span class="chip k">P = {NE}·A · Q = {NE}·B</span>')}
  <div class="dgrid d12b">
    <div class="dcol">
      <div class="card">
        <h2>6 · Factorización (NAND de 2 entradas)</h2>
        <p class="t">El 7400 solo tiene NAND de 2 entradas y cada M es un producto de 3 variables. Se arma en dos
          niveles, con dos productos que se reutilizan:</p>
        <div class="eq eq2"><div>P = {NE}·A · Q = {NE}·B</div><div>M3 = {NE}·A·B = Q·A</div>
          <div>M1 = Q·{NM3} = {NE}·{NA}·B</div><div>M2 = P·{NM3} = {NE}·A·{NB}</div></div>
        <p class="t">¿Por qué? {NM3} = {neg(NE + '·A·B')} = E + {NA} + {NB}, así que Q·{NM3} = {NE}·B·(E + {NA} +
          {NB}) = {NE}·{NA}·B, porque {NE}·E = 0 y B·{NB} = 0. Igual, P·{NM3} = {NE}·A·{NB}. Así no hace falta
          negar A ni B.</p>
      </div>
      <div class="card">
        <h2>7 · Doble complemento y De Morgan</h2>
        <div class="eq eq2">
          <div>{NE} = {ov('E·E')} <small>(NAND con las entradas unidas)</small></div>
          <div>P = {ov(ov(NE + '·A'))} = {ov(NP + '·' + NP)} <small>(2 NAND)</small></div>
          <div>Q = {ov(ov(NE + '·B'))} = {ov(NQ + '·' + NQ)} <small>(2 NAND)</small></div>
          <div>{NM3} = {ov('Q·A')} · {NM1} = {ov('Q·' + NM3)} <small>(2 NAND)</small></div>
          <div>{NM2} = {ov('P·' + NM3)} <small>(1 NAND)</small></div>
          <div>M1 = {ov(NM1)} · M2 = {ov(NM2)} · M3 = {ov(NM3)} <small>(3 inversores)</small></div>
        </div>
        <p class="t">8 NAND (U1 y U2) y 3 inversores del 74LS04 (U3); T = {NE} sale del pin 3 de U1. Solo con NAND,
          cada inversor sería una NAND con las entradas unidas: 11 NAND (tres 7400).</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>8 · Circuito (chip · pines)</h2>
        <div class="cto3">{cto}</div>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates g14"><tr><th>Comp.</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
      </div>
      <div class="card">
        <h2>Comprobación con las compuertas</h2>
        {tabla_comprobacion_12()}
        <p class="t" style="margin-top:6px">M1, M2 y M3 dan la tabla de verdad en las 8 combinaciones, y nunca hay
          dos en 1.</p>
      </div>
    </div>
  </div>
  {pie(4)}
</section>"""


def pagina_paso1(pagina):
    paso = PASOS[0]
    filas = [
        ("Fuente", "roja en el riel rojo de arriba", "5.0 V"),
        ("Interruptor 1 a 3", f"roja en {c('C3')}, {c('C4')} o {c('C5')}", "OFF: 5 V · ON: 0 V"),
        ("U1 (aún sin chip)", f"roja en {c('B10')} (pin 14), negra en {c('I16')} (pin 7)", "5.0 V"),
        ("U2 (aún sin chip)", f"roja en {c('B20')} (pin 14), negra en {c('I26')} (pin 7)", "5.0 V"),
        ("U3 (aún sin chip)", f"roja en {c('B30')} (pin 14), negra en {c('I36')} (pin 7)", "5.0 V"),
        ("Cada LED", f"cable de prueba del riel rojo de arriba a {c('B39')}, {c('B41')}, {c('B43')} o {c('B46')}",
         "enciende"),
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
      <p class="mide">Interruptores: <b>1</b> = S1 o A · <b>2</b> = S2 o B · <b>3</b> = S3 o E (el 4 no se
        usa).</p>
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
    clase = "bottom pc p4" if paso["grupo"] == "tritu" else "bottom pc"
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
    for e, a, b in C3:
        s = bandas(e, a, b)
        sep = ' class="sep"' if (e, a, b) == (1, 0, 0) else ""
        filas_t += (f'<tr{sep}><td class="e">{e}</td><td class="e">{a}</td><td class="e">{b}</td>'
                    + "".join(f'<td>{led(s[k])} <b>{s[k]}</b></td>' for k in SALIDAS_12) + '<td class="m"></td></tr>')
    niveles = [("Entrada con el interruptor en OFF (1)", "≥ 2 V (≈ 4 a 5 V)"),
               ("Entrada con el interruptor en ON (0)", "≤ 0.8 V (≈ 0 V)"),
               ("Salida en 1 (LED encendido)", "≥ 2.4 V (≈ 3 a 3.5 V)"),
               ("Salida en 0 (LED apagado)", "≤ 0.4 V (≈ 0.1 a 0.3 V)")]
    filas_niv = "".join(f'<tr><td>{a}</td><td class="esp">{b}</td><td class="m"></td></tr>' for a, b in niveles)
    demo = [((1, 1, 1), "encendido abierto: todo apagado aunque el selector pida la banda 3"),
            ((0, 0, 0), "encendido cerrado y selector en 00: solo la trituradora"),
            ((0, 0, 1), "selector en 01: surte la banda 1"),
            ((0, 1, 0), "selector en 10: surte la banda 2"),
            ((0, 1, 1), "selector en 11: surte la banda 3")]
    filas_demo = ""
    for (e, a, b), que in demo:
        s = bandas(e, a, b)
        filas_demo += ("<tr>" + "".join(f'<td><b>{x}</b></td>' for x in (e, a, b))
                       + "".join(f'<td>{led(s[k])}</td>' for k in SALIDAS_12) + f'<td class="q">{que}</td></tr>')
    return f"""
<section class="page">
  {encabezado("Para el reporte", "Tablas completas, fallas y niveles lógicos",
              '<span class="chip">1.1 y 1.2: interruptores 1 a 3</span><span class="chip">LED encendido = 1</span>'
              '<span class="chip k">0 = ON · 1 = OFF</span>')}
  <div class="grid-r">
    <div class="dcol">
      <div class="panel">
        <h2>1.1 · Alarma: las 8 combinaciones</h2>
        <table class="tv"><tr><th>S1</th><th>S2</th><th>S3</th><th>ALARMA</th><th>Medido</th></tr>{filas_a}</table>
        <p class="mide">Suena solo con el interruptor 1 en OFF y el 2 o el 3 (o los dos) también en OFF.</p>
      </div>
      <div class="panel">
        <h2>Demostración rápida del 1.2</h2>
        <table class="demo"><tr><th>E</th><th>A</th><th>B</th><th>M1</th><th>M2</th><th>M3</th><th>T</th>
          <th style="text-align:left">Qué muestra</th></tr>{filas_demo}</table>
      </div>
    </div>
    <div class="dcol">
      <div class="panel">
        <h2>1.2 · Bandas: las 8 combinaciones</h2>
        <table class="tv"><tr><th>E</th><th>A</th><th>B</th><th>M1</th><th>M2</th><th>M3</th><th>T</th>
          <th>Medido</th></tr>{filas_t}</table>
        <p class="mide">Con E = 1 (interruptor 3 en OFF, abierto) todo queda apagado. Nunca encienden dos bandas.</p>
      </div>
      <div class="panel">
        <h2>Niveles lógicos medidos (TTL)</h2>
        <table class="ver"><tr><th>Qué mides</th><th>TTL pide (típico)</th><th>Medido</th></tr>{filas_niv}</table>
        <p class="mide">Con un LED conectado, un 1 en la salida baja a unos 3 V; es normal.</p>
      </div>
    </div>
    <div class="panel">
      <h2>Si algo no funciona</h2>
      <ul class="reglas">
        <li><b>Ningún LED enciende:</b> mide la fuente (5 V entre el riel rojo de arriba y el azul de abajo) y revisa
          los cables de los pines 14 y 7 de cada chip.</li>
        <li><b>Un chip se calienta:</b> apaga la fuente; el chip está al revés (revisa la muesca), tiene el +5 V y
          la GND cambiados o el 74LS04 está en el lugar de un 7400 (va en U3, con el pin 1 en F30).</li>
        <li><b>Un LED nunca enciende:</b> está al revés (la pata larga va hacia la resistencia) o no le llega su
          cable naranja.</li>
        <li><b>Una salida no cambia con una entrada:</b> falta el cable de esa entrada; en TTL una entrada al aire
          (sin cable) vale 1.</li>
        <li><b>La alarma suena con el interruptor 1 en ON:</b> revisa los cables 1 y 2 del paso 2, que llevan S1 a
          los pines 12 y 10 de U1.</li>
        <li><b>Encienden dos bandas a la vez:</b> mide {NM3} (pin 6 de U2): debe valer 0 solo con E = 0 y AB = 11.
          Si no, revisa los cables 4, 5 y 7 del paso 4.</li>
        <li><b>Una banda enciende con E en OFF:</b> revisa los cables 1 y 2 del paso 3 (E a los pines 1 y 2 de U1) y
          que {NE} (pin 3) llegue a los pines 4 y 12.</li>
        <li><b>Enciende otra banda:</b> el número es AB, con A en el interruptor 1 (bit de más peso), y OFF = 1.</li>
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
    paginas = [pagina_intro(), pagina_diseno_11(), pagina_planteamiento_12(), pagina_diseno_12(), pagina_paso1(5)]
    paginas += [pagina_circuito(paso, paso["num"] + 4) for paso in PASOS[1:]]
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
