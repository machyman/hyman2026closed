#!/usr/bin/env python3
"""Symbolic proof that a_primes = 1 - kappa (method-of-moments Luque-Lacasa constants).

All quantities are linear in A_d and B_d, so the digit sums reduce to
    S_A = sum A_d = 10 L,  S_B = sum B_d = 10 L^2   (telescoping, exact),
    T_A = sum d A_d,       T_B = sum d B_d          (left as free symbols),
    sum d = 45.
The identity is proved if a_p - (1 - kappa) simplifies to 0 for all T_A, T_B, L.

Usage: python3 ll_identity_symbolic.py
"""
import sympy as sp

L, TA, TB = sp.symbols("L T_A T_B", positive=True)
SD = 45
# sum_d d p'_d with p'_d = (9 A_d - 10 L)/81
sdp1 = (9 * TA - 10 * L * SD) / 81
# sum_d d p''_d with p''_d = (9 B_d - 10 L^2)/81 - 20 L (9 A_d - 10 L)/729
sdp2 = (9 * TB - 10 * L ** 2 * SD) / 81 - 20 * L * (9 * TA - 10 * L * SD) / 729
# sum_d d c2_d with c2_d = 110/729 + (10 - 20 A_d)/(81 L) + (B_d - A_d)/(9 L^2)
sdc2 = sp.Rational(110, 729) * SD + (10 * SD - 20 * TA) / (81 * L) + (TB - TA) / (9 * L ** 2)
kappa = sdp2 / (2 * sdp1)
a_p = (sdp2 / 2 - L ** 2 * sdc2) / sdp1
diff = sp.simplify(a_p - (1 - kappa))
print("a_p - (1 - kappa) simplifies to:", diff)
print("kappa =", sp.simplify(kappa))
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
print("identity:", "PASS" if diff == 0 else "FAIL")
raise SystemExit(0 if diff == 0 else 1)
