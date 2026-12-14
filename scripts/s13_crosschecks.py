#!/usr/bin/env python3
"""Session 13 second-program checks (research-exploration R7_3: blind reimplementation for
central computed claims; planted-fault test for evidence scripts).

Written without reusing code from rh_constants.py, asymptotics.py or exact_counts.py.

  A. Exact counts: sympy.primepi at every d*10^k <= LIMIT, against exact_counts.json (primecount).
  B. RH constants: B_d, S_d, C_d rebuilt with sympy.primepi for pi(x) and a direct formula,
     against rh_constants.json (rh_constants.py).
  C. Higher coefficients: c_d^(n), n = 1..4, extracted from the li-model itself (mpmath li at
     K = 200..440, polynomial fit in 1/K of K*(rho_d - 1/9)), against the recursion of
     Theorem 2.5 [thm:divergence] (asymptotics.rho_coeffs output stored in rho_coeffs_ref, computed here by
     calling it only as the reference, never in the fit).
  D. SI Lemma A.9 [SI:lem:esm_dusart_tail]: the constants 2.47, 0.6768, 5.63, 0.113, 0.44 recomputed from their formulas,
     and the true deviation |K(rho_d - 1/9) - c_d| at K = 200, 400, 1000 against 0.44/K.

--plant: corrupts one value in each part (count +1; B_1 + 0.5; c^(2)_1 + 1e-3; lemma constant
0.30/K) and the script must then report a FAIL in every part.

Usage: python3 s13_crosschecks.py EXACT.json RH.json LIMIT OUT.json [--plant]
"""
import json
import math
import sys

import mpmath as mp
import sympy

sys.path.insert(0, __file__.rsplit("/", 1)[0])

mp.mp.dps = 60
plant = "--plant" in sys.argv
exact = json.load(open(sys.argv[1]))["pi"]
rh = json.load(open(sys.argv[2]))
LIMIT = int(sys.argv[3])
out = {"plant": plant}

# A. exact counts
pts = sorted({d * 10 ** k for k in range(0, 13) for d in range(1, 11) if d * 10 ** k <= LIMIT})
bad = []
for x in pts:
    ref = exact.get(str(x))
    if ref is None:
        continue
    val = int(sympy.primepi(x))
    if plant and x == pts[-1]:
        val += 1
    if val != ref:
        bad.append(x)
out["A_counts"] = {"points": len(pts), "max_point": pts[-1], "mismatches": bad, "pass": not bad}

# B. RH constants
L2 = mp.li(2)
B_ok = True
rowsB = {}
for d in range(1, 10):
    delta = (1 if sympy.isprime(d) else 0) - (mp.li(d + 1) - mp.li(max(d, 2)))
    ends = [x for k in (1, 2, 3) for x in (d * 10 ** k, (d + 1) * 10 ** k) if x < 2657]
    B = abs(delta) + sum(abs(int(sympy.primepi(x)) - mp.li(x)) for x in ends)
    if plant and d == 1:
        B += mp.mpf("0.5")
    S = 2 + (mp.sqrt(d) + mp.sqrt(d + 1)) / (mp.sqrt(10) - 1)
    C = (S + 1) / (8 * mp.pi) + (B + L2) / (100 * mp.log(mp.mpf(10) ** 4))
    ref = rh["per_digit"][str(d)]
    ok = abs(float(B) - ref["B"]) < 1e-9 and abs(float(S) - ref["S"]) < 1e-12 and abs(float(C) - ref["C"]) < 1e-12
    B_ok &= ok
    rowsB[d] = {"B": float(B), "S": float(S), "C": float(C), "agree": ok}
out["B_rh_constants"] = {"rows": rowsB, "max_C": max(r["C"] for r in rowsB.values()), "pass": B_ok}

# C. coefficients from the li-model by fitting
def rho_model(K):
    Id = {}
    for d in range(1, 10):
        s = mp.mpf(0)
        for k in range(0, K):
            a = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
            b = mp.mpf(d + 1) * mp.mpf(10) ** k
            if b > a:
                s += mp.li(b) - mp.li(a)
        Id[d] = s
    tot = mp.fsum(Id.values())
    return {d: Id[d] / tot for d in Id}

Ks = list(range(200, 441, 40))
vals = {K: rho_model(K) for K in Ks}
from asymptotics import rho_coeffs  # reference only
ref = rho_coeffs(6)
C_ok = True
rowsC = {}
for d in (1, 5, 9):
    # model K*(rho - 1/9) = c1 + c2/K + c3/K^2 + ... ; fit degree len(Ks)-1 in x = 1/K
    xs = [mp.mpf(1) / K for K in Ks]
    ys = [K * (vals[K][d] - mp.mpf(1) / 9) for K in Ks]
    n = len(Ks)
    A = mp.matrix([[x ** j for j in range(n)] for x in xs])
    coef = mp.lu_solve(A, mp.matrix(ys))
    fit = [coef[j] for j in range(4)]
    if plant and d == 1:
        fit[1] += mp.mpf("1e-3")
    errs = [abs(fit[j] - ref[d][j + 1]) for j in range(4)]
    tol = [1e-12, 1e-9, 1e-6, 1e-3]
    ok = all(e < t for e, t in zip(errs, tol))
    C_ok &= ok
    rowsC[d] = {"fit": [mp.nstr(v, 12) for v in fit], "recursion": [mp.nstr(ref[d][j + 1], 12) for j in range(4)],
                "abs_err": [float(e) for e in errs], "agree": ok}
out["C_coefficients"] = {"Ks": Ks, "rows": rowsC, "pass": C_ok}

# D. SI Lemma A.9 [SI:lem:esm_dusart_tail] constants and the true deviation
L = math.log(10)
mean_i = 2 * (10 / 81) / 0.1
c_ratio = (10 * L - 9) / (9 * L)
K0 = 1000
s2 = 1 + 2 * mean_i / K0
inv = 1 / (1 - c_ratio * s2 / K0)
q_minus_1 = (s2 * inv - 1) * K0
c1 = (10 * L - 9 * 2 * math.log(2)) / (81 * L)
eps = 1.015 / (9 * 0.9993)
lemma_const = c1 * 5.63 + eps  # recomputed from the lemma's ingredients
stated = 0.30 if plant else 0.44  # the constant the SI states (planted: a wrong, too-small value)
cd = {d: (10 * mp.log(10) - 9 * ((d + 1) * mp.log(d + 1) - d * mp.log(d))) / (81 * mp.log(10)) for d in range(1, 10)}
dev = {}
for K in (200, 400, 1000):
    r = vals[K] if K in vals else rho_model(K)
    dev[K] = float(max(abs(K * (r[d] - mp.mpf(1) / 9) - cd[d]) for d in range(1, 10)))
D_ok = (abs(mean_i - 2.469) < 1e-3 and abs(c_ratio - 0.6768) < 1e-4 and q_minus_1 <= 5.63 and eps <= 0.113
        and lemma_const <= stated and all(dev[K] <= stated / K for K in dev))
out["D_lemma"] = {"mean_i": mean_i, "ratio": c_ratio, "QminusOne_times_K_at_1000": q_minus_1, "eps_const": eps,
                  "total_const": lemma_const, "stated": stated, "true_dev": dev, "pass": D_ok}

json.dump(out, open(sys.argv[4], "w"), indent=1)
for part in ("A_counts", "B_rh_constants", "C_coefficients", "D_lemma"):
    print(part, "PASS" if out[part]["pass"] else "FAIL")
print("A:", out["A_counts"]["points"], "points to", out["A_counts"]["max_point"], "| max C", round(out["B_rh_constants"]["max_C"], 6),
      "| D total const", round(lemma_const, 4), "dev", {k: f"{v:.2e}" for k, v in dev.items()})

# S44: exit status from the report's verdicts (nonzero on failure; in --plant mode, zero only if a check failed)
import os as _os  # noqa: E402
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import check_exit  # noqa: E402
sys.exit(check_exit.finish(sys.argv))
