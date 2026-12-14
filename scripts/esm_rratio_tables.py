#!/usr/bin/env python3
"""Recompute the SI's R_spread tables at decade-endpoint cutoffs (hyman2026explicit v1_1_0).

For each sequence: least-squares GBL parameter alpha_hat (0 Benford, 1 uniform),
R_spread = max_d S_d / min_d S_d with S_d the sum of the values whose leading digit is d,
and its GBL value for a continuous significand density proportional to s^(alpha-1),
    R_spread_GBL(alpha) = (10^(alpha+1) - 9^(alpha+1)) / (2^(alpha+1) - 1),
which is 1 at Benford (alpha = 0) and 19/3 at uniform (alpha = 1).
Value-cutoff sequences use decade endpoints (values <= 10^K) so that the significand
effect of the main paper's Theorem 2.1 [thm:prime_main] is absent; index-cutoff sequences use the stated
number of terms.

Usage: python3 esm_rratio_tables.py OUT.json
"""
import json
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from rratio_recompute import fit_alpha, gbl, sieve_arith  # noqa: E402


def lead_digits(vals):
    vals = np.asarray(vals, dtype=object)
    return np.array([int(str(int(v))[0]) for v in vals])


MU_B = sum(d * math.log10(1 + 1 / d) for d in range(1, 10))


def significand(v):
    s = str(int(v))
    return float(s[0] + "." + (s[1:16] or "0"))


def summarize(vals):
    vals = [int(v) for v in vals if int(v) > 0]
    d = lead_digits(vals)
    n = len(vals)
    p = {k: float(np.mean(d == k)) for k in range(1, 10)}
    S = {k: sum(v for v, dd in zip(vals, d) if dd == k) for k in range(1, 10)}
    sig = [significand(v) for v in vals]
    Ss = {k: sum(s for s, dd in zip(sig, d) if dd == k) for k in range(1, 10)}
    a = fit_alpha(p)
    r_obs = float(max(S.values()) / min(S.values())) if min(S.values()) > 0 else float("inf")
    r_sig = float(max(Ss.values()) / min(Ss.values())) if min(Ss.values()) > 0 else float("inf")
    r_gbl = (10 ** (a + 1) - 9 ** (a + 1)) / (2 ** (a + 1) - 1)
    r_mean = sum(k * p[k] for k in p) / MU_B
    r_mean_gbl = sum(k * gbl(a, k) for k in range(1, 10)) / MU_B
    return {"n": n, "alpha": a, "R_spread": r_obs, "R_spread_sig": r_sig, "R_spread_GBL": r_gbl,
            "R_mean": r_mean, "R_mean_GBL": r_mean_gbl}


def primes_upto(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    for q in range(2, math.isqrt(N) + 1):
        if s[q]:
            s[q * q::q] = False
    return np.nonzero(s)[0]


def main() -> int:
    out = {}
    T = 1000  # index cutoff for exponentially growing (B-class) sequences
    fib = [1, 1]
    while len(fib) < T:
        fib.append(fib[-1] + fib[-2])
    out["Fibonacci (1000 terms)"] = summarize(fib)
    out["Factorials (1000 terms)"] = summarize([math.factorial(k) for k in range(1, T + 1)])
    out["Catalan (1000 terms)"] = summarize([math.comb(2 * k, k) // (k + 1) for k in range(1, T + 1)])
    out["Powers of 3 (1000 terms)"] = summarize([3 ** k for k in range(T)])
    for K in (3, 6, 8):
        out[f"Primes <= 10^{K}"] = summarize(primes_upto(10 ** K).tolist())
    out["Squares <= 10^10"] = summarize([k * k for k in range(1, 10 ** 5 + 1)])
    out["Cubes <= 10^12"] = summarize([k ** 3 for k in range(1, 10 ** 4 + 1)])
    _, _, _, _, Om6 = sieve_arith(10 ** 6)
    out["Semiprimes <= 10^6"] = summarize(np.nonzero(Om6 == 2)[0].tolist())
    N = 10 ** 5
    phi, sigma, tau, sqf, Om = sieve_arith(N)
    n = np.arange(1, N + 1)
    out["Squarefree <= 10^5"] = summarize(n[sqf[1:]].tolist())
    out["phi(n), n <= 10^5"] = summarize(phi[1:].tolist())
    out["sigma(n), n <= 10^5"] = summarize(sigma[1:].tolist())
    out["d(n), n <= 10^5"] = summarize(tau[1:].tolist())
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    for k, v in out.items():
        print(f"{k:24s} n={v['n']:>8d} alpha={v['alpha']:.2f} Rsp_raw={v['R_spread']:.3g} "
              f"Rsp_sig={v['R_spread_sig']:.2f} Rsp_GBL={v['R_spread_GBL']:.2f} "
              f"Rmean={v['R_mean']:.3f} Rmean_GBL={v['R_mean_GBL']:.3f} excess={v['R_mean']-v['R_mean_GBL']:+.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
