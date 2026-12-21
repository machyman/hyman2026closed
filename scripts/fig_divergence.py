#!/usr/bin/env python3
"""fig_divergence.py -- the divergence law (main Figure, S38).

(a) t_n = c_d^(n) (ln 10)^n / n! against n for d = 1, 5, 9 at decade cutoffs, with the limits
    Delta_d^B = log10(1 + 1/d) - 1/9 (Benford minus uniform), from the Gamma-moment recursion.
(b) |r_1(10^K) - sum_{m<n} c_1^(m) K^-m| against the number n of terms, K = 6, 10, 14, with the
    arithmetic part |G_1(10^K)| = |pi_1/pi - r_1| from exact counts as a horizontal line.
    Guides (S42; S44 notation): the asymptotic scale |cal D_1| lambda/N of the truncation error (dash-dot), the truncation point
    n = floor(l K) (hollow marker), and the least term min_n |c_1^(n) K^-n| at its index (cross).
(c) S47: the strength tau_d(eta) = log10(1 + 1/d) - F_d(eta) against the cutoff phase eta for the nine digits,
    with its two zeros per digit in closed form (verified by zero_phases.py).

Usage: python3 -I fig_divergence.py EXACT.json OUT.pdf OUT.json
"""
import json
import math
import sys

import matplotlib
import mpmath as mp

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

mp.mp.dps = 50
D1 = mp.mpf("-0.816830658512957770")   # D(1_[1,2), 1) of SI Proposition A.26 [SI:prop:esm_D], from d_constant.py
L = mp.log(10)
NMAX = 60
KS = (6, 10, 14)
DIG = {1: ("#0000b3", "o"), 5: ("#008000", "s"), 9: ("#b30000", "^")}
RAMP = {6: "#84b9f3", 10: "#338ced", 14: "#0f4a96"}
KMARK = {6: "o", 10: "s", 14: "D"}
INK, INK2, GRID, GREY = "#191919", "#666666", "#e4e3df", "#a8a8a8"
plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9,
    "axes.titlesize": 9, "legend.fontsize": 7.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.edgecolor": INK2, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "axes.labelcolor": INK, "lines.linewidth": 1.2, "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def mu(d, nmax):
    """E g(Gamma_n), g(u) = 1(e^-u has leading digit d), at eta = 1."""
    out = []
    for n in range(nmax + 1):
        imax = int((n + 25 * (n + 1) ** 0.5 + 80) / float(L)) + 2
        tot = mp.mpf(0)
        for i in range(0, imax + 1):
            lo, hi = max(i * L - mp.log(d + 1), mp.mpf(0)), i * L - mp.log(d)
            if hi > lo:
                tot += mp.gammainc(n + 1, lo, hi, regularized=True)
        out.append(tot)
    return out


def t_from(m):
    t = []
    for n, x in enumerate(m):
        t.append(x - sum(t[j] / mp.binomial(n, j) for j in range(n)))
    return t


def strength(d, eta):
    """tau_d(eta) = log10(1 + 1/d) - F_d(eta), the strength of the series in 1/lambda at cutoff phase eta."""
    m = min(int(math.floor(eta)), 9)
    D = 1 / 9 + (1.0 if d < m else 0.0) + ((eta - m) if d == m else 0.0)
    return math.log10(1 + 1 / d) - D / eta


def zero_phases(d):
    """The two zeros of tau_d on [1, 10) in closed form (checked by zero_phases.py)."""
    lg = math.log10(1 + 1 / d)
    return sorted([(d - 1 / 9) / (1 - lg), (10 / 9) / lg if d <= 3 else (1 / 9) / lg])


def rho(d, K):
    N = mp.mpf(10) ** K
    num = mp.fsum(mp.li(min((d + 1) * mp.mpf(10) ** k, N)) - mp.li(max(d * mp.mpf(10) ** k, mp.mpf(2)))
                  for k in range(0, K) if (d + 1) * mp.mpf(10) ** k > 2)
    return num / (mp.li(N) - mp.li(2))


def main():
    exact_path, pdf_path, json_path = sys.argv[1:4]
    pi = {int(k): int(v) for k, v in json.load(open(exact_path))["pi"].items()}
    t = {d: t_from(mu(d, NMAX)) for d in DIG}
    tau = {d: mp.log10(1 + mp.mpf(1) / d) - mp.mpf(1) / 9 for d in DIG}
    rep = {"t_n": {d: [float(x) for x in t[d]] for d in DIG}, "tau": {d: float(tau[d]) for d in DIG}, "trunc": {}}
    for K in KS:
        r = rho(1, K)
        pi1 = sum(pi[2 * 10 ** k] - pi[10 ** k] for k in range(1, K))
        G = mp.mpf(pi1) / pi[10 ** K] - r
        terms = [t[1][n] * mp.factorial(n) / (K * L) ** n for n in range(NMAX + 1)]   # = c_1^(n) K^-n
        errs = [abs(r - mp.fsum(terms[:n])) for n in range(1, NMAX + 1)]
        nbest = 1 + min(range(len(errs)), key=lambda i: errs[i])
        nleast = min(range(1, NMAX + 1), key=lambda n: abs(terms[n]))
        rep["trunc"][K] = {"err": [float(e) for e in errs], "G1": float(G), "n_best": nbest,
                           "err_best": float(errs[nbest - 1]), "floor_over_K10mK": float(G * mp.mpf(10) ** K / K),
                           "n_trunc": int(K * L), "err_trunc": float(errs[int(K * L) - 1]),
                           "n_least": nleast, "least_term": float(abs(terms[nleast])),
                           "D_floor": float(abs(D1) * K * L / mp.mpf(10) ** K)}
        print(f"K={K}: |G_1| = {float(abs(G)):.3e}, best n = {nbest}, err = {float(errs[nbest - 1]):.3e}")
    json.dump(rep, open(json_path, "w"), indent=1)

    zeros = {d: zero_phases(d) for d in range(1, 10)}
    rep["zeros"] = {d: zeros[d] for d in zeros}
    json.dump(rep, open(json_path, "w"), indent=1)
    fig = plt.figure(figsize=(6.9, 5.0))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 0.92])
    axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])]
    ax = axes[0]
    # v1_40_0 (review I04): panel (a) shows the 1/n law of Corollary 2.6 [cor:divergence] itself,
    # n (t_n - Delta_d^B) -> -(Delta_d^B + t_1), which Figure 2 [fig:headline] cannot show.
    for d, (col, mk) in DIG.items():
        ax.axhline(-float(tau[d] + t[d][1]), color=col, linestyle="--", linewidth=0.8)
        ax.plot(range(1, NMAX + 1), [float(n * (t[d][n] - tau[d])) for n in range(1, NMAX + 1)], linestyle="none",
                marker=mk, markersize=3, color=col, markeredgecolor="white", markeredgewidth=0.3, label=rf"$d = {d}$")
    ax.set_xlabel(r"order $n$")
    ax.set_ylabel(r"$n\,(t_n - \Delta_d^{\mathrm{B}})$")
    ax.set_title(r"(a) the $1/n$ law; dashed: $-(\Delta_d^{\mathrm{B}} + t_1)$", color=INK)
    ax.set_xlim(0, NMAX + 1)
    ax.legend(frameon=False, loc="center right", handlelength=1.0)
    ax = axes[1]
    for K in KS:
        e = rep["trunc"][K]["err"]
        ax.semilogy(range(1, NMAX + 1), e, color=RAMP[K], marker=KMARK[K], markersize=2.5, linewidth=0.9,
                    markeredgewidth=0, label=rf"$K = {K}$")
        ax.axhline(abs(rep["trunc"][K]["G1"]), color=RAMP[K], linestyle=":", linewidth=1.0)
        tr = rep["trunc"][K]
        nt = tr["n_trunc"]
        ax.plot([nt // 2, nt + 4], [tr["D_floor"]] * 2, color=RAMP[K], linestyle="-.", linewidth=0.9)
        ax.plot([nt], [tr["err_trunc"]], linestyle="none", marker=KMARK[K], markersize=6, markerfacecolor="white",
                markeredgecolor=RAMP[K], markeredgewidth=1.0)
        ax.plot([tr["n_least"]], [tr["least_term"]], linestyle="none", marker="x", markersize=5,
                color=RAMP[K], markeredgewidth=1.0)
    guides = [Line2D([], [], color=INK2, linestyle="-.", linewidth=0.9, label=r"$|\mathcal{D}_1|\,\lambda/N$"),
              Line2D([], [], color=INK2, linestyle="none", marker="o", markersize=5, markerfacecolor="white",
                     markeredgewidth=1.0, label=r"$n = \lfloor K\ln 10\rfloor$"),
              Line2D([], [], color=INK2, linestyle="none", marker="x", markersize=5, markeredgewidth=1.0,
                     label="least term")]
    ax.set_xlabel(r"number of terms $n$")
    ax.set_ylabel(r"$|r_1(10^K) - \sum_{m<n} c_1^{(m)}K^{-m}|$")
    ax.set_title(r"(b) truncation error; dotted: arithmetic part", color=INK)
    ax.set_xlim(0, NMAX + 1)
    ax.set_ylim(1e-16, 1)
    # v1_40_0 (review I07): legend outside the axes, so it no longer covers the K = 14 curve and its markers
    ax.legend(handles=ax.get_legend_handles_labels()[0] + guides, frameon=False, loc="upper left",
              bbox_to_anchor=(1.01, 1.0), ncol=1, handlelength=1.4, borderaxespad=0.0)
    ax = axes[2]
    ax.axhline(0, color=INK2, linewidth=0.6)
    for d in [2, 3, 4, 6, 7, 8, 1, 5, 9]:
        col, lw = (DIG[d][0], 1.3) if d in DIG else (GREY, 0.8)
        xs, ys = [], []
        for m in range(1, 10):
            seg = [m + k / 200 for k in range(201)]
            xs += seg
            ys += [strength(d, x) for x in seg]
        ax.plot(xs, ys, color=col, linewidth=lw, label=rf"$d = {d}$" if d in DIG else None, zorder=3 if d in DIG else 2)
        ax.plot(zeros[d], [0, 0], linestyle="none", marker="o", markersize=4, markerfacecolor="white",
                markeredgecolor=col, markeredgewidth=0.9, zorder=4)
    ax.annotate(r"$\eta_0 = 1.272$", (zeros[1][0], 0), xytext=(1.55, 0.15), fontsize=7.5, color=INK,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=INK2))
    ax.plot([], [], color=GREY, linewidth=0.8, label=r"$d = 2$–$4,\ 6$–$8$")
    ax.set_xlabel(r"cutoff phase $\eta = N/10^K$")
    ax.set_ylabel(r"$\mathcal{T}_d(\eta) = \log_{10}(1+1/d) - F_d(\eta)$")
    ax.set_title(r"(c) strength across the decade; circles: the 18 zero phases", color=INK)
    ax.set_xlim(1, 10)
    ax.set_xticks(range(1, 11))
    ax.legend(frameon=False, loc="lower right", ncol=4, handlelength=1.4, columnspacing=1.0)
    for ax in axes:
        ax.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
    fig.tight_layout(w_pad=1.0)
    fig.savefig(pdf_path, metadata={"CreationDate": None})
    print("wrote", pdf_path)


if __name__ == "__main__":
    main()
