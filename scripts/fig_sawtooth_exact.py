#!/usr/bin/env python3
"""S25 figure EX-D: exact prime counts on the off-endpoint sawtooth. LEGACY since v1_19_0: the figure was folded into main Figure 1 [fig:hero], panel (b)
(fig_hero_collapse.py); this script still writes sawtooth_exact.json, read by crosscheck_s25.py.

Panel (a): pi_1(N)/pi(N) at N = eta * 10^K, eta = 1..9 and K = 6, 9, 12, 18 (exact counts), with the
limit P_1(eta) and the two-scale curves P_1(eta) + Phi_1(eta)/K of Theorem 2.1.
Panels (b), (c): the data collapse K * (pi_d(N)/pi(N) - P_d(eta)) against Phi_d(eta), d = 1 and d = 9.

Input: exact_counts.json (pi(d*10^k), k <= 18, primecount; registered S11). P_d and Phi_d use the
closed forms of Theorem 2.1 [thm:prime_main] with the exact constants c_d = (10/9 - A_d/ln 10)/9.
K is ordinal, so the four K series use one sequential blue ramp (dataviz reference palette steps
250/400/550/650) and also differ by marker.

Usage: python3 fig_sawtooth_exact.py EXACT.json OUT.pdf OUT.json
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
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9,
    "axes.titlesize": 9, "legend.fontsize": 7.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.edgecolor": INK2, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "axes.labelcolor": INK, "lines.linewidth": 1.2, "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def P_Phi(d, eta):
    """Closed forms of Theorem 2.1 [thm:prime_main] (main Eq. (3) [eq:Pd] and Eq. (4) [eq:Phi_d])."""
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


def exact_props(pi, m, K):
    """pi_d(N)/pi(N) at N = m * 10^K (m = 1..9) from pi(d*10^k); one-digit primes counted directly."""
    N = m * 10 ** K
    piN = pi[N]
    out = {}
    for d in range(1, 10):
        tot = 1 if d in (2, 3, 5, 7) else 0
        for k in range(1, K + 1):
            lo, hi = d * 10 ** k, (d + 1) * 10 ** k
            if lo >= N:
                break
            tot += pi[min(hi, N)] - pi[lo]   # ends composite for k >= 1, and N is composite
        out[d] = tot / piN
    assert abs(sum(out.values()) - 1) < 1e-12
    return out


def main():
    exact_path, pdf_path, json_path = sys.argv[1:4]
    pi = {int(k): int(v) for k, v in json.load(open(exact_path))["pi"].items()}
    data = {}
    for K in KS:
        for m in range(1, 10):
            ex = exact_props(pi, m, K)
            data[f"{K},{m}"] = {d: {"exact": ex[d], "P": P_Phi(d, m)[0], "Phi": P_Phi(d, m)[1],
                                    "two_scale": P_Phi(d, m)[0] + P_Phi(d, m)[1] / K} for d in (1, 9)}
    worst = {K: max(abs(data[f"{K},{m}"][d]["exact"] - data[f"{K},{m}"][d]["two_scale"])
                    for m in range(1, 10) for d in (1, 9)) for K in KS}
    worst_P = {K: max(abs(data[f"{K},{m}"][d]["exact"] - data[f"{K},{m}"][d]["P"])
                      for m in range(1, 10) for d in (1, 9)) for K in KS}
    json.dump({"points": data, "max_err_two_scale": worst, "max_err_limit": worst_P,
               "Ks": KS}, open(json_path, "w"), indent=1)

    etas = [1 + i * 0.01 for i in range(901)]
    fig, axes = plt.subplots(1, 3, figsize=(6.9, 2.5), gridspec_kw={"width_ratios": [1.35, 1, 1]})
    ax = axes[0]
    ax.plot(etas, [P_Phi(1, e)[0] for e in etas], color=INK2, linestyle="--", linewidth=1.0,
            label=r"limit $P_1(\eta)$")
    for K in KS:
        ax.plot(etas, [P_Phi(1, e)[0] + P_Phi(1, e)[1] / K for e in etas], color=RAMP[K], linewidth=1.0)
        ax.plot(range(1, 10), [data[f"{K},{m}"][1]["exact"] for m in range(1, 10)], linestyle="none",
                marker=MARK[K], markersize=4, color=RAMP[K], markeredgecolor="white", markeredgewidth=0.5,
                label=rf"$K = {K}$")
    ax.set_xlabel(r"$\eta = N/10^K$")
    ax.set_ylabel(r"$\pi_1(N)/\pi(N)$")
    ax.set_title(r"(a) digit 1: exact counts and $P_1 + \Phi_1/K$", color=INK)
    ax.set_xlim(0.8, 10.2)
    ax.legend(frameon=False, loc="upper right", handlelength=1.2)
    for i, d in enumerate((1, 9)):
        ax = axes[i + 1]
        ax.plot(etas, [P_Phi(d, e)[1] for e in etas], color=INK, linewidth=1.2, label=r"$\Phi_d(\eta)$")
        for K in KS:
            ax.plot(range(1, 10), [K * (data[f"{K},{m}"][d]["exact"] - data[f"{K},{m}"][d]["P"])
                                   for m in range(1, 10)], linestyle="none", marker=MARK[K], markersize=4,
                    color=RAMP[K], markeredgecolor="white", markeredgewidth=0.5)
        ax.set_xlabel(r"$\eta$")
        ax.set_title(rf"({'bc'[i]}) $K\,(\pi_{d}/\pi - P_{d})$, $d = {d}$", color=INK)
        ax.set_xlim(0.8, 10.2)
    axes[1].legend(frameon=False, loc="lower right")
    for ax in axes:
        ax.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.set_xticks([1, 2, 4, 6, 8, 10])
    fig.tight_layout(w_pad=0.8)
    fig.savefig(pdf_path, metadata={"CreationDate": None})
    print("max |exact - two-scale| by K:", {K: f"{v:.2e}" for K, v in worst.items()})
    print("max |exact - limit| by K:   ", {K: f"{v:.2e}" for K, v in worst_P.items()})


if __name__ == "__main__":
    main()
