#!/usr/bin/env python3
"""S25: registered generator for SI Figure 2 [SI:fig:esm_sawtooth] (Pd_sawtooth.pdf; main Figure 2 until v1_18_0), replacing the unregistered asset.

F_d(eta) = (1 + 9*1(d < m) + 9 f*1(d = m)) / (9 eta), m = floor(eta), f = eta - m (Theorem 2.1 [thm:prime_main], Eq. (3) [eq:Pd]),
for d = 1..9 on [1, 10]. Digits 1, 5, 9 are highlighted with categorical slots 1-3 of the dataviz reference
palette and differ by dash; the other six are thin gray. No data input.

Usage: python3 fig_Pd_sawtooth.py OUT.pdf
"""
import math
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

S = {1: ("#257de0", "-"), 5: ("#f47230", "--"), 9: ("#00b894", "-.")}
INK, INK2, GRID, OTHER = "#191919", "#666666", "#e4e3df", "#b8b7b2"

plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9,
    "legend.fontsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.edgecolor": INK2,
    "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK,
    "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def P(d, eta):
    m = min(math.floor(eta), 9)
    f = eta - m
    return (1 + 9 * (d < m) + 9 * f * (d == m)) / (9 * eta)


def main():
    out = sys.argv[1]
    etas = [1 + i * 0.005 for i in range(1801)]
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    for d in range(1, 10):
        if d in S:
            continue
        ax.plot(etas, [P(d, e) for e in etas], color=OTHER, linewidth=0.8,
                label="other digits" if d == 2 else None)
    for d, (col, ls) in S.items():
        ax.plot(etas, [P(d, e) for e in etas], color=col, linestyle=ls, linewidth=1.8, label=rf"$d = {d}$")
    ax.axhline(1 / 9, color=INK2, linewidth=0.6, linestyle=":")
    ax.annotate(r"$F_1(2) = 5/9$", xy=(2, 5 / 9), xytext=(2.6, 0.5), fontsize=8, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, linewidth=0.6))
    ax.text(10.1, 1 / 9, r"$1/9$", va="center", fontsize=8, color=INK2)
    ax.set_xlim(1, 10)
    ax.set_ylim(0, 0.58)
    ax.set_xticks(range(1, 11))
    ax.set_xlabel(r"significand $\eta = N/10^K$")
    ax.set_ylabel(r"$F_d(\eta)$")
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper right")
    fig.savefig(out, metadata={"CreationDate": None})


if __name__ == "__main__":
    main()
