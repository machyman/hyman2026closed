#!/usr/bin/env python3
"""n2_optimal_truncation.py -- truncation of the li-model series near its least term (S37c, N2).

Claim (SI Proposition A.25 [SI:prop:esm_trunc], N2): for a bounded weight f, a fixed phase eta and N = eta 10^K, lambda = ln N,
    | rho_f(N) - sum_{n < M} b_n lambda^-n | <= C_{f,eta} lambda / N,   M = floor(lambda),
with b_n = n! t_n.  The proof splits the error into
    X_g = num - sum_{n<M} n! mu_n lambda^{-n-1}   (num = I_f(N)/N), claimed |X_g| <= C e^-lambda,
    X_1 = den - sum_{n<M} n! lambda^{-n-1}        (den = I(N)/N),   claimed |X_1| <= C e^-lambda,
    Q   = N_M - D_M B_M  (truncated Cauchy product), claimed |Q| <= 3 T M!/lambda^M, T = max |t_n|.

Checks, per case and K = 4, 6, ..., 30:
  A. err N / lambda at M = floor(lambda) stays bounded (|.| < 3) and does not grow with K;
  B. e^lambda X_g and e^lambda X_1 bounded; e^lambda X_1 -> -li(2);
  C. |Q| <= 3 T M!/lambda^M;
  D. least term / (lambda / N) against |tau| sqrt(2 pi / lambda) (tau != 0 cases).
Controls:
  half: truncation at M = floor(lambda / 2) must violate A by orders of magnitude;
  --plant: t_n perturbed by 1e-3 / (n + 1)^2 for n >= 1; A must then fail.

Usage: python3 -I n2_optimal_truncation.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 70
L = mp.log(10)
NMAX = 80
KS = range(4, 31, 2)


def mu(pieces, eta, nmax):
    """Gamma moments E f(S(eta e^-Gamma_n)), n <= nmax, at the working precision.

    S44 (round-9 RAAR-14-01): ln 10 is taken at the current precision, and the sum over periods runs until the
    omitted Gamma tail is below 10^-(dps + 10) relative to sup|f|, so the tail cannot reach the digits that an
    error amplified by N/lambda depends on.  The bound is checked, not assumed.
    """
    Lw = mp.log(10)
    le = mp.log(eta)
    fmax = max(abs(v) for _, _, v in pieces)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 10))
    out = []
    for n in range(nmax + 1):
        imax = int((2 * n + (mp.mp.dps + 20) * 2.303 + 50) / float(Lw)) + 2
        tail = fmax * mp.gammainc(n + 1, imax * Lw, mp.inf, regularized=True)
        assert tail < tol, ("Gamma tail too large", n, tail)
        tot = mp.mpf(0)
        for i in range(0, imax + 1):
            for a, b, v in pieces:
                lo, hi = le + i * Lw - mp.log(b), le + i * Lw - mp.log(a)
                lo = max(lo, mp.mpf(0))
                if hi > lo:
                    tot += v * mp.gammainc(n + 1, lo, hi, regularized=True)
        out.append(tot)
    return out


def t_from(m):
    t = []
    for n, x in enumerate(m):
        t.append(x - sum(t[j] / mp.binomial(n, j) for j in range(n)))
    return t


def li_parts(pieces, eta, K):
    N = eta * mp.mpf(10) ** K
    num = mp.mpf(0)
    for k in range(0, K + 1):
        for a, b, v in pieces:
            lo, hi = max(a * mp.mpf(10) ** k, mp.mpf(2)), min(b * mp.mpf(10) ** k, N)
            if hi > lo:
                num += v * (mp.li(hi) - mp.li(lo))
    return num / N, (mp.li(N) - mp.li(2)) / N


def A_eta(pieces, eta):
    full = sum(v * (b - a) for a, b, v in pieces) / 9
    part = sum(v * max(mp.mpf(0), min(b, eta) - a) for a, b, v in pieces)
    return (full + part) / eta


def j2_pieces():
    one = mp.mpf(1)
    a, b = [], []
    for d in (1, 2, 3):
        p = [(mp.mpf(d), mp.mpf(d + 1), one)]
        m = mu(p, one, 1)
        A = one / 9
        a.append(mp.log10(mp.mpf(d + 1) / d) - A)
        b.append(m[1] - m[0])              # t_1 = mu_1 - t_0, t_0 = mu_0 = 1/9 (S40 fix of VEE-001)
    w = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    m = max(abs(x) for x in w)
    pieces = [(mp.mpf(d), mp.mpf(d + 1), w[i] / m) for i, d in enumerate((1, 2, 3))]
    t = t_from(mu(pieces, one, 2))
    Lf = sum(v * mp.log(bb / aa) for aa, bb, v in pieces) / L
    tau = Lf - t[0]
    assert abs(tau) < mp.mpf("1e-40") and abs(t[1]) < mp.mpf("1e-40") and abs(t[2]) > mp.mpf("1e-6"), (tau, t[1], t[2])
    J2INFO.update({"weights": [mp.nstr(v, 15) for _, _, v in pieces], "tau": mp.nstr(tau, 5), "t1": mp.nstr(t[1], 5),
                   "t2": mp.nstr(t[2], 15)})
    return pieces


J2INFO = {}


def analyse(pieces, eta, plant):
    Lf = sum(v * mp.log(b / a) for a, b, v in pieces) / L
    tau = Lf - A_eta(pieces, eta)
    m = mu(pieces, eta, NMAX)
    t = t_from(m)
    if plant:
        t = [t[0]] + [t[n] + mp.mpf("1e-3") / (n + 1) ** 2 for n in range(1, NMAX + 1)]
    T = max(abs(x) for x in t[:NMAX + 1])
    rows = []
    for K in KS:
        N = eta * mp.mpf(10) ** K
        lam = mp.log(N)
        M = int(mp.floor(lam))
        num, den = li_parts(pieces, eta, K)
        rho = num / den
        bterm = [t[n] * mp.factorial(n) / lam ** n for n in range(NMAX + 1)]
        BM = mp.fsum(bterm[:M])
        err = rho - BM
        Mh = int(mp.floor(lam / 2))
        err_half = rho - mp.fsum(bterm[:Mh])
        NM = mp.fsum(mp.factorial(n) * m[n] / lam ** n for n in range(M))
        DM = mp.fsum(mp.factorial(n) / lam ** n for n in range(M))
        Xg = num - NM / lam
        X1 = den - DM / lam
        Q = NM - DM * BM if not plant else mp.nan
        aM = mp.factorial(M) / lam ** M
        nstar = min(range(1, NMAX + 1), key=lambda n: abs(bterm[n]))
        rows.append({"K": K, "M": M, "n_star": nstar,
                     "err": mp.nstr(err, 6), "err_N_over_lambda": mp.nstr(err * N / lam, 6),
                     "err_half_N_over_lambda": mp.nstr(err_half * N / lam, 4),
                     "eX_g": mp.nstr(Xg * N, 6), "eX_1": mp.nstr(X1 * N, 6),
                     "Q_over_3TaM": mp.nstr(abs(Q) / (3 * T * aM), 4) if not plant else None,
                     "least_term_over_lambda_N": mp.nstr(abs(bterm[nstar]) * N / lam, 4),
                     "tau_sqrt_2pi_over_lambda": mp.nstr(abs(tau) * mp.sqrt(2 * mp.pi / lam), 4)})
    e = [abs(mp.mpf(r["err_N_over_lambda"])) for r in rows]
    eh = [abs(mp.mpf(r["err_half_N_over_lambda"])) for r in rows]
    checkA = "PASS" if (max(e) < 3 and max(e[-4:]) <= 1.5 * max(e[:4]) + 0.2) else "FAIL"
    half = "VIOLATES (control works)" if (eh[-1] > 10 * max(e) and eh[-1] > 5 * eh[0]) else "does not violate (control weak)"
    exg = [abs(mp.mpf(r["eX_g"])) for r in rows]
    ex1 = [mp.mpf(r["eX_1"]) for r in rows]
    # e^lambda X_1 = -li(2) + O(lambda^-1/2): oscillation of the Ei truncation with the phase of M - lambda
    okB1 = all(abs(x + mp.li(2)) <= mp.mpf("1.5") * mp.sqrt(2 * mp.pi / (mp.log(eta) + K * L)) for x, K in zip(ex1, KS))
    checkB = "PASS" if (max(exg) < 10 and okB1) else "FAIL"
    lt = mp.mpf(rows[-1]["least_term_over_lambda_N"]) / mp.mpf(rows[-1]["tau_sqrt_2pi_over_lambda"]) if abs(tau) > 1e-20 else None
    checkD = ("PASS" if 0.8 <= lt <= 1.2 else "FAIL") if lt is not None else "n/a (tau = 0)"
    checkC = ("PASS" if all(mp.mpf(r["Q_over_3TaM"]) <= 1 for r in rows) else "FAIL") if not plant else "n/a"
    return {"eta": mp.nstr(eta, 8), "L_f": mp.nstr(Lf, 12), "tau": mp.nstr(tau, 12), "T_max_abs_t": mp.nstr(T, 8),
            "check_A_bounded": checkA, "control_half": half, "check_B_Xg_X1": checkB, "check_C_Q": checkC,
            "check_D_least_term": checkD, "least_term_ratio_K30": mp.nstr(lt, 4) if lt is not None else None,
            "err_N_over_lambda_range": [mp.nstr(min(e), 4), mp.nstr(max(e), 4)],
            "eX1_last_vs_minus_li2": [rows[-1]["eX_1"], mp.nstr(-mp.li(2), 8)], "rows": rows}


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    one = mp.mpf(1)
    cases = [("digit1_eta1", [(one, mp.mpf(2), one)], one),
             ("digit9_eta1", [(mp.mpf(9), mp.mpf(10), one)], one),
             ("digits1to4_eta1", [(one, mp.mpf(5), one)], one),
             ("j2_weight_eta1", j2_pieces(), one),
             ("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5"))]
    rep = {"plant": plant, "claim": "|rho_f(N) - sum_{n<floor(lambda)} b_n lambda^-n| <= C lambda/N", "cases": {}}
    for name, p, eta in cases:
        r = analyse(p, eta, plant)
        rep["cases"][name] = r
        print(f"{name:16s} tau={r['tau']:>16s} A={r['check_A_bounded']} range={r['err_N_over_lambda_range']} "
              f"B={r['check_B_Xg_X1']} C={r['check_C_Q']} D={r['check_D_least_term']} half={r['control_half']}")
    rep["j2_weight_check"] = J2INFO
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402  (S44: exit status from the report's verdicts)
    sys.exit(check_exit.finish(sys.argv))
