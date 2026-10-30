"""Genera figuras y documento para la Actividad de Hacer: mecanismo leva-seguidor
(aplicación: estampadora automática de cajas en una línea de empaque)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrow
from matplotlib.backends.backend_pdf import PdfPages
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(OUT, "figuras")
os.makedirs(FIG, exist_ok=True)

# ---------------- Parámetros de diseño ----------------
Rb = 45.0      # radio del círculo base de la leva [mm]
rr = 8.0       # radio del rodillo del seguidor [mm]
R0 = Rb + rr   # radio del círculo primario [mm]
h = 25.0       # carrera del seguidor = descenso del sello [mm]
eje = 8.0      # diámetro del barreno para el eje [mm]

# Segmentos: (inicio, fin, nombre). s se mide alejándose del centro de la leva (hacia abajo).
SEG = [(0, 90, "descenso del sello"), (90, 150, "detenimiento abajo (estampado)"),
       (150, 270, "retorno del sello"), (270, 360, "detenimiento arriba (avance de caja)")]

def cicloidal(x):
    return x - np.sin(2*np.pi*x)/(2*np.pi)

def s_of(theta_deg):
    t = np.mod(theta_deg, 360.0)
    s = np.zeros_like(t, dtype=float)
    m = t < 90;                  s[m] = h*cicloidal(t[m]/90)
    m = (t >= 90) & (t < 150);   s[m] = h
    m = (t >= 150) & (t < 270);  s[m] = h*(1 - cicloidal((t[m]-150)/120))
    return s

th = np.linspace(0, 360, 3601)
s = s_of(th)
thr = np.radians(th)
ds = np.gradient(s, thr)            # mm/rad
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
# radio de curvatura de la curva de paso
ddx = np.gradient(tx, thr); ddy = np.gradient(ty, thr)
rho = (tx**2+ty**2)**1.5/np.abs(tx*ddy-ty*ddx)
rho_min = rho.min()

COL = dict(zip([sg[2] for sg in SEG], ["#2a6fdb", "#7a7a7a", "#d1495b", "#a0a0a0"]))

# ---------------- Figura 1: diagrama de desplazamiento ----------------
fig, ax = plt.subplots(figsize=(10, 4.6))
for a0, a1, nm in SEG:
    m = (th >= a0) & (th <= a1)
    ax.plot(th[m], s[m], color=COL[nm], lw=2.6, label=f"{nm} ({a0}°–{a1}°)")
    ax.axvspan(a0, a1, color=COL[nm], alpha=0.06)
# construcción gráfica: divisiones cada 15°
for t in range(0, 361, 15):
    ax.axvline(t, color="k", lw=0.3, alpha=0.35)
    ax.plot(t, s_of(np.array([t]))[0], "ko", ms=3)
ax.set_xlim(0, 360); ax.set_ylim(-1, h+5)
ax.set_xticks(range(0, 361, 30))
ax.set_xlabel("Ángulo de rotación de la leva θ [°]")
ax.set_ylabel("Desplazamiento del seguidor s [mm]")
ax.set_title(f"Diagrama de desplazamiento — leva de estampadora (cicloidal, h = {h:.0f} mm)")
ax.annotate("", xy=(120, h), xytext=(120, 0), arrowprops=dict(arrowstyle="<->", color="k"))
ax.text(122, h/2, f"h = {h:.0f} mm", va="center")
ax.text(45, h+1.8, "BAJA EL\nSELLO", ha="center", fontsize=9)
ax.text(120, h+1.8, "ESTAMPA", ha="center", fontsize=9)
ax.text(210, h+1.8, "SUBE EL\nSELLO", ha="center", fontsize=9)
ax.text(315, 2, "AVANZA\nLA CAJA", ha="center", fontsize=9)
ax.legend(loc="center right", fontsize=8, bbox_to_anchor=(1.0, 0.55))
ax.grid(axis="y", alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "1_diagrama_desplazamiento.png"), dpi=200); plt.close(fig)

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
ax.annotate("sentido de giro\n(antihorario)", xy=(-62, 58), fontsize=8, ha="center")
ax.annotate("", xy=(-68, 40), xytext=(-40, 70),
            arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.3"))
ax.text(0, -Rb+6, f"Rb = {Rb:.0f} mm", ha="center", fontsize=8, color="gray")
ax.set_aspect("equal"); ax.set_xlim(-105, 105); ax.set_ylim(-105, 105)
ax.set_title("Nuevo diseño: perfil de leva de disco\n(método de inversión, seguidor de rodillo en línea)")
ax.legend(loc="lower right", fontsize=8); ax.set_xlabel("x [mm]"); ax.set_ylabel("y [mm]")
ax.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "3_perfil_leva.png"), dpi=200); plt.close(fig)

# ---------------- Figura 4: ensamble del prototipo ----------------
# La leva va arriba y el seguidor cuelga debajo de ella; el sello está en el extremo inferior.
def ensamble(ax, ang_deg, title):
    r = np.radians(ang_deg + 180)
    c2, s2 = np.cos(r), np.sin(r)  # leva girada antihorario θ: el punto θ del perfil queda sobre el seguidor (abajo)
    X = c2*xc - s2*yc; Y = s2*xc + c2*yc
    sv = s_of(np.array([ang_deg]))[0]
    yr = -(R0 + sv)                 # centro del rodillo
    collar = yr - 22
    yb = yr - 120                   # extremo inferior del vástago
    guia = -125
    ax.add_patch(Rectangle((-125, -262), 250, 8, color="#8d6e63"))          # base
    ax.add_patch(Rectangle((-115, -254), 10, 254, color="#a1887f"))         # poste
    ax.add_patch(Rectangle((-115, -5), 115, 10, color="#a1887f"))           # brazo del eje
    ax.add_patch(Rectangle((-115, guia), 106, 8, color="#a1887f"))          # brazo guía
    ax.fill(X, Y, color="#f4a261", ec="#9c4a0f", lw=2, zorder=2)            # leva
    ax.add_patch(Circle((0, 0), eje/2, color="#555", zorder=3))
    ax.add_patch(Circle((0, 0), 2, color="w", zorder=4))
    ax.add_patch(Rectangle((-4, yb), 8, yr - yb, color="#cfd8dc", ec="k", zorder=3))  # vástago
    ax.add_patch(Circle((0, yr), rr, color="#90a4ae", ec="k", lw=1.2, zorder=4))     # rodillo
    ax.add_patch(Circle((0, yr), 1.8, color="k", zorder=5))
    ax.add_patch(Rectangle((-9, guia), 18, 8, color="#6d4c41", zorder=6))          # buje guía
    ax.add_patch(Rectangle((-13, collar), 26, 4, color="#455a64", zorder=6))       # tope
    zz = np.linspace(guia + 8, collar, 11); xs = np.where(np.arange(11) % 2 == 0, -11, 11)
    ax.plot(xs, zz, color="#37474f", lw=1.6, zorder=6)                              # resorte
    ax.add_patch(Rectangle((-16, yb - 10), 32, 10, color="#c62828", ec="k", zorder=6))  # sello
    # caja sobre la banda
    ax.add_patch(Rectangle((-30, -248), 60, 34, color="#d7b98e", ec="#7b5e3b", lw=1.2, zorder=1))
    ax.add_patch(Rectangle((-125, -254), 250, 6, color="#424242"))                  # banda
    if sv > h - 0.5:
        ax.add_patch(Rectangle((-14, -214), 28, 1.5, color="#c62828", zorder=7))   # marca de tinta
    else:
        ax.add_patch(FancyArrow(40, -230, 35, 0, width=2, head_width=8, color="#2e7d32"))
        ax.text(58, -222, "avance", fontsize=7, ha="center", color="#2e7d32")
    ax.text(18, yr, "rodillo", fontsize=8, va="center")
    ax.text(16, (guia + 8 + collar)/2, "resorte", fontsize=8, va="center")
    ax.text(14, guia + 4, "guía", fontsize=8, va="center")
    ax.text(20, yb - 5, "sello", fontsize=8, va="center")
    ax.text(-28, -232, "caja", fontsize=8)
    ax.text(48, 45, "leva", fontsize=9)
    ax.text(-120, -275, "base MDF / banda", fontsize=8)
    ax.set_title(title + f"\nθ = {ang_deg}°,  s = {sv:.1f} mm", fontsize=10)
    ax.set_aspect("equal"); ax.set_xlim(-130, 130); ax.set_ylim(-285, 95); ax.axis("off")

fig, axs = plt.subplots(1, 2, figsize=(10, 8.6))
ensamble(axs[0], 0, "Sello arriba (avanza la caja)")
ensamble(axs[1], 120, "Sello abajo (estampando)")
fig.suptitle("Prototipo: estampadora de cajas con leva y seguidor (vista frontal)", fontsize=13, y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(os.path.join(FIG, "4_prototipo.png"), dpi=200); plt.close(fig)

# ---------------- Plantilla 1:1 para recortar (PDF A4) ----------------
W, H = 210/25.4, 297/25.4
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-105, 105); ax.set_ylim(-148.5, 148.5); ax.set_aspect("equal"); ax.axis("off")
ax.plot(xc, yc + 20, color="k", lw=0.8)
ax.add_patch(Circle((0, 20), eje/2, fill=False, color="k", lw=0.6))
ax.plot([-8, 8], [20, 20], "k", lw=0.3); ax.plot([0, 0], [12, 28], "k", lw=0.3)
for t in range(0, 360, 30):
    r = np.radians(t); R = R0+s_of(np.array([t]))[0]-rr
    ax.plot([(R-4)*np.sin(r), R*np.sin(r)], [(R-4)*np.cos(r)+20, R*np.cos(r)+20], "k", lw=0.4)
    ax.text((R-9)*np.sin(r), (R-9)*np.cos(r)+20, f"{t}°", fontsize=6, ha="center", va="center")
ax.text(0, 132, "PLANTILLA DE LEVA — ESCALA 1:1", ha="center", fontsize=12, weight="bold")
ax.text(0, 124, "Imprimir al 100 % (sin 'ajustar a página'). Verificar la barra de 50 mm.", ha="center", fontsize=8)
ax.text(0, 118, f"Rb = {Rb:.0f} mm · carrera h = {h:.0f} mm · rodillo Ø{2*rr:.0f} mm · barreno Ø{eje:.0f} mm · giro antihorario",
        ha="center", fontsize=8)
ax.plot([-25, 25], [-110, -110], "k", lw=1.5)
for xx in (-25, 25): ax.plot([xx, xx], [-112, -108], "k", lw=1.5)
ax.text(0, -106, "50 mm", ha="center", fontsize=8)
ax.add_patch(Circle((-70, -120), rr, fill=False, color="k", lw=0.8))
ax.add_patch(Circle((-70, -120), 1.5, fill=False, color="k", lw=0.5))
ax.text(-70, -133, f"rodillo Ø{2*rr:.0f}", ha="center", fontsize=7)
fig.savefig(os.path.join(OUT, "plantilla_leva_1a1.pdf")); plt.close(fig)

phimax = np.abs(phi).max()

# ---------------- Documento Word (solo lo que pide el entregable) ----------------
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

doc.add_heading("Actividad de Hacer: Mecanismo Leva–Seguidor", 0)
P("Integrantes del equipo:", b=True)
for k in range(3): P(f"{k+1}. ______________________________________")

H1("1. Nombre de la aplicación")
P("Estampadora automática de cajas en una línea de empaque.", b=True)

H1("2. Imagen del prototipo")
IMG("4_prototipo.png", 15.5, "Figura 1. Prototipo: sello arriba mientras avanza la caja (θ = 0°) y sello abajo estampando (θ = 120°).")
P("Nota: agregar aquí la fotografía del prototipo físico construido por el equipo.", i=True)

H1("3. Diagrama de desplazamiento")
IMG("1_diagrama_desplazamiento.png", 16.5,
    f"Figura 2. Diagrama de desplazamiento: descenso cicloidal 0°–90°, detenimiento 90°–150°, "
    f"retorno cicloidal 150°–270°, detenimiento 270°–360°; carrera h = {h:.0f} mm.")

H1("4. Nuevo diseño de leva y seguidor")
IMG("3_perfil_leva.png", 14,
    f"Figura 3. Leva de disco con seguidor de rodillo de traslación en línea. Rb = {Rb:.0f} mm, "
    f"rodillo Ø{2*rr:.0f} mm, h = {h:.0f} mm, ángulo de presión máximo {phimax:.1f}°.")

doc.save(os.path.join(OUT, "Actividad_Leva_Seguidor.docx"))
print(f"phimax={phimax:.2f} rho_min={rho_min:.1f}")
