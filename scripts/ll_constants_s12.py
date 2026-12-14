#!/usr/bin/env python3
"""Luque-Lacasa constants (Theorem 4.1 [thm:ll_constants]) and the exact zero digit law, at high precision.

Conventions (manuscript): GBL(alpha), p_d(alpha) = ((d+1)^alpha - d^alpha)/(10^alpha - 1),
alpha = 0 Benford, alpha = 1 uniform; p'_d, p''_d are alpha-derivatives at alpha = 1.
Luque-Lacasa (arXiv:0811.3302): primes alpha_LL = 1 - alpha = 1/(ln N - a), a = 1.10 +/- 0.05 (eq. 3.2);
zeros (density x^alpha_LL, eq. 3.4) alpha_LL = alpha - 1 = 1/(ln T - a), a = 2.92 +/- 0.05;
their heuristic (eq. 5.4) gives a_zeta = a + log(2 pi). Estimator: method of moments (their App. A).

1. kappa = (1/2) sum d p''_d / sum d p'_d, a_p = 1 - kappa, a_zeta = 1 + ln(2 pi) - kappa.
2. Exact zero law: the smooth zero count Nbar(T) = (T/2pi) ln(T/2pi) - T/2pi + 7/8, summed over the
   digit-d intervals of [10, 10^K), gives proportions 1/9 + p'_d / ln(T/(2 pi e)) up to O(K 10^-K).
3. Method-of-moments a(K): primes from the li-model rho_d(10^K) (K = 6..400) and from exact counts
   (ll_moments.json, K = 6..18); zeros from the smooth count (K = 4..40).

Usage: python3 ll_constants_s12.py LL_MOMENTS.json OUT.json
"""
import json
import sys

import mpmath as mp

sys.path.insert(0, __file__.rsplit("/", 1)[0])

mp.mp.dps = 40
L = mp.log(10)
DIG = range(1, 10)


def A(d):
    return (d + 1) * mp.log(d + 1) - d * mp.log(d)


def B(d):
    return (d + 1) * mp.log(d + 1) ** 2 - d * mp.log(d) ** 2


def p1(d):
    return (9 * A(d) - 10 * L) / 81


def p2(d):
    return (9 * B(d) - 10 * L ** 2) / 81 - 20 * L * (9 * A(d) - 10 * L) / 729


def gbl(alpha, d):
    return ((d + 1) ** alpha - d ** alpha) / (mp.mpf(10) ** alpha - 1)


def mean_gbl(alpha):
    return mp.fsum(d * gbl(alpha, d) for d in DIG)


def mom_alpha(mean, guess):
    return mp.findroot(lambda a: mean_gbl(a) - mean, guess)


def main() -> int:
    exact_fits = json.load(open(sys.argv[1]))["fits"]
    out = {}
    S1 = mp.fsum(d * p1(d) for d in DIG)
    S2 = mp.fsum(d * p2(d) for d in DIG)
    kappa = S2 / (2 * S1)
    a_p = 1 - kappa
    a_z = 1 + mp.log(2 * mp.pi) - kappa
    out["kappa"] = mp.nstr(kappa, 15)
    out["a_p"] = mp.nstr(a_p, 15)
    out["a_zeta"] = mp.nstr(a_z, 15)
    out["a_zeta_minus_a_p"] = mp.nstr(a_z - a_p, 15)
    out["ln_2pi"] = mp.nstr(mp.log(2 * mp.pi), 15)
    out["sigmas_from_LL"] = {"primes": float((a_p - mp.mpf("1.10")) / mp.mpf("0.05")),
                             "zeros": float((a_z - mp.mpf("2.92")) / mp.mpf("0.05"))}
    # Identity c_d^(2) = (p''_d - p'_d)/L^2 (elementwise), with c_d^(2) from Proposition 2.3 [prop:second_order]
    c2 = {d: mp.mpf(110) / 729 + (10 - 20 * A(d)) / (81 * L) + (B(d) - A(d)) / (9 * L ** 2) for d in DIG}
    out["identity_c2_max_err"] = float(max(abs(c2[d] - (p2(d) - p1(d)) / L ** 2) for d in DIG))
    # least-squares constant: residual p''_d/2 - (1 - a) p'_d, minimized over a
    one_minus_a = mp.fsum(p1(d) * p2(d) for d in DIG) / (2 * mp.fsum(p1(d) ** 2 for d in DIG))
    a_ls = 1 - one_minus_a
    res = [p2(d) / 2 - one_minus_a * p1(d) for d in DIG]
    c2n = mp.sqrt(mp.fsum(c2[d] ** 2 for d in DIG))
    out["a_least_squares"] = mp.nstr(a_ls, 12)
    out["ls_rel_residual"] = float(mp.sqrt(mp.fsum(r ** 2 for r in res)) / L ** 2 / c2n)
    print("identity c2 = (p2-p1)/L^2: max err", out["identity_c2_max_err"], " a_LS", out["a_least_squares"],
          " LS rel residual", round(out["ls_rel_residual"], 4))
    print("kappa", out["kappa"], " a_p", out["a_p"], " a_zeta", out["a_zeta"], " diff", out["a_zeta_minus_a_p"])

    # 2. exact zero law
    def Nbar(T):
        return T / (2 * mp.pi) * mp.log(T / (2 * mp.pi)) - T / (2 * mp.pi) + mp.mpf(7) / 8

    zlaw = {}
    zfit = {}
    guess = mp.mpf("1.2")
    for K in range(3, 41):
        cnt = {}
        for d in DIG:
            cnt[d] = mp.fsum(Nbar(mp.mpf(d + 1) * mp.mpf(10) ** k) - Nbar(mp.mpf(d) * mp.mpf(10) ** k) for k in range(1, K))
        tot = mp.fsum(cnt.values())
        T = mp.mpf(10) ** K
        Lam = mp.log(T / (2 * mp.pi * mp.e))
        dev = max(abs(cnt[d] / tot - (mp.mpf(1) / 9 + p1(d) / Lam)) for d in DIG)
        zlaw[K] = {"max_dev": float(dev), "K_10^-K": float(K * mp.mpf(10) ** (-K))}
        if K >= 4:
            mean = mp.fsum(d * cnt[d] for d in DIG) / tot
            al = mom_alpha(mean, guess)
            guess = al
            zfit[K] = float(mp.log(T) - 1 / (al - 1))
    out["zero_law"] = zlaw
    out["zero_a_K"] = zfit
    print("zero law max dev K=6,10,20:", [zlaw[k]["max_dev"] for k in (6, 10, 20)])
    print("zero a(K) K=6,10,20,40:", [round(zfit[k], 5) for k in (6, 10, 20, 40)])

    # 3. prime a(K) from the li-model, cumulative over decades
    Id = {d: mp.mpf(0) for d in DIG}
    pfit = {}
    guess = mp.mpf("0.9")
    kset = set(range(6, 61)) | {80, 100, 150, 200, 300, 400}
    for K in range(1, 401):
        k = K - 1
        for d in DIG:
            a = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
            b = mp.mpf(d + 1) * mp.mpf(10) ** k
            if b > a:
                Id[d] += mp.li(b) - mp.li(a)
        if K in kset:
            tot = mp.fsum(Id.values())
            mean = mp.fsum(d * Id[d] for d in DIG) / tot
            al = mom_alpha(mean, guess)
            guess = al
            pfit[K] = float(K * L - 1 / (1 - al))
    out["prime_model_a_K"] = pfit
    out["prime_exact_a_K"] = {int(k): v["a_K"] for k, v in exact_fits.items()}
    print("prime model a(K) K=6,12,18,100,400:", [round(pfit[k], 5) for k in (6, 12, 18, 100, 400)])
    print("prime exact a(K) K=6,12,18:", [round(exact_fits[str(k)]["a_K"], 5) for k in (6, 12, 18)])
    with open(sys.argv[2], "w") as fh:
        json.dump(out, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
