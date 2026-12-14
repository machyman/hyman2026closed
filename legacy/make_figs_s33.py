# S33 copy of make_figs_s12.py: Figure C adds the K = 4, 5 exact-count points (open markers). Only fig_ll_constants.pdf is taken from this run.
#!/usr/bin/env python3
"""Figures for v1_2_0 (Session 12).

fig_rh_gap.pdf       sqrt(N) * max_d |pi_d/pi - rho_d| at N = 10^K (exact counts), with the RH bound
                     C (ln N)^2 of Theorem 3.1 [thm:rh], part (ii), on the same (log) axis.
fig_expansion.pdf    K * Delta_d(10^K) for d = 1 and d = 9 (exact counts, K = 3..18), with the 1-, 2-
                     and 3-term truncations of Theorem E1. Two panels, each with its own y-range.
fig_ll_constants.pdf Method-of-moments Luque-Lacasa a(K): primes (exact and li-model) converging to
                     1 - kappa, zeros (smooth count) converging to 1 + ln 2pi - kappa; Luque-Lacasa
                     2009 values shaded.

Palette: categorical slots 1-3 of the dataviz reference palette (#2a78d6, #eb6834, #1baf7a),
validated light-mode (CVD worst adjacent dE 9.2); every series also differs in marker or dash.

Usage: python3 make_figs_s12.py RH.json EXACT.json LL.json OUTDIR
"""
import json
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from asymptotics import rho_coeffs  # noqa: E402

S1, S2, S3 = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID, BAND = "#0b0b0b", "#52514e", "#e4e3df", "#d9d8d3"

plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9,
    "axes.titlesize": 9, "legend.fontsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.edgecolor": INK2, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "axes.labelcolor": INK, "lines.linewidth": 1.4, "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def style(ax):
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def exact_KDelta(exact, d, K):
    piN = exact[str(10 ** K)]
    tot = 1 if d in (2, 3, 5, 7) else 0
    for k in range(1, K):
        tot += exact[str((d + 1) * 10 ** k)] - exact[str(d * 10 ** k)]
    return K * (tot / piN - 1 / 9)


def main() -> int:
    rh = json.load(open(sys.argv[1]))
    exact = json.load(open(sys.argv[2]))["pi"]
    ll = json.load(open(sys.argv[3]))
    outdir = sys.argv[4]
    C = rh["C_stated"]

    # Figure A
    rows = rh["endpoint_gap_vs_bound"]
    Ks = sorted(int(k) for k in rows)
    obs = [rows[str(K)]["gap"] * 10 ** (K / 2) for K in Ks]
    bnd = [C * (K * math.log(10)) ** 2 for K in Ks]
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    style(ax)
    ax.plot(Ks, bnd, color=S2, linestyle="--", label=rf"RH bound ${C}\,(\ln N)^2$")
    ax.plot(Ks, obs, color=S1, marker="o", markersize=4, label=r"exact counts")
    ax.set_yscale("log")
    ax.set_xlabel(r"$K$  ($N = 10^K$)")
    ax.set_ylabel(r"$\sqrt{N}\,\max_d |\pi_d(N)/\pi(N) - \rho_d(N)|$")
    ax.set_xticks(range(4, 19, 2))
    ax.legend(frameon=False, loc="center right")
    fig.savefig(os.path.join(outdir, "fig_rh_gap.pdf"))
    plt.close(fig)

    # Figure B
    c = rho_coeffs(4)
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.8))
    Kx = list(range(3, 19))
    Kf = [3 + 0.1 * i for i in range(151)]
    for ax, d in zip(axes, (1, 9)):
        style(ax)
        c1, c2, c3 = (float(c[d][n]) for n in (1, 2, 3))
        ax.plot(Kf, [c1] * len(Kf), color=S1, linestyle=":", label="1 term")
        ax.plot(Kf, [c1 + c2 / K for K in Kf], color=S2, linestyle="--", label="2 terms")
        ax.plot(Kf, [c1 + c2 / K + c3 / K ** 2 for K in Kf], color=S3, linestyle="-", label="3 terms")
        ax.plot(Kx, [exact_KDelta(exact, d, K) for K in Kx], linestyle="none", marker="o", markersize=3.5,
                color=INK, label="exact counts")
        ax.set_title(rf"$d = {d}$", color=INK)
        ax.set_xlabel(r"$K$")
        ax.set_xticks(range(3, 19, 3))
        ax.set_ylim(*((0.055, 0.080) if d == 1 else (-0.042, -0.029)))
        ax.set_xlim(2.5, 18.5)
    axes[0].set_ylabel(r"$K\,\Delta_d(10^K)$")
    axes[0].legend(frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig_expansion.pdf"))
    plt.close(fig)

    # Figure C
    a_p, a_z = float(ll["a_p"]), float(ll["a_zeta"])
    pm = {int(k): v for k, v in ll["prime_model_a_K"].items()}
    pe = {int(k): v for k, v in ll["prime_exact_a_K"].items() if int(k) >= 6}
    pe_low = {int(k): v for k, v in ll["prime_exact_a_K"].items() if int(k) in (4, 5)}  # S33: R-29 item 6
    zm = {int(k): v for k, v in ll["zero_a_K"].items() if int(k) >= 6}
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.8))
    from matplotlib.ticker import FixedLocator, NullLocator, ScalarFormatter
    for ax, ticks in zip(axes, ([4, 6, 10, 20, 50, 100, 200, 400], [6, 10, 20, 40])):
        style(ax)
        ax.set_xscale("log")
        ax.xaxis.set_major_locator(FixedLocator(ticks))
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xlabel(r"$K$")
    ax = axes[0]
    ax.axhspan(1.05, 1.15, color=BAND, alpha=0.7, linewidth=0, label=r"Luque–Lacasa $1.10 \pm 0.05$")
    ax.axhline(a_p, color=S2, linestyle="--", label=rf"$1-\kappa = {a_p:.4f}$")
    ks = sorted(pm)
    ax.plot(ks, [pm[k] for k in ks], color=S1, label=r"li-model")
    ks = sorted(pe)
    ax.plot(ks, [pe[k] for k in ks], linestyle="none", marker="o", markersize=3.5, color=INK, label="exact counts")
    ks = sorted(pe_low)
    ax.plot(ks, [pe_low[k] for k in ks], linestyle="none", marker="o", markersize=3.5, markerfacecolor="none",
            color=INK, label=r"exact counts, $K = 4, 5$")
    ax.set_title("primes", color=INK)
    ax.set_ylabel(r"$a(K) = \ln N - 1/\hat\alpha_{\mathrm{LL}}$")
    ax.legend(frameon=False, loc="lower right")
    ax = axes[1]
    ax.axhspan(2.87, 2.97, color=BAND, alpha=0.7, linewidth=0, label=r"Luque–Lacasa $2.92 \pm 0.05$")
    ax.axhline(a_z, color=S2, linestyle="--", label=rf"$1+\ln 2\pi-\kappa = {a_z:.4f}$")
    ks = sorted(zm)
    ax.plot(ks, [zm[k] for k in ks], color=S1, label=r"smooth zero count")
    ax.set_title(r"zeros of $\zeta$", color=INK)
    ax.set_ylim(2.86, 3.0)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig_ll_constants.pdf"))
    plt.close(fig)
    print("wrote fig_rh_gap.pdf, fig_expansion.pdf, fig_ll_constants.pdf to", outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
