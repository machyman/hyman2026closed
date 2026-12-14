#!/usr/bin/env python3
"""d_constant.py -- the constant of the truncation error (S41, INV D; main Open Problem 2 of v1_20_0).

Claim: for bounded f, fixed eta, N = eta 10^K, lambda = ln N, M = floor(lambda),
    (N/lambda) (rho_f(N) - sum_{n<M} b_n lambda^-n) = D(f, eta) + O(lambda^-1/2),
    D(f, eta) = C_f + li(2) A_eta(f),
    C_f = int_a^inf (G(v) - G(-v)) dv/v + int_0^a [G(v)(1 - e^v) + G(-v)(e^-v - 1)] dv/v + int_a^inf G(-v) e^-v dv/v,
with a = ln 2 and G(v) = f(S(e^v)).  C_f does not depend on eta, and C_1 = -li(2).

Part 1 evaluates C_f for step weights (exact logarithms per interval, E_1 differences, and an mpmath.nsum tail of the
conditionally convergent first integral, paired period by period).  Part 2 compares C_f + li(2) A_eta with the
direct error (N/lambda)(rho_f - B_M) from logarithmic integrals for K = 20, 30, 40, 50, 60.  Controls: C_1 = -li(2)
(f = 1), sum over the nine digit indicators of C_d = -li(2), and a planted fault (the Benford mean L_f in place of A_eta) must fail whenever tau != 0.

Usage: python3 -I d_constant.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 100      # K = 60 needs more than 60 + log10(lambda) digits
L = mp.log(10)
A_LOW = mp.log(2)
KC = 60          # periods summed explicitly before the paired tail


def G(pieces, s):
    """f at significand s in [1, 10)."""
    return mp.fsum(v for a, b, v in pieces if a <= s < b)


def C_f(pieces):
    a = A_LOW
    # T1: int_a^inf (G(v) - G(-v)) dv / v
    t1 = mp.mpf(0)
    for k in range(0, KC + 1):                     # G(v): v in [k l + ln a_i, k l + ln b_i)
        for ai, bi, vi in pieces:
            lo, hi = max(k * L + mp.log(ai), a), k * L + mp.log(bi)
            if hi > lo:
                t1 += vi * mp.log(hi / lo)
    for k in range(1, KC + 1):                     # G(-v): v in (k l - ln b_i, k l - ln a_i]
        for ai, bi, vi in pieces:
            lo, hi = max(k * L - mp.log(bi), a), k * L - mp.log(ai)
            if hi > lo:
                t1 -= vi * mp.log(hi / lo)

    def tail(k):
        return mp.fsum(vi * (mp.log((k * L + mp.log(bi)) / (k * L + mp.log(ai)))
                             - mp.log((k * L - mp.log(ai)) / (k * L - mp.log(bi)))) for ai, bi, vi in pieces)
    t1 += mp.nsum(tail, [KC + 1, mp.inf])
    # T2: int_0^a [G(v)(1 - e^v) + G(-v)(e^-v - 1)] dv / v, split at the jumps of e^v and 10 e^-v
    cuts = {mp.mpf(0), a}
    for ai, bi, _ in pieces:
        for s in (ai, bi):
            for v in (mp.log(s), L - mp.log(s)):
                if 0 < v < a:
                    cuts.add(v)
    cuts = sorted(cuts)
    t2 = mp.mpf(0)
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2
        g1, g2 = G(pieces, mp.e ** mid), G(pieces, 10 * mp.e ** (-mid))
        t2 += mp.quad(lambda v: (g1 * (1 - mp.e ** v) + g2 * (mp.e ** (-v) - 1)) / v, [lo, hi])
    # T3: int_a^inf G(-v) e^-v dv / v = sum over intervals of E_1 differences
    t3 = mp.mpf(0)
    for k in range(1, 400):
        for ai, bi, vi in pieces:
            lo, hi = max(k * L - mp.log(bi), a), k * L - mp.log(ai)
            if hi > lo:
                t3 += vi * (mp.e1(lo) - mp.e1(hi))
    return t1 + t2 + t3, (t1, t2, t3)


def direct(pieces, eta, Ks, nmax):
    t = n2.t_from(n2.mu(pieces, eta, nmax))
    out = {}
    for K in Ks:
        N = eta * mp.mpf(10) ** K
        lam = mp.log(N)
        M = int(mp.floor(lam))
        num, den = n2.li_parts(pieces, eta, K)
        BM = mp.fsum(t[n] * mp.factorial(n) / lam ** n for n in range(M))
        out[K] = (num / den - BM) * N / lam
    return out


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    li2 = mp.li(2)
    one = mp.mpf(1)
    rep = {"plant": plant, "li2": mp.nstr(mp.li(2), 15), "digits": {}, "checks": {}}
    Cs = {}
    for d in range(1, 10):
        Cs[d], parts = C_f([(mp.mpf(d), mp.mpf(d + 1), one)])
        rep["digits"][d] = {"C": mp.nstr(Cs[d], 15), "D_eta1": mp.nstr(Cs[d] + li2 / 9, 15),
                            "D_eta2.5": mp.nstr(Cs[d] + li2 * n2.A_eta([(mp.mpf(d), mp.mpf(d + 1), one)], mp.mpf("2.5")), 15)}
        print(f"d={d}: C = {mp.nstr(Cs[d], 12)}, D(1) = {rep['digits'][d]['D_eta1']}, D(2.5) = {rep['digits'][d]['D_eta2.5']}")
    C1, _ = C_f([(one, mp.mpf(10), one)])
    rep["control_C_of_1_plus_li2"] = mp.nstr(C1 + mp.li(2), 5)
    rep["control_sum_C_d_plus_li2"] = mp.nstr(mp.fsum(Cs.values()) + mp.li(2), 5)
    print("control C(1) + li(2) =", rep["control_C_of_1_plus_li2"], "; sum C_d + li(2) =", rep["control_sum_C_d_plus_li2"])
    Ks = (20, 30, 40, 50, 60)
    j2 = n2.j2_pieces()
    cases = [("digit1_eta1", [(one, mp.mpf(2), one)], one), ("digit9_eta1", [(mp.mpf(9), mp.mpf(10), one)], one),
             ("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5")), ("digits1to4_eta1", [(one, mp.mpf(5), one)], one),
             ("j2_weight_eta1", j2, one)]
    allok = True
    for name, p, eta in cases:
        C, _ = C_f(p)
        mean = n2.A_eta(p, eta)
        if plant:      # planted fault: the Benford mean L_f in place of the cutoff mean A_eta (identical when tau = 0)
            mean = sum(v * mp.log(b / a) for a, b, v in p) / L
        D = C + li2 * mean
        dv = direct(p, eta, Ks, 150)
        scaled = {K: (dv[K] - D) * mp.sqrt(mp.log(eta) + K * L) for K in Ks}
        ok = max(abs(x) for x in scaled.values()) < mp.mpf("0.5")
        allok &= ok
        rep["checks"][name] = {"D": mp.nstr(D, 12), "direct": {K: mp.nstr(dv[K], 10) for K in Ks},
                               "sqrt_lambda_times_gap": {K: mp.nstr(scaled[K], 5) for K in Ks}, "pass": ok}
        print(f"{name:16s} D = {mp.nstr(D, 10)}; direct K=60: {mp.nstr(dv[60], 10)}; sqrt(lam)*gap: "
              f"{[mp.nstr(scaled[K], 4) for K in Ks]} -> {'PASS' if ok else 'FAIL'}")
    rep["all_pass"] = allok
    print("ALL PASS" if allok else "SOME FAIL")
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402  (S44: exit status from the report's verdicts)
    sys.exit(check_exit.finish(sys.argv))
