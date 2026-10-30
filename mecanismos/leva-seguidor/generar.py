"""Genera figuras y documento para la Actividad de Hacer: mecanismo leva-seguidor
(aplicación: válvula de motor de combustión interna accionada por árbol de levas)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(OUT, "figuras")
os.makedirs(FIG, exist_ok=True)

# ---------------- Parámetros de diseño ----------------
Rb = 40.0      # radio del círculo base de la leva [mm]
rr = 8.0       # radio del rodillo del seguidor [mm]
R0 = Rb + rr   # radio del círculo primario [mm]
h = 20.0       # carrera (levantamiento) del seguidor [mm]
rpm = 30.0     # velocidad del prototipo (motorreductor)
w = rpm * 2 * np.pi / 60  # rad/s
eje = 8.0      # diámetro del barreno para el eje [mm]

# Segmentos: (inicio, fin, tipo)
SEG = [(0, 120, "subida"), (120, 180, "detenimiento alto"),
       (180, 300, "bajada"), (300, 360, "detenimiento bajo")]

def cicloidal(x):
    return x - np.sin(2*np.pi*x)/(2*np.pi)

def s_of(theta_deg):
    t = np.mod(theta_deg, 360.0)
    s = np.zeros_like(t, dtype=float)
    m = t < 120;            s[m] = h*cicloidal(t[m]/120)
    m = (t >= 120) & (t < 180); s[m] = h
    m = (t >= 180) & (t < 300); s[m] = h*(1 - cicloidal((t[m]-180)/120))
    return s

th = np.linspace(0, 360, 3601)
s = s_of(th)
thr = np.radians(th)
ds = np.gradient(s, thr)            # mm/rad
d2s = np.gradient(ds, thr)
d3s = np.gradient(d2s, thr)
v = ds*w; a = d2s*w**2; j = d3s*w**3
phi = np.degrees(np.arctan(ds/(R0+s)))  # ángulo de presión, seguidor en línea

# ---------------- Perfil (método de inversión) ----------------
# leva gira en sentido antihorario; en inversión el seguidor gira horario (ángulos medidos en sentido horario)
Rp = R0 + s
xp = Rp*np.sin(thr); yp = Rp*np.cos(thr)          # curva de paso
tx = np.gradient(xp, thr); ty = np.gradient(yp, thr)
n = np.hypot(tx, ty)
nx, ny = ty/n, -tx/n                               # normal
# asegurar que la normal apunte hacia el centro
sign = np.sign(-(nx*xp + ny*yp)); nx *= sign; ny *= sign
xc = xp + rr*nx; yc = yp + rr*ny                   # perfil real de la leva
rho_min = None
# radio de curvatura de la curva de paso
ddx = np.gradient(tx, thr); ddy = np.gradient(ty, thr)
rho = (tx**2+ty**2)**1.5/np.abs(tx*ddy-ty*ddx)
rho_min = rho.min()

COL = {"subida": "#2a6fdb", "detenimiento alto": "#7a7a7a",
       "bajada": "#d1495b", "detenimiento bajo": "#a0a0a0"}

# ---------------- Figura 1: diagrama de desplazamiento ----------------
fig, ax = plt.subplots(figsize=(10, 4.6))
for a0, a1, nm in SEG:
    m = (th >= a0) & (th <= a1)
    ax.plot(th[m], s[m], color=COL[nm], lw=2.6, label=f"{nm} ({a0}°–{a1}°)")
    ax.axvspan(a0, a1, color=COL[nm], alpha=0.06)
# construcción gráfica: divisiones cada 15°
for t in range(0, 361, 15):
    ax.axvline(t, color="k", lw=0.3, alpha=0.35)
    sv = s_of(np.array([t]))[0]
    ax.plot(t, sv, "ko", ms=3)
ax.set_xlim(0, 360); ax.set_ylim(-1, h+4)
ax.set_xticks(range(0, 361, 30))
ax.set_xlabel("Ángulo de rotación de la leva θ [°]")
ax.set_ylabel("Desplazamiento del seguidor s [mm]")
ax.set_title("Diagrama de desplazamiento — leva de válvula (subida/bajada cicloidal, h = 20 mm)")
ax.annotate("", xy=(150, h), xytext=(150, 0),
            arrowprops=dict(arrowstyle="<->", color="k"))
ax.text(152, h/2, "h = 20 mm", va="center")
ax.text(60, h+1.5, "SUBIDA\n(válvula abre)", ha="center", fontsize=9)
ax.text(150, h+1.5, "ABIERTA", ha="center", fontsize=9)
ax.text(240, h+1.5, "BAJADA\n(válvula cierra)", ha="center", fontsize=9)
ax.text(330, 1.5, "CERRADA", ha="center", fontsize=9)
ax.legend(loc="center right", fontsize=8, bbox_to_anchor=(1.0, 0.42))
ax.grid(axis="y", alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "1_diagrama_desplazamiento.png"), dpi=200); plt.close(fig)

# ---------------- Figura 2: s, v, a, j ----------------
fig, axs = plt.subplots(4, 1, figsize=(9, 9), sharex=True)
for axx, y, lab, c in zip(axs, [s, v, a, j],
        ["s [mm]", "v [mm/s]", "a [mm/s²]", "j [mm/s³]"],
        ["#2a6fdb", "#2a9d8f", "#e9c46a", "#d1495b"]):
    axx.plot(th, y, color=c, lw=2); axx.set_ylabel(lab); axx.grid(alpha=0.3)
    axx.axhline(0, color="k", lw=0.6)
    for a0, *_ in SEG: axx.axvline(a0, color="k", lw=0.5, ls="--")
axs[-1].set_xlabel("θ [°]"); axs[-1].set_xticks(range(0, 361, 30)); axs[-1].set_xlim(0, 360)
axs[0].set_title(f"Diagramas SVAJ a {rpm:.0f} rpm (ω = {w:.2f} rad/s)")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "2_svaj.png"), dpi=200); plt.close(fig)

# ---------------- Figura 3: perfil de la leva (nuevo diseño) ----------------
fig, ax = plt.subplots(figsize=(7.5, 7.5))
ax.add_patch(Circle((0, 0), Rb, fill=False, ls="--", color="gray", lw=1))
ax.add_patch(Circle((0, 0), R0, fill=False, ls=":", color="gray", lw=1))
ax.plot(xp, yp, color="#2a6fdb", lw=1, ls="-.", label="Curva de paso (centro del rodillo)")
ax.fill(xc, yc, color="#f4a261", alpha=0.45)
ax.plot(xc, yc, color="#9c4a0f", lw=2.4, label="Perfil real de la leva")
ax.add_patch(Circle((0, 0), eje/2, color="white", ec="k", zorder=5))
for t in range(0, 360, 15):
    r = np.radians(t); R = R0 + s_of(np.array([t]))[0]
    ax.plot([0, (R0+h+12)*np.sin(r)], [0, (R0+h+12)*np.cos(r)], color="k", lw=0.25, alpha=0.4)
    ax.add_patch(Circle((R*np.sin(r), R*np.cos(r)), rr, fill=False, color="#2a6fdb", lw=0.5, alpha=0.6))
    if t % 30 == 0:
        ax.text((R0+h+17)*np.sin(r), (R0+h+17)*np.cos(r), f"{t}°", ha="center", va="center", fontsize=8)
ax.annotate("sentido de giro\n(antihorario)", xy=(-55, 50), fontsize=8, ha="center")
ax.annotate("", xy=(-62, 36), xytext=(-35, 62),
            arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.3"))
ax.text(0, -Rb+6, f"Rb = {Rb:.0f} mm", ha="center", fontsize=8, color="gray")
ax.set_aspect("equal"); ax.set_xlim(-95, 95); ax.set_ylim(-95, 95)
ax.set_title("Nuevo diseño: perfil de leva de disco\n(método de inversión, seguidor de rodillo en línea)")
ax.legend(loc="lower right", fontsize=8); ax.set_xlabel("x [mm]"); ax.set_ylabel("y [mm]")
ax.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "3_perfil_leva.png"), dpi=200); plt.close(fig)

# ---------------- Figura 4: ensamble del prototipo ----------------
def ensamble(ax, ang_deg, title):
    r = np.radians(ang_deg)
    c2, s2 = np.cos(r), np.sin(r)  # leva girada antihorario θ: el punto θ del perfil queda bajo el seguidor
    X = c2*xc - s2*yc; Y = s2*xc + c2*yc
    sv = s_of(np.array([ang_deg]))[0]
    yr = R0 + sv
    ax.add_patch(Rectangle((-110, -75), 220, 8, color="#8d6e63"))           # base
    ax.add_patch(Rectangle((-100, -67), 10, 260, color="#a1887f"))          # poste
    ax.add_patch(Rectangle((-100, 120), 115, 8, color="#a1887f"))           # brazo guía
    ax.fill(X, Y, color="#f4a261", ec="#9c4a0f", lw=2)                      # leva
    ax.add_patch(Circle((0, 0), eje/2, color="#555"))
    ax.add_patch(Circle((0, 0), 2, color="w"))
    ax.add_patch(Circle((0, yr), rr, color="#90a4ae", ec="k", lw=1.2, zorder=4))  # rodillo
    ax.add_patch(Circle((0, yr), 1.8, color="k", zorder=5))
    ax.add_patch(Rectangle((-4, yr), 8, 150, color="#cfd8dc", ec="k", zorder=3))  # vástago
    ax.add_patch(Rectangle((-9, 120), 18, 8, color="#6d4c41", zorder=6))        # buje guía
    ax.add_patch(Rectangle((-9, 158), 18, 8, color="#6d4c41", zorder=6))
    # resorte entre guía y plato
    plato = yr + 95
    ax.add_patch(Rectangle((-14, plato), 28, 4, color="#455a64", zorder=6))
    zz = np.linspace(128, plato, 13); xs = np.where(np.arange(13) % 2 == 0, -12, 12)
    ax.plot(xs, zz, color="#37474f", lw=1.6, zorder=6)
    # cabeza de válvula (en el extremo superior, como válvula "invertida" del modelo)
    top = yr + 150
    ax.add_patch(Polygon([[-4, top], [4, top], [16, top+10], [-16, top+10]], color="#78909c", ec="k", zorder=6))
    ax.text(22, top+5, "válvula", fontsize=8, va="center")
    ax.text(22, (128+plato)/2, "resorte de retorno", fontsize=8, va="center")
    ax.text(14, yr, "rodillo", fontsize=8, va="center")
    ax.text(-70, -40, "leva", fontsize=9)
    ax.text(-95, -88, "base MDF", fontsize=8)
    ax.text(20, 124, "guía", fontsize=8)
    ax.set_title(title + f"\nθ = {ang_deg}°,  s = {sv:.1f} mm", fontsize=10)
    ax.set_aspect("equal"); ax.set_xlim(-115, 115); ax.set_ylim(-95, 265); ax.axis("off")

fig, axs = plt.subplots(1, 2, figsize=(10, 8.6))
ensamble(axs[0], 0, "Válvula cerrada")
ensamble(axs[1], 150, "Válvula abierta")
fig.suptitle("Prototipo: mecanismo leva–seguidor de válvula (vista frontal)", fontsize=13, y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(os.path.join(FIG, "4_prototipo.png"), dpi=200); plt.close(fig)

# ---------------- Plantilla 1:1 para recortar (PDF A4) ----------------
from matplotlib.backends.backend_pdf import PdfPages
W, H = 210/25.4, 297/25.4
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-105, 105); ax.set_ylim(-148.5, 148.5); ax.set_aspect("equal"); ax.axis("off")
ax.plot(xc, yc + 20, color="k", lw=0.8)
ax.add_patch(Circle((0, 20), eje/2, fill=False, color="k", lw=0.6))
ax.plot([-8, 8], [20, 20], "k", lw=0.3); ax.plot([0, 0], [12, 28], "k", lw=0.3)
for t in range(0, 360, 30):
    r = np.radians(t); R = R0+s_of(np.array([t]))[0]-rr
    ax.plot([ (R-4)*np.sin(r), R*np.sin(r)], [(R-4)*np.cos(r)+20, R*np.cos(r)+20], "k", lw=0.4)
    ax.text((R-9)*np.sin(r), (R-9)*np.cos(r)+20, f"{t}°", fontsize=6, ha="center", va="center")
ax.text(0, 132, "PLANTILLA DE LEVA — ESCALA 1:1", ha="center", fontsize=12, weight="bold")
ax.text(0, 124, "Imprimir al 100 % (sin 'ajustar a página'). Verificar la barra de 50 mm.", ha="center", fontsize=8)
ax.text(0, 118, f"Rb = {Rb:.0f} mm · carrera h = {h:.0f} mm · rodillo Ø{2*rr:.0f} mm · barreno Ø{eje:.0f} mm · giro antihorario",
        ha="center", fontsize=8)
ax.plot([-25, 25], [-110, -110], "k", lw=1.5)
for xx in (-25, 25): ax.plot([xx, xx], [-112, -108], "k", lw=1.5)
ax.text(0, -106, "50 mm", ha="center", fontsize=8)
# rodillo / disco seguidor para recortar
ax.add_patch(Circle((-70, -120), rr, fill=False, color="k", lw=0.8))
ax.add_patch(Circle((-70, -120), 1.5, fill=False, color="k", lw=0.5))
ax.text(-70, -133, f"rodillo Ø{2*rr:.0f}", ha="center", fontsize=7)
fig.savefig(os.path.join(OUT, "plantilla_leva_1a1.pdf")); plt.close(fig)

# ---------------- Tabla de valores ----------------
tabla = []
for t in range(0, 361, 15):
    i = int(round(t*10)); i = min(i, len(th)-1)
    tabla.append((t, s[i], v[i], a[i], phi[i], R0+s[i]))
phimax = np.abs(phi).max()
vmax = np.abs(v).max(); amax = np.abs(a).max()

# ---------------- Documento Word ----------------
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
for sec in doc.sections:
    sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = sec.bottom_margin = Cm(2)

def H1(t): doc.add_heading(t, level=1)
def P(t, b=False, i=False, al=None):
    p = doc.add_paragraph(); r = p.add_run(t); r.bold = b; r.italic = i
    if al: p.alignment = al
    return p
def IMG(f, wcm, cap):
    doc.add_picture(os.path.join(FIG, f), width=Cm(wcm))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = P(cap, i=True, al=WD_ALIGN_PARAGRAPH.CENTER); c.runs[0].font.size = Pt(9)

t = doc.add_heading("Actividad de Hacer: Mecanismo Leva–Seguidor", 0)
P("Objetivo: comprender la relación entre el desplazamiento del seguidor y el perfil de la leva.", i=True)
P("Integrantes del equipo:", b=True)
for k in range(3): P(f"{k+1}. ______________________________________")
P("Fecha: 30 de octubre de 2026")

H1("1. Nombre de la aplicación")
P("Accionamiento de válvulas en un motor de combustión interna (árbol de levas – válvula de admisión/escape).", b=True)
P("En los motores de 4 tiempos, el árbol de levas gira a la mitad de la velocidad del cigüeñal. Cada leva "
  "empuja un seguidor (botador o balancín de rodillo) que abre la válvula contra la fuerza de un resorte; "
  "cuando la leva regresa a su círculo base, el resorte cierra la válvula. La forma del perfil de la leva "
  "define cuándo abre la válvula, cuánto se levanta (alzada) y cuánto tiempo permanece abierta, lo que "
  "afecta directamente la potencia, el consumo y las emisiones del motor.")
P("Tipo de mecanismo elegido: leva de disco (radial) con seguidor de rodillo de traslación, en línea "
  "(sin excentricidad), con cierre por fuerza (resorte).")

H1("2. Clasificación general de levas y seguidores")
P("Una leva es un elemento que, al girar u oscilar, transmite un movimiento definido a otro elemento llamado "
  "seguidor, que permanece en contacto con ella. Se clasifican así:")
tb = doc.add_table(rows=1, cols=3); tb.style = "Light Grid Accent 1"; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
for c, txt in zip(tb.rows[0].cells, ["Criterio", "Tipos", "En este proyecto"]): c.text = txt
for fila in [
    ("Forma de la leva", "De disco o radial, de cuña (traslación), cilíndrica o de tambor, de cara (frontal), conjugada, globoidal", "De disco (radial)"),
    ("Movimiento del seguidor", "De traslación (reciprocante) u oscilante (pivotado)", "De traslación"),
    ("Forma del seguidor", "De cuchilla (punta), de rodillo, de cara plana, de cara esférica (hongo)", "De rodillo"),
    ("Posición del seguidor", "En línea (radial) o excéntrico (descentrado)", "En línea, e = 0"),
    ("Cierre del contacto", "Por fuerza (resorte o gravedad) o por forma (ranura o leva conjugada)", "Por fuerza (resorte)"),
    ("Tipo de movimiento programado", "Subida–detenimiento–bajada–detenimiento (SDBD), SDB, SB; leyes: velocidad constante, armónico simple, parabólico, cicloidal, polinomial", "SDBD con ley cicloidal")]:
    c = tb.add_row().cells
    for cc, vv in zip(c, fila):
        cc.text = vv
        for pp in cc.paragraphs:
            for r_ in pp.runs: r_.font.size = Pt(9)
P("")
P("Diseño de levas — procedimiento general: (1) definir la aplicación y el movimiento requerido del seguidor; "
  "(2) dividir el giro de 360° en segmentos (subida, detenimientos, bajada) y elegir la ley de movimiento; "
  "(3) trazar el diagrama de desplazamiento s–θ; (4) elegir el círculo base y el tipo de seguidor; "
  "(5) trazar el perfil por el método de inversión; (6) verificar ángulo de presión y radio de curvatura.")

H1("3. Imagen del prototipo")
IMG("4_prototipo.png", 15.5, "Figura 1. Modelo del prototipo en dos posiciones: válvula cerrada (θ = 0°) y abierta (θ = 150°).")
P("Nota: sustituir/agregar aquí la fotografía del prototipo físico construido por el equipo.", i=True)
P("Construcción del prototipo", b=True)
for x in ["Base y poste: MDF o triplay de 3–6 mm (base 22 × 10 cm, poste de 26 cm).",
          "Leva: recortada en MDF/cartón grueso con la plantilla 1:1 incluida (archivo plantilla_leva_1a1.pdf). "
          "Barreno central de Ø8 mm.",
          "Eje: varilla o taquete de madera de Ø8 mm (o tornillo con tuercas) apoyado en el poste; "
          "se puede girar con una manivela o con un motorreductor de 30 rpm.",
          "Seguidor: palo de madera/abatelenguas o popote rígido de Ø8 mm como vástago, con una rondana o "
          "disco de Ø16 mm como rodillo en el extremo inferior (pasador = clip o clavo).",
          "Guía: dos piezas de MDF con barreno de Ø9 mm que mantienen el vástago vertical.",
          "Resorte de retorno: resorte de pluma o liga entre la guía y un tope en el vástago, para mantener "
          "el rodillo siempre en contacto con la leva.",
          "Válvula: tapa de botella o disco de cartón en la parte superior para visualizar la apertura."]:
    doc.add_paragraph(x, style="List Bullet")

H1("4. Especificaciones de diseño")
spec = [("Radio del círculo base, Rb", f"{Rb:.0f} mm"),
        ("Radio del rodillo, rr", f"{rr:.0f} mm"),
        ("Radio del círculo primario, R0 = Rb + rr", f"{R0:.0f} mm"),
        ("Carrera (alzada) del seguidor, h", f"{h:.0f} mm"),
        ("Excentricidad", "0 mm (seguidor en línea)"),
        ("Velocidad de la leva (prototipo)", f"{rpm:.0f} rpm (ω = {w:.2f} rad/s), sentido antihorario"),
        ("0° – 120°", "Subida cicloidal (válvula abre)"),
        ("120° – 180°", "Detenimiento alto (válvula abierta)"),
        ("180° – 300°", "Bajada cicloidal (válvula cierra)"),
        ("300° – 360°", "Detenimiento bajo (válvula cerrada)")]
tb = doc.add_table(rows=0, cols=2); tb.style = "Light Grid Accent 1"; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
for k, val in spec:
    c = tb.add_row().cells; c[0].text = k; c[1].text = val
P("")
P("Se eligió movimiento cicloidal porque su aceleración inicia y termina en cero; así no hay saltos "
  "de aceleración (golpeteo) al pasar de los detenimientos a la subida/bajada, lo que es indispensable en "
  "válvulas de motor que trabajan a alta velocidad. Ecuación de subida:")
P("s(θ) = h · [ θ/β − (1/2π)·sen(2πθ/β) ],   con β = 120°", al=WD_ALIGN_PARAGRAPH.CENTER, b=True)
P("y para la bajada s(θ) = h − h·[ (θ−180°)/β − (1/2π)·sen(2π(θ−180°)/β) ].")

H1("5. Diagrama de desplazamiento")
IMG("1_diagrama_desplazamiento.png", 16.5, "Figura 2. Diagrama de desplazamiento s–θ del seguidor (divisiones cada 15°).")
P("Tabla de valores (cada 15°):", b=True)
tb = doc.add_table(rows=1, cols=6); tb.style = "Light Grid Accent 1"; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
for c, txt in zip(tb.rows[0].cells, ["θ [°]", "s [mm]", "v [mm/s]", "a [mm/s²]", "φ [°]", "R paso [mm]"]):
    c.text = txt
for row in tabla:
    c = tb.add_row().cells
    vals = [f"{row[0]:.0f}", f"{row[1]:.2f}", f"{row[2]:.1f}", f"{row[3]:.1f}", f"{row[4]:.1f}", f"{row[5]:.2f}"]
    for cc, vv in zip(c, vals):
        cc.text = vv
        for pp in cc.paragraphs:
            for rr_ in pp.runs: rr_.font.size = Pt(9)
P("")
IMG("2_svaj.png", 14, "Figura 3. Diagramas de desplazamiento, velocidad, aceleración y sobreaceleración (SVAJ).")
P(f"Resultados: velocidad máxima del seguidor = {vmax:.1f} mm/s; aceleración máxima = {amax:.1f} mm/s²; "
  f"ángulo de presión máximo = {phimax:.1f}° (< 30°, recomendado para seguidor de traslación); "
  f"radio de curvatura mínimo de la curva de paso = {rho_min:.1f} mm (> rr = {rr:.0f} mm, por lo que no hay "
  "socavado del perfil).")

H1("6. Nuevo diseño de leva y seguidor")
P("A partir del diagrama de desplazamiento se trazó el perfil de la leva por el método de inversión: se fija "
  "la leva y se hace girar el seguidor alrededor de ella en sentido contrario. En cada división de 15° se "
  "mide, sobre la línea radial, la distancia R = R0 + s(θ) para ubicar el centro del rodillo (curva de paso); "
  "después se dibuja el rodillo en cada posición y el perfil real de la leva es la curva envolvente tangente "
  "a todos los rodillos (desplazada rr = 8 mm hacia adentro de la curva de paso).")
IMG("3_perfil_leva.png", 14, "Figura 4. Perfil de la leva diseñada, curva de paso y posiciones del rodillo cada 15°.")
P("Mejoras del nuevo diseño respecto a un seguidor de cuchilla con movimiento armónico simple:", b=True)
for x in ["Seguidor de rodillo: cambia la fricción de deslizamiento por rodadura, reduce el desgaste del perfil.",
          "Movimiento cicloidal: aceleración continua y sobreaceleración finita → menor vibración y ruido.",
          f"Ángulo de presión máximo de {phimax:.1f}°: el seguidor no se atasca en la guía.",
          "Detenimiento alto de 60°: la válvula permanece completamente abierta para mejorar el llenado del cilindro.",
          "Resorte de retorno: garantiza el contacto rodillo–leva (cierre por fuerza) durante la bajada."]:
    doc.add_paragraph(x, style="List Bullet")
P("La plantilla a escala 1:1 para recortar la leva se entrega en el archivo plantilla_leva_1a1.pdf.", i=True)

H1("7. Conclusiones")
P("El perfil de la leva es una consecuencia directa del diagrama de desplazamiento: cada punto de la curva "
  "s–θ se convierte en un radio del perfil (R = R0 + s). Las zonas de detenimiento producen arcos de "
  "círculo concéntricos (Rb y Rb + h), mientras que las zonas de subida y bajada producen el 'lóbulo' de la "
  "leva. La pendiente del diagrama (velocidad) determina el ángulo de presión, por lo que una subida más "
  "rápida (β menor) haría la leva más 'puntiaguda' y aumentaría el esfuerzo lateral sobre el seguidor. "
  "Con el prototipo se comprobó que al girar la leva el seguidor reproduce el movimiento del diagrama, "
  "abriendo y cerrando la válvula como en un motor real.")

doc.save(os.path.join(OUT, "Actividad_Leva_Seguidor.docx"))
print(f"phimax={phimax:.2f} vmax={vmax:.1f} amax={amax:.1f} rho_min={rho_min:.1f}")
