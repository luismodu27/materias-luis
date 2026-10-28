"""Análisis cinemático de la leva elíptica (modelo del simulador NITK vlabs).

s(θ) = a·b / sqrt(a²cos²θ + b²sin²θ),  θ = ω·t
a = semieje sobre la dirección θ ("eje mayor" del simulador), b = semieje perpendicular.
Las derivadas se calculan espectralmente (s es periódica con periodo π), por lo que son exactas
a precisión de máquina.
"""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(__file__), "figuras")
N = 4096
th = np.linspace(0, 2 * np.pi, N, endpoint=False)
k = np.fft.fftfreq(N, d=1.0 / N)  # números de onda enteros en [0, 2π)


def deriv(f, n):
    return np.real(np.fft.ifft((1j * k) ** n * np.fft.fft(f)))


def cinematica(a, b, w):
    s = a * b / np.sqrt(a**2 * np.cos(th) ** 2 + b**2 * np.sin(th) ** 2)
    if a == b:  # leva circular: derivadas exactamente 0 (evita ruido de redondeo de la FFT)
        ds = d2s = d3s = np.zeros_like(s)
    else:
        ds, d2s, d3s = (deriv(s, n) for n in (1, 2, 3))
    t = th / w
    return dict(t=t, s=s, v=w * ds, acc=w**2 * d2s, j=w**3 * d3s)


W_FIJO = 0.4
CASOS = {
    "Caso 1 (a = b = 20)": (20, 20, W_FIJO),
    "Caso 2 (a = 24 > b = 15)": (24, 15, W_FIJO),
    "Caso 3 (b = 24 > a = 15)": (15, 24, W_FIJO),
}
CASO4 = {f"ω = {w} rad/s": (24, 15, w) for w in (0.2, 0.4, 0.6)}
COLORES = ["#1f77b4", "#d62728", "#2ca02c"]
MAGS = [("s", "s [cm]"), ("v", "v [cm/s]"), ("acc", "a [cm/s²]"), ("j", "j [cm/s³]")]

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3})


def figura_caso(nombre, archivo, a, b, w):
    r = cinematica(a, b, w)
    fig, axs = plt.subplots(4, 1, figsize=(7.5, 4.8), sharex=True)
    for ax, (key, lab), c in zip(axs, MAGS, ["#1f3a93", "#2e8b57", "#c0392b", "#555555"]):
        ax.plot(r["t"], r[key], color=c, lw=1.6)
        ax.set_ylabel(lab)
    axs[-1].set_xlabel("Tiempo t [s]  (una revolución de la leva)")
    fig.suptitle(f"{nombre},  ω = {w} rad/s")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, archivo), dpi=160)
    plt.close(fig)


def figura_comparacion(grupo, archivo, titulo, vs_theta=False):
    fig, axs = plt.subplots(4, 1, figsize=(7, 7.6), sharex=True)
    for (nombre, (a, b, w)), c in zip(grupo.items(), COLORES):
        r = cinematica(a, b, w)
        if vs_theta:
            x, ys = np.degrees(th), {key: r[key] for key, _ in MAGS}
        else:  # misma ventana de tiempo para todos: una vuelta de la ω más lenta
            x = np.linspace(0, 2 * np.pi / min(v[2] for v in grupo.values()), 3000)
            ys = {key: np.interp(w * x, th, r[key], period=2 * np.pi) for key, _ in MAGS}
        for ax, (key, lab) in zip(axs, MAGS):
            ax.plot(x, ys[key], color=c, lw=1.5, label=nombre)
            ax.set_ylabel(lab)
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, fontsize=8, bbox_to_anchor=(0.5, 0.955))
    axs[-1].set_xlabel("Ángulo de la leva θ [°]" if vs_theta else "Tiempo t [s]")
    if vs_theta:
        axs[-1].set_xticks(range(0, 361, 45))
    fig.suptitle(titulo)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(os.path.join(OUT, archivo), dpi=160)
    plt.close(fig)


def figura_perfiles():
    fig, axs = plt.subplots(1, 3, figsize=(7.5, 2.8))
    for ax, (nombre, (a, b, _)), c in zip(axs, CASOS.items(), COLORES):
        p = np.linspace(0, 2 * np.pi, 400)
        ax.fill(a * np.cos(p), b * np.sin(p), color=c, alpha=0.25)
        ax.plot(a * np.cos(p), b * np.sin(p), color=c)
        ax.plot([0, a], [0, 0], "k--", lw=0.8)
        ax.plot([0, 0], [0, b], "k:", lw=0.8)
        ax.text(a / 2, 1, "a", ha="center")
        ax.text(1, b / 2, "b")
        ax.plot(0, 0, "ko", ms=3)
        ax.set_aspect("equal")
        ax.set_xlim(-27, 27)
        ax.set_ylim(-27, 27)
        ax.set_title(nombre, fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "perfiles.png"), dpi=160)
    plt.close(fig)


def resumen(grupo):
    filas = []
    for nombre, (a, b, w) in grupo.items():
        r = cinematica(a, b, w)
        filas.append(dict(caso=nombre, a=a, b=b, w=w,
                          smin=float(r["s"].min()), smax=float(r["s"].max()),
                          carrera=float(np.ptp(r["s"])),
                          vmax=float(np.abs(r["v"]).max()),
                          amax=float(np.abs(r["acc"]).max()),
                          jmax=float(np.abs(r["j"]).max()),
                          periodo=float(np.pi / w)))
    return filas


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    figura_perfiles()
    for i, (nombre, (a, b, w)) in enumerate(CASOS.items(), 1):
        figura_caso(nombre, f"caso{i}.png", a, b, w)
    for i, (nombre, (a, b, w)) in enumerate(CASO4.items(), 1):
        figura_caso(f"Caso 4 (a = 24 > b = 15), ω{i}", f"caso4_w{i}.png", a, b, w)
    figura_comparacion(CASOS, "comparacion_casos123.png",
                       "Comparación casos 1–3 (ω fija = 0.4 rad/s)", vs_theta=True)
    figura_comparacion(CASO4, "comparacion_caso4_t.png",
                       "Caso 4: a = 24, b = 15 con ω₁ = 0.2, ω₂ = 0.4, ω₃ = 0.6 rad/s (vs tiempo)")
    figura_comparacion(CASO4, "comparacion_caso4_theta.png",
                       "Caso 4: mismas curvas graficadas contra el ángulo θ", vs_theta=True)
    res = resumen(CASOS) + resumen(CASO4)
    with open(os.path.join(OUT, "resumen.json"), "w") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    for r in res:
        print(f"{r['caso']:28s} carrera={r['carrera']:.2f} vmax={r['vmax']:.3f} "
              f"amax={r['amax']:.3f} jmax={r['jmax']:.3f} T={r['periodo']:.2f}")
