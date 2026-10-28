"""Genera el entregable PDF de la práctica de leva elíptica (ejecutar después de analisis.py)."""
import json
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

AQUI = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(AQUI, "figuras")

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")

ss = getSampleStyleSheet()
P = ParagraphStyle("P", parent=ss["BodyText"], fontName="DV", fontSize=10, leading=14,
                   alignment=TA_JUSTIFY, spaceAfter=5)
LI = ParagraphStyle("LI", parent=P, leftIndent=14, bulletIndent=4)
H1 = ParagraphStyle("H1", parent=P, fontName="DVB", fontSize=14, leading=18, spaceBefore=10,
                    spaceAfter=6, textColor=colors.HexColor("#1f3a93"), alignment=0)
H2 = ParagraphStyle("H2", parent=H1, fontSize=11.5, leading=15, spaceBefore=8)
CAP = ParagraphStyle("CAP", parent=P, fontSize=8.5, leading=11, alignment=TA_CENTER,
                     textColor=colors.HexColor("#444444"))
EQ = ParagraphStyle("EQ", parent=P, alignment=TA_CENTER, fontSize=10.5, spaceBefore=3, spaceAfter=7)
TIT = ParagraphStyle("TIT", parent=H1, fontSize=20, leading=26, alignment=TA_CENTER)

res = json.load(open(os.path.join(FIG, "resumen.json")))


def p(t):
    return Paragraph(t, P)


def li(items):
    return [Paragraph(t, LI, bulletText="•") for t in items]


def fig(nombre, ancho=16.5, cap=None):
    ruta = os.path.join(FIG, nombre)
    if not os.path.exists(ruta):
        return []
    img = Image(ruta)
    k = ancho * cm / img.imageWidth
    img.drawWidth, img.drawHeight = ancho * cm, img.imageHeight * k
    return [KeepTogether([img] + ([Paragraph(cap, CAP)] if cap else []) + [Spacer(1, 6)])]


def tabla(filas, encabezado, anchos, envolver=False):
    if envolver:
        CEL = ParagraphStyle("CEL", parent=P, fontSize=8.5, leading=11, spaceAfter=0, alignment=0)
        filas = [[Paragraph(c, CEL) for c in f] for f in filas]
    t = Table([encabezado] + filas, colWidths=[w * cm for w in anchos], hAlign="CENTER")
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "DV", 8.5),
        ("FONT", (0, 0), (-1, 0), "DVB", 8.5),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a93")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef2fb")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
        ("ALIGN", (1, 0), (-1, -1), "LEFT" if envolver else "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return t


def f2(x):
    return f"{x:.2f}"


story = []
S = story.append

# ---------------------------------------------------------------- portada / intro
S(Paragraph("Práctica: Mecanismo de Leva Elíptica", TIT))
S(Paragraph("Moreno Durán Luis Carlos<br/>Grupo: T5E", ParagraphStyle(
    "n", parent=P, alignment=TA_CENTER, fontSize=12, leading=17)))
S(Spacer(1, 8))

# ---------------------------------------------------------------- gráficas por caso
S(Paragraph("Gráficas por caso", H1))
S(p("Gráficas del simulador. "
    "De abajo hacia arriba: posición (azul), velocidad (verde), aceleración (rojo) y jerk (gris) "
    "contra el tiempo, con las escalas propias del simulador."))
story += fig("sim_caso1.png", 14.5, "Figura 1. Caso 1: a = b = 20, ω = 0.4 rad/s.")
story += fig("sim_caso2.png", 14.5, "Figura 2. Caso 2: a = 24 > b = 15, ω = 0.4 rad/s.")
story += fig("sim_caso3.png", 14.5, "Figura 3. Caso 3: b = 24 > a = 15, ω = 0.4 rad/s.")
story += fig("sim_caso4_w1.png", 14.5, "Figura 4. Caso 4: a = 24 > b = 15, ω₁ = 0.2 rad/s.")
story += fig("sim_caso4_w2.png", 14.5, "Figura 5. Caso 4: a = 24 > b = 15, ω₂ = 0.4 rad/s.")
story += fig("sim_caso4_w3.png", 14.5, "Figura 6. Caso 4: a = 24 > b = 15, ω₃ = 0.6 rad/s.")

# ---------------------------------------------------------------- a)–f)
r4 = res[3:]
w_salto = (9.81 / (24 * (24**2 - 15**2) / 15**2 / 100)) ** 0.5
S(Paragraph("a) Comparación y discusión de diferencias y similitudes entre las gráficas", H2))
story += li([
    "<b>Similitudes:</b> en los casos 2, 3 y 4 las curvas son periódicas y se repiten dos veces "
    "por vuelta (la elipse tiene dos «narices»), sin reposos. Los casos 2 y 3 tienen la misma "
    "amplitud y forma: es la misma elipse girada 90°, sólo cambia el punto de arranque.",
    "<b>Diferencias:</b> en el caso 1 (a = b) todas las gráficas son cero: la leva es un círculo y "
    "el seguidor no se mueve. En el caso 4, al aumentar ω los ciclos se juntan y crecen la "
    "velocidad, la aceleración y el jerk, aunque la amplitud de la posición es la misma.",
])

S(Paragraph("b) Relación entre la geometría de la leva y los resultados de las gráficas", H2))
story += li([
    "La carrera del seguidor es |a − b| (9 cm en los casos 2–4; 0 en el caso 1). A mayor "
    "diferencia entre semiejes, mayores velocidad, aceleración y jerk.",
    "Por ser simétrica, la elipse produce dos subidas y dos bajadas por vuelta.",
    "La zona más curva (nariz) genera los picos de aceleración y jerk; los flancos, casi planos, "
    "dan tramos suaves.",
])

S(Paragraph("c) Clasificación de las levas según su geometría", H2))
story += li([
    "<b>De disco o placa:</b> perfil plano que gira; el seguidor se mueve perpendicular al eje "
    "(circular, excéntrica, elíptica, de corazón, tangencial).",
    "<b>De cuña:</b> placa que se desplaza en línea recta.",
    "<b>Cilíndrica o de tambor:</b> ranura en un cilindro; el seguidor se mueve paralelo al eje.",
    "<b>De cara, cónica, esférica o globoidal:</b> perfiles en superficies frontales o 3-D.",
])
S(p("La leva de la práctica es de disco, elíptica, de doble lóbulo y con seguidor radial de punta."))

S(Paragraph("d) ¿Puede un mecanismo de leva generar un trabajo? ¿Cómo se genera?", H2))
S(p("Sí, aunque no crea energía: transmite la del motor. El par del árbol hace girar la leva y su "
    "perfil empuja al seguidor; hay trabajo cuando esa fuerza actúa a lo largo del "
    "desplazamiento, W = ∫F·ds (potencia P = T·ω). Si no hay carga sobre el seguidor o no hay "
    "desplazamiento (a = b), el trabajo útil es cero."))

S(Paragraph("e) ¿Qué modificarías para que se produzca un trabajo?", H2))
story += li([
    "Usar a ≠ b (y aumentar |a − b|) para que exista carrera.",
    "Conectar el seguidor a una carga: resorte, válvula, pistón o prensa.",
    "Agregar un resorte de retorno y un seguidor de rodillo para reducir pérdidas por fricción.",
])

S(Paragraph("f) ¿Cómo afecta la velocidad angular a la dinámica de un seguidor?", H2))
S(p(f"La posición no depende de ω, pero el movimiento ocurre más rápido: v ∝ ω, a ∝ ω² y j ∝ ω³. "
    f"Al triplicar ω (0.2 → 0.6 rad/s) la velocidad máxima pasa de {r4[0]['vmax']:.2f} a "
    f"{r4[2]['vmax']:.2f} cm/s, la aceleración de {r4[0]['amax']:.2f} a {r4[2]['amax']:.2f} cm/s² "
    f"y el jerk de {r4[0]['jmax']:.2f} a {r4[2]['jmax']:.2f} cm/s³. Esto aumenta las fuerzas de "
    f"inercia (F = m·a), el desgaste y la vibración; si la ω es muy alta (≈ {w_salto:.1f} rad/s "
    f"para esta leva sin resorte) el seguidor puede despegarse de la leva."))


def pie(canvas, doc):
    canvas.saveState()
    canvas.setFont("DV", 8)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawRightString(letter[0] - 2 * cm, 1.2 * cm, f"Leva elíptica — pág. {doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(os.path.join(AQUI, "Reporte_Leva_Eliptica.pdf"), pagesize=letter,
                        leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                        bottomMargin=1.8 * cm, title="Práctica: Mecanismo de Leva Elíptica")
doc.build(story, onFirstPage=pie, onLaterPages=pie)
print("PDF generado")
