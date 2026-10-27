#!/usr/bin/env python3
"""Genera «protoboard_practicas_5_a_8.pdf».

Armado en protoboard de las prácticas 5, 6, 7 y 8 (circuitos con diodos
hechos en Multisim), tomando todas las fuentes de CD como de 5 V.

Uso:
    python3 generar_pdf_protoboard.py          # escribe el PDF en ../
    python3 generar_pdf_protoboard.py --html   # solo escribe el HTML (revisión)

Para pasar el HTML a PDF se usa Chromium/Chrome sin ventana. Si no se
encuentra solo, indica la ruta del ejecutable con la variable CHROME.
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_practicas_5_a_8.pdf"
TOTAL_PAGINAS = 6

# ─────────────────────────────────────────────────────────────────────────────
# Geometría del protoboard (unidades SVG: 10 u = separación entre orificios)
# ─────────────────────────────────────────────────────────────────────────────
P = 10
X0 = 22                       # x de la columna 1
NCOL = 30                     # columnas dibujadas
ROW_Y = {**{f: 46 + P * i for i, f in enumerate("ABCDE")},
         **{f: 116 + P * i for i, f in enumerate("FGHIJ")}}
RAIL_Y = {"T+": 10, "T-": 20, "B+": 182, "B-": 192}
BH = 204                      # alto del protoboard


def bw(ncol=NCOL):
    return 2 * X0 + (ncol - 1) * P


def hx(col):
    return X0 + (col - 1) * P


def hole(ref):
    """'B12' -> coordenadas (x, y) del orificio."""
    return hx(int(ref[1:])), ROW_Y[ref[0]]


def rail(name, col):
    return hx(col), RAIL_Y[name]


def ruta_riel(ref, riel, lado):
    """Cable de un orificio de la fila A (o J) a un riel.

    Sube (o baja) pasando entre los números de columna y entre los orificios
    del otro riel, para que se vea claro en qué orificio entra.
    lado = -1 dobla a la izquierda, +1 a la derecha.
    """
    x, y = hole(ref)
    s = 5 * lado
    arriba = riel.startswith("T")
    d = -1 if arriba else 1
    paso = {"T+": 16, "T-": 26, "B+": 176, "B-": 186}[riel]
    return [(x, y), (x, y + 5 * d), (x + s, y + 10 * d), (x + s, paso),
            (x + 2 * s, RAIL_Y[riel])]


# ─────────────────────────────────────────────────────────────────────────────
# Colores
# ─────────────────────────────────────────────────────────────────────────────
RED_RAIL, BLUE_RAIL = "#d64545", "#2f6fd0"
WIRE = {"rojo": ("#d62828", "#8e1616"), "negro": ("#2b2b2b", "#000000"),
        "azul": ("#1f63d6", "#123f8c"), "amarillo": ("#f2b705", "#9c7400")}
NODE_FILL = {"+5V": "#f7caca", "GND": "#d6d6d6", "-5V": "#c9dbf7",
             "N1": "#c8eccd", "N2": "#f6e0ad", "N3": "#e3d1f6"}
NODE_INK = {"+5V": "#a51d1d", "GND": "#2b2b2b", "-5V": "#1b4fa8",
            "N1": "#1b7534", "N2": "#8a5800", "N3": "#6b3aa3"}
NODE_TXT = {"+5V": "+5 V", "GND": "GND", "-5V": "−5 V",
            "N1": "N1", "N2": "N2", "N3": "N3"}
BAND = {"negro": "#1b1b1b", "café": "#7a4a24", "rojo": "#d42a2a",
        "naranja": "#f07c1b", "amarillo": "#f4d10c", "verde": "#2e9e48",
        "azul": "#2f63d6", "violeta": "#8a45c9", "gris": "#8d8d8d",
        "blanco": "#ffffff", "dorado": "#c9a227"}
RES = {"1 kΩ": ["café", "negro", "rojo", "dorado"],
       "1.2 kΩ": ["café", "rojo", "rojo", "dorado"],
       "2 kΩ": ["rojo", "negro", "rojo", "dorado"],
       "2.2 kΩ": ["rojo", "rojo", "rojo", "dorado"],
       "4.7 kΩ": ["amarillo", "violeta", "rojo", "dorado"]}


def n(v):
    """Número compacto para atributos SVG."""
    return f"{v:.2f}".rstrip("0").rstrip(".")


def svg(viewbox, partes, cls=""):
    return (f'<svg viewBox="{viewbox}" class="{cls}" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(partes)}</svg>')


# ─────────────────────────────────────────────────────────────────────────────
# Dibujo del protoboard y sus piezas
# ─────────────────────────────────────────────────────────────────────────────
def svg_protoboard(ncol=NCOL, usadas=(), franjas=(), rieles_resaltados=()):
    W = bw(ncol)
    o = [f'<rect x="0" y="0" width="{W}" height="{BH}" rx="7" class="pb"/>',
         f'<rect x="3" y="95.5" width="{W - 6}" height="11" rx="2.5" class="canal"/>']
    for nombre, color in rieles_resaltados:
        y = RAIL_Y[nombre]
        o.append(f'<rect x="{hx(1) - 5}" y="{y - 4.2}" width="{hx(ncol) - hx(1) + 10}" '
                 f'height="8.4" rx="4.2" fill="{color}"/>')
    xa, xb = hx(1) - 6, hx(ncol) + 6
    for nombre, color, dy in (("T+", RED_RAIL, -5.5), ("T-", BLUE_RAIL, 5.5),
                              ("B+", RED_RAIL, -5.5), ("B-", BLUE_RAIL, 5.5)):
        y = RAIL_Y[nombre] + dy
        o.append(f'<line x1="{xa}" y1="{y}" x2="{xb}" y2="{y}" stroke="{color}" stroke-width="1.2"/>')
        signo = "+" if nombre[1] == "+" else "−"
        o.append(f'<text x="{W - 8}" y="{RAIL_Y[nombre]}" class="signo" fill="{color}">{signo}</text>')
    for col, mitad, nodo in franjas:
        y0 = ROW_Y["A" if mitad == "arriba" else "F"] - 4.4
        o.append(f'<rect x="{hx(col) - 4.4}" y="{y0}" width="8.8" height="{4 * P + 8.8}" '
                 f'rx="3" fill="{NODE_FILL[nodo]}"/>')
    for y in list(ROW_Y.values()) + list(RAIL_Y.values()):
        for c in range(1, ncol + 1):
            o.append(f'<rect x="{hx(c) - 1.7}" y="{y - 1.7}" width="3.4" height="3.4" rx="0.6" class="h"/>')
    for fila, y in ROW_Y.items():
        o.append(f'<text x="9" y="{y}" class="fila">{fila}</text>'
                 f'<text x="{W - 9}" y="{y}" class="fila">{fila}</text>')
    for c in range(1, ncol + 1):
        cls = "col u" if c in usadas else "col"
        o.append(f'<text x="{hx(c)}" y="34" class="{cls}">{c}</text>'
                 f'<text x="{hx(c)}" y="169.5" class="{cls}">{c}</text>')
    return "".join(o)


def pata(x1, y1, x2, y2):
    return f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" class="pata"/>'


def pin(x, y):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="1.45" class="pin"/>'


def svg_resistor(a, b, valor, escala=1.0):
    (x1, y), (x2, _) = hole(a), hole(b)
    return _resistor(x1, x2, y, valor) + pin(x1, y) + pin(x2, y)


def _resistor(x1, x2, y, valor, L=21, H=6.8):
    bx = (x1 + x2) / 2 - L / 2
    o = [pata(x1, y, x2, y),
         f'<rect x="{n(bx)}" y="{n(y - H / 2)}" width="{L}" height="{H}" rx="{n(H * 0.47)}" class="res"/>']
    k = L / 21
    for off, color in zip((4.0, 7.1, 10.2, 15.1), RES[valor]):
        o.append(f'<rect x="{n(bx + off * k)}" y="{n(y - H / 2 + 0.3)}" width="{n(1.9 * k)}" '
                 f'height="{n(H - 0.6)}" fill="{BAND[color]}"/>')
    return "".join(o)


def svg_diodo(anodo, catodo):
    (xa, y), (xk, _) = hole(anodo), hole(catodo)
    return _diodo(xa, xk, y) + pin(xa, y) + pin(xk, y)


def _diodo(xa, xk, y, L=15, H=6.2):
    bx = (xa + xk) / 2 - L / 2
    banda = bx + L - L * 0.287 if xk > xa else bx + L * 0.14
    return (pata(xa, y, xk, y)
            + f'<rect x="{n(bx)}" y="{n(y - H / 2)}" width="{L}" height="{H}" rx="{n(H * 0.22)}" class="dio"/>'
            + f'<rect x="{n(banda)}" y="{n(y - H / 2)}" width="{n(L * 0.147)}" height="{H}" class="banda"/>')


def svg_cable(puntos, color):
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in puntos)
    main, dark = WIRE[color]
    (x1, y1), (x2, y2) = puntos[0], puntos[-1]
    return (f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="3.2" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{main}" stroke-width="2.3" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{n(x1)}" cy="{n(y1)}" r="1.35" class="punta"/>'
            f'<circle cx="{n(x2)}" cy="{n(y2)}" r="1.35" class="punta"/>')


def svg_badge(x, y, num, texto=""):
    if not texto:
        return (f'<circle cx="{n(x)}" cy="{n(y)}" r="4" class="bd"/>'
                f'<text x="{n(x)}" y="{n(y + 0.2)}" class="bn">{num}</text>')
    w = 12 + 3.05 * len(texto)
    x0 = x - w / 2
    cx = x0 + 4.3
    return (f'<rect x="{n(x0)}" y="{n(y - 4.3)}" width="{n(w)}" height="8.6" rx="4.3" class="pill"/>'
            f'<circle cx="{n(cx)}" cy="{n(y)}" r="3.3" class="bd"/>'
            f'<text x="{n(cx)}" y="{n(y + 0.2)}" class="bn">{num}</text>'
            f'<text x="{n(cx + 4.7)}" y="{n(y + 0.25)}" class="bt">{texto}</text>')


def svg_etiqueta_nodo(x, nodo):
    t = NODE_TXT[nodo]
    w = 4.2 + 2.6 * len(t)
    return (f'<rect x="{n(x - w / 2)}" y="97.4" width="{n(w)}" height="7.2" rx="3.6" '
            f'fill="{NODE_FILL[nodo]}" stroke="{NODE_INK[nodo]}" stroke-width="0.45"/>'
            f'<text x="{n(x)}" y="101.1" class="ntag" fill="{NODE_INK[nodo]}">{t}</text>')


def svg_etiquetas_rieles(W, roles):
    o = []
    for nombre, y in RAIL_Y.items():
        rol = roles.get(nombre)
        if rol:
            txt = NODE_TXT[rol] + (" (0 V)" if rol == "GND" else "")
            o.append(f'<text x="{W + 5}" y="{y}" class="rtag" fill="{NODE_INK[rol]}">{txt}</text>')
        else:
            o.append(f'<text x="{W + 5}" y="{y}" class="rtag nu">sin usar</text>')
    return "".join(o)


def simbolo_cd(x, y, w, color, sw=0.7):
    """Símbolo de corriente directa (línea continua sobre línea punteada)."""
    return (f'<line x1="{n(x)}" y1="{n(y)}" x2="{n(x + w)}" y2="{n(y)}" stroke="{color}" stroke-width="{sw}"/>'
            f'<line x1="{n(x)}" y1="{n(y + 2)}" x2="{n(x + w)}" y2="{n(y + 2)}" stroke="{color}" '
            f'stroke-width="{sw}" stroke-dasharray="1.4 0.9"/>')


def svg_fuente(x, y, titulo, mas, menos, num, nota=""):
    W = 78
    tx = x + W - 9
    o = [f'<rect x="{x}" y="{y}" width="{W}" height="50" rx="5" class="fte"/>',
         f'<text x="{x + 6}" y="{y + 8.5}" class="ftit">{titulo}</text>',
         f'<rect x="{x + 6}" y="{y + 14}" width="42" height="15" rx="2" class="lcdf"/>',
         f'<text x="{x + 45}" y="{y + 21.8}" class="lcdft">5.00 V</text>',
         f'<text x="{tx - 7}" y="{y + 17}" class="ftpm">+</text>',
         f'<text x="{tx - 7}" y="{y + 34}" class="ftpm">−</text>']
    if nota:
        o.append(f'<text x="{x + 6}" y="{y + 42}" class="ftn">{nota}</text>')
    for ty, destino, (main, dark) in ((y + 17, mas, WIRE["rojo"]), (y + 34, menos, WIRE["negro"])):
        rx, ry = rail(*destino)
        d = f"M{tx},{ty} C{tx + 24},{ty} {rx - 24},{ry} {rx},{ry}"
        o.append(f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="2.3" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{main}" stroke-width="1.6" stroke-linecap="round"/>'
                 f'<circle cx="{rx}" cy="{ry}" r="1.4" class="punta"/>'
                 f'<circle cx="{tx}" cy="{ty}" r="3.4" fill="{main}" stroke="{dark}" stroke-width="0.6"/>')
    o.append(svg_badge(x - 2, y - 2, num))
    return "".join(o)


def svg_punta(ref, carril, color, x_jack):
    """Punta del multímetro apoyada en un orificio; su cable corre por el
    espacio entre filas hasta el multímetro."""
    x, y = hole(ref)
    main, dark = WIRE["rojo"] if color == "roja" else WIRE["negro"]
    return (f'<path d="M{x + 18},{carril} L{x_jack},{carril}" stroke="{main}" stroke-width="1.5" fill="none"/>'
            f'<line x1="{x}" y1="{y}" x2="{x + 3.4}" y2="{carril}" stroke="#9aa1a8" stroke-width="1.1" stroke-linecap="round"/>'
            f'<line x1="{x + 3.8}" y1="{carril}" x2="{x + 18}" y2="{carril}" stroke="{dark}" stroke-width="4.2" stroke-linecap="round"/>'
            f'<line x1="{x + 3.8}" y1="{carril}" x2="{x + 18}" y2="{carril}" stroke="{main}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<line x1="{x + 8}" y1="{carril - 2.8}" x2="{x + 8}" y2="{carril + 2.8}" stroke="{dark}" stroke-width="1.2"/>'
            f'<circle cx="{x}" cy="{y}" r="1.25" fill="#9aa1a8"/>')


def svg_multimetro(x, v, com, lectura, num):
    carril_v, carril_c = hole(v)[1] + 5, hole(com)[1] + 5
    top = carril_v - 66
    xj = x + 10
    o = [svg_punta(v, carril_v, "roja", xj), svg_punta(com, carril_c, "negra", xj),
         f'<text x="{x + 40}" y="{top - 4}" class="mmt">MULTÍMETRO</text>',
         f'<rect x="{x}" y="{top}" width="80" height="90" rx="9" class="mmb"/>',
         f'<rect x="{x + 5}" y="{top + 5}" width="70" height="80" rx="6" class="mmf"/>',
         f'<rect x="{x + 10}" y="{top + 10}" width="60" height="21" rx="2.5" class="mml"/>',
         f'<text x="{x + 57}" y="{top + 21}" class="mmv">{lectura}</text>',
         f'<text x="{x + 60}" y="{top + 24.5}" class="mmu">V</text>',
         simbolo_cd(x + 60.3, top + 14.3, 6, "#26331f", 0.6),
         f'<circle cx="{x + 48}" cy="{top + 47}" r="10.5" class="mmd"/>',
         f'<line x1="{x + 48}" y1="{top + 47}" x2="{x + 40.5}" y2="{top + 39.5}" class="mmp"/>',
         f'<text x="{x + 27}" y="{top + 38}" class="mms">V</text>',
         simbolo_cd(x + 30.5, top + 36, 5.5, "#ffffff", 0.6),
         f'<text x="{x + 14}" y="{top + 52}" class="mmr">20 V</text>']
    for cy, cls, txt in ((carril_v, "jr", "VΩ"), (carril_c, "jb", "COM")):
        o.append(f'<circle cx="{xj}" cy="{cy}" r="3.3" class="{cls}"/>'
                 f'<circle cx="{xj}" cy="{cy}" r="1.3" class="jh"/>'
                 f'<text x="{xj + 6}" y="{cy}" class="mmj">{txt}</text>')
    o.append(svg_badge(x - 2, top - 2, num))
    return "".join(o)


def svg_diagrama(pr):
    W = bw()
    o = [svg_protoboard(usadas=pr["usadas"], franjas=pr["franjas"])]
    o += [svg_etiqueta_nodo(x, nodo) for x, nodo in pr["etiquetas"]]
    o.append(svg_etiquetas_rieles(W, pr["rieles"]))
    insignias = []
    for it in pr["items"]:
        if it["t"] == "cable":
            o.append(svg_cable(it["ruta"], it["color"]))
            insignias.append(svg_badge(*it["badge"], it["n"]))
    for it in pr["items"]:
        if it["t"] == "res":
            o.append(svg_resistor(it["a"], it["b"], it["valor"]))
            insignias.append(svg_badge(*it["badge"], it["n"], it["nombre"]))
        elif it["t"] == "diodo":
            o.append(svg_diodo(it["anodo"], it["catodo"]))
            insignias.append(svg_badge(*it["badge"], it["n"], it["nombre"]))
    mm = pr["multimetro"]
    o.append(svg_multimetro(W + 40, mm["v"], mm["com"], mm["lectura"], mm["n"]))
    for fu in pr["fuentes"]:
        o.append(svg_fuente(**fu))
    o += insignias
    return svg(f"-110 -16 {W + 110 + 126} 230", o, "diag")


# ─────────────────────────────────────────────────────────────────────────────
# Diagramas esquemáticos (con las fuentes ya a 5 V)
# ─────────────────────────────────────────────────────────────────────────────
def s_linea(*pts):
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    return f'<path d="{d}" class="sw"/>'


def s_res_h(x1, x2, y, lead=7):
    xa, xb = x1 + lead, x2 - lead
    paso = (xb - xa) / 6
    zig = [(xa + paso * (i + 0.5), y + (-5 if i % 2 == 0 else 5)) for i in range(6)]
    return s_linea((x1, y), (xa, y), *zig, (xb, y), (x2, y))


def s_res_v(x, y1, y2, lead=7):
    ya, yb = y1 + lead, y2 - lead
    paso = (yb - ya) / 6
    zig = [(x + (5 if i % 2 == 0 else -5), ya + paso * (i + 0.5)) for i in range(6)]
    return s_linea((x, y1), (x, ya), *zig, (x, yb), (x, y2))


def s_diodo_h(x1, x2, y, derecha=True):
    xm, h = (x1 + x2) / 2, 6
    if derecha:   # ánodo a la izquierda, cátodo (barra) a la derecha
        tri, barra = f"M{xm - 6},{y - h} L{xm + 6},{y} L{xm - 6},{y + h} Z", xm + 6
    else:
        tri, barra = f"M{xm + 6},{y - h} L{xm - 6},{y} L{xm + 6},{y + h} Z", xm - 6
    return (s_linea((x1, y), (x2, y)) + f'<path d="{tri}" class="sf"/>'
            + f'<line x1="{barra}" y1="{y - h}" x2="{barra}" y2="{y + h}" class="sw"/>')


def s_diodo_v(x, y1, y2):
    """Diodo vertical: ánodo arriba, cátodo (barra) abajo."""
    ym, w = (y1 + y2) / 2, 6
    tri = f"M{x - w},{ym - 6} L{x + w},{ym - 6} L{x},{ym + 6} Z"
    return (s_linea((x, y1), (x, y2)) + f'<path d="{tri}" class="sf"/>'
            + f'<line x1="{x - w}" y1="{ym + 6}" x2="{x + w}" y2="{ym + 6}" class="sw"/>')


def s_tierra(x, y):
    return (f'<line x1="{x - 8}" y1="{y}" x2="{x + 8}" y2="{y}" class="sw"/>'
            f'<line x1="{x - 5}" y1="{y + 3}" x2="{x + 5}" y2="{y + 3}" class="sw"/>'
            f'<line x1="{x - 2}" y1="{y + 6}" x2="{x + 2}" y2="{y + 6}" class="sw"/>')


def s_terminal(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3.2" class="st"/>'


def s_flecha(x, y):
    return f'<path d="M{x - 4.5},{y - 6} L{x},{y} L{x + 4.5},{y - 6}" class="sw"/>'


def s_punto(x, y):
    return f'<circle cx="{x}" cy="{y}" r="2.2" class="sd"/>'


def s_voltimetro(x, y, r=11):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" class="sm"/>'
            f'<text x="{x}" y="{y + 0.5}" class="smv">V</text>'
            f'<text x="{x + 5}" y="{y - r - 2.5}" class="spm">+</text>'
            f'<text x="{x + 5}" y="{y + r + 8}" class="spm">−</text>')


def s_txt(x, y, t, cls="sl", anchor="middle", color=None):
    fill = f' fill="{color}"' if color else ""
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{fill}>{t}</text>'


def s_nodo(x, y, nodo, anchor="start"):
    return s_txt(x, y, NODE_TXT[nodo], "sn", anchor, NODE_INK[nodo])


def esquema_p5():
    y, xn, xm = 34, 138, 196
    o = [s_terminal(16, y), s_txt(16, 21, "VDC4"), s_txt(16, 50, "−5 V", "sv", color=NODE_INK["-5V"]),
         s_linea((19.2, y), (52, y)), s_diodo_h(52, 92, y, derecha=False),
         s_txt(72, 21, "D1"), s_txt(72, 50, "1N4001", "sv"),
         s_linea((92, y), (xn, y)), s_punto(xn, y), s_nodo(xn + 9, y - 5, "N1"),
         s_res_v(xn, y, 104), s_txt(xn - 12, 66, "R1", anchor="end"),
         s_txt(xn - 12, 77, "2.2 kΩ", "sv", "end"),
         s_punto(xn, 104), s_linea((xn, 104), (xn, 114)), s_tierra(xn, 114),
         s_nodo(xn + 12, 121, "GND"),
         s_linea((xn, y), (xm, y), (xm, 58)), s_linea((xm, 80), (xm, 104), (xn, 104)),
         s_voltimetro(xm, 69), s_txt(xm + 15, 72, "XMM1", "sv", "start")]
    return svg("0 0 240 130", o, "esq")


def esquema_p6():
    y, xn, xm = 30, 138, 196
    o = [s_terminal(16, y), s_txt(16, 17, "VDC4"), s_txt(16, 46, "+5 V", "sv", color=NODE_INK["+5V"]),
         s_linea((19.2, y), (46, y)), s_res_h(46, 96, y), s_txt(71, 18, "R2"), s_txt(71, 45, "1 kΩ*", "sv"),
         s_linea((96, y), (xn, y)), s_punto(xn, y), s_nodo(xn + 9, y - 5, "N1"),
         s_res_v(xn, y, 94), s_txt(xn - 12, 60, "R1", anchor="end"), s_txt(xn - 12, 71, "1 kΩ*", "sv", "end"),
         s_punto(xn, 94), s_nodo(xn + 9, 89, "N2"),
         s_diodo_v(xn, 94, 128), s_txt(xn - 12, 110, "D1", anchor="end"),
         s_txt(xn - 12, 121, "1N4001", "sv", "end"),
         s_tierra(xn, 128), s_nodo(xn + 12, 135, "GND"),
         s_linea((xn, y), (xm, y), (xm, 51)), s_linea((xm, 73), (xm, 94), (xn, 94)),
         s_voltimetro(xm, 62), s_txt(xm + 15, 65, "XMM1", "sv", "start")]
    return svg("0 0 240 142", o, "esq")


def esquema_p7():
    y, xn, xm = 36, 190, 238
    o = [s_terminal(14, y), s_txt(14, 23, "VDC4"), s_txt(14, 52, "+5 V", "sv", color=NODE_INK["+5V"]),
         s_linea((17.2, y), (28, y)), s_diodo_h(28, 60, y), s_txt(44, 23, "D1"),
         s_linea((60, y), (72, y)), s_nodo(66, 28, "N1", "middle"),
         s_diodo_h(72, 104, y), s_txt(88, 23, "D2"),
         s_txt(66, 54, "D1 y D2: 1N4001", "sv"),
         s_linea((104, y), (116, y)), s_nodo(110, 28, "N2", "middle"),
         s_res_h(116, 160, y), s_txt(138, 23, "R1"), s_txt(138, 52, "2 kΩ", "sv"),
         s_linea((160, y), (xn, y)), s_punto(xn, y), s_nodo(xn + 8, y - 5, "N3"),
         s_res_v(xn, y, 104), s_txt(xn - 12, 68, "R2", anchor="end"), s_txt(xn - 12, 79, "2 kΩ", "sv", "end"),
         s_punto(xn, 104), s_linea((xn, 104), (xn, 112)), s_tierra(xn, 112),
         s_nodo(xn + 12, 119, "GND"),
         s_linea((xn, y), (xm, y), (xm, 59)), s_linea((xm, 81), (xm, 104), (xn, 104)),
         s_voltimetro(xm, 70)]
    return svg("0 0 258 128", o, "esq")


def esquema_p8():
    y, xn, xm = 34, 150, 200
    o = [s_terminal(14, y), s_txt(14, 21, "VDC4"), s_txt(14, 50, "+5 V", "sv", color=NODE_INK["+5V"]),
         s_linea((17.2, y), (26, y)), s_res_h(26, 70, y), s_txt(48, 21, "R1"), s_txt(48, 50, "1.2 kΩ", "sv"),
         s_linea((70, y), (84, y)), s_nodo(77, 27, "N1", "middle"),
         s_diodo_h(84, 116, y), s_txt(100, 21, "D1"), s_txt(100, 50, "1N4001", "sv"),
         s_linea((116, y), (xn, y)), s_punto(xn, y), s_nodo(xn + 9, y - 5, "N2"),
         s_res_v(xn, y, 100), s_txt(xn - 12, 64, "R2", anchor="end"), s_txt(xn - 12, 75, "4.7 kΩ", "sv", "end"),
         s_punto(xn, 100), s_linea((xn, 100), (xn, 116)), s_flecha(xn, 116),
         s_txt(xn + 10, 110, "VDC1", anchor="start"), s_txt(xn + 10, 121, "−5 V", "sv", "start", NODE_INK["-5V"]),
         s_linea((xn, y), (xm, y), (xm, 56)), s_linea((xm, 78), (xm, 100), (xn, 100)),
         s_voltimetro(xm, 67), s_txt(xm + 15, 70, "XMM1", "sv", "start")]
    return svg("0 0 240 128", o, "esq")


# ─────────────────────────────────────────────────────────────────────────────
# Datos de cada práctica
# ─────────────────────────────────────────────────────────────────────────────
def c(ref):
    return f'<b class="c">{ref}</b>'


def cable_html(color):
    return f'<span class="sw-{color}"></span>Cable {color}'


FL = "<span class='fl'>→</span>"   # flecha más visible

DC = ('<svg class="dc" viewBox="0 0 10 6"><path d="M0 1.2H10"/>'
      '<path d="M0 4.8H10" stroke-dasharray="2.2 1.4"/></svg>')

PRACTICAS = [
    dict(
        num=5, titulo="Diodo con fuente negativa (−5 V)",
        chips=["Multisim: VDC4 = −5 V", "Protoboard: −5 V", "1 fuente · rieles inferiores"],
        rieles={"B+": "GND", "B-": "-5V"},
        usadas=[6, 10, 14],
        franjas=[(6, "abajo", "-5V"), (10, "abajo", "N1"), (14, "abajo", "GND")],
        etiquetas=[(hx(6), "-5V"), (hx(10), "N1"), (hx(14), "GND")],
        items=[
            dict(t="cable", n=1, color="azul", ruta=ruta_riel("J6", "B-", -1), badge=(hx(7), 156)),
            dict(t="diodo", n=2, nombre="D1", anodo="I10", catodo="I6", badge=(hx(8), 137)),
            dict(t="res", n=3, nombre="R1", valor="2.2 kΩ", a="H10", b="H14", badge=(hx(12), 146)),
            dict(t="cable", n=4, color="negro", ruta=ruta_riel("J14", "B+", 1), badge=(hx(13), 156)),
        ],
        fuentes=[dict(num=5, x=-100, y=158, titulo="FUENTE 5 V", mas=("B+", 1), menos=("B-", 1),
                      nota="la + es GND")],
        multimetro=dict(n=6, v="F10", com="G14", lectura="−4.30"),
        esquema=esquema_p5,
        nodos=[("-5V", "riel azul inferior y columna 6"), ("N1", "columna 10"),
               ("GND", "riel rojo inferior y columna 14")],
        material=[("1", "Diodo 1N4001 (D1)", None), ("1", "Resistor 2.2 kΩ (R1)", "2.2 kΩ"),
                  ("2", "Cables: azul y negro", None), ("1", "Fuente de CD de 5 V", None),
                  ("1", "Multímetro digital", None)],
        pasos=[
            (1, cable_html("azul"), f"riel azul inferior (−5 V) {FL} {c('J6')}"),
            (2, "D1 · 1N4001", f"cátodo (banda) {c('I6')} · ánodo {c('I10')}"),
            (3, "R1 · 2.2 kΩ", f"una pata en {c('H10')} y la otra en {c('H14')}"),
            (4, cable_html("negro"), f"{c('J14')} {FL} riel rojo inferior (GND)"),
            (5, "Fuente 5 V", f"terminal + {FL} riel rojo inferior (GND)<br>terminal − {FL} riel azul inferior (−5 V)"),
            (6, f"Multímetro V{DC}", f"punta roja (VΩ) en {c('F10')} · punta negra (COM) en {c('G14')}"),
        ],
        lectura=dict(valor="≈ −4.3 V", mide="Voltaje en R1 (N1 respecto a GND)",
                     calc="I = (5 − 0.7) V ÷ 2.2 kΩ ≈ 1.95 mA",
                     multisim="Multisim (−5 V): −4.327 V"),
        nota=("La terminal + de la fuente es la tierra del circuito; así el riel azul inferior queda "
              "5 V por debajo (−5 V). Por eso la lectura sale negativa, igual que en Multisim."),
    ),
    dict(
        num=6, titulo="Dos resistores en serie con diodo a tierra",
        chips=["Multisim: VDC4 (valor no visible)", "Protoboard: +5 V", "1 fuente · rieles superiores"],
        rieles={"T+": "+5V", "T-": "GND"},
        usadas=[6, 10, 14, 18],
        franjas=[(6, "arriba", "+5V"), (10, "arriba", "N1"), (14, "arriba", "N2"), (18, "arriba", "GND")],
        etiquetas=[(hx(6), "+5V"), (hx(10), "N1"), (hx(14), "N2"), (hx(18), "GND")],
        items=[
            dict(t="cable", n=1, color="rojo", ruta=ruta_riel("A6", "T+", -1), badge=(hx(5) - 1, 46)),
            dict(t="res", n=2, nombre="R2", valor="1 kΩ", a="B6", b="B10", badge=(hx(8), 47.5)),
            dict(t="res", n=3, nombre="R1", valor="1 kΩ", a="C10", b="C14", badge=(hx(12), 57)),
            dict(t="diodo", n=4, nombre="D1", anodo="B14", catodo="B18", badge=(hx(16) - 2, 47.5)),
            dict(t="cable", n=5, color="negro", ruta=ruta_riel("A18", "T-", 1), badge=(hx(20), 46)),
        ],
        fuentes=[dict(num=6, x=-100, y=-8, titulo="FUENTE 5 V", mas=("T+", 1), menos=("T-", 1))],
        multimetro=dict(n=7, v="D10", com="E14", lectura="2.15"),
        esquema=esquema_p6,
        nodos=[("+5V", "riel rojo superior y columna 6"), ("N1", "columna 10"), ("N2", "columna 14"),
               ("GND", "riel azul superior y columna 18")],
        material=[("1", "Diodo 1N4001 (D1)", None), ("2", "Resistores 1 kΩ* (R1 y R2)", "1 kΩ"),
                  ("2", "Cables: rojo y negro", None), ("1", "Fuente de CD de 5 V", None),
                  ("1", "Multímetro digital", None)],
        pasos=[
            (1, cable_html("rojo"), f"riel rojo superior (+5 V) {FL} {c('A6')}"),
            (2, "R2 · 1 kΩ*", f"una pata en {c('B6')} y la otra en {c('B10')}"),
            (3, "R1 · 1 kΩ*", f"una pata en {c('C10')} y la otra en {c('C14')}"),
            (4, "D1 · 1N4001", f"ánodo {c('B14')} · cátodo (banda) {c('B18')}"),
            (5, cable_html("negro"), f"{c('A18')} {FL} riel azul superior (GND)"),
            (6, "Fuente 5 V", f"terminal + {FL} riel rojo superior · terminal − {FL} riel azul superior"),
            (7, f"Multímetro V{DC}", f"punta roja (VΩ) en {c('D10')} · punta negra (COM) en {c('E14')}"),
        ],
        lectura=dict(valor="≈ 2.15 V", mide="Voltaje en R1 (de N1 a N2)",
                     calc="I = (5 − 0.7) V ÷ 2 kΩ ≈ 2.15 mA",
                     multisim="Con otros valores: V(R1) = 4.3 V · R1 ÷ (R1 + R2)"),
        nota=("* En la captura de Multisim no se ven los valores de R1 y R2; aquí se usó 1 kΩ. "
              "Si tu práctica indica otros valores, cambia solo los resistores: van en los mismos orificios."),
    ),
    dict(
        num=7, titulo="Dos diodos en serie con dos resistores",
        chips=["Multisim: VDC4 = 20 V", "Protoboard: +5 V", "1 fuente · rieles superiores"],
        rieles={"T+": "+5V", "T-": "GND"},
        usadas=[4, 8, 12, 16, 20],
        franjas=[(4, "arriba", "+5V"), (8, "arriba", "N1"), (12, "arriba", "N2"),
                 (16, "arriba", "N3"), (20, "arriba", "GND")],
        etiquetas=[(hx(4), "+5V"), (hx(8), "N1"), (hx(12), "N2"), (hx(16), "N3"), (hx(20), "GND")],
        items=[
            dict(t="cable", n=1, color="rojo", ruta=ruta_riel("A4", "T+", -1), badge=(hx(3) - 2, 46)),
            dict(t="diodo", n=2, nombre="D1", anodo="B4", catodo="B8", badge=(hx(6), 47.5)),
            dict(t="diodo", n=3, nombre="D2", anodo="C8", catodo="C12", badge=(hx(10), 57)),
            dict(t="res", n=4, nombre="R1", valor="2 kΩ", a="B12", b="B16", badge=(hx(14), 47.5)),
            dict(t="res", n=5, nombre="R2", valor="2 kΩ", a="C16", b="C20", badge=(hx(18), 57)),
            dict(t="cable", n=6, color="negro", ruta=ruta_riel("A20", "T-", 1), badge=(hx(22), 46)),
        ],
        fuentes=[dict(num=7, x=-100, y=-8, titulo="FUENTE 5 V", mas=("T+", 1), menos=("T-", 1))],
        multimetro=dict(n=8, v="D16", com="E20", lectura="1.80"),
        esquema=esquema_p7,
        nodos=[("+5V", "riel rojo superior y columna 4"), ("N1", "columna 8"), ("N2", "columna 12"),
               ("N3", "columna 16"), ("GND", "riel azul superior y columna 20")],
        material=[("2", "Diodos 1N4001 (D1 y D2)", None), ("2", "Resistores 2 kΩ (R1 y R2)", "2 kΩ"),
                  ("2", "Cables: rojo y negro", None), ("1", "Fuente de CD de 5 V", None),
                  ("1", "Multímetro digital", None)],
        pasos=[
            (1, cable_html("rojo"), f"riel rojo superior (+5 V) {FL} {c('A4')}"),
            (2, "D1 · 1N4001", f"ánodo {c('B4')} · cátodo (banda) {c('B8')}"),
            (3, "D2 · 1N4001", f"ánodo {c('C8')} · cátodo (banda) {c('C12')}"),
            (4, "R1 · 2 kΩ", f"una pata en {c('B12')} y la otra en {c('B16')}"),
            (5, "R2 · 2 kΩ", f"una pata en {c('C16')} y la otra en {c('C20')}"),
            (6, cable_html("negro"), f"{c('A20')} {FL} riel azul superior (GND)"),
            (7, "Fuente 5 V", f"terminal + {FL} riel rojo superior · terminal − {FL} riel azul superior"),
            (8, f"Multímetro V{DC}", f"punta roja (VΩ) en {c('D16')} · punta negra (COM) en {c('E20')}"),
        ],
        lectura=dict(valor="≈ 1.8 V", mide="Voltaje en R2 (N3 respecto a GND)",
                     calc="I = (5 − 1.4) V ÷ 4 kΩ = 0.9 mA",
                     multisim="Multisim (20 V): 9.348 V"),
        nota=("Los dos diodos van con la banda hacia la derecha: el cátodo de D1 (B8) y el ánodo "
              "de D2 (C8) comparten la columna 8."),
    ),
    dict(
        num=8, titulo="Resistor, diodo y resistor entre +5 V y −5 V",
        chips=["Multisim: VDC4 = 10 V · VDC1 = −2 V", "Protoboard: +5 V y −5 V", "2 fuentes · 4 rieles"],
        rieles={"T+": "+5V", "T-": "GND", "B+": "GND", "B-": "-5V"},
        usadas=[6, 10, 14, 18],
        franjas=[(6, "arriba", "+5V"), (10, "arriba", "N1"), (14, "arriba", "N2"),
                 (14, "abajo", "N2"), (18, "abajo", "-5V")],
        etiquetas=[(hx(6), "+5V"), (hx(10), "N1"), (hx(14) + 8, "N2"), (hx(18), "-5V")],
        items=[
            dict(t="cable", n=1, color="rojo", ruta=ruta_riel("A6", "T+", -1), badge=(hx(5) - 1, 46)),
            dict(t="res", n=2, nombre="R1", valor="1.2 kΩ", a="B6", b="B10", badge=(hx(8), 47.5)),
            dict(t="diodo", n=3, nombre="D1", anodo="C10", catodo="C14", badge=(hx(12), 57)),
            dict(t="cable", n=4, color="amarillo", ruta=[hole("E14"), hole("F14")], badge=(hx(15) + 1, 86)),
            dict(t="res", n=5, nombre="R2", valor="4.7 kΩ", a="I14", b="I18", badge=(hx(16), 155)),
            dict(t="cable", n=6, color="azul", ruta=ruta_riel("J18", "B-", 1), badge=(hx(19) + 1, 156)),
            dict(t="cable", n=7, color="negro",
                 ruta=[rail("T-", 2), (27, 27), (27, 175), rail("B+", 2)], badge=(27, 101)),
        ],
        fuentes=[dict(num=8, x=-100, y=-8, titulo="FUENTE A · 5 V", mas=("T+", 1), menos=("T-", 1)),
                 dict(num=9, x=-100, y=158, titulo="FUENTE B · 5 V", mas=("B+", 1), menos=("B-", 1),
                      nota="la + es GND")],
        multimetro=dict(n=10, v="G14", com="H18", lectura="7.41"),
        esquema=esquema_p8,
        nodos=[("+5V", "riel rojo superior y columna 6"), ("N1", "columna 10"),
               ("N2", "columna 14 (arriba y abajo)"), ("-5V", "riel azul inferior y columna 18")],
        material=[("1", "Diodo 1N4001 (D1)", None), ("1", "Resistor 1.2 kΩ (R1)", "1.2 kΩ"),
                  ("1", "Resistor 4.7 kΩ (R2)", "4.7 kΩ"), ("4", "Cables: rojo, amarillo, azul y negro", None),
                  ("2", "Fuentes de CD de 5 V (o una fuente doble)", None), ("1", "Multímetro digital", None)],
        pasos=[
            (1, cable_html("rojo"), f"riel rojo superior (+5 V) {FL} {c('A6')}"),
            (2, "R1 · 1.2 kΩ", f"una pata en {c('B6')} y la otra en {c('B10')}"),
            (3, "D1 · 1N4001", f"ánodo {c('C10')} · cátodo (banda) {c('C14')}"),
            (4, cable_html("amarillo"), f"{c('E14')} {FL} {c('F14')} (cruza el canal central)"),
            (5, "R2 · 4.7 kΩ", f"una pata en {c('I14')} y la otra en {c('I18')}"),
            (6, cable_html("azul"), f"{c('J18')} {FL} riel azul inferior (−5 V)"),
            (7, cable_html("negro"), f"riel azul superior {FL} riel rojo inferior (une las dos GND)"),
            (8, "Fuente A 5 V", f"terminal + {FL} riel rojo superior · terminal − {FL} riel azul superior"),
            (9, "Fuente B 5 V", f"terminal + {FL} riel rojo inferior · terminal − {FL} riel azul inferior"),
            (10, f"Multímetro V{DC}", f"punta roja (VΩ) en {c('G14')} · punta negra (COM) en {c('H18')}"),
        ],
        lectura=dict(valor="≈ 7.4 V", mide="Voltaje en R2 (de N2 a −5 V)",
                     calc="I = (5 + 5 − 0.7) V ÷ 5.9 kΩ ≈ 1.58 mA",
                     multisim="Con 10 V y −2 V (como en Multisim) sería ≈ 9.0 V"),
        nota=("El cable 7 une las tierras de las dos fuentes: sin él no circula corriente. Con una fuente "
              "doble, esa unión también puede hacerse en la fuente (− del canal 1 con + del canal 2)."),
    ),
]


# ─────────────────────────────────────────────────────────────────────────────
# Figuras de la página de introducción
# ─────────────────────────────────────────────────────────────────────────────
def svg_explicacion():
    ncol = 12
    W = bw(ncol)
    o = [svg_protoboard(ncol, usadas=(4, 7, 9), franjas=[(4, "arriba", "N1"), (9, "abajo", "N2")],
                        rieles_resaltados=[("T+", "#f9d7d7"), ("T-", "#d6e4fa")])]
    o.append(f'<circle cx="{hx(7)}" cy="{ROW_Y["C"]}" r="4.3" fill="none" stroke="#0f766e" stroke-width="1.3"/>')

    def marca(x, y, t):
        return (f'<circle cx="{x}" cy="{y}" r="4.6" fill="#0f766e"/>'
                f'<text x="{x}" y="{y + 0.2}" class="bn" style="font-size:5.6px">{t}</text>')

    o += [marca(hx(7) + 8, ROW_Y["C"] - 8, 1), marca(hx(4) - 9, ROW_Y["C"], 2),
          marca(hx(9) + 9, ROW_Y["H"], 3), marca(hx(11), 101, 4), marca(10, 15, 5)]
    return svg(f"-4 -4 {W + 8} {BH + 8}", o, "fig")


def svg_rieles():
    x1, x2 = 100, 276
    o = [f'<rect x="{x1 - 8}" y="6" width="{x2 - x1 + 16}" height="146" rx="7" class="pb"/>',
         f'<rect x="{x1}" y="55" width="{x2 - x1}" height="48" rx="4" fill="#ebe7dc"/>',
         f'<text x="{x1 + 52}" y="76" class="fz" text-anchor="middle">área de componentes</text>',
         f'<text x="{x1 + 52}" y="88" class="fz2" text-anchor="middle">(filas A a J)</text>']
    filas = [(20, RED_RAIL, "+5V", "riel rojo superior"), (40, BLUE_RAIL, "GND", "riel azul superior"),
             (118, RED_RAIL, "GND", "riel rojo inferior"), (138, BLUE_RAIL, "-5V", "riel azul inferior")]
    for y, color, rol, nombre in filas:
        dy = -5 if color == RED_RAIL else 5
        o.append(f'<line x1="{x1}" y1="{y + dy}" x2="{x2}" y2="{y + dy}" stroke="{color}" stroke-width="1.3"/>')
        for i in range(18):
            xx = x1 + 6 + i * 10
            o.append(f'<rect x="{xx - 1.7}" y="{y - 1.7}" width="3.4" height="3.4" rx="0.6" class="h"/>')
        o.append(f'<text x="{x2 + 14}" y="{y - 4}" class="fr" fill="{NODE_INK[rol]}">'
                 f'{NODE_TXT[rol]}{" (0 V)" if rol == "GND" else ""}</text>'
                 f'<text x="{x2 + 14}" y="{y + 6}" class="fz2" dominant-baseline="central">{nombre}</text>')
    for yb, titulo, ymas, ymenos in ((4, "Fuente +5 V", 20, 40), (102, "Fuente −5 V", 118, 138)):
        o.append(f'<rect x="4" y="{yb + 4}" width="62" height="42" rx="5" class="fte"/>')
        o.append(f'<text x="31" y="{yb + 20}" class="fz" text-anchor="middle">{titulo}</text>')
        o.append(f'<text x="31" y="{yb + 32}" class="fz2" text-anchor="middle">(fuente de 5 V)</text>')
        for ty, (main, dark), s in ((ymas, WIRE["rojo"], "+"), (ymenos, WIRE["negro"], "−")):
            o.append(f'<path d="M66,{ty} C84,{ty} {x1 - 10},{ty} {x1 + 6},{ty}" fill="none" '
                     f'stroke="{main}" stroke-width="1.8"/>')
            o.append(f'<circle cx="66" cy="{ty}" r="3.8" fill="{main}" stroke="{dark}" stroke-width="0.6"/>')
            o.append(f'<text x="66" y="{ty + 0.3}" class="bn" style="font-size:6.5px">{s}</text>')
    o.append(f'<path d="M{x2 - 14},40 C{x2 + 2},62 {x2 + 2},96 {x2 - 14},118" fill="none" stroke="#2b2b2b" '
             f'stroke-width="1.8" stroke-dasharray="4 2.5"/>')
    o.append(f'<text x="{x2 - 14}" y="75" class="fz2" text-anchor="end">práctica 8: cable</text>')
    o.append(f'<text x="{x2 - 14}" y="85" class="fz2" text-anchor="end">que une las GND</text>')
    return svg("0 0 358 158", o, "fig")


def svg_resistor_grande(valor):
    return svg("0 0 60 14", [_resistor(2, 58, 7, valor, L=34, H=11)], "rgr")


def svg_diodo_grande():
    o = [_diodo(10, 130, 34, L=60, H=20),
         f'<text x="10" y="58" class="fz" text-anchor="start">ánodo (A)</text>',
         f'<text x="130" y="58" class="fz" text-anchor="end">cátodo (K) = banda</text>',
         s_diodo_h(40, 100, 9),
         '<text x="40" y="12" class="fz" text-anchor="end">A </text>',
         '<text x="100" y="12" class="fz" text-anchor="start"> K</text>']
    return svg("0 0 140 64", o, "fig")


def svg_mini_resistor(valor):
    return svg("0 0 36 10", [_resistor(1, 35, 5, valor, L=20, H=7)], "mr")


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS = """
@page { size: 11in 8.5in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif; color: #1f2328;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; background: #fff; }
.page { width: 11in; height: 8.5in; padding: 30px 38px 34px; position: relative; overflow: hidden;
        display: flex; flex-direction: column; break-after: page; }
.page:last-child { break-after: auto; }
@media screen {   /* solo al abrir el HTML en el navegador; no cambia el PDF */
  body { background: #e9ecef; padding: 16px 0; }
  .page { background: #fff; margin: 0 auto 16px; box-shadow: 0 1px 4px rgba(0, 0, 0, .18); }
}
footer { position: absolute; left: 38px; right: 38px; bottom: 12px; display: flex;
         justify-content: space-between; font-size: 9px; color: #8c959f; }
.kicker { font-size: 10.5px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #0f766e; }
h1 { margin: 2px 0 0; font-size: 21px; line-height: 1.15; }
h2 { font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase; color: #57606a; margin: 0 0 6px; }
header.ph { display: flex; justify-content: space-between; align-items: flex-end; gap: 16px;
            border-bottom: 2px solid #1f2328; padding-bottom: 6px; }
.chips { display: flex; gap: 6px; flex-wrap: wrap; justify-content: flex-end; }
.chip { font-size: 10.5px; border: 1px solid #d0d7de; background: #f6f8fa; border-radius: 999px; padding: 3px 9px;
        white-space: nowrap; }
.chip.k { background: #1f2328; color: #fff; border-color: #1f2328; font-weight: 700; }
.diag { width: 100%; height: auto; display: block; margin: 9px 0 2px; }
.bottom { display: grid; grid-template-columns: 262px 222px 1fr; gap: 10px; flex: 1; min-height: 0; }
.panel { border: 1px solid #d8dee4; border-radius: 8px; padding: 8px 10px; min-height: 0; overflow: hidden; }
.esq { width: 100%; height: auto; display: block; }
.nodos { display: flex; flex-direction: column; gap: 2px; margin-top: 4px; font-size: 9.6px; }
.np { display: inline-block; min-width: 30px; text-align: center; border-radius: 999px; padding: 0 6px;
      font-weight: 700; margin-right: 4px; border: 1px solid; }
ul.mat { list-style: none; margin: 0; padding: 0; font-size: 10.5px; }
ul.mat li { display: flex; align-items: center; gap: 6px; padding: 3px 0; border-bottom: 1px solid #eef1f4; }
ul.mat .q { font-weight: 700; min-width: 16px; text-align: right; }
.mr { width: 34px; height: 10px; flex: none; }
.lect { margin-top: 8px; background: #f0faf8; border: 1px solid #9fd6cc; border-radius: 7px; padding: 6px 8px; }
.lect .lk { font-size: 9.5px; font-weight: 700; text-transform: uppercase; letter-spacing: .08em; color: #0f766e; }
.lect .lv { font-size: 22px; font-weight: 700; line-height: 1.1; margin: 1px 0; }
.lect .lm { font-size: 9.6px; color: #3d444d; line-height: 1.35; }
.lect .lm2 { font-size: 8.6px; color: #6e7781; line-height: 1.3; margin-top: 3px; }
table.pasos { width: 100%; border-collapse: collapse; font-size: 10.4px; }
table.pasos td { padding: 2.6px 4px; border-bottom: 1px solid #eef1f4; vertical-align: middle; line-height: 1.3; }
table.pasos td.el { white-space: nowrap; font-weight: 700; }
.n { display: inline-flex; width: 16px; height: 16px; border-radius: 50%; background: #1f2328; color: #fff;
     font-size: 9.5px; font-weight: 700; align-items: center; justify-content: center; }
b.c { font-family: 'DejaVu Sans Mono', monospace; font-size: 10px; background: #fff1b8; border: 1px solid #e8cf6a;
      border-radius: 3px; padding: 0 3px; }
[class^="sw-"] { display: inline-block; width: 14px; height: 5px; border-radius: 3px; margin-right: 5px;
                 vertical-align: middle; }
.sw-rojo { background: #d62828; } .sw-negro { background: #2b2b2b; }
.sw-azul { background: #1f63d6; } .sw-amarillo { background: #f2b705; }
.nota { font-size: 9.8px; color: #3d444d; margin: 6px 0 0; line-height: 1.35; background: #fff8e6;
        border-left: 3px solid #e3a008; padding: 4px 7px; border-radius: 0 5px 5px 0; }
.dc { width: .85em; height: .55em; stroke: currentColor; stroke-width: 1.3; fill: none; vertical-align: .08em;
      margin-left: 1px; }
/* Intro */
.lead { font-size: 12.5px; line-height: 1.45; color: #3d444d; margin: 6px 0 0; max-width: 900px; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 12px; flex: 1; min-height: 0; }
.grid3 { display: grid; grid-template-columns: 330px 300px 1fr; gap: 14px; margin-top: 12px; flex: 1; min-height: 0; }
.grid3.fijo { flex: none; }
.card.reg { margin-top: 14px; flex: 1; }
.card.reg td { padding: 7px 5px; font-size: 11.5px; }
.card.reg td.blank { border-bottom: 1.5px solid #8c959f; }
.card { border: 1px solid #d8dee4; border-radius: 10px; padding: 10px 12px; min-height: 0; overflow: hidden; }
.card p, .card li { font-size: 11.5px; line-height: 1.42; }
.fig { width: 100%; height: auto; display: block; }
.figrow { display: grid; grid-template-columns: 250px 1fr; gap: 12px; align-items: start; }
ol.marcas { margin: 0; padding: 0; list-style: none; }
ol.marcas li { display: flex; gap: 7px; margin-bottom: 6px; }
ol.marcas .m { flex: none; width: 17px; height: 17px; border-radius: 50%; background: #0f766e; color: #fff;
               font-size: 10px; font-weight: 700; display: inline-flex; align-items: center; justify-content: center; }
ul.tips { margin: 8px 0 0; padding-left: 16px; }
ul.tips li { margin-bottom: 3px; }
table.t { width: 100%; border-collapse: collapse; font-size: 10.5px; margin-top: 8px; }
table.t th { text-align: left; font-size: 9.5px; text-transform: uppercase; letter-spacing: .06em; color: #57606a;
             border-bottom: 1.5px solid #1f2328; padding: 3px 5px; }
table.t td { border-bottom: 1px solid #eef1f4; padding: 3.5px 5px; }
table.t td.num { text-align: center; }
table.t tr.tot td { font-weight: 700; border-top: 1.5px solid #1f2328; }
.callout { margin-top: 9px; background: #eef5ff; border: 1px solid #b6d0f5; border-radius: 8px; padding: 7px 10px;
           font-size: 11px; line-height: 1.45; }
.callout b.t { display: block; margin-bottom: 2px; }
.rrow { display: flex; align-items: center; gap: 10px; padding: 4px 0; border-bottom: 1px solid #eef1f4; font-size: 11px; }
.rgr { width: 70px; height: 16px; flex: none; }
.rrow .v { font-weight: 700; min-width: 50px; }
.rrow .b { color: #3d444d; }
ol.check { margin: 0; padding-left: 18px; }
ol.check li { font-size: 11px; line-height: 1.42; margin-bottom: 4px; }
.leyenda { display: grid; grid-template-columns: auto 1fr; gap: 4px 8px; align-items: center; font-size: 11px; }
.indice { font-size: 11px; line-height: 1.6; }
.indice b { display: inline-block; min-width: 86px; }
/* SVG */
svg text { font-family: 'Liberation Sans', 'DejaVu Sans', sans-serif; }
.pb { fill: #f6f4ee; stroke: #cfc8b6; stroke-width: 1; }
.canal { fill: #e7e2d4; }
.h { fill: #5d5950; }
.fila { font-size: 6.4px; font-weight: 700; fill: #8a8372; text-anchor: middle; dominant-baseline: central; }
.col { font-size: 5px; fill: #8a8372; text-anchor: middle; dominant-baseline: central; }
.col.u { font-weight: 700; fill: #1f2328; font-size: 5.6px; }
.signo { font-size: 8px; font-weight: 700; text-anchor: middle; dominant-baseline: central; }
.pata { stroke: #9aa1a8; stroke-width: 1.2; stroke-linecap: round; }
.pin { fill: #7c838b; }
.res { fill: #e3c894; stroke: #b08f53; stroke-width: 0.5; }
.dio { fill: #262626; }
.banda { fill: #d6d6d6; }
.punta { fill: #cfd5da; stroke: #6d747b; stroke-width: 0.35; }
.bd { fill: #1f2328; }
.bn { font-size: 5px; font-weight: 700; fill: #fff; text-anchor: middle; dominant-baseline: central; }
.pill { fill: #fff; fill-opacity: .94; stroke: #1f2328; stroke-width: .45; }
.bt { font-size: 5.2px; font-weight: 700; fill: #1f2328; dominant-baseline: central; }
.ntag { font-size: 4.5px; font-weight: 700; text-anchor: middle; dominant-baseline: central; }
.rtag { font-size: 5.6px; font-weight: 700; dominant-baseline: central; }
.rtag.nu { fill: #9aa0a6; font-weight: 400; font-style: italic; }
.fte { fill: #e8ecf0; stroke: #8f9aa5; stroke-width: .8; }
.ftit { font-size: 5.4px; font-weight: 700; fill: #3b434b; letter-spacing: .2px; }
.ftn { font-size: 4.8px; font-weight: 700; fill: #a51d1d; }
.ftpm { font-size: 7px; font-weight: 700; fill: #3b434b; text-anchor: middle; dominant-baseline: central; }
.lcdf { fill: #14181c; }
.lcdft { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.4px; font-weight: 700; fill: #5ef08f;
         text-anchor: end; dominant-baseline: central; }
.mmt { font-size: 5.4px; font-weight: 700; fill: #3b434b; text-anchor: middle; letter-spacing: .3px; }
.mmb { fill: #f4c02d; stroke: #c28f0c; stroke-width: .8; }
.mmf { fill: #30353a; }
.mml { fill: #c9d7bd; }
.mmv { font-family: 'DejaVu Sans Mono', monospace; font-size: 11px; font-weight: 700; fill: #1d2a17;
       text-anchor: end; dominant-baseline: central; }
.mmu { font-size: 5px; font-weight: 700; fill: #1d2a17; }
.mmd { fill: #50575e; stroke: #1b1e21; stroke-width: .8; }
.mmp { stroke: #fff; stroke-width: 1.6; stroke-linecap: round; }
.mms { font-size: 6.5px; font-weight: 700; fill: #fff; dominant-baseline: central; }
.mmr { font-size: 4.6px; fill: #cfd5da; dominant-baseline: central; }
.mmj { font-size: 4.8px; font-weight: 700; fill: #fff; dominant-baseline: central; }
.jr { fill: #30353a; stroke: #d62828; stroke-width: 1.4; }
.jb { fill: #30353a; stroke: #111; stroke-width: 1.4; }
.jh { fill: #0b0d0f; }
.sw { fill: none; stroke: #1f2328; stroke-width: 1.4; stroke-linejoin: round; stroke-linecap: round; }
.sf { fill: #1f2328; }
.st { fill: #fff; stroke: #1f2328; stroke-width: 1.4; }
.sd { fill: #1f2328; }
.sm { fill: #fff; stroke: #1f2328; stroke-width: 1.4; }
.smv { font-size: 11px; font-weight: 700; text-anchor: middle; dominant-baseline: central; }
.spm { font-size: 8px; font-weight: 700; }
.sl { font-size: 8.5px; font-weight: 700; fill: #1f2328; }
.sv { font-size: 8px; fill: #57606a; }
.sn { font-size: 8px; font-weight: 700; }
.fz { font-size: 8.5px; font-weight: 700; fill: #1f2328; }
.fz2 { font-size: 7.4px; font-weight: 400; fill: #57606a; }
.fr { font-size: 8.8px; font-weight: 700; dominant-baseline: central; }
.fl { font-family: 'DejaVu Sans', sans-serif; font-size: 1em; }
"""


def pie(pagina):
    return (f'<footer><span>Armado en protoboard · Prácticas 5 a 8 · fuentes de CD a 5 V</span>'
            f'<span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def pagina_practica(pr, pagina):
    chips = "".join(f'<span class="chip{" k" if i == 1 else ""}">{t}</span>' for i, t in enumerate(pr["chips"]))
    nodos = "".join(
        f'<div><span class="np" style="background:{NODE_FILL[k]};color:{NODE_INK[k]};border-color:{NODE_INK[k]}">'
        f'{NODE_TXT[k]}</span>{txt}</div>' for k, txt in pr["nodos"])
    material = "".join(
        f'<li><span class="q">{q}</span>{svg_mini_resistor(r) if r else ""}<span>{t}</span></li>'
        for q, t, r in pr["material"])
    pasos = "".join(f'<tr><td><span class="n">{num}</span></td><td class="el">{el}</td><td>{det}</td></tr>'
                    for num, el, det in pr["pasos"])
    le = pr["lectura"]
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">Práctica {pr["num"]}</div><h1>{pr["titulo"]}</h1></div>
    <div class="chips">{chips}</div>
  </header>
  {svg_diagrama(pr)}
  <div class="bottom">
    <div class="panel">
      <h2>Diagrama con fuentes a 5 V</h2>
      {pr["esquema"]()}
      <div class="nodos">{nodos}</div>
    </div>
    <div class="panel">
      <h2>Material</h2>
      <ul class="mat">{material}</ul>
      <div class="lect">
        <div class="lk">Lectura esperada</div>
        <div class="lv">{le["valor"]}</div>
        <div class="lm">{le["mide"]}<br>{le["calc"]}<br>{le["multisim"]}</div>
        <div class="lm2">Cálculo con 0.7 V por diodo; la medición real puede variar ±0.15 V.</div>
      </div>
    </div>
    <div class="panel">
      <h2>Conexiones en el protoboard (en orden)</h2>
      <table class="pasos">{pasos}</table>
      <p class="nota">{pr["nota"]}</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_intro_1():
    return f"""
<section class="page">
  <div class="kicker">Electrónica · de Multisim al protoboard</div>
  <h1 style="font-size:28px">Armado en protoboard · Prácticas 5, 6, 7 y 8</h1>
  <p class="lead">Circuitos con diodos. Todas las fuentes de corriente directa se toman como de <b>5 V</b>.
  Cada práctica tiene una página con el protoboard dibujado: coloca los componentes en el orden
  <span class="n">1</span> <span class="n">2</span> <span class="n">3</span>… e inserta cada pata en el orificio indicado
  (letra de la fila + número de la columna).</p>
  <div class="grid2">
    <div class="card">
      <h2>1 · Cómo se lee el protoboard</h2>
      <div class="figrow">
        {svg_explicacion()}
        <ol class="marcas">
          <li><span class="m">1</span><span>Cada orificio se nombra con <b>fila (letra) + columna (número)</b>.
            El orificio marcado es {c("C7")}.</span></li>
          <li><span class="m">2</span><span>Los 5 orificios <b>A–E</b> de una misma columna están unidos
            ({c("A4")} a {c("E4")}): es un solo punto del circuito.</span></li>
          <li><span class="m">3</span><span>Igual los 5 orificios <b>F–J</b> de una columna
            ({c("F9")} a {c("J9")}).</span></li>
          <li><span class="m">4</span><span>El <b>canal central</b> separa las dos mitades:
            {c("E4")} y {c("F4")} <b>no</b> están unidos.</span></li>
          <li><span class="m">5</span><span>Cada <b>riel</b> está unido a todo lo largo: la fila de la línea roja
            es un punto y la de la línea azul es otro.</span></li>
        </ol>
      </div>
      <ul class="tips">
        <li>Las dos patas de un componente van en <b>columnas distintas</b>; si quedan en la misma columna, el
          componente queda en corto.</li>
        <li>Si tu protoboard tiene las letras en minúscula (a–j) o los rieles en otro orden, guíate por la letra,
          el número y el <b>color de la línea</b> del riel.</li>
        <li>En protoboards largos los rieles a veces están cortados a la mitad (la línea se interrumpe). Los
          circuitos usan las columnas 1 a 30: conecta la fuente en ese mismo lado.</li>
      </ul>
      <h2 style="margin-top:12px">Colores de cable en los diagramas</h2>
      <div class="leyenda">
        <span class="sw-rojo"></span><span><b>Rojo</b>: +5 V</span>
        <span class="sw-negro"></span><span><b>Negro</b>: tierra (GND, 0 V)</span>
        <span class="sw-azul"></span><span><b>Azul</b>: −5 V</span>
        <span class="sw-amarillo"></span><span><b>Amarillo</b>: puente entre las dos mitades del protoboard</span>
      </div>
      <p style="margin:5px 0 0;color:#57606a">Los colores son una sugerencia: cualquier cable funciona igual.
        Las puntas del multímetro se dibujan roja (VΩ) y negra (COM).</p>
    </div>
    <div class="card">
      <h2>2 · Fuentes de 5 V y rieles</h2>
      {svg_rieles()}
      <table class="t">
        <tr><th>Práctica</th><th>En Multisim</th><th>En el protoboard</th><th>Rieles</th></tr>
        <tr><td>5</td><td>VDC4 = −5 V</td><td><b>−5 V</b> (igual)</td><td>inferiores</td></tr>
        <tr><td>6</td><td>VDC4 (no se ve el valor)</td><td><b>+5 V</b></td><td>superiores</td></tr>
        <tr><td>7</td><td>VDC4 = 20 V</td><td><b>+5 V</b></td><td>superiores</td></tr>
        <tr><td>8</td><td>VDC4 = 10 V · VDC1 = −2 V</td><td><b>+5 V</b> y <b>−5 V</b></td><td>los cuatro</td></tr>
      </table>
      <div class="callout"><b class="t">¿Cómo sale −5 V de una fuente de 5 V?</b>
        La fuente da 5 V entre sus dos terminales. Si su terminal <b>+</b> se conecta a la tierra del circuito
        (GND = 0 V), su terminal <b>−</b> queda 5 V por debajo de tierra: <b>−5 V</b>. Por eso, en la fuente de
        abajo, el riel rojo es GND y el riel azul es −5 V.</div>
      <h2 style="margin-top:12px">Cómo medir con el multímetro</h2>
      <ul class="tips" style="margin-top:0">
        <li>Perilla en <b>V{DC}</b> (voltaje de corriente directa), escala de 20 V.</li>
        <li>Cable rojo en el conector <b>VΩ</b> y cable negro en <b>COM</b>.</li>
        <li>Con el circuito encendido, apoya las puntas en los orificios que indica cada práctica (o en las patas
          del resistor). No se desconecta nada: el multímetro va en paralelo.</li>
        <li>La punta roja va donde Multisim tiene el <b>+</b> del XMM1; así la lectura sale con el mismo signo.</li>
      </ul>
    </div>
  </div>
  {pie(1)}
</section>"""


def pagina_intro_2():
    filas = [("Diodo rectificador 1N4001 (o 1N4007)", "1", "1", "2", "1", None),
             ("Resistor 1 kΩ", "–", "2*", "–", "–", "1 kΩ"),
             ("Resistor 1.2 kΩ", "–", "–", "–", "1", "1.2 kΩ"),
             ("Resistor 2 kΩ", "–", "–", "2", "–", "2 kΩ"),
             ("Resistor 2.2 kΩ", "1", "–", "–", "–", "2.2 kΩ"),
             ("Resistor 4.7 kΩ", "–", "–", "–", "1", "4.7 kΩ"),
             ("Cables para protoboard", "2", "2", "2", "4", None),
             ("Fuente de CD de 5 V", "1", "1", "1", "2", None)]
    tabla = "".join(
        f'<tr><td>{svg_mini_resistor(r) + " " if r else ""}{t}</td>'
        + "".join(f'<td class="num">{v}</td>' for v in vals) + "</tr>"
        for t, *vals, r in filas)
    resistores = "".join(
        f'<div class="rrow">{svg_resistor_grande(v)}<span class="v">{v}</span>'
        f'<span class="b">{" · ".join(RES[v])}</span></div>' for v in RES)
    return f"""
<section class="page">
  <div class="kicker">Antes de empezar</div>
  <h1>Material, identificación de componentes y revisión</h1>
  <div class="grid3 fijo">
    <div class="card">
      <h2>3 · Material por práctica</h2>
      <table class="t">
        <tr><th>Material</th><th>P5</th><th>P6</th><th>P7</th><th>P8</th></tr>
        {tabla}
      </table>
      <p style="margin:8px 0 0">Además: <b>protoboard</b>, <b>multímetro digital</b> con sus puntas y cables
        caimán/banana para la fuente. Resistores de ¼ W al 5 %.</p>
      <p style="margin:6px 0 0">Si armas una práctica a la vez, basta con <b>2 diodos</b>, <b>4 cables</b> y
        <b>2 fuentes</b> (la segunda solo en la práctica 8). Los resistores sí cambian en cada práctica.</p>
      <p style="margin:6px 0 0;color:#57606a">* Práctica 6: en la captura no se ven los valores de R1 y R2; se
        usó 1 kΩ. Si no consigues 2 kΩ para la práctica 7, puedes usar 2.2 kΩ (la lectura cambia un poco).</p>
    </div>
    <div class="card">
      <h2>4 · Identifica los componentes</h2>
      <p style="margin:0 0 4px"><b>Resistores</b> (código de 4 bandas; la dorada va a la derecha):</p>
      {resistores}
      <p style="margin:12px 0 4px"><b>Diodo 1N4001</b>: la banda gris marca el <b>cátodo</b>. En el símbolo, la
        barra es el cátodo y la corriente va del ánodo al cátodo.</p>
      {svg_diodo_grande()}
    </div>
    <div class="card">
      <h2>5 · Antes de encender</h2>
      <ol class="check">
        <li>Arma todo con la fuente <b>apagada o desconectada</b>.</li>
        <li>Revisa la <b>banda</b> de cada diodo: si queda al revés, el diodo no conduce y medirás 0 V.</li>
        <li>Revisa que cada pata esté en la coordenada indicada y que ninguna comparta columna por error.</li>
        <li>Mide la fuente con el multímetro: debe marcar <b>5 V</b>.</li>
        <li>Conecta la fuente y mide con el multímetro en <b>V{DC}</b> (escala de 20 V si no es autorrango).</li>
      </ol>
      <h2 style="margin-top:14px">6 · Si la lectura no coincide</h2>
      <ul class="tips" style="margin-top:0">
        <li><b>Marca 0 V</b>: algún diodo está al revés (revisa la banda) o una pata quedó fuera de su columna.</li>
        <li><b>Sale con el signo contrario</b>: las puntas están invertidas (roja en VΩ, negra en COM).</li>
        <li><b>Sale bastante mayor</b> de lo esperado: algún diodo quedó en corto (sus dos patas en la misma
          columna).</li>
        <li><b>Práctica 8 marca 0 V</b>: falta el cable que une las tierras de las dos fuentes.</li>
        <li><b>Algo se calienta o la fuente baja de 5 V</b>: hay un corto entre rieles; desconecta y revisa.</li>
      </ul>
      <h2 style="margin-top:14px">Contenido</h2>
      <div class="indice">
        <div><b>Práctica 5</b> diodo con −5 V · pág. 3</div>
        <div><b>Práctica 6</b> resistores y diodo a tierra · pág. 4</div>
        <div><b>Práctica 7</b> dos diodos y dos resistores · pág. 5</div>
        <div><b>Práctica 8</b> fuentes de +5 V y −5 V · pág. 6</div>
      </div>
    </div>
  </div>
  <div class="card reg">
    <h2>7 · Registro de mediciones</h2>
    <table class="t">
      <tr><th>Práctica</th><th>Qué se mide</th><th>Punta roja · negra</th><th>Lectura en Multisim</th>
        <th>Esperado con 5 V</th><th style="width:170px">Medido en el protoboard</th></tr>
      <tr><td>5</td><td>Voltaje en R1</td><td>{c("F10")} · {c("G14")}</td><td>−4.327 V (con −5 V)</td>
        <td><b>≈ −4.3 V</b></td><td class="blank"></td></tr>
      <tr><td>6</td><td>Voltaje en R1</td><td>{c("D10")} · {c("E14")}</td><td>— (no aparece en la captura)</td>
        <td><b>≈ 2.15 V</b></td><td class="blank"></td></tr>
      <tr><td>7</td><td>Voltaje en R2</td><td>{c("D16")} · {c("E20")}</td><td>9.348 V (con 20 V)</td>
        <td><b>≈ 1.8 V</b></td><td class="blank"></td></tr>
      <tr><td>8</td><td>Voltaje en R2</td><td>{c("G14")} · {c("H18")}</td><td>— (no aparece en la captura)</td>
        <td><b>≈ 7.4 V</b></td><td class="blank"></td></tr>
    </table>
  </div>
  {pie(2)}
</section>"""


def documento():
    paginas = [pagina_intro_1(), pagina_intro_2()]
    paginas += [pagina_practica(pr, i + 3) for i, pr in enumerate(PRACTICAS)]
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Armado en protoboard · Prácticas 5 a 8</title><style>{CSS}</style></head>'
            f'<body>{"".join(paginas)}</body></html>')


# ─────────────────────────────────────────────────────────────────────────────
def buscar_chrome():
    candidatos = [os.environ.get("CHROME"), "chromium", "chromium-browser", "google-chrome",
                  "google-chrome-stable", "chrome"]
    candidatos += sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"), reverse=True)
    for cand in candidatos:
        if cand and (shutil.which(cand) or Path(cand).is_file()):
            return shutil.which(cand) or cand
    sys.exit("No se encontró Chromium/Chrome. Indica su ruta con la variable CHROME.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "protoboard.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "protoboard.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
