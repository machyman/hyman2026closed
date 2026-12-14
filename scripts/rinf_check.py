#!/usr/bin/env python3
"""rinf_check.py -- the lambda^{-3/2} coefficient of the truncation error (S46, SI Proposition A.28 [SI:prop:esm_rinf]).

Claim: for bounded f, fixed eta, N = eta 10^K, lambda = ln N, M = floor(lambda), theta = lambda - M,
    E = (N/lambda)(rho_f(N) - B_M)
      = D + sqrt(2 pi) tau (theta - 1/3) lambda^-1/2 + (li(2) t_1 - D) lambda^-1 + R_inf(theta) lambda^-3/2 + O(lambda^-2),
    R_inf(theta) = tau c(theta) - sqrt(2 pi) (t_1 + tau)(theta + 2/3),  c(theta) = sqrt(2 pi)(theta^3/6 - theta/12 + 1/540).

Checks:
  1. W = sqrt(lambda) (R - R_inf), with R = lambda^{3/2}(E - first three terms): max |W| < 3 on every case (pass rule).
  2. Scalar part: r(lambda) = li(N) - (N/lambda) sum_{k<M} k! lambda^-k; V = lambda^{5/2}(r - sqrt(2pi)(theta-1/3) lambda^-1/2
     - c(theta) lambda^-3/2) has max |V| < 5 for K = 10..60 at eta = 1 and 2.5 (no lambda^-2 term in r).
  3. Oscillating part: e^lambda X_f - C_f - L_f r, computed from logarithmic integrals, is below e^-lambda for K = 10..30.
  4. Corner terms: lambda (e^lambda Q/lambda / (sqrt(2pi)(t_1 + tau) lambda^-3/2) - 1) stays below 6 in absolute value.
Plant (--plant): R_inf with (theta - 1/3) in place of (theta + 2/3); check 1 must fail in every case with t_1 + tau != 0.

Usage: python3 -I rinf_check.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d_constant as dc  # noqa: E402
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 100
S2P = mp.sqrt(2 * mp.pi)


def c32(th):
    return S2P * (th ** 3 / 6 - th / 12 + mp.mpf(1) / 540)


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    li2, one, L = mp.li(2), mp.mpf(1), mp.log(10)
    cases = [("digit1_eta1", [(one, mp.mpf(2), one)], one, list(range(10, 61))),
             ("digit9_eta1", [(mp.mpf(9), mp.mpf(10), one)], one, list(range(10, 61, 5))),
             ("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5"), list(range(10, 61, 5))),
             ("digits1to4_eta3.3", [(one, mp.mpf(5), one)], mp.mpf("3.3"), list(range(10, 61, 5))),
             ("j2_weight_eta1", n2.j2_pieces(), one, list(range(10, 61, 5)))]
    rep = {"plant": plant, "cases": {}}
    allok = True
    shift = mp.mpf(1) / 3 if plant else -mp.mpf(2) / 3
    for name, p, eta, Ks in cases:
        C, _ = dc.C_f(p)
        A = n2.A_eta(p, eta)
        Lf = sum(v * mp.log(b / a) for a, b, v in p) / L
        tau, D = Lf - A, C + li2 * A
        m = n2.mu(p, eta, 150)
        t = n2.t_from(m)
        rows, Ws, Vs, osc, corner = [], [], [], [], []
        for K in Ks:
            N = eta * mp.mpf(10) ** K
            lam = mp.log(N)
            M = int(mp.floor(lam))
            th = lam - M
            num, den = n2.li_parts(p, eta, K)
            Pf = mp.fsum(mp.factorial(n) * m[n] / lam ** n for n in range(M))
            P1 = mp.fsum(mp.factorial(n) / lam ** n for n in range(M))
            BM = mp.fsum(t[n] * mp.factorial(n) / lam ** n for n in range(M))
            E = (num / den - BM) * N / lam
            R = lam ** mp.mpf(1.5) * (E - D - S2P * tau * (th - mp.mpf(1) / 3) / mp.sqrt(lam) - (li2 * t[1] - D) / lam)
            Rinf = tau * c32(th) - S2P * (t[1] + tau) * (th - shift)
            W = mp.sqrt(lam) * (R - Rinf)
            Ws.append(W)
            r = mp.li(N) - N / lam * P1
            V = lam ** mp.mpf(2.5) * (r - S2P * (th - mp.mpf(1) / 3) / mp.sqrt(lam) - c32(th) / lam ** mp.mpf(1.5))
            Vs.append(V)
            if K <= 30:
                x = num * N - N / lam * Pf - C - Lf * r  # num is I_f/N
                osc.append(abs(x) * mp.exp(lam))
            eQ = N / lam * (BM * P1 - Pf)  # e^lambda Q / lambda = (N/lambda)(D_M B_M - N_M)
            if abs(t[1] + tau) > mp.mpf(10) ** -50:
                corner.append(lam * (eQ / (S2P * (t[1] + tau) * lam ** mp.mpf(-1.5)) - 1))
            rows.append({"K": K, "theta": mp.nstr(th, 6), "R": mp.nstr(R, 8), "R_inf": mp.nstr(Rinf, 8),
                         "W": mp.nstr(W, 6), "V": mp.nstr(V, 6)})
        c1 = bool(max(abs(w) for w in Ws) < 3)
        c2 = bool(max(abs(v) for v in Vs) < 5)
        c3 = bool(max(osc) < 1)
        c4 = bool(not corner or max(abs(c) for c in corner) < 6)
        ok = c1 and c2 and c3 and c4
        allok &= ok
        rep["cases"][name] = {"D": mp.nstr(D, 12), "tau": mp.nstr(tau, 12), "t1": mp.nstr(t[1], 12),
                              "max_abs_W": mp.nstr(max(abs(w) for w in Ws), 5), "max_abs_V": mp.nstr(max(abs(v) for v in Vs), 5),
                              "max_osc_times_e_lambda": mp.nstr(max(osc), 5),
                              "max_abs_corner": mp.nstr(max(abs(c) for c in corner), 5) if corner else "n/a (t1 + tau = 0)",
                              "corner_first_last": [mp.nstr(corner[0], 5), mp.nstr(corner[-1], 5)] if corner else None,
                              "checks": {"W": c1, "V": c2, "osc": c3, "corner": c4}, "rows": rows, "pass": ok}
        print(f"{name:18s} max|W|={mp.nstr(max(abs(w) for w in Ws), 4)} max|V|={mp.nstr(max(abs(v) for v in Vs), 4)} "
              f"osc*e^lam={mp.nstr(max(osc), 3)} corner={rep['cases'][name]['max_abs_corner']} -> {'PASS' if ok else 'FAIL'}")
    rep["all_pass"] = bool(allok)
    print("ALL PASS" if allok else "SOME FAIL")
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
