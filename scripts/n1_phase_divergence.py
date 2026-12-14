#!/usr/bin/env python3
"""n1_phase_divergence.py -- divergence of the li-model expansion at a fixed cutoff phase eta (S37b, N1).

For a bounded step weight f on [1,10) and N = eta 10^K, lambda = ln N, the substitution t = N e^{-u} gives
rho_f(N) ~ sum_n b_n lambda^{-n}, with t_n = b_n / n! satisfying
    sum_{j=0}^n t_j / C(n,j) = mu_n(eta) = E g_eta(Gamma_n),   g_eta(u) = f(S(eta e^{-u})),
t_0 = A_eta = [ (1/9) int_1^10 f + int_1^eta f ] / eta, and mu_n -> L_f. Claim: t_n = tau_eta - (tau_eta + t_1)/n + O(n^-2),
tau_eta = L_f - A_eta; if tau_eta = 0 and f is not a.e. constant, t_n C(n,j) -> -t_j.

Checks, for each case:
  A. A_eta against the closed form of P_d(eta) (digit cases);
  B. the n^2 residual of the claimed asymptotic, n = 10, 20, 40, 60;
  C. direct route: rho_f(N) from exact li integrals at K = 8 against the series truncated near its least term;
  D. eta = 1 reproduces the endpoint t_n of ex02_general_weight (digit 1);
  E. tau = 0 phase: n t_n / (-t_1) -> 1.
--plant uses the endpoint mean (1/9) int f in place of A_eta in the prediction; B must then fail for eta != 1.

Usage: python3 -I n1_phase_divergence.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 40
L = mp.log(10)
NMAX = 60


def mu(pieces, eta, nmax):
    """mu_n(eta) = E g_eta(Gamma_n), g_eta(u) = f(S(eta e^-u)); u = ln eta + i l - ln s, i >= 0, u >= 0."""
    le = mp.log(eta)
    out = []
    for n in range(nmax + 1):
        imax = int((n + 25 * (n + 1) ** 0.5 + 80) / float(L)) + 2
        tot = mp.mpf(0)
        for i in range(0, imax + 1):
            for a, b, v in pieces:
                lo, hi = le + i * L - mp.log(b), le + i * L - mp.log(a)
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


def A_eta(pieces, eta):
    full = sum(v * (b - a) for a, b, v in pieces) / 9
    part = sum(v * max(mp.mpf(0), min(b, eta) - a) for a, b, v in pieces)
    return (full + part) / eta


def P_d(d, eta):
    m = int(mp.floor(eta))
    fr = eta - m
    return (1 + 9 * (1 if d < m else 0) + 9 * fr * (1 if d == m else 0)) / (9 * eta)


def rho_direct(pieces, eta, K):
    """rho_f(N) from li integrals: digit pieces over all decades below N."""
    N = eta * mp.mpf(10) ** K
    num = mp.mpf(0)
    for k in range(0, K + 1):
        for a, b, v in pieces:
            lo, hi = max(a * mp.mpf(10) ** k, mp.mpf(2)), min(b * mp.mpf(10) ** k, N)
            if hi > lo:
                num += v * (mp.li(hi) - mp.li(lo))
    return num / (mp.li(N) - mp.li(2))


def analyse(name, pieces, eta, plant, digit=None):
    Lf = sum(v * mp.log(b / a) for a, b, v in pieces) / L
    A = A_eta(pieces, eta)
    tau = Lf - A
    m = mu(pieces, eta, NMAX)
    t = t_from(m)
    res = {"eta": mp.nstr(eta, 10), "A_eta": mp.nstr(A, 15), "L_f": mp.nstr(Lf, 15), "tau_eta": mp.nstr(tau, 15),
           "t0_equals_A": bool(abs(t[0] - A) < mp.mpf(10) ** -25)}
    if digit:
        res["A_eta_equals_P_d"] = bool(abs(A - P_d(digit, eta)) < mp.mpf(10) ** -30)
    target = (sum(v * (b - a) for a, b, v in pieces) / 9 if plant else A)
    tgt_tau = Lf - target
    resid = {n: n * n * (t[n] - tgt_tau + (tgt_tau + t[1]) / n) for n in (10, 20, 40, 60)}
    res["n2_residual"] = {n: mp.nstr(v, 6) for n, v in resid.items()}
    r20, r60 = abs(resid[20]), abs(resid[60])
    res["asymptotic_check"] = "PASS" if (r60 <= 2 * r20 + 1 and r60 < 50) else "FAIL"
    # direct route at K = 8: least-term truncation
    K = 8
    lam = mp.log(eta) + K * L
    terms = [t[n] * mp.factorial(n) / lam ** n for n in range(NMAX + 1)]
    nstar = min(range(1, NMAX + 1), key=lambda n: abs(terms[n]))
    series = sum(terms[:nstar])
    direct = rho_direct(pieces, eta, K)
    res["direct_K8"] = {"rho": mp.nstr(direct, 15), "series_to_least_term": mp.nstr(series, 15),
                        "abs_diff": mp.nstr(abs(direct - series), 3), "n_star": nstar}
    res["direct_check"] = "PASS" if abs(direct - series) < mp.mpf(10) ** -6 else "FAIL"
    res["t"] = {n: mp.nstr(t[n], 12) for n in (1, 2, 10, 40, 60)}
    return res, t


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    d1 = [(mp.mpf(1), mp.mpf(2), mp.mpf(1))]
    d9 = [(mp.mpf(9), mp.mpf(10), mp.mpf(1))]
    low = [(mp.mpf(1), mp.mpf(5), mp.mpf(1))]
    eta0 = mp.mpf(8) / (9 - 9 * mp.log10(2))       # P_1(eta0) = log10 2, eta0 in [1, 2)
    cases = [("digit1_eta1", d1, mp.mpf(1), 1), ("digit1_eta2.5", d1, mp.mpf("2.5"), 1),
             ("digit1_eta7.3", d1, mp.mpf("7.3"), 1), ("digit9_eta5", d9, mp.mpf(5), 9),
             ("digits1to4_eta3.3", low, mp.mpf("3.3"), None), ("digit1_tau0_phase", d1, eta0, 1)]
    rep = {"plant": plant, "cases": {}}
    for name, p, eta, dg in cases:
        res, t = analyse(name, p, eta, plant, dg)
        rep["cases"][name] = res
        if name == "digit1_tau0_phase":
            rep["tau0_eta"] = mp.nstr(eta0, 15)
            rep["tau0_n_t_n_over_minus_t1"] = {n: mp.nstr(n * t[n] / (-t[1]), 8) for n in (10, 20, 40, 60)}
        if name == "digit1_eta1":
            rep["eta1_t_check_vs_endpoint"] = {n: mp.nstr(t[n], 12) for n in (1, 2, 3, 20)}
        print(f"{name:20s} tau={res['tau_eta']:>20s} asym={res['asymptotic_check']} direct={res['direct_check']} "
              f"diff={res['direct_K8']['abs_diff']} n*={res['direct_K8']['n_star']} AeqP={res.get('A_eta_equals_P_d')}")
    print("tau=0 phase:", rep["tau0_n_t_n_over_minus_t1"])
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402  (S44: exit status from the report's verdicts)
    sys.exit(check_exit.finish(sys.argv))
