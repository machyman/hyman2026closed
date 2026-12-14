#!/usr/bin/env python3
"""Explicit constants for the RH form of the prime digit law (Theorem 3.1 [thm:rh], part (ii)) and
the effective bound max_d |Delta_d(10^K)| < 0.06/K (Corollary 3.2 [cor:effective]).

Notation (guide v1.4.1). Delta(x) = pi(x) - li(x), li the principal-value logarithmic integral.
The JSON key E_negative_on_primes_below_2657 predates the rename and means Delta < 0
(li(2) = 1.0451...). The li-model is rho_d(N) = I_d(N)/I(N), where I_d(N) is the
integral of 1/ln t over the points of [2, N] with leading digit d and
I(N) = li(N) - li(2).

Bound used (Schoenfeld 1976, eq. 6.18, conditional on RH):
    |Delta(x)| < sqrt(x) ln x / (8 pi)   for real x >= 2657.

Decomposition. For N >= 10^4, digit d, the k = 0 block [d, d+1) contributes
delta_d = 1(d prime) - integral_{max(d,2)}^{d+1} dt/ln t, and each block k >= 1,
[d 10^k, min((d+1) 10^k, N)], contributes Delta(b) - Delta(a) (both endpoints composite
for k >= 1, or b = N). Endpoints below 2657 are evaluated exactly (B_d); the rest
are bounded by Schoenfeld, and their square roots sum to at most S_d sqrt(N) with
S_d = 2 + (sqrt(d) + sqrt(d+1)) / (sqrt(10) - 1). Then, with rho_d <= 1 and
pi(N) >= N / ln N (derived below under RH for N >= 10^4),
    gap_d(N) <= (ln N)^2 / sqrt(N) * [ (S_d + 1)/(8 pi) + (B_d + li(2)) / (100 ln 10^4) ].

Usage: python3 rh_constants.py EXACT.json KMAX OUT.json
"""
import json
import math
import sys

import mpmath as mp

mp.mp.dps = 50
L = mp.log(10)
LI2 = mp.li(2)
SCH_X0 = 2657


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return flags


def main() -> int:
    exact = json.load(open(sys.argv[1]))["pi"]
    kmax = int(sys.argv[2])
    out = {}

    # pi(x) for x < 3000
    flags = sieve(3000)
    pi_small = [0] * 3001
    c = 0
    for x in range(3001):
        c += flags[x]
        pi_small[x] = c

    def Delta(x):
        return mp.mpf(pi_small[x]) - mp.li(x)

    # M0 = sup_{2 <= x < 2657} |Delta(x)|; Delta < 0 there, so sup at left limits of primes.
    primes = [p for p in range(2, SCH_X0 + 1) if flags[p]]
    m0 = mp.mpf(0)
    sign_ok = True
    for i, p in enumerate(primes):
        left = mp.li(p) - i  # li(p) - pi(p-)
        m0 = max(m0, left)
        if pi_small[p] - mp.li(p) >= 0:
            sign_ok = False
    m0 = max(m0, mp.li(SCH_X0) - pi_small[SCH_X0 - 1])
    out["M0"] = float(m0)
    out["E_negative_on_primes_below_2657"] = sign_ok

    # Per-digit constants
    per_d = {}
    C = mp.mpf(0)
    denom = 100 * mp.log(mp.mpf(10) ** 4)
    for d in range(1, 10):
        dprime = 1 if d in (2, 3, 5, 7) else 0
        lo = max(d, 2)
        delta = dprime - (mp.li(d + 1) - mp.li(lo))
        small = []
        for k in (1, 2, 3):
            for x in (d * 10 ** k, (d + 1) * 10 ** k):
                if x < SCH_X0:
                    small.append(x)
        Bd = abs(delta) + sum(abs(Delta(x)) for x in small)
        Sd = 2 + (mp.sqrt(d) + mp.sqrt(d + 1)) / (mp.sqrt(10) - 1)
        Cd = (Sd + 1) / (8 * mp.pi) + (Bd + LI2) / denom
        per_d[d] = {"delta": float(delta), "small_endpoints": small, "B": float(Bd), "S": float(Sd), "C": float(Cd)}
        C = max(C, Cd)
    out["per_digit"] = per_d
    out["C"] = float(C)
    C_round = math.ceil(float(C) * 100) / 100
    out["C_stated"] = C_round

    # pi(N) >= N/ln N for N >= 10^4 under RH: li(N) - N/lnN - N/ln^2 N increasing (derivative 2/ln^3 N),
    # and sqrt(N) >= ln^3 N/(8 pi) for N >= 10^4 (sqrt(N)/ln^3 N increasing for ln N > 6).
    N4 = mp.mpf(10) ** 4
    g = mp.li(N4) - N4 / mp.log(N4) - N4 / mp.log(N4) ** 2
    out["li_lower_margin_at_1e4"] = float(g)
    out["sqrtN_minus_ln3N_over_8pi_at_1e4"] = float(mp.sqrt(N4) - mp.log(N4) ** 3 / (8 * mp.pi))

    # Exact gaps at decade endpoints, against the bound
    rows = {}
    K = 4
    while str(10 ** K) in exact:
        piN = exact[str(10 ** K)]
        N = mp.mpf(10) ** K
        Itot = mp.li(N) - LI2
        best = mp.mpf(0)
        for d in range(1, 10):
            tot = 1 if d in (2, 3, 5, 7) else 0
            Id = mp.mpf(0)
            for k in range(0, K):
                a = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
                b = mp.mpf(d + 1) * mp.mpf(10) ** k
                if b > a:
                    Id += mp.li(b) - mp.li(a)
                if k >= 1:
                    tot += exact[str((d + 1) * 10 ** k)] - exact[str(d * 10 ** k)]
            best = max(best, abs(mp.mpf(tot) / piN - Id / Itot))
        bound = C_round * mp.log(N) ** 2 / mp.sqrt(N)
        rows[K] = {"gap": float(best), "bound": float(bound), "ratio": float(bound / best)}
        K += 1
    out["endpoint_gap_vs_bound"] = rows

    # Corollary 3.2 [cor:effective]: K * max_d |Delta_d| < 0.06 for K >= 15 under RH.
    # Model values K * max_d |rho_d - 1/9| for K = 1..kmax, cumulative over decades.
    Id = {d: mp.mpf(0) for d in range(1, 10)}
    model = {}
    worst = None
    for K in range(1, kmax + 1):
        k = K - 1
        for d in range(1, 10):
            a = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
            b = mp.mpf(d + 1) * mp.mpf(10) ** k
            if b > a:
                Id[d] += mp.li(b) - mp.li(a)
        tot = sum(Id.values())
        m = max(abs(Id[d] / tot - mp.mpf(1) / 9) for d in Id)
        N = mp.mpf(10) ** K
        gapK = C_round * mp.log(N) ** 2 / mp.sqrt(N) if K >= 4 else mp.inf
        margin = mp.mpf("0.06") - K * (m + gapK)
        model[K] = {"K_model": float(K * m), "K_gapbound": float(K * gapK) if K >= 4 else None, "margin": float(margin)}
        if K >= 16 and (worst is None or margin < worst[1]):
            worst = (K, margin)
    out["model"] = {K: model[K] for K in model if K <= 60 or K % 50 == 0}
    # K = 15 is covered by exact counts only (its RH margin is negative); the RH argument starts at K = 16.
    out["E3_margin_K15"] = model[15]["margin"]
    out["E3_min_margin_K16_to_kmax"] = {"K": worst[0], "margin": float(worst[1])}
    out["E3_all_positive_K16_to_kmax"] = all(model[K]["margin"] > 0 for K in range(16, kmax + 1))
    out["model_monotone_decreasing_K2_to_kmax"] = all(
        model[K]["K_model"] < model[K - 1]["K_model"] for K in range(3, kmax + 1))

    # Lemma (K >= 1000): |K(rho_d - 1/9) - c_d| <= 0.44/K (SI Lemma A.9 [SI:lem:esm_dusart_tail]). Report the actual value at kmax.
    cd = {d: (10 * L - 9 * ((d + 1) * mp.log(d + 1) - d * mp.log(d))) / (81 * L) for d in range(1, 10)}
    tot = sum(Id.values())
    dev = max(abs(kmax * (Id[d] / tot - mp.mpf(1) / 9) - cd[d]) for d in Id)
    out["lemma_check"] = {"K": kmax, "max_dev": float(dev), "bound_0.44_over_K": 0.44 / kmax}

    # Exact endpoint check of the threshold (unconditional)
    exK = {}
    K = 1
    while str(10 ** K) in exact:
        piN = exact[str(10 ** K)]
        best = 0.0
        for d in range(1, 10):
            tot = 1 if d in (2, 3, 5, 7) else 0
            for k in range(1, K):
                tot += exact[str((d + 1) * 10 ** k)] - exact[str(d * 10 ** k)]
            best = max(best, abs(tot / piN - 1 / 9))
        exK[K] = K * best
        K += 1
    out["exact_K_maxDelta"] = exK
    out["exact_holds"] = [K for K in exK if exK[K] < 0.06]
    out["exact_fails"] = [K for K in exK if exK[K] >= 0.06]

    with open(sys.argv[3], "w") as fh:
        json.dump(out, fh, indent=1)
    print("M0 =", round(out["M0"], 4), " Delta<0 below 2657:", sign_ok)
    for d in per_d:
        print(d, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in per_d[d].items()})
    print("C =", out["C"], "-> stated", C_round)
    print("li margin at 1e4:", out["li_lower_margin_at_1e4"], " sqrt condition:", out["sqrtN_minus_ln3N_over_8pi_at_1e4"])
    print("bound/gap ratios:", {k: round(v["ratio"]) for k, v in rows.items()})
    print("E3 margin K=15 (RH route):", out["E3_margin_K15"])
    print("E3 min margin K>=16:", out["E3_min_margin_K16_to_kmax"], "all positive:", out["E3_all_positive_K16_to_kmax"],
          " model monotone:", out["model_monotone_decreasing_K2_to_kmax"])
    print("lemma check:", out["lemma_check"])
    print("exact holds:", out["exact_holds"], " fails:", out["exact_fails"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
