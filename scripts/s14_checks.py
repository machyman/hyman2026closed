#!/usr/bin/env python3
"""Session 14 checks.

1. ohkubo2025distribution (Ohkubo-Strauch 2025) Corollary 1.3 (r = 1) against SI Proposition F.2 [SI:prop:zero_law]
   (Proposition 4.5 in earlier versions).
   Imported values (named origin: Ohkubo & Strauch, Unif. Distrib. Theory 20(1), 2025, table after
   ohkubo2025distribution Cor. 1.4; zeros from LMFDB): N_6 = 1747146 and, for D = 1..9, the observed relative frequency of
   leading digit D among the first N_6 zeros and their "approximate value".
   We compute (a) their formula, 1/9 + (ln10/18pi)(A_D/ln10 - 10/9)(10^6 - 10)/N_6, and
   (b) ours, 1/9 + p'_D / ln(T/(2 pi e)) at T = 10^6, and compare both with their table.
2. SI Lemma A.1 [SI:lem:esm_pnt] constant C0 = 4: the upper bound pi(y) <= y/L (1 + 1/L + 4/L^2), L = ln y, for all
   y >= 599, assembled from Dusart (arXiv:1002.0442, Thm 6.9):
     (6.5) pi(y) <= y/L (1 + 1.2762/L), y > 1;
     (6.6) pi(y) <= y/(L - 1.1), y > 60184;
     (6.7) pi(y) <= y/L (1 + 1/L + 2.334/L^2), y > 2953652287.
   (6.5) suffices while 0.2762 L <= 4; (6.6) suffices while 0.1 L + 1.21/(1 - 1.1/L) <= 4.
   Both conditions are checked on a fine grid of L with interval arithmetic, and the ranges are
   checked to overlap. The lower side, pi(y) >= y/L (1 + 1/L) for y > 599 (6.5), needs nothing.
   Also checked directly against exact pi(y) (sympy) at primes and composite points up to 10^7.

--plant: corrupts the "approximate value" for D = 1 by 2e-6 and Dusart's 2.334 to 4.5; both
checks must then FAIL.

Usage: python3 s14_checks.py OUT.json [--plant]
"""
import json
import math
import sys

import sympy
from mpmath import iv, mp

mp.dps = 40
plant = "--plant" in sys.argv
out = {"plant": plant}

# 1. Ohkubo-Strauch table (imported, verbatim from the source)
N6 = 1747146
obs = [0.09924700, 0.10454421, 0.10798239, 0.11054028, 0.11257788, 0.11427265, 0.11572416, 0.11699194, 0.11811949]
appx = [0.09924738, 0.10454343, 0.10798269, 0.11054010, 0.11257811, 0.11427292, 0.11572381, 0.11699231, 0.11811924]
if plant:
    appx[0] += 2e-6
L10 = mp.log(10)
rows = []
ok1 = True
for D in range(1, 10):
    A = (D + 1) * mp.log(D + 1) - D * mp.log(D)
    theirs = mp.mpf(1) / 9 + (L10 / (18 * mp.pi)) * (A / L10 - mp.mpf(10) / 9) * (10 ** 6 - 10) / N6
    p1 = (9 * A - 10 * L10) / 81
    Lam = mp.log(mp.mpf(10) ** 6 / (2 * mp.pi * mp.e))
    ours = mp.mpf(1) / 9 + p1 / Lam
    r = {"D": D, "their_formula": float(theirs), "their_table": appx[D - 1], "ours": float(ours),
         "observed": obs[D - 1], "theirs_minus_table": float(theirs - appx[D - 1]),
         "ours_minus_theirs": float(ours - theirs), "ours_minus_observed": float(ours - obs[D - 1])}
    ok1 &= abs(r["theirs_minus_table"]) < 6e-9 and abs(r["ours_minus_theirs"]) < 1e-6
    rows.append(r)
out["ohkubo_strauch"] = {"rows": rows, "max_ours_minus_observed": max(abs(r["ours_minus_observed"]) for r in rows),
                         "max_ours_minus_theirs": max(abs(r["ours_minus_theirs"]) for r in rows), "pass": ok1}

# 2. SI Lemma A.1 [SI:lem:esm_pnt] constant
c67 = 4.5 if plant else 2.334
iv.prec = 80
ok2 = c67 <= 4
lo65, hi65 = math.log(599), None
# (6.5) region: need 0.2762 L <= 4 -> L <= 14.48...; record its top
L_65_max = 4 / 0.2762
grid = [math.log(60184) + i * (math.log(2953652287) - math.log(60184)) / 2000 for i in range(2001)]
worst66 = 0.0
for a, b in zip(grid[:-1], grid[1:]):
    Lint = iv.mpf([a, b])
    val = 0.1 * Lint + iv.mpf(1.21) / (1 - iv.mpf(1.1) / Lint)
    worst66 = max(worst66, float(val.b))
ok2 &= worst66 <= 4 and L_65_max >= math.log(60184)
# direct check against exact pi(y) up to 10^7 at the left limits of primes and at the primes themselves
worst_direct = -1e9
for y in list(sympy.primerange(599, 10 ** 6)) + [10 ** 6 + k * 997 for k in range(9000)]:
    Ly = math.log(y)
    c = (sympy.primepi(y) * Ly / y - 1 - 1 / Ly) * Ly ** 2
    worst_direct = max(worst_direct, float(c))
out["lemma_A1"] = {"c67": c67, "L_max_for_6_5": L_65_max, "L_range_6_6": [math.log(60184), math.log(2953652287)],
                   "max_coefficient_from_6_6": worst66, "max_direct_coefficient_599_to_1e7": worst_direct,
                   "pass": bool(ok2 and worst_direct <= 4)}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for k in ("ohkubo_strauch", "lemma_A1"):
    print(k, "PASS" if out[k]["pass"] else "FAIL")
print("max |ours - observed| =", f"{out['ohkubo_strauch']['max_ours_minus_observed']:.2e}",
      " max |ours - theirs| =", f"{out['ohkubo_strauch']['max_ours_minus_theirs']:.2e}",
      " (6.6) worst coefficient", round(worst66, 4), " direct worst", round(worst_direct, 4))

# S44: exit status from the report's verdicts (nonzero on failure; in --plant mode, zero only if a check failed)
import os as _os  # noqa: E402
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import check_exit  # noqa: E402
sys.exit(check_exit.finish(sys.argv))
