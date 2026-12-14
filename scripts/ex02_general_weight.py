#!/usr/bin/env python3
"""ex02_general_weight.py -- decade-endpoint expansion of the li-model for a general log-periodic weight (S35b, EX-02).

For a bounded weight f on the significand range [1, 10), let rho_f(N) = int_2^N f(S(t)) dt/ln t / int_2^N dt/ln t,
S(t) the significand of t. At N = 10^K its asymptotic series is sum_n c_f^(n) K^-n. With t_n = c_f^(n) l^n / n!
(l = ln 10) and E_n = E g(Gamma_n), where g(u) = f(e^{i l - u}) for u in ((i-1)l, i l] and Gamma_n has density
u^n e^-u / n!, the recursion of the paper (main eq. (recursion) at eta = 1, ESM Step 3) reads
    sum_{j=0}^{n} t_j / C(n, j) = E_n,   t_0 = E_0 = A_f = (1/9) int_1^10 f(s) ds,
and E_n -> L_f = int_1^10 f(s) ds / (s l). Claim (EX-02): t_n = tau_f - (tau_f + t_1)/n + O(1/n^2), tau_f = L_f - A_f.

f is a step function given as pieces (a, b, value) on [1, 10). E_n is computed exactly (regularized incomplete
Gamma, mpmath, 40 digits; tail beyond u = n + 25 sqrt(n+1) + 80 is below 1e-30). A second route computes c_f^(n) for n <= 8 from the paper's closed-form a_{d,n}
(moments m_{f,j} and sigma_r), independently of the Gamma-moment representation.

Usage: python3 -I ex02_general_weight.py OUT.json [--plant]
--plant: replaces L_f by A_f in the predicted limit; the checks must then report FAIL for every case with tau_f != 0.
"""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 40
L = mp.log(10)
NMAX = 60


def E_moments(pieces, nmax):
    """E_n = E g(Gamma_n) for n = 0..nmax."""
    out = []
    for n in range(nmax + 1):
        imax = int((n + 25 * (n + 1) ** 0.5 + 80) / float(L)) + 2
        tot = mp.mpf(0)
        for i in range(1, imax + 1):
            for a, b, v in pieces:
                lo, hi = i * L - mp.log(b), i * L - mp.log(a)   # u-interval for s in [a, b)
                tot += v * mp.gammainc(n + 1, lo, hi, regularized=True)
        out.append(tot)
    return out


def t_from_E(E):
    t = []
    for n, En in enumerate(E):
        s = sum(t[j] / mp.binomial(n, j) for j in range(n))
        t.append(En - s)
    return t


def closed_form_c(pieces, nmax):
    """Second route: c_f^(n) from a_{f,n} = sum_j C(n-1,j)(-1)^j m_{f,j} sigma_{n-1-j} / l^{j+1}, T_n = (n-1)!/l^n."""
    def m(j):
        return sum(v * mp.quad(lambda s: mp.log(s) ** j, [a, b]) for a, b, v in pieces)

    def sigma(r):
        return mp.polylog(-r, mp.mpf(1) / 10) if r > 0 else mp.mpf(1) / 9

    a = {n: sum(mp.binomial(n - 1, j) * (-1) ** j * m(j) * sigma(n - 1 - j) / L ** (j + 1) for j in range(n))
         for n in range(1, nmax + 2)}
    T = {n: mp.factorial(n - 1) / L ** n for n in range(1, nmax + 2)}
    c = []
    for n in range(nmax + 1):
        c.append((a[n + 1] - sum(c[j] * T[n + 1 - j] for j in range(n))) / T[1])
    return c


def analyse(name, pieces, plant=False):
    A = sum(v * (b - a) for a, b, v in pieces) / 9
    Lf = sum(v * mp.log(mp.mpf(b) / a) for a, b, v in pieces) / L
    tau = Lf - A
    E = E_moments(pieces, NMAX)
    t = t_from_E(E)
    c = [t[n] * mp.factorial(n) / L ** n for n in range(NMAX + 1)]
    cf = closed_form_c(pieces, 8)
    route_err = max(abs(c[n] - cf[n]) / max(1, abs(cf[n])) for n in range(9))
    eps = [abs(E[n] - Lf) for n in range(NMAX + 1)]
    supf = max(abs(v) for _, _, v in pieces)
    eps_bound_ok = all(eps[n] <= 2 * supf * mp.mpf("0.3442") ** (n + 1) for n in range(NMAX + 1))
    target = (A if plant else Lf) - A   # planted fault: wrong limit
    resid = {n: n * n * (t[n] - target + (target + t[1]) / n) for n in (10, 20, 40, 60)}
    res = {"A_f": mp.nstr(A, 15), "L_f": mp.nstr(Lf, 15), "tau_f": mp.nstr(tau, 15),
           "t1": mp.nstr(t[1], 15), "c": {n: mp.nstr(c[n], 12) for n in (1, 2, 3, 8, 20, 40)},
           "t": {n: mp.nstr(t[n], 12) for n in (1, 5, 10, 20, 40, 60)},
           "n2_residual": {n: mp.nstr(v, 6) for n, v in resid.items()},
           "two_routes_max_rel_err_n_le_8": mp.nstr(route_err, 3),
           "eps_bound_2supf_0.3442^(n+1)_holds_n_le_60": bool(eps_bound_ok),
           "E0_equals_A": bool(abs(E[0] - A) < mp.mpf(10) ** -25)}
    # pass: n^2 residual bounded and settling (|r60| <= 2|r20| + 1), routes agree, eps bound holds
    r20, r60 = abs(resid[20]), abs(resid[60])
    res["asymptotic_check"] = "PASS" if (r60 <= 2 * r20 + 1 and r60 < 50) else "FAIL"
    res["routes_check"] = "PASS" if route_err < mp.mpf(10) ** -20 else "FAIL"
    return res, t, c


def main():
    out = sys.argv[1]
    plant = "--plant" in sys.argv
    cases = {}
    for d in range(1, 10):
        cases[f"digit_{d}"] = [(d, d + 1, 1)]
    cases["constant_1"] = [(1, 10, 1)]                              # boundary: tau = 0, f constant
    cases["low_digits_1to4"] = [(1, 5, 1)]                          # a union of digits
    cases["second_digit_0"] = [(a + 0.0, a + 0.1, 1) for a in range(1, 10)]   # leading two digits a0
    cases["significand_weight_s"] = [(1 + k / 5, 1 + (k + 1) / 5, 1 + (k + 0.5) / 5) for k in range(45)]  # f(s) ~ s (step approximation, 45 pieces)
    # tau = 0 but f not constant: 1_[1,2) + lam 1_[9,10), lam chosen so L_f = A_f
    t12 = mp.log10(2) - mp.mpf(1) / 9
    t910 = mp.log10(mp.mpf(10) / 9) - mp.mpf(1) / 9
    lam = -t12 / t910
    cases["tau_zero_nonconstant"] = [(1, 2, 1), (9, 10, lam)]
    report = {"plant": plant, "NMAX": NMAX, "cases": {}}
    deg = {}
    for name, pieces in cases.items():
        res, t, c = analyse(name, [(mp.mpf(a), mp.mpf(b), mp.mpf(v)) for a, b, v in pieces], plant)
        report["cases"][name] = res
        if name in ("constant_1", "tau_zero_nonconstant"):
            deg[name] = (t, c)
        print(f"{name:24s} tau={res['tau_f']:>18s} asym={res['asymptotic_check']} routes={res['routes_check']} "
              f"epsbound={res['eps_bound_2supf_0.3442^(n+1)_holds_n_le_60']} n2res60={res['n2_residual'][60]}")
    # degenerate cases
    t, c = deg["constant_1"]
    report["constant_1_max_abs_t_n_ge_1"] = mp.nstr(max(abs(x) for x in t[1:]), 5)
    t, c = deg["tau_zero_nonconstant"]
    report["tau_zero_lambda"] = mp.nstr(lam, 15)
    report["tau_zero_n_times_t_n_over_minus_t1"] = {n: mp.nstr(n * t[n] / (-t[1]), 10) for n in (10, 20, 40, 60)}
    report["tau_zero_c_n_over_minus_c1_(n-1)!_l^(1-n)"] = {
        n: mp.nstr(c[n] / (-c[1] * mp.factorial(n - 1) / L ** (n - 1)), 10) for n in (10, 20, 40, 60)}
    json.dump(report, open(out, "w"), indent=1)
    print("constant: max|t_n|, n>=1 =", report["constant_1_max_abs_t_n_ge_1"])
    print("tau=0: n t_n / (-t_1) =", report["tau_zero_n_times_t_n_over_minus_t1"])


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402  (S44: exit status from the report's verdicts)
    sys.exit(check_exit.finish(sys.argv))
