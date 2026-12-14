#!/usr/bin/env python3
"""Figure 5 [fig:ll_constants] (since v1_14_0, S34): the Luque-Lacasa constants. Replaces Figure C of make_figs_s33.py.

Left (primes): method-of-moments a(K) from exact counts (points; open markers at K = 4, 5) and from the
li-model (line), converging to 1 - kappa (dashed); band = Luque-Lacasa 2009 published value 1.1 +- 0.1
(eq. (3.2) of Proc. R. Soc. A 465, 2197; the arXiv preprint gave 1.10 +- 0.05). Changed in v1_14_1.
Right (zeta zeros): a(K) from the smooth zero count (line, K >= 4) and from actual zeros counted with
mpmath.nzeros for 3 <= K <= 7 (points, ll_fits_s34.json), converging to 1 + ln 2pi - kappa (dashed);
band = 2.92 +- 0.05.

Palette and style as make_figs_s33.py (dataviz reference slots 1-2, validated light mode).
Usage: python3 -I make_fig_ll_s34.py LL.json FITS.json OUTDIR
"""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullLocator, ScalarFormatter  # noqa: E402

S1, S2 = "#2a78d6", "#eb6834"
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


def main():
    ll = json.load(open(sys.argv[1]))
    fits = json.load(open(sys.argv[2]))
    outdir = sys.argv[3]
    a_p, a_z = float(ll["a_p"]), float(ll["a_zeta"])
    pm = {int(k): v for k, v in ll["prime_model_a_K"].items()}
    pe = {int(k): v for k, v in ll["prime_exact_a_K"].items() if int(k) >= 6}
    pe_low = {int(k): v for k, v in ll["prime_exact_a_K"].items() if int(k) in (4, 5)}
    zm = {int(k): v for k, v in ll["zero_a_K"].items() if int(k) >= 4}
    za = {int(k): v["a_K"] for k, v in fits["zero_actual"].items() if int(k) >= 3}
    os.makedirs(outdir, exist_ok=True)  # S35: create OUTDIR if absent (MREPR round 6, I13)

    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.8))
    for ax, ticks in zip(axes, ([4, 6, 10, 20, 50, 100, 200, 400], [3, 4, 6, 10, 20, 40])):
        style(ax)
        ax.set_xscale("log")
        ax.xaxis.set_major_locator(FixedLocator(ticks))
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xlabel(r"$K$")

    ax = axes[0]
    ax.axhspan(1.0, 1.2, color=BAND, alpha=0.7, linewidth=0, label=r"Luque–Lacasa $1.1 \pm 0.1$")
    ax.axhline(a_p, color=S2, linestyle="--", label=rf"$1-\Xi = {a_p:.4f}$")
    ks = sorted(pm)
    ax.plot(ks, [pm[k] for k in ks], color=S1, label="li-model")
    ks = sorted(pe)
    ax.plot(ks, [pe[k] for k in ks], linestyle="none", marker="o", markersize=3.5, color=INK, label="exact counts")
    ks = sorted(pe_low)
    ax.plot(ks, [pe_low[k] for k in ks], linestyle="none", marker="o", markersize=3.5, markerfacecolor="none",
            color=INK, label=r"exact counts, $K = 4, 5$")
    ax.set_title("primes", color=INK)
    ax.set_ylabel(r"$a(K)$")
    ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.9, loc="lower right")

    ax = axes[1]
    ax.axhspan(2.87, 2.97, color=BAND, alpha=0.7, linewidth=0, label=r"Luque–Lacasa $2.92 \pm 0.05$")
    ax.axhline(a_z, color=S2, linestyle="--", label=rf"$1+\ln 2\pi-\Xi = {a_z:.4f}$")
    ks = sorted(zm)
    ax.plot(ks, [zm[k] for k in ks], color=S1, label="smooth zero count")
    ks = sorted(za)
    ax.plot(ks, [za[k] for k in ks], linestyle="none", marker="o", markersize=3.5, color=INK, label="actual zeros")
    ax.set_title(r"zeros of $\zeta$", color=INK)
    ax.set_ylim(2.86, 3.0)
    ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.9, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig_ll_constants.pdf"))
    fig.savefig(os.path.join(outdir, "fig_ll_constants_preview.png"), dpi=150)
    plt.close(fig)
    print("wrote fig_ll_constants.pdf to", outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
