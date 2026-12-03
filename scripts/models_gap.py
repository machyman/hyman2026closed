#!/usr/bin/env python3
"""Exact-versus-model gaps for prime leading digits, li-model and Riemann-R model.

li-model:  rho_d(N)  = I_d(N)/I(N), I_d = integral of 1/ln t over digit-d points of [2, N].
R-model:   rhoR_d(N) = J_d(N)/J(N), J_d = sum over digit-d intervals [a, b) of R(b) - R(a),
           R the Riemann prime-counting function sum_n mu(n)/n li(x^(1/n)).
Both are evaluated at decade endpoints N = 10^K with exact counts from EXACT.json.
Also tabulates K * max_d |rho_d - 1/9| for the li-model to KMAX_MODEL (effective-bound check).

Usage: python3 models_gap.py EXACT.json KMAX_MODEL OUT.json
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 40


def interval_sum(F, d, N):
    total = mp.mpf(0)
    k = 0
    while d * mp.mpf(10) ** k < N:
        lo = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
        hi = min(mp.mpf(d + 1) * mp.mpf(10) ** k, mp.mpf(N))
        if hi > lo:
            total += F(hi) - F(lo)
        k += 1
    return total


def props(F, N):
    v = {d: interval_sum(F, d, N) for d in range(1, 10)}
    t = sum(v.values())
    return {d: v[d] / t for d in v}


def main() -> int:
    exact = json.load(open(sys.argv[1]))["pi"]
    kmax_model = int(sys.argv[2])
    out = {"endpoints": {}, "model_bound": {}}
    K = 3
    print(" K   gap_li*sqrtN   gap_R*sqrtN   (max over d)")
    while str(10 ** K) in exact and all(str((d + 1) * 10 ** (K - 1)) in exact for d in range(1, 10)):
        piN = exact[str(10 ** K)]
        ex = {}
        for d in range(1, 10):
            tot = 1 if d in (2, 3, 5, 7) else 0
            for k in range(1, K):
                tot += exact[str((d + 1) * 10 ** k)] - exact[str(d * 10 ** k)]
            ex[d] = tot / piN
        N = mp.mpf(10) ** K
        pl = props(mp.li, N)
        pr = props(mp.riemannr, N)
        gl = max(abs(ex[d] - float(pl[d])) for d in ex)
        gr = max(abs(ex[d] - float(pr[d])) for d in ex)
        s = 10 ** (K / 2)
        out["endpoints"][K] = {"gap_li": gl, "gap_R": gr, "gap_li_sqrtN": gl * s, "gap_R_sqrtN": gr * s,
                               "signed_li_d1": ex[1] - float(pl[1]), "signed_R_d1": ex[1] - float(pr[1])}
        print(f"{K:2d}   {gl * s:10.3f}   {gr * s:10.3f}")
        K += 1
    for K in list(range(10, 61)) + [80, 100, 150, 200, 300, 500, 1000][: None]:
        if K > kmax_model:
            break
        pl = props(mp.li, mp.mpf(10) ** K)
        km = max(abs(float(pl[d]) - 1 / 9) for d in pl) * K
        out["model_bound"][K] = km
    ks = sorted(out["model_bound"])
    print("li-model K*max|rho-1/9|:", {k: round(out["model_bound"][k], 5) for k in ks if k in (10, 15, 16, 20, 30, 60, 100, 200, 500, 1000)})
    with open(sys.argv[3], "w") as fh:
        json.dump(out, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
