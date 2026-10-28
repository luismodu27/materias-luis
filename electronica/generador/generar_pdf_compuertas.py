#!/usr/bin/env python3
"""Genera «protoboard_compuertas_ttl.pdf».

Práctica 1 de Electrónica Digital: compuertas lógicas TTL (74XX) con dos
7400 (cuatro NAND de 2 entradas cada uno). Los cuatro circuitos del
procedimiento (la NAND sola y los incisos a, b y c, hechos solo con NAND)
quedan armados al mismo tiempo en el protoboard, cada uno con su LED, y
comparten los interruptores A, B y C del minidip.

Reutiliza el dibujo del protoboard de generar_pdf_protoboard.py.

Uso:
    python3 generar_pdf_compuertas.py          # escribe el PDF en ../
    python3 generar_pdf_compuertas.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import subprocess
import tempfile
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_protoboard import (
    FL, NODE_FILL, NODE_INK, NODE_TXT, RAIL_Y, RES, ROW_Y, WIRE, _resistor, bw, c, hole, hx, n, pin, rail,
    ruta_riel, s_diodo_v, s_linea, s_punto, s_res_h, s_res_v, s_terminal, s_tierra, s_txt, svg, svg_badge,
    svg_cable, svg_etiquetas_rieles, svg_explicacion, svg_protoboard)

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_compuertas_ttl.pdf"
TOTAL_PAGINAS = 7

NCOL = 40                                   # columnas dibujadas (y usadas)
W = bw(NCOL)
DIP_COL = 3                                 # minidip: interruptores 1 a 4 en las columnas 3 a 6
U1, U2 = 11, 22                             # columna del pin 1 de cada 7400
LED_COL = {1: 32, 2: 34, 3: 36, 4: 38}      # columna de cada LED (y de su resistor de 330 Ω)

RES["10 kΩ"] = ["café", "negro", "naranja", "dorado"]
RES["330 Ω"] = ["naranja", "naranja", "café", "dorado"]
WIRE.update({"verde": ("#2e9e48", "#1b6b31"), "morado": ("#8a45c9", "#5b2a8a"),
             "naranja": ("#f07c1b", "#a14d06")})
NODE_FILL.update({"A": "#c8eccd", "B": "#cfe0fb", "C": "#e3d1f6"})
NODE_INK.update({"A": "#1b7534", "B": "#1b4fa8", "C": "#6b3aa3"})
NODE_TXT.update({"A": "A", "B": "B", "C": "C"})


def pata_ci(k, p):
    """Orificio del pin p de un CI de 14 patas con el pin 1 en la columna k (muesca a la izquierda)."""
    return f"F{k + p - 1}" if p <= 7 else f"E{k + 14 - p}"


# ─────────────────────────────────────────────────────────────────────────────
# Rutas de los cables (corren por los espacios entre filas)
# ─────────────────────────────────────────────────────────────────────────────
def r(a, b, y):
    """De a a b por el carril y (los dos orificios en la misma mitad del protoboard)."""
    (xa, ya), (xb, yb) = hole(a), hole(b)
    return [(xa, ya), (xa, y), (xb, y), (xb, yb)]


def r2(a, b, y1, xc, y2):
    """De a a b cambiando de carril en x = xc (para cruzar el canal central)."""
    (xa, ya), (xb, yb) = hole(a), hole(b)
    return [(xa, ya), (xa, y1), (xc, y1), (xc, y2), (xb, y2), (xb, yb)]


def sobre_ci(a, b):
    """Del orificio a (mitad de abajo) al b (mitad de arriba) pasando por encima del chip."""
    return r2(a, b, 121, hx(int(a[1:])) + 5, 81)


def recto(a, b):
    return [hole(a), hole(b)]


# ─────────────────────────────────────────────────────────────────────────────
# Piezas: CI 7400, minidip, resistores de pie, LEDs, fuente
# ─────────────────────────────────────────────────────────────────────────────
YT, YB = 89, 113                             # bordes del cuerpo de los CI


def svg_ci(k, nombre, tipo="7400"):
    x0, x1 = hx(k) - 5.5, hx(k + 6) + 5.5
    o = []
    for p in range(1, 15):
        x, y = hole(pata_ci(k, p))
        y_a, y_b = (YB - 0.5, y + 1.6) if p <= 7 else (y - 1.6, YT + 0.5)
        o.append(f'<rect x="{n(x - 1.6)}" y="{n(y_a)}" width="3.2" height="{n(y_b - y_a)}" class="cipin"/>')
    o.append(f'<rect x="{n(x0)}" y="{YT}" width="{n(x1 - x0)}" height="{YB - YT}" rx="1.6" class="cib"/>')
    o.append(f'<path d="M{n(x0)},{(YT + YB) / 2 - 3.4} a3.4,3.4 0 0 1 0,6.8 Z" class="cimu"/>')
    for p in range(1, 15):
        x, _ = hole(pata_ci(k, p))
        o.append(f'<text x="{n(x)}" y="{YB - 3.2 if p <= 7 else YT + 3.4}" class="cinum">{p}</text>')
    o.append(f'<text x="{n(x0 + 7)}" y="{(YT + YB) / 2 - 0.6}" class="cilbl">{nombre}</text>'
             f'<text x="{n(x0 + 7)}" y="{(YT + YB) / 2 + 4.6}" class="cilbl2">{tipo}</text>')
    return "".join(o)


def svg_dip(k, nint=4):
    x0, x1 = hx(k) - 5, hx(k + nint - 1) + 5
    o = []
    for i in range(nint):
        x = hx(k + i)
        for y_a, y_b in ((ROW_Y["E"] - 1.6, YT + 0.5), (YB - 0.5, ROW_Y["F"] + 1.6)):
            o.append(f'<rect x="{n(x - 1.6)}" y="{n(y_a)}" width="3.2" height="{n(y_b - y_a)}" class="cipin"/>')
    o.append(f'<rect x="{n(x0)}" y="{YT - 1}" width="{n(x1 - x0)}" height="{YB - YT + 2}" rx="1.4" class="dipb"/>')
    o.append(f'<text x="{n((x0 + x1) / 2)}" y="{YT + 2.2}" class="dipt">ON ▲</text>')
    for i in range(nint):
        x = hx(k + i)
        o.append(f'<rect x="{n(x - 2.6)}" y="{YT + 5}" width="5.2" height="13" rx="0.8" class="dips"/>'
                 f'<rect x="{n(x - 2.1)}" y="{YT + 12}" width="4.2" height="5.4" rx="0.6" class="dipl"/>'
                 f'<text x="{n(x)}" y="{YB - 2.4}" class="dipt">{i + 1}</text>')
    return "".join(o)


def svg_res_v(col, y1, y2, valor):
    """Resistor vertical en la columna col, de y1 a y2 (de pie, o cruzando el canal)."""
    x, yc = hx(col), (y1 + y2) / 2
    g = _resistor(x - (y2 - y1) / 2, x + (y2 - y1) / 2, yc, valor)
    return f'<g transform="rotate(90 {n(x)} {n(yc)})">{g}</g>' + pin(x, y1) + pin(x, y2)


def svg_led(col, ya, yk):
    """LED visto desde arriba: ánodo (pata larga) en ya, cátodo (lado plano) en yk."""
    x, yc = hx(col), yk - 11          # el cuerpo tapa el riel rojo de abajo: la pata corta llega al azul
    rr = 5
    plano = yc + 3.2
    cuerpo = (f"M{n(x - 3.9)},{n(plano)} A{rr},{rr} 0 1 1 {n(x + 3.9)},{n(plano)} Z")
    return (f'<path d="M{x},{ya} L{x},{ya + 3} L{x + 1.6},{ya + 4.4} L{x},{ya + 5.8} L{x},{yc}" class="pata"/>'
            f'<line x1="{x}" y1="{yc}" x2="{x}" y2="{yk}" class="pata"/>'
            f'<path d="{cuerpo}" class="ledb"/>'
            f'<ellipse cx="{n(x - 1.7)}" cy="{n(yc - 2.1)}" rx="1.4" ry="1" class="ledh"/>'
            f'<line x1="{n(x - 3.9)}" y1="{n(plano)}" x2="{n(x + 3.9)}" y2="{n(plano)}" class="ledp"/>'
            + pin(x, ya) + pin(x, yk))


def svg_fuente(x, y):
    """Fuente de 5 V con su + al riel rojo de arriba y su − al riel azul de abajo."""
    w = 78
    tx = x + w - 9
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="50" rx="5" class="fte"/>',
         f'<text x="{x + 6}" y="{y + 8.5}" class="ftit">FUENTE 5 V</text>',
         f'<rect x="{x + 6}" y="{y + 14}" width="42" height="15" rx="2" class="lcdf"/>',
         f'<text x="{x + 45}" y="{y + 21.8}" class="lcdft">5.00 V</text>',
         f'<text x="{tx - 7}" y="{y + 17}" class="ftpm">+</text>',
         f'<text x="{tx - 7}" y="{y + 34}" class="ftpm">−</text>']
    for ty, destino, (main, dark) in ((y + 17, ("T+", 1), WIRE["rojo"]), (y + 34, ("B-", 1), WIRE["negro"])):
        rx, ry = rail(*destino)
        d = f"M{tx},{ty} C{tx + 30},{ty} {rx - 30},{ry} {rx},{ry}"
        o.append(f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="2.3" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{main}" stroke-width="1.6" stroke-linecap="round"/>'
                 f'<circle cx="{rx}" cy="{ry}" r="1.4" class="punta"/>'
                 f'<circle cx="{tx}" cy="{ty}" r="3.4" fill="{main}" stroke="{dark}" stroke-width="0.6"/>')
    return "".join(o)


def dibujar(it):
    t = it["t"]
    if t == "cable":
        return svg_cable(it["ruta"], it["color"])
    if t == "ci":
        return svg_ci(it["k"], it["nombre"])
    if t == "dip":
        return svg_dip(it["k"])
    if t == "res":
        return "".join(svg_res_v(col, y1, y2, it["valor"]) for col, y1, y2 in it["pos"])
    if t == "led":
        return "".join(svg_led(col, ROW_Y["J"], RAIL_Y["B-"]) for col in it["cols"])
    if t == "fuente":
        return svg_fuente(-104, 70)
    raise ValueError(t)


def badge_auto(ruta):
    """Punto medio del tramo horizontal más largo de un cable."""
    tramos = [(abs(b[0] - a[0]), a, b) for a, b in zip(ruta, ruta[1:]) if a[1] == b[1]]
    if not tramos:
        (xa, ya), (xb, yb) = ruta[0], ruta[-1]
        return (xa + xb) / 2 + 5, (ya + yb) / 2
    _, a, b = max(tramos)
    return (a[0] + b[0]) / 2, a[1]


# ─────────────────────────────────────────────────────────────────────────────
# Pasos del armado
# ─────────────────────────────────────────────────────────────────────────────
def cable(color):
    nombres = {"rojo": "Cable rojo", "negro": "Cable negro", "verde": "Cable verde (A)",
               "azul": "Cable azul (B)", "morado": "Cable morado (C)", "amarillo": "Cable amarillo",
               "naranja": "Cable naranja"}
    return f'<span class="sw-{color}"></span>{nombres[color]}'


def ov(x):
    return f'<span class="ov">{x}</span>'


def ov2(x):
    return f'<span class="ov2">{x}</span>'


PASOS = [
    dict(
        num=1, kicker="Paso 1 del procedimiento", titulo="Circuitos de entrada y salida",
        chips=["Entradas A, B y C: minidip + 10 kΩ", "Salidas: 330 Ω + LED", "Todavía sin chips"],
        items=[
            dict(t="fuente", n=1, badge=(-106, 68)),
            dict(t="dip", k=DIP_COL, n=2, badge=(hx(2) - 1, 101)),
            dict(t="res", valor="10 kΩ", pos=[(c_, RAIL_Y["T+"], ROW_Y["A"]) for c_ in (3, 4, 5)], n=3,
                 badge=(hx(6) + 3, 28)),
            dict(t="cable", color="negro", ruta=ruta_riel("J3", "B-", 1), n=4, badge=(hx(7) - 1, 176)),
            dict(t="cable", color="negro", ruta=ruta_riel("J4", "B-", 1)),
            dict(t="cable", color="negro", ruta=ruta_riel("J5", "B-", 1)),
            dict(t="res", valor="330 Ω", pos=[(c_, ROW_Y["D"], ROW_Y["G"]) for c_ in LED_COL.values()], n=5,
                 badge=(hx(39) + 3, 101)),
            dict(t="led", cols=list(LED_COL.values()), n=6, badge=(hx(39) + 3, 174)),
        ],
        pasos=[
            (1, "Fuente 5 V", f"<b>apagada</b>; terminal + {FL} riel rojo de arriba, terminal − {FL} riel azul de "
                              "abajo (GND)"),
            (2, "Minidip", f"patas en {c('E3')}–{c('E6')} y {c('F3')}–{c('F6')} (cruza el canal), con "
                           "<b>ON hacia arriba</b>. Interruptores 1, 2 y 3 = A, B y C; el 4 no se usa"),
            (3, "3 × 10 kΩ", f"de pie: del riel rojo de arriba a {c('A3')}, {c('A4')} y {c('A5')}"),
            (4, cable("negro") + " × 3", f"{c('J3')}, {c('J4')} y {c('J5')} {FL} riel azul de abajo"),
            (5, "4 × 330 Ω", f"{c('D32')}–{c('G32')}, {c('D34')}–{c('G34')}, {c('D36')}–{c('G36')} y "
                             f"{c('D38')}–{c('G38')} (cruzan el canal)"),
            (6, "4 LEDs", f"pata larga (ánodo) en {c('J32')}, {c('J34')}, {c('J36')} y {c('J38')}; pata corta "
                          "(lado plano) en el riel azul de abajo"),
        ],
    ),
    dict(
        num=2, kicker="Paso 2 · U1, compuerta 4", titulo="Compuerta NAND",
        chips=["U1: pines 12 y 13 → 11", "Salida en el LED1", "f = (A·B)′"],
        items=[
            dict(t="ci", k=U1, nombre="U1", n=1, badge=(hx(U1) - 9, 101)),
            dict(t="cable", color="rojo", ruta=ruta_riel("A11", "T+", -1), n=2, badge=(hx(9) + 1, 30)),
            dict(t="cable", color="negro", ruta=ruta_riel("J17", "B-", 1), n=3, badge=(hx(19) + 1, 176)),
            dict(t="cable", color="verde", ruta=r("B3", "B13", 51), n=4),
            dict(t="cable", color="azul", ruta=r("B4", "C12", 61), n=5),
            dict(t="cable", color="naranja", ruta=r("B14", "B32", 51), n=6),
        ],
        pasos=[
            (1, "U1 · 7400", f"muesca a la izquierda: pin 1 en {c('F11')} … pin 7 en {c('F17')}; "
                             f"pin 8 en {c('E17')} … pin 14 en {c('E11')}"),
            (2, cable("rojo"), f"{c('A11')} (pin 14) {FL} riel rojo de arriba (+5 V)"),
            (3, cable("negro"), f"{c('J17')} (pin 7) {FL} riel azul de abajo (GND)"),
            (4, cable("verde"), f"{c('B3')} {FL} {c('B13')} (pin 12)"),
            (5, cable("azul"), f"{c('B4')} {FL} {c('C12')} (pin 13)"),
            (6, cable("naranja"), f"{c('B14')} (pin 11 = f) {FL} {c('B32')} (LED1)"),
        ],
    ),
    dict(
        num=3, kicker="Paso 3 a) · U2, compuertas 1 y 4", titulo="NAND seguida de una NAND como inversor",
        chips=["U2: 1, 2 → 3 y 12, 13 → 11", "Salida en el LED2", "f = A·B (AND)"],
        items=[
            dict(t="ci", k=U2, nombre="U2", n=1, badge=(hx(U2) - 9, 101)),
            dict(t="cable", color="rojo", ruta=ruta_riel("A22", "T+", -1), n=2, badge=(hx(20) + 1, 30)),
            dict(t="cable", color="negro", ruta=ruta_riel("J28", "B-", 1), n=3, badge=(hx(30) + 1, 176)),
            dict(t="cable", color="verde", ruta=r2("D3", "G2", 81, 27, 121), n=4, badge=(19, 101)),
            dict(t="cable", color="azul", ruta=r2("D4", "G8", 81, 87, 121), n=5, badge=(hx(7) - 2, 101)),
            dict(t="cable", color="verde", ruta=r("I2", "I22", 151), n=6),
            dict(t="cable", color="azul", ruta=r("H8", "H23", 141), n=7),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G24", "D24"), n=8, badge=(hx(24) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=recto("C23", "C24"), n=9, badge=(hx(23) + 5, 61)),
            dict(t="cable", color="naranja", ruta=r("A25", "A34", 40), n=10),
        ],
        pasos=[
            (1, "U2 · 7400", f"muesca a la izquierda: pin 1 en {c('F22')}, pin 14 en {c('E22')}"),
            (2, cable("rojo"), f"{c('A22')} (pin 14) {FL} riel rojo de arriba (+5 V)"),
            (3, cable("negro"), f"{c('J28')} (pin 7) {FL} riel azul de abajo (GND)"),
            (4, cable("verde"), f"{c('D3')} {FL} {c('G2')} (lleva A a la mitad de abajo)"),
            (5, cable("azul"), f"{c('D4')} {FL} {c('G8')} (lleva B a la mitad de abajo)"),
            (6, cable("verde"), f"{c('I2')} {FL} {c('I22')} (pin 1)"),
            (7, cable("azul"), f"{c('H8')} {FL} {c('H23')} (pin 2)"),
            (8, cable("amarillo"), f"{c('G24')} (pin 3) {FL} {c('D24')} (pin 12), por encima del chip"),
            (9, cable("amarillo"), f"{c('C23')} {FL} {c('C24')} (une los pines 13 y 12)"),
            (10, cable("naranja"), f"{c('A25')} (pin 11 = f) {FL} {c('A34')} (LED2)"),
        ],
    ),
    dict(
        num=4, kicker="Paso 3 b) · U1, compuertas 1, 2 y 3", titulo="Dos NAND como inversores y una NAND",
        chips=["U1: 1, 2 → 3 · 4, 5 → 6 · 9, 10 → 8", "Salida en el LED3", "f = A + B (OR)"],
        items=[
            dict(t="cable", color="verde", ruta=r("H2", "H11", 131), n=1),
            dict(t="cable", color="verde", ruta=recto("G11", "G12"), n=2, badge=(hx(11) + 5, 121)),
            dict(t="cable", color="azul", ruta=r("J8", "J14", 161), n=3),
            dict(t="cable", color="azul", ruta=recto("G14", "G15"), n=4, badge=(hx(14) + 5, 131.5)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G13", "D15"), n=5, badge=(hx(13) + 5, 69)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G16", "D16"), n=6, badge=(hx(16) + 5, 69)),
            dict(t="cable", color="naranja", ruta=r("C17", "C36", 61), n=7),
        ],
        pasos=[
            (1, cable("verde"), f"{c('H2')} {FL} {c('H11')} (pin 1)"),
            (2, cable("verde"), f"{c('G11')} {FL} {c('G12')} (une los pines 1 y 2)"),
            (3, cable("azul"), f"{c('J8')} {FL} {c('J14')} (pin 4)"),
            (4, cable("azul"), f"{c('G14')} {FL} {c('G15')} (une los pines 4 y 5)"),
            (5, cable("amarillo"), f"{c('G13')} (pin 3) {FL} {c('D15')} (pin 10), por encima del chip"),
            (6, cable("amarillo"), f"{c('G16')} (pin 6) {FL} {c('D16')} (pin 9), por encima del chip"),
            (7, cable("naranja"), f"{c('C17')} (pin 8 = f) {FL} {c('C36')} (LED3)"),
        ],
    ),
    dict(
        num=5, kicker="Paso 3 c) · U2, compuertas 2 y 3", titulo="NAND de A y B, y NAND con C",
        chips=["U2: 4, 5 → 6 y 9, 10 → 8", "Salida en el LED4", "f = A·B + C′"],
        items=[
            dict(t="cable", color="verde", ruta=r("H22", "H25", 131), n=1),
            dict(t="cable", color="azul", ruta=r("I23", "I26", 151), n=2),
            dict(t="cable", color="morado", ruta=r("C5", "D26", 71), n=3),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G27", "D27"), n=4, badge=(hx(27) + 5, 69)),
            dict(t="cable", color="naranja", ruta=r("D28", "C38", 71), n=5),
        ],
        pasos=[
            (1, cable("verde"), f"{c('H22')} {FL} {c('H25')} (pin 4)"),
            (2, cable("azul"), f"{c('I23')} {FL} {c('I26')} (pin 5)"),
            (3, cable("morado"), f"{c('C5')} {FL} {c('D26')} (pin 10)"),
            (4, cable("amarillo"), f"{c('G27')} (pin 6) {FL} {c('D27')} (pin 9), por encima del chip"),
            (5, cable("naranja"), f"{c('D28')} (pin 8 = f) {FL} {c('C38')} (LED4)"),
        ],
    ),
]

USADAS = [2, 3, 4, 5, 8, *range(U1, U1 + 7), *range(U2, U2 + 7), *LED_COL.values()]
FRANJAS = [(3, "arriba", "A"), (4, "arriba", "B"), (5, "arriba", "C")]
FRANJAS_ABAJO = [(2, "abajo", "A"), (8, "abajo", "B")]          # desde el paso 3 a)


def svg_leyenda(hasta):
    """Etiquetas fijas: qué es cada LED y qué columnas son A, B y C."""
    abajo = hasta >= 3
    o = []
    nombres = {1: "NAND", 2: "a) AND", 3: "b) OR", 4: "c)"}
    for i, col in LED_COL.items():
        o.append(f'<text x="{hx(col)}" y="{BH_TXT}" class="ledt">LED{i}</text>'
                 f'<text x="{hx(col)}" y="{BH_TXT + 6}" class="ledt2">{nombres[i]}</text>')
    x = W + 6
    o += [f'<text x="{x}" y="46" class="legt">ENTRADAS</text>',
          f'<rect x="{x}" y="51" width="7" height="5" rx="1.5" fill="{NODE_FILL["A"]}" stroke="{NODE_INK["A"]}" stroke-width=".4"/>',
          f'<text x="{x + 9}" y="53.6" class="legi" fill="{NODE_INK["A"]}">A</text>',
          f'<text x="{x + 15}" y="53.6" class="leg2">col. 3{" y 2" if abajo else ""}</text>',
          f'<rect x="{x}" y="59" width="7" height="5" rx="1.5" fill="{NODE_FILL["B"]}" stroke="{NODE_INK["B"]}" stroke-width=".4"/>',
          f'<text x="{x + 9}" y="61.6" class="legi" fill="{NODE_INK["B"]}">B</text>',
          f'<text x="{x + 15}" y="61.6" class="leg2">col. 4{" y 8" if abajo else ""}</text>',
          f'<rect x="{x}" y="67" width="7" height="5" rx="1.5" fill="{NODE_FILL["C"]}" stroke="{NODE_INK["C"]}" stroke-width=".4"/>',
          f'<text x="{x + 9}" y="69.6" class="legi" fill="{NODE_INK["C"]}">C</text>',
          f'<text x="{x + 15}" y="69.6" class="leg2">col. 5</text>',
          f'<text x="{x}" y="82" class="leg2">ON = 0 · OFF = 1</text>',
          f'<text x="{x}" y="128" class="legt">LED</text>',
          f'<text x="{x}" y="135" class="leg2">encendido = 1</text>',
          f'<text x="{x}" y="141" class="leg2">apagado = 0</text>']
    return "".join(o)


BH_TXT = 211


def svg_armado(hasta, badges=True):
    """Protoboard con los pasos 1..hasta; los anteriores al último van en gris."""
    franjas = FRANJAS + (FRANJAS_ABAJO if hasta >= 3 else [])
    o = [svg_protoboard(NCOL, usadas=USADAS, franjas=franjas),
         svg_etiquetas_rieles(W, {"T+": "+5V", "B-": "GND"}), svg_leyenda(hasta)]
    capas = {"ci": [], "res": [], "cable": []}
    insignias = []
    for paso in PASOS[:hasta]:
        actual = paso["num"] == hasta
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
def g_nand(x, y, etq="", w=24, h=18):
    """NAND con la parte plana en x y centro en y. Devuelve (svg, (entrada1, entrada2), salida)."""
    rr = h / 2
    d = f"M{x},{y - rr} H{x + w - rr} A{rr},{rr} 0 0 1 {x + w - rr},{y + rr} H{x} Z"
    o = [f'<path d="{d}" class="gnd"/>', f'<circle cx="{x + w + 2.3}" cy="{y}" r="2.3" class="gbub"/>']
    if etq:
        o.append(s_txt(x + w / 2 - 2, y + 2.8, etq, "gl"))
    return "".join(o), ((x, y - 5), (x, y + 5)), (x + w + 4.6, y)


def s_pin(x, y, t, anchor="middle"):
    return s_txt(x, y, t, "pn", anchor)


def s_entrada(x, y, nombre, nodo):
    return (s_terminal(x, y) + s_txt(x - 6, y + 3, nombre, "sn", "end", NODE_INK[nodo]))


def s_flechas(x, y):
    """Flechas de luz de un LED vertical que va de y a y + 32."""
    return "".join(f'<path d="M{x + 7},{y + dy} l5,-5 m-2.6,0 h2.6 v2.6" class="sw" style="stroke-width:1.1"/>'
                   for dy in (13, 20))


def s_led_salida(x, y, num):
    """De la salida en (x, y): 330 Ω, LED y tierra. Ocupa unos 70 de ancho."""
    xl = x + 62
    return (s_linea((x, y), (x + 8, y)) + s_res_h(x + 8, x + 48, y) + s_txt(x + 28, y - 9, "330 Ω", "sv")
            + s_linea((x + 48, y), (xl, y)) + s_diodo_v(xl, y, y + 32) + s_flechas(xl, y)
            + s_txt(xl - 9, y + 22, f"LED{num}", "sl", "end") + s_tierra(xl, y + 32))


def esquema_io():
    o = [s_txt(42, 12, "+5 V", "sn", "middle", NODE_INK["+5V"]), s_linea((42, 16), (42, 20)),
         s_res_v(42, 20, 58), s_txt(52, 36, "R1", "sl", "start"), s_txt(52, 46, "10 kΩ", "sv", "start"),
         s_linea((42, 58), (42, 66)), s_punto(42, 66), s_linea((42, 66), (78, 66)), s_terminal(81, 66),
         s_txt(88, 64, "x", "sl", "start"), s_txt(88, 74, "a A, B o C", "sv", "start"),
         s_linea((42, 66), (42, 80)), '<circle cx="42" cy="81.5" r="1.8" class="st"/>',
         '<line x1="42" y1="98" x2="51" y2="83" class="sw"/>', '<circle cx="42" cy="98" r="1.8" class="st"/>',
         s_txt(52, 92, "S1", "sl", "start"), s_txt(52, 101, "(minidip)", "sv", "start"),
         s_linea((42, 99.8), (42, 108)), s_tierra(42, 108),
         s_txt(42, 128, "ENTRADA", "szt2"),
         s_terminal(150, 30), s_txt(150, 21, "f", "sl"), s_txt(150, 44, "salida", "sv"),
         s_txt(150, 53, "de la NAND", "sv"),
         s_linea((153.2, 30), (162, 30)), s_res_h(162, 202, 30), s_txt(182, 19, "R2 · 330 Ω", "sv"),
         s_linea((202, 30), (216, 30)), s_diodo_v(216, 30, 62), s_flechas(216, 30),
         s_txt(207, 52, "LED", "sl", "end"), s_tierra(216, 62),
         s_txt(184, 128, "SALIDA", "szt2")]
    return svg("0 0 250 134", o, "esq")


def esquema_nand():
    g, (e1, e2), sal = g_nand(96, 52, "U1")
    o = [s_entrada(18, 36, "A", "A"), s_entrada(18, 68, "B", "B"), g,
         s_linea((21.2, 36), (80, 36), (80, e1[1]), e1), s_linea((21.2, 68), (80, 68), (80, e2[1]), e2),
         s_pin(88, e1[1] - 2.5, "12"), s_pin(88, e2[1] + 7.5, "13"), s_pin(sal[0] + 4, sal[1] - 4, "11"),
         s_led_salida(sal[0], sal[1], 1), s_txt(sal[0] + 4, sal[1] + 10, "f", "sl", "start")]
    return svg("0 0 222 100", o, "esq")


def esquema_and():
    g1, (a1, b1), s1 = g_nand(60, 52, "U2")
    g2, (a2, b2), s2 = g_nand(112, 52, "U2")
    xj = 100
    o = [s_entrada(14, 36, "A", "A"), s_entrada(14, 68, "B", "B"), g1, g2,
         s_linea((17.2, 36), (46, 36), (46, a1[1]), a1), s_linea((17.2, 68), (46, 68), (46, b1[1]), b1),
         s_pin(53, a1[1] - 2.5, "1"), s_pin(53, b1[1] + 7.5, "2"), s_pin(s1[0] + 3, s1[1] - 4, "3"),
         s_linea(s1, (xj, s1[1])), s_punto(xj, s1[1]),
         s_linea((xj, s1[1]), (xj, a2[1]), a2), s_linea((xj, s1[1]), (xj, b2[1]), b2),
         s_pin(106, a2[1] - 2.5, "12"), s_pin(106, b2[1] + 7.5, "13"), s_pin(s2[0] + 3, s2[1] - 4, "11"),
         s_led_salida(s2[0], s2[1], 2), s_txt(s2[0] + 4, s2[1] + 10, "f", "sl", "start")]
    return svg("0 0 222 100", o, "esq")


def esquema_or():
    g1, (a1, b1), s1 = g_nand(48, 26, "U1")
    g2, (a2, b2), s2 = g_nand(48, 78, "U1")
    g3, (a3, b3), s3 = g_nand(112, 52, "U1")
    o = [s_entrada(14, 26, "A", "A"), s_entrada(14, 78, "B", "B"), g1, g2, g3,
         s_linea((17.2, 26), (36, 26)), s_punto(36, 26), s_linea((36, 26), (36, a1[1]), a1),
         s_linea((36, 26), (36, b1[1]), b1),
         s_linea((17.2, 78), (36, 78)), s_punto(36, 78), s_linea((36, 78), (36, a2[1]), a2),
         s_linea((36, 78), (36, b2[1]), b2),
         s_pin(42, a1[1] - 2.5, "1"), s_pin(42, b1[1] + 7.5, "2"), s_pin(42, a2[1] - 2.5, "4"),
         s_pin(42, b2[1] + 7.5, "5"),
         s_pin(s1[0] + 3, s1[1] - 4, "3"), s_pin(s2[0] + 3, s2[1] + 9, "6"),
         s_linea(s1, (94, s1[1]), (94, a3[1]), a3), s_linea(s2, (94, s2[1]), (94, b3[1]), b3),
         s_pin(104, a3[1] - 2.5, "10"), s_pin(104, b3[1] + 7.5, "9"), s_pin(s3[0] + 3, s3[1] - 4, "8"),
         s_txt(s1[0] + 8, s1[1] + 10, "A′", "sv", "start"), s_txt(s2[0] + 8, s2[1] - 4, "B′", "sv", "start"),
         s_led_salida(s3[0], s3[1], 3), s_txt(s3[0] + 4, s3[1] + 10, "f", "sl", "start")]
    return svg("0 0 222 100", o, "esq")


def esquema_c():
    g1, (a1, b1), s1 = g_nand(58, 36, "U2")
    g2, (a2, b2), s2 = g_nand(112, 52, "U2")
    o = [s_entrada(14, 26, "A", "A"), s_entrada(14, 50, "B", "B"), s_entrada(14, 82, "C", "C"), g1, g2,
         s_linea((17.2, 26), (44, 26), (44, a1[1]), a1), s_linea((17.2, 50), (44, 50), (44, b1[1]), b1),
         s_pin(51, a1[1] - 2.5, "4"), s_pin(51, b1[1] + 7.5, "5"), s_pin(s1[0] + 3, s1[1] - 4, "6"),
         s_linea(s1, (98, s1[1]), (98, a2[1]), a2), s_linea((17.2, 82), (98, 82), (98, b2[1]), b2),
         s_pin(105, a2[1] - 2.5, "9"), s_pin(105, b2[1] + 7.5, "10"), s_pin(s2[0] + 3, s2[1] - 4, "8"),
         s_led_salida(s2[0], s2[1], 4), s_txt(s2[0] + 4, s2[1] + 10, "f", "sl", "start")]
    return svg("0 0 222 100", o, "esq")


# ─────────────────────────────────────────────────────────────────────────────
# Tablas de verdad
# ─────────────────────────────────────────────────────────────────────────────
def led(v):
    return f'<span class="led {"on" if v else "off"}"></span>'


def tabla(columnas, filas, n_entradas, col_led):
    """columnas: encabezados; filas: valores (0/1); la columna col_led se repite como LED."""
    th = "".join(f"<th>{t}</th>" for t in columnas) + "<th>LED</th><th>Medido</th>"
    cuerpo = ""
    for fila in filas:
        celdas = "".join(f'<td class="{"e" if i < n_entradas else "f" if i == col_led else "i"}">{v}</td>'
                         for i, v in enumerate(fila))
        cuerpo += f'<tr>{celdas}<td>{led(fila[col_led])}</td><td class="m"></td></tr>'
    return f'<table class="tv"><tr>{th}</tr>{cuerpo}</table>'


def nand(*v):
    return 0 if all(v) else 1


AB = [(a, b) for a in (0, 1) for b in (0, 1)]
ABC = [(a, b, c_) for a in (0, 1) for b in (0, 1) for c_ in (0, 1)]

CIRCUITOS = {
    2: dict(esquema=esquema_nand,
            tabla=lambda: tabla(["A", "B", "f"], [(a, b, nand(a, b)) for a, b in AB], 2, 2),
            expresion=f"f = {ov('A·B')}",
            explica="La salida es 0 solo cuando A y B valen 1: es la NAND (AND negada).",
            mide=f"Punta roja en {c('C14')} (pin 11) y negra en el riel azul de abajo.",
            ledn=1,
            prueba="Con A y B en OFF (A = B = 1) el LED1 se apaga; en las otras tres combinaciones enciende."),
    3: dict(esquema=esquema_and,
            tabla=lambda: tabla(["A", "B", f"X = {ov('A·B')}<br><small>pin 3</small>", "f<br><small>pin 11</small>"],
                                [(a, b, nand(a, b), 1 - nand(a, b)) for a, b in AB], 2, 3),
            expresion=f"f = {ov2(ov('A·B'))} = A·B",
            explica="La segunda NAND tiene sus dos entradas unidas: funciona como inversor (NOT) y quita la "
                    "negación. El circuito es una AND.",
            mide=f"f: roja en {c('B25')} (pin 11) · X: roja en {c('J24')} (pin 3); negra en GND.",
            ledn=2,
            prueba="El LED2 solo enciende con A y B en OFF (1 y 1): siempre hace lo contrario que el LED1."),
    4: dict(esquema=esquema_or,
            tabla=lambda: tabla(["A", "B", f"{ov('A')}<br><small>pin 3</small>", f"{ov('B')}<br><small>pin 6</small>",
                                 "f<br><small>pin 8</small>"],
                                [(a, b, 1 - a, 1 - b, nand(1 - a, 1 - b)) for a, b in AB], 2, 4),
            expresion=f"f = {ov2(ov('A') + '·' + ov('B'))} = A + B",
            explica="Las dos primeras NAND invierten A y B; por De Morgan, la NAND de A′ y B′ es A + B: "
                    "el circuito es una OR.",
            mide=f"f: roja en {c('D17')} (pin 8) · A′: {c('H13')} · B′: {c('H16')}; negra en GND.",
            ledn=3,
            prueba="El LED3 solo se apaga con A y B en ON (0 y 0)."),
    5: dict(esquema=esquema_c,
            tabla=lambda: tabla(["A", "B", "C", f"X = {ov('A·B')}<br><small>pin 6</small>", "f<br><small>pin 8</small>"],
                                [(a, b, c_, nand(a, b), nand(nand(a, b), c_)) for a, b, c_ in ABC], 3, 4),
            expresion=f"f = {ov2(ov('A·B') + '·C')} = A·B + {ov('C')}",
            explica="Por De Morgan, la NAND de X y C es X′ + C′ = A·B + C′: la salida vale 1 si A y B "
                    "valen 1, o si C vale 0.",
            mide=f"f: roja en {c('A28')} (pin 8) · X: {c('J27')} (pin 6); negra en GND.",
            ledn=4,
            prueba="Con C en ON (C = 0) el LED4 siempre enciende; con C en OFF (C = 1) hace lo mismo que el LED2."),
}


# ─────────────────────────────────────────────────────────────────────────────
# Figura del 7400 (pines y compuertas por dentro)
# ─────────────────────────────────────────────────────────────────────────────
def svg_7400():
    x0, dx = 50, 30
    yt, yb = 42, 112
    xs = [x0 + i * dx for i in range(7)]
    o = [f'<rect x="{x0 - 16}" y="{yt}" width="{6 * dx + 32}" height="{yb - yt}" rx="4" class="fic"/>',
         f'<path d="M{x0 - 16},{(yt + yb) / 2 - 7} a7,7 0 0 1 0,14 Z" fill="#fff" stroke="#1f2328" stroke-width="1"/>']
    arriba = [14, 13, 12, 11, 10, 9, 8]
    abajo = [1, 2, 3, 4, 5, 6, 7]
    nombres = {14: "Vcc", 13: "4B", 12: "4A", 11: "4Y", 10: "3B", 9: "3A", 8: "3Y",
               1: "1A", 2: "1B", 3: "1Y", 4: "2A", 5: "2B", 6: "2Y", 7: "GND"}
    for x, p in zip(xs, arriba):
        o.append(f'<rect x="{x - 5}" y="{yt - 12}" width="10" height="12" class="fpin"/>'
                 f'<text x="{x}" y="{yt - 5.2}" class="fpn">{p}</text>'
                 f'<text x="{x}" y="{yt - 16}" class="fpl">{nombres[p]}</text>')
    for x, p in zip(xs, abajo):
        o.append(f'<rect x="{x - 5}" y="{yb}" width="10" height="12" class="fpin"/>'
                 f'<text x="{x}" y="{yb + 7.4}" class="fpn">{p}</text>'
                 f'<text x="{x}" y="{yb + 21}" class="fpl">{nombres[p]}</text>')

    def compuerta(xa, xb, xs_, y, arriba_):
        g, (e1, e2), s = g_nand(xb + 6, y, w=16, h=13)
        lado = -1 if arriba_ else 1
        borde = yt if arriba_ else yb
        e_cerca, e_lejos = (e1, e2) if arriba_ else (e2, e1)
        return (g + s_linea((xb, borde), (xb, e_cerca[1]), e_cerca)
                + s_linea((xa, borde), (xa, e_lejos[1]), e_lejos)
                + s_linea(s, (xs_, s[1]), (xs_, borde)))

    o += [compuerta(xs[1], xs[2], xs[3], 62, True), compuerta(xs[4], xs[5], xs[6], 62, True),
          compuerta(xs[0], xs[1], xs[2], 92, False), compuerta(xs[3], xs[4], xs[5], 92, False)]
    o.append(f'<text x="{x0 + 3 * dx}" y="{(yt + yb) / 2 + 2.5}" class="ftt">7400</text>')
    return svg("0 0 280 140", o, "f7400")


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_EXTRA = """
.bottom.pc { grid-template-columns: 286px 1fr 268px; }
.bottom.p1 { grid-template-columns: 262px 1fr 300px; }
.bottom.pc table.pasos td, .bottom.p1 table.pasos td { padding: 2.2px 4px; }
.expr { margin-top: 6px; font-size: 13.5px; font-weight: 700; background: #f6f8fa; border: 1px solid #d0d7de;
        border-radius: 6px; padding: 7px 8px 5px; }
.bottom.pc .callout { font-size: 10px; line-height: 1.38; padding: 5px 8px; margin-top: 7px; }
.expr small { display: block; font-size: 9.6px; font-weight: 400; color: #3d444d; margin-top: 4px; line-height: 1.35; }
.ov { border-top: 1.2px solid currentColor; padding-top: .6px; }
.ov2 { border-top: 1.2px solid currentColor; padding-top: 3.2px; }
table.tv { width: 100%; border-collapse: collapse; font-size: 10.6px; text-align: center; }
table.tv th { font-size: 9.4px; color: #57606a; border-bottom: 1.5px solid #1f2328; padding: 2px 3px; line-height: 1.25; }
table.tv th small { font-size: 7.6px; font-weight: 400; }
table.tv td { border-bottom: 1px solid #eef1f4; padding: 2.4px 3px; }
table.tv td.e { font-weight: 700; color: #3d444d; }
table.tv td.i { color: #57606a; }
table.tv td.f { font-weight: 700; font-size: 11.6px; }
table.tv td.m { width: 64px; border-bottom: 1.3px solid #8c959f; }
.led { display: inline-block; width: 10px; height: 10px; border-radius: 50%; vertical-align: middle; }
.led.on { background: #e53935; box-shadow: 0 0 0 2px #fcd2d0; }
.led.off { background: #fff; border: 1.3px solid #9aa1a8; }
.mide { font-size: 9.6px; color: #3d444d; margin: 6px 0 0; line-height: 1.35; }
.sw-verde { background: #2e9e48; } .sw-morado { background: #8a45c9; } .sw-naranja { background: #f07c1b; }
table.ver { width: 100%; border-collapse: collapse; font-size: 10px; }
table.ver th { text-align: left; font-size: 8.8px; text-transform: uppercase; letter-spacing: .05em; color: #57606a;
               border-bottom: 1.5px solid #1f2328; padding: 2px 4px; }
table.ver td { border-bottom: 1px solid #eef1f4; padding: 3px 4px; vertical-align: top; line-height: 1.3; }
table.ver td.esp { font-weight: 700; white-space: nowrap; }
.grid-i { display: grid; grid-template-columns: 292px 292px 1fr; gap: 12px; margin-top: 10px; }
.grid-b { display: grid; grid-template-columns: 1.4fr 1fr; gap: 12px; margin-top: 12px; }
.indice2 { font-size: 10.8px; line-height: 1.75; }
.indice2 b { display: inline-block; min-width: 44px; }
.figrow2 { display: grid; grid-template-columns: 168px 1fr; gap: 10px; align-items: start; }
.figrow2 ol.marcas li { font-size: 10.4px; line-height: 1.38; margin-bottom: 5px; }
.grid-f { display: grid; grid-template-columns: 330px 1fr 300px; gap: 12px; margin-top: 4px; flex: 1; min-height: 0; }
table.res4 { width: 100%; border-collapse: collapse; font-size: 10.2px; }
table.res4 th { font-size: 8.8px; text-transform: uppercase; letter-spacing: .05em; color: #57606a; text-align: left;
                border-bottom: 1.5px solid #1f2328; padding: 3px 5px; }
table.res4 td { border-bottom: 1px solid #eef1f4; padding: 3.4px 5px; vertical-align: middle; }
table.res4 td.x { font-weight: 700; font-size: 11.4px; white-space: nowrap; }
ul.reglas { margin: 0; padding-left: 16px; }
ul.reglas li { font-size: 10.6px; line-height: 1.4; margin-bottom: 3px; }
.ord { font-size: 10.6px; line-height: 1.45; margin: 6px 0 0; }
/* SVG */
.cib { fill: #26292d; stroke: #111; stroke-width: .5; }
.cipin { fill: #c8ccd0; stroke: #7d8590; stroke-width: .35; }
.cimu { fill: #4a4f55; }
.cinum { font-size: 3.4px; font-weight: 700; fill: #cfd5da; text-anchor: middle; dominant-baseline: central; }
.cilbl { font-size: 5.4px; font-weight: 700; fill: #fff; }
.cilbl2 { font-size: 3.9px; fill: #cfd5da; }
.dipb { fill: #c62828; stroke: #7f1414; stroke-width: .5; }
.dips { fill: #f5f5f5; }
.dipl { fill: #3a3f44; }
.dipt { font-size: 3.3px; font-weight: 700; fill: #fff; text-anchor: middle; dominant-baseline: central; }
.ledb { fill: #e53935; stroke: #9b1c1c; stroke-width: .6; }
.ledh { fill: #fff; opacity: .6; }
.ledp { stroke: #9b1c1c; stroke-width: 1; }
.ledt { font-size: 5px; font-weight: 700; fill: #1f2328; text-anchor: middle; }
.ledt2 { font-size: 4.3px; fill: #57606a; text-anchor: middle; }
.previo { opacity: .3; }
.legt { font-size: 5.4px; font-weight: 700; fill: #1f2328; letter-spacing: .2px; }
.leg2 { font-size: 4.4px; fill: #57606a; dominant-baseline: central; }
.legi { font-size: 5.2px; font-weight: 700; dominant-baseline: central; }
.gnd { fill: #fff; stroke: #1f2328; stroke-width: 1.4; stroke-linejoin: round; }
.gbub { fill: #fff; stroke: #1f2328; stroke-width: 1.3; }
.gl { font-size: 6px; font-weight: 700; fill: #57606a; }
.pn { font-size: 6.6px; font-weight: 700; fill: #c2410c; }
.szt2 { font-size: 7px; font-weight: 700; fill: #57606a; letter-spacing: .1em; }
.fic { fill: #26292d; }
.fpin { fill: #c8ccd0; stroke: #7d8590; stroke-width: .6; }
.fpn { font-size: 7px; font-weight: 700; fill: #1f2328; text-anchor: middle; dominant-baseline: central; }
.fpl { font-size: 7px; font-weight: 700; fill: #57606a; text-anchor: middle; dominant-baseline: central; }
.ftt { font-size: 9px; font-weight: 700; fill: #cfd5da; text-anchor: middle; }
.f7400 { width: 100%; height: auto; display: block; }
.f7400 .gnd { fill: none; stroke: #e6edf3; stroke-width: 1.1; }
.f7400 .gbub { fill: #26292d; stroke: #e6edf3; stroke-width: 1; }
.f7400 .sw { stroke: #e6edf3; stroke-width: 1.1; }
.mat3 td { font-size: 10.2px; vertical-align: top; }
.mat3 td.q { font-weight: 700; text-align: right; white-space: nowrap; }
"""


def pie(pagina):
    return (f'<footer><span>Práctica 1 · Compuertas lógicas TTL (74XX) · armado en protoboard</span>'
            f'<span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def tabla_pasos(paso):
    return "".join(f'<tr><td><span class="n">{num}</span></td><td class="el">{el}</td><td>{det}</td></tr>'
                   for num, el, det in paso["pasos"])


def chips(paso):
    return "".join(f'<span class="chip{" k" if i == 2 else ""}">{t}</span>' for i, t in enumerate(paso["chips"]))


def pagina_paso1(pagina):
    paso = PASOS[0]
    filas = [
        ("Fuente", f"roja en el riel rojo de arriba, negra en el azul de abajo", "5.0 V"),
        ("Entrada A", f"roja en {c('C3')}, negra en GND", "OFF: 5.0 V (1) · ON: 0 V (0)"),
        ("Entrada B", f"roja en {c('C4')}, negra en GND", "OFF: 5.0 V · ON: 0 V"),
        ("Entrada C", f"roja en {c('B5')}, negra en GND", "OFF: 5.0 V · ON: 0 V"),
        ("Cada LED", f"cable de prueba del riel rojo de arriba a {c('B32')}, {c('A34')}, {c('C36')} o {c('C38')}",
         "enciende"),
    ]
    ver = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="esp">{v}</td></tr>' for a, b, v in filas)
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">{paso["kicker"]}</div><h1>{paso["titulo"]}</h1></div>
    <div class="chips">{chips(paso)}</div>
  </header>
  {svg_armado(1)}
  <div class="bottom p1">
    <div class="panel">
      <h2>Los circuitos de la práctica</h2>
      {esquema_io()}
      <p class="mide" style="margin-top:2px">Interruptor <b>abierto (OFF)</b>: la de 10 kΩ lleva la entrada a 5 V
        = <b>1</b>. <b>Cerrado (ON)</b>: la une a tierra = <b>0</b>. LED encendido = <b>1</b>.</p>
    </div>
    <div class="panel">
      <h2>Conexiones (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
    </div>
    <div class="panel">
      <h2>Verifica antes de seguir</h2>
      <table class="ver"><tr><th>Qué</th><th>Multímetro en V⎓</th><th>Debe dar</th></tr>{ver}</table>
      <p class="mide">Quita el cable de prueba al terminar. Si un LED no enciende, está al revés: la pata
        larga va hacia la resistencia.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_circuito(paso, pagina):
    ci = CIRCUITOS[paso["num"]]
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">{paso["kicker"]}</div><h1>{paso["titulo"]}</h1></div>
    <div class="chips">{chips(paso)}</div>
  </header>
  {svg_armado(paso["num"])}
  <div class="bottom pc">
    <div class="panel">
      <h2>Circuito con números de pin</h2>
      {ci["esquema"]()}
      <div class="expr">{ci["expresion"]}<small>{ci["explica"]}</small></div>
      <div class="callout"><b class="t">Prueba rápida</b>{ci["prueba"]}</div>
    </div>
    <div class="panel">
      <h2>Conexiones nuevas (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
      <p class="nota">Lo que ya estaba armado aparece en gris. Antes de mover cables, apaga la fuente.</p>
    </div>
    <div class="panel">
      <h2>Tabla de verdad · LED{ci["ledn"]}</h2>
      {ci["tabla"]()}
      <p class="mide"><b>0</b> = interruptor en ON · <b>1</b> = en OFF. {ci["mide"]}
        Un 1 marca ≈ 3 a 3.5 V y un 0, menos de 0.4 V.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_intro():
    material = [("1", "Protoboard", "de 40 columnas o más"),
                ("2", "CI 7400 (U1 y U2)", "4 compuertas NAND de 2 entradas cada uno"),
                ("1", "Minidip de 4 interruptores", "entradas A, B y C (el 4.º no se usa)"),
                ("3", "Resistencias de 10 kΩ", "café-negro-naranja: una por entrada"),
                ("4", "Resistencias de 330 Ω", "naranja-naranja-café: una por LED"),
                ("4", "LEDs", "rojos, verdes o amarillos"),
                ("1", "Fuente de 5 V", "y multímetro (en V⎓)"),
                ("≈ 27", "Cables", "rojo +5 V · negro GND · verde A · azul B · morado C · amarillo entre "
                                   "compuertas · naranja a los LEDs")]
    filas_mat = "".join(f'<tr><td class="q">{q}</td><td><b>{a}</b></td><td>{b}</td></tr>' for q, a, b in material)
    resumen = [
        ("2", "NAND", "U1 · 12, 13 → 11", "LED1 (col. 32)", f"{ov('A·B')}"),
        ("3 a)", "NAND + NAND inversora", "U2 · 1, 2 → 3 · 12, 13 → 11", "LED2 (col. 34)", "A·B (AND)"),
        ("3 b)", "2 NAND inversoras + NAND", "U1 · 1, 2 → 3 · 4, 5 → 6 · 9, 10 → 8", "LED3 (col. 36)", "A + B (OR)"),
        ("3 c)", "NAND de A y B + NAND con C", "U2 · 4, 5 → 6 · 9, 10 → 8", "LED4 (col. 38)", f"A·B + {ov('C')}"),
    ]
    filas_res = "".join(f"<tr><td><b>{p}</b></td><td>{q}</td><td>{g}</td><td>{l}</td><td class='x'>{e}</td></tr>"
                        for p, q, g, l, e in resumen)
    return f"""
<section class="page">
  <div class="kicker">Electrónica digital · Práctica 1</div>
  <h1 style="font-size:26px">Compuertas lógicas TTL (74XX) · armado en protoboard</h1>
  <p class="lead">Con dos 7400 (cuatro NAND cada uno) quedan armados a la vez los cuatro circuitos del procedimiento:
  la NAND del paso 2 y los incisos a), b) y c) del paso 3, cada uno con su LED y con los mismos interruptores A, B y
  C. Se arma en el orden de la práctica, un paso por página; lo ya armado se dibuja en gris.</p>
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
    <h2>Los cuatro circuitos</h2>
    <table class="res4"><tr><th>Paso</th><th>Circuito</th><th>Compuertas (pines)</th><th>Se ve en</th><th>f</th></tr>
      {filas_res}</table>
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
        <li>Para cada renglón de una tabla de verdad: pon los interruptores, mira el LED y anota el voltaje de f.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Contenido</h2>
      <div class="indice2">
        <div><b>Pág. 2</b> Paso 1 · circuitos de entrada y salida</div>
        <div><b>Pág. 3</b> Paso 2 · compuerta NAND (LED1)</div>
        <div><b>Pág. 4</b> Paso 3 a) · AND con NAND (LED2)</div>
        <div><b>Pág. 5</b> Paso 3 b) · OR con NAND (LED3)</div>
        <div><b>Pág. 6</b> Paso 3 c) · A·B + {ov("C")} (LED4)</div>
        <div><b>Pág. 7</b> Todo armado · tabla completa, fallas y niveles lógicos</div>
      </div>
    </div>
  </div>
  {pie(1)}
</section>"""


def pagina_final(pagina):
    filas = ""
    for a, b, c_ in ABC:
        f1, f2, f3, f4 = nand(a, b), 1 - nand(a, b), max(a, b), nand(nand(a, b), c_)
        filas += (f'<tr><td class="e">{a}</td><td class="e">{b}</td><td class="e">{c_}</td>'
                  + "".join(f'<td>{led(v)} <b>{v}</b></td>' for v in (f1, f2, f3, f4)) + "</tr>")
    niveles = [("Entrada con el interruptor en OFF (1)", "≥ 2 V (≈ 4 a 5 V)"),
               ("Entrada con el interruptor en ON (0)", "≤ 0.8 V (≈ 0 V)"),
               ("Salida en 1 (LED encendido)", "≥ 2.4 V (≈ 3 a 3.5 V)"),
               ("Salida en 0 (LED apagado)", "≤ 0.4 V (≈ 0.1 a 0.3 V)")]
    filas_niv = "".join(f'<tr><td>{a}</td><td class="esp">{b}</td><td class="m"></td></tr>' for a, b in niveles)
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">Todo armado</div><h1>Los cuatro circuitos funcionando a la vez</h1></div>
    <div class="chips"><span class="chip">2 × 7400 · 8 compuertas NAND</span><span class="chip">A, B y C en el
      minidip</span><span class="chip k">LED1 a LED4</span></div>
  </header>
  {svg_armado(5, badges=False)}
  <div class="grid-f">
    <div class="panel">
      <h2>Todos los LEDs con A, B y C</h2>
      <table class="tv"><tr><th>A</th><th>B</th><th>C</th><th>LED1<br><small>NAND</small></th>
        <th>LED2<br><small>a) AND</small></th><th>LED3<br><small>b) OR</small></th>
        <th>LED4<br><small>c) A·B + C′</small></th></tr>{filas}</table>
      <p class="mide">Con los cuatro armados basta recorrer las 8 combinaciones: cada renglón llena un renglón de las
        cuatro tablas. LED1 a LED3 no dependen de C.</p>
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
        <li><b>Un LED no cambia con una de las entradas:</b> falta el cable de esa entrada; en TTL una entrada al
          aire (sin cable) vale 1.</li>
        <li><b>Una entrada marca entre 0.8 V y 2 V:</b> una pata no entró bien en el protoboard.</li>
        <li><b>La tabla sale al revés:</b> recuerda que ON = 0 y OFF = 1.</li>
      </ul>
    </div>
    <div class="panel">
      <h2>Niveles lógicos medidos (TTL)</h2>
      <table class="ver"><tr><th>Qué mides</th><th>TTL pide (típico)</th><th>Medido</th></tr>{filas_niv}</table>
      <p class="mide">Las entradas no marcan 5 V exactos con los chips puestos: cada entrada TTL toma un poco de
        corriente por la de 10 kΩ. Con un LED conectado, un 1 en la salida baja a unos 3 V; es normal.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def documento():
    paginas = [pagina_intro(), pagina_paso1(2)]
    paginas += [pagina_circuito(paso, paso["num"] + 1) for paso in PASOS[1:]]
    paginas.append(pagina_final(TOTAL_PAGINAS))
    cuerpo = "".join(paginas).replace("V⎓", "V" + base.DC).replace("⎓", base.DC)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Compuertas lógicas TTL · protoboard</title>'
            f'<style>{base.CSS}{CSS_EXTRA}</style></head><body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "compuertas.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "compuertas.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
