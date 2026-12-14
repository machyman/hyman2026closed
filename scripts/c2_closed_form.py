#!/usr/bin/env python3
"""Closed form of the second-order constant c_d^(2) at decade endpoints.

Symbols: L = ln 10, A = A_d = (d+1)ln(d+1) - d ln d, B = B_d = (d+1)ln^2(d+1) - d ln^2 d.
Log-moments: m0 = 1, m1 = A - 1, m2 = B - 2A + 2 (integrals of ln^j over [d, d+1]).
Digit sums: sum A_d = 10 L, sum B_d = 10 L^2 (telescoping).
Polylog values: sigma_0 = 1/9, sigma_1 = 10/81, sigma_2 = 110/729.

Prints c_d^(1) and c_d^(2) as simplified expressions and checks them numerically
against asymptotics.rho_coeffs.

Usage: python3 c2_closed_form.py
"""
import sys

import sympy as sp

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from asymptotics import rho_coeffs  # noqa: E402

L, A, B = sp.symbols("L A_d B_d", positive=True)
s0, s1, s2 = sp.Rational(1, 9), sp.Rational(10, 81), sp.Rational(110, 729)


def a_terms(m0, m1, m2):
    a1 = m0 * s0 / L
    a2 = m0 * s1 / L - m1 * s0 / L**2
    a3 = m0 * s2 / L - 2 * m1 * s1 / L**2 + m2 * s0 / L**3
    return a1, a2, a3


a1, a2, a3 = a_terms(1, A - 1, B - 2 * A + 2)
# totals over the nine digits: replace A -> 10L/9 average and B -> 10L^2/9 average, times 9
T1, T2, T3 = [9 * t.subs({A: 10 * L / 9, B: 10 * L**2 / 9}) for t in (a1, a2, a3)]
c0 = sp.simplify(a1 / T1)
c1 = sp.simplify((a2 - c0 * T2) / T1)
c2 = sp.simplify((a3 - c1 * T2 - c0 * T3) / T1)
print("c^(0) =", c0)
print("c^(1) =", sp.factor(sp.expand(c1)))
print("c^(2) =", sp.collect(sp.expand(c2), [A, B]))

import math  # noqa: E402

num = rho_coeffs(3)
worst = 0.0
for d in range(1, 10):
    Ad = (d + 1) * math.log(d + 1) - d * math.log(d)
    Bd = (d + 1) * math.log(d + 1) ** 2 - d * math.log(d) ** 2
    v1 = float(c1.subs({L: math.log(10), A: Ad}))
    v2 = float(c2.subs({L: math.log(10), A: Ad, B: Bd}))
    print(f"d={d}  c1={v1:+.6f} (series {float(num[d][1]):+.6f})  c2={v2:+.6f} (series {float(num[d][2]):+.6f})")
    worst = max(worst, abs(v1 - float(num[d][1])), abs(v2 - float(num[d][2])))
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
# Pass: the closed forms equal the series coefficients to 1e-10 (pick; double precision on both sides).
print("closed form vs series, max |difference| =", f"{worst:.2e}", "PASS" if worst < 1e-10 else "FAIL")
sys.exit(0 if worst < 1e-10 else 1)
