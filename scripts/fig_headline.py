#!/usr/bin/env python3
"""S59 (R-45, candidate): headline figure. For each digit d, a bar of Benford's probability minus the uniform one,
Delta_d^B = log10(1 + 1/d) - 1/9, and the normalized endpoint coefficients t_n = c_d^(n) (ln 10)^n / n! at n = 2, 5, 20, 80,
which converge onto the bar tops (main Corollary cor:divergence). Reads the deposited data only; computes nothing new.

Usage: python3 fig_headline.py coeff_asymptotics.json OUT.pdf
"""
import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

src, out = sys.argv[1:3]
data = json.load(open(src))
digits = list(range(1, 10))
sigma = [data[str(d)]["sigma"] for d in digits]
NS = [(2, "o", "#bdd7e7"), (5, "s", "#6baed6"), (20, "D", "#3182bd"), (80, "^", "#08519c")]

INK, INK2 = "#191919", "#666666"  # house style of scripts/fig_divergence.py
plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9,
    "legend.fontsize": 7.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.edgecolor": INK2, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "axes.labelcolor": INK, "savefig.bbox": "tight", "pdf.fonttype": 42,
})
fig, ax = plt.subplots(figsize=(4.8, 3.0))
ax.bar(digits, sigma, width=0.62, color="#f0f0f0", edgecolor="#636363", linewidth=0.8, zorder=1,
       label=r"$\Delta_d^{\mathrm{B}} = \log_{10}(1+1/d) - 1/9$")
offsets = [-0.21, -0.07, 0.07, 0.21]
for (n, mk, col), dx in zip(NS, offsets):
    ax.plot([d + dx for d in digits], [data[str(d)]["t"][str(n)] for d in digits], linestyle="none", marker=mk,
            markersize=4.2, color=col, markeredgecolor="#08306b", markeredgewidth=0.4, zorder=3,
            label=rf"$n = {n}$")
ax.axhline(0, color="black", linewidth=0.6, zorder=2)
ax.set_xticks(digits)
ax.set_xlabel(r"leading digit $d$")
ax.set_ylabel(r"$t_n = c_d^{(n)}(\ln 10)^n/n!$")
ax.legend(loc="upper right", frameon=False, handletextpad=0.3, borderaxespad=0.2)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig(out, metadata={"CreationDate": None})
print("ok", out, "max |t_80 - sigma| =", max(abs(data[str(d)]["t"]["80"] - data[str(d)]["sigma"]) for d in digits))
