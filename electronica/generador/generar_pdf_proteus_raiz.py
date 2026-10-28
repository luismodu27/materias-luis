#!/usr/bin/env python3
"""Genera «proteus_raiz_decodificador.pdf».

Práctica 4 con decodificador: la parte entera de la raíz cuadrada de un
dígito BCD (N = D C B A, de 0 a 9) con un 74LS42 (BCD a decimal, salidas
activas en 0), las dos NAND de 4 entradas de un 74LS20 y un inversor de un
74LS04:

    R0 = (Ȳ1·Ȳ2·Ȳ3·Ȳ9)′      vale 1 con N = 1, 2, 3 o 9
    R1 = ((Ȳ0·Ȳ1·Ȳ2·Ȳ3)′)′   vale 1 con N de 4 a 9

Tiene el esquema como se ve en Proteus (ISIS) con la simulación corriendo,
la lista de partes, la tabla de verdad y los pasos para dibujarlo y
simularlo.

Uso:
    python3 generar_pdf_proteus_raiz.py          # escribe el PDF en ../
    python3 generar_pdf_proteus_raiz.py --html   # solo escribe el HTML (revisión)
"""

import argparse
import subprocess
import tempfile
from math import isqrt
from pathlib import Path

import generar_pdf_protoboard as base
from generar_pdf_compuertas import CSS_EXTRA, led, nand
from generar_pdf_nand import CSS_NAND, encabezado, ov
from generar_pdf_bandas import CSS_BANDAS

AQUI = Path(__file__).resolve().parent
PDF_SALIDA = AQUI.parent / "proteus_raiz_decodificador.pdf"
TOTAL_PAGINAS = 2
N_EJEMPLO = 9                               # el esquema muestra la simulación con N = 9 (1001)


# ─────────────────────────────────────────────────────────────────────────────
# Lógica (la tabla y los colores de la simulación salen de aquí)
# ─────────────────────────────────────────────────────────────────────────────
def bits(n):
    return (n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1


def circuito(n):
    """Valor de cada red. Ȳk: salidas del 74LS42 (solo la de N vale 0; de 10 a 15 ninguna)."""
    d, c_, b, a = bits(n)
    y = [0 if k == n else 1 for k in range(10)]
    nr1 = nand(y[0], y[1], y[2], y[3])
    v = dict(A=a, B=b, C=c_, D=d, NR1=nr1, R1=1 - nr1, R0=nand(y[1], y[2], y[3], y[9]))
    v.update({f"Y{k}": y[k] for k in range(10)})
    return v


for _n in range(10):
    _v = circuito(_n)
    assert 2 * _v["R1"] + _v["R0"] == isqrt(_n)


# ─────────────────────────────────────────────────────────────────────────────
# Esquema: extremos de los pines, cables (polilíneas) y uniones con punto
# ─────────────────────────────────────────────────────────────────────────────
Y_ENT = {"A": 120, "B": 160, "C": 200, "D": 240}            # entradas del 74LS42
PIN_ENT = {"A": 15, "B": 14, "C": 13, "D": 12}
PIN_SAL = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11]                   # salidas 0 a 9 del 74LS42


def y_sal(k):
    return 100 + 20 * k


PINES = {
    **{f"L{e}": (110, y) for e, y in Y_ENT.items()},                       # LOGICSTATE
    **{f"U1.{PIN_ENT[e]}": (170, y) for e, y in Y_ENT.items()},
    **{f"U1.{p}": (330, y_sal(k)) for k, p in enumerate(PIN_SAL)},
    "U2.9": (450, 100), "U2.10": (450, 120), "U2.12": (450, 140), "U2.13": (450, 160), "U2.8": (560, 130),
    "U2.1": (450, 220), "U2.2": (450, 240), "U2.4": (450, 260), "U2.5": (450, 280), "U2.6": (560, 250),
    "U3.1": (580, 130), "U3.2": (660, 130),
    "PR1": (690, 130), "PR0": (690, 250),                                 # LOGICPROBE (BIG)
}
CABLES = [
    *[[(110, y), (170, y)] for y in Y_ENT.values()],
    [(330, 100), (450, 100)], [(330, 120), (450, 120)], [(330, 140), (450, 140)], [(330, 160), (450, 160)],
    [(330, 280), (450, 280)],
    [(420, 120), (420, 220), (450, 220)], [(390, 140), (390, 240), (450, 240)], [(360, 160), (360, 260), (450, 260)],
    [(560, 130), (580, 130)], [(660, 130), (690, 130)], [(560, 250), (690, 250)],
]
UNIONES = [(420, 120), (390, 140), (360, 160)]
# Qué debe quedar unido (lo revisa el script de verificación)
REDES = {
    "A": {"LA", "U1.15"}, "B": {"LB", "U1.14"}, "C": {"LC", "U1.13"}, "D": {"LD", "U1.12"},
    "Y0": {"U1.1", "U2.9"}, "Y1": {"U1.2", "U2.10", "U2.1"}, "Y2": {"U1.3", "U2.12", "U2.2"},
    "Y3": {"U1.4", "U2.13", "U2.4"}, "Y9": {"U1.11", "U2.5"},
    "NR1": {"U2.8", "U3.1"}, "R1": {"U3.2", "PR1"}, "R0": {"U2.6", "PR0"},
}
SIN_CONECTAR = {"Y4": "U1.5", "Y5": "U1.6", "Y6": "U1.7", "Y7": "U1.9", "Y8": "U1.10"}

CSS_PROTEUS = """
svg.prt { width: 100%; height: auto; display: block; }
.prt .hoja { fill: #fffff8; stroke: #c9c3a6; stroke-width: 1; }
.prt .cmp { fill: #fffbe6; stroke: #8b1c1c; stroke-width: 1.7; stroke-linejoin: round; }
.prt .pin { stroke: #8b1c1c; stroke-width: 1.5; }
.prt .bur { fill: #fffbe6; stroke: #8b1c1c; stroke-width: 1.5; }
.prt .cab { fill: none; stroke: #0a7a0a; stroke-width: 1.7; stroke-linejoin: round; }
.prt .uni { fill: #0a7a0a; }
.prt .ref { font-size: 11px; font-weight: 700; fill: #1f1f1f; }
.prt .val { font-size: 10px; fill: #4a4a4a; }
.prt .pn { font-size: 8.5px; fill: #4a4a4a; }
.prt .nm { font-size: 9px; fill: #3a3a3a; }
.prt .eti { font-size: 12px; font-weight: 700; fill: #1f1f1f; }
.prt .eti2 { font-size: 9px; fill: #57606a; }
.prt .dig { font-weight: 700; text-anchor: middle; dominant-baseline: central; }
.prt .nota { font-size: 9px; font-style: italic; fill: #6b6b6b; }
.dgrid.dp1 { grid-template-columns: 1fr 330px; }
.dgrid.dp2 { grid-template-columns: 330px 1fr 300px; }
table.partes { width: 100%; border-collapse: collapse; font-size: 10.4px; }
table.partes th { font-size: 8.6px; text-transform: uppercase; letter-spacing: .05em; color: #57606a; text-align: left;
                  border-bottom: 1.5px solid #1f2328; padding: 2px 4px; }
table.partes td { border-bottom: 1px solid #eef1f4; padding: 4px 4px; vertical-align: top; line-height: 1.3; }
table.partes td.pd { font-family: 'DejaVu Sans Mono', monospace; font-weight: 700; font-size: 10px;
                     white-space: nowrap; }
.leyenda-sim { display: flex; gap: 14px; flex-wrap: wrap; font-size: 10.4px; color: #3d444d; margin-top: 6px; }
.leyenda-sim i { display: inline-block; width: 9px; height: 9px; margin-right: 4px; vertical-align: -1px; }
ol.pasos2 { margin: 0; padding-left: 18px; }
ol.pasos2 li { font-size: 11px; line-height: 1.42; margin-bottom: 6px; }
table.tvd tr.nobcd td { color: #8c959f; background: #f8f9fa; }
"""

ROJO, AZUL = "#d40000", "#1440d6"           # 1 y 0 en la simulación de Proteus


def _t(x, y, t, cls, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{extra}>{t}</text>'


def _linea(*pts, cls="pin"):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return f'<path d="{d}" class="{cls}"/>'


def _cuadro(x, y, v):
    """Cuadrito rojo (1) o azul (0) que Proteus pinta junto a cada pin al simular."""
    return f'<rect x="{x - 3}" y="{y - 3}" width="6" height="6" fill="{ROJO if v else AZUL}"/>'


def logicstate(e, v, nombre, nota):
    y = Y_ENT[e]
    return (f'<rect x="70" y="{y - 11}" width="22" height="22" class="cmp"/>'
            + _t(81, y + 0.5, v, "dig", "middle", f' font-size="15" fill="{ROJO if v else AZUL}"')
            + _linea((92, y), (110, y)) + _t(62, y - 1, nombre, "eti", "end") + _t(62, y + 10, nota, "eti2", "end"))


def decodificador():
    o = ['<rect x="200" y="80" width="100" height="220" class="cmp"/>',
         _t(200, 73, "U1", "ref"), _t(200, 316, "74LS42", "val"), _t(250, 292, "BCD → DEC", "nm", "middle")]
    for e, y in Y_ENT.items():
        o += [_linea((170, y), (200, y)), _t(185, y - 3, PIN_ENT[e], "pn", "middle"), _t(207, y + 3.5, e, "nm")]
    for k, p in enumerate(PIN_SAL):
        y = y_sal(k)
        o += [f'<circle cx="303.5" cy="{y}" r="3.5" class="bur"/>', _linea((307, y), (330, y)),
              _t(318, y - 3, p, "pn", "middle"), _t(294, y + 3.5, k, "nm", "end")]
    return "".join(o)


def nand4(x, entradas, pines, salida, pin_sal, ref):
    """NAND de 4 entradas con la parte plana en x; entradas: las 4 y de los pines."""
    arriba, abajo = entradas[0] - 10, entradas[-1] + 10
    r = (abajo - arriba) / 2
    o = [f'<path d="M{x},{arriba} H{x + 20} A{r},{r} 0 0 1 {x + 20},{abajo} H{x} Z" class="cmp"/>',
         f'<circle cx="{x + 20 + r + 3.5}" cy="{salida}" r="3.5" class="bur"/>',
         _linea((x + 20 + r + 7, salida), (560, salida)), _t(548, salida - 3, pin_sal, "pn", "middle"),
         _t(x, arriba - 6, ref, "ref"), _t(x, abajo + 14, "74LS20", "val")]
    for y, p in zip(entradas, pines):
        o += [_linea((450, y), (x, y)), _t(460, y - 3, p, "pn", "middle")]
    return "".join(o)


def inversor():
    return (_linea((580, 130), (600, 130)) + '<path d="M600,115 L628,130 L600,145 Z" class="cmp"/>'
            + '<circle cx="631.5" cy="130" r="3.5" class="bur"/>' + _linea((635, 130), (660, 130))
            + _t(590, 127, 1, "pn", "middle") + _t(648, 127, 2, "pn", "middle")
            + _t(600, 108, "U3:A", "ref") + _t(600, 160, "74LS04", "val"))


def sonda(y, v, nombre, nota):
    return (_linea((690, y), (706, y)) + f'<rect x="706" y="{y - 17}" width="34" height="34" class="cmp"/>'
            + _t(723, y + 1, v, "dig", "middle", f' font-size="24" fill="{ROJO if v else AZUL}"')
            + _t(706, y - 23, nombre, "eti") + _t(706 + 9 * len(nombre) + 3, y - 23, nota, "eti2"))


def svg_proteus(n=N_EJEMPLO):
    v = circuito(n)
    red_de = {pin: red for red, pines in REDES.items() for pin in pines}
    red_de.update({pin: red for red, pin in SIN_CONECTAR.items()})
    o = ['<defs><pattern id="rejilla" width="20" height="20" patternUnits="userSpaceOnUse">'
         '<circle cx="0" cy="0" r="0.9" fill="#d9d3b8"/></pattern></defs>',
         '<rect x="0" y="0" width="780" height="340" class="hoja"/>',
         '<rect x="0" y="0" width="780" height="340" fill="url(#rejilla)"/>',
         logicstate("A", v["A"], "B0", "A · peso 1"), logicstate("B", v["B"], "B1", "B · peso 2"),
         logicstate("C", v["C"], "B2", "C · peso 4"), logicstate("D", v["D"], "B3", "D · peso 8"),
         decodificador(),
         nand4(470, [100, 120, 140, 160], [9, 10, 12, 13], 130, 8, "U2:B"),
         nand4(470, [220, 240, 260, 280], [1, 2, 4, 5], 250, 6, "U2:A"),
         inversor(), sonda(130, v["R1"], "R1", "peso 2"), sonda(250, v["R0"], "R0", "peso 1")]
    o += [_linea(*c, cls="cab") for c in CABLES]
    o += [f'<circle cx="{x}" cy="{y}" r="3.2" class="uni"/>' for x, y in UNIONES]
    o += [_cuadro(x, y, v[red_de[pin]]) for pin, (x, y) in PINES.items()]
    o += [_t(508, 84, "sale 1 si N ≤ 3", "nota"), _t(340, 316, "salidas 4 a 8: sin conectar", "nota")]
    return f'<svg viewBox="0 0 780 340" class="prt" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


# ─────────────────────────────────────────────────────────────────────────────
# HTML
# ─────────────────────────────────────────────────────────────────────────────
NY = {k: ov(f"Y{k}") for k in range(10)}


def pie(pagina):
    return (f'<footer><span>Práctica 4 con decodificador · raíz cuadrada entera de un dígito BCD · esquema en '
            f'Proteus</span><span>{pagina} / {TOTAL_PAGINAS}</span></footer>')


def pagina_esquema():
    partes = [("U1", "74LS42", "TTL 74LS series › Decoders", "BCD a decimal: pone en 0 la salida del número"),
              ("U2", "74LS20", "TTL 74LS series › Gates &amp; Inverters", "2 NAND de 4 entradas (U2:A y U2:B)"),
              ("U3", "74LS04", "TTL 74LS series › Gates &amp; Inverters", "un inversor (U3:A)"),
              ("× 4", "LOGICSTATE", "Debugging Tools › Logic Stimuli", "entradas D, C, B y A (clic: 0 ↔ 1)"),
              ("× 2", "LOGICPROBE (BIG)", "Debugging Tools › Logic Probes", "salidas R1 y R0")]
    filas = "".join(f'<tr><td><b>{r}</b></td><td class="pd">{p}</td><td>{c_}</td><td>{u}</td></tr>'
                    for r, p, c_, u in partes)
    return f"""
<section class="page">
  {encabezado("Práctica 4 con decodificador · Proteus", "Raíz cuadrada entera de un dígito BCD con un 74LS42",
              '<span class="chip">U1: 74LS42</span><span class="chip">U2: 74LS20</span>'
              '<span class="chip k">U3: 74LS04</span>')}
  <div class="dgrid dp1">
    <div class="dcol">
      <div class="card">
        <h2>Esquema en Proteus · simulación corriendo con N = 9 (1001)</h2>
        {svg_proteus()}
        <div class="leyenda-sim"><span><i style="background:{ROJO}"></i>1 en la simulación</span>
          <span><i style="background:{AZUL}"></i>0 en la simulación</span>
          <span>● unión de cables (en un cruce sin punto no hay conexión)</span>
          <span>Los números chicos son los pines de cada chip</span></div>
      </div>
      <div class="card">
        <h2>Cómo funciona</h2>
        <p class="t">El 74LS42 convierte el dígito BCD en 10 líneas, una por número, <b>activas en 0</b>: solo se pone
          en 0 la salida de N (con N = 9, la salida 9). Así cada bit de la raíz es una NAND de las líneas de los números
          que lo encienden:</p>
        <div class="eq eq2"><div>R0 = {ov(NY[1] + '·' + NY[2] + '·' + NY[3] + '·' + NY[9])}
          <small>(U2:A · 1 con N = 1, 2, 3 o 9)</small></div>
          <div>R1 = {ov(ov(NY[0] + '·' + NY[1] + '·' + NY[2] + '·' + NY[3]))} = {NY[0]}·{NY[1]}·{NY[2]}·{NY[3]}
          <small>(U2:B y U3:A · 1 con N de 4 a 9)</small></div></div>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>Partes (Pick Devices)</h2>
        <table class="partes"><tr><th>Ref.</th><th>Escribe</th><th>Categoría</th><th>Para qué</th></tr>{filas}</table>
        <p class="t" style="margin-top:6px">Escribe el nombre en <b>Keywords</b> y da doble clic en el resultado. Las
          categorías son como aparecen en Proteus 8.</p>
      </div>
      <div class="card">
        <h2>Conexiones</h2>
        <ul class="reglas">
          <li>B0, B1, B2 y B3 → pines 15 (A), 14 (B), 13 (C) y 12 (D) del 74LS42. A es el bit de menos peso.</li>
          <li>Salidas 0, 1, 2 y 3 (pines 1 a 4) → U2:B, pines 9, 10, 12 y 13.</li>
          <li>Salidas 1, 2, 3 y 9 (pines 2, 3, 4 y 11) → U2:A, pines 1, 2, 4 y 5.</li>
          <li>U2:B pin 8 → U3:A pin 1; pin 2 → sonda <b>R1</b>. U2:A pin 6 → sonda <b>R0</b>.</li>
          <li>VCC y GND no se dibujan: Proteus los conecta solo (pines ocultos).</li>
        </ul>
      </div>
    </div>
  </div>
  {pie(1)}
</section>"""


def pagina_tabla():
    filas = ""
    for n in range(16):
        v = circuito(n)
        d, c_, b, a = bits(n)
        linea = f"salida {n} ({NY[n]})" if n <= 9 else "ninguna"
        raiz = isqrt(n) if n <= 9 else "X"
        filas += (f'<tr{" class=nobcd" if n > 9 else ""}><td class="e">{n}</td>'
                  + "".join(f'<td class="e">{x}</td>' for x in (d, c_, b, a))
                  + f'<td style="text-align:left">{linea}</td><td class="i">{v["NR1"]}</td>'
                  + "".join(f'<td>{led(v[k])} <b>{v[k]}</b></td>' for k in ("R1", "R0"))
                  + f'<td class="f">{raiz}</td></tr>')
    return f"""
<section class="page">
  {encabezado("Para el reporte", "Tabla de verdad y cómo simularlo en Proteus",
              '<span class="chip">LOGICSTATE: 1 = 1</span><span class="chip">LOGICPROBE: muestra R1 y R0</span>'
              '<span class="chip k">10 a 15: no son BCD</span>')}
  <div class="dgrid dp2">
    <div class="dcol">
      <div class="card">
        <h2>Las 16 combinaciones</h2>
        <table class="tvd c16"><tr><th>N</th><th>D</th><th>C</th><th>B</th><th>A</th>
          <th style="text-align:left">En 0</th><th>Pin 8<br>U2</th><th>R1</th><th>R0</th><th>Raíz</th></tr>
          {filas}</table>
        <p class="t" style="margin-top:6px">De 10 a 15 el 74LS42 deja todas sus salidas en 1 y el circuito marca 2 (10).
          No importa: esas combinaciones no existen en BCD.</p>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>Cómo dibujarlo y simularlo</h2>
        <ol class="pasos2">
          <li>Abre Proteus y crea un proyecto nuevo solo con esquema (<i>Schematic</i>, plantilla <i>Default</i>), sin
            PCB ni firmware.</li>
          <li>En el modo de componentes, clic en <b>P</b> (Pick Devices). En <i>Keywords</i> escribe <b>74LS42</b> y
            da doble clic; haz lo mismo con <b>74LS20</b>, <b>74LS04</b>, <b>LOGICSTATE</b> y <b>LOGICPROBE
            (BIG)</b>.</li>
          <li>Coloca el 74LS42 a la izquierda. El 74LS20 se coloca <b>dos veces</b>, una por compuerta: Proteus las
            nombra U2:A y U2:B (si les pone otro número no pasa nada; importan las conexiones). Pon el 74LS04 y las
            dos sondas a la derecha y los cuatro LOGICSTATE a la izquierda.</li>
          <li>Cablea como en el esquema: clic en un pin y clic en el otro. Para sacar un cable de otro (las uniones
            con punto), haz clic sobre el cable. Los pines 5, 6, 7, 9 y 10 del 74LS42 (salidas 4 a 8) se quedan
            libres.</li>
          <li>No dibujes VCC ni GND de los chips: en Proteus esos pines están ocultos y se conectan solos.</li>
          <li>Corre la simulación con <b>▶</b> (abajo a la izquierda). Haz clic en cada LOGICSTATE para cambiarlo entre
            0 y 1 y compara las sondas con la tabla. D es B3 (el de más peso) y A es B0.</li>
          <li>Para el reporte, toma una captura con N = 0, 3, 4, 8 y 9 (0, 1, 2, 2 y 3).</li>
        </ol>
      </div>
    </div>
    <div class="dcol">
      <div class="card">
        <h2>Si algo no sale</h2>
        <ul class="reglas">
          <li><b>Las sondas marcan «?»:</b> la simulación no está corriendo o el cable no llega al pin (acércate con
            el zoom: el cable debe terminar justo en la punta del pin).</li>
          <li><b>R1 sale al revés:</b> falta el inversor (U3:A) o la sonda quedó en el pin 8 de U2 en vez del pin 2 de
            U3.</li>
          <li><b>R0 no enciende con 9:</b> revisa el cable de la salida 9 (pin 11) al pin 5 de U2:A.</li>
          <li><b>Todo sale corrido:</b> las entradas están al revés; A (pin 15) es el bit de menos peso.</li>
        </ul>
      </div>
      <div class="card">
        <h2>Variantes</h2>
        <ul class="reglas">
          <li><b>Con LEDs:</b> cambia cada LOGICPROBE por un <b>LED-RED</b> con una <b>RES</b> de 330 Ω a
            <b>GROUND</b>.</li>
          <li><b>Sin inversor:</b> R1 también sale de una NAND de 8 entradas (<b>74LS30</b>) con las salidas 4 a 9 y
            dos entradas a VCC.</li>
          <li><b>En el protoboard:</b> el 74LS42 lleva +5 V en el pin 16 y GND en el 8; el 74LS20, en el 14 y el 7, y
            sus pines 3 y 11 no se conectan. Las entradas van con el minidip y sus 10 kΩ (ahí ON = 0) y cada salida a
            un LED con 330 Ω.</li>
        </ul>
      </div>
    </div>
  </div>
  {pie(2)}
</section>"""


def documento():
    paginas = [pagina_esquema(), pagina_tabla()]
    assert len(paginas) == TOTAL_PAGINAS
    cuerpo = "".join(paginas)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Raíz BCD con decodificador · Proteus</title>'
            f'<style>{base.CSS}{CSS_EXTRA}{CSS_NAND}{CSS_BANDAS}{CSS_PROTEUS}</style></head>'
            f'<body>{cuerpo}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="RUTA", nargs="?", const=str(AQUI / "proteus_raiz.html"),
                    help="escribe solo el HTML (por defecto junto a este script)")
    ap.add_argument("--salida", default=str(PDF_SALIDA), help="ruta del PDF")
    args = ap.parse_args()

    html = documento()
    if args.html:
        Path(args.html).write_text(html, encoding="utf-8")
        print(f"HTML: {args.html}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "proteus_raiz.html"
        fuente.write_text(html, encoding="utf-8")
        subprocess.run([base.buscar_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={args.salida}", fuente.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"PDF: {args.salida}")


if __name__ == "__main__":
    main()
