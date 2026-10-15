#!/usr/bin/env python3
"""Genera «protoboard_combinacionales_nand.pdf».

Práctica 2 de Electrónica Digital: circuitos combinacionales hechos solo
con compuertas NAND (dos 7400). Tiene el diseño de los dos problemas del
procedimiento (1.1 sumador de dos números de un bit y 1.2 alarma que
elige entre dos sensores de nivel y que necesita un interruptor de
habilitación cerrado) y su armado en el protoboard, paso a paso.

Los dos circuitos usan la misma base (minidip con sus 10 kΩ, tres LEDs
con 330 Ω y los dos 7400 alimentados); de uno a otro solo se cambian los
cables de colores.

Reutiliza el dibujo del protoboard y de las piezas de
generar_pdf_protoboard.py y generar_pdf_compuertas.py.

Uso:
    python3 generar_pdf_nand.py          # escribe el PDF en ../
    python3 generar_pdf_nand.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import subprocess
import tempfile
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_protoboard import (
    FL, NODE_FILL, NODE_INK, NODE_TXT, RAIL_Y, ROW_Y, WIRE, bw, c, hx, ruta_riel, s_diodo_v, s_linea, s_punto,
    s_res_h, s_terminal, s_txt, svg, svg_badge, svg_etiquetas_rieles, svg_explicacion, svg_protoboard)
from generar_pdf_compuertas import (
    CSS_EXTRA, badge_auto, dibujar, g_nand, led, nand, r, r2, recto, s_flechas, s_pin, sobre_ci, svg_7400)

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_combinacionales_nand.pdf"
TOTAL_PAGINAS = 9

NCOL = 40                                   # columnas dibujadas
W = bw(NCOL)
DIP_COL = 3                                 # minidip: interruptores 1 a 4 en las columnas 3 a 6
U1, U2 = 11, 22                             # columna del pin 1 de cada 7400
LED_COL = {"C": 32, "S": 34, "AL": 38}      # columna de cada LED (y de su resistor de 330 Ω)

WIRE["cafe"] = ("#94612f", "#5e3a17")
# Colores por interruptor: 1 verde, 2 azul, 3 morado, 4 café
NODE_FILL.update({"I1": "#c8eccd", "I2": "#cfe0fb", "I3": "#e3d1f6", "I4": "#eedfcd"})
NODE_INK.update({"I1": "#1b7534", "I2": "#1b4fa8", "I3": "#6b3aa3", "I4": "#6e4520", "M": "#3d444d"})
NODE_TXT.update({"I1": "1", "I2": "2", "I3": "3", "I4": "4"})
NOMBRE_COLOR = {"rojo": "rojo", "negro": "negro", "verde": "verde", "azul": "azul", "morado": "morado",
                "cafe": "café", "amarillo": "amarillo", "naranja": "naranja"}

# Qué es cada interruptor en cada problema
ENTRADAS = {"suma": {1: "A", 2: "B"},
            "alarma": {1: "H", 2: "SEL", 3: "N1", 4: "N2"}}


# ─────────────────────────────────────────────────────────────────────────────
# Notación
# ─────────────────────────────────────────────────────────────────────────────
def ov(x):
    """Barra de negación. Si x ya tiene barras, la nueva va un nivel más arriba (ov, ov2, ov3)."""
    nivel = "ov3" if 'class="ov2"' in x else "ov2" if 'class="ov"' in x else "ov"
    return f'<span class="{nivel}">{x}</span>'


NA, NB, NH, NSEL = ov("A"), ov("B"), ov("H"), ov("SEL")


def cable(color, senal=""):
    txt = f"Cable {NOMBRE_COLOR[color]}" + (f" ({senal})" if senal else "")
    return f'<span class="sw-{color}"></span>{txt}'


# ─────────────────────────────────────────────────────────────────────────────
# Pasos del armado. «grupo»: base (los dos problemas), suma (1.1) o alarma (1.2)
# ─────────────────────────────────────────────────────────────────────────────
BASE = dict(
    num=1, grupo="base", kicker="Paso 1 · base para los dos problemas",
    titulo="Entradas, LEDs y alimentación de los chips",
    chips=["Minidip + 4 × 10 kΩ", "3 × (330 Ω + LED)", "U1 y U2 con +5 V y GND"],
    items=[
        dict(t="fuente", n=1, badge=(-106, 68)),
        dict(t="dip", k=DIP_COL, n=2, badge=(hx(2) - 1, 101)),
        dict(t="res", valor="10 kΩ", pos=[(c_, RAIL_Y["T+"], ROW_Y["A"]) for c_ in (3, 4, 5, 6)], n=3,
             badge=(hx(7) + 3, 25)),
        dict(t="cable", color="negro", ruta=ruta_riel("J3", "B-", 1), n=4, badge=(hx(8) + 1, 176)),
        dict(t="cable", color="negro", ruta=ruta_riel("J4", "B-", 1)),
        dict(t="cable", color="negro", ruta=ruta_riel("J5", "B-", 1)),
        dict(t="cable", color="negro", ruta=ruta_riel("J6", "B-", 1)),
        dict(t="res", valor="330 Ω", pos=[(c_, ROW_Y["D"], ROW_Y["G"]) for c_ in LED_COL.values()], n=5,
             badge=(hx(36), 101)),
        dict(t="led", cols=list(LED_COL.values()), n=6, badge=(hx(36), 174)),
        dict(t="cable", color="rojo", ruta=ruta_riel("A11", "T+", -1), n=7, badge=(hx(11) + 5, 25)),
        dict(t="cable", color="rojo", ruta=ruta_riel("A22", "T+", -1)),
        dict(t="cable", color="negro", ruta=ruta_riel("J17", "B-", 1), n=8, badge=(hx(19) + 1, 176)),
        dict(t="cable", color="negro", ruta=ruta_riel("J28", "B-", 1)),
        dict(t="ci", k=U1, nombre="U1", n=9, badge=(hx(U1) - 9, 101)),
        dict(t="ci", k=U2, nombre="U2"),
    ],
    pasos=[
        (1, "Fuente 5 V", f"<b>apagada</b>; terminal + {FL} riel rojo de arriba, terminal − {FL} riel azul de "
                          "abajo (GND)"),
        (2, "Minidip", f"patas en {c('E3')}–{c('E6')} y {c('F3')}–{c('F6')} (cruza el canal), con "
                       "<b>ON hacia arriba</b>"),
        (3, "4 × 10 kΩ", f"de pie: del riel rojo de arriba a {c('A3')}, {c('A4')}, {c('A5')} y {c('A6')}"),
        (4, cable("negro") + " × 4", f"{c('J3')}, {c('J4')}, {c('J5')} y {c('J6')} {FL} riel azul de abajo"),
        (5, "3 × 330 Ω", f"{c('D32')}–{c('G32')}, {c('D34')}–{c('G34')} y {c('D38')}–{c('G38')} "
                         "(cruzan el canal)"),
        (6, "3 LEDs", f"pata larga (ánodo) en {c('J32')}, {c('J34')} y {c('J38')}; pata corta (lado plano) en "
                      "el riel azul de abajo"),
        (7, cable("rojo") + " × 2", f"{c('A11')} y {c('A22')} {FL} riel rojo de arriba (pines 14: +5 V)"),
        (8, cable("negro") + " × 2", f"{c('J17')} y {c('J28')} {FL} riel azul de abajo (pines 7: GND)"),
        (9, "U1 y U2 · 7400", f"<b>después de verificar</b> y con la fuente apagada; muesca a la izquierda: "
                              f"pin 1 de U1 en {c('F11')} y de U2 en {c('F22')}"),
    ],
)

PASOS = [
    BASE,
    dict(
        num=2, grupo="suma", kicker="Problema 1.1 · paso 2 · U1 completo y U2, compuerta 3",
        titulo=f"Suma: S = {NA}·B + A·{NB}",
        chips=["U1: 1, 2 → 3 · 4, 5 → 6 · 12, 13 → 11 · 9, 10 → 8", "U2: 9, 10 → 8", "Salida en el LED S"],
        items=[
            dict(t="cable", color="verde", ruta=r2("D3", "I11", 81, 27, 141), n=1, badge=(27, 101)),
            dict(t="cable", color="verde", ruta=recto("G11", "G12"), n=2, badge=(hx(11) + 5, 121)),
            dict(t="cable", color="verde", ruta=r("B3", "B15", 51), n=3, badge=(hx(9), 51)),
            dict(t="cable", color="azul", ruta=r("C4", "C12", 61), n=4, badge=(hx(9), 61)),
            dict(t="cable", color="azul", ruta=r2("D4", "H14", 81, 97, 131), n=5, badge=(97, 101)),
            dict(t="cable", color="azul", ruta=recto("G14", "G15"), n=6, badge=(hx(14) + 5, 131.5)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G13", "D13"), n=7, badge=(hx(13) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G16", "D16"), n=8, badge=(hx(16) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=r("C14", "C26", 61), n=9, badge=(hx(20), 61)),
            dict(t="cable", color="amarillo", ruta=r("C17", "C27", 71), n=10, badge=(hx(22), 71)),
            dict(t="cable", color="naranja", ruta=r("B28", "B34", 51), n=11, badge=(hx(31), 51)),
        ],
        pasos=[
            (1, cable("verde", "A"), f"{c('D3')} {FL} {c('I11')} (pin 1 de U1), rodeando el minidip"),
            (2, cable("verde", "A"), f"{c('G11')} {FL} {c('G12')} (une los pines 1 y 2)"),
            (3, cable("verde", "A"), f"{c('B3')} {FL} {c('B15')} (pin 10 de U1)"),
            (4, cable("azul", "B"), f"{c('C4')} {FL} {c('C12')} (pin 13 de U1)"),
            (5, cable("azul", "B"), f"{c('D4')} {FL} {c('H14')} (pin 4 de U1)"),
            (6, cable("azul", "B"), f"{c('G14')} {FL} {c('G15')} (une los pines 4 y 5)"),
            (7, cable("amarillo"), f"{c('G13')} (pin 3 = {NA}) {FL} {c('D13')} (pin 12), sobre el chip"),
            (8, cable("amarillo"), f"{c('G16')} (pin 6 = {NB}) {FL} {c('D16')} (pin 9), sobre el chip"),
            (9, cable("amarillo"), f"{c('C14')} (pin 11 de U1 = X) {FL} {c('C26')} (pin 10 de U2)"),
            (10, cable("amarillo"), f"{c('C17')} (pin 8 de U1 = Y) {FL} {c('C27')} (pin 9 de U2)"),
            (11, cable("naranja"), f"{c('B28')} (pin 8 de U2 = S) {FL} {c('B34')} (LED S)"),
        ],
    ),
    dict(
        num=3, grupo="suma", kicker="Problema 1.1 · paso 3 · U2, compuertas 1 y 4",
        titulo="Acarreo: C = A·B",
        chips=["U2: 1, 2 → 3 y 12, 13 → 11", "Salida en el LED C", "LEDs C S = A + B"],
        items=[
            dict(t="cable", color="verde", ruta=r("I12", "I22", 151), n=1, badge=(hx(14) + 5, 151)),
            dict(t="cable", color="azul", ruta=r("H15", "H23", 141), n=2, badge=(hx(20) + 5, 141)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G24", "D24"), n=3, badge=(hx(24) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=recto("A23", "A24"), n=4, badge=(hx(23) + 5, 40)),
            dict(t="cable", color="naranja", ruta=r("A25", "A32", 40), n=5, badge=(hx(29), 40)),
        ],
        pasos=[
            (1, cable("verde", "A"), f"{c('I12')} {FL} {c('I22')} (pin 1 de U2)"),
            (2, cable("azul", "B"), f"{c('H15')} {FL} {c('H23')} (pin 2 de U2)"),
            (3, cable("amarillo"), f"{c('G24')} (pin 3 = Z) {FL} {c('D24')} (pin 12), sobre el chip"),
            (4, cable("amarillo"), f"{c('A23')} {FL} {c('A24')} (une los pines 13 y 12)"),
            (5, cable("naranja"), f"{c('A25')} (pin 11 de U2 = C) {FL} {c('A32')} (LED C)"),
        ],
    ),
    dict(
        num=4, grupo="alarma", kicker="Problema 1.2 · paso 4 · U1 completo",
        titulo=f"Selector de sensor: M = {NSEL}·N1 + SEL·N2",
        chips=["Primero quita los cables del 1.1", "U1: 1, 2 → 3 · 12, 13 → 11 · 4, 5 → 6 · 9, 10 → 8",
               "M en el pin 8 de U1"],
        items=[
            dict(t="cable", color="azul", ruta=r2("C4", "G11", 71, 107, 121), n=1, badge=(107, 101)),
            dict(t="cable", color="azul", ruta=recto("H11", "H12"), n=2, badge=(hx(11) + 5, 141)),
            dict(t="cable", color="azul", ruta=r("I12", "I14", 141), n=3, badge=(hx(14) + 5, 151)),
            dict(t="cable", color="morado", ruta=r("C5", "C12", 61), n=4, badge=(hx(9), 61)),
            dict(t="cable", color="cafe", ruta=r2("D6", "H15", 81, 97, 131), n=5, badge=(86, 81)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G13", "D13"), n=6, badge=(hx(13) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G16", "D16"), n=7, badge=(hx(16) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=recto("C14", "C15"), n=8, badge=(hx(14) + 5, 57)),
        ],
        pasos=[
            (0, "Antes", "quita <b>todos</b> los cables de colores del 1.1; deja lo del paso 1"),
            (1, cable("azul", "SEL"), f"{c('C4')} {FL} {c('G11')} (pin 1 de U1)"),
            (2, cable("azul", "SEL"), f"{c('H11')} {FL} {c('H12')} (une los pines 1 y 2)"),
            (3, cable("azul", "SEL"), f"{c('I12')} {FL} {c('I14')} (pin 4 de U1)"),
            (4, cable("morado", "N1"), f"{c('C5')} {FL} {c('C12')} (pin 13 de U1)"),
            (5, cable("cafe", "N2"), f"{c('D6')} {FL} {c('H15')} (pin 5 de U1)"),
            (6, cable("amarillo"), f"{c('G13')} (pin 3 = {NSEL}) {FL} {c('D13')} (pin 12), sobre el chip"),
            (7, cable("amarillo"), f"{c('G16')} (pin 6 = Q) {FL} {c('D16')} (pin 9), sobre el chip"),
            (8, cable("amarillo"), f"{c('C14')} (pin 11 = P) {FL} {c('C15')} (pin 10)"),
        ],
    ),
    dict(
        num=5, grupo="alarma", kicker="Problema 1.2 · paso 5 · U2, compuertas 1, 4 y 3",
        titulo=f"Habilitación: ALARMA = {NH}·M",
        chips=["U2: 1, 2 → 3 · 12, 13 → 11 · 9, 10 → 8", "Salida en el LED ALARMA", "Suena solo con H en ON"],
        items=[
            dict(t="cable", color="verde", ruta=r2("D3", "I22", 81, 27, 151), n=1, badge=(27, 101)),
            dict(t="cable", color="verde", ruta=recto("H22", "H23"), n=2, badge=(hx(22) + 5, 141)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G24", "D24"), n=3, badge=(hx(24) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=r("C17", "C23", 61), n=4, badge=(hx(20), 61)),
            dict(t="cable", color="amarillo", ruta=recto("B25", "B26"), n=5, badge=(hx(25) + 5, 51)),
            dict(t="cable", color="amarillo", ruta=recto("C26", "C27"), n=6, badge=(hx(26) + 5, 71.5)),
            dict(t="cable", color="naranja", ruta=r("B28", "B38", 51), n=7, badge=(hx(33), 51)),
        ],
        pasos=[
            (1, cable("verde", "H"), f"{c('D3')} {FL} {c('I22')} (pin 1 de U2), rodeando el minidip"),
            (2, cable("verde", "H"), f"{c('H22')} {FL} {c('H23')} (une los pines 1 y 2)"),
            (3, cable("amarillo"), f"{c('G24')} (pin 3 = {NH}) {FL} {c('D24')} (pin 12), sobre el chip"),
            (4, cable("amarillo"), f"{c('C17')} (pin 8 de U1 = M) {FL} {c('C23')} (pin 13 de U2)"),
            (5, cable("amarillo"), f"{c('B25')} (pin 11 = R) {FL} {c('B26')} (pin 10)"),
            (6, cable("amarillo"), f"{c('C26')} {FL} {c('C27')} (une los pines 10 y 9)"),
            (7, cable("naranja"), f"{c('B28')} (pin 8 de U2 = ALARMA) {FL} {c('B38')} (LED ALARMA)"),
        ],
    ),
]

USADAS = [3, 4, 5, 6, *range(U1, U1 + 7), *range(U2, U2 + 7), *LED_COL.values()]


def franjas(grupo):
    n_int = 2 if grupo == "suma" else 4
    return [(DIP_COL + i - 1, "arriba", f"I{i}") for i in range(1, n_int + 1)]


# ─────────────────────────────────────────────────────────────────────────────
# Dibujo del armado
# ─────────────────────────────────────────────────────────────────────────────
BH_TXT = 211
NOMBRE_LED = {"C": ("LED C", "acarreo"), "S": ("LED S", "suma"), "AL": ("ALARMA", "LED")}


def svg_leyenda(grupo):
    """Etiquetas fijas: qué es cada LED y qué columna es cada entrada."""
    o = []
    activos = {"base": ("C", "S", "AL"), "suma": ("C", "S"), "alarma": ("AL",)}[grupo]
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
            nota = {1: "A · H", 2: "B · SEL", 3: "N1", 4: "N2"}[i]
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


def svg_armado(num, badges=True):
    """Protoboard con la base y los pasos de su mismo problema hasta «num»; lo anterior va en gris."""
    actual_paso = next(p for p in PASOS if p["num"] == num)
    grupo = actual_paso["grupo"]
    pasos = [p for p in PASOS if p["num"] <= num and p["grupo"] in ("base", grupo)]
    o = [svg_protoboard(NCOL, usadas=USADAS, franjas=franjas(grupo)),
         svg_etiquetas_rieles(W, {"T+": "+5V", "B-": "GND"}), svg_leyenda(grupo)]
    capas = {"ci": [], "res": [], "cable": []}
    insignias = []
    for paso in pasos:
        actual = paso["num"] == num
        for it in paso["items"]:
            capa = "ci" if it["t"] in ("ci", "dip", "fuente") else "res" if it["t"] in ("res", "led") else "cable"
            capas[capa].append((actual, dibujar(it)))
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
def s_entrada(x, y, nombre, nodo, lado="end"):
    dx = -6 if lado == "end" else 0
    dy = 3 if lado == "end" else -6
    return s_terminal(x, y) + s_txt(x + dx, y + dy, nombre, "sn", "middle" if lado != "end" else "end",
                                    NODE_INK[nodo])


def s_salida_led(x, y, nombre, ancho=62):
    """De la salida en (x, y): 330 Ω, LED y tierra."""
    xl = x + ancho
    xr = x + ancho - 14
    return (s_linea((x, y), (x + 6, y)) + s_res_h(x + 6, xr, y) + s_txt((x + 6 + xr) / 2, y - 9, "330 Ω", "sv")
            + s_linea((xr, y), (xl, y)) + s_diodo_v(xl, y, y + 32) + s_flechas(xl, y)
            + s_txt(xl - 9, y + 22, nombre, "sl", "end") + base.s_tierra(xl, y + 32))


def inversor(x, y, etq, pins, entrada_x):
    """NAND con las dos entradas unidas; la señal llega por la izquierda a la altura y."""
    g, (e1, e2), sal = g_nand(x, y, etq)
    xj = x - 8
    o = [g, s_linea((entrada_x, y), (xj, y)), s_punto(xj, y), s_linea((xj, y), (xj, e1[1]), e1),
         s_linea((xj, y), (xj, e2[1]), e2),
         s_pin(x - 3.5, e1[1] - 2.5, pins[0], "end"), s_pin(x - 3.5, e2[1] + 7.5, pins[1], "end"),
         s_pin(sal[0] + 3, sal[1] - 4, pins[2], "start")]
    return "".join(o), sal


def esquema_suma(con_led=True):
    o = []
    o += [s_entrada(12, 16, "A", "I1"), s_entrada(12, 104, "B", "I2")]
    # A: inversor U1·1 y entrada 10 de U1·3; B: inversor U1·2 y entrada 13 de U1·4
    g1, sa = inversor(52, 16, "U1", ("1", "2", "3"), 15.2)
    g2, sb = inversor(52, 104, "U1", ("4", "5", "6"), 15.2)
    gx, (x1, x2), sx = g_nand(112, 40, "U1")
    gy, (y1, y2), sy = g_nand(112, 80, "U1")
    gs, (s1, s2), ss = g_nand(170, 60, "U2")
    o += [g1, g2, gx, gy, gs]
    o += [s_punto(26, 16), s_linea((26, 16), (26, y1[1]), y1),          # A → pin 10
          s_punto(32, 104), s_linea((32, 104), (32, x2[1]), x2),        # B → pin 13
          s_linea(sa, (96, sa[1]), (96, x1[1]), x1),                     # Ā → pin 12
          s_linea(sb, (96, sb[1]), (96, y2[1]), y2),                     # B̄ → pin 9
          s_linea(sx, (156, sx[1]), (156, s1[1]), s1), s_linea(sy, (156, sy[1]), (156, s2[1]), s2)]
    o += [s_pin(108.5, x1[1] - 2.5, "12", "end"), s_pin(108.5, x2[1] + 7.5, "13", "end"),
          s_pin(sx[0] + 3, sx[1] - 4, "11", "start"),
          s_pin(108.5, y1[1] - 2.5, "10", "end"), s_pin(108.5, y2[1] + 7.5, "9", "end"),
          s_pin(sy[0] + 3, sy[1] + 9, "8", "start"),
          s_pin(166.5, s1[1] - 2.5, "10", "end"), s_pin(166.5, s2[1] + 7.5, "9", "end"),
          s_pin(ss[0] + 3, ss[1] - 4, "8", "start")]
    o += [s_txt(sa[0] + 5, sa[1] + 10, NA_SVG, "sv", "start"), s_txt(sb[0] + 5, sb[1] + 10, NB_SVG, "sv", "start"),
          s_txt(sx[0] + 4, sx[1] + 10, "X", "sl", "start"), s_txt(sy[0] + 4, sy[1] - 4, "Y", "sl", "start")]
    if con_led:
        o += [s_salida_led(ss[0], ss[1], "LED S", 58), s_txt(ss[0] + 4, ss[1] + 10, "S", "sl", "start")]
        return svg("0 0 262 122", o, "esq")
    o += [s_linea(ss, (ss[0] + 10, ss[1])), s_terminal(ss[0] + 13.2, ss[1]),
          s_txt(ss[0] + 20, ss[1] + 3, "S", "sl", "start")]
    return svg("0 0 222 122", o, "esq")


def esquema_acarreo(con_led=True):
    g1, (a1, b1), s1 = g_nand(64, 50, "U2")
    g2, s2 = inversor(124, 50, "U2", ("12", "13", "11"), s1[0])
    o = [s_entrada(14, 30, "A", "I1"), s_entrada(14, 70, "B", "I2"), g1, g2,
         s_linea((17.2, 30), (50, 30), (50, a1[1]), a1), s_linea((17.2, 70), (50, 70), (50, b1[1]), b1),
         s_pin(60.5, a1[1] - 2.5, "1", "end"), s_pin(60.5, b1[1] + 7.5, "2", "end"),
         s_pin(s1[0] + 3, s1[1] - 4, "3", "start"), s_txt(s1[0] + 3, s1[1] + 10, "Z", "sl", "start")]
    if con_led:
        o += [s_salida_led(s2[0], s2[1], "LED C", 58), s_txt(s2[0] + 4, s2[1] + 10, "C", "sl", "start")]
        return svg("0 0 222 100", o, "esq")
    o += [s_linea(s2, (s2[0] + 10, s2[1])), s_terminal(s2[0] + 13.2, s2[1]),
          s_txt(s2[0] + 20, s2[1] + 3, "C", "sl", "start")]
    return svg("0 0 222 100", o, "esq")


def esquema_selector(salida="pin 8"):
    o = [s_entrada(12, 14, "N1", "I3"), s_entrada(12, 56, "SEL", "I2"), s_entrada(12, 104, "N2", "I4")]
    gi, si = inversor(52, 40, "U1", ("1", "2", "3"), 30)
    gp, (p1, p2), sp = g_nand(112, 22, "U1")
    gq, (q1, q2), sq = g_nand(112, 88, "U1")
    gm, (m1, m2), sm = g_nand(170, 55, "U1")
    o += [gi, gp, gq, gm,
          s_linea((15.2, 56), (30, 56)), s_punto(30, 56), s_linea((30, 56), (30, 40)),
          s_linea((30, 56), (30, q1[1]), q1),                             # SEL → pin 4
          s_linea((15.2, 14), (100, 14), (100, p1[1]), p1),               # N1 → pin 13
          s_linea(si, (96, si[1]), (96, p2[1]), p2),                       # S̄EL → pin 12
          s_linea((15.2, 104), (100, 104), (100, q2[1]), q2),             # N2 → pin 5
          s_linea(sp, (156, sp[1]), (156, m1[1]), m1), s_linea(sq, (156, sq[1]), (156, m2[1]), m2),
          s_pin(108.5, p1[1] - 2.5, "13", "end"), s_pin(108.5, p2[1] + 7.5, "12", "end"),
          s_pin(sp[0] + 3, sp[1] - 4, "11", "start"),
          s_pin(108.5, q1[1] - 2.5, "4", "end"), s_pin(108.5, q2[1] + 7.5, "5", "end"),
          s_pin(sq[0] + 3, sq[1] + 9, "6", "start"),
          s_pin(166.5, m1[1] - 2.5, "10", "end"), s_pin(166.5, m2[1] + 7.5, "9", "end"),
          s_pin(sm[0] + 3, sm[1] - 4, "8", "start"),
          s_txt(si[0] + 5, si[1] + 10, NSEL_SVG, "sv", "start"),
          s_txt(sp[0] + 4, sp[1] + 10, "P", "sl", "start"), s_txt(sq[0] + 4, sq[1] - 4, "Q", "sl", "start"),
          s_linea(sm, (sm[0] + 10, sm[1])), s_terminal(sm[0] + 13.2, sm[1]),
          s_txt(sm[0] + 20, sm[1] + 3, "M", "sl", "start")]
    if salida:
        o.append(s_txt(sm[0] + 13.2, sm[1] + 16, salida, "sv"))
    return svg("-18 0 254 118", o, "esq")


def esquema_habilitacion():
    gi, si = inversor(52, 78, "U2", ("1", "2", "3"), 15.2)
    gr, (r1, r2_), sr = g_nand(108, 50, "U2")
    ga, sa = inversor(158, 50, "U2", ("10", "9", "8"), sr[0])
    o = [s_entrada(12, 26, "M", "M"), s_txt(12, 40, "pin 8 de U1", "sv", "start"), s_entrada(12, 78, "H", "I1"),
         gi, gr, ga,
         s_linea((15.2, 26), (96, 26), (96, r1[1]), r1), s_linea(si, (96, si[1]), (96, r2_[1]), r2_),
         s_pin(104.5, r1[1] - 2.5, "13", "end"), s_pin(104.5, r2_[1] + 7.5, "12", "end"),
         s_pin(sr[0] + 2, sr[1] - 4, "11", "start"), s_txt(sr[0] + 1, sr[1] + 10, "R", "sl", "start"),
         s_txt(si[0] + 5, si[1] + 10, NH_SVG, "sv", "start"),
         s_salida_led(sa[0], sa[1], "ALARMA", 52)]
    return svg("0 0 262 100", o, "esq")


# Barras de negación dentro de los diagramas (texto SVG): un <tspan> con text-decoration: overline
def barra_svg(t):
    return f'<tspan class="bar">{t}</tspan>'


NA_SVG, NB_SVG, NH_SVG, NSEL_SVG = (barra_svg(t) for t in ("A", "B", "H", "SEL"))


# ─────────────────────────────────────────────────────────────────────────────
# Tablas de verdad
# ─────────────────────────────────────────────────────────────────────────────
def tabla(columnas, filas, n_entradas, col_led, medido=True, clase="tv"):
    """columnas: encabezados; filas: valores; la columna col_led se repite como LED (None = sin LED)."""
    th = "".join(f"<th>{t}</th>" for t in columnas)
    th += ("<th>LED</th>" if col_led is not None else "") + ("<th>Medido</th>" if medido else "")
    cuerpo = ""
    for fila in filas:
        celdas = "".join(f'<td class="{"e" if i < n_entradas else "f" if i == col_led else "i"}">{v}</td>'
                         for i, v in enumerate(fila))
        cuerpo += (f'<tr>{celdas}{f"<td>{led(fila[col_led])}</td>" if col_led is not None else ""}'
                   f'{"<td class=m></td>" if medido else ""}</tr>')
    return f'<table class="{clase}"><tr>{th}</tr>{cuerpo}</table>'


AB = [(a, b) for a in (0, 1) for b in (0, 1)]
COMB4 = [(h, s, n1, n2) for h in (0, 1) for s in (0, 1) for n1 in (0, 1) for n2 in (0, 1)]


def alarma(h, s, n1, n2):
    return int(not h and (n2 if s else n1))


def pin_txt(pin, chip=""):
    return f"<br><small>pin {pin}{(' ' + chip) if chip else ''}</small>"


CIRCUITOS = {
    2: dict(esquema=esquema_suma,
            tabla=lambda: tabla(["A", "B", "X" + pin_txt(11, "U1"), "Y" + pin_txt(8, "U1"), "S" + pin_txt(8, "U2")],
                                [(a, b, nand(1 - a, b), nand(a, 1 - b), nand(nand(1 - a, b), nand(a, 1 - b)))
                                 for a, b in AB], 2, 4),
            expresion=f"S = {ov('X·Y')} = {NA}·B + A·{NB}",
            explica=f"X = {ov(NA + '·B')} y Y = {ov('A·' + NB)}; por De Morgan, la NAND de X y Y es la suma de "
                    "los dos productos: S vale 1 cuando A y B son distintos (O exclusiva, A ⊕ B).",
            mide=f"S: roja en {c('A28')} (pin 8 de U2) · X: {c('B14')} · Y: {c('A17')}; negra en GND.",
            led="LED S",
            nota="Los puentes 2 y 6 unen las dos entradas de una NAND: así invierte (da " + NA + " y " + NB
                 + "). Lo ya armado aparece en gris. Antes de mover cables, apaga la fuente.",
            prueba="El LED S enciende cuando un interruptor está en ON y el otro en OFF; con los dos iguales "
                   "se apaga."),
    3: dict(esquema=esquema_acarreo,
            tabla=lambda: tabla(["A", "B", "A + B", "Z" + pin_txt(3), "C" + pin_txt(11), "S"],
                                [(a, b, f"{a + b} = {a * b}{a ^ b}", nand(a, b), a * b, a ^ b) for a, b in AB],
                                2, 4),
            expresion=f"C = {ov(ov('A·B'))} = A·B",
            explica="La segunda NAND, con las entradas unidas, es un inversor: quita la barra de Z. Los LEDs C y S "
                    "se leen juntos como el número binario C S = A + B.",
            mide=f"C: roja en {c('B25')} (pin 11 de U2) · Z: {c('H24')} (pin 3); negra en GND.",
            led="LED C",
            nota="El puente 4 une las entradas de la compuerta 4 de U2: así invierte a Z. Lo ya armado aparece "
                 "en gris. Antes de mover cables, apaga la fuente.",
            prueba="Con A y B en OFF (1 + 1) se enciende solo el LED C: C S = 1 0 = 2. Con uno solo en OFF se "
                   "enciende solo el LED S."),
    4: dict(esquema=esquema_selector,
            tabla=lambda: tabla(["SEL", "N1", "N2", NSEL + pin_txt(3), "P" + pin_txt(11), "Q" + pin_txt(6),
                                 "M" + pin_txt(8)],
                                [(s, n1, n2, 1 - s, nand(1 - s, n1), nand(s, n2), nand(nand(1 - s, n1), nand(s, n2)))
                                 for s in (0, 1) for n1 in (0, 1) for n2 in (0, 1)], 3, None),
            expresion=f"M = {ov('P·Q')} = {NSEL}·N1 + SEL·N2",
            explica=f"P = {ov(NSEL + '·N1')} y Q = {ov('SEL·N2')}. M es el sensor elegido: con SEL = 0 copia "
                    "a N1 y con SEL = 1 copia a N2 (multiplexor de 2 a 1).",
            mide=f"M: roja en {c('A17')} (pin 8 de U1) · P: {c('B14')} · Q: {c('I16')}; negra en GND. "
                 "Todavía no hay LED: M se mide con el multímetro.",
            led="M",
            nota="Sin los cables del 1.1 queda solo la base (en gris). El puente 2 hace de U1·1 el inversor de "
                 "SEL. Antes de mover cables, apaga la fuente.",
            prueba="Con SEL en ON, el pin 8 sigue al interruptor 3 (N1); con SEL en OFF, sigue al 4 (N2). El "
                   "otro sensor no importa."),
    5: dict(esquema=esquema_habilitacion,
            tabla=lambda: tabla(["H", "SEL", "N1", "N2", "M", "R" + pin_txt(11), "AL." + pin_txt(8)],
                                [(0, s, n1, n2, n2 if s else n1, 1 - (n2 if s else n1), n2 if s else n1)
                                 for s in (0, 1) for n1 in (0, 1) for n2 in (0, 1)]
                                + [(1, "x", "x", "x", "x", 1, 0)], 4, 6, clase="tv tv9"),
            expresion=f"ALARMA = {ov(ov(NH + '·M'))} = {NH}·M",
            explica=f"{NH} sale de una NAND con las entradas unidas. R = {ov(NH + '·M')} y la última NAND, también "
                    "con las entradas unidas, la invierte: suena si H = 0 y el sensor elegido vale 1.",
            mide=f"ALARMA: roja en {c('A28')} (pin 8 de U2) · R: {c('A25')} · {NH}: {c('I24')}; negra en GND.",
            led="LED ALARMA",
            nota="Los puentes 2 y 6 hacen inversores de H (U2·1) y de R (U2·3). Lo ya armado aparece en gris. "
                 "Antes de mover cables, apaga la fuente.",
            prueba="Con H en OFF (interruptor 1 abierto) el LED nunca enciende. Con H en ON (cerrado), el LED "
                   "hace lo mismo que el sensor elegido con SEL."),
}


# ─────────────────────────────────────────────────────────────────────────────
# Diseño: diagramas completos y mapa de Karnaugh
# ─────────────────────────────────────────────────────────────────────────────
def esquema_11_completo():
    """Sumador completo: las 7 NAND con chip y pines."""
    o = []
    o += [s_entrada(12, 16, "A", "I1"), s_entrada(12, 104, "B", "I2")]
    g1, sa = inversor(52, 16, "U1", ("1", "2", "3"), 15.2)
    g2, sb = inversor(52, 104, "U1", ("4", "5", "6"), 15.2)
    gx, (x1, x2), sx = g_nand(112, 40, "U1")
    gy, (y1, y2), sy = g_nand(112, 80, "U1")
    gs, (s1, s2), ss = g_nand(170, 60, "U2")
    gz, (z1, z2), sz = g_nand(112, 146, "U2")
    gc, sc = inversor(170, 146, "U2", ("12", "13", "11"), sz[0])
    o += [g1, g2, gx, gy, gs, gz, gc]
    o += [s_punto(26, 16), s_linea((26, 16), (26, y1[1]), y1), s_linea((26, y1[1]), (26, z1[1]), z1),
          s_punto(26, y1[1]),
          s_punto(32, 104), s_linea((32, 104), (32, x2[1]), x2), s_linea((32, 104), (32, z2[1]), z2),
          s_linea(sa, (96, sa[1]), (96, x1[1]), x1), s_linea(sb, (96, sb[1]), (96, y2[1]), y2),
          s_linea(sx, (156, sx[1]), (156, s1[1]), s1), s_linea(sy, (156, sy[1]), (156, s2[1]), s2)]
    o += [s_pin(108.5, x1[1] - 2.5, "12", "end"), s_pin(108.5, x2[1] + 7.5, "13", "end"),
          s_pin(sx[0] + 3, sx[1] - 4, "11", "start"),
          s_pin(108.5, y1[1] - 2.5, "10", "end"), s_pin(108.5, y2[1] + 7.5, "9", "end"),
          s_pin(sy[0] + 3, sy[1] + 9, "8", "start"),
          s_pin(166.5, s1[1] - 2.5, "10", "end"), s_pin(166.5, s2[1] + 7.5, "9", "end"),
          s_pin(ss[0] + 3, ss[1] - 4, "8", "start"),
          s_pin(108.5, z1[1] - 2.5, "1", "end"), s_pin(108.5, z2[1] + 7.5, "2", "end"),
          s_pin(sz[0] + 3, sz[1] - 4, "3", "start")]
    o += [s_txt(sa[0] + 5, sa[1] + 10, NA_SVG, "sv", "start"), s_txt(sb[0] + 5, sb[1] + 10, NB_SVG, "sv", "start"),
          s_txt(sx[0] + 4, sx[1] + 10, "X", "sl", "start"), s_txt(sy[0] + 4, sy[1] - 4, "Y", "sl", "start"),
          s_txt(sz[0] + 3, sz[1] + 10, "Z", "sl", "start")]
    for (xo, yo), nombre in ((ss, "S"), (sc, "C")):
        o += [s_linea((xo, yo), (232, yo)), s_terminal(235.2, yo), s_txt(242, yo + 3, nombre, "sl", "start")]
    o.append(s_txt(242, ss[1] + 14, "suma", "sv", "start"))
    o.append(s_txt(242, sc[1] + 14, "acarreo", "sv", "start"))
    return svg("0 0 280 166", o, "esq")


def esquema_12_completo():
    """Alarma completa: selector (U1) y habilitación (U2)."""
    o = [s_entrada(12, 14, "N1", "I3"), s_entrada(12, 56, "SEL", "I2"), s_entrada(12, 104, "N2", "I4"),
         s_entrada(12, 140, "H", "I1")]
    gi, si = inversor(52, 40, "U1", ("1", "2", "3"), 30)
    gp, (p1, p2), sp = g_nand(112, 22, "U1")
    gq, (q1, q2), sq = g_nand(112, 88, "U1")
    gm, (m1, m2), sm = g_nand(170, 55, "U1")
    gh, sh = inversor(52, 140, "U2", ("1", "2", "3"), 15.2)
    gr, (r1, r2_), sr = g_nand(226, 110, "U2")
    ga, sa = inversor(280, 110, "U2", ("10", "9", "8"), sr[0])
    o += [gi, gp, gq, gm, gh, gr, ga,
          s_linea((15.2, 56), (30, 56)), s_punto(30, 56), s_linea((30, 56), (30, 40)),
          s_linea((30, 56), (30, q1[1]), q1),
          s_linea((15.2, 14), (100, 14), (100, p1[1]), p1),
          s_linea(si, (96, si[1]), (96, p2[1]), p2),
          s_linea((15.2, 104), (100, 104), (100, q2[1]), q2),
          s_linea(sp, (156, sp[1]), (156, m1[1]), m1), s_linea(sq, (156, sq[1]), (156, m2[1]), m2),
          s_linea(sm, (212, sm[1]), (212, r1[1]), r1), s_linea(sh, (212, sh[1]), (212, r2_[1]), r2_),
          s_pin(108.5, p1[1] - 2.5, "13", "end"), s_pin(108.5, p2[1] + 7.5, "12", "end"),
          s_pin(sp[0] + 3, sp[1] - 4, "11", "start"),
          s_pin(108.5, q1[1] - 2.5, "4", "end"), s_pin(108.5, q2[1] + 7.5, "5", "end"),
          s_pin(sq[0] + 3, sq[1] + 9, "6", "start"),
          s_pin(166.5, m1[1] - 2.5, "10", "end"), s_pin(166.5, m2[1] + 7.5, "9", "end"),
          s_pin(sm[0] + 3, sm[1] - 4, "8", "start"),
          s_pin(222.5, r1[1] - 2.5, "13", "end"), s_pin(222.5, r2_[1] + 7.5, "12", "end"),
          s_pin(sr[0] + 2, sr[1] - 4, "11", "start"),
          s_txt(si[0] + 5, si[1] + 10, NSEL_SVG, "sv", "start"), s_txt(sh[0] + 5, sh[1] + 10, NH_SVG, "sv", "start"),
          s_txt(sp[0] + 4, sp[1] + 10, "P", "sl", "start"), s_txt(sq[0] + 4, sq[1] - 4, "Q", "sl", "start"),
          s_txt(sm[0] + 4, sm[1] + 10, "M", "sl", "start"), s_txt(sr[0] + 1, sr[1] + 10, "R", "sl", "start"),
          s_linea(sa, (sa[0] + 10, sa[1])), s_terminal(sa[0] + 13.2, sa[1]),
          s_txt(sa[0] + 13.2, sa[1] + 16, "ALARMA", "sl")]
    return svg("-18 0 368 158", o, "esq")


def svg_karnaugh():
    """Mapa de Karnaugh de ALARMA (filas H SEL, columnas N1 N2, en código Gray)."""
    gray = [(0, 0), (0, 1), (1, 1), (1, 0)]
    x0, y0, cw, ch = 50, 30, 30, 22
    o = [f'<line x1="{x0 - 34}" y1="{y0 - 24}" x2="{x0}" y2="{y0}" class="kml"/>',
         f'<text x="{x0 - 1}" y="{y0 - 17}" class="kmv" text-anchor="end">N1 N2</text>',
         f'<text x="{x0 - 46}" y="{y0 - 3}" class="kmv" text-anchor="start">H SEL</text>']
    for j, (n1, n2) in enumerate(gray):
        o.append(f'<text x="{x0 + cw * j + cw / 2}" y="{y0 - 5}" class="kmh">{n1}{n2}</text>')
    for i, (h, s) in enumerate(gray):
        o.append(f'<text x="{x0 - 6}" y="{y0 + ch * i + ch / 2 + 3}" class="kmh" text-anchor="end">{h}{s}</text>')
        for j, (n1, n2) in enumerate(gray):
            v = alarma(h, s, n1, n2)
            o.append(f'<rect x="{x0 + cw * j}" y="{y0 + ch * i}" width="{cw}" height="{ch}" class="kmc"/>'
                     f'<text x="{x0 + cw * j + cw / 2}" y="{y0 + ch * i + ch / 2 + 4}" '
                     f'class="kmn{" uno" if v else ""}">{v}</text>')
    # Grupos: H̄·S̄EL·N1 (fila 00, columnas 11 y 10) y H̄·SEL·N2 (fila 01, columnas 01 y 11)
    o.append(f'<rect x="{x0 + cw * 2 + 3}" y="{y0 + 3}" width="{cw * 2 - 6}" height="{ch - 6}" rx="8" class="kg1"/>')
    o.append(f'<rect x="{x0 + cw * 1 + 3}" y="{y0 + ch + 3}" width="{cw * 2 - 6}" height="{ch - 6}" rx="8" '
             f'class="kg2"/>')
    return svg(f"0 0 {x0 + cw * 4 + 6} {y0 + ch * 4 + 4}", o, "kmap")


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_NAND = """
/* Barras de negación: un pseudo-elemento por nivel (ov sobre letras, ov2 y ov3 sobre barras ya puestas);
   el texto no se mueve, así que las barras anidadas no desalinean la línea */
.ov, .ov2, .ov3 { position: relative; border-top: 0; padding-top: 0; }
.ov::before, .ov2::before, .ov3::before { content: ""; position: absolute; left: .03em; right: .03em;
                                          border-top: .085em solid currentColor; }
.ov::before { top: .02em; }
.ov2::before { top: -.2em; }
.ov3::before { top: -.42em; }
.sw-cafe { background: #94612f; }
.bottom { grid-template-rows: minmax(0, 1fr); }
.bottom.pc { grid-template-columns: 290px 1fr 268px; }
.bottom.pc.p4 { grid-template-columns: 286px 1fr 300px; }
.bottom.p1 { grid-template-columns: 236px 1fr 318px; }
.bottom.pc .expr { font-size: 12.6px; }
.bottom.pc .expr small { font-size: 9.4px; }
.bottom.pc .callout { margin-top: 6px; }
table.tv.tv9 td { padding: 1.2px 3px; }
table.pasos td.cero { color: #a14d06; }
.ledt.nu, .ledt2.nu { fill: #9aa0a6; }
.bar { text-decoration: overline; }
/* Diseño */
.dgrid { display: grid; gap: 12px; margin-top: 10px; flex: 1; min-height: 0; }
.dgrid.d11 { grid-template-columns: 236px 300px 1fr; }
.dgrid.d12 { grid-template-columns: 244px 238px 1fr; }
.dcol { display: flex; flex-direction: column; gap: 10px; min-height: 0; }
.card h2 { margin-bottom: 5px; }
.card p.t { font-size: 11.2px; line-height: 1.42; margin: 0 0 5px; color: #3d444d; }
.eq { font-size: 14px; font-weight: 700; background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 6px;
      padding: 6px 9px 5px; margin: 5px 0; line-height: 2.2; }
.eq small { font-size: 10px; font-weight: 400; color: #57606a; }
.eq .paso { display: block; font-size: 9.4px; font-weight: 700; color: #0f766e; letter-spacing: .04em;
            text-transform: uppercase; line-height: 1.4; margin-top: 2px; }
table.sumas { border-collapse: collapse; font-size: 12.5px; width: 100%; margin-top: 2px; }
table.sumas td { padding: 4px 5px; border-bottom: 1px solid #eef1f4; }
table.sumas td.r { font-family: 'DejaVu Sans Mono', monospace; font-weight: 700; }
table.tvd { width: 100%; border-collapse: collapse; font-size: 12px; text-align: center; }
table.tvd th { font-size: 9.4px; color: #57606a; border-bottom: 1.5px solid #1f2328; padding: 2px 3px; }
table.tvd td { border-bottom: 1px solid #eef1f4; padding: 4px 3px; }
table.tvd td.e { font-weight: 700; color: #3d444d; }
table.tvd td.f { font-weight: 700; font-size: 13px; }
table.tvd td.uno { background: #fff1b8; }
table.tvd td.m { font-size: 10.4px; color: #57606a; text-align: left; }
table.tvd.c16 td { padding: 2.2px 3px; font-size: 11.2px; }
.indice2.ind9 { display: grid; grid-template-columns: 1fr 1fr; gap: 0 14px; line-height: 1.75; }
table.demo { width: 100%; border-collapse: collapse; font-size: 10.6px; }
table.demo th { font-size: 9px; color: #57606a; border-bottom: 1.5px solid #1f2328; padding: 2px 3px; text-align: center; }
table.demo td { border-bottom: 1px solid #eef1f4; padding: 4px 3px; text-align: center; }
table.demo td.q { text-align: left; color: #3d444d; }
table.tvd.cmp td { padding: 3px 2px; font-size: 11.2px; }
table.tvd.cmp td.i { color: #57606a; }
table.tvd.cmp th { padding: 2px 2px; }
table.tvd tr.sep td { border-top: 1.5px solid #8c959f; }
table.gates { width: 100%; border-collapse: collapse; font-size: 10.8px; }
table.gates th { font-size: 8.8px; text-transform: uppercase; letter-spacing: .05em; color: #57606a; text-align: left;
                 border-bottom: 1.5px solid #1f2328; padding: 2px 4px; }
table.gates td { border-bottom: 1px solid #eef1f4; padding: 3.4px 4px; }
table.gates td.g { font-weight: 700; white-space: nowrap; }
table.vars { width: 100%; border-collapse: collapse; font-size: 10.8px; }
table.vars td { border-bottom: 1px solid #eef1f4; padding: 3px 4px; vertical-align: top; line-height: 1.3; }
table.vars td.v { font-weight: 700; white-space: nowrap; }
.np2 { display: inline-block; min-width: 26px; text-align: center; border-radius: 999px; padding: 0 5px;
       font-weight: 700; border: 1px solid; font-size: 9.6px; }
.kmap { width: 100%; height: auto; display: block; max-width: 200px; margin: 0 auto; }
.kmc { fill: #fff; stroke: #8c959f; stroke-width: .6; }
.kml { stroke: #8c959f; stroke-width: .6; }
.kmh { font-size: 8px; font-weight: 700; fill: #57606a; text-anchor: middle; font-family: 'DejaVu Sans Mono', monospace; }
.kmv { font-size: 6.6px; font-weight: 700; fill: #0f766e; }
.kmn { font-size: 10px; fill: #8c959f; text-anchor: middle; }
.kmn.uno { fill: #1f2328; font-weight: 700; }
.kg1 { fill: #2e9e48; fill-opacity: .14; stroke: #1b7534; stroke-width: 1.3; }
.kg2 { fill: #1f63d6; fill-opacity: .12; stroke: #1b4fa8; stroke-width: 1.3; }
.g1t { color: #1b7534; } .g2t { color: #1b4fa8; }
.nota2 { font-size: 10.6px; color: #3d444d; margin: 6px 0 0; line-height: 1.38; background: #fff8e6;
         border-left: 3px solid #e3a008; padding: 4px 7px; border-radius: 0 5px 5px 0; }
.callout.c2 { font-size: 10.4px; line-height: 1.4; padding: 6px 9px; margin-top: 0; }
/* Página final */
.grid-r { display: grid; grid-template-columns: 318px 268px 1fr; gap: 12px; margin-top: 10px; flex: 1; min-height: 0; }
.grid-r table.tv td { padding: 4.3px 3px; font-size: 11px; }
.grid-r table.tv th { font-size: 9.6px; }
.grid-r table.ver td { padding: 5px 4px; font-size: 10.6px; }
.grid-r ul.reglas li { font-size: 11.2px; line-height: 1.45; margin-bottom: 7px; }
.grid-r .mide { font-size: 10.2px; }
table.tv tr.sep td { border-top: 1.5px solid #8c959f; }
"""


def pie(pagina):
    return (f'<footer><span>Práctica 2 · Circuitos combinacionales con NAND · diseño y armado en protoboard</span>'
            f'<span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def tabla_pasos(paso):
    filas = ""
    for num, el, det in paso["pasos"]:
        marca = f'<span class="n">{num}</span>' if num else '<span class="n" style="background:#a14d06">!</span>'
        filas += f'<tr><td>{marca}</td><td class="el{" cero" if not num else ""}">{el}</td><td>{det}</td></tr>'
    return filas


def chips(paso):
    return "".join(f'<span class="chip{" k" if i == 2 else ""}">{t}</span>' for i, t in enumerate(paso["chips"]))


def encabezado(kicker, titulo, chips_html):
    return f"""
  <header class="ph">
    <div><div class="kicker">{kicker}</div><h1>{titulo}</h1></div>
    <div class="chips">{chips_html}</div>
  </header>"""


def pagina_intro():
    material = [("1", "Protoboard", "de 40 columnas o más"),
                ("2", "CI 7400 (U1 y U2)", "4 NAND de 2 entradas cada uno (74LS00)"),
                ("1", "Minidip de 4 interruptores", "entradas (el 1.1 usa el 1 y el 2)"),
                ("4", "Resistencias de 10 kΩ", "café-negro-naranja: una por interruptor"),
                ("3", "Resistencias de 330 Ω", "naranja-naranja-café: una por LED"),
                ("3", "LEDs", "C y S del sumador, y la alarma"),
                ("1", "Fuente de 5 V", "y multímetro (en V⎓)"),
                ("≈ 25", "Cables", "rojo +5 V · negro GND · verde, azul, morado y café de los interruptores 1 a 4 "
                                   "· amarillo entre compuertas · naranja a los LEDs")]
    filas_mat = "".join(f'<tr><td class="q">{q}</td><td><b>{a}</b></td><td>{b}</td></tr>' for q, a, b in material)
    resumen = [
        ("1.1", "Sumador de 2 números de 1 bit", "A (1) · B (2)", "LED C y LED S (col. 32 y 34)",
         f"S = {NA}·B + A·{NB} · C = A·B"),
        ("1.2", "Alarma con selector de sensor", "H (1) · SEL (2) · N1 (3) · N2 (4)", "LED ALARMA (col. 38)",
         f"ALARMA = {NH}·({NSEL}·N1 + SEL·N2)"),
    ]
    filas_res = "".join(f"<tr><td><b>{p}</b></td><td>{q}</td><td>{g}</td><td>{l}</td><td class='x'>{e}</td></tr>"
                        for p, q, g, l, e in resumen)
    return f"""
<section class="page">
  <div class="kicker">Electrónica digital · Práctica 2</div>
  <h1 style="font-size:26px">Circuitos combinacionales con NAND · diseño y armado en protoboard</h1>
  <p class="lead">Los dos problemas del procedimiento, resueltos <b>solo con compuertas NAND</b> (dos 7400): 1.1 un
  sumador de dos números de un bit y 1.2 una alarma que elige cuál de dos sensores de nivel la activa y que solo puede
  sonar con el interruptor de habilitación cerrado. Las páginas 2 y 3 tienen el diseño; las demás, el armado paso a
  paso. Los dos usan la <b>misma base</b> (paso 1): entre un problema y otro solo se cambian los cables de colores.</p>
  <div class="grid-i">
    <div class="card">
      <h2>Material</h2>
      <table class="t mat3">{filas_mat}</table>
    </div>
    <div class="card">
      <h2>El 7400 por dentro</h2>
      {svg_7400()}
      <ul class="reglas" style="margin-top:6px">
        <li>Con la <b>muesca a la izquierda</b>, el pin 1 queda abajo a la izquierda: se cuenta 1 a 7 hacia la
          derecha y 8 a 14 de regreso por arriba.</li>
        <li><b>Pin 14 = +5 V</b> y <b>pin 7 = GND</b>. Si se invierten, el chip se calienta y se daña.</li>
        <li>Una NAND con sus <b>dos entradas unidas</b> es un inversor: {ov('A·A')} = {NA}.</li>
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
    <table class="res4"><tr><th>Problema</th><th>Qué hace</th><th>Entradas (interruptor)</th><th>Se ve en</th>
      <th>Ecuación</th></tr>{filas_res}</table>
    <p class="ord" style="margin-top:8px"><b>Antes de encender:</b> arma todo con la fuente apagada · revisa que la
      muesca de los dos chips quede a la izquierda y los cables de los pines 14 (+5 V) y 7 (GND) · la fuente debe dar
      5 V (nunca más de 5.25 V) · nunca conectes una salida directo a +5 V, a GND o a otra salida.</p>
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
        <div><b>Pág. 2</b> Diseño 1.1 · sumador</div>
        <div><b>Pág. 3</b> Diseño 1.2 · alarma</div>
        <div><b>Pág. 4</b> Paso 1 · base: entradas, LEDs y chips</div>
        <div><b>Pág. 5</b> 1.1 · suma S (LED S)</div>
        <div><b>Pág. 6</b> 1.1 · acarreo C (LED C)</div>
        <div><b>Pág. 7</b> 1.2 · selector de sensor (M)</div>
        <div><b>Pág. 8</b> 1.2 · habilitación (LED ALARMA)</div>
        <div><b>Pág. 9</b> Tablas completas, fallas y niveles</div>
      </div>
    </div>
  </div>
  {pie(1)}
</section>"""


def pagina_diseno_11():
    filas_tv = ""
    for i, (a, b) in enumerate(AB):
        cc, s = a * b, a ^ b
        prods = []
        if s:
            prods.append(f"S: {ov('A') if not a else 'A'}·{ov('B') if not b else 'B'}")
        if cc:
            prods.append("C: A·B")
        filas_tv += (f'<tr><td class="e">{a}</td><td class="e">{b}</td>'
                     f'<td class="f{" uno" if cc else ""}">{cc}</td><td class="f{" uno" if s else ""}">{s}</td>'
                     f'<td class="m">{" · ".join(prods)}</td></tr>')
    sumas = "".join(f'<tr><td>{a} + {b}</td><td>= {a + b}</td><td class="r">{a * b}{a ^ b}</td></tr>' for a, b in AB)
    filas_cmp = ""
    for a, b in AB:
        x, y = nand(1 - a, b), nand(a, 1 - b)
        z = nand(a, b)
        vals = [1 - a, 1 - b, x, y, nand(x, y), z, nand(z, z)]
        filas_cmp += (f'<tr><td class="e">{a}</td><td class="e">{b}</td>'
                      + "".join(f'<td class="{"f" if i in (4, 6) else "i"}">{v}</td>' for i, v in enumerate(vals))
                      + "</tr>")
    puertas = [("U1·1", f"{NA} = {ov('A·A')}", "1, 2 → 3"), ("U1·2", f"{NB} = {ov('B·B')}", "4, 5 → 6"),
               ("U1·4", f"X = {ov(NA + '·B')}", "12, 13 → 11"), ("U1·3", f"Y = {ov('A·' + NB)}", "10, 9 → 8"),
               ("U2·3", f"S = {ov('X·Y')}", "10, 9 → 8"), ("U2·1", f"Z = {ov('A·B')}", "1, 2 → 3"),
               ("U2·4", f"C = {ov('Z·Z')}", "12, 13 → 11")]
    filas_g = "".join(f'<tr><td class="g">{g}</td><td>{f}</td><td>{p}</td></tr>' for g, f, p in puertas)
    return f"""
<section class="page">
  {encabezado("Problema 1.1 · diseño", "Sumador de dos números binarios de un dígito",
              '<span class="chip">Entradas: A y B</span><span class="chip">Salidas: C (acarreo) y S (suma)</span>'
              '<span class="chip k">7 NAND · 2 × 7400</span>')}
  <div class="dgrid d11">
    <div class="dcol">
      <div class="card">
        <h2>1 · Las sumas que debe hacer</h2>
        <table class="sumas"><tr><td colspan="2" style="color:#57606a;font-size:9.6px">A + B</td>
          <td style="color:#57606a;font-size:9.6px">C S</td></tr>{sumas}</table>
        <p class="t" style="margin-top:6px">1 + 1 = 2 = 10 en binario: con un solo bit no alcanza. Por eso hay dos
          salidas: <b>S</b> (suma, el bit de la derecha) y <b>C</b> (acarreo, el de la izquierda).</p>
      </div>
      <div class="card">
        <h2>2 · Tabla de verdad</h2>
        <table class="tvd"><tr><th>A</th><th>B</th><th>C</th><th>S</th><th style="text-align:left">Producto
          (salida = 1)</th></tr>{filas_tv}</table>
        <p class="t" style="margin-top:6px">En cada fila con salida 1 se escribe un producto: la variable va negada
          si vale 0 en esa fila.</p>
      </div>
      <div class="card">
        <h2>Comprobación con las 7 NAND</h2>
        <table class="tvd cmp"><tr><th>A</th><th>B</th><th>{NA}</th><th>{NB}</th><th>X</th><th>Y</th><th>S</th>
          <th>Z</th><th>C</th></tr>{filas_cmp}</table>
        <p class="t" style="margin-top:6px">S y C dan la tabla de verdad: el circuito suma bien.</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>3 · Suma de productos (AND-OR)</h2>
        <div class="eq"><div>S = {NA}·B + A·{NB} <small>(filas 2 y 3)</small></div>
          <div>C = A·B <small>(fila 4)</small></div></div>
        <p class="t">No se simplifica más: los dos productos de S no son adyacentes. S es la O exclusiva,
          A ⊕ B.</p>
      </div>
      <div class="card">
        <h2>4 · Doble complemento y De Morgan</h2>
        <div class="eq">
          <span class="paso">Doble barra (no cambia nada)</span>
          <div>S = {ov(ov(NA + '·B + A·' + NB))}</div>
          <span class="paso">De Morgan en la barra de abajo: (P + Q)′ = P′·Q′</span>
          <div>S = {ov(ov(NA + '·B') + '·' + ov('A·' + NB))}</div>
          <span class="paso">Acarreo</span>
          <div>C = {ov(ov('A·B'))}</div></div>
        <p class="t">Cada producto negado es una NAND y la barra de arriba es otra NAND: el circuito AND-OR queda
          como NAND-NAND. {NA} y {NB} salen de una NAND con las dos entradas unidas, y la última NAND de C, también
          con las entradas unidas, quita la barra de {ov('A·B')}.</p>
      </div>
      <p class="nota2">Con menos compuertas: reutilizando Z = {ov('A·B')}, la O exclusiva sale con 4 NAND,
        S = {ov(ov('A·Z') + '·' + ov('B·Z'))} (5 NAND con el acarreo). Aquí se arma la forma del procedimiento de
        la hoja: suma de productos pasada a NAND-NAND.</p>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>5 · Circuito solo con NAND (chip · pines)</h2>
        {esquema_11_completo()}
      </div>
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates"><tr><th>Compuerta</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
        <p class="t" style="margin:5px 0 0">Sobra la compuerta 2 de U2 (pines 4, 5 y 6). En un 74LS00 se puede
          dejar sin conectar; en un 74HC00 une sus entradas (pines 4 y 5) a GND.</p>
      </div>
    </div>
  </div>
  {pie(2)}
</section>"""


def pagina_diseno_12():
    filas_tv = ""
    for h, s, n1, n2 in COMB4:
        v = alarma(h, s, n1, n2)
        prod = ""
        if v:
            prod = (f"{NH}·{NSEL}·N1" if not s else f"{NH}·SEL·N2")
            prod = f'<span class="{"g1t" if not s else "g2t"}">{prod}</span>'
        sep = ' class="sep"' if (h, s, n1, n2) == (1, 0, 0, 0) else ""
        filas_tv += (f'<tr{sep}><td class="e">{h}</td><td class="e">{s}</td><td class="e">{n1}</td>'
                     f'<td class="e">{n2}</td><td class="f{" uno" if v else ""}">{v}</td>'
                     f'<td class="m">{prod}</td></tr>')
    variables = [("H", "I1", "habilitación (interruptor 1)", "<b>0</b> = cerrado (ON): la alarma puede sonar · "
                                                            "<b>1</b> = abierto (OFF): no suena"),
                 ("SEL", "I2", "selector (interruptor 2)", "<b>0</b> = elige N1 (ON) · <b>1</b> = elige N2 (OFF)"),
                 ("N1", "I3", "sensor de nivel 1 (interruptor 3)", "<b>1</b> = detecta nivel (OFF)"),
                 ("N2", "I4", "sensor de nivel 2 (interruptor 4)", "<b>1</b> = detecta nivel (OFF)"),
                 ("ALARMA", None, "salida (LED)", "<b>1</b> = suena (LED encendido)")]
    filas_v = ""
    for v, nodo, que, val in variables:
        estilo = (f'style="background:{NODE_FILL[nodo]};color:{NODE_INK[nodo]};border-color:{NODE_INK[nodo]}"'
                  if nodo else 'style="background:#fde2e1;color:#a51d1d;border-color:#a51d1d"')
        filas_v += f'<tr><td class="v"><span class="np2" {estilo}>{v}</span></td><td>{que}<br>{val}</td></tr>'
    puertas = [("U1·1", f"{NSEL} = {ov('SEL·SEL')}", "1, 2 → 3"), ("U1·4", f"P = {ov(NSEL + '·N1')}", "13, 12 → 11"),
               ("U1·2", f"Q = {ov('SEL·N2')}", "4, 5 → 6"), ("U1·3", f"M = {ov('P·Q')}", "10, 9 → 8"),
               ("U2·1", f"{NH} = {ov('H·H')}", "1, 2 → 3"), ("U2·4", f"R = {ov('M·' + NH)}", "13, 12 → 11"),
               ("U2·3", f"ALARMA = {ov('R·R')}", "10, 9 → 8")]
    filas_g = "".join(f'<tr><td class="g">{g}</td><td>{f}</td><td>{p}</td></tr>' for g, f, p in puertas)
    return f"""
<section class="page">
  {encabezado("Problema 1.2 · diseño", "Alarma con selector de sensor y habilitación",
              '<span class="chip">Entradas: H, SEL, N1 y N2</span><span class="chip">Salida: ALARMA</span>'
              '<span class="chip k">7 NAND · 2 × 7400</span>')}
  <div class="dgrid d12">
    <div class="dcol">
      <div class="card">
        <h2>1 · Variables</h2>
        <table class="vars">{filas_v}</table>
      </div>
      <div class="callout c2"><b class="t">¿Por qué la alarma se habilita con H = 0?</b>
        Con el circuito de entrada de la hoja (10 kΩ a +5 V e interruptor a tierra), un interruptor
        <b>cerrado</b> pone la entrada en <b>0</b>. La hoja pide que el de habilitación esté cerrado para que la
        alarma pueda sonar, así que la alarma solo suena con H = 0 y en la ecuación aparece {NH}.</div>
      <p class="nota2" style="margin-top:0">Si en tu clase toman H = 1 como «cerrado», quita la NAND U2·1 y lleva H
        directo al pin 12 de U2: ALARMA = H·M.</p>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>2 · Tabla de verdad</h2>
        <table class="tvd c16"><tr><th>H</th><th>SEL</th><th>N1</th><th>N2</th><th>AL.</th>
          <th style="text-align:left">Producto</th></tr>{filas_tv}</table>
      </div>
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates"><tr><th>Comp.</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <div style="display:grid;grid-template-columns:178px 1fr;gap:12px;align-items:start">
          <div>
            <h2>3 · Mapa de Karnaugh</h2>
            {svg_karnaugh()}
          </div>
          <div>
            <h2>Suma de productos</h2>
            <div class="eq">ALARMA = <span class="g1t">{NH}·{NSEL}·N1</span> + <span class="g2t">{NH}·SEL·N2</span>
            </div>
            <p class="t"><b class="g1t">Verde</b>: H = 0, SEL = 0 y N1 = 1 (N2 no importa). <b class="g2t">Azul</b>:
              H = 0, SEL = 1 y N2 = 1 (N1 no importa). Los dos productos tienen {NH}; se factoriza porque el 7400
              solo tiene NAND de 2 entradas:</p>
            <div class="eq"><div>ALARMA = {NH}·M</div><div>M = {NSEL}·N1 + SEL·N2</div></div>
          </div>
        </div>
      </div>
      <div class="card">
        <h2>4 · Doble complemento y De Morgan · circuito solo con NAND</h2>
        <div class="eq"><div>M = {ov(ov(NSEL + '·N1 + SEL·N2'))} = {ov(ov(NSEL + '·N1') + '·' + ov('SEL·N2'))}
          <small>(selector: M es el sensor elegido)</small></div>
          <div>ALARMA = {ov(ov(NH + '·M'))} <small>(NAND y luego NAND con las entradas unidas)</small></div></div>
        {esquema_12_completo()}
      </div>
    </div>
  </div>
  {pie(3)}
</section>"""


def pagina_paso1(pagina):
    paso = PASOS[0]
    filas = [
        ("Fuente", "roja en el riel rojo de arriba", "5.0 V"),
        ("Interruptor 1 a 4", f"roja en {c('C3')}, {c('C4')}, {c('C5')} o {c('C6')}", "OFF: 5 V · ON: 0 V"),
        ("U1 (aún sin chip)", f"roja en {c('B11')} (pin 14), negra en {c('I17')} (pin 7)", "5.0 V"),
        ("U2 (aún sin chip)", f"roja en {c('B22')} (pin 14), negra en {c('I28')} (pin 7)", "5.0 V"),
        ("Cada LED", f"cable de prueba del riel rojo de arriba a {c('B32')}, {c('B34')} o {c('B38')}", "enciende"),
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
      <p class="mide">Interruptores: <b>1</b> = A o H · <b>2</b> = B o SEL · <b>3</b> = N1 · <b>4</b> = N2 (en el
        1.1 el 3 y el 4 no se usan).</p>
    </div>
    <div class="panel">
      <h2>Conexiones (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
    </div>
    <div class="panel">
      <h2>Verifica antes de seguir</h2>
      <table class="ver"><tr><th>Qué</th><th>Multímetro en V⎓</th><th>Debe dar</th></tr>{ver}</table>
      <p class="mide">La negra va en el riel azul de abajo, salvo al revisar U1 y U2: ahí va en la columna del pin
        7. Mide <b>antes</b> de poner los chips; luego apaga la fuente y colócalos. Si un LED no enciende, está al
        revés: la pata larga va hacia la resistencia.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def esquema_io():
    o = [s_txt(42, 12, "+5 V", "sn", "middle", NODE_INK["+5V"]), s_linea((42, 16), (42, 20)),
         base.s_res_v(42, 20, 58), s_txt(52, 36, "R1", "sl", "start"), s_txt(52, 46, "10 kΩ", "sv", "start"),
         s_linea((42, 58), (42, 66)), s_punto(42, 66), s_linea((42, 66), (78, 66)), s_terminal(81, 66),
         s_txt(88, 64, "x", "sl", "start"), s_txt(88, 74, "entrada", "sv", "start"),
         s_linea((42, 66), (42, 80)), '<circle cx="42" cy="81.5" r="1.8" class="st"/>',
         '<line x1="42" y1="98" x2="51" y2="83" class="sw"/>', '<circle cx="42" cy="98" r="1.8" class="st"/>',
         s_txt(52, 92, "S1", "sl", "start"), s_txt(52, 101, "(minidip)", "sv", "start"),
         s_linea((42, 99.8), (42, 108)), base.s_tierra(42, 108),
         s_txt(42, 128, "ENTRADA", "szt2"),
         s_terminal(150, 30), s_txt(150, 21, "y", "sl"), s_txt(150, 44, "salida", "sv"),
         s_txt(150, 53, "de una NAND", "sv"),
         s_linea((153.2, 30), (162, 30)), s_res_h(162, 202, 30), s_txt(182, 19, "R2 · 330 Ω", "sv"),
         s_linea((202, 30), (216, 30)), s_diodo_v(216, 30, 62), s_flechas(216, 30),
         s_txt(207, 52, "LED", "sl", "end"), base.s_tierra(216, 62),
         s_txt(184, 128, "SALIDA", "szt2")]
    return svg("0 0 250 134", o, "esq")


def pagina_circuito(paso, pagina):
    ci = CIRCUITOS[paso["num"]]
    titulo_tabla = f"Tabla de verdad · {ci['led']}"
    clase = "bottom pc p4" if paso["num"] == 4 else "bottom pc"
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
      <h2>{titulo_tabla}</h2>
      {ci["tabla"]()}
      <p class="mide"><b>0</b> = interruptor en ON · <b>1</b> = en OFF. {ci["mide"]}
        Un 1 marca ≈ 3 a 3.5 V y un 0, menos de 0.4 V.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_final(pagina):
    filas_s = ""
    for a, b in AB:
        cc, s = a * b, a ^ b
        filas_s += (f'<tr><td class="e">{a}</td><td class="e">{b}</td><td>{a} + {b} = {a + b}</td>'
                    f'<td>{led(cc)} <b>{cc}</b></td><td>{led(s)} <b>{s}</b></td><td class="m"></td>'
                    f'<td class="m"></td></tr>')
    filas_a = ""
    for h, s, n1, n2 in COMB4:
        v = alarma(h, s, n1, n2)
        sep = ' class="sep"' if (h, s, n1, n2) == (1, 0, 0, 0) else ""
        filas_a += (f'<tr{sep}><td class="e">{h}</td><td class="e">{s}</td><td class="e">{n1}</td>'
                    f'<td class="e">{n2}</td><td>{led(v)} <b>{v}</b></td><td class="m"></td></tr>')
    niveles = [("Entrada con el interruptor en OFF (1)", "≥ 2 V (≈ 4 a 5 V)"),
               ("Entrada con el interruptor en ON (0)", "≤ 0.8 V (≈ 0 V)"),
               ("Salida en 1 (LED encendido)", "≥ 2.4 V (≈ 3 a 3.5 V)"),
               ("Salida en 0 (LED apagado)", "≤ 0.4 V (≈ 0.1 a 0.3 V)")]
    filas_niv = "".join(f'<tr><td>{a}</td><td class="esp">{b}</td><td class="m"></td></tr>' for a, b in niveles)
    demo = [((1, 0, 1, 1), "H abierto: no suena aunque los sensores detecten"),
            ((0, 0, 1, 0), "H cerrado y SEL = 0: suena por el sensor 1"),
            ((0, 1, 1, 0), "SEL = 1: ahora escucha al sensor 2, que no detecta"),
            ((0, 1, 1, 1), "el sensor 2 detecta: suena")]
    filas_demo = ""
    for (hh, s, n1, n2), que in demo:
        v = alarma(hh, s, n1, n2)
        filas_demo += ("<tr>" + "".join(f'<td><b>{x}</b></td>' for x in (hh, s, n1, n2))
                       + f'<td>{led(v)}</td><td class="q">{que}</td></tr>')
    return f"""
<section class="page">
  {encabezado("Para el reporte", "Tablas completas, fallas y niveles lógicos",
              '<span class="chip">1.1: interruptores 1 y 2</span><span class="chip">1.2: interruptores 1 a 4</span>'
              '<span class="chip k">0 = ON · 1 = OFF</span>')}
  <div class="grid-r">
    <div class="dcol">
      <div class="panel">
        <h2>1.1 · Sumador: LEDs C y S</h2>
        <table class="tv"><tr><th>A</th><th>B</th><th>Suma</th><th>LED C</th><th>LED S</th><th>C medido</th>
          <th>S medido</th></tr>{filas_s}</table>
        <p class="mide">Los dos LEDs se leen como un número binario: C a la izquierda y S a la derecha.</p>
      </div>
      <div class="panel">
        <h2>Niveles lógicos medidos (TTL)</h2>
        <table class="ver"><tr><th>Qué mides</th><th>TTL pide (típico)</th><th>Medido</th></tr>{filas_niv}</table>
        <p class="mide">Con un LED conectado, un 1 en la salida baja a unos 3 V; es normal.</p>
      </div>
      <div class="panel">
        <h2>Demostración rápida de la alarma</h2>
        <table class="demo"><tr><th>H</th><th>SEL</th><th>N1</th><th>N2</th><th>LED</th>
          <th style="text-align:left">Qué muestra</th></tr>{filas_demo}</table>
      </div>
    </div>
    <div class="panel">
      <h2>1.2 · Alarma: las 16 combinaciones</h2>
      <table class="tv c16"><tr><th>H</th><th>SEL</th><th>N1</th><th>N2</th><th>ALARMA</th><th>Medido</th></tr>
        {filas_a}</table>
      <p class="mide">Con H = 1 (interruptor 1 en OFF, abierto) la alarma nunca suena.</p>
    </div>
    <div class="panel">
      <h2>Si algo no funciona</h2>
      <ul class="reglas">
        <li><b>Ningún LED enciende:</b> mide la fuente (5 V entre el riel rojo de arriba y el azul de abajo) y revisa
          los cables de los pines 14 y 7 de cada chip.</li>
        <li><b>Un chip se calienta:</b> apaga la fuente; el chip está al revés (revisa la muesca) o tiene el +5 V y
          la GND cambiados.</li>
        <li><b>Un LED nunca enciende:</b> está al revés (la pata larga va hacia la resistencia) o no le llega su
          cable naranja.</li>
        <li><b>Una salida no cambia con una entrada:</b> falta el cable de esa entrada; en TTL una entrada al aire
          (sin cable) vale 1. Revisa los puentes de los inversores (dos entradas unidas).</li>
        <li><b>S sale como una OR</b> (enciende con A = B = 1): falta un cable de {NA} o {NB} (los amarillos por
          encima de U1).</li>
        <li><b>La alarma suena con H en OFF:</b> revisa el inversor de H (U2, pines 1 y 2 unidos, y el cable de
          {c('G24')} a {c('D24')}).</li>
        <li><b>La alarma no hace caso a SEL:</b> mide M en el pin 8 de U1 con la tabla del paso 4.</li>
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
    cuerpo = "".join(paginas).replace("V⎓", "V" + base.DC).replace("⎓", base.DC)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Circuitos combinacionales con NAND · protoboard</title>'
            f'<style>{base.CSS}{CSS_EXTRA}{CSS_NAND}</style></head><body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "nand.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "nand.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
