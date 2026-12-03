#!/usr/bin/env python3
"""Regenerate the decade-endpoint tables of hyman2026explicit v1_1_0 from exact counts.

Input: exact_counts.json (pi(d*10^k), primecount) and model_endpoints.json (li-model).
Output: JSON with, for K = 3..18,
  - p[d]       = pi_d(10^K)/pi(10^K), d = 1..9 (exact);
  - delta1/9   = p_1 - 1/9, p_9 - 1/9, and K times each;
  - kmax       = K * max_d |p_d - 1/9|;
  - alpha_ls   = least-squares GBL parameter (manuscript convention: 0 Benford, 1 uniform);
  - first      = 1/9 + c_d/K;  second = first + c2_d/K^2  (c2 from the closed form, E1);
and the closed-form c_d, c2_d. Prints the table rows used in the manuscript.

Usage: python3 tables_v1_1_0.py EXACT.json OUT.json
"""
import json
import math
import sys

L = math.log(10)


def A(d):
    return (d + 1) * math.log(d + 1) - d * math.log(d)


def B(d):
    return (d + 1) * math.log(d + 1) ** 2 - d * math.log(d) ** 2


C1 = {d: (10 * L - 9 * A(d)) / (81 * L) for d in range(1, 10)}
C2 = {d: 110 / 729 + (10 - 20 * A(d)) / (81 * L) + (B(d) - A(d)) / (9 * L ** 2) for d in range(1, 10)}


def gbl(a, d):
    if a < 1e-12:
        return math.log10((d + 1) / d)
    return ((d + 1) ** a - d ** a) / (10 ** a - 1)


def fit_alpha(p):
    f = lambda a: sum((p[d] - gbl(a, d)) ** 2 for d in range(1, 10))
    lo, hi = 0.0, 1.0
    g = (math.sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    for _ in range(200):
        if f(x1) < f(x2):
            hi, x2 = x2, x1
            x1 = hi - g * (hi - lo)
        else:
            lo, x1 = x1, x2
            x2 = lo + g * (hi - lo)
    return (lo + hi) / 2


def main() -> int:
    ex = json.load(open(sys.argv[1]))["pi"]
    out = {"c1": C1, "c2": C2, "K": {}}
    for K in range(3, 19):
        piN = ex[str(10 ** K)]
        cnt = {}
        for d in range(1, 10):
            t = 1 if d in (2, 3, 5, 7) else 0
            for k in range(1, K):
                t += ex[str((d + 1) * 10 ** k)] - ex[str(d * 10 ** k)]
            cnt[d] = t
        assert sum(cnt.values()) == piN
        p = {d: cnt[d] / piN for d in cnt}
        row = {"piN": piN, "p": p,
               "delta1": p[1] - 1 / 9, "delta9": p[9] - 1 / 9,
               "Kdelta1": K * (p[1] - 1 / 9), "Kdelta9": K * (p[9] - 1 / 9),
               "kmax": K * max(abs(p[d] - 1 / 9) for d in p),
               "alpha_ls": fit_alpha(p),
               "first": {d: 1 / 9 + C1[d] / K for d in p},
               "second": {d: 1 / 9 + C1[d] / K + C2[d] / K ** 2 for d in p}}
        out["K"][K] = row
        print(f"K={K:2d} pi={piN:<20d} p1={p[1]:.6f} p5={p[5]:.6f} p9={p[9]:.6f} "
              f"D1={row['delta1']:+.6f} KD1={row['Kdelta1']:.4f} D9={row['delta9']:+.6f} KD9={row['Kdelta9']:+.4f} "
              f"Kmax={row['kmax']:.4f} alpha={row['alpha_ls']:.3f}")
    print("all digits at selected K:")
    for K in (3, 4, 5, 6, 7, 8, 9, 12, 15, 18):
        p = out["K"][K]["p"]
        print(f"  {K:2d}: " + " ".join(f"{p[d]:.3f}" for d in range(1, 10)))
    print("c2:", " ".join(f"{C2[d]:+.6f}" for d in range(1, 10)))
    print("ratios first-order/observed (d=1, d=9):")
    for K in (3, 4, 5, 6, 7, 8, 10, 12, 15, 18):
        r = out["K"][K]
        print(f"  {K:2d}: pred1={C1[1]/K:+.5f} obs1={r['delta1']:+.5f} {100*C1[1]/K/r['delta1']:.0f}%   "
              f"pred9={C1[9]/K:+.5f} obs9={r['delta9']:+.5f} {100*C1[9]/K/r['delta9']:.0f}%   "
              f"2nd-order err d1={r['second'][1]-r['p'][1]:+.1e} d9={r['second'][9]-r['p'][9]:+.1e}")
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
