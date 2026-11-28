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
    ax.set_xlim(-1.6, 3.6)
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
    ax.set_ylim(-1.2, 3)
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


# ---------- S3 ----------

def _rect(a, b, A, lo, hi):
    """Corner points of a pulse of height A on [a, b], drawn at 0 out to [lo, hi]."""
    return [lo, a, a, b, b, hi], [0, 0, A, A, 0, 0]


def s03_flip_shift():
    """Reverse and shift h, then overlap with x: x = 3 on [1, 3], h = e^{-2t}u(t), shown at t = 2 (S3 Example 2)."""
    s = np.linspace(0, 9, 150)  # support of h, wide enough to fill every panel; exp needs samples, the rest is corner points
    hs = np.r_[0, 0, np.exp(-2 * s)]
    t0 = 2
    fig, axs = plt.subplots(3, 1, figsize=(9, 8.5), sharex=True)
    axs[0].plot(*_rect(1, 3, 3, -5, 6), color=BLUE, label="x(τ)")
    axs[0].plot(np.r_[-5, 0, s], hs, color=ORANGE, label="h(τ)")
    axs[0].set_title("Step 1: same waveforms, axis renamed to τ")
    axs[1].plot(np.r_[6, 0, -s], hs, color=ORANGE, label="h(−τ)")
    axs[1].set_title("Step 2: reverse about τ = 0")
    axs[2].plot(*_rect(1, 3, 3, -5, 6), color=BLUE, label="x(τ)")
    axs[2].plot(np.r_[6, t0, t0 - s], hs, color=ORANGE, linestyle="--", label="h(2 − τ)")
    ov = np.linspace(1, t0, 30)
    axs[2].fill_between(ov, 3 * np.exp(-2 * (t0 - ov)), color=BLUE, alpha=0.25, label="x(τ)h(2 − τ)")
    axs[2].set_title("Steps 3–5: shift right by t = 2, multiply, integrate")
    for ax in axs:
        ax.axhline(0, color=GREY, linewidth=1)
        ax.axvline(0, color=GREY, linewidth=1)
        ax.set_yticks([0, 1, 3])
        ax.set_ylim(-0.2, 3.6)
        ax.set_xlim(-4.45, 5.45)
        ax.legend(loc="upper left", frameon=False)
    axs[2].set_xticks([0, 1, 2, 3])
    axs[2].set_xlabel("τ")
    fig.tight_layout()
    return fig


def s03_rect_cases():
    """x = 2 on [-1, 2], h = 3 on [1, 3]: five overlap cases and the trapezoid output (S3 Example 1)."""
    cases = [(-0.5, "t ≤ 0"), (1, "0 < t < 2"), (2.5, "2 ≤ t ≤ 3"), (4, "3 < t < 5"), (5.5, "t ≥ 5")]
    fig, axs = plt.subplots(3, 2, figsize=(11, 9.5))
    for ax, (t, label) in zip(axs.flat, cases):
        ax.plot(*_rect(-1, 2, 2, -6, 6), color=BLUE)
        ax.plot(*_rect(t - 3, t - 1, 3, -6, 6), color=ORANGE, linestyle="--")
        lo, hi = max(-1, t - 3), min(2, t - 1)
        if lo < hi:
            ax.fill_between([lo, hi], [2, 2], color=BLUE, alpha=0.25)  # overlap: min of the two heights
        ax.axhline(0, color=GREY, linewidth=1)
        ax.set_xlim(-5, 5)
        ax.set_ylim(-0.2, 3.8)
        ax.set_xticks([-1, 2])
        ax.set_xticklabels(["−1", "2"])
        ax.set_yticks([0, 2, 3])
        ax.set_title(f"{label}  (t = {t:g})".replace("-", "−"))
    ax = axs[2, 1]
    ax.plot([-1.5, 0, 2, 3, 5, 6.5], [0, 0, 12, 12, 0, 0], color=BLUE)
    ax.plot([0, 2, 3, 5], [0, 12, 12, 0], "o", color=ORANGE, markersize=7)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([0, 2, 3, 5])
    ax.set_yticks([0, 6, 12])
    ax.set_ylim(-0.6, 14)
    ax.set_title("Output y(t)")
    for ax in axs[2]:
        ax.set_xlabel("τ" if ax is axs[2, 0] else "t")
    fig.tight_layout()
    return fig


def s03_pulse_exp():
    """Output of x = 3[u(t-1) - u(t-3)] convolved with e^{-2t}u(t) (S3 Example 2)."""
    t = np.linspace(-0.5, 6, 1301)
    y = np.where(t < 1, 0, np.where(t <= 3, 1.5 * (1 - np.exp(-2 * (t - 1))),
                                    1.5 * (np.exp(-2 * (t - 3)) - np.exp(-2 * (t - 1)))))
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(t, y, color=BLUE)
    ax.axhline(1.5, color=GREY, linestyle=":", linewidth=1.5)
    y3 = 1.5 * (1 - np.exp(-4))
    ax.plot([3], [y3], "o", color=ORANGE, markersize=7)
    ax.text(3.15, y3 + 0.05, "y(3) ≈ 1.473", color=ORANGE)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([0, 1, 2, 3, 4, 5, 6])
    ax.set_yticks([0, 1.5])
    ax.set_ylim(-0.05, 1.9)
    ax.set_xlabel("t (s)")
    ax.set_ylabel("y(t)")
    fig.tight_layout()
    return fig


def s03_periodic():
    """Triangle (height 2, half-width 1) convolved with impulse trains, T0 = 3 and T0 = 1.5 (S3 periodic extension)."""
    t = np.linspace(-5, 5, 2001)
    tri = lambda s: np.clip(2 * (1 - np.abs(s)), 0, None)  # noqa: E731
    fig, axs = plt.subplots(3, 1, figsize=(9, 8.5), sharex=True)
    ax = axs[0]
    ax.plot(t, tri(t), color=BLUE, label="x(t)")
    for k in range(-1, 2):
        _impulse(ax, 3 * k, 1, color=ORANGE, label="1")
    ax.set_title("Pulse x(t) and impulse train with T₀ = 3")
    ax = axs[1]
    ax.plot(t, sum(tri(t - 3 * k) for k in range(-3, 4)), color=BLUE)
    ax.set_title("T₀ = 3: copies do not overlap")
    ax = axs[2]
    for k in range(-4, 5):
        ax.plot(t, tri(t - 1.5 * k), color=GREY, linestyle="--", linewidth=1.5)
    ax.plot(t, sum(tri(t - 1.5 * k) for k in range(-5, 6)), color=BLUE)
    ax.set_title("T₀ = 1.5: overlapping copies add")
    for ax in axs:
        ax.axhline(0, color=GREY, linewidth=1)
        ax.set_yticks([0, 1, 2])
        ax.set_ylim(-0.1, 2.6)
        ax.set_xlim(-4.7, 4.7)
    axs[2].set_xticks([-3, -1.5, 0, 1.5, 3])
    axs[2].set_xticklabels(["−3", "−1.5", "0", "1.5", "3"])
    axs[2].set_xlabel("t")
    fig.tight_layout()
    return fig


# ---------- S4 ----------

def _sinc(v):
    return np.sinc(np.asarray(v) / np.pi)  # course sinc: sin v / v


def s04_partial_sums():
    """Partial sums of the pulse train A = 3, P = 1, T0 = 4 (S4 Example 3); midpoint 1.5 at the jump t = 0.5."""
    t = np.linspace(-2, 2, 4001)
    target = np.where(np.abs(t) < 0.5, 3.0, 0.0)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(t, target, color=GREY, linewidth=1.5, label="x(t)")
    for N, c, ls in ((1, ORANGE, "--"), (3, BLUE, ":"), (25, BLUE, "-")):
        s = 0.75 + sum(1.5 * _sinc(n * np.pi / 4) * np.cos(n * np.pi / 2 * t) for n in range(1, N + 1))
        ax.plot(t, s, color=c, linestyle=ls, linewidth=2, label=f"N = {N}")
    ax.plot([0.5, -0.5], [1.5, 1.5], "o", color="black", markersize=7, label="midpoint 1.5")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([-2, -1, -0.5, 0, 0.5, 1, 2])
    ax.set_xticklabels(["−2", "−1", "−0.5", "0", "0.5", "1", "2"])
    ax.set_yticks([0, 1.5, 3])
    ax.set_xlabel("t (s)")
    ax.set_ylim(-0.6, 3.8)
    ax.set_xlim(-2, 2)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False, ncol=5, handlelength=1.5)
    fig.tight_layout()
    return fig


def s04_line_spectrum():
    """|D_n| of the same pulse train against omega = n*pi/2, with the envelope (3/4)|sinc(omega/2)| (S4 Example 3)."""
    n = np.arange(-12, 13)
    w = np.linspace(-12 * np.pi / 2 - 0.5, 12 * np.pi / 2 + 0.5, 2001)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.plot(w, 0.75 * np.abs(_sinc(w / 2)), color=GREY, linestyle="--", linewidth=1.5,
            label="envelope (3/4)|sinc(ω/2)|")
    stem(ax, n * np.pi / 2, 0.75 * np.abs(_sinc(n * np.pi / 4)))
    ticks = [-8, -4, 0, 4, 8]
    ax.set_xticks([k * np.pi / 2 for k in ticks])
    ax.set_xticklabels(["−4π", "−2π", "0", "2π", "4π"])
    ax.set_yticks([0, 0.75])
    ax.set_yticklabels(["0", "0.75"])
    ax.set_xlabel("ω (rad/s); one line every ω₀ = π/2")
    ax.set_ylabel("|Dₙ|")
    ax.set_ylim(0, 0.95)
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return fig


# ---------- S5 ----------

def s05_mag_phase():
    """|X| and arg X of X(omega) = 5/(2 + j omega), with the -3 dB point at omega = 2 (S5 Example 3)."""
    w = np.linspace(-12, 12, 2001)
    X = 5 / (2 + 1j * w)
    fig, axs = plt.subplots(2, 1, figsize=(9, 6.4), sharex=True)
    ax = axs[0]
    ax.plot(w, np.abs(X), color=BLUE)
    ax.axhline(2.5 / np.sqrt(2), color=GREY, linestyle="--", linewidth=1)
    ax.plot([-2, 2], [2.5 / np.sqrt(2)] * 2, "o", color=ORANGE, markersize=7)
    ax.vlines([-2, 2], 0, 2.5 / np.sqrt(2), color=ORANGE, linestyle=":", linewidth=1.5)
    ax.text(2.4, 2.0, "−3 dB: 2.5/√2 ≈ 1.77 at ω = ±2", color=ORANGE)
    ax.set_yticks([0, 2.5 / np.sqrt(2), 2.5])
    ax.set_yticklabels(["0", "1.77", "2.5"])
    ax.set_ylim(0, 2.9)
    ax.set_ylabel("|X(ω)|")
    ax = axs[1]
    ax.plot(w, np.angle(X), color=BLUE)
    for v in (np.pi / 2, -np.pi / 2):
        ax.axhline(v, color=GREY, linestyle="--", linewidth=1)
    ax.plot([2, -2], [-np.pi / 4, np.pi / 4], "o", color=ORANGE, markersize=7)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_yticks([-np.pi / 2, -np.pi / 4, 0, np.pi / 4, np.pi / 2])
    ax.set_yticklabels(["−π/2", "−π/4", "0", "π/4", "π/2"])
    ax.set_ylabel("∠X(ω) (rad)")
    ax.set_xticks([-12, -6, -2, 0, 2, 6, 12])
    ax.set_xticklabels(["−12", "−6", "−2", "0", "2", "6", "12"])
    ax.set_xlabel("ω (rad/s)")
    fig.tight_layout()
    return fig


def s05_modulation():
    """Baseband M(omega) (triangle, W = 2000 rad/s) and Y = M shifted to +-10000 rad/s, halved (S5 Example 5)."""
    w = np.linspace(-14000, 14000, 4001)
    tri = lambda v: np.clip(1 - np.abs(v) / 2000, 0, None)  # noqa: E731
    fig, axs = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    ax = axs[0]
    ax.plot(w, tri(w), color=BLUE)
    ax.set_title("Message spectrum M(ω)")
    ax.set_yticks([0, 1])
    ax = axs[1]
    ax.plot(w, 0.5 * tri(w - 10000) + 0.5 * tri(w + 10000), color=BLUE)
    ax.set_title("Y(ω) = ½M(ω − 10000) + ½M(ω + 10000)")
    ax.set_yticks([0, 0.5, 1])
    ax.annotate("", xy=(12000, 0.62), xytext=(8000, 0.62),
                arrowprops=dict(arrowstyle="<->", color=ORANGE, linewidth=1.5))
    ax.text(10000, 0.68, "B = 4000", color=ORANGE, ha="center")
    for ax in axs:
        ax.axhline(0, color=GREY, linewidth=1)
        ax.set_ylim(-0.05, 1.15)
    axs[1].set_xticks([-12000, -10000, -8000, -2000, 2000, 8000, 10000, 12000])
    axs[1].set_xticklabels(["", "−10k", "", "−2k", "2k", "8k", "10k", "12k"])
    axs[1].set_xlabel("ω (rad/s)")
    fig.tight_layout()
    return fig


def s05_periodic_ft():
    """Impulses of weight 2*pi*D_n at n*2pi/3 for the period-3 extension of 2 on |t| < 1, envelope w0*W(omega) (S5 Example 6)."""
    w0 = 2 * np.pi / 3
    n = np.arange(-7, 8)
    wts = 2 * np.pi * (4 / 3) * _sinc(n * w0)
    w = np.linspace(-7.5 * w0, 7.5 * w0, 2001)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(w, w0 * 4 * _sinc(w), color=GREY, linestyle="--", linewidth=1.5, label="envelope ω₀W(ω)")
    ax.axhline(0, color=GREY, linewidth=1)
    for k, v in zip(n, wts):
        if abs(v) > 1e-9:
            ax.annotate("", xy=(k * w0, v), xytext=(k * w0, 0),
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, linewidth=2, mutation_scale=16))
        else:
            ax.plot(k * w0, 0, "o", color=ORANGE, markersize=7)
    ax.text(0.3, 8.6, "8π/3", color=BLUE)
    ax.text(w0 + 0.2, 3.5, "2√3", color=BLUE)
    ax.set_xticks([k * w0 for k in (-6, -3, 0, 3, 6)])
    ax.set_xticklabels(["−4π", "−2π", "0", "2π", "4π"])
    ax.set_yticks([-2, 0, 2, 4, 6, 8])
    ax.set_ylim(-2.6, 9.6)
    ax.set_xlabel("ω (rad/s); impulses every ω₀ = 2π/3, orange dots: zero weight")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return fig


# ---------- S6 ----------

S6_X = {-1: 1, 0: 3, 1: 2, 2: -1, 3: 2}  # S6 Example 2 sequence


def _seq_panel(ax, d, title, nmin=-5, nmax=7, color=BLUE):
    n = np.arange(nmin, nmax + 1)
    v = np.array([d.get(k, 0) for k in n])
    stem(ax, n, v, color=color)
    ax.set_xticks(range(nmin, nmax + 1))
    ax.set_xticklabels([str(k).replace("-", "−") for k in range(nmin, nmax + 1)])
    ax.set_yticks([-1, 0, 1, 2, 3])
    ax.set_yticklabels(["−1", "0", "1", "2", "3"])
    ax.set_ylim(-1.6, 3.6)
    ax.set_title(title)


def s06_ops():
    """x[n], x[1 - n], x[2n] and x[2n] expanded by 2 (S6 Example 2)."""
    x = S6_X
    w = {n: x[1 - n] for n in range(-5, 8) if 1 - n in x}
    d = {n: x[2 * n] for n in range(-5, 8) if 2 * n in x}
    z = {2 * n: v for n, v in d.items()}
    fig, axs = plt.subplots(4, 1, figsize=(9, 10), sharex=True)
    _seq_panel(axs[0], x, "x[n]")
    _seq_panel(axs[1], w, "w[n] = x[1 − n]: reverse, then delay by 1")
    _seq_panel(axs[2], d, "d[n] = x[2n]: keep even-indexed samples")
    lost = {n: v for n, v in x.items() if n not in z}
    ax = axs[3]
    _seq_panel(ax, z, "z[n]: d[n] expanded by 2 (orange: samples of x that are lost)")
    ln = sorted(lost)
    ax.plot(ln, [lost[k] for k in ln], "o", color=ORANGE, markersize=8, markerfacecolor="white", markeredgewidth=2)
    axs[3].set_xlabel("n")
    fig.tight_layout()
    return fig


def s06_conv():
    """Flip-and-shift for x = [2, -1, 3] (n = 0..2) and h = [1, 2, -1] (n = -1..1) at n = 1, and y = x * h (S6 Example 3)."""
    fig, axs = plt.subplots(2, 1, figsize=(9, 6.4), sharex=True)
    k = np.arange(-3, 6)
    xk = np.array([{0: 2, 1: -1, 2: 3}.get(i, 0) for i in k])
    h = {-1: 1, 0: 2, 1: -1}
    hf = np.array([h.get(1 - i, 0) for i in k])  # h[1 - k]
    ax = axs[0]
    stem(ax, k - 0.08, xk)
    stem(ax, k + 0.08, hf, color=ORANGE)
    ax.plot([], [], "o", color=BLUE, label="x[k]")
    ax.plot([], [], "o", color=ORANGE, label="h[1 − k]")
    ax.legend(loc="upper left", frameon=False, ncol=2)
    ax.set_title("n = 1: products 2·(−1) + (−1)·2 + 3·1 = −1")
    ax.set_ylim(-1.8, 4)
    ax.set_yticks([-1, 0, 1, 2, 3])
    ax.set_yticklabels(["−1", "0", "1", "2", "3"])
    ax = axs[1]
    y = {-1: 2, 0: 3, 1: -1, 2: 7, 3: -3}
    stem(ax, k, np.array([y.get(i, 0) for i in k]))
    for i, v in y.items():
        ax.text(i + 0.12, v + (0.3 if v > 0 else -1.1), str(v).replace("-", "−"), color=BLUE)
    ax.set_title("y[n] = (x ∗ h)[n]")
    ax.set_ylim(-4.6, 9)
    ax.set_yticks([-3, 0, 3, 7])
    ax.set_yticklabels(["−3", "0", "3", "7"])
    ax.set_xticks(k)
    ax.set_xticklabels([str(i).replace("-", "−") for i in k])
    ax.set_xlabel("k (top), n (bottom)")
    fig.tight_layout()
    return fig


def s06_dtft_mag():
    """|X_d| of (-0.6)^n u[n] over [-2pi, 2pi]: 2pi-periodic, peak 2.5 at odd multiples of pi (S6 Example 6)."""
    W = np.linspace(-2 * np.pi, 2 * np.pi, 801)
    X = 1 / np.abs(1 + 0.6 * np.exp(-1j * W))
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(W, X, color=BLUE)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.axvspan(-np.pi, np.pi, color=GREY, alpha=0.12, linewidth=0)
    ax.text(0, 2.75, "one period: [−π, π)", ha="center", color=GREY)
    ax.plot([-np.pi, np.pi], [2.5, 2.5], "o", color=ORANGE, markersize=7)
    ax.plot([-2 * np.pi, 0, 2 * np.pi], [0.625] * 3, "o", color=ORANGE, markersize=7)
    ax.set_xticks([k * np.pi for k in (-2, -1, 0, 1, 2)])
    ax.set_xticklabels(["−2π", "−π", "0", "π", "2π"])
    ax.set_yticks([0, 0.625, 2.5])
    ax.set_yticklabels(["0", "0.625", "2.5"])
    ax.set_ylim(0, 3.1)
    ax.set_xlabel("Ω (rad/sample)")
    ax.set_ylabel("|X_d(Ω)|")
    fig.tight_layout()
    return fig


# ---------- S7 ----------

def _tri(ax, c, B, color, **kw):
    ax.plot([c - B, c, c + B], [0, 1, 0], color=color, **kw)


def s07_three_cases():
    """T_s * X~(omega) for a triangle of half-width B: omega_s > 2B, = 2B, < 2B (L7 p.16; S7 Example 2)."""
    B = 1.0
    fig, axs = plt.subplots(3, 1, figsize=(9, 8.8))
    for ax, ws, title in zip(axs, (3.0, 2.0, 1.5), ("ωs > 2B: gap between copies",
                                                     "ωs = 2B: copies touch",
                                                     "ωs < 2B: copies overlap and add (aliasing)")):
        ks = range(-4, 5)
        for k in ks:
            _tri(ax, k * ws, B, BLUE if k == 0 else GREY, linestyle="-" if k == 0 else "--", linewidth=2)
        if ws < 2 * B:
            w = np.sort(np.concatenate([[k * ws + d for k in ks for d in (-B, 0, B)], [k * ws + ws / 2 for k in ks]]))
            s = sum(np.clip(1 - np.abs(w - k * ws) / B, 0, None) for k in ks)
            ax.plot(w, s, color=ORANGE, linewidth=2.5, label="sum")
            ax.legend(loc="upper right", frameon=False)
        ax.axhline(0, color=GREY, linewidth=1)
        ax.set_xlim(-3.6, 3.6)
        ax.set_ylim(0, 1.5)
        ax.set_yticks([0, 1])
        ax.set_title(title)
        if ws < 2 * B:
            ax.set_xticks([-ws, 0, B, ws])
            ax.set_xticklabels(["−ωs", "0", "B", "ωs"])
        else:
            ax.set_xticks([-ws, -B, 0, B, ws])
            ax.set_xticklabels(["−ωs", "−B", "0", "B", "ωs"])
    axs[2].set_xlabel("ω (rad/s); vertical axis T_s·X̃(ω), blue = central copy")
    fig.tight_layout()
    return fig


def s07_lpf_sinc():
    """Ideal LPF of gain T_s and cutoff pi/T_s over the spectral copies, and its impulse response sinc(pi t / T_s) (L7 p.17)."""
    fig, axs = plt.subplots(2, 1, figsize=(9, 7))
    ax = axs[0]
    for k in (-1, 0, 1):
        _tri(ax, k * 3.0, 1.0, GREY if k else BLUE)
    ax.plot([-3.6, -1.5, -1.5, 1.5, 1.5, 3.6], [0, 0, 1.25, 1.25, 0, 0], color=ORANGE, linewidth=2.5,
            label="H(ω): gain T_s")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([-3, -1.5, 0, 1.5, 3])
    ax.set_xticklabels(["−ωs", "−ωs/2", "0", "ωs/2", "ωs"])
    ax.set_yticks([])
    ax.set_ylim(0, 1.6)
    ax.set_xlabel("ω (rad/s); cutoff ωs/2 = π/T_s")
    ax.legend(loc="upper right", frameon=False)
    ax = axs[1]
    t = np.linspace(-4.5, 4.5, 721)
    ax.plot(t, np.sinc(t), color=BLUE)  # np.sinc(u) = sin(pi u)/(pi u), i.e. course sinc(pi t / T_s) with u = t/T_s
    m = np.arange(-4, 5)
    ax.plot(m, np.sinc(m), "o", color=ORANGE, markersize=7)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks(m)
    ax.set_xticklabels([str(i).replace("-", "−") for i in m])
    ax.set_yticks([0, 1])
    ax.set_xlabel("t / T_s")
    ax.set_title("h(t) = sinc(πt/T_s): 1 at t = 0, zero at every sampling instant except t = 0")
    fig.tight_layout()
    return fig


def s07_two_tones():
    """cos(2 pi 3 t) and cos(2 pi 7 t) agree at every sample of a 10 samples/s sampler (S7, own example)."""
    t = np.linspace(0, 1, 601)
    ts = np.arange(0, 11) / 10
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(t, np.cos(2 * np.pi * 3 * t), color=BLUE, label="3 Hz")
    ax.plot(t, np.cos(2 * np.pi * 7 * t), color=ORANGE, linestyle="--", linewidth=1.6, label="7 Hz")
    ax.plot(ts, np.cos(2 * np.pi * 3 * ts), "o", color="black", markersize=7, label="samples, fs = 10")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels(["−1", "0", "1"])
    ax.set_ylim(-1.25, 1.75)
    ax.set_xlabel("t (s)")
    ax.legend(loc="upper center", frameon=False, ncol=3)
    fig.tight_layout()
    return fig


def s07_impulse_spectrum():
    """X~(omega) for 3cos(20 pi t) + 2cos(70 pi t) sampled at 50 samples/s, with the reconstruction LPF (S7 Example 1)."""
    imp = {20: 150, 30: 100, 70: 100, 80: 150}
    fig, ax = plt.subplots(figsize=(13, 4.4))
    ax.plot([-100, -50, -50, 50, 50, 100], [0, 0, 175, 175, 0, 0], color=GREY, linestyle="--", linewidth=1.5,
            label="LPF passband |ω| < 50π")
    for f, wt in imp.items():
        for s in (-1, 1):
            c = BLUE if f == 20 or f == 80 else ORANGE
            ax.annotate("", xy=(s * f, wt), xytext=(s * f, 0),
                        arrowprops=dict(arrowstyle="-|>", color=c, linewidth=2, mutation_scale=16))
        ax.text(f + (-1.5 if f == 70 else 1.5), wt + 4, f"{wt}π", color=BLUE if f in (20, 80) else ORANGE,
                ha="right" if f == 70 else "left")
    ax.axhline(0, color=GREY, linewidth=1)
    ticks = [-80, -70, -50, -30, -20, 0, 20, 30, 50, 70, 80]
    ax.set_xticks(ticks)
    ax.set_xticklabels([("−" if v < 0 else "") + (f"{abs(v)}π" if v else "0") for v in ticks], fontsize=14)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-100, 100)
    ax.set_ylim(0, 215)
    ax.set_xlabel("ω (rad/s); blue: from the 10 Hz tone, orange: from the 35 Hz tone")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return fig


# ---------- S8 ----------

def _dt_period(ax, edges, on):
    """Draw one period of an ideal DT magnitude on [-pi, pi] in blue and its 2pi repeats in grey dashes.
    edges: breakpoints in [-pi, pi]; on[i]: gain (0 or 1) between edges[i] and edges[i + 1]."""
    for shift, kw in ((0, dict(color=BLUE)), (-2 * np.pi, dict(color=GREY, linestyle="--", linewidth=1.5)),
                      (2 * np.pi, dict(color=GREY, linestyle="--", linewidth=1.5))):
        xs, ys = [], []
        for a, b, g in zip(edges[:-1], edges[1:], on):
            xs += [a + shift, b + shift]
            ys += [g, g]
        ax.plot(xs, ys, **kw)


def s08_ideal_filters():
    """Ideal low-, high- and band-pass magnitudes: CT over omega, DT over one period [-pi, pi] with 2pi repeats (L9 p.6)."""
    fig, axs = plt.subplots(3, 2, figsize=(12, 8.4))
    wc, w1, w2 = 1.0, 0.8, 1.8
    ct = [([-3, -wc, -wc, wc, wc, 3], [0, 0, 1, 1, 0, 0], [-wc, wc], ["−ωc", "ωc"]),
          ([-3, -wc, -wc, wc, wc, 3], [1, 1, 0, 0, 1, 1], [-wc, wc], ["−ωc", "ωc"]),
          ([-3, -w2, -w2, -w1, -w1, w1, w1, w2, w2, 3], [0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
           [-w2, -w1, w1, w2], ["−ω₂", "−ω₁", "ω₁", "ω₂"])]
    p, c, o1, o2 = np.pi, np.pi / 3, 0.22 * np.pi, 0.62 * np.pi
    dt = [([-p, -c, c, p], [0, 1, 0], [-c, c], ["−Ωc", "Ωc"]),
          ([-p, -c, c, p], [1, 0, 1], [-c, c], ["−Ωc", "Ωc"]),
          ([-p, -o2, -o1, o1, o2, p], [0, 1, 0, 1, 0], [-o2, -o1, o1, o2], ["−Ω₂", "−Ω₁", "Ω₁", "Ω₂"])]
    names = ("Low-pass", "High-pass", "Band-pass")
    for r in range(3):
        ax = axs[r, 0]
        xs, ys, tk, tl = ct[r]
        ax.plot(xs, ys, color=BLUE)
        ax.set_xlim(-3, 3)
        ax.set_xticks(tk)
        ax.set_xticklabels(tl)
        ax.set_title(f"{names[r]}, CT: H(ω)")
        ax = axs[r, 1]
        edges, on, tk, tl = dt[r]
        _dt_period(ax, edges, on)
        ax.axvspan(-p, p, color=GREY, alpha=0.10, linewidth=0)
        ax.set_xlim(-2 * p - 0.3, 2 * p + 0.3)
        ax.set_xticks([-2 * p, -p] + tk + [p, 2 * p])
        ax.set_xticklabels(["−2π", "−π"] + tl + ["π", "2π"])
        ax.set_title(f"{names[r]}, DT: H_d(Ω)")
        for ax in axs[r]:
            ax.axhline(0, color=GREY, linewidth=1)
            ax.set_ylim(-0.1, 1.3)
            ax.set_yticks([0, 1])
    axs[2, 0].set_xlabel("ω (rad/s)")
    axs[2, 1].set_xlabel("Ω (rad/sample); shaded: one period, dashed: repeats")
    fig.tight_layout()
    return fig


def s08_bandpass_tones():
    """Tone magnitudes (coefficients of e^{±jΩn}) after reducing to [-pi, pi], before and after the ideal BP pi/3 < |Ω| < 2pi/3 (S8 Example 2)."""
    tin = {0: 2, np.pi / 6: 0.5, 2 * np.pi / 5: 1, np.pi / 2: 2, 3 * np.pi / 4: 1.5}
    lab = {np.pi / 6: "π/6", 2 * np.pi / 5: "2π/5", np.pi / 2: "π/2", 3 * np.pi / 4: "3π/4"}
    passes = lambda w: np.pi / 3 < abs(w) < 2 * np.pi / 3  # noqa: E731
    fig, axs = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    for ax, title, keep in ((axs[0], "Input x[n], each tone reduced to [−π, π]", False),
                            (axs[1], "Output y[n]", True)):
        a, b = np.pi / 3, 2 * np.pi / 3
        ax.plot([-np.pi, -b, -b, -a, -a, a, a, b, b, np.pi], [0, 0, 2.5, 2.5, 0, 0, 2.5, 2.5, 0, 0],
                color=ORANGE, linestyle="--", linewidth=1.5, label="passband of H_d")
        for w, v in tin.items():
            if keep and not passes(w):
                continue
            ws = [w] if w == 0 else [-w, w]
            stem(ax, np.array(ws), np.full(len(ws), v), color=BLUE)
            if w in lab:
                ax.text(w, v + 0.12, lab[w], ha="center", color=BLUE)
        ax.set_ylim(0, 3.1)
        ax.set_yticks([0, 0.5, 1, 1.5, 2])
        ax.set_title(title)
        ax.legend(loc="upper right", frameon=False)
    axs[1].set_xticks([-np.pi, -2 * np.pi / 3, -np.pi / 3, 0, np.pi / 3, 2 * np.pi / 3, np.pi])
    axs[1].set_xticklabels(["−π", "−2π/3", "−π/3", "0", "π/3", "2π/3", "π"])
    axs[1].set_xlim(-np.pi - 0.15, np.pi + 0.15)
    axs[1].set_xlabel("Ω (rad/sample); stem height: size of each complex-exponential coefficient")
    fig.tight_layout()
    return fig


# ---------- S9 ----------

def s09_pole_zero():
    """s-plane of H(s) = (s + 3)/(s^2 + 2s + 10): zero at -3, poles -1 ± 3j, ROC Re(s) > -1 shaded (S9 Example 2)."""
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.axvspan(-1, 2.5, color=BLUE, alpha=0.12, linewidth=0)
    ax.axvline(-1, color=BLUE, linestyle="--", linewidth=1.5)
    ax.axhline(0, color=GREY, linewidth=1)
    ax.axvline(0, color=GREY, linewidth=1)
    ax.plot([-1, -1], [3, -3], "x", color=ORANGE, markersize=14, markeredgewidth=3)
    ax.plot([-3], [0], "o", color=BLUE, markersize=12, markerfacecolor="white", markeredgewidth=2.5)
    ax.text(-0.85, 3.15, "pole −1 + 3j", color=ORANGE)
    ax.text(-0.85, -3.55, "pole −1 − 3j", color=ORANGE)
    ax.text(-3.4, 0.35, "zero −3", color=BLUE)
    ax.text(0.3, 1.2, "ROC\nRe(s) > −1", color=BLUE)
    ax.set_xlim(-4, 2.5)
    ax.set_ylim(-4.2, 4.2)
    ax.set_xticks([-4, -3, -2, -1, 0, 1, 2])
    ax.set_xticklabels(["−4", "−3", "−2", "−1", "0", "1", "2"])
    ax.set_yticks([-3, 0, 3])
    ax.set_yticklabels(["−3", "0", "3"])
    ax.set_xlabel("Re(s) = σ")
    ax.set_ylabel("Im(s)")
    fig.tight_layout()
    return fig


def s09_ode_response():
    """y = y_zi + y_zs for y'' + 5y' + 4y = 8u(t), y(0-) = 1, y'(0-) = -2 (S9 Example 5)."""
    t = np.linspace(0, 5, 201)
    yzi = 2 / 3 * np.exp(-t) + 1 / 3 * np.exp(-4 * t)
    yzs = 2 - 8 / 3 * np.exp(-t) + 2 / 3 * np.exp(-4 * t)
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.plot(t, yzi, color=GREY, linestyle="--", label="y_zi (initial state only)")
    ax.plot(t, yzs, color=ORANGE, linestyle=":", linewidth=2.5, label="y_zs (input only)")
    ax.plot(t, yzi + yzs, color=BLUE, label="y = y_zi + y_zs")
    ax.axhline(2, color=GREY, linewidth=1, linestyle="-.")
    ax.axhline(0, color=GREY, linewidth=1)
    ax.set_xlim(0, 5)
    ax.set_ylim(-0.1, 2.3)
    ax.set_yticks([0, 0.5, 1, 1.5, 2])
    ax.set_xlabel("t (s)")
    ax.legend(loc="center right", frameon=False)
    fig.tight_layout()
    return fig


# ---------- N2 ----------

def n02_traffic_intensity():
    """Average queueing delay against traffic intensity La/R: shape only (L01 p.42 gives no formula).
    Drawn as I/(1 - I) in units of L/R, the M/M/1 average wait, purely to show the blow-up near 1."""
    i = np.linspace(0, 0.95, 191)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.plot(i, i / (1 - i), color=BLUE)
    ax.axvline(1, color=GREY, linestyle="--", linewidth=1.5)
    ax.text(1.03, 10, "La/R > 1:\nqueue grows\nwithout bound", ha="left", va="center", color=GREY)
    ax.set_xlim(0, 1.35)
    ax.set_ylim(0, 20)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_yticks([0, 5, 10, 15, 20])
    ax.set_xlabel("traffic intensity La/R")
    ax.set_ylabel("avg. queueing delay (× L/R)")
    fig.tight_layout()
    return fig


# ---------- N5 ----------

def n05_distribution_time():
    """Minimum distribution time vs N, client-server vs P2P (L02 pp.76-78), with
    F = 900 Mbit, u_s = 30 Mb/s, d_min = 12 Mb/s, u = 2.5 Mb/s (page's own example)."""
    F, us, d, u = 900, 30, 12, 2.5
    n = np.arange(1, 31)
    cs = np.maximum(n * F / us, F / d)
    p2p = np.maximum.reduce([np.full(n.shape, F / us), np.full(n.shape, F / d), n * F / (us + n * u)])
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(n, cs, "o-", color=ORANGE, markersize=4, label="client-server")
    ax.plot(n, p2p, "s-", color=BLUE, markersize=4, label="P2P")
    ax.axhline(F / u, color=GREY, linestyle="--", linewidth=1.5)
    ax.text(30, F / u + 15, "F/u = 360 s", ha="right", va="bottom", color=GREY)
    ax.set_xlim(0, 31)
    ax.set_ylim(0, 950)
    ax.set_xlabel("number of peers N")
    ax.set_ylabel("min. distribution time (s)")
    ax.legend(loc="upper left", frameon=False)
    fig.tight_layout()
    return fig


def n05_playout_buffer():
    """Cumulative chunks sent (CBR), received (variable delay) and played out (CBR after a
    playout delay), redrawn after L02 p.86 with the page's own times."""
    sent = np.arange(6.0)
    recv = np.array([1.2, 1.9, 3.6, 4.0, 4.3, 6.4])
    play = 2.0 + np.arange(6.0)

    def stairs(ax, t, color, label, ls="-"):
        ax.step(np.r_[t[0], t, t[-1] + 0.8], np.r_[0, np.arange(1, 7), 6], where="post", color=color, label=label, linestyle=ls)

    fig, ax = plt.subplots(figsize=(8, 4.8))
    stairs(ax, sent, GREY, "sent by server", "--")
    stairs(ax, recv, ORANGE, "received by client")
    stairs(ax, play, BLUE, "played out")
    ax.axvline(4.5, color=GREY, linestyle=":", linewidth=1.5)
    ax.annotate("", xy=(4.5, 3), xytext=(4.5, 5), arrowprops=dict(arrowstyle="<->", color="black"))
    ax.text(4.6, 4, "buffer:\n2 chunks", va="center")
    ax.set_xlim(0, 8.2)
    ax.set_ylim(0, 6.6)
    ax.set_yticks(range(7))
    ax.set_xlabel("time (s)")
    ax.set_ylabel("cumulative chunks")
    ax.legend(loc="upper left", frameon=False)
    fig.tight_layout()
    return fig


# ---------- N8 ----------

def n08_rtt_ewma():
    """SampleRTT, EstimatedRTT and TimeoutInterval (L08 pp.67-68) for a made-up series of 60 samples,
    alpha = 0.125, beta = 0.25, starting from EstimatedRTT = 120 ms and DevRTT = 10 ms."""
    rng = np.random.default_rng(316)
    s = 120 + rng.normal(0, 8, 60)
    s[[14, 31, 32, 47]] += [70, 55, 40, 85]  # a few delay spikes
    s[36:44] += 25  # a stretch of extra queueing
    est, dev = [120.0], [10.0]
    for x in s:
        est.append(0.875 * est[-1] + 0.125 * x)
        dev.append(0.75 * dev[-1] + 0.25 * abs(x - est[-1]))
    est, dev = np.array(est[1:]), np.array(dev[1:])
    k = np.arange(1, 61)
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.plot(k, s, "o-", color=GREY, markersize=4, linewidth=1, label="SampleRTT")
    ax.plot(k, est, color=BLUE, label="EstimatedRTT")
    ax.plot(k, est + 4 * dev, "--", color=ORANGE, label="TimeoutInterval")
    ax.set_xlim(0, 61)
    ax.set_ylim(90, 260)
    ax.set_xlabel("sample number")
    ax.set_ylabel("time (ms)")
    ax.legend(loc="upper left", frameon=False, ncol=3)
    fig.tight_layout()
    return fig


# ---------- N9 ----------

def n09_aimd():
    """AIMD sawtooth (L08 p.94): +1 MSS per RTT, halve on each loss; made-up loss points."""
    t, w = [0], [10]
    for peak in (18, 16, 21, 17, 20):
        t.append(t[-1] + peak - w[-1])
        w.append(peak)
        t.append(t[-1])
        w.append(peak / 2)
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.plot(t, w, color=BLUE)
    ax.annotate("+1 MSS per RTT", xy=(4, 14), xytext=(1, 21), arrowprops=dict(arrowstyle="->", color="black"))
    ax.annotate("loss: halve", xy=(t[3], 9), xytext=(t[3] + 2, 4.5), arrowprops=dict(arrowstyle="->", color=ORANGE), color=ORANGE)
    ax.set_xlim(0, t[-1] + 1)
    ax.set_ylim(0, 24)
    ax.set_xlabel("time (RTTs)")
    ax.set_ylabel("cwnd (MSS)")
    fig.tight_layout()
    return fig


def n09_cwnd_rounds():
    """cwnd per transmission round (L08 pp.95, 97-98) with this page's numbers: ssthresh 16, loss detected
    after round 9 (cwnd 20). Reno on 3 dup ACKs: ssthresh = 10, cwnd = 10; timeout/Tahoe: cwnd = 1."""
    pre = [1, 2, 4, 8, 16, 17, 18, 19, 20]
    reno = [10, 11, 12, 13, 14, 15]
    tahoe = [1, 2, 4, 8, 10, 11]
    r = np.arange(1, 10)
    post = np.arange(10, 16)
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.plot([0.5, 9.5], [16, 16], "--", color=GREY, linewidth=1.5)
    ax.text(0.6, 16.4, "ssthresh = 16", color=GREY, va="bottom")
    ax.plot([9.5, 15.5], [10, 10], "--", color=GREY, linewidth=1.5)
    ax.annotate("new ssthresh = 10", xy=(15, 9.8), xytext=(15.4, 2.2), ha="right", va="center", color=GREY,
                arrowprops=dict(arrowstyle="->", color=GREY))
    ax.plot(r, pre, "o-", color="black", markersize=5)
    ax.plot(np.r_[9, post], [20] + reno, "s-", color=BLUE, markersize=5, label="Reno, 3 dup ACKs")
    ax.plot(np.r_[9, post], [20] + tahoe, "^-", color=ORANGE, markersize=6, label="timeout (or Tahoe)")
    ax.plot(9, 20, "x", color=ORANGE, markersize=14, markeredgewidth=3)
    ax.text(9, 21, "loss", ha="center", va="bottom", color=ORANGE)
    ax.set_xticks(range(1, 16))
    ax.set_yticks(range(0, 24, 4))
    ax.set_xlim(0.5, 15.5)
    ax.set_ylim(0, 23)
    ax.set_xlabel("transmission round")
    ax.set_ylabel("cwnd (MSS)")
    ax.legend(loc="upper left", frameon=False)
    fig.tight_layout()
    return fig


FIGURES = {
    "s01-ct-dt-grid": s01_ct_dt_grid,
    "s01-pulse-train": s01_pulse_train,
    "s02-landmarks": s02_landmarks,
    "s02-steps": s02_steps,
    "s02-impulse": s02_impulse,
    "s03-flip-shift": s03_flip_shift,
    "s03-rect-cases": s03_rect_cases,
    "s03-pulse-exp": s03_pulse_exp,
    "s03-periodic": s03_periodic,
    "s04-partial-sums": s04_partial_sums,
    "s04-line-spectrum": s04_line_spectrum,
    "s05-mag-phase": s05_mag_phase,
    "s05-modulation": s05_modulation,
    "s05-periodic-ft": s05_periodic_ft,
    "s06-ops": s06_ops,
    "s06-conv": s06_conv,
    "s06-dtft-mag": s06_dtft_mag,
    "s07-three-cases": s07_three_cases,
    "s07-lpf-sinc": s07_lpf_sinc,
    "s07-two-tones": s07_two_tones,
    "s07-impulse-spectrum": s07_impulse_spectrum,
    "s08-ideal-filters": s08_ideal_filters,
    "s08-bandpass-tones": s08_bandpass_tones,
    "s09-pole-zero": s09_pole_zero,
    "s09-ode-response": s09_ode_response,
    "n02-traffic-intensity": n02_traffic_intensity,
    "n05-distribution-time": n05_distribution_time,
    "n05-playout-buffer": n05_playout_buffer,
    "n08-rtt-ewma": n08_rtt_ewma,
    "n09-aimd": n09_aimd,
    "n09-cwnd-rounds": n09_cwnd_rounds,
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
