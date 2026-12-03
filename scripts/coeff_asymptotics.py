#!/usr/bin/env python3
"""S27 (ruling D2): the endpoint coefficients c_d^(n) from the Gamma-moment representation.

With L = ln 10 and z = 1/K, the li-model at N = 10^K is rho_d = A_d(z)/B(z) with
  B(z) = sum_n b_n z^(n+1),  b_n = n!/L^(n+1),
  A_d(z) = sum_n a_{d,n} z^(n+1),  a_{d,n} = (1/L^(n+1)) int_0^inf 1_{P_d}(u) u^n e^-u du,
where P_d = union_j [jL - ln(d+1), jL - ln d] (the u > 0 with e^-u of leading digit d).
So a_{d,n} L^(n+1)/n! = E[1_{P_d}(G_n)], G_n ~ Gamma(n+1), computed here with regularized incomplete gammas.
The coefficients c_d^(n) of rho_d - 1/9 = sum_{n>=1} c_d^(n) K^-n follow by series division.
The script checks:
  (1) c_d^(1) = c_d, c_d^(2), c_d^(3) and c_1^(8) = 7.25 against the paper (Thm 2.5, Prop 2.4, l.505);
  (2) |E[1_P(G_n)] - log10(1+1/d)| <= (2/pi) sum_{m>=1} m^-1 (1+(2 pi m/L)^2)^(-(n+1)/2)  (Fourier bound);
  (3) t_n = c_d^(n) L^n/n!  ->  sigma_d = log10(1+1/d) - 1/9, and t_n - [sigma_d - (sigma_d + t_1)/n] = O(1/n^2).
Usage: python3 coeff_asymptotics.py NMAX OUT.json
"""
import json
import math
import sys

import mpmath as mp

mp.mp.dps = 60
L = mp.log(10)


def prob_P(d, n):
    """E[1_{P_d}(G_n)], G_n ~ Gamma(n+1, 1): sum over j of P(jL - ln(d+1) <= G <= jL - ln d)."""
    tot = mp.mpf(0)
    j = 1
    while True:
        a, b = j * L - mp.log(d + 1), j * L - mp.log(d)
        if a > n + 1 + 40 * mp.sqrt(n + 1) + 200:
            break
        tot += mp.gammainc(n + 1, a, b, regularized=True)
        j += 1
    return tot


def fourier_bound(n):
    return 2 / mp.pi * mp.nsum(lambda m: (1 / m) * (1 + (2 * mp.pi * m / L) ** 2) ** (-(n + 1) / mp.mpf(2)), [1, mp.inf])


def main():
    nmax = int(sys.argv[1])
    out = {}
    for d in range(1, 10):
        pB = mp.log10(1 + mp.mpf(1) / d)
        sigma = pB - mp.mpf(1) / 9
        E = [prob_P(d, n) for n in range(nmax + 1)]
        a = [E[n] * mp.factorial(n) / L ** (n + 1) for n in range(nmax + 1)]
        b = [mp.factorial(n) / L ** (n + 1) for n in range(nmax + 1)]
        s = [a[n] - b[n] / 9 for n in range(nmax + 1)]       # coefficient of z^(n+1) in A_d - B/9
        # s_n = sum_{m=1}^{n} q_m b_{n-m}, q_m = c_d^(m)
        q = [mp.mpf(0)] * (nmax + 1)
        for n in range(1, nmax + 1):
            q[n] = (s[n] - sum(q[m] * b[n - m] for m in range(1, n))) / b[0]
        t = [q[n] * L**n / mp.factorial(n) if n else None for n in range(nmax + 1)]
        fb_ok = all(abs(E[n] - pB) <= fourier_bound(n) * (1 + mp.mpf(10) ** -40) for n in range(nmax + 1))
        pred = {n: sigma - (sigma + t[1]) / n for n in range(2, nmax + 1)}
        out[d] = {
            "sigma": float(sigma), "c1": float(q[1]), "c2": float(q[2]), "c3": float(q[3]),
            "c8": float(q[8]) if nmax >= 8 else None,
            "t": {n: float(t[n]) for n in range(1, nmax + 1)},
            "n2_times_dev": {n: float(n * n * (t[n] - pred[n])) for n in (10, 20, 30, 40, 60, 80) if n <= nmax},
            "fourier_bound_holds": bool(fb_ok),
            "E_minus_pB": {n: float(E[n] - pB) for n in (0, 1, 2, 5, 10, 20)},
        }
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    for d in (1, 3, 4, 9):
        o = out[d]
        print(f"d={d}: c1={o['c1']:.6f} c2={o['c2']:.6f} c3={o['c3']:.6f} c8={o['c8']:.4f} sigma={o['sigma']:.5f} "
              f"t1,8,14,30,{nmax}={o['t'][1]:.4f},{o['t'][8]:.4f},{o['t'][14]:.4f},{o['t'][30]:.4f},{o['t'][nmax]:.4f} "
              f"n^2*dev={o['n2_times_dev']} fourier_ok={o['fourier_bound_holds']}")


if __name__ == "__main__":
    main()
