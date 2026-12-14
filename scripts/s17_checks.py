#!/usr/bin/env python3
"""S17 checks for the repaired Universality Theorem (main Thm 4.1).

Usage: python3 s17_checks.py OUT.json [--plant]

Model counting functions A(x) are evaluated exactly (closed forms or
Gauss-Legendre quadrature on each digit interval), and the decade-endpoint
proportions P_d(K) = A_d(10^K)/A(10^K) are formed by summing digit-interval
counts over decades k = 1..K-1 (the decade k = 0 contributes O(10^{-K})).
All decade weights are scaled by 10^(k-K) so that float64 suffices.

Checks
  C1  integral form A = int_2^x dt/(ln t)^beta: K(P_d - 1/9) -> beta c_d,
      with K * |K(P_d - 1/9) - beta c_d| bounded (O(1/K^2) remainder).
  C2  counterexample A = x/(ln x)^b + x sin(2 pi log10 x)/(ln x)^(b+1):
      K(P_d - 1/9) -> beta c_d + h_d/(9 ln 10), shift nonzero.
  C3  smooth perturbation gamma x/(ln x)^(b+1) leaves the limit beta c_d.
  C4  oscillating error at the next order, x sin(...)/(ln x)^(b+2): limit
      beta c_d and K * residual bounded.
  C5  twin-prime constants 2 c_1 and 2 c_9 as printed (0.113, -0.067; v1_4_0 printed -0.066).
--plant replaces h_d by 0 in C2's prediction; C2 must then FAIL.
"""
import json
import math
import os
import sys

import numpy as np

LN10 = math.log(10.0)
D = np.arange(1, 10)
A_D = (D + 1) * np.log(D + 1) - D * np.log(D)   # A_d, natural log
C_D = (10.0 / 9.0 - A_D / LN10) / 9.0            # c_d of Corollary 2.2 [cor:constants]
H_D = (D + 1) * np.sin(2 * np.pi * np.log10(D + 1)) - D * np.sin(2 * np.pi * np.log10(D))
GL_X, GL_W = np.polynomial.legendre.leggauss(40)


def proportions_from_endpoint_fn(F, K):
    """F(k, u) = A(u*10^k) * 10^(-k); counts via endpoint differences."""
    tot = np.zeros(9)
    for k in range(1, K):
        scale = 10.0 ** (k - K)
        vals = np.array([F(k, u) for u in range(1, 11)])
        tot += scale * (vals[1:] - vals[:-1])
    return tot / tot.sum()


def proportions_integral(beta, K):
    tot = np.zeros(9)
    for k in range(1, K):
        scale = 10.0 ** (k - K)
        lam = k * LN10
        for i, d in enumerate(D):
            u = d + 0.5 + 0.5 * GL_X
            tot[i] += scale * 0.5 * np.sum(GL_W / (lam + np.log(u)) ** beta)
    return tot / tot.sum()


def make_F(beta, amp_sin=0.0, sin_pow=1, gamma=0.0):
    def F(k, u):
        L = k * LN10 + math.log(u)
        val = u / L ** beta + gamma * u / L ** (beta + 1)
        if amp_sin:
            val += amp_sin * u * math.sin(2 * math.pi * math.log10(u)) / L ** (beta + sin_pow)
        return val
    return F


def scaled(P, K):
    return K * (P - 1.0 / 9.0)


def main():
    out = sys.argv[1]
    plant = "--plant" in sys.argv
    Ks = [100, 200, 400, 800]
    res = {"c_d": C_D.tolist(), "h_d": H_D.tolist(),
           "shift_h_over_9ln10": (H_D / (9 * LN10)).tolist(), "checks": {}}
    ok = True

    # C1
    c1 = {}
    for beta in (0.5, 1.0, 2.0):
        rows = []
        for K in Ks:
            r = np.max(np.abs(scaled(proportions_integral(beta, K), K) - beta * C_D))
            rows.append({"K": K, "max_resid": r, "K_times_resid": K * r})
        kr = [row["K_times_resid"] for row in rows]
        passed = rows[-1]["max_resid"] < 5e-3 and max(kr) < 2.0 * min(kr) + 1e-9
        c1[str(beta)] = {"rows": rows, "pass": bool(passed)}
        ok &= passed
    res["checks"]["C1_integral_form"] = c1

    # C2
    c2 = {}
    for beta in (1.0, 2.0):
        pred = beta * C_D + (0.0 if plant else 1.0) * H_D / (9 * LN10)
        rows = []
        for K in Ks:
            P = proportions_from_endpoint_fn(make_F(beta, amp_sin=1.0, sin_pow=1), K)
            rows.append({"K": K, "max_resid": float(np.max(np.abs(scaled(P, K) - pred)))})
        passed = rows[-1]["max_resid"] < 1e-2 and rows[-1]["max_resid"] < rows[0]["max_resid"]
        c2[str(beta)] = {"rows": rows, "pass": bool(passed)}
        ok &= passed
    res["checks"]["C2_counterexample"] = c2

    # C3
    rows = []
    for K in Ks:
        P = proportions_from_endpoint_fn(make_F(1.0, gamma=3.0), K)
        rows.append({"K": K, "max_resid": float(np.max(np.abs(scaled(P, K) - C_D)))})
    p3 = rows[-1]["max_resid"] < 1e-2
    res["checks"]["C3_smooth_perturbation"] = {"rows": rows, "pass": bool(p3)}
    ok &= p3

    # C4
    rows = []
    for K in Ks:
        P = proportions_from_endpoint_fn(make_F(1.0, amp_sin=1.0, sin_pow=2), K)
        r = float(np.max(np.abs(scaled(P, K) - C_D)))
        rows.append({"K": K, "max_resid": r, "K_times_resid": K * r})
    kr = [row["K_times_resid"] for row in rows]
    p4 = rows[-1]["max_resid"] < 1e-2 and max(kr) < 2.0 * min(kr) + 1e-9
    res["checks"]["C4_next_order_oscillation"] = {"rows": rows, "pass": bool(p4)}
    ok &= p4

    # C5
    t1, t9 = 2 * C_D[0], 2 * C_D[8]
    p5 = round(t1, 3) == 0.113 and round(t9, 3) == -0.067
    res["checks"]["C5_twin_constants"] = {"2c1": t1, "2c9": t9, "pass": bool(p5)}
    ok &= p5

    res["plant"] = plant
    res["overall"] = "PASS" if ok else "FAIL"
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print(res["overall"], "plant" if plant else "")
    print("shift h_d/(9 ln10):", np.round(H_D / (9 * LN10), 3).tolist())
    for name, v in res["checks"].items():
        if "pass" in v:
            print(name, v["pass"])
        else:
            print(name, {b: x["pass"] for b, x in v.items()})


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_exit  # noqa: E402  (S44: exit status from the report's verdicts)
    sys.exit(check_exit.finish(sys.argv))
