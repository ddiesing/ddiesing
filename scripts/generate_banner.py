"""Render a seeded Ag(111) walk and an ideal RC impedance spectrum."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".mplconfig"))

import matplotlib as mpl
import numpy as np
from matplotlib.figure import Figure

NAVY, GOLD, WHITE, CYAN = "#091a30", "#ffcb62", "#f6faff", "#43e3cf"
mpl.rcParams.update({"svg.hashsalt": "Ag111", "text.color": WHITE, "axes.labelcolor": WHITE,
                     "mathtext.fontset": "stix", "font.size": 15})


def surface(ax):
    # Unit nearest-neighbour spacing in the close-packed plane.
    h = np.sqrt(3) / 2
    directions = np.array([[2, 0], [1, 1], [-1, 1], [-2, 0], [-1, -1], [1, -1]])
    steps = np.random.default_rng(4441).choice(directions, 60) * [0.5, h]
    path = np.vstack(([0, 0], steps.cumsum(axis=0)))
    np.testing.assert_allclose(np.linalg.norm(np.diff(path, axis=0), axis=1), 1)
    centre = (path.min(axis=0) + path.max(axis=0)) / 2
    path -= centre
    # Equivalent threefold hollow sites lie above triangle centroids.
    i, k = np.mgrid[-25:26, -18:19]
    x, y = i + k / 2 - 0.5 - centre[0], k * h - h / 3 - centre[1]
    fade = np.clip(1 - (x / 10)**4 - (y / 6.7)**4, 0, 1)
    visible = fade > 0
    ax.scatter(x[visible], y[visible], s=85, color="#c5d1df",
               alpha=0.56 * fade[visible], linewidths=0)
    ax.plot(*path.T, color=GOLD, lw=2.7, solid_joinstyle="round")
    ax.scatter(*path[0], s=62, color=NAVY, edgecolor=GOLD, lw=2, zorder=3)
    ax.scatter(*path[-1], s=205, color=GOLD, edgecolor=WHITE, lw=1.5, zorder=4)
    ax.set(xlim=(-9, 9), ylim=(-6, 6), aspect="equal")
    ax.axis("off")


def nyquist(ax):
    rel, rt, cdl = 10, 80, 125e-6  # ohms, ohms, farads
    peak = 1 / (rt * cdl)
    omega = peak * np.logspace(-6, 6, 1201)
    z = rel + rt / (1 + 1j * omega * rt * cdl)
    idx = np.argmax(-z.imag)
    np.testing.assert_allclose(omega[idx], peak)
    np.testing.assert_allclose(z[idx], rel + rt / 2 - 1j * rt / 2)
    np.testing.assert_allclose(abs(z - rel - rt / 2), rt / 2)
    ax.plot(z.real, -z.imag, color=CYAN, lw=3.3)
    x, y = z.real[idx], -z.imag[idx]
    ax.plot([x, x], [0, y], "--", color=GOLD, alpha=0.65)
    ax.scatter(x, y, color=GOLD, s=95, zorder=3)
    ax.text(x, y + 4, r"$\omega_{\mathrm{max}}=1/(R_{\mathrm{t}} C_{\mathrm{dl}})$",
            ha="center", color=GOLD, fontsize=20)
    ax.set(xlim=(0, 100), ylim=(0, 56), aspect="equal",
           xticks=[10, 50, 90], yticks=[0, 20, 40])
    ax.set_xlabel(r"$\mathrm{Re}(Z)\,/\,\Omega$", fontsize=20)
    ax.set_ylabel(r"$-\mathrm{Im}(Z)\,/\,\Omega$", fontsize=20)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(WHITE)
    ax.tick_params(colors=WHITE)


if __name__ == "__main__":
    fig = Figure(figsize=(16, 4), facecolor=NAVY)
    surface(fig.add_axes([0.012, 0.14, 0.305, 0.83]))
    fig.text(0.165, 0.075, "Ag(111)", ha="center", fontsize=17)
    fig.text(0.478, 0.52,
             r"$Z(\omega)=R_{\mathrm{el}}+\frac{R_{\mathrm{t}}}"
             r"{1+\mathrm{j}\omega R_{\mathrm{t}} C_{\mathrm{dl}}}$",
             ha="center", va="center", fontsize=32)
    nyquist(fig.add_axes([0.703, 0.245, 0.276, 0.68], facecolor=NAVY))
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(assets / f"physical-chemistry.{ext}", dpi=200, metadata={"Date": None})

    # Matplotlib leaves spaces at the ends of SVG path lines.
    svg = assets / "physical-chemistry.svg"
    lines = svg.read_text(encoding="utf-8").split("\n")
    svg.write_text("\n".join(line.rstrip(" \t") for line in lines), encoding="utf-8", newline="\n")
