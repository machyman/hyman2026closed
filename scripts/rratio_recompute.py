#!/usr/bin/env python3
"""Recompute the ESM R-ratio tables from scratch.

For each sequence: leading-digit counts n_d, least-squares GBL fit alpha_hat
(manuscript convention: 0 Benford, 1 uniform), the mean-ratio
R = (sum d n_d / sum n_d) / mu_B (main Definition 4.2 of an earlier version; [VERIFY: the R ratio is not in v1_39_1]), R_GBL(alpha_hat), and
the ESM spread variant R_spread = max_d S_d / min_d S_d, S_d = sum of the
values whose leading digit is d.

Sequences and sizes follow the ESM tables (mechanism, OEIS validation,
multiplicative anomaly, extended validation).

Usage: python3 rratio_recompute.py compare_endpoints.json OUT.json
(Not used by v1_10_0: the R-ratio material was cut from the ESM in v1_8_0. Kept for the record.)
"""
import json
import math
import sys

import numpy as np

MU_B = sum(d * math.log10(1 + 1 / d) for d in range(1, 10))


def gbl(a, d):
    if a < 1e-12:
        return math.log10((d + 1) / d)
    return ((d + 1) ** a - d ** a) / (10 ** a - 1)


def lead(x):
    s = str(int(x))
    return int(s[0])


def fit_alpha(p):
    f = lambda a: sum((p[d] - gbl(a, d)) ** 2 for d in range(1, 10))
    grid = np.linspace(0, 1, 2001)
    return float(grid[int(np.argmin([f(a) for a in grid]))])


def summarize(values=None, counts=None, sums=None):
    if values is not None:
        counts = {d: 0 for d in range(1, 10)}
        sums = {d: 0 for d in range(1, 10)}
        for v in values:
            if v <= 0:
                continue
            d = lead(v)
            counts[d] += 1
            sums[d] += v
    n = sum(counts.values())
    p = {d: counts[d] / n for d in counts}
    a = fit_alpha(p)
    r = sum(d * p[d] for d in p) / MU_B
    rg = sum(d * gbl(a, d) for d in range(1, 10)) / MU_B
    out = {"n": n, "p": p, "alpha_hat": a, "R_mean": r, "R_GBL_mean": rg, "excess_mean": r - rg}
    if sums is not None and min(sums.values()) > 0:
        out["R_spread"] = max(sums.values()) / min(sums.values())
    return out


def sieve_arith(N):
    phi = np.arange(N + 1, dtype=np.int64)
    sigma = np.zeros(N + 1, dtype=np.int64)
    tau = np.zeros(N + 1, dtype=np.int64)
    for i in range(1, N + 1):
        sigma[i::i] += i
        tau[i::i] += 1
    for p in range(2, N + 1):
        if phi[p] == p:
            phi[p::p] -= phi[p::p] // p
    sqfree = np.ones(N + 1, dtype=bool)
    for q in range(2, int(N ** 0.5) + 1):
        sqfree[q * q::q * q] = False
    is_p = (phi == np.arange(N + 1) - 1)
    is_p[:2] = False
    omega_big = np.zeros(N + 1, dtype=np.int64)  # Omega(n), prime factors with multiplicity
    for p in np.nonzero(is_p)[0]:
        pk = p
        while pk <= N:
            omega_big[pk::pk] += 1
            pk *= p
    return phi, sigma, tau, sqfree, omega_big


def main() -> int:
    res = {}
    for N in (50000, 100000):
        phi, sigma, tau, sqf, Om = sieve_arith(N)
        n = np.arange(1, N + 1)
        res[f"phi_{N}"] = summarize(values=phi[1:].tolist())
        res[f"sigma_{N}"] = summarize(values=sigma[1:].tolist())
        res[f"tau_{N}"] = summarize(values=tau[1:].tolist())
        res[f"squarefree_upto_{N}"] = summarize(values=n[sqf[1:]].tolist())
        res[f"semiprimes_upto_{N}"] = summarize(values=n[Om[1:] == 2].tolist())
    res["squares_50000_terms"] = summarize(values=[k * k for k in range(1, 50001)])
    res["cubes_50000_terms"] = summarize(values=[k ** 3 for k in range(1, 50001)])
    fib = [1, 1]
    while len(fib) < 39:
        fib.append(fib[-1] + fib[-2])
    res["fibonacci_39"] = summarize(values=fib)
    res["factorials_170"] = summarize(values=[math.factorial(k) for k in range(1, 171)])
    res["catalan_30"] = summarize(values=[math.comb(2 * k, k) // (k + 1) for k in range(1, 31)])
    res["powers3_63"] = summarize(values=[3 ** k for k in range(0, 63)])
    exact = json.load(open(sys.argv[1]))
    for K in (3, 6, 9, 12, 17):
        row = exact[str(K)]
        cnt = {int(d): v for d, v in row["pid"].items()}
        res[f"primes_10^{K}"] = summarize(counts=cnt)
    pr = [int(x) for x in np.nonzero((sieve_arith(1000)[0] == np.arange(1001) - 1))[0] if x >= 2]
    res["primes_10^3_values"] = summarize(values=pr)
    big = sieve_arith(10 ** 6)[0]
    pr6 = [int(x) for x in np.nonzero(big == np.arange(10 ** 6 + 1) - 1)[0] if x >= 2]
    res["primes_10^6_values"] = summarize(values=pr6)
    with open(sys.argv[2], "w") as fh:
        json.dump(res, fh, indent=1)
    print(f"{'sequence':26s} {'n':>8s} {'alpha':>6s} {'R_mean':>7s} {'R_GBL':>7s} {'excess':>7s} {'R_spread':>9s}")
    for k, v in res.items():
        rs = f"{v['R_spread']:.2f}" if "R_spread" in v else "-"
        print(f"{k:26s} {v['n']:8d} {v['alpha_hat']:6.3f} {v['R_mean']:7.3f} {v['R_GBL_mean']:7.3f} "
              f"{v['excess_mean']:+7.3f} {rs:>9s}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
