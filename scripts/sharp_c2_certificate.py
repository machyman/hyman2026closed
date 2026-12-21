#!/usr/bin/env python3
"""Certificate that max over d and eta of |C_{d,2}(eta)| is c_1^(2), attained only at d = 1, eta = 1 (S68, R-66.9).

Source:        J. M. Hyman, hyman2026closed, manuscript v1_42_0 (main and SI), build 2026-12-18; supports
               Corollary 3.4 [cor:band] (the sharp asymptotic constant of the band).
Equations implemented: Eq. (7) [eq:recursion] for C_{d,2}(eta); Proposition 2.3 [prop:second_order] for c_1^(2).

Method. On each piece eta in [m, m+1] the coefficient C_{d,2}(eta) = X_d / ((ln 10)^2 eta) is elementary
(band_model_certificate.py, Step 1 of ESM A9: X_d = gamma_d - F_d gamma - B_d beta/alpha). Evaluated as a Taylor
series in arb_series (python-flint) whose constant term is an eta-box, the coefficient of t^1 encloses C_{d,2}'
over the whole box. The certificate checks
  (a) on every box of [1, 10] outside [1, 1 + DELTA], and for d != 1 also inside it:
      |C_{d,2}| <= c_1^(2) - MARGIN;
  (b) on [1, 1 + DELTA] for d = 1: the derivative enclosure is negative, so C_{1,2} decreases there and
      C_{1,2}(eta) < C_{1,2}(1) = c_1^(2) for eta > 1, and C_{1,2} stays positive.
Boxes that fail (a) are bisected down to width 1e-9. --plant inflate multiplies the bound of (a) by 1.25 (the largest other value, 0.0388, then exceeds c_1^(2)): (a) must fail.

Author:  James M. Hyman, Department of Mathematics, Tulane University, mhyman@tulane.edu
Date:    2026-12-18   Version v1_0_0
Usage:   python3 sharp_c2_certificate.py BAND_MODEL_CERTIFICATE.py OUT.json [--plant inflate]
"""
import importlib.util
import json
import math
import sys

from flint import arb, arb_series, ctx

args = sys.argv[1:]
spec = importlib.util.spec_from_file_location("bmc", args[0])
bmc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bmc)
OUT = args[1]
PLANT = args[args.index("--plant") + 1] if "--plant" in args else None
ctx.prec = 160
ctx.cap = 2
L, S, M = bmc.L, bmc.S, bmc.M
DELTA, MARGIN, NBOX = arb("0.05"), arb("1e-4"), 900


def antider_s(j, s):
    ls = s.log()
    tot = arb_series([arb(0)])
    for i in range(j + 1):
        tot = tot + ((-1) ** (j - i) * arb(bmc.fact(j)) / arb(bmc.fact(i))) * ls ** i
    return s * tot


def c2(m, eta):
    """{d: C_{d,2}} as arb_series in t, eta = box + t."""
    nu = {}
    for d in range(1, 10):
        for j in range(3):
            if d < m:
                nu[d, j] = arb_series([M[d][j]])
            elif d > m:
                nu[d, j] = arb_series([arb(0)])
            else:
                nu[d, j] = antider_s(j, eta) - bmc.antider(j, arb(m))
    al = {d: arb_series([S[0]]) + nu[d, 0] for d in range(1, 10)}
    be = {d: arb_series([L * S[1] - S[0] * M[d][1]]) - nu[d, 1] for d in range(1, 10)}
    ga = {d: arb_series([L ** 2 * S[2] - 2 * L * S[1] * M[d][1] + S[0] * M[d][2]]) + nu[d, 2] for d in range(1, 10)}
    A = eta
    B = sum((be[d] for d in range(2, 10)), be[1])
    G = sum((ga[d] for d in range(2, 10)), ga[1])
    out = {}
    for d in range(1, 10):
        F = al[d] / A
        Bd = be[d] - F * B
        out[d] = (ga[d] - F * G - Bd * B / A) / (A * L ** 2)
    return out


def upper(x):
    """A float >= every point of the ball x (A7: outward rounding, not float(mid + rad))."""
    u = x.upper()
    f = float(u)
    while not (arb(f) >= u):
        f = math.nextafter(f, math.inf)
    return f


def lower(x):
    """A float <= every point of the ball x."""
    v = x.lower()
    f = float(v)
    while not (arb(f) <= v):
        f = math.nextafter(f, -math.inf)
    return f


def dec(t):
    """The decimal target t as an Arb ball (a float target such as 0.0524 means the decimal 0.0524)."""
    return arb(f"{t:.10g}")


up = upper


c12 = c2(1, arb_series([arb(1), 1]))[1].coeffs()[0]
target = c12 - MARGIN
report = {"c_1^(2)": [float(c12.mid()), float(c12.rad())], "delta": float(DELTA.mid()), "margin": float(MARGIN.mid())}
TLOW = float(target.mid() - target.rad())


def test(m, lo, hi):
    """(bad, largest |C_{d,2}| outside the d = 1 strip) on the box [lo, hi]."""
    vals = c2(m, arb_series([lo.union(hi), 1]))
    near1 = (m == 1) and float((lo - 1 - DELTA).mid()) < 0
    bad, w = False, 0.0
    for d in range(1, 10):
        v = vals[d].coeffs()[0]
        if near1 and d == 1:
            dv = vals[d].coeffs()[1]
            if not (dv < 0 and v > 0):
                bad = True
            continue
        wd = up(abs(v)) * (1.25 if PLANT == "inflate" else 1.0)
        w = max(w, wd)
        bad = bad or not bool(abs(v) * (arb("1.25") if PLANT == "inflate" else 1) <= target)
    return bad, w


fails, nbox, worst = [], 0, 0.0
for m in range(1, 10):
    stack = [(arb(m) + arb(b) / NBOX, arb(m) + arb(b + 1) / NBOX) for b in range(NBOX)]
    while stack and not fails:
        lo, hi = stack.pop()
        bad, w = test(m, lo, hi)
        nbox += 1
        if not bad:
            worst = max(worst, w)
            continue
        mid = arb(((lo + hi) / 2).mid())
        pbad, _ = test(m, mid, mid)                    # fails at a point, or at the width floor: stop
        if pbad or float((hi - lo).mid()) < 1e-9:
            fails.append([m, float(lo.mid()), float(hi.mid())])
            break
        stack += [(lo, mid), (mid, hi)]
report.update({"boxes": nbox, "max_other": worst, "fails": fails[:10], "certified": not fails, "plant": PLANT})
json.dump(report, open(OUT, "w"), indent=1)
print(json.dumps(report))
sys.exit(0 if (not fails) != (PLANT is not None) else 1)
