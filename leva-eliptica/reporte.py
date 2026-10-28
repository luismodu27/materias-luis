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
S(Paragraph("Análisis cinemático del sistema leva–seguidor", ParagraphStyle(
    "sub", parent=P, alignment=TA_CENTER, fontSize=12, textColor=colors.HexColor("#555555"))))
S(Paragraph("Simulador: Virtual Labs NITK – <i>Elliptical Cam Mechanism</i> "
            "(mm2-nitk.vlabs.ac.in/exp/elliptical-cam-mechanism/simulation.html)", CAP))
S(Paragraph("Nombre: ______________________________ &nbsp;&nbsp; Matrícula: ____________ "
            "&nbsp;&nbsp; Fecha: ____________", ParagraphStyle("n", parent=CAP, fontSize=10,
                                                               spaceBefore=10)))
S(Spacer(1, 8))

S(Paragraph("1. Objetivo y procedimiento", H1))
S(p("Analizar la cinemática (posición, velocidad, aceleración y jerk) del seguidor de una leva "
    "elíptica al variar la geometría de la leva (semiejes <b>a</b> y <b>b</b>) y su velocidad "
    "angular <b>ω</b>. Procedimiento: (1) se accedió a la página del simulador; (2) se analizó la "
    "cinemática del mecanismo en los cuatro casos indicados; (3) se graficó cada caso."))
S(tabla([
    ["Caso 1", "a = b", "a = 20, b = 20", "ω fija = 0.4"],
    ["Caso 2", "a > b", "a = 24, b = 15", "ω fija = 0.4"],
    ["Caso 3", "b > a", "a = 15, b = 24", "ω fija = 0.4"],
    ["Caso 4", "a > b", "a = 24, b = 15", "ω₁ = 0.2, ω₂ = 0.4, ω₃ = 0.6"],
], ["Caso", "Condición", "Semiejes [cm]", "ω [rad/s]"], [2.2, 2.6, 4, 5.5]))
S(Spacer(1, 6))
S(p("Los valores se eligieron dentro de los rangos del simulador (a: 10–24, b: 10–60, "
    "ω: 0.1–0.6 rad/s). En los casos 2 y 3 se usan los mismos números intercambiados para "
    "aislar el efecto de la orientación de la elipse."))

S(Paragraph("2. Modelo cinemático", H1))
S(p("El simulador modela una leva de disco elíptica que gira alrededor de su centro con un "
    "seguidor radial de punta (filo de cuchillo) que se mueve verticalmente. <b>a</b> es el "
    "semieje dibujado en la dirección del ángulo θ (el «eje mayor» del simulador) y <b>b</b> el "
    "semieje perpendicular. La posición del seguidor es la distancia del centro de la leva al "
    "punto de contacto en la vertical (radio polar de la elipse):"))
S(Paragraph("s(θ) = a·b / √( a²·cos²θ + b²·sin²θ ),&nbsp;&nbsp;&nbsp; θ = ω·t", EQ))
S(Paragraph("v = ds/dt = ω·(ds/dθ),&nbsp;&nbsp; a<sub>s</sub> = ω²·(d²s/dθ²),&nbsp;&nbsp; "
            "j = ω³·(d³s/dθ³)", EQ))
S(p("Las gráficas de este reporte se calcularon con estas expresiones (derivadas exactas, "
    "script <i>analisis.py</i>). Las capturas del simulador se incluyen en la sección 4 como "
    "evidencia; el simulador dibuja aceleración y jerk por diferencias finitas y con escalas "
    "propias, por lo que sus curvas son cualitativas. En las gráficas, s = posición, v = velocidad, "
    "a = aceleración del seguidor (no confundir con el semieje a) y j = jerk."))
story += fig("perfiles.png", 15, "Figura 1. Perfiles de leva de los casos 1–3 (a en la dirección "
             "horizontal de referencia θ = 0, b en la perpendicular).")

# ---------------------------------------------------------------- gráficas por caso
S(Paragraph("3. Gráficas por caso", H1))
story += fig("caso1.png", 15.5, "Figura 2. Caso 1 (a = b = 20 cm, ω = 0.4 rad/s): la leva es un "
             "círculo concéntrico; el seguidor no se mueve (s = 20 cm constante, v = a = j = 0).")
story += fig("caso2.png", 15.5, "Figura 3. Caso 2 (a = 24 > b = 15 cm, ω = 0.4 rad/s).")
story += fig("caso3.png", 15.5, "Figura 4. Caso 3 (b = 24 > a = 15 cm, ω = 0.4 rad/s).")
story += fig("caso4_w1.png", 15.5, "Figura 5. Caso 4, ω₁ = 0.2 rad/s.")
story += fig("caso4_w2.png", 15.5, "Figura 6. Caso 4, ω₂ = 0.4 rad/s.")
story += fig("caso4_w3.png", 15.5, "Figura 7. Caso 4, ω₃ = 0.6 rad/s.")

sims = [("sim_caso1.png", "Caso 1 (a = b = 20, ω = 0.4)"),
        ("sim_caso2.png", "Caso 2 (a = 24, b = 15, ω = 0.4)"),
        ("sim_caso3.png", "Caso 3 (a = 15, b = 24, ω = 0.4)"),
        ("sim_caso4_w1.png", "Caso 4, ω₁ = 0.2"),
        ("sim_caso4_w2.png", "Caso 4, ω₂ = 0.4"),
        ("sim_caso4_w3.png", "Caso 4, ω₃ = 0.6")]
sims = [(n, c) for n, c in sims if os.path.exists(os.path.join(FIG, n))]
if sims:
    S(PageBreak())
    S(Paragraph("4. Capturas del simulador", H1))
    S(p("Capturas del lienzo del simulador con la opción <i>Graph</i> activada, tras ≈45 s de "
        "simulación por caso. De arriba hacia abajo: jerk (gris), aceleración (rojo), velocidad "
        "(verde) y posición (azul) contra el tiempo."))
    celdas = []
    for n, c in sims:
        img = Image(os.path.join(FIG, n))
        k = 8.2 * cm / img.imageWidth
        img.drawWidth, img.drawHeight = 8.2 * cm, img.imageHeight * k
        celdas.append([img, Paragraph(c, CAP)])
    filas = [[celdas[i], celdas[i + 1] if i + 1 < len(celdas) else ""]
             for i in range(0, len(celdas), 2)]
    t = Table(filas, colWidths=[8.6 * cm, 8.6 * cm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    S(t)

# ---------------------------------------------------------------- resultados numéricos
S(Paragraph("5. Resultados numéricos", H1))
filas = [[r["caso"].replace(" (", "\n("), f2(r["smin"]), f2(r["smax"]), f2(r["carrera"]),
          f2(r["vmax"]), f2(r["amax"]), f2(r["jmax"]), f2(r["periodo"])] for r in res]
for f in filas[3:]:
    f[0] = "Caso 4, " + f[0]
S(tabla(filas, ["Caso", "s mín\n[cm]", "s máx\n[cm]", "Carrera\n[cm]", "|v| máx\n[cm/s]",
                "|a| máx\n[cm/s²]", "|j| máx\n[cm/s³]", "Periodo\nseguidor [s]"],
        [4.4, 1.6, 1.6, 1.7, 1.8, 1.9, 1.9, 2.1]))
S(Spacer(1, 6))
S(p("El periodo del movimiento del seguidor es π/ω (la mitad de una revolución), porque la "
    "elipse tiene dos «narices» (extremos del eje mayor): el seguidor sube y baja <b>dos veces</b> "
    "por cada vuelta de la leva."))

# ---------------------------------------------------------------- a) comparación
S(Paragraph("6. Entregables", H1))
S(Paragraph("a) Comparación y discusión de diferencias y similitudes entre las gráficas", H2))
story += fig("comparacion_casos123.png", 15, "Figura 8. Casos 1–3 superpuestos contra el ángulo de "
             "la leva θ (ω = 0.4 rad/s).")
S(p("<b>Similitudes.</b>"))
story += li([
    "En los casos 2, 3 y 4 todas las curvas son periódicas con periodo π/ω: dos ciclos "
    "subida–bajada por revolución, sin reposos (movimiento tipo subida–retorno–subida–retorno).",
    "Los casos 2 y 3 tienen <b>exactamente</b> la misma carrera (9 cm = |a − b|) y los mismos "
    "valores máximos de |v|, |a| y |j| (tabla, sección 5). Son la misma elipse girada 90°: sus "
    "curvas están desfasadas 90° (un cuarto de vuelta), es decir, uno arranca en el radio mínimo "
    "(15 cm) y el otro en el máximo (24 cm).",
    "En todos los casos con movimiento se cumple la relación de derivadas: v = 0 en los extremos "
    "de s; la aceleración es máxima negativa en la «nariz» (s máximo) y el jerk cruza por cero ahí.",
    "En el caso 4 la curva s(t) tiene la misma forma y la misma amplitud para las tres ω; si se "
    "grafica contra θ (Figura 10) la posición es idéntica.",
])
S(p("<b>Diferencias.</b>"))
story += li([
    "<b>Caso 1 (a = b):</b> la leva es un círculo concéntrico; s = 20 cm constante y v, a, j son "
    "cero. No hay movimiento útil del seguidor (es la referencia nula).",
    "<b>Caso 2 vs. caso 3:</b> sólo cambia la fase. En el caso 2 (a > b) el seguidor arranca abajo "
    "(s = 15 cm, θ = 0°) y alcanza la cresta en θ = 90°; en el caso 3 arranca arriba (24 cm) y la "
    "cresta está en 0° y 180°.",
    "Las curvas <b>no son senoidales</b>: la velocidad crece despacio y cae bruscamente cerca de la "
    "nariz; la aceleración tiene un pico negativo fuerte y angosto (−6.0 cm/s² a ω = 0.4) y una zona "
    "positiva ancha y pequeña (≈ +1.5 a +1.8 cm/s²). El jerk tiene picos de ±6.8 cm/s³ "
    "concentrados justo antes y después de la nariz.",
    "<b>Caso 4:</b> al aumentar ω las curvas se comprimen en el tiempo y crecen en amplitud: "
    "v ∝ ω, a ∝ ω², j ∝ ω³ (Figura 9 y tabla).",
])
story += fig("comparacion_caso4_t.png", 15, "Figura 9. Caso 4: misma leva (a = 24, b = 15) con tres "
             "velocidades angulares, contra el tiempo.")
story += fig("comparacion_caso4_theta.png", 15, "Figura 10. Caso 4 contra el ángulo θ: la posición "
             "coincide; v, a y j sólo se escalan por ω, ω² y ω³.")

# ---------------------------------------------------------------- b) geometría
nariz = 15**2 / 24
flanco = 24**2 / 15
S(Paragraph("b) Relación entre la geometría de la leva y los resultados de las gráficas", H2))
story += li([
    f"<b>Carrera (levantamiento):</b> s varía entre el semieje menor y el mayor, así que la "
    f"carrera es h = |a − b|. Con a = b la carrera es cero (caso 1); con 24 y 15 cm es 9 cm. "
    f"Mientras mayor sea la diferencia entre semiejes, mayores son v, a y j.",
    "<b>Número de ciclos:</b> la elipse es simétrica respecto a sus dos ejes, por eso tiene dos "
    "lóbulos (narices) y el seguidor hace dos ciclos por revolución.",
    "<b>Orientación:</b> qué semieje queda en la dirección del seguidor en θ = 0 sólo define la "
    "fase inicial (casos 2 vs. 3); la forma de las curvas no cambia.",
    f"<b>Curvatura del perfil:</b> el radio de curvatura en la nariz es b²/a = {nariz:.2f} cm "
    f"(punta «aguda») y en el flanco es a²/b = {flanco:.1f} cm (casi plano). La curvatura pronunciada "
    f"de la nariz produce la desaceleración fuerte y angosta y los picos de jerk; el flanco suave "
    f"produce la zona ancha de aceleración positiva pequeña. En la nariz, |a| = ω²·a(a² − b²)/b².",
    "<b>Ángulo de presión:</b> el perfil es más inclinado respecto al radio entre la nariz y el "
    "flanco; ahí la velocidad es máxima y también el ángulo de presión (mayor empuje lateral sobre "
    "el seguidor). Una elipse más alargada aumenta este ángulo.",
    "<b>Seguidor de punta:</b> s es directamente el radio polar del perfil; con seguidor de rodillo "
    "o plano la curva cambiaría ligeramente (se seguiría la curva de paso).",
])

# ---------------------------------------------------------------- c) clasificación
S(Paragraph("c) Clasificación de las levas según su geometría", H2))
S(tabla([
    ["Leva de disco o placa (radial)", "Perfil plano que gira; el seguidor se mueve perpendicular "
     "al eje. Ej.: excéntrica, elíptica, de corazón, tangencial, de arcos circulares."],
    ["Leva de cuña (traslación)", "Placa con contorno que se desplaza linealmente; el seguidor "
     "sube/baja o gira."],
    ["Leva cilíndrica (de tambor)", "Ranura en la periferia de un cilindro; el seguidor se mueve "
     "paralelo al eje."],
    ["Leva de cara / frontal", "Ranura en la cara de un disco; el seguidor de rodillo queda "
     "atrapado (movimiento positivo)."],
    ["Leva cónica, esférica, globoidal", "Superficies de revolución con perfil 3-D, para "
     "seguidores oscilantes en el espacio."],
], ["Tipo (por forma)", "Descripción"], [5, 11.5], envolver=True))
S(Spacer(1, 4))
S(p("Dentro de las levas de disco, por su <b>perfil</b>: circular concéntrica (sin movimiento, "
    "caso 1), circular excéntrica (movimiento armónico simple, un ciclo por vuelta), <b>elíptica</b> "
    "(dos ciclos por vuelta, simétrica, sin reposos), de corazón (velocidad constante), tangencial y "
    "de arcos circulares, y perfiles diseñados (cicloidal, polinomial) que incluyen reposos."))
S(p("<b>Clasificación de la leva de esta práctica:</b> leva de disco (radial), perfil elíptico, "
    "doble lóbulo, simétrica, con seguidor de translación radial (en línea con el centro) de punta, "
    "ciclo subida–retorno–subida–retorno (R-R-R-R) sin reposos. El caso 1 degenera en un disco "
    "circular concéntrico."))

# ---------------------------------------------------------------- d) trabajo
W_lev = 2 * 9.81 * 0.09
S(Paragraph("d) ¿Puede un mecanismo de leva generar trabajo? ¿Cómo se genera?", H2))
S(p("Sí, pero hay que precisar: la leva <b>no crea</b> energía, la <b>transmite y transforma</b>. "
    "El motor aplica un par T al árbol de levas; el perfil convierte ese giro en un desplazamiento "
    "lineal del seguidor. Hay trabajo cuando la fuerza de contacto leva–seguidor actúa a lo largo "
    "del desplazamiento:"))
S(Paragraph("W = ∫ F·ds &nbsp;(sobre el seguidor) &nbsp;=&nbsp; ∫ T·dθ &nbsp;(en el árbol), "
            "&nbsp;&nbsp; P = T·ω = F·v", EQ))
story += li([
    "Durante la <b>subida</b> la leva empuja al seguidor contra su carga (peso, resorte, presión de "
    "un pistón, válvula): la leva hace trabajo positivo sobre el seguidor.",
    "Durante el <b>retorno</b> el resorte o la gravedad devuelven el seguidor; la energía almacenada "
    "regresa a la leva (si la carga es conservativa) o se disipa en la carga útil.",
    "Sin carga externa (como en el simulador, sin masa ni resortes) el trabajo neto en un ciclo es "
    "cero: sólo hay movimiento. Con a = b no hay desplazamiento, por lo tanto W = 0 aunque la leva "
    "gire.",
    f"Ejemplo: si en el caso 2 el seguidor levanta una carga de 2 kg, cada subida de 9 cm requiere "
    f"W = m·g·h = 2·9.81·0.09 ≈ {W_lev:.2f} J; por vuelta hay dos subidas ≈ {2 * W_lev:.2f} J, "
    f"que el motor entrega como un par medio ≈ {2 * W_lev / (2 * 3.1416):.2f} N·m.",
])

# ---------------------------------------------------------------- e) modificaciones
S(Paragraph("e) ¿Qué modificarías para que se produzca un trabajo (útil)?", H2))
story += li([
    "<b>Tener a ≠ b</b> (y aumentar |a − b|) para que exista carrera; con a = b no hay "
    "desplazamiento y no hay trabajo.",
    "<b>Acoplar una carga al seguidor</b>: un resorte de retorno, una válvula, un pistón de bomba, "
    "una prensa o un punzón. Sin una fuerza resistente sobre el seguidor no se realiza trabajo útil.",
    "<b>Dar masa al seguidor y un resorte</b> que mantenga el contacto; la energía se almacena en la "
    "subida y se libera en la bajada.",
    "<b>Usar un seguidor de rodillo</b> y lubricación para reducir la fricción (menos trabajo perdido) "
    "y, si se requiere, rediseñar el perfil para incluir <b>reposos</b> (ej. abrir y sostener una "
    "válvula) o un perfil cicloidal con menor jerk.",
    "<b>Ajustar ω</b> según la potencia requerida (P = T·ω), cuidando que las fuerzas de inercia "
    "∝ ω² no provoquen separación (ver inciso f).",
])

# ---------------------------------------------------------------- f) ω
w_salto = (9.81 / (24 * (24**2 - 15**2) / 15**2 / 100)) ** 0.5
S(Paragraph("f) ¿Cómo afecta la velocidad angular a la dinámica del seguidor?", H2))
r4 = res[3:]
story += li([
    "La posición en función del ángulo, s(θ), <b>no depende de ω</b>: la geometría fija la carrera "
    "(9 cm en el caso 4 para las tres velocidades).",
    "Lo que cambia es el tiempo: el periodo del seguidor es π/ω "
    f"({f2(r4[0]['periodo'])}, {f2(r4[1]['periodo'])} y {f2(r4[2]['periodo'])} s).",
    f"Las derivadas escalan con potencias de ω: v ∝ ω, a ∝ ω², j ∝ ω³. Al triplicar ω de 0.2 a "
    f"0.6 rad/s: |v|máx pasa de {f2(r4[0]['vmax'])} a {f2(r4[2]['vmax'])} cm/s (×3), |a|máx de "
    f"{f2(r4[0]['amax'])} a {f2(r4[2]['amax'])} cm/s² (×9) y |j|máx de {f2(r4[0]['jmax'])} a "
    f"{f2(r4[2]['jmax'])} cm/s³ (×27).",
    "Dinámicamente la fuerza de inercia del seguidor es F = m·a ∝ ω²: a mayor ω, mayores cargas de "
    "contacto, mayor desgaste, ruido y vibración; el jerk ∝ ω³ excita vibraciones del tren.",
    f"<b>Salto (separación) del seguidor:</b> en la nariz la aceleración es negativa; si m·|a| supera "
    f"la fuerza que lo mantiene en contacto (resorte + peso), el seguidor se despega. Sólo con "
    f"gravedad, para esta leva ocurre cuando ω²·a(a² − b²)/b² > g, es decir ω > {w_salto:.1f} rad/s "
    f"(≈ {w_salto * 60 / (2 * 3.1416):.0f} rpm). Por eso a altas velocidades se requiere un resorte "
    f"más rígido o una leva de ranura (cierre de forma).",
    "Invertir el sentido de giro sólo invierte el signo de v y j; la posición y la aceleración "
    "quedan igual porque la elipse es simétrica.",
])

S(Paragraph("7. Conclusiones", H1))
story += li([
    "La geometría (a, b) define <b>qué</b> movimiento hace el seguidor: carrera |a − b|, dos "
    "ciclos por vuelta y la forma no senoidal con desaceleración fuerte en la nariz.",
    "La velocidad angular define <b>qué tan rápido</b> ocurre: no cambia la carrera pero escala v, "
    "a y j con ω, ω² y ω³, lo que gobierna las fuerzas dinámicas y el riesgo de salto.",
    "Una leva sólo realiza trabajo útil si el seguidor se desplaza contra una carga; la leva "
    "transforma el par del árbol en fuerza lineal sobre el seguidor.",
])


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
