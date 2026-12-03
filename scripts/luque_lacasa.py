#!/usr/bin/env python3
"""Theoretical value of the Luque-Lacasa constant a, and fits to exact data.

Luque & Lacasa (2009, arXiv:0811.3302, eq. 3.2) fit prime leading digits with
GBL(alpha_LL), alpha_LL(N) = 1/(ln N - a), a = 1.10 +/- 0.05, in the convention
alpha_LL = 1 Benford, alpha_LL -> 0 uniform. In the manuscript's convention
alpha = 1 - alpha_LL. Writing eps = 1 - alpha = 1/(ln N - a)
    = 1/(K L) + a/(K L)^2 + ...,   L = ln 10, N = 10^K,
GBL gives p_d(1 - eps) = 1/9 - eps p'_d + eps^2 p''_d / 2 + O(eps^3).
Matching the prime expansion 1/9 + c_d/K + c2_d/K^2 + ... at order 1/K^2
gives c2_d = (-a p'_d + p''_d / 2) / L^2 + r_d, nine equations in one unknown a;
the least-squares a* and the residual r_d (the non-GBL part) are reported.

Also: the least-squares GBL alpha for exact data at each 10^K and the implied
a_fit(K) = ln N - 1/(1 - alpha_fit).

Usage: python3 luque_lacasa.py COMPARE.json OUT.json
"""
import json
import math
import sys

import mpmath as mp

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from asymptotics import rho_coeffs  # noqa: E402

L = math.log(10)


def gbl(alpha, d):
    if abs(alpha) < 1e-12:
        return math.log10((d + 1) / d)
    return ((d + 1) ** alpha - d ** alpha) / (10 ** alpha - 1)


def derivs(d):
    A = (d + 1) * math.log(d + 1) - d * math.log(d)
    B = (d + 1) * math.log(d + 1) ** 2 - d * math.log(d) ** 2
    p1 = (9 * A - 10 * L) / 81
    p2 = (9 * B - 10 * L ** 2) / 81 - 2 * 10 * L * (9 * A - 10 * L) / 729
    return p1, p2


def fit_alpha(props):
    lo, hi = 0.0, 1.0
    f = lambda a: sum((props[d] - gbl(a, d)) ** 2 for d in range(1, 10))
    # golden-section search on [0, 1]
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
    c = rho_coeffs(4)
    c2 = {d: float(c[d][2]) for d in range(1, 10)}
    c1 = {d: float(c[d][1]) for d in range(1, 10)}
    P1 = {d: derivs(d)[0] for d in range(1, 10)}
    P2 = {d: derivs(d)[1] for d in range(1, 10)}
    # first order check: c1_d = -p'_d / L
    chk = max(abs(c1[d] + P1[d] / L) for d in range(1, 10))
    # least squares for a: c2_d - p''_d/(2 L^2) = -a p'_d / L^2
    y = {d: c2[d] - P2[d] / (2 * L ** 2) for d in range(1, 10)}
    x = {d: -P1[d] / L ** 2 for d in range(1, 10)}
    a_star = sum(x[d] * y[d] for d in x) / sum(x[d] ** 2 for d in x)
    resid = {d: y[d] - a_star * x[d] for d in x}
    rel = math.sqrt(sum(r * r for r in resid.values()) / sum(v * v for v in c2.values()))
    print(f"first-order check max|c1 + p'/L| = {chk:.2e}")
    print(f"a* (asymptotic Luque-Lacasa constant) = {a_star:.4f}")
    print(f"non-GBL residual / |c2| (relative L2) = {rel:.3f}")
    exact = json.load(open(sys.argv[1]))
    fits = {}
    print(" K  alpha_fit   a_fit(K)   alpha_th=1-1/lnN  alpha_LL=1-1/(lnN-1.10)")
    for K, row in sorted(exact.items(), key=lambda kv: int(kv[0])):
        K = int(K)
        if K < 3:
            continue
        piN = row["pi"]
        props = {int(d): v / piN for d, v in row["pid"].items()}
        af = fit_alpha(props)
        lnN = K * L
        a_fit = lnN - 1 / (1 - af)
        fits[K] = {"alpha_fit": af, "a_fit": a_fit}
        print(f"{K:2d}  {af:.5f}   {a_fit:+.3f}     {1 - 1 / lnN:.5f}          {1 - 1 / (lnN - 1.10):.5f}")
    json.dump({"a_star": a_star, "residual": resid, "rel_residual": rel, "c2": c2,
               "fits": fits}, open(sys.argv[2], "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
