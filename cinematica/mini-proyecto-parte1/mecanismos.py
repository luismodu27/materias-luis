"""
Mini-Proyecto Parte 1 - Mecanismos de 4 barras (a-e).

Convencion (igual que en la diapositiva):
  A = eslabon izquierdo (pivote fijo O2 en el origen)
  B = acoplador
  C = eslabon derecho (pivote fijo O4 en (D, 0))
  D = bancada (tierra, linea punteada)

Metodo: se eligen 3 posiciones del eslabon de entrada separadas por un
delta_theta; cada cambio de posicion dura delta_t (dato de la diapositiva).
  V_t  = r * |delta_phi| / delta_t          (velocidad tangencial media)
  a_t  = (V_23 - V_12) / delta_t            (aceleracion tangencial;
                                             + acelera, - frena)
Unidades: longitudes en m (si la clase usa cm, los numeros son los mismos en cm).

Ejecutar:  python3 mecanismos.py   -> genera figuras/*.png y resultados.md
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AQUI = Path(__file__).parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)

# entrada: "A" (izq.) o "C" (der.), segun la flecha de la diapositiva.
# th1: angulo inicial de la entrada [deg]; dth: delta theta elegido [deg]
# (signo negativo = sentido horario). guia: punto aproximado de la junta libre
# en la figura original, para escoger la rama (abierta/cruzada) correcta.
MECANISMOS = {
    "a": dict(A=1.5, B=2.0, C=2.5, D=1.0, dt=0.5, entrada="C", th1=100, dth=-30, guia=(-0.6, 1.4)),
    "b": dict(A=1.0, B=3.5, C=2.0, D=2.5, dt=0.9, entrada="A", th1=90, dth=-30, guia=(3.0, 1.9)),
    "c": dict(A=3.0, B=0.5, C=2.0, D=1.5, dt=1.2, entrada="C", th1=80, dth=-15, guia=(1.3, 2.7)),
    "d": dict(A=1.0, B=2.0, C=1.0, D=2.0, dt=1.6, entrada="A", th1=90, dth=-30, guia=(2.0, 1.0)),
    "e": dict(A=2.0, B=1.0, C=2.0, D=1.5, dt=2.2, entrada="A", th1=80, dth=-10, guia=(1.4, 1.95)),
}


# ---------------------------------------------------------------- utilidades
def pol(r, th):
    return np.array([r * math.cos(th), r * math.sin(th)])


def interseccion(c0, r0, c1, r1):
    """Intersecciones de dos circulos (lista vacia si no hay)."""
    d = np.linalg.norm(c1 - c0)
    if d > r0 + r1 + 1e-12 or d < abs(r0 - r1) - 1e-12 or d == 0:
        return []
    a = (r0**2 - r1**2 + d**2) / (2 * d)
    h = math.sqrt(max(r0**2 - a**2, 0.0))
    u = (c1 - c0) / d
    m = c0 + a * u
    n = np.array([-u[1], u[0]])
    return [m + h * n, m - h * n]


def resolver(m, th_in, ref):
    """Posicion del mecanismo para un angulo de entrada. ref elige la rama."""
    O2, O4 = np.zeros(2), np.array([m["D"], 0.0])
    if m["entrada"] == "A":
        P = O2 + pol(m["A"], th_in)
        sols = interseccion(P, m["B"], O4, m["C"])
        if not sols:
            return None
        Q = min(sols, key=lambda s: np.linalg.norm(s - ref))
    else:
        Q = O4 + pol(m["C"], th_in)
        sols = interseccion(Q, m["B"], O2, m["A"])
        if not sols:
            return None
        P = min(sols, key=lambda s: np.linalg.norm(s - ref))
    return dict(O2=O2, O4=O4, P=P, Q=Q,
                thA=math.atan2(P[1], P[0]),
                thC=math.atan2(Q[1] - O4[1], Q[0] - O4[0]),
                thB=math.atan2(Q[1] - P[1], Q[0] - P[0]))


def grashof(m):
    L = sorted([("A", m["A"]), ("B", m["B"]), ("C", m["C"]), ("D", m["D"])], key=lambda x: x[1])
    s, l = L[0][1], L[-1][1]
    p, q = L[1][1], L[2][1]
    return s, l, p, q, L[0][0], L[-1][0]


def categoria(m):
    s, l, p, q, corto, _ = grashof(m)
    lens = [m["A"], m["B"], m["C"], m["D"]]
    if abs((s + l) - (p + q)) < 1e-9:
        if len(set(lens)) == 2:
            if m["A"] == m["C"] and m["B"] == m["D"]:
                return ("Caso especial de Grashof (S+L = P+Q), tipo S2X: "
                        "paralelogramo -> doble manivela con puntos de cambio")
            return "Caso especial de Grashof (S+L = P+Q), tipo S2X (deltoide)"
        tipo = {"D": "SCCC: doble manivela con punto de cambio (bancada mas corta)",
                "A": "SCRR: manivela-balancin con punto de cambio (eslabon A mas corto)",
                "C": "SRRC: balancin-manivela con punto de cambio (eslabon C mas corto)",
                "B": "SRCR: doble balancin con punto de cambio (acoplador mas corto)"}[corto]
        return "Caso especial de Grashof (S+L = P+Q), " + tipo
    if s + l < p + q:
        tipo = {"D": "GCCC: doble manivela (bancada mas corta)",
                "A": "GCRR: manivela-balancin (A mas corto gira 360 deg)",
                "C": "GRRC: balancin-manivela (C mas corto gira 360 deg)",
                "B": "GRCR: doble balancin Grashof (el acoplador gira 360 deg)"}[corto]
        return "Grashof (S+L < P+Q), " + tipo
    return "No Grashof (S+L > P+Q): triple balancin, ningun eslabon gira 360 deg"


def rango(m, eslabon, ang_actual):
    """Intervalo alcanzable (continuo) del eslabon lateral A o C que contiene su
    angulo actual. Una posicion es alcanzable si los circulos se intersectan."""
    m2 = dict(m, entrada=eslabon)
    paso = 0.05
    grados = np.arange(0, 360, paso)
    ok = np.array([resolver(m2, math.radians(d), np.zeros(2)) is not None for d in grados])
    if ok.all():
        return None  # gira 360 deg
    i0 = int(round((math.degrees(ang_actual) % 360) / paso)) % len(grados)
    assert ok[i0]
    n = len(grados)
    # en el caso especial (S+L = P+Q) el eslabon alineado con la bancada es un
    # punto de cambio: ahi termina el circuito (del otro lado esta la imagen espejo)
    s, l, p, q, _, _ = grashof(m)
    especial = abs((s + l) - (p + q)) < 1e-9
    frontera = {0, int(round(180 / paso))}

    def sigue(j):
        return ok[j % n] and not (especial and (j % n) in frontera)

    a = i0
    while sigue(a - 1):
        a -= 1
    if especial and ((a - 1) % n) in frontera:
        a -= 1
    b = i0
    while sigue(b + 1):
        b += 1
    if especial and ((b + 1) % n) in frontera:
        b += 1
    return grados[a % n], grados[b % n], (b - a) * paso


def fmt_rango(r):
    if r is None:
        return "360 deg (rotacion completa)"
    ini, fin, amp = r
    ini = ini - 360 if ini > 180 else ini
    fin = fin - 360 if fin > 180 else fin
    return f"de {ini:.1f} deg a {fin:.1f} deg (oscila {amp:.1f} deg)"


def dang(a, b):
    """b - a envuelto a (-pi, pi]."""
    return (b - a + math.pi) % (2 * math.pi) - math.pi


def tang(link_ang, sentido):
    """Vector unitario tangente al arco, en el sentido del giro."""
    return np.sign(sentido) * np.array([-math.sin(link_ang), math.cos(link_ang)])


# ---------------------------------------------------------------- analisis
def analizar(k, m):
    th = [math.radians(m["th1"] + i * m["dth"]) for i in range(3)]
    ref = np.array(m["guia"], float)
    pos = []
    for t in th:
        s = resolver(m, t, ref)
        assert s is not None, f"{k}: posicion no alcanzable {math.degrees(t)}"
        pos.append(s)
        ref = s["Q"] if m["entrada"] == "A" else s["P"]
    dt = m["dt"]
    res = {}
    for nombre, r, key, junta, piv in (("A", m["A"], "thA", "P", "O2"),
                                       ("C", m["C"], "thC", "Q", "O4"),
                                       ("B", m["B"], "thB", None, None)):
        d12 = dang(pos[0][key], pos[1][key])
        d23 = dang(pos[1][key], pos[2][key])
        w12, w23 = d12 / dt, d23 / dt
        v12, v23 = r * abs(w12), r * abs(w23)
        # velocidad con signo (positivo = sentido antihorario)
        vs12, vs23 = r * w12, r * w23
        at = (v23 - v12) / dt  # + acelera, - frena (sobre la trayectoria)
        vm = 0.5 * (v12 + v23)
        res[nombre] = dict(d12=math.degrees(d12), d23=math.degrees(d23), w12=w12, w23=w23,
                           v12=v12, v23=v23, vs12=vs12, vs23=vs23, at=at, an=vm**2 / r,
                           alfa=(w23 - w12) / dt, junta=junta, piv=piv, r=r, key=key)
    return pos, res


# ---------------------------------------------------------------- dibujo
COL = ["#1f77b4", "#2ca02c", "#d62728"]


def dibujar(k, m, pos, res):
    fig = plt.figure(figsize=(14, 7))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.6, 1])
    ax = fig.add_subplot(gs[:, 0])
    bx1 = fig.add_subplot(gs[0, 1])
    bx2 = fig.add_subplot(gs[1, 1])
    D = m["D"]
    # trayectorias completas (circulos) de las juntas moviles
    for piv, r in ((np.zeros(2), m["A"]), (np.array([D, 0.0]), m["C"])):
        ax.add_patch(plt.Circle(piv, r, fill=False, ls=":", lw=0.8, color="0.6"))
    # 3 posiciones
    for i, s in enumerate(pos):
        pts = np.array([s["O2"], s["P"], s["Q"], s["O4"]])
        ax.plot(pts[:, 0], pts[:, 1], "-o", color=COL[i], lw=2.4 if i == 0 else 1.8,
                ms=5, alpha=1 if i == 0 else 0.85, label=f"Posicion {i+1}")
        ax.annotate(f"P{i+1}", s["P"], xytext=(4, 4), textcoords="offset points", color=COL[i], fontsize=8)
        ax.annotate(f"Q{i+1}", s["Q"], xytext=(4, 4), textcoords="offset points", color=COL[i], fontsize=8)
    ax.plot([0, D], [0, 0], "k--", lw=1.4)
    ax.plot([0, D], [0, 0], "k^", ms=11)
    ax.annotate("O2", (0, 0), xytext=(-18, -14), textcoords="offset points")
    ax.annotate("O4", (D, 0), xytext=(4, -14), textcoords="offset points")

    # arcos recorridos por P y Q + vectores de velocidad tangencial (en el
    # punto medio de cada arco) + aceleracion tangencial en la posicion 2
    L = max(m["A"], m["B"], m["C"], m["D"])
    escala = 0.45 * L / max(res["A"]["v12"], res["A"]["v23"], res["C"]["v12"], res["C"]["v23"])
    for nombre, piv, junta, col in (("A", np.zeros(2), "P", "#9467bd"), ("C", np.array([D, 0.0]), "Q", "#ff7f0e")):
        rr = res[nombre]
        a0 = pos[0][rr["key"]]
        a1 = a0 + math.radians(rr["d12"])
        a2 = a1 + math.radians(rr["d23"])
        for (ai, aj, v, lab) in ((a0, a1, rr["v12"], "12"), (a1, a2, rr["v23"], "23")):
            t = np.linspace(ai, aj, 40)
            ax.plot(piv[0] + rr["r"] * np.cos(t), piv[1] + rr["r"] * np.sin(t), color=col, lw=3, alpha=0.35)
            am = 0.5 * (ai + aj)
            base = piv + pol(rr["r"], am)
            vec = tang(am, aj - ai) * v * escala
            ax.annotate("", base + vec, base, arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
            ax.annotate(f"V{junta}{lab}={v:.2f}", base + vec, xytext=(3, 3), textcoords="offset points",
                        color=col, fontsize=8, weight="bold")
        # aceleracion tangencial en posicion 2
        if abs(rr["at"]) > 1e-6:
            base = pos[1][junta]
            sent = np.sign(rr["d12"]) if abs(rr["d12"]) > 1e-9 else 1
            u = tang(a1, sent) * np.sign(rr["at"])
            vec = u * abs(rr["at"]) * escala * m["dt"] * 1.5
            ax.annotate("", base + vec, base, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.6, ls="--"))
            ax.annotate(f"at{junta}={rr['at']:+.2f}", base + vec, xytext=(3, -12), textcoords="offset points",
                        fontsize=8, color="k")
    ax.set_aspect("equal")
    ax.grid(alpha=0.25)
    ax.set_title(f"Mecanismo {k}): 3 posiciones, trayectorias y velocidades tangenciales\n"
                 f"A={m['A']}  B={m['B']}  C={m['C']}  D={m['D']}   entrada: eslabon {m['entrada']},  "
                 f"Δθ={m['dth']}°,  Δt={m['dt']} s", fontsize=10)
    ax.legend(fontsize=7, loc="lower left")

    # --- panel derecho: hodografo (trayectoria de la velocidad) y aceleracion
    for bx, nombre, junta, col in ((bx1, "A", "P", "#9467bd"), (bx2, "C", "Q", "#ff7f0e")):
        rr = res[nombre]
        a0 = pos[0][rr["key"]]
        a1 = a0 + math.radians(rr["d12"])
        a2 = a1 + math.radians(rr["d23"])
        V12 = tang(0.5 * (a0 + a1), a1 - a0) * rr["v12"] if abs(a1 - a0) > 1e-9 else np.zeros(2)
        V23 = tang(0.5 * (a1 + a2), a2 - a1) * rr["v23"] if abs(a2 - a1) > 1e-9 else np.zeros(2)
        dV = V23 - V12
        o = np.zeros(2)
        bx.plot(*np.array([o, V12, V23]).T, "o", color=col, ms=4)
        bx.annotate("", V12, o, arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
        bx.annotate("", V23, o, arrowprops=dict(arrowstyle="-|>", color=col, lw=2, alpha=0.5))
        if np.linalg.norm(dV) > 1e-9:
            bx.annotate("", V23, V12, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5, ls="--"))
        bx.annotate(f"V{junta}12 = {rr['v12']:.3f}", V12, xytext=(4, 4), textcoords="offset points",
                    color=col, fontsize=8)
        bx.annotate(f"V{junta}23 = {rr['v23']:.3f}", V23, xytext=(4, -12), textcoords="offset points",
                    color=col, fontsize=8)
        bx.text(0.02, 0.04, f"|ΔV{junta}|/Δt = {np.linalg.norm(dV) / m['dt']:.3f} m/s² (acel. media total)\n"
                f"a_t{junta} = (V23 − V12)/Δt = {rr['at']:+.3f} m/s²\n"
                f"a_n{junta} ≈ V²/r = {rr['an']:.3f} m/s²",
                transform=bx.transAxes, fontsize=8, bbox=dict(fc="white", ec="0.8"))
        bx.set_title(f"Hodógrafo junta {junta} (eslabón {nombre})", fontsize=9, color=col)
        bx.set_aspect("equal", adjustable="datalim")
        bx.margins(0.35)
        bx.grid(alpha=0.25)
        bx.set_xlabel("Vx (m/s)", fontsize=8)
        bx.set_ylabel("Vy (m/s)", fontsize=8)
        bx.tick_params(labelsize=7)
    fig.suptitle("Derecha: trayectoria de la velocidad (V12 y V23 desde un origen común); "
                 "ΔV punteado = dirección de la aceleración", fontsize=9, y=0.02)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / f"mecanismo_{k}.png", dpi=130)
    plt.close(fig)


# ---------------------------------------------------------------- reporte
def main():
    md = ["# Resultados numericos (generado por `mecanismos.py`)\n"]
    for k, m in MECANISMOS.items():
        pos, res = analizar(k, m)
        dibujar(k, m, pos, res)
        s, l, p, q, corto, largo = grashof(m)
        otro = "C" if m["entrada"] == "A" else "A"
        md.append(f"## Mecanismo {k})\n")
        md.append(f"- S={s} ({corto}), L={l} ({largo}), P+Q={p}+{q}={p+q}, S+L={s+l}")
        md.append(f"- Categoria: {categoria(m)}")
        md.append(f"- Rango entrada ({m['entrada']}): {fmt_rango(rango(m, m['entrada'], pos[0]['th' + m['entrada']]))}")
        md.append(f"- Rango salida ({otro}): {fmt_rango(rango(m, otro, pos[0]['th' + otro]))}")
        md.append("- Posiciones (deg): " + "; ".join(
            f"{i+1}: θA={math.degrees(p_['thA']):.1f}, θB={math.degrees(p_['thB']):.1f}, θC={math.degrees(p_['thC']):.1f}"
            for i, p_ in enumerate(pos)))
        md.append("")
        md.append("| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |")
        md.append("|---|---|---|---|---|---|---|---|---|")
        for n in ("A", "B", "C"):
            r = {c: (round(v, 9) + 0.0 if isinstance(v, float) else v) for c, v in res[n].items()}
            md.append(f"| {n} | {r['d12']:.2f} | {r['d23']:.2f} | {r['w12']:.4f} | {r['w23']:.4f} | "
                      f"{r['v12']:.4f} | {r['v23']:.4f} | {r['at']:+.4f} | {r['alfa']:+.4f} |")
        md.append("")
    (AQUI / "resultados.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
