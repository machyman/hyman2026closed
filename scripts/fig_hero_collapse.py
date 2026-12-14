#!/usr/bin/env python3
"""Figure 1 [fig:hero], panel (b) (S38 version): the data collapse K * (pi_d(N)/pi(N) - P_d(eta)) onto Phi_d(eta), d = 1 and d = 9,
from exact counts at N = eta * 10^K for K = 6, 9, 12, 18, at integer eta = 1..9 (filled markers) and at the
off-grid eta = 1.5, ..., 9.5 (open markers). It replaces the v1_15_0 panel (digit 1, integer eta only) and the
collapse panels (b), (c) of the former verification figure (fig_sawtooth_exact.py, now a legacy record).

Inputs: exact_counts.json (pi(d * 10^k), k <= 18) and offgrid_counts.json (pi at the off-grid cutoffs,
offgrid_counts.py). Closed forms of Theorem 2.1 [thm:prime_main] with c_d = (10/9 - A_d / ln 10) / 9.

Usage: python3 -I fig_hero_collapse.py EXACT.json OFFGRID.json OUT.pdf OUT.json
"""
import json
import math
import sys
from fractions import Fraction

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
    "axes.titlesize": 8, "legend.fontsize": 6.5, "xtick.labelsize": 7, "ytick.labelsize": 7,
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


def prop(pi, d, N, K):
    """pi_d(N)/pi(N) for 10^K <= N < 10^(K+1); digit-interval ends are composite for k >= 1."""
    tot = 1 if d in (2, 3, 5, 7) else 0
    for k in range(1, K + 1):
        lo, hi = d * 10 ** k, (d + 1) * 10 ** k
        if lo >= N:
            break
        tot += pi[min(hi, N)] - pi[lo]
    return Fraction(tot, pi[N])


def main():
    exact_path, off_path, pdf_path, json_path = sys.argv[1:5]
    pi = {int(k): int(v) for k, v in json.load(open(exact_path))["pi"].items()}
    pi.update({int(k): int(v) for k, v in json.load(open(off_path))["pi"].items()})
    grids = {"integer": [Fraction(m) for m in range(1, 10)],
             "half": [Fraction(2 * m + 1, 2) for m in range(1, 9)]}
    pts, stats = {}, {}
    for K in KS:
        for name, etas in grids.items():
            for eta in etas:
                N = int(eta * 10 ** K)
                for d in (1, 9):
                    ex = float(prop(pi, d, N, K))
                    P, Phi = P_Phi(d, float(eta))
                    pts[f"{K},{float(eta)},{d}"] = {"exact": ex, "P": P, "Phi": Phi, "scaled": K * (ex - P),
                                                    "gap_two_scale": ex - P - Phi / K, "gap_limit": ex - P}
            g2 = max(abs(pts[f"{K},{float(e)},{d}"]["gap_two_scale"]) for e in etas for d in (1, 9))
            g1 = max(abs(pts[f"{K},{float(e)},{d}"]["gap_limit"]) for e in etas for d in (1, 9))
            stats[f"{K},{name}"] = {"max_gap_two_scale": g2, "K2_gap": K * K * g2, "max_gap_limit": g1,
                                    "K_gap_limit": K * g1}
            print(f"K={K:2d} {name:7s}: max|exact - two-scale| = {g2:.2e} (K^2 x = {K * K * g2:.3f}); "
                  f"max|exact - P| = {g1:.2e} (K x = {K * g1:.3f})")
    json.dump({"points": pts, "stats": stats, "Ks": KS}, open(json_path, "w"), indent=1)

    xs = [1 + i * 0.005 for i in range(1801)]
    fig, axes = plt.subplots(2, 1, figsize=(2.95, 2.75), sharex=True)
    for ax, d in zip(axes, (1, 9)):
        ax.plot(xs, [P_Phi(d, e)[1] for e in xs], color=INK, linewidth=1.0)
        for K in KS:
            for name, etas in grids.items():
                ax.plot([float(e) for e in etas], [pts[f"{K},{float(e)},{d}"]["scaled"] for e in etas],
                        linestyle="none", marker=MARK[K], markersize=3.2,
                        color=RAMP[K] if name == "integer" else "white", markeredgecolor=RAMP[K],
                        markeredgewidth=0.4 if name == "integer" else 0.8,
                        label=rf"$K = {K}$" if (name == "integer" and d == 1) else None)
        ax.set_ylabel(rf"$K(\pi_{d}/\pi - F_{d})$")
        ax.text(0.35, 0.25 if d == 1 else 0.58, rf"$d = {d}$; line: $\Phi_{d}(\eta)$",
                transform=ax.transAxes, fontsize=7, color=INK, va="center")
        ax.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.set_xlim(0.8, 10.2)
    axes[0].set_title(r"(b) Exact counts at $N = \eta\cdot 10^K$", fontweight="bold")
    h, lab = axes[0].get_legend_handles_labels()
    axes[1].legend(h, lab, frameon=False, loc="lower center", bbox_to_anchor=(0.55, 0.0), handlelength=1.0, ncol=4,
                   columnspacing=0.6, handletextpad=0.3)
    axes[1].set_xlabel(r"$\eta = N/10^K$ (filled: integer; open: half-integer)")
    axes[1].set_xticks([1, 2, 4, 6, 8, 10])
    fig.tight_layout(h_pad=0.3)
    fig.savefig(pdf_path, metadata={"CreationDate": None})
    print("wrote", pdf_path)


if __name__ == "__main__":
    main()
