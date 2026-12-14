#!/usr/bin/env python3
"""next_terms.py -- the next two terms of the truncation error (S45, SI Proposition A.27 [SI:prop:esm_next]).

Claim: for bounded f, fixed eta, N = eta 10^K, lambda = ln N, M = floor(lambda), theta = lambda - M,
    (N/lambda)(rho_f(N) - B_M) = D + sqrt(2 pi) tau (theta - 1/3) / sqrt(lambda) + (li(2) t_1 - D) / lambda + O(lambda^-3/2),
with D = C_f + li(2) A_eta(f) (SI Proposition A.26 [SI:prop:esm_D]) and tau = L_f - A_eta(f).

Checks, per case, R(K) = lambda^{3/2} [E - D - sqrt(2 pi) tau (theta - 1/3)/sqrt(lambda) - (li(2) t_1 - D)/lambda]:
  pass if max |R| over the K grid is below 2 and R shows no trend: |mean R over the last third - mean over the first third| < 0.5.
Grid: digit 1 at eta = 1 for every integer K = 10..60 (theta then sweeps [0, 1)); the other cases at K = 10, 15, ..., 60.
Controls: f = 1 gives E = 0 exactly; --plant drops -D from the 1/lambda coefficient, so lambda^{1/2} D enters R and the
check must fail for every case with D != 0.

Usage: python3 -I next_terms.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d_constant as dc  # noqa: E402  (sets mp.dps = 100)
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 100


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    li2 = mp.li(2)
    one = mp.mpf(1)
    L = mp.log(10)
    cases = [("digit1_eta1", [(one, mp.mpf(2), one)], one, list(range(10, 61))),
             ("digit9_eta1", [(mp.mpf(9), mp.mpf(10), one)], one, list(range(10, 61, 5))),
             ("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5"), list(range(10, 61, 5))),
             ("digits1to4_eta3.3", [(one, mp.mpf(5), one)], mp.mpf("3.3"), list(range(10, 61, 5))),
             ("j2_weight_eta1", n2.j2_pieces(), one, list(range(10, 61, 5)))]
    rep = {"plant": plant, "cases": {}}
    allok = True
    for name, p, eta, Ks in cases:
        C, _ = dc.C_f(p)
        A = n2.A_eta(p, eta)
        Lf = sum(v * mp.log(b / a) for a, b, v in p) / L
        tau = Lf - A
        D = C + li2 * A
        t = n2.t_from(n2.mu(p, eta, 150))
        J = li2 * t[1] - (mp.mpf(0) if plant else D)
        E = dc.direct(p, eta, Ks, 150)
        rows, Rs = [], []
        for K in Ks:
            lam = mp.log(eta) + K * L
            th = lam - mp.floor(lam)
            R = lam ** mp.mpf(1.5) * (E[K] - D - mp.sqrt(2 * mp.pi) * tau * (th - mp.mpf(1) / 3) / mp.sqrt(lam) - J / lam)
            Rs.append(R)
            rows.append({"K": K, "theta": mp.nstr(th, 6), "E": mp.nstr(E[K], 15), "R": mp.nstr(R, 8)})
        k = max(1, len(Rs) // 3)
        trend = abs(mp.fsum(Rs[-k:]) / k - mp.fsum(Rs[:k]) / k)
        ok = bool(max(abs(r) for r in Rs) < 2 and trend < mp.mpf("0.5"))
        allok &= ok
        rep["cases"][name] = {"D": mp.nstr(D, 15), "tau": mp.nstr(tau, 15), "t1": mp.nstr(t[1], 15),
                              "J": mp.nstr(li2 * t[1] - D, 15), "max_abs_R": mp.nstr(max(abs(r) for r in Rs), 6),
                              "trend": mp.nstr(trend, 6), "rows": rows, "pass": ok}
        print(f"{name:18s} D={mp.nstr(D, 10)} J={mp.nstr(li2 * t[1] - D, 10)} max|R|={mp.nstr(max(abs(r) for r in Rs), 4)} "
              f"trend={mp.nstr(trend, 3)} -> {'PASS' if ok else 'FAIL'}")
    # control: the constant weight has E = 0 exactly, and D = tau = t_1 = 0
    c1 = [(one, mp.mpf(10), one)]
    Cc, _ = dc.C_f(c1)
    Dc = Cc + li2 * n2.A_eta(c1, one)
    Ec = dc.direct(c1, one, [20, 40], 150)
    rep["constant_weight"] = {"D": mp.nstr(Dc, 5), "E20": mp.nstr(Ec[20], 5), "E40": mp.nstr(Ec[40], 5),
                              "pass": bool(abs(Dc) < mp.mpf(10) ** -90 and abs(Ec[20]) < mp.mpf(10) ** -40)}
    rep["all_pass"] = bool(allok and rep["constant_weight"]["pass"])
    print("constant weight:", rep["constant_weight"])
    print("ALL PASS" if rep["all_pass"] else "SOME FAIL")
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
