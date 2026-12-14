#!/usr/bin/env python3
"""Luque-Lacasa constants by the method of moments (their estimator, arXiv:0811.3302 App. A).

Primes. Convention of the manuscript: GBL(alpha) with alpha = 0 Benford, 1 uniform;
Luque-Lacasa write alpha_LL = 1 - alpha = 1/(ln N - a). Matching the mean leading
digit of the prime expansion 1/9 + c1/K + c2/K^2 to that of GBL(1 - eps),
eps = 1/(KL) + a/(KL)^2, gives
    a_MoM = [ (1/2) sum d p''_d - L^2 sum d c2_d ] / sum d p'_d.
Zeros. The smooth zero-counting density (1/2pi) ln(t/2pi) gives, at T = 10^K and up to
exponentially small terms, rho^zeta_d = 1/9 + p'_d / lambda with lambda = ln(T/(2 pi e)).
Matching means with GBL(1 + delta), delta = 1/(lambda + kappa), gives
    a_zeta = 1 + ln(2 pi) - kappa,  kappa = (1/2) sum d p''_d / sum d p'_d.
Also: method-of-moments alpha fitted to exact prime data at each 10^K, and implied a(K).

Usage: python3 ll_moments.py COMPARE.json OUT.json
"""
import json
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from asymptotics import rho_coeffs  # noqa: E402
from luque_lacasa import derivs, gbl  # noqa: E402

L = math.log(10)


def mean_digit_gbl(alpha):
    return sum(d * gbl(alpha, d) for d in range(1, 10))


def mom_alpha(mean):
    lo, hi = 0.0, 1.0  # mean digit increases with alpha (Theorem 4.3 of v1_14_0; [VERIFY: no numbered result in v1_39_1])
    for _ in range(200):
        mid = (lo + hi) / 2
        if mean_digit_gbl(mid) < mean:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main() -> int:
    c = rho_coeffs(3)
    c2 = {d: float(c[d][2]) for d in range(1, 10)}
    P1 = {d: derivs(d)[0] for d in range(1, 10)}
    P2 = {d: derivs(d)[1] for d in range(1, 10)}
    sdp1 = sum(d * P1[d] for d in P1)
    sdp2 = sum(d * P2[d] for d in P2)
    sdc2 = sum(d * c2[d] for d in c2)
    a_mom = (0.5 * sdp2 - L ** 2 * sdc2) / sdp1
    kappa = 0.5 * sdp2 / sdp1
    a_zeta = 1 + math.log(2 * math.pi) - kappa
    print(f"primes: asymptotic Luque-Lacasa constant (method of moments) a = {a_mom:.4f}")
    print(f"zeros:  1 + ln(2 pi) = {1 + math.log(2 * math.pi):.4f}; kappa = {kappa:.4f}; a_zeta (MoM) = {a_zeta:.4f}")
    print(f"difference a_zeta - a_primes = {a_zeta - a_mom:.4f} (ln 2 pi = {math.log(2 * math.pi):.4f})")
    exact = json.load(open(sys.argv[1]))
    fits = {}
    print(" K   alpha_MoM   a(K)")
    for K, row in sorted(exact.items(), key=lambda kv: int(kv[0])):
        K = int(K)
        if K < 3:
            continue
        piN = row["pi"]
        mean = sum(int(d) * v for d, v in row["pid"].items()) / piN
        al = mom_alpha(mean)
        aK = K * L - 1 / (1 - al)
        fits[K] = {"alpha_mom": al, "a_K": aK}
        print(f"{K:2d}   {al:.6f}   {aK:+.4f}")
    json.dump({"a_mom_primes": a_mom, "kappa": kappa, "a_zeta_mom": a_zeta, "fits": fits},
              open(sys.argv[2], "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
