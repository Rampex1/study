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

def _rect(t, a, b, A):
    return np.where((t >= a) & (t < b), A, 0.0)


def s03_flip_shift():
    """Reverse and shift h, then overlap with x: x = 3 on [1, 3], h = e^{-2t}u(t), shown at t = 2 (S3 Example 2)."""
    tau = np.linspace(-4, 5, 1801)
    x = _rect(tau, 1, 3, 3)
    hh = lambda s: np.where(s >= 0, np.exp(-2 * s), 0.0)  # noqa: E731
    t0 = 2
    fig, axs = plt.subplots(3, 1, figsize=(9, 8.5), sharex=True)
    axs[0].plot(tau, x, color=BLUE, label="x(τ)")
    axs[0].plot(tau, hh(tau), color=ORANGE, label="h(τ)")
    axs[0].set_title("1. Same waveforms, axis renamed to τ")
    axs[1].plot(tau, hh(-tau), color=ORANGE, label="h(−τ)")
    axs[1].set_title("2. Reverse about τ = 0")
    axs[2].plot(tau, x, color=BLUE, label="x(τ)")
    axs[2].plot(tau, hh(t0 - tau), color=ORANGE, linestyle="--", label="h(2 − τ)")
    axs[2].fill_between(tau, x * hh(t0 - tau), color=BLUE, alpha=0.25, label="x(τ)h(2 − τ)")
    axs[2].set_title("3. Shift right by t = 2, multiply, integrate")
    for ax in axs:
        ax.axhline(0, color=GREY, linewidth=1)
        ax.axvline(0, color=GREY, linewidth=1)
        ax.set_yticks([0, 1, 3])
        ax.set_ylim(-0.2, 3.6)
        ax.legend(loc="upper left", frameon=False)
    axs[2].set_xticks([0, 1, 2, 3])
    axs[2].set_xlabel("τ")
    fig.tight_layout()
    return fig


def s03_rect_cases():
    """x = 2 on [-1, 2], h = 3 on [1, 3]: five overlap cases and the trapezoid output (S3 Example 1)."""
    tau = np.linspace(-6, 6, 2401)
    x = _rect(tau, -1, 2, 2)
    cases = [(-0.5, "t ≤ 0"), (1, "0 < t < 2"), (2.5, "2 ≤ t ≤ 3"), (4, "3 < t < 5"), (5.5, "t ≥ 5")]
    fig, axs = plt.subplots(3, 2, figsize=(11, 9.5))
    for ax, (t, label) in zip(axs.flat, cases):
        hs = _rect(tau, t - 3, t - 1, 3)
        ax.plot(tau, x, color=BLUE)
        ax.plot(tau, hs, color=ORANGE, linestyle="--")
        ax.fill_between(tau, np.minimum(x, hs) * (x > 0) * (hs > 0), color=BLUE, alpha=0.25)
        ax.axhline(0, color=GREY, linewidth=1)
        ax.set_xlim(-5, 5)
        ax.set_ylim(-0.2, 3.8)
        ax.set_xticks([-1, 2])
        ax.set_xticklabels(["−1", "2"])
        ax.set_yticks([0, 2, 3])
        ax.set_title(f"{label}  (t = {t:g})".replace("-", "−"))
    ax = axs[2, 1]
    t = np.linspace(-1.5, 6.5, 801)
    y = np.interp(t, [0, 2, 3, 5], [0, 12, 12, 0], left=0, right=0)
    ax.plot(t, y, color=BLUE)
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
