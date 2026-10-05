#!/usr/bin/env python3
"""Genera «protoboard_rectificadores.pdf».

Armado en protoboard de la práctica de rectificadores con transformador
(120 V → 12 V con derivación central): media onda, onda completa con
derivación central y puente. Incluye dónde medir, los valores esperados
y cómo simular los tres circuitos en Multisim.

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
TOTAL_PAGINAS = 11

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
    return (f'<footer><span>Rectificadores con transformador · protoboard y Multisim</span>'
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
  <h1 style="font-size:26px">Rectificadores con transformador · protoboard y Multisim</h1>
  <p class="lead">Media onda, onda completa con derivación central y puente, con el transformador de 120 V a 12 V con
  derivación central. Los tres circuitos se arman en las <b>mismas columnas</b> del protoboard: de uno al
  siguiente solo se agregan o mueven unas piezas. Cada circuito tiene una página de armado y otra de mediciones;
  al final (páginas 8 a 11) está cómo simularlos en Multisim. (Aquí no hay fuentes de CD: todo sale del
  transformador.)</p>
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


# ─────────────────────────────────────────────────────────────────────────────
# Multisim: cómo simular la práctica
# ─────────────────────────────────────────────────────────────────────────────
MS_ROJO = "#e3262b"
_ms_id = [0]


def ms_cable(*pts, cls="mcab"):
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    return f'<path d="{d}" class="{cls}"/>'


def ms_nodo(x, y):
    return f'<circle cx="{x}" cy="{y}" r="2.3" fill="{MS_ROJO}"/>'


def ms_txt(x, y, t, cls="mlbl", anchor="start"):
    return f'<text x="{n(x)}" y="{n(y)}" class="{cls}" text-anchor="{anchor}">{t}</text>'


def ms_tierra(x, y):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 7}" class="mcmp"/>'
            f'<line x1="{x - 8}" y1="{y + 7}" x2="{x + 8}" y2="{y + 7}" class="mcmp"/>'
            f'<line x1="{x - 5}" y1="{y + 10}" x2="{x + 5}" y2="{y + 10}" class="mcmp"/>'
            f'<line x1="{x - 2}" y1="{y + 13}" x2="{x + 2}" y2="{y + 13}" class="mcmp"/>')


def ms_ac(x, y):
    """Fuente AC_POWER (V1) con centro en (x, y); terminales en (x, y - 13) y (x, y + 13)."""
    d = f"M{x - 7},{y} C{x - 4},{y - 7} {x - 1},{y - 7} {x},{y} S{x + 4},{y + 7} {x + 7},{y}"
    return (f'<circle cx="{x}" cy="{y}" r="13" class="mcmpf"/><path d="{d}" class="mcmp"/>'
            + ms_txt(x - 18, y - 6, "+", "msig") + ms_txt(x - 18, y + 12, "−", "msig")
            + ms_txt(x + 18, y - 14, "V1", "mref") + ms_txt(x + 18, y - 3, "120 Vrms", "mval")
            + ms_txt(x + 18, y + 8, "60 Hz", "mval") + ms_txt(x + 18, y + 19, "0°", "mval"))


def ms_bobina(x, y1, y2, lado, vueltas):
    h = (y2 - y1) / vueltas
    d = f"M{x},{y1}" + "".join(
        f" A{n(h / 2)},{n(h / 2)} 0 0 {1 if lado > 0 else 0} {x},{n(y1 + (i + 1) * h)}" for i in range(vueltas))
    return f'<path d="{d}" class="mcmp"/>'


def ms_trafo(x, y, ct=""):
    """Transformador 1P2S con la esquina superior izquierda en (x, y).

    Los dos pines de en medio del secundario se unen con un cable: ese punto es el CT.
    Devuelve el SVG y las coordenadas de sus pines.
    """
    pines = {"P1": (x, y), "P2": (x, y + 80), "A": (x + 52, y), "B": (x + 52, y + 80), "CT": (x + 58, y + 40)}
    o = [f'<path d="M{x},{y} H{x + 12} V{y + 8}" class="mcmp"/>', ms_bobina(x + 12, y + 8, y + 72, 1, 5),
         f'<path d="M{x + 12},{y + 72} V{y + 80} H{x}" class="mcmp"/>',
         f'<line x1="{x + 26}" y1="{y + 4}" x2="{x + 26}" y2="{y + 76}" class="mcmp"/>',
         f'<line x1="{x + 30}" y1="{y + 4}" x2="{x + 30}" y2="{y + 76}" class="mcmp"/>',
         f'<path d="M{x + 52},{y} H{x + 40} V{y + 5}" class="mcmp"/>', ms_bobina(x + 40, y + 5, y + 31, -1, 3),
         f'<path d="M{x + 40},{y + 31} V{y + 34} H{x + 52}" class="mcmp"/>',
         f'<path d="M{x + 52},{y + 46} H{x + 40} V{y + 49}" class="mcmp"/>', ms_bobina(x + 40, y + 49, y + 75, -1, 3),
         f'<path d="M{x + 40},{y + 75} V{y + 80} H{x + 52}" class="mcmp"/>',
         f'<circle cx="{x + 21}" cy="{y + 9}" r="1.4" class="mfill"/>',
         f'<circle cx="{x + 34}" cy="{y + 8}" r="1.4" class="mfill"/>',
         ms_cable((x + 52, y + 34), (x + 58, y + 34), (x + 58, y + 46), (x + 52, y + 46)), ms_nodo(x + 58, y + 40),
         ms_txt(x + 28, y - 7, "T1", "mref", "middle"), ms_txt(x + 28, y + 93, "1P2S", "mval", "middle"),
         ms_txt(x + 28, y + 103, "120 : 6 : 6", "mval", "middle")]
    if ct == "libre":
        o += [ms_txt(x + 62, y + 37, "CT", "mlbl"), ms_txt(x + 62, y + 47, "(libre)", "mnote")]
    return "".join(o), pines


def ms_diodo(x1, x2, y, ref, valor="", abajo=False):
    xm = (x1 + x2) / 2
    dy_ref, dy_val = (18, 28) if abajo else (-10, 16)
    o = [f'<line x1="{x1}" y1="{y}" x2="{xm - 6}" y2="{y}" class="mcmp"/>',
         f'<line x1="{xm + 6}" y1="{y}" x2="{x2}" y2="{y}" class="mcmp"/>',
         f'<path d="M{xm - 6},{y - 6} L{xm + 6},{y} L{xm - 6},{y + 6} Z" class="mfill"/>',
         f'<line x1="{xm + 6}" y1="{y - 6}" x2="{xm + 6}" y2="{y + 6}" class="mcmp"/>',
         ms_txt(xm, y + dy_ref, ref, "mref", "middle")]
    if valor:
        o.append(ms_txt(xm, y + (dy_val if not abajo else -10), valor, "mval", "middle"))
    return "".join(o)


def ms_res_v(x, y1, y2, ref="R1", valor="120Ω"):
    ya, yb = y1 + 12, y2 - 12
    paso = (yb - ya) / 6
    zig = [(x + (5 if i % 2 == 0 else -5), ya + paso * (i + 0.5)) for i in range(6)]
    d = "M" + " L".join(f"{n(px)},{n(py)}" for px, py in [(x, y1), (x, ya), *zig, (x, yb), (x, y2)])
    ym = (y1 + y2) / 2
    return (f'<path d="{d}" class="mcmp"/>' + ms_txt(x + 10, ym - 3, ref, "mref")
            + ms_txt(x + 10, ym + 8, valor, "mval"))


def ms_xmm(x, y, nota):
    """Multímetro XMM1: caja de 30 x 22; pines + (x + 8, y + 28) y − (x + 22, y + 28)."""
    return (f'<rect x="{x}" y="{y}" width="30" height="22" rx="2" class="mins"/>'
            f'<rect x="{x + 5}" y="{y + 3}" width="20" height="8" rx="1" fill="#fff" stroke="#3b4148" stroke-width=".6"/>'
            f'<text x="{x + 15}" y="{y + 9.3}" class="mtiny">V</text>'
            f'<text x="{x + 8}" y="{y + 19}" class="mtiny">+</text><text x="{x + 22}" y="{y + 19}" class="mtiny">−</text>'
            f'<line x1="{x + 8}" y1="{y + 22}" x2="{x + 8}" y2="{y + 25.6}" class="mcmp"/>'
            f'<line x1="{x + 22}" y1="{y + 22}" x2="{x + 22}" y2="{y + 25.6}" class="mcmp"/>'
            f'<circle cx="{x + 8}" cy="{y + 28}" r="2.4" class="mpin"/><circle cx="{x + 22}" cy="{y + 28}" r="2.4" class="mpin"/>'
            + ms_txt(x + 15, y - 4, "XMM1", "mref", "middle") + ms_txt(x + 34, y + 8, nota[0], "mnote")
            + ms_txt(x + 34, y + 16, nota[1], "mnote"))


def ms_xsc(x, y, nota):
    """Osciloscopio XSC1 (2 canales): caja de 64 x 34; pines en y + 40:
    A+ (x + 8), A− (x + 16), B+ (x + 30), B− (x + 38), Ext+ (x + 50), Ext− (x + 58)."""
    o = [f'<rect x="{x}" y="{y}" width="64" height="34" rx="2" class="mins"/>',
         f'<rect x="{x + 6}" y="{y + 3}" width="52" height="15" rx="1.5" fill="#173326"/>',
         f'<path d="M{x + 9},{y + 10.5} C{x + 14},{y + 3} {x + 18},{y + 3} {x + 22},{y + 10.5} '
         f'S{x + 31},{y + 18} {x + 35},{y + 10.5} S{x + 44},{y + 3} {x + 48},{y + 10.5} S{x + 53},{y + 16} {x + 55},{y + 12}" '
         f'fill="none" stroke="#5ef08f" stroke-width="1"/>',
         ms_txt(x + 32, y - 4, "XSC1", "mref", "middle")]
    for etq, xa in (("A", x + 8), ("B", x + 30), ("Ext", x + 50)):
        o.append(f'<text x="{xa + 4}" y="{y + 25}" class="mtiny">{etq}</text>'
                 f'<text x="{xa}" y="{y + 31.5}" class="mtiny">+</text><text x="{xa + 8}" y="{y + 31.5}" class="mtiny">−</text>')
        for xp in (xa, xa + 8):
            o.append(f'<line x1="{xp}" y1="{y + 34}" x2="{xp}" y2="{y + 37.6}" class="mcmp"/>'
                     f'<circle cx="{xp}" cy="{y + 40}" r="2.4" class="mpin"/>')
    o += [ms_txt(x + 68, y + 8, nota[0], "mnote"), ms_txt(x + 68, y + 16, nota[1], "mnote")]
    return "".join(o)


def ms_lienzo(partes):
    _ms_id[0] += 1
    pid = f"rejilla{_ms_id[0]}"
    fondo = (f'<defs><pattern id="{pid}" width="10" height="10" patternUnits="userSpaceOnUse">'
             f'<circle cx="5" cy="5" r="0.55" fill="#c5c9ce"/></pattern></defs>'
             f'<rect x="0" y="0" width="450" height="236" fill="url(#{pid})"/>')
    return svg("0 0 450 236", [fondo] + partes, "msesq")


def ms_entrada(ct=""):
    """V1, su tierra y el transformador T1 conectados (común a los tres circuitos)."""
    t1, p = ms_trafo(110, 100, ct)
    o = [ms_ac(40, 140), t1, ms_cable((40, 127), (40, 100), p["P1"]), ms_cable((40, 153), (40, 180), p["P2"]),
         ms_nodo(40, 180), ms_cable((40, 180), (40, 190)), ms_tierra(40, 190),
         ms_txt(166, 94, "A", "mlbl"), ms_txt(166, 194, "B", "mlbl")]
    return o, p


def ms_media():
    o, p = ms_entrada("libre")
    o += [ms_cable(p["A"], (200, 100)), ms_diodo(200, 236, 100, "D1", "1N4001"),
          ms_cable((236, 100), (330, 100), (330, 112)), ms_res_v(330, 100, 180),
          ms_cable((330, 168), (330, 180), p["B"]), ms_nodo(230, 180), ms_cable((230, 180), (230, 190)),
          ms_tierra(230, 190), ms_txt(246, 94, "SALIDA", "mlbl"),
          ms_xsc(170, 14, ("A: secundario", "B: salida")),
          ms_cable((178, 54), (178, 100)), ms_nodo(178, 100),
          ms_cable((200, 54), (200, 62), (282, 62), (282, 100), cls="mcab az"), ms_nodo(282, 100),
          ms_xmm(296, 14, ("V CD en e)", "V CA en f)")),
          ms_cable((304, 42), (304, 100)), ms_nodo(304, 100), ms_cable((318, 42), (318, 48)), ms_tierra(318, 48)]
    return ms_lienzo(o)


def ms_ct():
    o, p = ms_entrada()
    o += [ms_cable(p["CT"], (190, 140), (190, 148)), ms_tierra(190, 148), ms_txt(170, 133, "CT", "mlbl"),
          ms_cable(p["A"], (206, 100)), ms_diodo(206, 242, 100, "D1", "1N4001"),
          ms_cable((242, 100), (290, 100), (290, 180), (242, 180)),
          ms_cable(p["B"], (206, 180)), ms_diodo(206, 242, 180, "D2", "1N4001", abajo=True),
          ms_nodo(290, 140), ms_cable((290, 140), (340, 140), (340, 152)), ms_res_v(340, 140, 210),
          ms_cable((340, 198), (340, 210)), ms_tierra(340, 210), ms_txt(296, 154, "SALIDA", "mlbl"),
          ms_xsc(170, 14, ("A: mitad A", "B: salida")),
          ms_cable((178, 54), (178, 100)), ms_nodo(178, 100),
          ms_cable((200, 54), (200, 62), (310, 62), (310, 140), cls="mcab az"), ms_nodo(310, 140),
          ms_xmm(318, 14, ("V CD en e)", "V CA en f)")),
          ms_cable((326, 42), (326, 140)), ms_nodo(326, 140), ms_cable((340, 42), (340, 48)), ms_tierra(340, 48)]
    return ms_lienzo(o)


def ms_puente():
    o, p = ms_entrada("libre")
    o += [ms_cable(p["A"], (180, 100), (180, 76), (270, 76), (270, 100)),
          ms_cable(p["B"], (180, 180), (180, 214), (270, 214), (270, 180)),
          ms_diodo(210, 270, 100, "D3"), ms_diodo(270, 340, 100, "D1"),
          ms_diodo(210, 270, 180, "D2", abajo=True), ms_diodo(270, 340, 180, "D4", abajo=True),
          ms_nodo(270, 100), ms_nodo(270, 180),
          ms_cable((210, 100), (210, 180)), ms_cable((340, 100), (340, 180)),
          ms_nodo(210, 180), ms_cable((210, 180), (210, 190)), ms_tierra(210, 190),
          ms_txt(214, 130, "(−)", "mlbl"), ms_txt(344, 130, "(+)", "mlbl"),
          ms_nodo(340, 140), ms_cable((340, 140), (400, 140), (400, 152)), ms_res_v(400, 140, 210),
          ms_cable((400, 198), (400, 210)), ms_tierra(400, 210), ms_txt(362, 154, "SALIDA", "mlbl"),
          ms_xsc(192, 14, ("A: secundario A–B", "B: salida")),
          ms_cable((200, 54), (200, 76)), ms_nodo(200, 76),
          # el − del canal A brinca (no toca) el cable del + del canal A
          '<path d="M208,54 L208,64 L203.6,64 A3.6,3.6 0 0 0 196.4,64 L16,64 L16,226 L240,226 L240,214" class="mcab"/>',
          ms_nodo(240, 214),
          ms_cable((222, 54), (222, 66), (360, 66), (360, 140), cls="mcab az"), ms_nodo(360, 140),
          ms_xmm(370, 14, ("V CD en d)", "V CA en e)")),
          ms_cable((378, 42), (378, 140)), ms_nodo(378, 140), ms_cable((392, 42), (392, 48)), ms_tierra(392, 48)]
    return ms_lienzo(o)


MS_TRAZA_A, MS_TRAZA_B = "#ff5c5c", "#5aa9ff"     # traza roja (cable rojo) y azul (cable azul)


def ms_pantalla(ms):
    """Pantalla de XSC1 como debe verse (5 V/Div, 5 ms/Div, Y pos. 0) con el cursor T1 en un pico."""
    va, vb = ms["picos"]
    forma = abs if ms["onda"] == "completa" else (lambda v: v)
    pantalla = osc([(lambda t: va * math.sin(W60 * t), MS_TRAZA_A, False),
                    (lambda t: max(0.0, va * forma(math.sin(W60 * t)) - (va - vb)), MS_TRAZA_B, False)], 5)
    x = 1000 / 60 * 1.25 / 50 * 200          # segundo pico positivo (t = 20.8 ms)
    cursor = (f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="160" stroke="#e6edf3" stroke-width=".9"/>'
              f'<rect x="{x - 7:.1f}" y="1" width="14" height="9" rx="1.5" fill="#e6edf3"/>'
              f'<text x="{x:.1f}" y="8" class="oscm" fill="#101418" text-anchor="middle">T1</text>')
    return pantalla.replace("</svg>", cursor + "</svg>")


AJUSTES_XSC = [("XSC1 · Timebase", "Scale 5 ms/Div · Y/T"), ("XSC1 · Canales A y B", "5 V/Div · Y pos. 0 · DC"),
               ("XSC1 · Trigger", "Auto")]

MULTISIM = [
    dict(
        num=1, titulo="Rectificador de media onda en Multisim", esquema=ms_media, xmm=("e", "f"),
        onda="media", picos=(17.0, 16.1), canal_a="secundario (A)",
        fallas=["Error al simular: falta una tierra. Va una en V1 y otra en B (el transformador separa los "
                "dos lados).",
                "La salida sale negativa: D1 está al revés (su triángulo debe apuntar a la SALIDA).", "Las dos trazas salen rojas: cambia el color del cable del canal B (clic derecho › Segment color)."],
        chips=["V1 AC_POWER 120 V", "T1 1P2S · CT libre", "D1 1N4001 · R1 120 Ω"],
        pasos=[
            "<b>V1</b>: Sources › POWER_SOURCES › AC_POWER. Doble clic › Value: Voltage (RMS) = 120 V y Frequency "
            "= 60 Hz. Su terminal − va a tierra (Sources › POWER_SOURCES › GROUND).",
            "<b>T1</b>: Basic › TRANSFORMER › 1P2S. Doble clic › Value › Turns: Primary coil 1 = 120, Secondary coil 1 "
            "= 6 y Secondary coil 2 = 6. Une con un cable los 2 pines de en medio del secundario: ese punto es el "
            "<b>CT</b>. Aquí no se conecta a nada más.",
            "Primario: el + de V1 al pin de arriba del primario y la tierra al de abajo.",
            "<b>D1</b> (Diodes › DIODE › 1N4001): ánodo en el pin de arriba del secundario (<b>A</b>). Su cátodo es la "
            "<b>SALIDA</b>.",
            "<b>R1</b> = 120 Ω (Basic › RESISTOR) de la SALIDA al pin de abajo del secundario (<b>B</b>). Pon una "
            "tierra en B.",
            "<b>XMM1</b> (multímetro): + a la SALIDA y − a tierra. Botón V y luego ⎓ para el inciso e) o ~ para el f).",
            "<b>XSC1</b> (osciloscopio): + del canal A en A y + del canal B en la SALIDA; los − quedan libres. Pon "
            "azul el cable del canal B (clic derecho › Segment color).",
            "Corre la simulación (▶ o F5). Inciso a): pasa XMM1 en ~ a A–tierra (secundario) y a las terminales de V1 "
            "(línea).",
            "Inciso d): detén la simulación, voltea D1 (clic derecho › Flip horizontally) y vuelve a correrla.",
        ],
        ajustes=AJUSTES_XSC,
        lecturas=[("a) Línea", "XMM1 V~ en V1", "120 V → Vp ≈ 170 V"),
                  ("a) Secundario A–B", "XMM1 V~ de A a tierra", "12.0 V → Vp ≈ 17.0 V"),
                  ("b) Vp del secundario", "Canal A, con T1 en un pico", "17.0 V"),
                  ("b) Vp de salida", "Canal B, con el mismo T1", "≈ 16.1 V"),
                  ("c) PIV de D1", "Canal A con + al cátodo y − al ánodo de D1 (lee el pico)", "≈ 17.0 V"),
                  ("d) D1 volteado", "Canal B y XMM1 V⎓", "≈ −16.1 V pico · ≈ −5.0 V"),
                  ("e) V⎓ en R1", "XMM1 V⎓", "≈ 5.0 V → I ≈ 42 mA"), ("f) V~ en R1", "XMM1 V~", "≈ 6.2 V")],
    ),
    dict(
        num=2, titulo="Onda completa con derivación central en Multisim", esquema=ms_ct, xmm=("e", "f"),
        onda="completa", picos=(8.5, 7.7), canal_a="mitad A del secundario",
        fallas=["Error al simular: revisa la tierra de V1 y la del CT.",
                "Solo hay un pulso por ciclo (60 Hz): D2 no está conectado o su ánodo no está en B.", "Las dos trazas salen rojas: cambia el color del cable del canal B (clic derecho › Segment color)."],
        chips=["V1 AC_POWER 120 V", "T1 1P2S · CT a tierra", "D1, D2 1N4001 · R1 120 Ω"],
        pasos=[
            "<b>V1</b> y <b>T1</b> igual que en el circuito 1 (AC_POWER 120 V, 60 Hz; 1P2S con vueltas 120 : 6 : 6 y "
            "los 2 pines de en medio unidos).",
            "Ahora el <b>CT</b> (los pines de en medio) <b>va a tierra</b>.",
            "<b>D1</b>: ánodo en A. <b>D2</b>: ánodo en B. Une los dos cátodos: ese punto es la <b>SALIDA</b>.",
            "<b>R1</b> = 120 Ω de la SALIDA a tierra.",
            "<b>XMM1</b>: + a la SALIDA y − a tierra (⎓ para el inciso e, ~ para el f). Para el inciso a) mide en ~ "
            "de A a tierra, de B a tierra y de A a B.",
            "<b>XSC1</b>: + del canal A en A y + del canal B (cable azul) en la SALIDA. Para ver las dos mitades del "
            "secundario, pasa el + del canal B a B.",
            "Corre la simulación (▶ o F5).",
            "Inciso d): voltea <b>los dos</b> diodos (clic derecho › Flip horizontally). Si volteas solo uno, también "
            "en Multisim haces un corto: verás corrientes enormes o un error de simulación.",
        ],
        ajustes=AJUSTES_XSC,
        lecturas=[("a) Línea", "XMM1 V~ en V1", "120 V → Vp ≈ 170 V"),
                  ("a) Cada mitad", "XMM1 V~ de A (o B) a tierra", "6.0 V → Vp ≈ 8.5 V"),
                  ("a) Secundario A–B", "XMM1 V~ de A a B", "12.0 V → Vp ≈ 17.0 V"),
                  ("b) Vp de cada mitad", "Canal A, con T1 en un pico", "8.5 V"),
                  ("b) Vp de salida", "Canal B, con el mismo T1", "≈ 7.7 V"),
                  ("c) PIV de D1", "Canal A con + al cátodo y − al ánodo de D1 (lee el pico)", "≈ 16.2 V"),
                  ("d) Diodos volteados", "Canal B y XMM1 V⎓", "≈ −7.7 V pico · ≈ −4.7 V"),
                  ("e) V⎓ en R1", "XMM1 V⎓", "≈ 4.7 V → I ≈ 39 mA"), ("f) V~ en R1", "XMM1 V~", "≈ 2.5 V")],
    ),
    dict(
        num=3, titulo="Puente rectificador en Multisim", esquema=ms_puente, xmm=("d", "e"),
        onda="completa", picos=(17.0, 15.3), canal_a="secundario completo (A − B)",
        fallas=["Error al simular: revisa la tierra de V1 y la del (−).",
                "El canal A no se ve senoidal: falta conectar su − en B.",
                "Corrientes enormes o una salida rara: revisa que los cuatro diodos apunten a la derecha."],
        chips=["V1 AC_POWER 120 V", "T1 1P2S · CT libre", "D1 a D4 1N4001 · R1 120 Ω"],
        pasos=[
            "<b>V1</b> y <b>T1</b> igual que en el circuito 1. El <b>CT</b> (pines de en medio unidos) "
            "<b>no se conecta</b>.",
            "Coloca 4 diodos 1N4001 horizontales, todos apuntando a la derecha: arriba D3 y D1, abajo D2 y D4 "
            "(Ctrl+R gira la pieza si hace falta).",
            "Conecta <b>A</b> al punto entre D3 y D1, y <b>B</b> al punto entre D2 y D4.",
            "Une los ánodos de D3 y D2 (lado izquierdo): es el <b>(−)</b>, ponle tierra. Une los cátodos de D1 y D4 "
            "(lado derecho): es el <b>(+)</b>, la SALIDA.",
            "<b>R1</b> = 120 Ω de la SALIDA a tierra.",
            "<b>XMM1</b> en R1 (⎓ para el inciso d, ~ para el e). Para el inciso a), mídelo en ~ de A a B: el "
            "multímetro de Multisim no está conectado a tierra.",
            "<b>XSC1</b>: + del canal A en A y − del canal A en B, así el canal A muestra el secundario completo; "
            "+ del canal B (cable azul) en la SALIDA.",
            "Corre la simulación (▶ o F5). En el laboratorio real no puedes poner el − del osciloscopio en B: allí "
            "usa MATH (página 7).",
        ],
        ajustes=[AJUSTES_XSC[0], (AJUSTES_XSC[1][0], AJUSTES_XSC[1][1] + " (el A mide A − B)"), AJUSTES_XSC[2]],
        lecturas=[("a) Línea", "XMM1 V~ en V1", "120 V → Vp ≈ 170 V"),
                  ("a) Secundario A–B", "XMM1 V~ de A a B", "12.0 V → Vp ≈ 17.0 V"),
                  ("b) Vp del secundario", "Canal A, con T1 en un pico", "17.0 V"),
                  ("b) Vp de salida", "Canal B, con el mismo T1", "≈ 15.3 V"),
                  ("c) PIV de D3", "Canal A con + en A y − en el (−): es el voltaje de D3 (lee el pico)", "≈ 16.2 V"),
                  ("d) V⎓ en R1", "XMM1 V⎓", "≈ 9.3 V → I ≈ 77 mA"), ("e) V~ en R1", "XMM1 V~", "≈ 5.1 V")],
    ),
]


def pagina_multisim_intro(pagina):
    comp = [("Fuente de 120 V (la línea)", "Sources › POWER_SOURCES › AC_POWER",
             "Voltage (RMS) = 120 V · Frequency = 60 Hz"),
            ("Tierra", "Sources › POWER_SOURCES › GROUND", "Una en la fuente y otra del lado del secundario"),
            ("Transformador con derivación central", "Basic › TRANSFORMER › 1P2S",
             "Turns: Primary coil 1 = 120 · Secondary coil 1 = 6 · Secondary coil 2 = 6. Une los 2 pines de en "
             "medio: es el CT"),
            ("Diodos", "Diodes › DIODE › 1N4001 (o 1N4001G)", "Nada"),
            ("Resistor de carga (RL)", "Basic › RESISTOR › 120 Ω", "Resistance = 120 Ω (Multisim lo llama R1)"),
            ("Fusible (opcional)", "Escribe «fuse» en Search…", "En la simulación no hace falta")]
    filas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c_}</td></tr>" for a, b, c_ in comp)
    return f"""
<section class="page">
  <div class="kicker">Simulación</div>
  <h1>Cómo hacer la práctica en Multisim</h1>
  <p class="lead">Arma los mismos tres circuitos en Multisim antes del laboratorio y compara. En la simulación no hay
  120 V reales, así que puedes medir donde quieras. Usa el <b>mismo transformador 1P2S</b> en los tres circuitos,
  como en el real: solo cambia lo que se conecta a su derivación central (CT).</p>
  <div class="msgrid">
    <div class="card">
      <h2>Componentes · Place › Component (Ctrl+W)</h2>
      <table class="t ms"><tr><th>Pieza</th><th>Group › Family › Component</th><th>Qué cambiar (doble clic › Value)</th></tr>
        {filas}</table>
      <p style="margin:8px 0 0">¿No encuentras algo? En la ventana <b>Select a Component</b> usa el botón
        <b>Search…</b> y escribe el nombre (1N4001, 1P2S, AC_POWER).</p>
      <p style="margin:6px 0 0">Para conectar, haz clic en la punta de un pin y luego en otro pin o en un cable.
        <b>Ctrl+R</b> gira la pieza seleccionada; clic derecho › <b>Flip horizontally</b> la voltea.</p>
    </div>
    <div class="card">
      <h2>Instrumentos (barra de la derecha)</h2>
      <ul class="tips" style="margin-top:0">
        <li><b>Multímetro (XMM1)</b>: doble clic para abrirlo; botón <b>V</b> y luego <b>~</b> (alterna) o el
          de la línea recta (directa; aquí la escribimos ⎓). En ~ Multisim quita la parte de CD: muestra solo el rms del rizo.</li>
        <li><b>Osciloscopio (XSC1)</b>: el <b>+</b> de cada canal va al punto que quieres ver. Si dejas el <b>−</b>
          libre, mide respecto a tierra; si lo conectas, mide la diferencia entre + y −.</li>
        <li>Para leer voltajes, arrastra los cursores <b>T1</b> y <b>T2</b> sobre los picos: abajo de la pantalla
          aparece el valor de cada canal.</li>
        <li><b>Y pos.</b> sube o baja una traza si quieres separarlas. <b>Reverse</b> pone el fondo blanco
          para tus capturas.</li>
        <li>El color de cada traza es el del cable que llega al canal: clic derecho en el cable ›
          <b>Segment color</b>. En estas páginas el cable del canal B va en azul.</li>
        <li>Puedes poner más de un multímetro (XMM2, XMM3…) para tener varias lecturas a la vez.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Simular</h2>
      <ul class="tips" style="margin-top:0">
        <li>Corre la simulación con <b>▶</b> (Run) o <b>F5</b>; deja que avance un poco para que las lecturas se
          estabilicen.</li>
        <li>Para mover piezas o cables, primero detén la simulación (<b>■</b>). Al detenerla, el osciloscopio
          conserva la última pantalla: es buen momento para tu captura (también está View › Grapher).</li>
        <li>Si al correrla sale un error, casi siempre falta una tierra: va una en V1 y otra del lado del
          secundario, porque el transformador separa los dos lados.</li>
        <li>Extra: <b>Place › Probe › Voltage</b> pone una sonda que muestra V(rms), V(dc) y V(p-p) en un punto.</li>
        <li>Multisim no muestra el calentamiento: aunque R1 disipe 1 W, no se quema. En el real sí, por eso allá se
          recomienda una de 2 W.</li>
      </ul>
    </div>
    <div class="card">
      <h2>Lo que debe marcar Multisim (aprox.)</h2>
      <table class="res">
        <tr><th></th><th>Media onda</th><th>Con CT</th><th>Puente</th></tr>
        <tr><td>Secundario (V~)</td><td>12.0 V (A–B)</td><td>6.0 V cada mitad</td><td>12.0 V (A–B)</td></tr>
        <tr><td>Vp de salida</td><td>≈ 16.1 V</td><td>≈ 7.7 V</td><td>≈ 15.3 V</td></tr>
        <tr><td>V⎓ en R1 · corriente</td><td>≈ 5.0 V · 42 mA</td><td>≈ 4.7 V · 39 mA</td><td>≈ 9.3 V · 77 mA</td></tr>
        <tr><td>V~ en R1 (sin la CD)</td><td>≈ 6.2 V</td><td>≈ 2.5 V</td><td>≈ 5.1 V</td></tr>
        <tr><td>PIV de cada diodo</td><td>≈ 17.0 V</td><td>≈ 16.2 V</td><td>≈ 16.2 V</td></tr>
      </table>
      <p style="margin:6px 0 0;color:#57606a">Salen un poco abajo del cálculo con 0.7 V de las páginas anteriores:
        el modelo del 1N4001 de Multisim cae ≈ 0.8 V en el pico. Con otro diodo los números cambian un poco.</p>
    </div>
  </div>
  {pie(pagina)}
</section>"""


def pagina_multisim(ms, pagina):
    chips = "".join(f'<span class="chip{" k" if i == 0 else ""}">{t}</span>' for i, t in enumerate(ms["chips"]))
    pasos = "".join(f"<li>{p_}</li>" for p_ in ms["pasos"])
    ajustes = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in ms["ajustes"])
    cd, ca = ms["xmm"]
    ajustes += f'<tr><td><b>XMM1</b></td><td>V · ⎓ (inciso {cd}) o ~ (inciso {ca})</td></tr>'
    lecturas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td class='esp'>{v}</td></tr>"
                       for a, b, v in ms["lecturas"])
    va, vb = ms["picos"]
    fallas = "".join(f"<li>{f_}</li>" for f_ in ms["fallas"])
    return f"""
<section class="page">
  <header class="ph">
    <div><div class="kicker">Circuito {ms["num"]} de 3 · en Multisim</div><h1>{ms["titulo"]}</h1></div>
    <div class="chips">{chips}</div>
  </header>
  <div class="ms-top">
    <div class="panel"><h2>Así debe quedar tu circuito</h2>{ms["esquema"]()}</div>
    <div class="panel"><h2>Pasos</h2><ol class="pms">{pasos}</ol></div>
  </div>
  <div class="ms-bot">
    <div class="panel"><h2>Ajustes de los instrumentos</h2><table class="t aj">{ajustes}</table>
      <p class="ms-nota">Doble clic en XSC1 o XMM1 abre su ventana. Los ajustes se pueden cambiar con la simulación
        corriendo.</p>
      <h2 style="margin-top:12px">Si algo no sale</h2><ul class="tips fallas">{fallas}</ul></div>
    <div class="panel"><h2>Así se ve en XSC1</h2>{ms_pantalla(ms)}
      <div class="ms-ley"><span class="ln" style="background:{MS_TRAZA_A}"></span>Canal A: {ms["canal_a"]}</div>
      <div class="ms-ley"><span class="ln" style="background:{MS_TRAZA_B}"></span>Canal B: salida (en R1)</div>
      <table class="lect"><tr><th></th><th>Channel_A</th><th>Channel_B</th></tr>
        <tr><td>T1</td><td>{va:.1f} V</td><td>{vb:.1f} V</td></tr></table>
      <p class="ms-nota">Arrastra el cursor T1 hasta un pico: abajo de la pantalla lees los dos canales.</p></div>
    <div class="panel"><h2>Lo que debe marcar (aprox.)</h2>
      <table class="t aj lec"><tr><th>Inciso</th><th>Dónde</th><th>Valor</th></tr>{lecturas}</table></div>
  </div>
  {pie(pagina)}
</section>"""


CSS_MULTISIM = """
.msgrid { display: grid; grid-template-columns: 1.3fr 1fr; gap: 12px; margin-top: 10px; flex: 1; min-height: 0; }
table.t.ms td { font-size: 10.4px; vertical-align: top; }
.ms-top { display: grid; grid-template-columns: 1.45fr 1fr; gap: 12px; margin-top: 8px; }
.ms-bot { display: grid; grid-template-columns: 0.9fr 0.72fr 1.45fr; gap: 12px; margin-top: 10px; flex: 1;
          min-height: 0; }
table.t.aj td:first-child { white-space: nowrap; }
ul.tips.fallas { margin-top: 0; }
ul.tips.fallas li { font-size: 10px; line-height: 1.38; }
.ms-nota { margin: 6px 0 0; font-size: 9.6px; line-height: 1.35; color: #57606a; }
.ms-ley { display: flex; align-items: center; gap: 6px; font-size: 9.8px; margin-top: 4px; }
.ms-ley .ln { width: 16px; height: 3px; border-radius: 2px; flex: none; }
table.lect { border-collapse: collapse; margin-top: 6px; font-family: 'DejaVu Sans Mono', monospace; font-size: 9.4px; }
table.lect th, table.lect td { border: 1px solid #c9d1d9; padding: 2px 6px; text-align: right; }
table.lect th { background: #eef1f4; font-weight: 700; }
table.lect td:first-child { font-weight: 700; text-align: left; }
.mcab.az { stroke: #1f6feb; }
.msesq { width: 100%; height: auto; display: block; border: 1px solid #e3e6ea; border-radius: 6px; }
ol.pms { margin: 0; padding-left: 18px; font-size: 10.4px; line-height: 1.38; }
ol.pms li { margin-bottom: 4px; }
table.t.aj td { padding: 3.6px 5px; font-size: 10.4px; }
table.t.aj td.esp { font-weight: 700; white-space: nowrap; }
.mcab { fill: none; stroke: #e3262b; stroke-width: 1.5; stroke-linejoin: round; }
.mcmp { fill: none; stroke: #1f2328; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.mcmpf { fill: #fff; stroke: #1f2328; stroke-width: 1.3; }
.mfill { fill: #1f2328; }
.mins { fill: #d9e2d3; stroke: #3b4148; stroke-width: 1; }
.mpin { fill: #fff; stroke: #1f2328; stroke-width: 1; }
.mref { font-size: 8px; font-weight: 700; fill: #1f2328; }
.mval { font-size: 7.2px; fill: #1f2328; }
.mlbl { font-size: 7px; font-weight: 700; fill: #1f2328; }
.mnote { font-size: 6.3px; font-weight: 700; fill: #1b4fa8; }
.msig { font-size: 8px; font-weight: 700; fill: #1f2328; text-anchor: middle; }
.mtiny { font-size: 5px; font-weight: 700; fill: #1f2328; text-anchor: middle; }
"""


def documento():
    paginas = [pagina_intro()]
    for i, ci in enumerate(CIRCUITOS):
        paginas += [pagina_armado(ci, 2 + 2 * i), pagina_mediciones(ci, 3 + 2 * i)]
    paginas.append(pagina_multisim_intro(8))
    paginas += [pagina_multisim(ms, 9 + i) for i, ms in enumerate(MULTISIM)]
    cuerpo = "".join(paginas).replace("V⎓", "V" + DC)   # el símbolo ⎓ no viene en las fuentes
    cuerpo = cuerpo.replace("⎓", DC)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Rectificadores con transformador · protoboard y Multisim</title>'
            f'<style>{base.CSS}{CSS_EXTRA}{CSS_MULTISIM}</style></head><body>{cuerpo}</body></html>')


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
