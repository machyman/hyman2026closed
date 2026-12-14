#!/usr/bin/env python3
"""Luque-Lacasa finite-range fits for main §4 [sec:luque_lacasa] and Fig. 5 [fig:ll_constants] (S34, v1_14_0; §5.3 then).

Primes: method-of-moments a(K) from exact counts (ll_constants_s12.json, prime_exact_a_K), turned back
into alpha_hat(K) = 1 - 1/(K ln 10 - a(K)), then least-squares fits of 1/(ln N - a) to 1 - alpha_hat
over ranges of K. Unrounded values are reported, since the text compares them with a band edge.

Zeros (actual): N(T) at every T = d 10^k (2 <= k <= KZ) from mpmath.nzeros (Turing's method on the
Riemann-Siegel Z function), digit counts N_d, method-of-moments alpha_hat^zeta(K) > 1,
a(K) = ln T - 1/(alpha_hat - 1), and least-squares fits of 1/(ln T - a) to alpha_hat - 1.
Zeros (smooth): the same fits applied to zero_a_K of ll_constants_s12.json.

Usage: python3 -I ll_fits_s34.py LL.json OUT.json [KZ=7]
Runtime: about 3 minutes for KZ = 7 (N(10^7) = 21,136,125 is the slowest count).
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 30
L10 = mp.log(10)
D = range(1, 10)


def p(d, a):
    """GBL probability of digit d, our convention (alpha = 1 uniform), continued to alpha > 1."""
    return ((d + 1) ** a - d ** a) / (10 ** a - 1)


def mom(mean_digit, start):
    return mp.findroot(lambda a: sum(d * p(d, a) for d in D) - mean_digit, mp.mpf(start))


def fit(dev, Ks, start):
    """Least-squares a minimizing sum_K (dev[K] - 1/(K ln10 - a))^2; dev[K] = |alpha_hat - 1|."""
    g = lambda a: sum((dev[K] - 1 / (K * L10 - a)) / (K * L10 - a) ** 2 for K in Ks)
    return mp.findroot(g, mp.mpf(start))


def main():
    ll = json.load(open(sys.argv[1]))
    out_path = sys.argv[2]
    KZ = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    out = {"note": "S34 Luque-Lacasa fits; see docstring"}

    ape = {int(k): mp.mpf(v) for k, v in ll["prime_exact_a_K"].items()}
    dev_p = {K: 1 / (K * L10 - a) for K, a in ape.items()}
    ranges_p = [(3, 11), (4, 11), (5, 11), (6, 11)]
    out["prime_exact_a_K"] = {K: float(ape[K]) for K in sorted(ape)}
    out["prime_LS_fit"] = {f"{lo}-{hi}": float(fit(dev_p, range(lo, hi + 1), 1)) for lo, hi in ranges_p if lo in ape}

    azs = {int(k): mp.mpf(v) for k, v in ll["zero_a_K"].items()}
    dev_s = {K: 1 / (K * L10 - a) for K, a in azs.items()}
    out["zero_smooth_LS_fit"] = {f"{lo}-{hi}": float(fit(dev_s, range(lo, hi + 1), 3)) for lo, hi in [(4, 7)]}

    cache = {}

    def Nz(T):
        if T not in cache:
            cache[T] = int(mp.nzeros(T))
        return cache[T]

    rows, dev_z = {}, {}
    for K in range(2, KZ + 1):
        tot = Nz(10 ** K)
        cnt = {d: sum(Nz((d + 1) * 10 ** k) - Nz(d * 10 ** k) for k in range(1, K)) for d in D}
        assert sum(cnt.values()) == tot  # no ordinate below 10
        al = mom(sum(d * mp.mpf(cnt[d]) for d in D) / tot, "1.1")
        dev_z[K] = al - 1
        rows[K] = {"N(10^K)": tot, "alpha_hat": float(al), "a_K": float(K * L10 - 1 / (al - 1))}
        print("zeros", K, rows[K], flush=True)
    out["zero_actual"] = rows
    out["zero_actual_LS_fit"] = {f"{lo}-{hi}": float(fit(dev_z, range(lo, hi + 1), 3))
                                 for lo, hi in [(3, KZ), (4, KZ), (2, KZ)]}
    print("prime fits", out["prime_LS_fit"])
    print("zero smooth fits", out["zero_smooth_LS_fit"])
    print("zero actual fits", out["zero_actual_LS_fit"])
    json.dump(out, open(out_path, "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
