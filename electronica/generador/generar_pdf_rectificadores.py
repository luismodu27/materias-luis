#!/usr/bin/env python3
"""Genera «protoboard_rectificadores.pdf».

Armado en protoboard de la práctica de rectificadores con transformador
(120 V → 12 V con derivación central): media onda, onda completa con
derivación central y puente. Incluye dónde medir y los valores esperados.

Reutiliza el dibujo del protoboard de generar_pdf_protoboard.py.

Uso:
    python3 generar_pdf_rectificadores.py          # escribe el PDF en ../
    python3 generar_pdf_rectificadores.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import math
import subprocess
import tempfile
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_protoboard import (
    DC, FL, NODE_FILL, NODE_INK, NODE_TXT, RES, _resistor, bw, c, cable_html, hole, hx, n, pin, rail,
    ruta_riel, s_linea, s_punto, s_tierra, s_txt, svg, svg_badge, svg_cable, svg_diodo,
    svg_etiquetas_rieles, svg_protoboard)

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "protoboard_rectificadores.pdf"
TOTAL_PAGINAS = 7

RES["120 Ω"] = ["café", "rojo", "café", "dorado"]
NODE_FILL.update({"A": "#c8eccd", "B": "#e3d1f6", "OUT": "#f7caca", "CT": "#d6d6d6"})
NODE_INK.update({"A": "#1b7534", "B": "#6b3aa3", "OUT": "#a51d1d", "CT": "#2b2b2b"})
NODE_TXT.update({"A": "A", "B": "B", "OUT": "SALIDA (+)", "CT": "CT"})

# Cables del secundario (los colores reales varían; aquí se usan los de cada nodo)
CABLE_SEC = {"A": ("#2e9e48", "#1b6b31"), "CT": ("#7d8590", "#3b4148"), "B": ("#8a45c9", "#5b2a8a")}
T_SEC_X = -52                              # x donde salen los cables del secundario
T_Y = {"A": 72, "CT": 96, "B": 120}
CARRIL = {"D": 71, "F": 110, "J": 151}     # y entre filas por donde llega cada cable
TP = {"TP-A": ("E8", "A"), "TP-B": ("F8", "B"), "SALIDA": ("D12", "OUT")}

# Valores esperados (12 V rms en el secundario, 0.7 V por diodo, RL = 120 Ω)
VP_SEC = 12 * math.sqrt(2)
VP_MITAD = VP_SEC / 2
W60 = 2 * math.pi * 60 / 1000             # rad/ms


# ─────────────────────────────────────────────────────────────────────────────
# Transformador, clavija y fusible (lado de 120 V, fuera del protoboard)
# ─────────────────────────────────────────────────────────────────────────────
def svg_lado_120v(num):
    o = ['<rect x="-170" y="-16" width="90" height="156" rx="9" class="zona"/>',
         '<text x="-165" y="-6" class="zonat">⚠ 120 V</text>',
         '<text x="-165" y="1" class="zonat2">no va al protoboard</text>',
         # clavija
         '<rect x="-168" y="12" width="8" height="3" class="espiga"/>',
         '<rect x="-168" y="23" width="8" height="3" class="espiga"/>',
         '<rect x="-160" y="7" width="22" height="24" rx="4" class="clavija"/>',
         '<text x="-149" y="40" class="tlbl" text-anchor="middle">clavija</text>']
    # cordón: un hilo pasa por el fusible
    for d in ("M-138,14 L-124,14 L-124,46", "M-124,64 L-124,82 L-112,82",
              "M-138,25 L-132,25 L-132,110 L-112,110"):
        o.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="2.6" stroke-linejoin="round"/>'
                 f'<path d="{d}" fill="none" stroke="#2b2b2b" stroke-width="1.8" stroke-linejoin="round"/>')
    o += ['<rect x="-128" y="44" width="8" height="22" rx="3.5" class="fusible"/>',
          '<line x1="-124" y1="48" x2="-124" y2="62" stroke="#9aa1a8" stroke-width="1"/>',
          '<text x="-136" y="53" class="tlbl" text-anchor="end">F</text>',
          '<text x="-136" y="60" class="tlbl2" text-anchor="end">0.5 A</text>',
          # transformador
          '<rect x="-112" y="56" width="60" height="80" rx="4" class="nucleo"/>',
          '<rect x="-102" y="62" width="40" height="68" rx="3" class="bobina"/>',
          '<line x1="-82" y1="64" x2="-82" y2="128" stroke="#7a5310" stroke-width="0.6" stroke-dasharray="2 1.5"/>',
          '<text x="-92" y="90" class="tbob" text-anchor="middle">120 V</text>',
          '<text x="-92" y="98" class="tbob2" text-anchor="middle">primario</text>',
          '<text x="-72" y="90" class="tbob" text-anchor="middle">12 V</text>',
          '<text x="-72" y="98" class="tbob2" text-anchor="middle">CT</text>',
          '<text x="-82" y="149" class="tlbl" text-anchor="middle">transformador</text>',
          '<text x="-82" y="156" class="tlbl2" text-anchor="middle">120 V → 12 V con</text>',
          '<text x="-82" y="162" class="tlbl2" text-anchor="middle">derivación central, 1 A</text>']
    for cable, y in T_Y.items():
        o.append(f'<text x="{T_SEC_X + 3}" y="{y - 3.5}" class="tsec" fill="{NODE_INK.get(cable, "#2b2b2b")}">'
                 f'{cable}</text>')
    o.append(svg_badge(-160, -6 + 60, num))
    return "".join(o)


def svg_cable_sec(cable, destino):
    """Cable del secundario hasta un orificio ('D8'), un riel (('B-', col)) o aislado (None)."""
    main, dark = CABLE_SEC[cable]
    x0, y0 = T_SEC_X, T_Y[cable]
    if destino is None:
        return (f'<path d="M{x0},{y0} L{x0 + 12},{y0}" stroke="{dark}" stroke-width="3.2" stroke-linecap="round"/>'
                f'<path d="M{x0},{y0} L{x0 + 12},{y0}" stroke="{main}" stroke-width="2.3" stroke-linecap="round"/>'
                f'<rect x="{x0 + 10}" y="{y0 - 3.4}" width="9" height="6.8" rx="2" class="cinta"/>'
                f'<text x="{x0 + 22}" y="{y0 - 0.5}" class="aisl">sin conectar</text>'
                f'<text x="{x0 + 22}" y="{y0 + 5}" class="aisl">(aislado)</text>')
    if isinstance(destino, tuple):
        xe, ye = rail(*destino)
        d = f"M{x0},{y0} C{x0 + 26},{y0} {xe - 34},{ye} {xe},{ye}"
    else:
        xe, ye = hole(destino)
        yc = CARRIL[destino[0]]
        d = (f"M{x0},{y0} C{x0 + 22},{y0} {x0 + 26},{yc} {x0 + 46},{yc} "
             f"L{xe - 7},{yc} Q{xe},{yc} {xe},{ye}")
    return (f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{main}" stroke-width="2.3" stroke-linecap="round"/>'
            f'<circle cx="{xe}" cy="{ye}" r="1.35" class="punta"/>')


def svg_rl(a, b):
    """Resistor de carga (cuerpo grande, como uno de 2 W)."""
    (x1, y), (x2, _) = hole(a), hole(b)
    return _resistor(x1, x2, y, "120 Ω", L=36, H=9.5) + pin(x1, y) + pin(x2, y)


def svg_tp(nombre):
    ref, nodo = TP[nombre]
    x, y = hole(ref)
    w = 7 + 3.0 * len(nombre)
    return (f'<circle cx="{x}" cy="{y}" r="3" fill="#fff" stroke="{NODE_INK[nodo]}" stroke-width="1.4"/>'
            f'<circle cx="{x}" cy="{y}" r="1.1" fill="{NODE_INK[nodo]}"/>'
            f'<rect x="{x + 4.6}" y="{y - 3.6}" width="{w}" height="7.2" rx="3.6" fill="#fff" '
            f'stroke="{NODE_INK[nodo]}" stroke-width="0.5"/>'
            f'<text x="{x + 4.6 + w / 2}" y="{y + 0.2}" class="tpt" fill="{NODE_INK[nodo]}">{nombre}</text>')


def svg_leyenda_tp(W, tps):
    x = W + 12
    o = [f'<text x="{x}" y="44" class="legt">PUNTOS DE PRUEBA</text>',
         f'<text x="{x}" y="51" class="leg2">alambre en U para enganchar</text>',
         f'<text x="{x}" y="57" class="leg2">las puntas de medición</text>']
    y = 70
    for nombre in tps:
        ref, nodo = TP[nombre]
        o.append(f'<circle cx="{x + 3}" cy="{y}" r="2.8" fill="#fff" stroke="{NODE_INK[nodo]}" stroke-width="1.3"/>'
                 f'<text x="{x + 9}" y="{y}" class="legi" fill="{NODE_INK[nodo]}">{nombre}</text>'
                 f'<text x="{x + 46}" y="{y}" class="legi">{ref}</text>')
        y += 11
    o.append(f'<path d="M{x},{y - 3} h6 M{x + 1},{y - 1} h4 M{x + 2},{y + 1} h2 M{x + 3},{y - 3} v-4" '
             f'stroke="#2b2b2b" stroke-width="0.9" fill="none"/>'
             f'<text x="{x + 9}" y="{y}" class="legi">GND</text>'
             f'<text x="{x + 46}" y="{y - 3}" class="leg2">riel azul</text>'
             f'<text x="{x + 46}" y="{y + 3}" class="leg2">inferior</text>')
    o.append(f'<text x="{x}" y="{y + 16}" class="leg2">Los caimanes del osciloscopio</text>'
             f'<text x="{x}" y="{y + 22}" class="leg2">van solo a GND.</text>')
    return "".join(o)


def svg_armado(ci):
    W = bw()
    o = [svg_protoboard(usadas=ci["usadas"], franjas=ci["franjas"]),
         svg_etiquetas_rieles(W, {"B-": "GND"}),
         svg_leyenda_tp(W, ci["tps"]),
         svg_lado_120v(ci["n_primario"])]
    insignias = []
    for cable, destino in ci["sec"].items():
        o.append(svg_cable_sec(cable, destino))
    for it in ci["items"]:
        if it["t"] == "cable":
            o.append(svg_cable(it["ruta"], it["color"]))
            insignias.append(svg_badge(*it["badge"], it["n"]))
    for it in ci["items"]:
        if it["t"] == "diodo":
            o.append(svg_diodo(it["anodo"], it["catodo"]))
            insignias.append(svg_badge(*it["badge"], it["n"], it["nombre"]))
        elif it["t"] == "rl":
            o.append(svg_rl(it["a"], it["b"]))
            insignias.append(svg_badge(*it["badge"], it["n"], "RL"))
    o += [svg_tp(nombre) for nombre in ci["tps"]]
    o += [svg_badge(x, y, num) for num, (x, y) in ci["badges_sec"]]
    o += insignias
    return svg(f"-174 -18 {W + 174 + 104} 228", o, "diag")


# ─────────────────────────────────────────────────────────────────────────────
# Diagramas esquemáticos
# ─────────────────────────────────────────────────────────────────────────────
def s_ac(x, y, r=10):
    d = (f"M{x - r * 0.6},{y} C{x - r * 0.35},{y - r * 0.75} {x - r * 0.05},{y - r * 0.75} {x},{y} "
         f"S{x + r * 0.35},{y + r * 0.75} {x + r * 0.6},{y}")
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="st"/><path d="{d}" class="sw"/>'


def s_fusible(x1, x2, y):
    xm = (x1 + x2) / 2
    return (s_linea((x1, y), (xm - 8, y), ) + s_linea((xm + 8, y), (x2, y))
            + f'<path d="M{xm - 8},{y} C{xm - 5},{y - 7} {xm - 1},{y - 7} {xm},{y} '
              f'S{xm + 5},{y + 7} {xm + 8},{y}" class="sw"/>'
            + f'<circle cx="{xm - 8}" cy="{y}" r="1.8" class="st"/><circle cx="{xm + 8}" cy="{y}" r="1.8" class="st"/>')


def s_bobina(x, y1, y2, lado, vueltas=5):
    h = (y2 - y1) / vueltas
    d = f"M{x},{y1}" + "".join(
        f" A{h / 2},{h / 2} 0 0 {1 if lado > 0 else 0} {x},{y1 + (i + 1) * h}" for i in range(vueltas))
    return f'<path d="{d}" class="sw"/>'


def s_diodo_g(x1, y1, x2, y2):
    """Diodo con ánodo en (x1, y1) y cátodo en (x2, y2), en cualquier dirección."""
    xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return (s_linea((x1, y1), (x2, y2))
            + f'<g transform="translate({n(xm)},{n(ym)}) rotate({ang:.1f})">'
              '<path d="M-6,-6 L6,0 L-6,6 Z" class="sf"/><line x1="6" y1="-6" x2="6" y2="6" class="sw"/></g>')


def s_res_v2(x, y1, y2):
    ya, yb = y1 + 9, y2 - 9
    paso = (yb - ya) / 6
    zig = [(x + (5 if i % 2 == 0 else -5), ya + paso * (i + 0.5)) for i in range(6)]
    return s_linea((x, y1), (x, ya), *zig, (x, yb), (x, y2))


def s_pill(x, y, texto, nodo, anchor="start"):
    w = 6 + 4.3 * len(texto)
    x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
    return (f'<rect x="{n(x0)}" y="{y - 6}" width="{n(w)}" height="10" rx="5" fill="{NODE_FILL[nodo]}" '
            f'stroke="{NODE_INK[nodo]}" stroke-width="0.6"/>'
            f'<text x="{n(x0 + w / 2)}" y="{y + 1.3}" class="spill" fill="{NODE_INK[nodo]}">{texto}</text>')


def s_entrada(ct):
    """Fuente de 120 V, fusible, primario, núcleo y secundario (con o sin CT conectado)."""
    o = ['<rect x="2" y="12" width="74" height="114" rx="6" class="szona"/>',
         s_txt(6, 21, "120 V", "szt", "start"),
         s_ac(18, 70, 10), s_linea((18, 60), (18, 32), (26, 32)), s_fusible(26, 52, 32),
         s_txt(39, 25, "F", "sv"), s_linea((52, 32), (64, 32), (64, 46)), s_bobina(64, 46, 94, +1),
         s_linea((64, 94), (64, 110), (18, 110), (18, 80)),
         '<line x1="75" y1="44" x2="75" y2="96" class="sw"/><line x1="79" y1="44" x2="79" y2="96" class="sw"/>',
         s_bobina(92, 46, 94, -1), s_txt(97, 58, "12 V", "sv", "start")]
    if ct == "gnd":
        o += [s_linea((92, 70), (106, 70), (106, 78)), s_tierra(106, 78), s_pill(110, 66, "CT", "CT")]
    else:
        o += [s_linea((92, 70), (100, 70)),
              '<path d="M98,67 l5,6 M103,67 l-5,6" stroke="#c0392b" stroke-width="1.4"/>',
              s_txt(105, 74, "CT sin", "sx", "start"), s_txt(105, 81, "conectar", "sx", "start")]
    return o


def esquema_media():
    o = s_entrada(None) + [
        s_linea((92, 46), (92, 32), (120, 32)), s_pill(96, 24, "A", "A"),
        s_diodo_g(120, 32, 150, 32), s_txt(135, 22, "D1", "sl"),
        s_linea((150, 32), (226, 32)), s_punto(196, 32), s_pill(170, 24, "SALIDA", "OUT"),
        s_res_v2(226, 32, 110), s_txt(234, 68, "RL", "sl", "start"), s_txt(234, 78, "120 Ω", "sv", "start"),
        s_linea((92, 94), (92, 110), (226, 110)), s_pill(98, 121, "B", "B"),
        s_punto(150, 110), s_linea((150, 110), (150, 116)), s_tierra(150, 116), s_txt(160, 124, "GND", "sv", "start")]
    return svg("0 0 262 134", o, "esq")


def esquema_ct():
    o = s_entrada("gnd") + [
        s_linea((92, 46), (92, 32), (124, 32)), s_pill(96, 24, "A", "A"),
        s_diodo_g(124, 32, 154, 32), s_txt(139, 22, "D1", "sl"), s_linea((154, 32), (190, 32), (190, 110)),
        s_linea((92, 94), (92, 110), (124, 110)), s_pill(96, 122, "B", "B"),
        s_diodo_g(124, 110, 154, 110), s_txt(139, 124, "D2", "sl"), s_linea((154, 110), (190, 110)),
        s_punto(190, 70), s_linea((190, 70), (226, 70)), s_pill(160, 64, "SALIDA", "OUT"),
        s_res_v2(226, 70, 116), s_txt(234, 90, "RL", "sl", "start"), s_txt(234, 100, "120 Ω", "sv", "start"),
        s_tierra(226, 116)]
    return svg("0 0 262 134", o, "esq")


def esquema_puente():
    top, izq, der, abj = (182, 42), (154, 70), (210, 70), (182, 98)
    o = s_entrada(None) + [
        s_linea((92, 46), (92, 32), (182, 32), top), s_pill(100, 24, "A", "A"),
        s_linea((92, 94), (92, 110), (182, 110), abj), s_pill(100, 122, "B", "B"),
        s_diodo_g(*izq, *top), s_txt(162, 50, "D3", "sl", "end"),
        s_diodo_g(*top, *der), s_txt(202, 50, "D1", "sl", "start"),
        s_diodo_g(*izq, *abj), s_txt(162, 98, "D2", "sl", "end"),
        s_diodo_g(*abj, *der), s_txt(202, 98, "D4", "sl", "start"),
        s_punto(*top), s_punto(*izq), s_punto(*der), s_punto(*abj),
        s_linea(izq, (146, 70), (146, 80)), s_tierra(146, 80), s_pill(146, 62, "−", "CT", "middle"),
        s_linea(der, (234, 70)), s_pill(222, 62, "+", "OUT", "middle"),
        s_res_v2(234, 70, 116), s_txt(241, 90, "RL", "sl", "start"), s_txt(240, 100, "120 Ω", "sv", "start"),
        s_tierra(234, 116)]
    return svg("0 0 262 134", o, "esq")


# ─────────────────────────────────────────────────────────────────────────────
# Pantallas de osciloscopio (formas de onda esperadas)
# ─────────────────────────────────────────────────────────────────────────────
def seno(vp, fase=0.0):
    return lambda t: vp * math.sin(W60 * t + fase)


def media_onda(vp, caida=0.7):
    return lambda t: max(0.0, vp * math.sin(W60 * t) - caida)


def onda_completa(vp, caida):
    return lambda t: max(0.0, abs(vp * math.sin(W60 * t)) - caida)


def svg_osc(trazos, vdiv, tdiv=5, marcas=(), titulo_ch=(), cero=0):
    """Pantalla de 10 x 8 divisiones. trazos: [(fn(t_ms) -> V, color, punteado)].

    cero: cuántas divisiones por debajo del centro queda la línea de 0 V.
    """
    D = 20
    Wd, Hd = 10 * D, 8 * D
    y0 = Hd / 2 + cero * D
    o = [f'<rect x="0" y="0" width="{Wd}" height="{Hd}" rx="4" class="oscp"/>']
    for i in range(1, 10):
        o.append(f'<line x1="{i * D}" y1="0" x2="{i * D}" y2="{Hd}" class="{"oscc" if i == 5 else "oscg"}"/>')
    for j in range(1, 8):
        o.append(f'<line x1="0" y1="{j * D}" x2="{Wd}" y2="{j * D}" class="{"oscc" if j == 4 else "oscg"}"/>')
    o.append('<clipPath id="pantalla-{id}"><rect x="0" y="0" width="200" height="160"/></clipPath>')
    trazos_svg = []
    for fn, color, punteado in trazos:
        pts = []
        for k in range(601):
            t = k / 600 * 10 * tdiv
            pts.append(f"{k / 600 * Wd:.1f},{y0 - fn(t) / vdiv * D:.1f}")
        dash = ' stroke-dasharray="4 3"' if punteado else ""
        trazos_svg.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" '
                          f'stroke-width="1.8" stroke-linejoin="round"{dash}/>')
    for v, texto, color in marcas:
        y = y0 - v / vdiv * D
        yt = y - 3
        ancho = 4.1 * len(texto) + 4
        trazos_svg.append(f'<line x1="0" y1="{y:.1f}" x2="{Wd}" y2="{y:.1f}" stroke="{color}" stroke-width="0.8" '
                          f'stroke-dasharray="2 2"/>'
                          f'<rect x="{Wd - 4 - ancho:.1f}" y="{yt - 7:.1f}" width="{ancho:.1f}" height="9" rx="2" '
                          f'fill="#101418" fill-opacity="0.85"/>'
                          f'<text x="{Wd - 6}" y="{yt:.1f}" class="oscm" fill="{color}" '
                          f'text-anchor="end">{texto}</text>')
    color0 = trazos[0][1]
    trazos_svg.append(f'<path d="M0,{y0 - 4} L6,{y0} L0,{y0 + 4} Z" fill="{color0}"/>'
                      f'<text x="8" y="{y0 + 3}" class="oscm" fill="{color0}">0 V</text>')
    o.append('<g clip-path="url(#pantalla-{id})">' + "".join(trazos_svg) + "</g>")
    for i, (texto, color) in enumerate(titulo_ch):
        o.append(f'<rect x="2" y="{2 + i * 9}" width="{4.3 * len(texto) + 4:.1f}" height="9" rx="2" '
                 f'fill="#101418" fill-opacity="0.85"/>'
                 f'<text x="4" y="{9 + i * 9}" class="osct" fill="{color}">{texto}</text>')
    o.append(f'<text x="{Wd - 4}" y="{Hd - 4}" class="osct" fill="#cfd5da" text-anchor="end">'
             f'{tdiv} ms/div</text>')
    return o


_osc_id = [0]


def osc(*args, **kwargs):
    _osc_id[0] += 1
    partes = "".join(svg_osc(*args, **kwargs)).replace("{id}", str(_osc_id[0]))
    return f'<svg viewBox="-2 -2 204 164" class="osc" xmlns="http://www.w3.org/2000/svg">{partes}</svg>'


AMARILLO, CIAN, MAGENTA = "#ffd23f", "#4fd1e8", "#f472d0"


# ─────────────────────────────────────────────────────────────────────────────
# Datos de cada circuito
# ─────────────────────────────────────────────────────────────────────────────
def sec_html(cable):
    return f'<span class="sw-{cable}"></span>Cable {cable}'


PASO_PRIMARIO = ("Primario (120 V)", f"clavija {FL} fusible {FL} primario, <b>fuera del protoboard</b>. "
                 "Conecta la clavija <b>al final</b>.")

CIRCUITOS = [
    dict(
        num=1, titulo="Rectificador de media onda", n_primario=9,
        chips=["Secundario completo A–B (12 V)", "1 diodo", "Salida: media onda, 60 Hz"],
        sec={"A": "D8", "CT": None, "B": ("B-", 1)},
        badges_sec=[(1, (-24, 64)), (2, (-12, 154)), (3, (-44, 106))],
        usadas=[8, 12, 20],
        franjas=[(8, "arriba", "A"), (12, "arriba", "OUT"), (12, "abajo", "OUT"), (20, "abajo", "GND")],
        items=[
            dict(t="diodo", n=4, nombre="D1", anodo="B8", catodo="B12", badge=(hx(10), 47.5)),
            dict(t="cable", n=5, color="amarillo", ruta=[hole("E12"), hole("F12")], badge=(hx(11) - 1, 101)),
            dict(t="rl", n=6, a="G12", b="G20", badge=(hx(16), 137)),
            dict(t="cable", n=7, color="negro", ruta=ruta_riel("J20", "B-", 1), badge=(hx(19) - 1, 156)),
        ],
        tps=["TP-A", "SALIDA"],
        esquema=esquema_media,
        nodos=[("A", "A", "columna 8, arriba (A–E)"), ("OUT", "SALIDA", "columna 12 (arriba y abajo)"),
               ("B", "B", "riel azul inferior = GND"), ("CT", "CT", "no se usa (aislado)")],
        pasos=[
            (1, sec_html("A"), f"del secundario {FL} {c('D8')}"),
            (2, sec_html("B"), f"del secundario {FL} riel azul inferior (GND)"),
            (3, sec_html("CT"), "derivación central: <b>sin conectar</b>, aísla la punta con cinta"),
            (4, "D1 · 1N4001", f"ánodo {c('B8')} · cátodo (banda) {c('B12')}"),
            (5, cable_html("amarillo"), f"{c('E12')} {FL} {c('F12')} (lleva la salida a la mitad de abajo)"),
            (6, "RL · 120 Ω", f"una pata en {c('G12')} y la otra en {c('G20')}"),
            (7, cable_html("negro"), f"{c('J20')} {FL} riel azul inferior (GND)"),
            (8, "Puntos de prueba", f"TP-A en {c('E8')} · SALIDA en {c('D12')}"),
            (9,) + PASO_PRIMARIO,
        ],
        material=["1 diodo 1N4001", "1 resistor de 120 Ω (mejor de 2 W)", "2 cables: amarillo y negro",
                  "2 alambres para puntos de prueba", "Transformador, clavija y fusible"],
        avisos=["RL disipa ≈ 0.55 W: una de ½ W se calienta. Usa una de 2 W, o dos de 120 Ω ½ W en serie "
                f"({c('G12')}–{c('G16')} y {c('H16')}–{c('H20')}).",
                "La derivación central (CT) no se usa: que su punta no toque nada."],
        mediciones=[
            ("a", "Voltaje de línea (primario)", "Multímetro V~ (200 V o 750 V)",
             "En el contacto o en la clema del primario, nunca en el protoboard",
             "≈ 120 V rms (puede ser 127 V) → Vp = 1.414 × Vrms ≈ 170 V"),
            ("a", "Secundario A–B", "Multímetro V~ 20 V", f"Roja en TP-A ({c('E8')}), negra en GND",
             "≈ 12 V rms → Vp ≈ 17 V"),
            ("b", "Onda en el secundario", "Osciloscopio CH1 · DC · 5 V/div · 5 ms/div",
             "Punta en TP-A, caimán en GND", "Senoidal de ±17 V, 60 Hz"),
            ("b", "Onda en RL", "Osciloscopio CH2 · DC · 5 V/div",
             f"Punta en SALIDA ({c('D12')}), caimán en GND",
             "Solo los semiciclos positivos: Vp ≈ 16.3 V · Vprom = Vp ÷ π ≈ 5.2 V"),
            ("c", "PIV del diodo", "Cálculo", "—", "PIV = Vp(sec) ≈ 17 V (el 1N4001 aguanta 50 V)"),
            ("d", "Diodo invertido", "Osciloscopio CH2 y multímetro V⎓",
             f"Con la clavija desconectada, voltea D1: banda en {c('B8')}, ánodo en {c('B12')}",
             "Quedan los semiciclos negativos: ≈ −16.3 V pico; V⎓ ≈ −5.2 V"),
            ("e", "V⎓ en RL y corriente", "Multímetro V⎓ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 5.2 V → I = V ÷ 120 Ω ≈ 43 mA"),
            ("f", "V~ en RL", "Multímetro V~ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 6.3 V con multímetro true RMS (otros pueden marcar distinto)"),
        ],
        osc=[
            ("Secundario · CH1 en TP-A", lambda: osc(
                [(seno(VP_SEC), AMARILLO, False)], 5,
                marcas=[(VP_SEC, "+17 V", AMARILLO), (-VP_SEC, "−17 V", AMARILLO)],
                titulo_ch=[("CH1 5 V/div", AMARILLO)])),
            ("Salida en RL · CH2 en SALIDA", lambda: osc(
                [(media_onda(VP_SEC), CIAN, False)], 5,
                marcas=[(VP_SEC - 0.7, "Vp ≈ 16.3 V", CIAN), ((VP_SEC - 0.7) / math.pi, "Vprom ≈ 5.2 V", "#ffffff")],
                titulo_ch=[("CH2 5 V/div", CIAN)], cero=3)),
        ],
        notas=["Para ver mejor la salida, baja la línea de 0 V unas 3 divisiones con la perilla POSITION (como en las pantallas de arriba). Usa acoplamiento DC, no AC.",
               "Aquí GND es el cable B del secundario: los dos caimanes del osciloscopio van al riel azul inferior.",
               "Si en la salida no ves nada, revisa la banda del diodo y que la clavija esté conectada.",
               "Con poca carga el transformador da algo más de 12 V y la línea puede ser de 127 V: tus lecturas "
               "pueden salir hasta ~15 % más altas. Recalcula con lo que midas en el inciso a)."],
    ),
    dict(
        num=2, titulo="Onda completa con derivación central", n_primario=11,
        chips=["Cada mitad del secundario: 6 V", "2 diodos", "Salida: onda completa, 120 Hz"],
        sec={"A": "D8", "CT": "F4", "B": "J8"},
        badges_sec=[(1, (-24, 64)), (3, (-26, 104)), (2, (-24, 140))],
        usadas=[4, 8, 12, 20],
        franjas=[(8, "arriba", "A"), (8, "abajo", "B"), (12, "arriba", "OUT"), (12, "abajo", "OUT"),
                 (4, "abajo", "GND"), (20, "abajo", "GND")],
        items=[
            dict(t="cable", n=4, color="negro", ruta=ruta_riel("J4", "B-", -1), badge=(hx(5) + 1, 160)),
            dict(t="diodo", n=5, nombre="D1", anodo="B8", catodo="B12", badge=(hx(10), 47.5)),
            dict(t="diodo", n=6, nombre="D2", anodo="H8", catodo="H12", badge=(hx(10), 128)),
            dict(t="cable", n=7, color="amarillo", ruta=[hole("E12"), hole("F12")], badge=(hx(11) - 1, 101)),
            dict(t="rl", n=8, a="G12", b="G20", badge=(hx(16), 147)),
            dict(t="cable", n=9, color="negro", ruta=ruta_riel("J20", "B-", 1), badge=(hx(19) - 1, 156)),
        ],
        tps=["TP-A", "TP-B", "SALIDA"],
        esquema=esquema_ct,
        nodos=[("A", "A", "columna 8, arriba (A–E)"), ("B", "B", "columna 8, abajo (F–J)"),
               ("CT", "CT", "columna 4 abajo → riel azul inferior (GND)"),
               ("OUT", "SALIDA", "columna 12 (arriba y abajo)")],
        pasos=[
            (1, sec_html("A"), f"del secundario {FL} {c('D8')}"),
            (2, sec_html("B"), f"del secundario {FL} {c('J8')}"),
            (3, sec_html("CT"), f"derivación central {FL} {c('F4')}"),
            (4, cable_html("negro"), f"{c('J4')} {FL} riel azul inferior (el CT queda en GND)"),
            (5, "D1 · 1N4001", f"ánodo {c('B8')} · cátodo (banda) {c('B12')}"),
            (6, "D2 · 1N4001", f"ánodo {c('H8')} · cátodo (banda) {c('H12')}"),
            (7, cable_html("amarillo"), f"{c('E12')} {FL} {c('F12')} (une los dos cátodos: salida)"),
            (8, "RL · 120 Ω", f"una pata en {c('G12')} y la otra en {c('G20')}"),
            (9, cable_html("negro"), f"{c('J20')} {FL} riel azul inferior (GND)"),
            (10, "Puntos de prueba", f"TP-A en {c('E8')} · TP-B en {c('F8')} · SALIDA en {c('D12')}"),
            (11,) + PASO_PRIMARIO,
        ],
        material=["2 diodos 1N4001", "1 resistor de 120 Ω (aquí ½ W sí aguanta: ≈ 0.25 W)",
                  "3 cables: amarillo y 2 negros", "3 alambres para puntos de prueba",
                  "Transformador, clavija y fusible"],
        avisos=[f"Desde el circuito 1: el cable B pasa del riel a {c('J8')}, el CT va a {c('F4')}, se agrega el "
                f"cable negro {c('J4')} → riel y el diodo D2. Lo demás no se mueve.",
                "Los dos diodos van con la banda hacia la derecha (hacia la salida)."],
        mediciones=[
            ("a", "Voltaje de línea (primario)", "Multímetro V~ (200 V o 750 V)",
             "En el contacto o en la clema del primario, nunca en el protoboard", "≈ 120 V rms → Vp ≈ 170 V"),
            ("a", "Secundario completo A–B", "Multímetro V~ 20 V",
             f"Roja en TP-A ({c('E8')}), negra en TP-B ({c('F8')})", "≈ 12 V rms → Vp ≈ 17 V"),
            ("a", "Cada mitad: A–CT y B–CT", "Multímetro V~ 20 V", "Roja en TP-A o en TP-B, negra en GND",
             "≈ 6 V rms cada una → Vp ≈ 8.5 V"),
            ("b", "Ondas del secundario", "Osciloscopio CH1 en TP-A y CH2 en TP-B · DC · 5 V/div · 5 ms/div",
             "Los dos caimanes en GND", "Dos senoidales de ±8.5 V, opuestas (desfasadas 180°)"),
            ("b", "Onda en RL", "Osciloscopio CH1 · DC · 2 V/div", f"Punta en SALIDA ({c('D12')}), caimán en GND",
             "Un pulso en cada semiciclo (120 Hz): Vp ≈ 7.8 V · Vprom = 2Vp ÷ π ≈ 5.0 V"),
            ("c", "PIV de cada diodo", "Cálculo", "—", "PIV = 2·Vp(sal) + 0.7 V ≈ 16.3 V"),
            ("d", "Diodos invertidos", "Osciloscopio y multímetro V⎓",
             f"Clavija desconectada: voltea <b>los dos</b> diodos (bandas en {c('B8')} y {c('H8')})",
             "Pulsos negativos de ≈ −7.8 V; V⎓ ≈ −5.0 V. Nunca voltees solo uno: hace corto"),
            ("e", "V⎓ en RL y corriente", "Multímetro V⎓ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 5.0 V → I ≈ 41 mA"),
            ("f", "V~ en RL", "Multímetro V~ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 2.4 V con multímetro true RMS"),
        ],
        osc=[
            ("Secundario · CH1 en TP-A, CH2 en TP-B", lambda: osc(
                [(seno(VP_MITAD), AMARILLO, False), (seno(VP_MITAD, math.pi), CIAN, True)], 5,
                marcas=[(VP_MITAD, "+8.5 V", "#ffffff")],
                titulo_ch=[("CH1 5 V/div (A)", AMARILLO), ("CH2 5 V/div (B)", CIAN)])),
            ("Salida en RL · CH1 en SALIDA", lambda: osc(
                [(onda_completa(VP_MITAD, 0.7), AMARILLO, False)], 2,
                marcas=[(VP_MITAD - 0.7, "Vp ≈ 7.8 V", AMARILLO),
                        (2 * (VP_MITAD - 0.7) / math.pi, "Vprom ≈ 5.0 V", "#ffffff")],
                titulo_ch=[("CH1 2 V/div", AMARILLO)], cero=3)),
        ],
        notas=["Para ver mejor la salida, baja la línea de 0 V unas 3 divisiones con la perilla POSITION (como en las pantallas de arriba). Usa acoplamiento DC, no AC.",
               "⚠ Los caimanes del osciloscopio van <b>solo a GND</b> (= CT). Si pones uno en A o en B, "
               "pones en corto medio secundario.",
               "Para ver el secundario completo (A–B) usa la función MATH: CH1 − CH2 (senoidal de ±17 V).",
               "Si solo ves un pulso por ciclo, uno de los diodos está al revés o no hace contacto."],
    ),
    dict(
        num=3, titulo="Puente rectificador de onda completa", n_primario=12,
        chips=["Secundario completo A–B (12 V)", "4 diodos · el CT no se usa", "Salida: onda completa, 120 Hz"],
        sec={"A": "D8", "CT": None, "B": "J8"},
        badges_sec=[(1, (-24, 64)), (3, (-44, 106)), (2, (-24, 140))],
        usadas=[4, 8, 12, 20],
        franjas=[(8, "arriba", "A"), (8, "abajo", "B"), (12, "arriba", "OUT"), (12, "abajo", "OUT"),
                 (4, "arriba", "GND"), (4, "abajo", "GND"), (20, "abajo", "GND")],
        items=[
            dict(t="diodo", n=4, nombre="D3", anodo="C4", catodo="C8", badge=(hx(6), 57)),
            dict(t="diodo", n=5, nombre="D1", anodo="B8", catodo="B12", badge=(hx(10), 47.5)),
            dict(t="diodo", n=6, nombre="D2", anodo="I4", catodo="I8", badge=(hx(6), 137)),
            dict(t="diodo", n=7, nombre="D4", anodo="H8", catodo="H12", badge=(hx(10), 128)),
            dict(t="cable", n=8, color="amarillo", ruta=[hole("E4"), hole("F4")], badge=(hx(5) + 1, 101)),
            dict(t="cable", n=8, color="amarillo", ruta=[hole("E12"), hole("F12")], badge=(hx(11) - 1, 101)),
            dict(t="rl", n=9, a="G12", b="G20", badge=(hx(16), 147)),
            dict(t="cable", n=10, color="negro", ruta=ruta_riel("J4", "B-", -1), badge=(hx(5) + 1, 160)),
            dict(t="cable", n=10, color="negro", ruta=ruta_riel("J20", "B-", 1), badge=(hx(19) - 1, 156)),
        ],
        tps=["TP-A", "TP-B", "SALIDA"],
        esquema=esquema_puente,
        nodos=[("A", "A", "columna 8, arriba"), ("B", "B", "columna 8, abajo"),
               ("OUT", "+", "columna 12 (salida)"), ("GND", "−", "columna 4 → riel azul inferior (GND)"),
               ("CT", "CT", "no se usa (aislado)")],
        pasos=[
            (1, sec_html("A"), f"del secundario {FL} {c('D8')}"),
            (2, sec_html("B"), f"del secundario {FL} {c('J8')}"),
            (3, sec_html("CT"), "<b>sin conectar</b> y aislado (en el puente no se usa)"),
            (4, "D3 · 1N4001", f"ánodo {c('C4')} · cátodo (banda) {c('C8')}"),
            (5, "D1 · 1N4001", f"ánodo {c('B8')} · cátodo (banda) {c('B12')}"),
            (6, "D2 · 1N4001", f"ánodo {c('I4')} · cátodo (banda) {c('I8')}"),
            (7, "D4 · 1N4001", f"ánodo {c('H8')} · cátodo (banda) {c('H12')}"),
            (8, cable_html("amarillo"), f"{c('E4')} {FL} {c('F4')} (−) y {c('E12')} {FL} {c('F12')} (+)"),
            (9, "RL · 120 Ω", f"una pata en {c('G12')} y la otra en {c('G20')}"),
            (10, cable_html("negro"), f"{c('J4')} y {c('J20')} {FL} riel azul inferior (GND)"),
            (11, "Puntos de prueba", f"TP-A en {c('E8')} · TP-B en {c('F8')} · SALIDA en {c('D12')}"),
            (12,) + PASO_PRIMARIO,
        ],
        material=["4 diodos 1N4001", "1 resistor de 120 Ω de 2 W (con ½ W se calienta mucho)",
                  "4 cables: 2 amarillos y 2 negros", "3 alambres para puntos de prueba",
                  "Transformador, clavija y fusible"],
        avisos=[f"Desde el circuito 2: <b>quita el CT de {c('F4')} y aíslalo</b>. El D2 del circuito 2 se queda y "
                f"ahora es D4; agrega D3, D2 y el cable amarillo {c('E4')} → {c('F4')}.",
                "Los 4 diodos van con la banda hacia la derecha. Uno al revés pone en corto el secundario.",
                "RL disipa ≈ 1 W: usa una de 2 W (o dos de 120 Ω ½ W en serie, como en el circuito 1)."],
        mediciones=[
            ("a", "Voltaje de línea (primario)", "Multímetro V~ (200 V o 750 V)",
             "En el contacto o en la clema del primario, nunca en el protoboard", "≈ 120 V rms → Vp ≈ 170 V"),
            ("a", "Secundario A–B", "Multímetro V~ 20 V",
             f"Roja en TP-A ({c('E8')}), negra en TP-B ({c('F8')})", "≈ 12 V rms → Vp ≈ 17 V"),
            ("b", "Onda en el secundario", "Osciloscopio CH1 en TP-A, CH2 en TP-B · MATH: CH1 − CH2 · 5 V/div",
             "Los dos caimanes en GND (nunca en A ni en B)", "Senoidal de ±17 V, 60 Hz (en la traza MATH)"),
            ("b", "Onda en RL", "Osciloscopio CH1 · DC · 5 V/div · 5 ms/div",
             f"Punta en SALIDA ({c('D12')}), caimán en GND",
             "Un pulso en cada semiciclo (120 Hz): Vp ≈ 15.6 V · Vprom = 2Vp ÷ π ≈ 9.9 V"),
            ("c", "PIV de cada diodo", "Cálculo", "—", "PIV = Vp(sal) + 0.7 V ≈ 16.3 V"),
            ("d", "V⎓ en RL y corriente", "Multímetro V⎓ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 9.9 V → I ≈ 83 mA"),
            ("e", "V~ en RL", "Multímetro V~ 20 V", "Roja en SALIDA, negra en GND",
             "≈ 4.8 V con multímetro true RMS"),
        ],
        osc=[
            ("Secundario · MATH = CH1 (TP-A) − CH2 (TP-B)", lambda: osc(
                [(seno(VP_SEC), MAGENTA, False)], 5,
                marcas=[(VP_SEC, "+17 V", MAGENTA), (-VP_SEC, "−17 V", MAGENTA)],
                titulo_ch=[("MATH 5 V/div", MAGENTA)])),
            ("Salida en RL · CH1 en SALIDA", lambda: osc(
                [(onda_completa(VP_SEC, 1.4), AMARILLO, False)], 5,
                marcas=[(VP_SEC - 1.4, "Vp ≈ 15.6 V", AMARILLO),
                        (2 * (VP_SEC - 1.4) / math.pi, "Vprom ≈ 9.9 V", "#ffffff")],
                titulo_ch=[("CH1 5 V/div", AMARILLO)], cero=3)),
        ],
        notas=["Para ver mejor la salida, baja la línea de 0 V unas 3 divisiones con la perilla POSITION (como en las pantallas de arriba). Usa acoplamiento DC, no AC.",
               "⚠ En el puente <b>ningún caimán va en A ni en B</b>: los caimanes están unidos entre sí y a "
               "tierra; con uno en A (o B) y otro en GND pones en corto el secundario a través de un diodo.",
               "Por eso el secundario se ve con MATH (CH1 − CH2) y ambos caimanes en GND.",
               "Aunque el título de la práctica dice «con derivación central», en el puente el CT no se conecta.",
               "RL se calienta (≈ 1 W): no la toques mientras esté conectada."],
    ),
]


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
CSS_EXTRA = """
.alerta { display: flex; gap: 8px; align-items: center; background: #fdecea; border: 1px solid #f1aeb5;
          color: #842029; border-radius: 7px; padding: 4px 10px; font-size: 10.5px; margin-top: 6px; }
.alerta b { color: #842029; }
.bottom.arm { grid-template-columns: 266px 1fr 222px; }
.bottom.arm table.pasos td { padding: 2.1px 4px; }
ul.av { margin: 6px 0 0; padding-left: 15px; font-size: 10px; line-height: 1.38; color: #3d444d; }
ul.av li { margin-bottom: 4px; }
ul.mat2 { margin: 0; padding-left: 15px; font-size: 10.4px; line-height: 1.45; }
.nodos2 { display: grid; grid-template-columns: auto 1fr; gap: 2px 6px; margin-top: 4px; font-size: 9.6px;
          align-items: center; }
table.med { width: 100%; border-collapse: collapse; font-size: 10.3px; margin-top: 8px; }
table.med th { text-align: left; font-size: 9px; text-transform: uppercase; letter-spacing: .06em; color: #57606a;
               border-bottom: 1.5px solid #1f2328; padding: 3px 5px; }
table.med td { border-bottom: 1px solid #eef1f4; padding: 4px 5px; vertical-align: top; line-height: 1.3; }
table.med td.inc { font-weight: 700; text-align: center; width: 22px; }
table.med td.esp { font-weight: 700; }
table.med td.medido { width: 92px; border-bottom: 1.4px solid #8c959f; }
.recuerda { font-size: 10px; color: #3d444d; margin-top: 6px; }
.osc-row { display: grid; grid-template-columns: 1fr 1fr 262px; gap: 12px; margin-top: 10px; flex: 1;
           min-height: 0; }
.osc-card { border: 1px solid #d8dee4; border-radius: 8px; padding: 7px 9px; display: flex; flex-direction: column; }
.osc-card h3 { margin: 0 0 5px; font-size: 10.5px; }
.osc { width: 100%; height: auto; display: block; }
.card.peligro { border: 2px solid #e5534b; background: #fff6f5; }
.card.peligro h2 { color: #b42318; }
.grid3b { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; margin-top: 10px; }
table.res { width: 100%; border-collapse: collapse; font-size: 10.4px; }
table.res th, table.res td { border-bottom: 1px solid #eef1f4; padding: 3px 6px; text-align: center; }
table.res th { font-size: 9px; text-transform: uppercase; letter-spacing: .06em; color: #57606a;
               border-bottom: 1.5px solid #1f2328; }
table.res td:first-child, table.res th:first-child { text-align: left; }
.sw-A { background: #2e9e48; } .sw-B { background: #8a45c9; } .sw-CT { background: #7d8590; }
.zona { fill: #fff1f0; stroke: #e5534b; stroke-width: 1.2; stroke-dasharray: 4 2.5; }
.zonat { font-size: 6.4px; font-weight: 700; fill: #b42318; }
.zonat2 { font-size: 4.8px; font-weight: 700; fill: #b42318; }
.espiga { fill: #c0c4c8; stroke: #7d8590; stroke-width: .4; }
.clavija { fill: #2f3338; }
.fusible { fill: #f5f7f9; stroke: #6e7781; stroke-width: .7; }
.nucleo { fill: #5f666e; stroke: #3b4148; stroke-width: .6; }
.bobina { fill: #e7b247; stroke: #9a6b14; stroke-width: .6; }
.tbob { font-size: 5.6px; font-weight: 700; fill: #3d2a05; }
.tbob2 { font-size: 4.4px; fill: #3d2a05; }
.tlbl { font-size: 5.2px; font-weight: 700; fill: #3b434b; }
.tlbl2 { font-size: 4.4px; fill: #57606a; }
.tsec { font-size: 5.4px; font-weight: 700; }
.cinta { fill: #1f2328; }
.aisl { font-size: 4.3px; fill: #b42318; font-weight: 700; }
.tpt { font-size: 4.4px; font-weight: 700; text-anchor: middle; dominant-baseline: central; }
.legt { font-size: 5.4px; font-weight: 700; fill: #1f2328; letter-spacing: .2px; }
.leg2 { font-size: 4.4px; fill: #57606a; dominant-baseline: central; }
.legi { font-size: 5.2px; font-weight: 700; fill: #1f2328; dominant-baseline: central; }
.szona { fill: #fff1f0; stroke: #e5534b; stroke-width: .9; stroke-dasharray: 3 2; }
.szt { font-size: 7px; font-weight: 700; fill: #b42318; }
.sx { font-size: 6.5px; fill: #b42318; font-weight: 700; }
.spill { font-size: 6.6px; font-weight: 700; text-anchor: middle; }
.oscp { fill: #101418; }
.oscg { stroke: #2e3742; stroke-width: .6; stroke-dasharray: 1.5 1.5; }
.oscc { stroke: #4a5664; stroke-width: .8; }
.osct { font-size: 7px; font-weight: 700; font-family: 'DejaVu Sans Mono', monospace; }
.oscm { font-size: 7px; font-weight: 700; }
"""


def pie(pagina):
    return (f'<footer><span>Rectificadores con transformador · armado en protoboard</span>'
            f'<span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


ALERTA = ('<div class="alerta"><span>⚠</span><span><b>120 V:</b> la clavija, el fusible y el primario van '
          '<b>fuera del protoboard</b>. Arma y cambia conexiones con la clavija desconectada.</span></div>')


def pagina_armado(ci, pagina):
    chips = "".join(f'<span class="chip{" k" if i == 0 else ""}">{t}</span>' for i, t in enumerate(ci["chips"]))
    nodos = "".join(
        f'<span class="np" style="background:{NODE_FILL[k]};color:{NODE_INK[k]};border-color:{NODE_INK[k]}">'
        f'{et}</span><span>{txt}</span>' for k, et, txt in ci["nodos"])
    pasos = "".join(f'<tr><td><span class="n">{num}</span></td><td class="el">{el}</td><td>{det}</td></tr>'
                    for num, el, det in ci["pasos"])
    material = "".join(f"<li>{m}</li>" for m in ci["material"])
    avisos = "".join(f"<li>{a}</li>" for a in ci["avisos"])
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">Circuito {ci["num"]} de 3 · armado</div><h1>{ci["titulo"]}</h1></div>
    <div class="chips">{chips}</div>
  </header>
  {ALERTA}
  {svg_armado(ci)}
  <div class="bottom arm">
    <div class="panel">
      <h2>Diagrama</h2>
      {ci["esquema"]()}
      <div class="nodos2">{nodos}</div>
    </div>
    <div class="panel">
      <h2>Conexiones en el protoboard (en orden)</h2>
      <table class="pasos">{pasos}</table>
    </div>
    <div class="panel">
      <h2>Material de este circuito</h2>
      <ul class="mat2">{material}</ul>
      <ul class="av">{avisos}</ul>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_mediciones(ci, pagina):
    filas = "".join(
        f'<tr><td class="inc">{inc})</td><td><b>{que}</b></td><td>{instr}</td><td>{donde}</td>'
        f'<td class="esp">{esp}</td><td class="medido"></td></tr>'
        for inc, que, instr, donde, esp in ci["mediciones"])
    tarjetas = "".join(f'<div class="osc-card"><h3>{titulo}</h3>{fn()}</div>' for titulo, fn in ci["osc"])
    notas = "".join(f"<li>{t}</li>" for t in ci["notas"])
    tps = " · ".join(f"<b>{t}</b> = {c(TP[t][0])}" for t in ci["tps"])
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">Circuito {ci["num"]} de 3 · mediciones</div><h1>{ci["titulo"]}: qué y dónde medir</h1></div>
    <div class="chips"><span class="chip">Valores para 12 V rms y 0.7 V por diodo</span></div>
  </header>
  <div class="recuerda">Puntos de prueba: {tps} · <b>GND</b> = riel azul inferior.
    Mide los voltajes en el protoboard solo del lado del secundario.</div>
  <table class="med">
    <tr><th>Inc.</th><th>Qué mides</th><th>Instrumento</th><th>Dónde van las puntas</th><th>Valor esperado</th>
      <th>Medido</th></tr>
    {filas}
  </table>
  <div class="osc-row">
    {tarjetas}
    <div class="panel"><h2>Ojo al medir</h2><ul class="av">{notas}</ul></div>
  </div>
  {pie(pagina)}
</section>"""


def svg_trafo_figura():
    """Transformador con sus cinco cables para la página de introducción."""
    o = ['<rect x="56" y="18" width="70" height="92" rx="5" class="nucleo"/>',
         '<rect x="66" y="12" width="50" height="104" rx="4" class="bobina"/>',
         '<line x1="91" y1="14" x2="91" y2="114" stroke="#7a5310" stroke-width="0.8" stroke-dasharray="3 2"/>',
         '<text x="78" y="62" class="tbob" text-anchor="middle" style="font-size:8px">120 V</text>',
         '<text x="104" y="62" class="tbob" text-anchor="middle" style="font-size:8px">12 V</text>',
         '<text x="104" y="72" class="tbob2" text-anchor="middle" style="font-size:6px">con CT</text>']
    for y in (40, 88):
        o.append(f'<path d="M56,{y} L12,{y}" stroke="#000" stroke-width="3.2"/>'
                 f'<path d="M56,{y} L12,{y}" stroke="#2b2b2b" stroke-width="2.3"/>')
    o += ['<text x="8" y="66" class="tlbl" style="font-size:7px">primario</text>',
          '<text x="8" y="74" class="tlbl2" style="font-size:6px">2 cables · 120 V</text>',
          '<text x="8" y="81" class="tlbl2" style="font-size:6px">(a la clavija)</text>']
    for cable, y in (("A", 34), ("CT", 64), ("B", 94)):
        main, dark = CABLE_SEC[cable]
        o.append(f'<path d="M126,{y} L170,{y}" stroke="{dark}" stroke-width="3.2"/>'
                 f'<path d="M126,{y} L170,{y}" stroke="{main}" stroke-width="2.3"/>'
                 f'<text x="174" y="{y + 2.5}" class="tsec" style="font-size:8px" '
                 f'fill="{NODE_INK.get(cable, "#2b2b2b")}">{cable}</text>')
    o += ['<text x="194" y="36" class="tlbl2" style="font-size:6px">extremo A</text>',
          '<text x="194" y="66" class="tlbl2" style="font-size:6px">derivación central</text>',
          '<text x="194" y="96" class="tlbl2" style="font-size:6px">extremo B</text>',
          '<text x="150" y="122" class="tlbl2" style="font-size:6px" text-anchor="middle">'
          'secundario: 3 cables (al protoboard)</text>']
    return svg("0 0 262 128", o, "fig")


def pagina_intro():
    return f"""
<section class="page">
  <div class="kicker">Electrónica · práctica de rectificadores</div>
  <h1 style="font-size:26px">Rectificadores con transformador · armado en protoboard</h1>
  <p class="lead">Media onda, onda completa con derivación central y puente, con el transformador de 120 V a 12 V con
  derivación central. Los tres circuitos se arman en las <b>mismas columnas</b> del protoboard: de uno al
  siguiente solo se agregan o mueven unas piezas. Cada circuito tiene una página de armado y otra de mediciones.
  (Aquí no hay fuentes de CD: todo sale del transformador.)</p>
  <div class="grid3b">
    <div class="card peligro">
      <h2>⚠ Seguridad: aquí hay 120 V</h2>
      <ul class="tips" style="margin-top:0">
        <li>La <b>clavija, el fusible y el primario</b> van <b>fuera del protoboard</b>. Al protoboard solo llegan
          los 3 cables del secundario.</li>
        <li>Arma, cambia o corrige conexiones <b>siempre con la clavija desconectada</b>; conéctala al final.</li>
        <li>Las uniones del primario con el cordón deben quedar aisladas (clema, termofit o cinta), con el fusible
          en serie (la F de los diagramas). No toques el primario con la clavija conectada.</li>
        <li>El voltaje de línea se mide <b>solo con el multímetro</b> en V~ (200 V o 750 V), nunca con el
          osciloscopio.</li>
        <li>Los caimanes del osciloscopio están unidos entre sí y a tierra: conéctalos <b>solo al GND</b> que indica
          cada circuito.</li>
        <li>Si algo humea, huele a quemado o se funde el fusible, desconecta la clavija y revisa.</li>
      </ul>
    </div>
    <div class="card">
      <h2>El transformador</h2>
      {svg_trafo_figura()}
      <ol class="check" style="margin-top:6px">
        <li>Con la clavija <b>desconectada</b>, mide resistencia (Ω): el primario marca más (decenas de Ω); el
          secundario, pocos Ω.</li>
        <li>En el secundario, el cable de en medio (CT) marca la <b>mitad</b> de resistencia hacia cada extremo que
          la que hay entre los extremos A y B. Márcalos con cinta: A, CT y B.</li>
        <li>Ya conectado, comprueba en V~: A–B ≈ 12 V y A–CT ≈ B–CT ≈ 6 V. Si A–B da ≈ 24 V, tu transformador es
          de 12-0-12: consulta a tu profesor, los valores cambian.</li>
        <li>Si las puntas del secundario no entran en el protoboard, empálmalas a un alambre sólido o usa
          caimanes.</li>
      </ol>
    </div>
    <div class="card">
      <h2>Material</h2>
      <p style="margin:0 0 4px"><b>De la práctica:</b> 1 protoboard · 1 transformador 120 V a 12 V con derivación
        central, 1 A · 4 diodos 1N4001 · 2 resistencias de 120 Ω ½ W · jumpers · multímetro · osciloscopio ·
        1 clavija.</p>
      <p style="margin:0 0 4px"><b>Recomendado agregar:</b> portafusible con fusible de 0.5 A · clema o termofit /
        cinta de aislar · 3 alambres cortos para puntos de prueba · resistor de 120 Ω a 2 W.</p>
      <div class="callout" style="margin-top:6px"><b class="t">¿Por qué 2 W?</b>
        La carga de 120 Ω disipa ≈ 0.55 W en media onda y ≈ 1 W en el puente: más que ½ W, así que se calienta
        mucho. En onda completa con derivación central (≈ 0.25 W) la de ½ W sí aguanta. Si solo tienes las de
        ½ W, usa las dos en serie (240 Ω): cada una disipa la mitad y la corriente baja a la mitad.</div>
      <p style="margin:8px 0 0;color:#57606a">Para leer el protoboard: letra = fila, número = columna. Los 5
        orificios A–E de una columna están unidos, igual que F–J; los rieles van unidos a lo largo.</p>
    </div>
  </div>
  <div class="card" style="margin-top:12px">
    <h2>Resumen de valores esperados (12 V rms en el secundario, 0.7 V por diodo, RL = 120 Ω)</h2>
    <table class="res">
      <tr><th></th><th>Media onda</th><th>Onda completa con CT</th><th>Puente</th></tr>
      <tr><td>Parte del secundario que se usa</td><td>A–B (12 V)</td><td>A–CT y B–CT (6 V cada una)</td><td>A–B (12 V)</td></tr>
      <tr><td>Vp del secundario</td><td>17 V</td><td>8.5 V cada mitad</td><td>17 V</td></tr>
      <tr><td>Vp de salida</td><td>16.3 V</td><td>7.8 V</td><td>15.6 V</td></tr>
      <tr><td>Vprom (V⎓) en RL · corriente</td><td>5.2 V · 43 mA</td><td>5.0 V · 41 mA</td><td>9.9 V · 83 mA</td></tr>
      <tr><td>Frecuencia de la salida</td><td>60 Hz</td><td>120 Hz</td><td>120 Hz</td></tr>
      <tr><td>PIV de cada diodo</td><td>17 V</td><td>16.3 V</td><td>16.3 V</td></tr>
      <tr><td>Potencia en RL</td><td>0.55 W</td><td>0.25 W</td><td>1.0 W</td></tr>
    </table>
  </div>
  {pie(1)}
</section>"""


def documento():
    paginas = [pagina_intro()]
    for i, ci in enumerate(CIRCUITOS):
        paginas += [pagina_armado(ci, 2 + 2 * i), pagina_mediciones(ci, 3 + 2 * i)]
    cuerpo = "".join(paginas).replace("V⎓", "V" + DC)   # el símbolo ⎓ no viene en las fuentes
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Rectificadores con transformador · armado en protoboard</title>'
            f'<style>{base.CSS}{CSS_EXTRA}</style></head><body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "rectificadores.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "rectificadores.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
