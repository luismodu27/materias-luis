#!/usr/bin/env python3
"""Genera «protoboard_raiz_bcd.pdf».

Práctica 4 de Electrónica Digital: un circuito, solo con NAND y NOT,
que calcula la raíz cuadrada (solo la parte entera) de un número de 4
bits en código BCD.

La entrada es un dígito BCD, N = B3 B2 B1 B0 (0 a 9, en los interruptores
1 a 4). Las combinaciones 1010 a 1111 no existen en BCD y se toman como
«no importa». La salida es la raíz entera, de 0 a 3, en dos LEDs:
R1 = B3 + B2 y R0 = B̄2·B1 + B̄2·B0. Usa 2 inversores de un SN74LS04N (U1)
y las 4 NAND de un 7400 (U2).

Reutiliza el dibujo del protoboard y de las piezas de
generar_pdf_protoboard.py, generar_pdf_compuertas.py, generar_pdf_nand.py
y generar_pdf_bandas.py.

Uso:
    python3 generar_pdf_raiz.py          # escribe el PDF en ../
    python3 generar_pdf_raiz.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import subprocess
import tempfile
from math import isqrt, sqrt
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_protoboard import (
    FL, NODE_FILL, NODE_INK, RAIL_Y, ROW_Y, bw, c, hx, s_linea, s_punto, s_terminal, s_txt, svg, svg_badge,
    svg_etiquetas_rieles, svg_explicacion, svg_protoboard)
from generar_pdf_compuertas import CSS_EXTRA, badge_auto, g_nand, led, nand, recto, sobre_ci, svg_7400
from generar_pdf_nand import (
    CSS_NAND, barra_svg, cable, chip_grande, chips, encabezado, esquema_io, no, ov, pin_txt, s_entrada,
    s_salida_led, svg_7404, tabla, tabla_pasos)
from generar_pdf_bandas import (
    CSS_BANDAS, GRAY, dibujar_pieza, fila_var, neg, negro, nombre, pin_e, pin_e2, pin_s, rojo, via)

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_raiz_bcd.pdf"
TOTAL_PAGINAS = 7

NCOL = 34                                   # columnas dibujadas
W = bw(NCOL)
DIP_COL, U1, U2 = 3, 10, 20                 # columna del minidip y del pin 1 de U1 (74LS04) y U2 (7400)
LED_COL = {"R1": 30, "R0": 32}              # LED de cada bit de la raíz

NODE_INK["U"] = "#3d444d"
ENTRADAS = {1: ("B3", "peso 8"), 2: ("B2", "peso 4"), 3: ("B1", "peso 2"), 4: ("B0", "peso 1")}

NB3, NB2 = ov("B3"), ov("B2")
NB3_SVG, NB2_SVG = barra_svg("B3"), barra_svg("B2")


# ─────────────────────────────────────────────────────────────────────────────
# Lógica (las tablas y las ecuaciones salen de aquí)
# ─────────────────────────────────────────────────────────────────────────────
def bits(n):
    return (n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1


def raiz(n):
    """Parte entera de la raíz de un dígito BCD; None si n no es BCD (10 a 15: no importa)."""
    return isqrt(n) if n <= 9 else None


def senales(n):
    """Todas las señales del circuito, como las dan las compuertas."""
    b3, b2, b1, b0 = bits(n)
    nb3, nb2 = 1 - b3, 1 - b2
    x, y = nand(nb2, b1), nand(nb2, b0)
    return dict(NB3=nb3, NB2=nb2, X=x, Y=y, R1=nand(nb3, nb2), R0=nand(x, y))


for _n in range(10):
    _s = senales(_n)
    assert 2 * _s["R1"] + _s["R0"] == raiz(_n)
    _b3, _b2, _b1, _b0 = bits(_n)
    assert _s["R1"] == _b3 | _b2 and _s["R0"] == (1 - _b2) & (_b1 | _b0)


# ─────────────────────────────────────────────────────────────────────────────
# Pasos del armado
# ─────────────────────────────────────────────────────────────────────────────
BASE = dict(
    num=1, kicker="Paso 1 · base", titulo="Entradas, LEDs y alimentación de los chips",
    chips=["Minidip + 4 × 10 kΩ", "2 × (330 Ω + LED)", "U1 = 74LS04 · U2 = 7400"],
    items=[
        dict(t="fuente", n=1, badge=(-106, 68)),
        dict(t="dip", k=DIP_COL, n=2, badge=(hx(DIP_COL - 1), 101)),
        dict(t="res", valor="10 kΩ", pos=[(c_, RAIL_Y["T+"], ROW_Y["A"]) for c_ in range(DIP_COL, DIP_COL + 4)], n=3,
             badge=(hx(DIP_COL + 4) + 3, 25)),
        dict(negro(f"J{DIP_COL}"), n=4, badge=(hx(DIP_COL + 4) + 2, 176)),
        *[negro(f"J{c_}") for c_ in range(DIP_COL + 1, DIP_COL + 4)],
        dict(t="res", valor="330 Ω", pos=[(c_, ROW_Y["D"], ROW_Y["G"]) for c_ in LED_COL.values()], n=5,
             badge=(hx(31), 101)),
        dict(t="led", cols=list(LED_COL.values()), n=6, badge=(hx(31), 174)),
        dict(rojo(f"A{U1}"), n=7, badge=(hx(U1) + 5, 25)),
        rojo(f"A{U2}"),
        dict(negro(f"J{U1 + 6}"), n=8, badge=(hx(U1 + 7) + 1, 176)),
        negro(f"J{U2 + 6}"),
        dict(t="ci", k=U1, nombre="U1", tipo="74LS04", n=9, badge=(hx(U1 + 7) + 1, 101)),
        dict(t="ci", k=U2, nombre="U2", tipo="7400"),
    ],
    pasos=[
        (1, "Fuente 5 V", f"<b>apagada</b>; terminal + {FL} riel rojo de arriba, terminal − {FL} riel azul de "
                          "abajo (GND)"),
        (2, "Minidip", f"patas en {c('E3')}–{c('E6')} y {c('F3')}–{c('F6')} (cruza el canal), con "
                       "<b>ON hacia arriba</b>"),
        (3, "4 × 10 kΩ", f"de pie: del riel rojo de arriba a {c('A3')}, {c('A4')}, {c('A5')} y {c('A6')}"),
        (4, cable("negro") + " × 4", f"{c('J3')}, {c('J4')}, {c('J5')} y {c('J6')} {FL} riel azul de abajo"),
        (5, "2 × 330 Ω", f"{c('D30')}–{c('G30')} y {c('D32')}–{c('G32')} (cruzan el canal)"),
        (6, "2 LEDs", f"pata larga (ánodo) en {c('J30')} y {c('J32')}; pata corta (lado plano) en el riel azul de "
                      "abajo"),
        (7, cable("rojo") + " × 2", f"{c('A10')} y {c('A20')} {FL} riel rojo de arriba (pines 14: +5 V)"),
        (8, cable("negro") + " × 2", f"{c('J16')} y {c('J26')} {FL} riel azul de abajo (pines 7: GND)"),
        (9, "U1 y U2", f"<b>después de verificar</b> y con la fuente apagada, muesca a la izquierda: <b>74LS04</b> con "
                       f"el pin 1 en {c('F10')} y <b>7400</b> con el pin 1 en {c('F20')}"),
    ],
)

PASOS = [
    BASE,
    dict(
        num=2, kicker="Paso 2 · U1: 2 NOT · U2: 1 NAND", titulo="R1 = B3 + B2 · el bit de peso 2 de la raíz",
        chips=["U1 (74LS04): 1 → 2 · 3 → 4", "U2 (7400): 1, 2 → 3", "Salida en el LED R1"],
        items=[
            dict(t="cable", color="verde", ruta=via("D3", "H10", 81, hx(7.5), 141), n=1, badge=(hx(7.5), 101)),
            dict(t="cable", color="azul", ruta=via("C4", "G12", 71, hx(8.5), 131), n=2, badge=(hx(10.25), 131)),
            dict(t="cable", color="amarillo", ruta=via("I11", "I20", 151), n=3, badge=(hx(15.5), 151)),
            dict(t="cable", color="amarillo", ruta=via("H13", "H21", 141), n=4, badge=(hx(17), 141)),
            dict(t="cable", color="naranja", ruta=via("H22", "C30", 141, hx(28.5), 71), n=5, badge=(hx(25.5), 141)),
        ],
        pasos=[
            (1, cable("verde", "B3"), f"{c('D3')} {FL} {c('H10')} (pin 1 de U1), cruza el canal"),
            (2, cable("azul", "B2"), f"{c('C4')} {FL} {c('G12')} (pin 3 de U1), cruza el canal"),
            (3, cable("amarillo"), f"{c('I11')} (pin 2 de U1 = {NB3}) {FL} {c('I20')} (pin 1 de U2)"),
            (4, cable("amarillo"), f"{c('H13')} (pin 4 de U1 = {NB2}) {FL} {c('H21')} (pin 2 de U2)"),
            (5, cable("naranja", "R1"), f"{c('H22')} (pin 3 de U2) {FL} {c('C30')} (LED R1)"),
        ],
    ),
    dict(
        num=3, kicker="Paso 3 · U2: 3 NAND", titulo=f"R0 = {NB2}·B1 + {NB2}·B0 · el bit de peso 1",
        chips=["U2 (7400): 13, 12 → 11 · 4, 5 → 6 · 10, 9 → 8", "Interruptores 2, 3 y 4", "Salida en el LED R0"],
        items=[
            dict(t="cable", color="amarillo", ruta=sobre_ci("G21", "D21"), n=1, badge=(hx(21.5) - 7, 101)),
            dict(t="cable", color="morado", ruta=via("B5", "B22", 51), n=2, badge=(hx(14), 51)),
            dict(t="cable", color="amarillo", ruta=recto("C23", "C24"), n=3, badge=(hx(23.5), 61)),
            dict(t="cable", color="amarillo", ruta=via("I21", "I23", 151), n=4, badge=(hx(22), 151)),
            dict(t="cable", color="cafe", ruta=via("C6", "G24", 61, hx(18), 131), n=5, badge=(hx(18), 101)),
            dict(t="cable", color="amarillo", ruta=sobre_ci("G25", "D25"), n=6, badge=(hx(25.5) - 7, 101)),
            dict(t="cable", color="naranja", ruta=via("A26", "A32", 40), n=7, badge=(hx(29), 40)),
        ],
        pasos=[
            (1, cable("amarillo"), f"{c('G21')} (pin 2 = {NB2}) {FL} {c('D21')} (pin 13), sobre el chip"),
            (2, cable("morado", "B1"), f"{c('B5')} {FL} {c('B22')} (pin 12 de U2)"),
            (3, cable("amarillo"), f"{c('C23')} (pin 11 = X) {FL} {c('C24')} (pin 10)"),
            (4, cable("amarillo"), f"{c('I21')} (pin 2 = {NB2}) {FL} {c('I23')} (pin 4)"),
            (5, cable("cafe", "B0"), f"{c('C6')} {FL} {c('G24')} (pin 5 de U2), cruza el canal"),
            (6, cable("amarillo"), f"{c('G25')} (pin 6 = Y) {FL} {c('D25')} (pin 9), sobre el chip"),
            (7, cable("naranja", "R0"), f"{c('A26')} (pin 8 de U2) {FL} {c('A32')} (LED R0)"),
        ],
    ),
]

USADAS = [*range(DIP_COL, DIP_COL + 4), *range(U1, U1 + 7), *range(U2, U2 + 7), *LED_COL.values()]
FRANJAS = [(DIP_COL + i - 1, "arriba", f"I{i}") for i in range(1, 5)]


# ─────────────────────────────────────────────────────────────────────────────
# Dibujo del armado
# ─────────────────────────────────────────────────────────────────────────────
BH_TXT = 211


def svg_leyenda():
    """Etiquetas fijas: qué es cada LED y qué es cada interruptor."""
    o = [f'<text x="{hx(col)}" y="{BH_TXT}" class="ledt">{k}</text>'
         f'<text x="{hx(col)}" y="{BH_TXT + 6}" class="ledt2">{"peso 2" if k == "R1" else "peso 1"}</text>'
         for k, col in LED_COL.items()]
    x = W + 6
    o.append(f'<text x="{x}" y="46" class="legt">ENTRADAS (N)</text>')
    for i, (nom, nota) in ENTRADAS.items():
        y = 51 + (i - 1) * 8
        nodo = f"I{i}"
        o.append(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1.5" fill="{NODE_FILL[nodo]}" '
                 f'stroke="{NODE_INK[nodo]}" stroke-width=".4"/>'
                 f'<text x="{x + 9}" y="{y + 2.6}" class="legi" fill="{NODE_INK[nodo]}">{nom}</text>'
                 f'<text x="{x + 9 + 3.3 * len(nom) + 2}" y="{y + 2.6}" class="leg2">{nota}</text>')
    o += [f'<text x="{x}" y="88" class="leg2">ON = 0 · OFF = 1</text>',
          f'<text x="{x}" y="128" class="legt">RAÍZ</text>',
          f'<text x="{x}" y="135" class="leg2">R1 R0 en binario</text>',
          f'<text x="{x}" y="141" class="leg2">encendido = 1</text>']
    return "".join(o)


def svg_armado(num, badges=True):
    """Protoboard con la base y los pasos hasta «num»; lo de pasos anteriores va en gris."""
    o = [svg_protoboard(NCOL, usadas=USADAS, franjas=FRANJAS),
         svg_etiquetas_rieles(W, {"T+": "+5V", "B-": "GND"}), svg_leyenda()]
    capas = {"ci": [], "res": [], "cable": []}
    insignias = []
    for paso in PASOS:
        if paso["num"] > num:
            continue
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
def esquema_r1():
    """B̄3 y B̄2 (U1) y R1 = (B̄3·B̄2)′ (U2)."""
    n3, s3 = no(44, 18, "U1", ("1", "2"), 19.2)
    n2, s2 = no(44, 72, "U1", ("3", "4"), 19.2)
    g, (a, b), s = g_nand(110, 45, "U2")
    xu = 84                                              # B̄2 también va al paso 3
    o = [s_entrada(16, 18, "B3", "I1"), s_entrada(16, 72, "B2", "I2"), n3, n2, g,
         s_linea(s3, (96, s3[1]), (96, a[1]), a), s_linea(s2, (96, s2[1]), (96, b[1]), b),
         s_punto(xu, s2[1]), s_linea((xu, s2[1]), (xu, 97)), s_terminal(xu, 100.2),
         s_txt(xu + 7, 103.2, NB2_SVG + " al paso 3", "sv", "start"),
         s_txt(s3[0] + 3, s3[1] + 11, NB3_SVG, "sv", "start"), s_txt(s2[0] + 3, s2[1] + 11, NB2_SVG, "sv", "start"),
         pin_e(a[0], a[1], "1"), pin_e2(b[0], b[1], "2"), pin_s(s, "3"),
         s_salida_led(s[0], s[1], "LED R1", 60)]
    return svg("0 0 262 112", o, "esq")


def esquema_r0():
    """X = (B̄2·B1)′, Y = (B̄2·B0)′ y R0 = (X·Y)′ en U2."""
    gx, (x1, x2), sx = g_nand(80, 30, "U2")
    gy, (y1, y2), sy = g_nand(80, 90, "U2")
    gr, (r1, r2), sr = g_nand(146, 60, "U2")
    xb, xr = 60, 130                                     # uniones de B̄2 y de X, Y
    o = [s_entrada(16, 25, "B1", "I3"), s_entrada(16, 60, NB2_SVG, "U"), s_txt(3, 73, "pin 4 de U1", "sv", "start"),
         s_entrada(16, 95, "B0", "I4"), gx, gy, gr,
         s_linea((19.2, 25), x1), s_linea((19.2, 95), y2),                               # B1 → pin 12, B0 → pin 5
         s_linea((19.2, 60), (xb, 60)), s_punto(xb, 60),
         s_linea((xb, 60), (xb, x2[1]), x2), s_linea((xb, 60), (xb, y1[1]), y1),          # B̄2 → pines 13 y 4
         s_linea(sx, (xr, sx[1]), (xr, r1[1]), r1), s_linea(sy, (xr, sy[1]), (xr, r2[1]), r2),
         pin_e(x1[0], x1[1], "12"), pin_e2(x2[0], x2[1], "13"), pin_s(sx, "11"),
         pin_e(y1[0], y1[1], "4"), pin_e2(y2[0], y2[1], "5"), pin_s(sy, "6", abajo=True),
         pin_e(r1[0], r1[1], "10"), pin_e2(r2[0], r2[1], "9"), pin_s(sr, "8"),
         nombre(sx[0] + 4, sx[1] + 10, "X"), nombre(sy[0] + 4, sy[1] - 4, "Y"),
         s_salida_led(sr[0], sr[1], "LED R0", 58)]
    return svg("0 0 262 112", o, "esq")


# ─────────────────────────────────────────────────────────────────────────────
# Mapas de Karnaugh de 4 variables, con «no importa» y grupos que dan la vuelta por el borde
# ─────────────────────────────────────────────────────────────────────────────
def corridas(indices):
    """[0, 3] -> [[0], [3]] (dos pedazos en los bordes); [1, 2] -> [[1, 2]]."""
    out = []
    for i in sorted(indices):
        if out and i == out[-1][-1] + 1:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def karnaugh(k, grupos):
    """Filas B3 B2, columnas B1 B0 (código Gray). grupos: (filas, columnas, clase, margen)."""
    x0, y0, cw, ch = 50, 30, 30, 22
    o = [f'<line x1="{x0 - 34}" y1="{y0 - 24}" x2="{x0}" y2="{y0}" class="kml"/>',
         f'<text x="{x0 - 1}" y="{y0 - 17}" class="kmv" text-anchor="end">B1 B0</text>',
         f'<text x="{x0 - 46}" y="{y0 - 3}" class="kmv" text-anchor="start">B3 B2</text>']
    for j, cv in enumerate(GRAY):
        o.append(f'<text x="{x0 + cw * j + cw / 2}" y="{y0 - 5}" class="kmh">{"".join(map(str, cv))}</text>')
    for i, fv in enumerate(GRAY):
        o.append(f'<text x="{x0 - 6}" y="{y0 + ch * i + ch / 2 + 3}" class="kmh" text-anchor="end">'
                 f'{"".join(map(str, fv))}</text>')
        for j, cv in enumerate(GRAY):
            n = 8 * fv[0] + 4 * fv[1] + 2 * cv[0] + cv[1]
            r = raiz(n)
            v = "X" if r is None else (r >> 1 if k == "R1" else r & 1)
            cls = " nx" if v == "X" else " uno" if v else ""
            o.append(f'<rect x="{x0 + cw * j}" y="{y0 + ch * i}" width="{cw}" height="{ch}" class="kmc"/>'
                     f'<text x="{x0 + cw * j + cw / 2}" y="{y0 + ch * i + ch / 2 + 4}" class="kmn{cls}">{v}</text>'
                     f'<text x="{x0 + cw * j + 2.5}" y="{y0 + ch * i + 6.5}" class="kmm">{n}</text>')
    for filas, cols, cls, m in grupos:
        for fr in corridas(filas):
            for cr in corridas(cols):
                o.append(f'<rect x="{x0 + cw * cr[0] + m}" y="{y0 + ch * fr[0] + m}" width="{cw * len(cr) - 2 * m}" '
                         f'height="{ch * len(fr) - 2 * m}" rx="8" class="{cls}"/>')
    return svg(f"0 0 {x0 + cw * 4 + 6} {y0 + ch * 4 + 4}", o, "kmap")


def karnaugh_r1():
    # B2: filas 01 y 11 · B3: filas 11 y 10 (las X de la fila 11 entran en los dos)
    return karnaugh("R1", [([1, 2], [0, 1, 2, 3], "kg1", 2.5), ([2, 3], [0, 1, 2, 3], "kg2", 5)])


def karnaugh_r0():
    # B̄2·B0: filas 00 y 10 (se unen por el borde), columnas 01 y 11 · B̄2·B1: mismas filas, columnas 11 y 10
    return karnaugh("R0", [([0, 3], [1, 2], "kg1", 2.5), ([0, 3], [2, 3], "kg2", 5)])


# ─────────────────────────────────────────────────────────────────────────────
# Tablas de verdad de cada paso
# ─────────────────────────────────────────────────────────────────────────────
def tabla_2():
    filas = []
    for n in range(10):
        b3, b2, _, _ = bits(n)
        s = senales(n)
        filas.append((n, b3, b2, s["NB3"], s["NB2"], s["R1"]))
    return tabla(["N", "B3", "B2", NB3 + pin_txt(2, "U1"), NB2 + pin_txt(4, "U1"), "R1" + pin_txt(3, "U2")],
                 filas, 3, 5, clase="tv tv9")


def tabla_3():
    filas = []
    for n in range(10):
        _, b2, b1, b0 = bits(n)
        s = senales(n)
        filas.append((n, b2, b1, b0, s["X"], s["Y"], s["R0"]))
    return tabla(["N", "B2", "B1", "B0", "X" + pin_txt(11), "Y" + pin_txt(6), "R0" + pin_txt(8)], filas, 4, 6,
                 clase="tv tv9")


CIRCUITOS = {
    2: dict(esquema=esquema_r1, tabla=tabla_2,
            expresion=f"R1 = {ov(NB3 + '·' + NB2)} = B3 + B2",
            explica=f"El 74LS04 niega B3 y B2 (pines 1 → 2 y 3 → 4). Por De Morgan, la NAND de {NB3} y {NB2} es "
                    "B3 + B2: R1 vale 1 desde N = 4, porque √4 = 2.",
            mide=f"R1: roja en {c('G22')} (pin 3 de U2) · {NB3}: {c('G11')} (pin 2 de U1) · {NB2}: {c('G13')} "
                 "(pin 4 de U1); negra en GND.",
            led="LED R1",
            nota=f"Los cables 1 y 2 cruzan el canal para llegar a los inversores de abajo del 74LS04. {NB2} (pin 4 "
                 "de U1) también se usa en el paso 3. Antes de mover cables, apaga la fuente.",
            prueba="Con los interruptores 1 y 2 en ON (B3 = B2 = 0: N de 0 a 3) el LED R1 está apagado. Con "
                   "cualquiera de los dos en OFF (N de 4 a 9) enciende."),
    3: dict(esquema=esquema_r0, tabla=tabla_3,
            expresion=f"R0 = {ov('X·Y')} = {NB2}·B1 + {NB2}·B0",
            explica=f"X = {neg(NB2 + '·B1')} y Y = {neg(NB2 + '·B0')}. Por De Morgan, la NAND de X y Y es la suma de "
                    "los dos productos: R0 vale 1 con N = 1, 2, 3 y 9.",
            mide=f"R0: roja en {c('C26')} (pin 8 de U2) · X: {c('B23')} (pin 11) · Y: {c('H25')} (pin 6); negra en "
                 "GND.",
            led="LED R0",
            nota=f"Lo del paso 2 queda puesto (en gris). Los cables 1 y 4 llevan {NB2} de la columna 21 a las NAND "
                 "de X y de Y. Antes de mover cables, apaga la fuente.",
            prueba="Con N = 1, 2, 3 o 9 el LED R0 enciende; con 0 y de 4 a 8, no. Los dos LEDs juntos dan la raíz: "
                   "con N = 9 encienden los dos (11 = 3)."),
}


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_RAIZ = """
/* el protoboard tiene pocas columnas: con la altura fija queda a la misma escala que en las otras prácticas */
svg.diag { width: auto; max-width: 100%; height: 340px; margin: 9px auto 2px; }
.dgrid.d4a { grid-template-columns: 290px 262px 1fr; }
.dgrid.d4b { grid-template-columns: 296px 1fr 272px; }
.km2g { display: grid; grid-template-columns: 1fr 1fr; gap: 0 12px; }
.km2g .lbl, .cto2 .lbl { font-size: 8.8px; font-weight: 700; color: #0f766e; letter-spacing: .04em;
                         text-transform: uppercase; }
.km2g .kmap { max-width: 196px; }
.kmn.nx { fill: #8c959f; font-weight: 700; }
.kmm { font-size: 5px; fill: #b0b7bf; }
.cto2 { display: flex; flex-direction: column; gap: 6px; }
.cto2 svg.esq { width: 100%; height: auto; display: block; }
table.tvd td.nx { color: #8c959f; background: #f3f4f6; }
table.tvd tr.nobcd td { color: #8c959f; background: #f8f9fa; }
table.tvd td.rz { font-size: 10.4px; color: #57606a; }
table.tv tr.nobcd td { color: #57606a; }
"""


def pie(pagina):
    return (f'<footer><span>Práctica 4 · Raíz cuadrada entera de un dígito BCD con NAND y NOT · diseño y armado en '
            f'protoboard</span><span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


ENUNCIADO = ("«Construir y demostrar el funcionamiento de un circuito (NAND y NOT solamente) para calcular la raíz "
             "cuadrada (solo parte entera) de un número de 4 dígitos binarios en código BCD.»")


def pagina_intro():
    material = [("1", "Protoboard", "de 34 columnas o más"),
                ("1", "CI 74LS04 (U1)", "SN74LS04N: 6 inversores (NOT); se usan 2"),
                ("1", "CI 7400 (U2)", "4 NAND de 2 entradas (74LS00); se usan las 4"),
                ("1", "Minidip de 4 interruptores", "el número N: B3, B2, B1 y B0"),
                ("4", "Resistencias de 10 kΩ", "café-negro-naranja: una por interruptor"),
                ("2", "Resistencias de 330 Ω", "naranja-naranja-café: una por LED"),
                ("2", "LEDs", "R1 y R0: la raíz en binario"),
                ("1", "Fuente de 5 V", "y multímetro (en V⎓)"),
                ("≈ 20", "Cables", "rojo +5 V · negro GND · un color por interruptor · amarillo entre "
                                   "compuertas · naranja a los LEDs")]
    filas_mat = "".join(f'<tr><td class="q">{q}</td><td><b>{a}</b></td><td>{b}</td></tr>' for q, a, b in material)
    return f"""
<section class="page">
  <div class="kicker">Electrónica digital · Práctica 4</div>
  <h1 style="font-size:26px">Raíz cuadrada entera de un dígito BCD con NAND y NOT</h1>
  <p class="lead">{ENUNCIADO} La entrada es un dígito BCD (0 a 9) en los interruptores 1 a 4; la salida es la parte
  entera de su raíz (0 a 3) en dos LEDs, R1 R0. Usa 2 inversores de un <b>SN74LS04N</b> y las 4 NAND de un
  <b>7400</b>. Diseño en las páginas 2 y 3; armado desde la 4.</p>
  <div class="grid-i">
    <div class="card">
      <h2>Material</h2>
      <table class="t mat3">{filas_mat}</table>
    </div>
    <div class="card">
      <h2>74LS04 y 7400 por dentro</h2>
      <div class="chipsdentro">{chip_grande(svg_7404())}{chip_grande(svg_7400())}</div>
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
    <h2>El circuito</h2>
    <table class="res4"><tr><th>Entradas (interruptor)</th><th>Salidas (LED)</th><th>Compuertas</th>
      <th>Ecuaciones</th></tr>
      <tr><td>N = B3 (1) · B2 (2) · B1 (3) · B0 (4)</td><td>R1 (col. 30) · R0 (col. 32)</td>
        <td>U1 (74LS04): 2 NOT · U2 (7400): 4 NAND</td><td class="x">R1 = B3 + B2 · R0 = {NB2}·B1 + {NB2}·B0</td></tr>
    </table>
    <p class="ord" style="margin-top:8px"><b>Antes de encender:</b> arma todo con la fuente apagada · U1 es el 74LS04
      y U2 el 7400, los dos con la muesca a la izquierda · revisa los pines 14 (+5 V) y 7 (GND) · la fuente debe dar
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
        <li>Interruptor en <b>ON</b> (cerrado) = <b>0</b>; en <b>OFF</b> (abierto) = <b>1</b>, como en las
          prácticas anteriores.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Contenido</h2>
      <div class="indice2 ind9">
        <div><b>Pág. 2</b> Planteamiento y mapas</div>
        <div><b>Pág. 3</b> Diseño con NAND y NOT</div>
        <div><b>Pág. 4</b> Paso 1 · base</div>
        <div><b>Pág. 5</b> Paso 2 · R1 (LED R1)</div>
        <div><b>Pág. 6</b> Paso 3 · R0 (LED R0)</div>
        <div><b>Pág. 7</b> Tablas, fallas y niveles</div>
      </div>
    </div>
  </div>
  {pie(1)}
</section>"""


def pagina_planteamiento():
    filas_tv = ""
    for n in range(16):
        b3, b2, b1, b0 = bits(n)
        r = raiz(n)
        celdas = "".join(f'<td class="e">{x}</td>' for x in (b3, b2, b1, b0))
        if r is None:
            filas_tv += (f'<tr class="nobcd{" sep" if n == 10 else ""}"><td class="e">{n}</td>{celdas}'
                         f'<td class="rz">no es BCD</td><td class="nx">X</td><td class="nx">X</td></tr>')
        else:
            rz = f"{sqrt(n):.2f}".rstrip("0").rstrip(".")
            filas_tv += (f'<tr><td class="e">{n}</td>{celdas}<td class="rz">{rz}</td>'
                         f'<td class="f{" uno" if r >> 1 else ""}">{r >> 1}</td>'
                         f'<td class="f{" uno" if r & 1 else ""}">{r & 1}</td></tr>')
    variables = [("B3", "I1", "bit de peso 8 de N (interruptor 1)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("B2", "I2", "bit de peso 4 (interruptor 2)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("B1", "I3", "bit de peso 2 (interruptor 3)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("B0", "I4", "bit de peso 1 (interruptor 4)", "<b>1</b> = OFF · <b>0</b> = ON"),
                 ("R1", None, "bit de peso 2 de la raíz (LED R1)", "<b>1</b> = encendido"),
                 ("R0", None, "bit de peso 1 de la raíz (LED R0)", "<b>1</b> = encendido")]
    filas_v = "".join(fila_var(*v) for v in variables)
    return f"""
<section class="page">
  {encabezado("Diseño · planteamiento", "Raíz cuadrada entera de un dígito BCD",
              '<span class="chip">Entrada: N = B3 B2 B1 B0</span><span class="chip">Salida: R1 R0</span>'
              '<span class="chip k">10 a 15: no importa (X)</span>')}
  <div class="dgrid d4a">
    <div class="dcol">
      <div class="card">
        <h2>El problema</h2>
        <p class="cita">{ENUNCIADO}</p>
      </div>
      <div class="card">
        <h2>1 · Cómo se plantea</h2>
        <ul class="plan">
          <li><b>Entrada.</b> Un número N de 4 bits en BCD: B3 B2 B1 B0, con B3 el de más peso. Un dígito BCD va de
            0 a 9 (0000 a 1001); las combinaciones 1010 a 1111 (10 a 15) <b>no existen</b>.</li>
          <li><b>Salida.</b> La parte entera de √N. Como √9 = 3, la raíz va de 0 a 3 y bastan 2 bits: R1 R0. En BCD
            sería 0000 a 0011: los dos bits de arriba siempre valen 0.</li>
          <li><b>No importa.</b> Las filas 10 a 15 llevan X: en el mapa de Karnaugh cada X se toma como 0 o como 1,
            lo que dé grupos más grandes.</li>
        </ul>
      </div>
      <div class="card">
        <h2>2 · Variables</h2>
        <table class="vars">{filas_v}</table>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>3 · Tabla de verdad</h2>
        <table class="tvd c16"><tr><th>N</th><th>B3</th><th>B2</th><th>B1</th><th>B0</th><th>√N</th><th>R1</th>
          <th>R0</th></tr>{filas_tv}</table>
        <p class="t" style="margin-top:6px">R1 R0 es la parte entera de √N en binario: 1 a 3 → 01, 4 a 8 → 10 y
          9 → 11.</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>4 · Mapas de Karnaugh (con X)</h2>
        <div class="km2g"><div><div class="lbl">R1</div>{karnaugh_r1()}</div>
          <div><div class="lbl">R0</div>{karnaugh_r0()}</div></div>
        <div class="eq eq2">R1 = <span class="g1t">B2</span> + <span class="g2t">B3</span><br>R0 =
          <span class="g1t">{NB2}·B0</span> + <span class="g2t">{NB2}·B1</span></div>
        <p class="t"><b>R1:</b> los 1 (4 a 9) y las X forman dos grupos de 8: <b class="g1t">B2</b> (filas 01 y 11)
          y <b class="g2t">B3</b> (filas 11 y 10).</p>
        <p class="t"><b>R0:</b> los 1 (1, 2, 3 y 9) y las X de 10 y 11 forman dos grupos de 4 en las filas 00 y 10,
          que se unen por el borde de arriba y de abajo: <b class="g1t">{NB2}·B0</b> (columnas 01 y 11) y
          <b class="g2t">{NB2}·B1</b> (columnas 11 y 10). B3 no aparece en R0.</p>
      </div>
      <div class="callout c2"><b class="t">Sin las X saldría más largo</b>
        Si las filas 10 a 15 se tomaran como 0, R1 = {ov('B3')}·B2 + B3·{NB2}·{ov('B1')} y R0 = {ov('B3')}·{NB2}·B1 +
        {NB2}·{ov('B1')}·B0: más compuertas. Por eso el código BCD ayuda.</div>
    </div>
  </div>
  {pie(2)}
</section>"""


def tabla_comprobacion():
    cab = "".join(f"<th>{t}</th>" for t in ("N", NB3, NB2, "X", "Y", "R1", "R0", "Raíz"))
    filas = ""
    for n in range(10):
        s = senales(n)
        filas += (f'<tr><td class="e">{n}</td>'
                  + "".join(f'<td class="i">{s[k]}</td>' for k in ("NB3", "NB2", "X", "Y"))
                  + "".join(f'<td class="f{" uno" if s[k] else ""}">{s[k]}</td>' for k in ("R1", "R0"))
                  + f'<td class="f">{2 * s["R1"] + s["R0"]}</td></tr>')
    return f'<table class="tvd cmp"><tr>{cab}</tr>{filas}</table>'


def pagina_diseno():
    puertas = [("U1·1", f"{NB3} (inv.)", "1 → 2"), ("U1·2", f"{NB2} (inv.)", "3 → 4"),
               ("U2·1", f"R1 = {neg(NB3 + '·' + NB2)}", "1, 2 → 3"), ("U2·4", f"X = {neg(NB2 + '·B1')}", "13, 12 → 11"),
               ("U2·2", f"Y = {neg(NB2 + '·B0')}", "4, 5 → 6"), ("U2·3", f"R0 = {neg('X·Y')}", "10, 9 → 8")]
    filas_g = "".join(f'<tr{" class=sep" if i == 2 else ""}><td class="g">{g}</td><td>{f}</td><td>{p}</td></tr>'
                      for i, (g, f, p) in enumerate(puertas))
    cto = "".join(f'<div><div class="lbl">{t}</div>{f()}</div>' for t, f in (
        ("a · R1 = B3 + B2 · paso 2", esquema_r1), (f"b · R0 = {NB2}·B1 + {NB2}·B0 · paso 3", esquema_r0)))
    return f"""
<section class="page">
  {encabezado("Diseño · NAND y NOT", "Circuito con 2 NOT y 4 NAND",
              '<span class="chip">U1: 74LS04 (2 NOT)</span><span class="chip">U2: 7400 (4 NAND)</span>'
              f'<span class="chip k">R1 = {ov(NB3 + "·" + NB2)} · R0 = {ov("X·Y")}</span>')}
  <div class="dgrid d4b">
    <div class="dcol">
      <div class="card">
        <h2>5 · R1: doble complemento y De Morgan</h2>
        <div class="eq">
          <span class="paso">Doble barra (no cambia nada)</span>
          <div>R1 = {ov(ov('B3 + B2'))}</div>
          <span class="paso">De Morgan en la barra de abajo: (P + Q)′ = P′·Q′</span>
          <div>R1 = {ov(NB3 + '·' + NB2)}</div></div>
        <p class="t">Una NAND con las entradas negadas: dos NOT del 74LS04 ({NB3} y {NB2}) y una NAND.</p>
      </div>
      <div class="card">
        <h2>6 · R0: doble complemento y De Morgan</h2>
        <div class="eq">
          <span class="paso">Doble barra</span>
          <div>R0 = {ov(ov(NB2 + '·B1 + ' + NB2 + '·B0'))}</div>
          <span class="paso">De Morgan en la barra de abajo</span>
          <div>R0 = {ov(ov(NB2 + '·B1') + '·' + ov(NB2 + '·B0'))}</div>
          <span class="paso">Cada producto negado es una NAND</span>
          <div>X = {ov(NB2 + '·B1')} · Y = {ov(NB2 + '·B0')} · R0 = {ov('X·Y')}</div></div>
        <p class="t">AND-OR queda como NAND-NAND: 3 NAND, y {NB2} ya sale del 74LS04.</p>
      </div>
      <p class="nota2" style="margin-top:0">Total: 2 NOT y 4 NAND, justo un 7400. Solo se usan NAND y NOT, como pide
        la práctica.</p>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>7 · Circuito (chip · pines)</h2>
        <div class="cto2">{cto}</div>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>Compuertas usadas</h2>
        <table class="gates"><tr><th>Comp.</th><th>Hace</th><th>Pines</th></tr>{filas_g}</table>
        <p class="t" style="margin:5px 0 0">Sobran 4 inversores del 74LS04 (pines 5, 9, 11 y 13 al aire: no se
          usan).</p>
      </div>
      <div class="card">
        <h2>Comprobación con las compuertas</h2>
        {tabla_comprobacion()}
        <p class="t" style="margin-top:6px">En los 10 dígitos BCD, R1 R0 da la parte entera de √N.</p>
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
        ("U1 (aún sin chip)", f"roja en {c('B10')} (pin 14), negra en {c('I16')} (pin 7)", "5.0 V"),
        ("U2 (aún sin chip)", f"roja en {c('B20')} (pin 14), negra en {c('I26')} (pin 7)", "5.0 V"),
        ("Cada LED", f"cable de prueba del riel rojo de arriba a {c('B30')} o {c('B32')}", "enciende"),
    ]
    ver = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="esp">{v}</td></tr>' for a, b, v in filas)
    return f"""
<section class="page">
  {encabezado(paso["kicker"], paso["titulo"], chips(paso))}
  {svg_armado(1)}
  <div class="bottom p1">
    <div class="panel">
      <h2>Entrada y salida</h2>
      {esquema_io()}
      <p class="mide" style="margin-top:2px">Interruptor <b>abierto (OFF)</b>: la de 10 kΩ lleva la entrada a 5 V
        = <b>1</b>. <b>Cerrado (ON)</b>: la une a tierra = <b>0</b>. LED encendido = <b>1</b>.</p>
      <p class="mide">Interruptores: <b>1</b> = B3 · <b>2</b> = B2 · <b>3</b> = B1 · <b>4</b> = B0. N se lee de
        izquierda a derecha.</p>
    </div>
    <div class="panel">
      <h2>Conexiones (en orden)</h2>
      <table class="pasos">{tabla_pasos(paso)}</table>
    </div>
    <div class="panel">
      <h2>Verifica antes de seguir</h2>
      <table class="ver"><tr><th>Qué</th><th>Multímetro en V⎓</th><th>Debe dar</th></tr>{ver}</table>
      <p class="mide">La negra va en el riel azul de abajo, salvo al revisar U1 y U2: ahí va en la columna del pin 7.
        Mide <b>antes</b> de poner los chips; luego apaga la fuente y colócalos. Si un LED no enciende, está al
        revés: la pata larga va hacia la resistencia.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_circuito(paso, pagina):
    ci = CIRCUITOS[paso["num"]]
    return f"""
<section class="page">
  {encabezado(paso["kicker"], paso["titulo"], chips(paso))}
  {svg_armado(paso["num"])}
  <div class="bottom pc p4">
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
    filas = ""
    for n in range(16):
        b3, b2, b1, b0 = bits(n)
        s = senales(n)
        nobcd = n > 9
        ent = "".join(f'<td class="e">{x}</td>' for x in (b3, b2, b1, b0))
        sal = "".join(f'<td>{led(s[k])} <b>{s[k]}</b></td>' for k in ("R1", "R0"))
        esperado = "X (no es BCD)" if nobcd else f"{raiz(n)}"
        filas += (f'<tr{" class=nobcd" if nobcd else ""}{"" if n != 10 else " style=border-top-width:2px"}>'
                  f'<td class="e">{n}</td>{ent}{sal}<td>{esperado}</td><td class="m"></td></tr>')
    niveles = [("Entrada con el interruptor en OFF (1)", "≥ 2 V (≈ 4 a 5 V)"),
               ("Entrada con el interruptor en ON (0)", "≤ 0.8 V (≈ 0 V)"),
               ("Salida en 1 (LED encendido)", "≥ 2.4 V (≈ 3 a 3.5 V)"),
               ("Salida en 0 (LED apagado)", "≤ 0.4 V (≈ 0.1 a 0.3 V)")]
    filas_niv = "".join(f'<tr><td>{a}</td><td class="esp">{b}</td><td class="m"></td></tr>' for a, b in niveles)
    demo = [(0, "todos en ON: √0 = 0"), (3, "√3 = 1.73 → 1"), (4, "√4 = 2"), (8, "√8 = 2.83 → 2"), (9, "√9 = 3")]
    filas_demo = ""
    for n, que in demo:
        s = senales(n)
        filas_demo += (f'<tr><td><b>{n}</b></td>' + "".join(f'<td>{"OFF" if x else "ON"}</td>' for x in bits(n))
                       + "".join(f'<td>{led(s[k])}</td>' for k in ("R1", "R0")) + f'<td class="q">{que}</td></tr>')
    return f"""
<section class="page">
  {encabezado("Para el reporte", "Tablas completas, fallas y niveles lógicos",
              '<span class="chip">N en los interruptores 1 a 4</span><span class="chip">LED encendido = 1</span>'
              '<span class="chip k">0 = ON · 1 = OFF</span>')}
  <div class="grid-r">
    <div class="dcol">
      <div class="panel">
        <h2>Las 16 combinaciones</h2>
        <table class="tv"><tr><th>N</th><th>B3</th><th>B2</th><th>B1</th><th>B0</th><th>R1</th><th>R0</th>
          <th>Raíz</th><th>Medido</th></tr>{filas}</table>
        <p class="mide">De 10 a 15 no son BCD (son X): el circuito da 3 con 10 y 11 y 2 de 12 a 15. No importa,
          porque esas entradas no existen en BCD.</p>
      </div>
    </div>
    <div class="dcol">
      <div class="panel">
        <h2>Demostración rápida</h2>
        <table class="demo"><tr><th>N</th><th>1</th><th>2</th><th>3</th><th>4</th><th>R1</th><th>R0</th>
          <th style="text-align:left">Qué muestra</th></tr>{filas_demo}</table>
        <p class="mide">Las columnas 1 a 4 son los interruptores (B3 a B0).</p>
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
          la GND cambiados, o el 74LS04 y el 7400 están intercambiados (el 74LS04 va en U1, con el pin 1 en
          F10).</li>
        <li><b>Un LED nunca enciende:</b> está al revés (la pata larga va hacia la resistencia) o no le llega su
          cable naranja.</li>
        <li><b>R1 no enciende de 4 a 9:</b> mide {NB3} y {NB2} (pines 2 y 4 de U1) y revisa los cables 3 y 4 del
          paso 2.</li>
        <li><b>R0 enciende de 4 a 7:</b> a X o a Y no les llega {NB2}; revisa los cables 1 y 4 del paso 3.</li>
        <li><b>R0 no enciende con 2 o 3:</b> revisa B1 y X (cables 2 y 3 del paso 3).</li>
        <li><b>R0 no enciende con 1 o 9:</b> revisa B0 y Y (cables 5 y 6 del paso 3).</li>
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
    paginas = [pagina_intro(), pagina_planteamiento(), pagina_diseno(), pagina_paso1(4)]
    paginas += [pagina_circuito(paso, paso["num"] + 3) for paso in PASOS[1:]]
    paginas.append(pagina_final(TOTAL_PAGINAS))
    assert len(paginas) == TOTAL_PAGINAS
    cuerpo = "".join(paginas).replace("V⎓", "V" + base.DC).replace("⎓", base.DC)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Raíz cuadrada BCD con NAND y NOT · protoboard</title>'
            f'<style>{base.CSS}{CSS_EXTRA}{CSS_NAND}{CSS_BANDAS}{CSS_RAIZ}</style></head><body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "raiz.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "raiz.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
