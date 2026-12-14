#!/usr/bin/env python3
"""Check of the all-orders expansion away from decade endpoints (Theorem 2.4 [thm:all_orders]; "Theorem E1" in
earlier versions).

At N = eta 10^K the li-model numerator is
    I_d(N)/10^K = sum_{k<K} 10^{k-K} int_d^{d+1} ds/(kL + ln s) + int_{[d,d+1) cap [1,eta)} ds/(KL + ln s),
so its 1/K coefficients are a_{d,n} + (-1)^{n-1} nu_{d,n-1}(eta)/L^n, with
nu_{d,j}(eta) = int over [d,d+1) cap [1,eta) of (ln s)^j ds. The denominator is the sum over d.
Power-series division gives C_{d,n}(eta). This script checks
  (a) C_{d,0} = P_d(eta) and C_{d,1} = Phi_d(eta) (the paper's closed forms, eqs 2.2-2.3);
  (b) the truncated series against rho_d(eta 10^K) from the li-model, K = 20, 40, 80:
      the residual after the K^{-n} term should scale like K^{-(n+1)}.

Usage: python3 e1_offendpoint.py OUT.json
"""
import json
import math
import sys

import mpmath as mp

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from asymptotics import a_coeffs, rho, series_div  # noqa: E402
import two_scale_check  # noqa: E402
from two_scale_check import paper_P_Phi  # noqa: E402

# exact c_d (the module carries 6-decimal values, which would limit the identity check to ~4e-7)
two_scale_check.C1 = {d: (10 * math.log(10) - 9 * ((d + 1) * math.log(d + 1) - d * math.log(d))) / (81 * math.log(10))
                      for d in range(1, 10)}

mp.mp.dps = 50
L = mp.log(10)
NMAX = 6


def nu(d, j, eta):
    lo, hi = mp.mpf(d), min(mp.mpf(d + 1), mp.mpf(eta))
    if hi <= lo:
        return mp.mpf(0)
    return mp.quad(lambda s: mp.log(s) ** j, [lo, hi])


def C_coeffs(eta, nmax):
    a = a_coeffs(nmax + 1)
    num = {}
    for d in range(1, 10):
        num[d] = [a[d][n] + (-1) ** (n - 1) * nu(d, n - 1, eta) / L ** n for n in range(1, nmax + 2)]
    den = [sum(num[d][i] for d in range(1, 10)) for i in range(nmax + 1)]
    return {d: series_div(num[d], den, nmax + 1) for d in range(1, 10)}


def main() -> int:
    out = {"identity": {}, "residuals": {}}
    worst_P = worst_Phi = 0.0
    for eta in (1.0, 1.5, 2.0, 2.5, 3.7, 5.0, 7.3, 9.9):
        C = C_coeffs(eta, 2)
        row = {}
        for d in range(1, 10):
            P, Phi = paper_P_Phi(d, eta)
            eP = abs(float(C[d][0]) - P)
            ePhi = abs(float(C[d][1]) - Phi)
            worst_P, worst_Phi = max(worst_P, eP), max(worst_Phi, ePhi)
            row[d] = {"C0": float(C[d][0]), "P": P, "C1": float(C[d][1]), "Phi": Phi}
        out["identity"][eta] = row
    out["max_err_C0_vs_P"] = worst_P
    out["max_err_C1_vs_Phi"] = worst_Phi
    print(f"max |C0 - P_d| = {worst_P:.2e}, max |C1 - Phi_d| = {worst_Phi:.2e} over 8 eta, 9 digits")

    for eta in (2.5, 7.3):
        C = C_coeffs(eta, NMAX)
        res = {}
        for K in (20, 40, 80):
            N = mp.mpf(eta) * mp.mpf(10) ** K
            r = rho(N)
            line = []
            for n in range(NMAX + 1):
                worst = max(abs(r[d] - sum(C[d][j] / mp.mpf(K) ** j for j in range(n + 1))) for d in range(1, 10))
                line.append(float(worst))
            res[K] = line
            print(f"eta={eta} K={K}: " + " ".join(f"{x:.2e}" for x in line))
        # empirical order: log2(res(K=40)/res(K=80)) should be about n + 1
        orders = [math.log2(res[40][n] / res[80][n]) for n in range(NMAX)]
        out["residuals"][eta] = {"by_K": res, "empirical_order_40_80": orders}
        print(f"eta={eta} empirical orders (expect n+1):", [round(o, 2) for o in orders])
    with open(sys.argv[1], "w") as fh:
        json.dump(out, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
