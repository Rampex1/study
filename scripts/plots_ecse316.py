#!/usr/bin/env python3
"""Generate the ECSE 316 plot SVGs from formulas, so curves are exact and reproducible.

Usage: plots_ecse316.py [--out DIR] [name ...]   (default DIR docs/ecse316/img; default: every figure)

Output is deterministic (fixed hash salt, no date metadata) and follows the site's SVG rules:
a <title>, a white background <rect> as the first child, text >= 14px, no external references.
Add a figure: write a function returning a matplotlib Figure and register it in FIGURES.
"""
import argparse
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
STYLE = {
    "svg.fonttype": "none",  # real <text> with font-size, not glyph paths
    "svg.hashsalt": "ecse316",
    "font.size": 14,
    "axes.titlesize": 15,
    "axes.labelsize": 14,
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "legend.fontsize": 14,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "lines.linewidth": 2,
}
BLUE, ORANGE, GREY = "#1f5fbf", "#d9480f", "#868e96"


def stem(ax, n, x, color=BLUE):
    """Course-style stem plot: vertical lines with filled dots."""
    ax.vlines(n, 0, x, color=color, linewidth=2)
    ax.plot(n, x, "o", color=color, markersize=6)
    ax.axhline(0, color=GREY, linewidth=1)


# ---------- S1 ----------

def s01_ct_dt_grid():
    """CT/DT x analog/digital are independent axes (L3 p.1)."""
    t = np.linspace(0, 4, 400)
    x = np.sin(1.6 * t) + 0.4 * np.sin(4.1 * t)
    n = np.arange(0, 17)
    xn = np.sin(1.6 * n / 4) + 0.4 * np.sin(4.1 * n / 4)
    fig, axs = plt.subplots(2, 2, figsize=(9, 6), sharey=True)
    axs[0, 0].plot(t, x, color=BLUE)
    axs[0, 0].set_title("Continuous time, analog")
    axs[0, 1].plot(t, np.round(x * 2) / 2, color=BLUE, drawstyle="steps-post")
    axs[0, 1].set_title("Continuous time, digital")
    stem(axs[1, 0], n / 4, xn)
    axs[1, 0].set_title("Discrete time, analog")
    stem(axs[1, 1], n / 4, np.round(xn * 2) / 2)
    axs[1, 1].set_title("Discrete time, digital")
    for ax in axs.flat:
        ax.set_yticks([-1, 0, 1])
        ax.set_xticks([])
    for ax in axs[1]:
        ax.set_xlabel("time")
    fig.tight_layout()
    return fig


def s01_pulse_train():
    """Nonoverlapping copies of p(t) = 2(1 - t) on [0, 1), repeated every T = 2 (S1 Example 2)."""
    t = np.linspace(-4.5, 6.5, 2201)
    ph = np.mod(t, 2)
    s = np.where(ph < 1, 2 * (1 - ph), 0)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    ax.plot(t, s, color=GREY)
    one = (t >= 0) & (t < 1)
    ax.plot(t[one], s[one], color=BLUE, linewidth=3, label="one copy, p(t)")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks(range(-4, 7, 2))
    ax.set_yticks([0, 2])
    ax.set_xlabel("t (s)")
    ax.set_ylabel("s(t)")
    ax.set_ylim(-0.1, 3)
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return fig


# ---------- S2 ----------

G_LANDMARKS = [(-1, 0), (0, 3), (1, 3), (3, 0)]  # S2 trapezoid g(t)


def _landmark_panel(ax, pts, title):
    ts, vs = zip(*pts)
    ax.plot([-5, ts[0]], [0, 0], color=BLUE)
    ax.plot(ts, vs, color=BLUE)
    ax.plot([ts[-1], 5], [0, 0], color=BLUE)
    ax.plot(ts, vs, "o", color=ORANGE, markersize=7)
    for t, v in pts:
        if v:
            ax.plot([t, t], [0, v], ":", color=GREY, linewidth=1.5)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.axvline(0, color=GREY, linewidth=1)
    ax.set_xticks(sorted(set(ts)))
    ax.set_yticks(sorted(set(vs)))
    ax.set_xlim(-5, 5)
    ax.set_title(title)


def s02_landmarks():
    """g(t) and two transformed copies, landmarks mapped by t = (s - b)/a (S2 Example 1)."""
    def mapped(A, a, b):
        return sorted(((s - b) / a, A * v) for s, v in G_LANDMARKS)

    fig, axs = plt.subplots(3, 1, figsize=(9, 8.5))
    _landmark_panel(axs[0], G_LANDMARKS, "g(t)")
    _landmark_panel(axs[1], mapped(3, 2, 1), "3g(2t + 1)")
    _landmark_panel(axs[2], mapped(-1, -0.5, 1), "−g(−t/2 + 1)")
    axs[1].set_xticks([-1, -0.5, 0, 1])
    axs[1].set_xticklabels(["−1", "−½", "0", "1"])
    axs[2].set_xlabel("t")
    fig.tight_layout()
    return fig


def _u(t):
    return (t >= 0).astype(float)  # u(0) = 1


def _step_panel(ax, t, x, jumps, title):
    """Piecewise-constant signal: segments, closed dot at the value taken at a jump, open dot at the other side."""
    edges = [t[0], *jumps, t[-1]]
    for lo, hi in zip(edges, edges[1:]):
        m = (t > lo) & (t < hi)
        ax.plot(t[m], x[m], color=BLUE)
    for j in jumps:
        k = np.searchsorted(t, j)
        left, at, right = x[k - 5], x[k], x[k + 5]
        other = left if at == right else right
        ax.plot([j], [other], "o", markerfacecolor="white", markeredgecolor=BLUE, markersize=7)
        ax.plot([j], [at], "o", color=BLUE, markersize=7)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.axvline(0, color=GREY, linewidth=1)
    ax.set_xticks(jumps)
    ax.set_title(title)


def s02_steps():
    """Staircase from level changes, and a signal built with a reflected step (S2 Example 2)."""
    t = np.round(np.linspace(-4, 7, 2201), 6)
    q = _u(t + 2) + 3 * _u(t) - 6 * _u(t - 2) + 2 * _u(t - 5)
    w = 3 * _u(1 - t) - 2 * _u(t + 1)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    _step_panel(axs[0], t, q, [-2, 0, 2, 5], "q(t) = u(t+2) + 3u(t) − 6u(t−2) + 2u(t−5)")
    axs[0].set_yticks([-2, 0, 1, 4])
    _step_panel(axs[1], t, w, [-1, 1], "w(t) = 3u(1−t) − 2u(t+1)")
    axs[1].set_yticks([-2, 0, 1, 3])
    for ax in axs:
        ax.set_xlabel("t")
        ax.title.set_fontsize(14)
    fig.tight_layout()
    return fig


def _impulse(ax, t0, w, color=BLUE, label=None):
    ax.annotate("", xy=(t0, w), xytext=(t0, 0),
                arrowprops=dict(arrowstyle="-|>", color=color, linewidth=2.5, mutation_scale=20))
    ax.text(t0 + 0.12, w * 0.85, label or f"{w:g}", color=color)


def s02_impulse():
    """Unit-area pulses narrowing toward delta, the limit, and impulses drawn by weight (S2 impulse section)."""
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [1.3, 0.8, 1.3]})
    ax = axs[0]
    for eps, c in ((2, GREY), (1, ORANGE), (0.5, BLUE)):
        h = 1 / eps
        ax.plot([-1.5, -eps / 2, -eps / 2, eps / 2, eps / 2, 1.5], [0, 0, h, h, 0, 0], color=c,
                label=f"ε = {eps:g}, height {h:g}")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([-1, 1])
    ax.set_xticklabels(["−1", "1"])
    ax.set_yticks([0.5, 1, 2])
    ax.set_yticklabels(["0.5", "1", "2"])
    ax.set_ylim(0, 2.9)
    ax.set_xlabel("t")
    ax.set_title("Unit-area pulses")
    ax.legend(loc="upper right", frameon=False)
    ax = axs[1]
    _impulse(ax, 0, 1, label="1")
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(0, 1.4)
    ax.set_xticks([0])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("t")
    ax.set_title("Limit: δ(t)")
    ax = axs[2]
    ax.axhline(0, color=GREY, linewidth=1)
    _impulse(ax, -2, 2.5, label="2.5")
    _impulse(ax, 0, 1, label="1")
    _impulse(ax, 1.5, -1, color=ORANGE, label="−1")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-1.5, 3)
    ax.set_xticks([-2, 0, 1.5])
    ax.set_xticklabels(["−2", "0", "1.5"])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.set_xlabel("t")
    ax.set_title("2.5δ(t+2) + δ(t) − δ(t−1.5)")
    fig.tight_layout()
    return fig


FIGURES = {
    "s01-ct-dt-grid": s01_ct_dt_grid,
    "s01-pulse-train": s01_pulse_train,
    "s02-landmarks": s02_landmarks,
    "s02-steps": s02_steps,
    "s02-impulse": s02_impulse,
}


def write(name, out):
    plt.rcParams.update(STYLE)
    fig = FIGURES[name]()
    path = out / f"{name}.svg"
    fig.savefig(path, format="svg", metadata={"Date": None, "Type": None, "Format": None, "Creator": None, "Title": name})
    plt.close(fig)
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"\s*<metadata>.*?</metadata>", "", svg, flags=re.S)  # RDF block: http namespaces only
    svg = re.sub(r"(<svg\b[^>]*>)", r'\1\n <rect width="100%" height="100%" fill="#ffffff"/>', svg, count=1)
    path.write_text(svg, encoding="utf-8")
    return path


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=REPO / "docs" / "ecse316" / "img")
    ap.add_argument("names", nargs="*", help="figures to build (default: all)")
    args = ap.parse_args(argv)
    unknown = [n for n in args.names if n not in FIGURES]
    if unknown:
        ap.error(f"unknown figure(s): {', '.join(unknown)}; known: {', '.join(FIGURES)}")
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.names or FIGURES:
        print(write(name, args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
