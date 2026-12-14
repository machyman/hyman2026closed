#!/usr/bin/env python3
"""Compare Berger-Rahmatidehkordi's first-order term with this paper's Phi_d, in exact arithmetic (S27).

Berger & Rahmatidehkordi, eq. (3.8): the first-digit law of p_1..p_N is g1(s) + g2(s)/ln N + o(1/ln N), with
    g1(s) = floor(s*U),  g2(s) = floor(s*U*U) - floor(s*U),
U the uniform law on [1, 10), '*' the significand product and floor(P) the first-digit vector of P.
This paper (Theorem 2.1 [thm:prime_main]): P_d(eta) + Phi_d(eta)/K. Since ln N = K ln 10 + O(ln K), agreement means
    g1 = P_d  and  g2 = (ln 10) Phi_d   at s = eta.
Both sides are evaluated in closed form with mpmath (60 digits); no quadrature, no sampling.
On the log scale, X = log10 U has density f(x) = L 10^x / 9 on [0, 1) (L = ln 10). The circular
self-convolution is h(y) = (L/9)^2 10^y (10 - 9y), with antiderivative (L/9)^2 10^y [(10 - 9y)/L + 9/L^2].
The digit-d probability of s*U (resp. s*U*U) is the mass of f (resp. h) on [log10 d, log10(d+1)) - log10 s, mod 1.

Usage: python3 berger_g2_check.py OUT.json
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60
L = mp.log(10)
ETAS = ["1.0", "1.37", "1.5", "2.0", "2.5", "3.0", "4.2", "5.0", "6.5", "7.5", "9.0", "9.99"]


def F1(y):  # antiderivative of f on [0, 1]
    return mp.power(10, y) / 9


def F2(y):  # antiderivative of h on [0, 1]
    return (L / 9) ** 2 * mp.power(10, y) * ((10 - 9 * y) / L + 9 / L**2)


def mass(F, a, b):
    """Mass of the density with antiderivative F on the arc [a, b) taken mod 1 (b - a <= 1)."""
    a0 = a - mp.floor(a)
    b0 = a0 + (b - a)
    if b0 <= 1:
        return F(b0) - F(a0)
    return (F(1) - F(a0)) + (F(b0 - 1) - F(0))


def digits(F, s):
    ls = mp.log10(s)
    return [mass(F, mp.log10(d) - ls, mp.log10(d + 1) - ls) for d in range(1, 10)]


def paper_P_Phi(d, eta):
    """Closed forms of Theorem 2.1 [thm:prime_main] (main eqs. for P_d and Phi_d), in mpmath."""
    m = int(mp.floor(eta))
    f = eta - m
    A = (d + 1) * mp.log(d + 1) - d * mp.log(d)
    c = (mp.mpf(10) / 9 - A / L) / 9
    g = (1 if d < m else 0) + (f if d == m else 0)
    B = eta * mp.log(eta) - m * mp.log(m)
    hh = ((1 - A) if d < m else 0) + ((f - B) if d == m else 0)
    D = mp.mpf(1) / 9 + g
    E = mp.mpf(1) / 9 + c * L + hh
    P = D / eta
    return P, P / L * (E / D - (1 - mp.log(eta)))


def main():
    out, worst1, worst2 = {}, mp.mpf(0), mp.mpf(0)
    for e in ETAS:
        eta = mp.mpf(e)
        g1 = digits(F1, eta)
        g2 = [x - y for x, y in zip(digits(F2, eta), g1)]
        P = [paper_P_Phi(d, eta)[0] for d in range(1, 10)]
        LPhi = [L * paper_P_Phi(d, eta)[1] for d in range(1, 10)]
        e1 = max(abs(x - y) for x, y in zip(g1, P))
        e2 = max(abs(x - y) for x, y in zip(g2, LPhi))
        worst1, worst2 = max(worst1, e1), max(worst2, e2)
        out[e] = {"g1": [mp.nstr(x, 25) for x in g1], "P": [mp.nstr(x, 25) for x in P],
                  "g2": [mp.nstr(x, 25) for x in g2], "L_times_Phi": [mp.nstr(x, 25) for x in LPhi],
                  "max_err_g1_P": mp.nstr(e1, 3), "max_err_g2_LPhi": mp.nstr(e2, 3)}
    # Pass: both closed forms agree to 1e-40 at 60 digits (threshold: pick).
    out["summary"] = {"dps": mp.mp.dps, "max_err_g1_P": mp.nstr(worst1, 3), "max_err_g2_LPhi": mp.nstr(worst2, 3),
                      "pass": bool(max(worst1, worst2) < mp.mpf(10) ** -40)}
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    print("max |g1 - P_d| =", mp.nstr(worst1, 3), "; max |g2 - L Phi_d| =", mp.nstr(worst2, 3))


if __name__ == "__main__":
    main()
    # RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
    import os  # noqa: E402
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
