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


FIGURES = {
    "s01-ct-dt-grid": s01_ct_dt_grid,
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
