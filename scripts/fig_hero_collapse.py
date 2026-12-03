#!/usr/bin/env python3
"""Figure 1(b) of v1_15_0 (S35, MREPR round 6 I08): the data collapse K * (pi_1(N)/pi(N) - P_1(eta)) onto the
closed form Phi_1(eta), from exact counts at N = m * 10^K, m = 1..9, K = 6, 9, 12, 18.
It replaces the schematic GBL panel of v1_14_2. The same data appear in panel (b) of the verification figure,
whose script is fig_sawtooth_exact.py; the closed forms below are copied from that script (Theorem 2.1).

Usage: python3 -I fig_hero_collapse.py EXACT.json OUT.pdf
"""
import json
import math
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

LN10 = math.log(10)
A = {d: (d + 1) * math.log(d + 1) - d * math.log(d) for d in range(1, 10)}
C = {d: (10 / 9 - A[d] / LN10) / 9 for d in range(1, 10)}
KS = (6, 9, 12, 18)
RAMP = {6: "#84b9f3", 9: "#338ced", 12: "#1b64be", 18: "#0f4a96"}
MARK = {6: "o", 9: "s", 12: "^", 18: "D"}
INK, INK2, GRID = "#191919", "#666666", "#e4e3df"
plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 8, "axes.labelsize": 8,
    "axes.titlesize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.edgecolor": INK2, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "axes.labelcolor": INK, "lines.linewidth": 1.2, "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def P_Phi(d, eta):
    m = math.floor(eta)
    if m >= 10:
        m, eta = 9, 10 - 1e-12
    f = eta - m
    g = (1.0 if d < m else 0.0) + (f if d == m else 0.0)
    B = eta * math.log(eta) - m * math.log(m)
    h = ((1 - A[d]) if d < m else 0.0) + ((f - B) if d == m else 0.0)
    D = 1 / 9 + g
    E = 1 / 9 + C[d] * LN10 + h
    P = D / eta
    return P, P / LN10 * (E / D - (1 - math.log(eta)))


def prop1(pi, m, K):
    N = m * 10 ** K
    tot = 0
    for k in range(1, K + 1):
        lo, hi = 10 ** k, 2 * 10 ** k
        if lo >= N:
            break
        tot += pi[min(hi, N)] - pi[lo]
    return tot / pi[N]


def main():
    exact_path, pdf_path = sys.argv[1:3]
    pi = {int(k): int(v) for k, v in json.load(open(exact_path))["pi"].items()}
    etas = [1 + i * 0.01 for i in range(901)]
    fig, ax = plt.subplots(figsize=(2.95, 2.45))
    ax.plot(etas, [P_Phi(1, e)[1] for e in etas], color=INK, linewidth=1.2, label=r"$\Phi_1(\eta)$")
    for K in KS:
        ax.plot(range(1, 10), [K * (prop1(pi, m, K) - P_Phi(1, m)[0]) for m in range(1, 10)], linestyle="none",
                marker=MARK[K], markersize=3.5, color=RAMP[K], markeredgecolor="white", markeredgewidth=0.4,
                label=rf"$K = {K}$")
    ax.set_xlabel(r"$\eta = N/10^K$")
    ax.set_ylabel(r"$K\,(\pi_1(N)/\pi(N) - P_1(\eta))$")
    ax.set_title(r"(b) Exact counts at $N = \eta\cdot 10^K$", fontweight="bold")
    ax.set_xlim(0.8, 10.2)
    ax.set_xticks([1, 2, 4, 6, 8, 10])
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower right", handlelength=1.2)
    fig.savefig(pdf_path, metadata={"CreationDate": None})
    print("wrote", pdf_path)


if __name__ == "__main__":
    main()
