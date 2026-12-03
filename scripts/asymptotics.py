#!/usr/bin/env python3
"""Logarithmic-integral model for prime leading digits and its full 1/K expansion.

Model. For a digit d and cutoff N, let I_d(N) be the integral of 1/ln t over
the points t in [2, N] whose leading decimal digit is d, and I(N) = li(N) - li(2).
The model proportion is rho_d(N) = I_d(N) / I(N).

Expansion at decade endpoints N = 10^K. With L = ln 10,
    m_{d,j} = int_d^{d+1} (ln s)^j ds,   sigma_r = sum_{i>=1} i^r 10^{-i} = Li_{-r}(1/10),
    a_{d,n} = sum_{j=0}^{n-1} C(n-1, j) (-1)^j m_{d,j} sigma_{n-1-j} / L^{j+1},
one has I_d(10^K) / 10^K ~ sum_{n>=1} a_{d,n} K^{-n}, and rho_d(10^K) ~ sum_n c_d^{(n)} K^{-n}
by power-series division. c_d^{(0)} = 1/9 and c_d^{(1)} is the paper's c_d.

Usage:
    python3 asymptotics.py coeffs NMAX            # print c_d^{(n)}, n = 0..NMAX
    python3 asymptotics.py model KMIN KMAX OUT.json   # rho_d(10^K) and truncations
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 50
L = mp.log(10)


def m_moment(d, j):
    return mp.quad(lambda s: mp.log(s) ** j, [d, d + 1])


def sigma(r):
    return mp.polylog(-r, mp.mpf(1) / 10)


def a_coeffs(nmax):
    """a[d][n] for d = 1..9, n = 1..nmax (index 0 unused)."""
    sig = [sigma(r) for r in range(nmax)]
    a = {}
    for d in range(1, 10):
        mom = [m_moment(d, j) for j in range(nmax)]
        row = [mp.mpf(0)] * (nmax + 1)
        for n in range(1, nmax + 1):
            tot = mp.mpf(0)
            for j in range(n):
                tot += mp.binomial(n - 1, j) * (-1) ** j * mom[j] * sig[n - 1 - j] / L ** (j + 1)
            row[n] = tot
        a[d] = row
    return a


def series_div(num, den, nterms):
    """Coefficients of num(x)/den(x) for power series given as lists."""
    out = []
    for n in range(nterms):
        acc = num[n] if n < len(num) else mp.mpf(0)
        for k in range(1, n + 1):
            if k < len(den):
                acc -= den[k] * out[n - k]
        out.append(acc / den[0])
    return out


def rho_coeffs(nmax):
    """c[d][n], n = 0..nmax-1, of rho_d(10^K) in powers of 1/K."""
    a = a_coeffs(nmax)
    tot = [sum(a[d][n] for d in range(1, 10)) for n in range(nmax + 1)]
    den = tot[1:]
    c = {}
    for d in range(1, 10):
        c[d] = series_div(a[d][1:], den, nmax)
    return c


def I_digit(d, N):
    """Integral of 1/ln t over t in [2, N] with leading digit d."""
    total = mp.mpf(0)
    k = 0
    while d * mp.mpf(10) ** k < N:
        lo = max(mp.mpf(d) * mp.mpf(10) ** k, mp.mpf(2))
        hi = min(mp.mpf(d + 1) * mp.mpf(10) ** k, mp.mpf(N))
        if hi > lo:
            total += mp.li(hi) - mp.li(lo)
        k += 1
    return total


def rho(N):
    vals = {d: I_digit(d, N) for d in range(1, 10)}
    tot = sum(vals.values())
    return {d: vals[d] / tot for d in vals}


def main() -> int:
    mode = sys.argv[1]
    if mode == "coeffs":
        nmax = int(sys.argv[2])
        c = rho_coeffs(nmax + 1)
        for n in range(nmax + 1):
            row = " ".join(f"{float(c[d][n]):+.6f}" for d in range(1, 10))
            print(f"n={n:2d} {row}  sum={float(sum(c[d][n] for d in range(1, 10))):+.1e}")
        return 0
    if mode == "model":
        kmin, kmax, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        nmax = 12
        c = rho_coeffs(nmax)
        res = {}
        for K in range(kmin, kmax + 1):
            r = rho(mp.mpf(10) ** K)
            trunc = {}
            for d in range(1, 10):
                partial = []
                s = mp.mpf(0)
                for n in range(nmax):
                    s += c[d][n] / mp.mpf(K) ** n
                    partial.append(mp.nstr(r[d] - s, 6))
                trunc[d] = partial
            res[K] = {"rho": {d: mp.nstr(r[d], 20) for d in r}, "rho_minus_trunc": trunc}
        with open(out, "w") as fh:
            json.dump(res, fh, indent=1)
        print(f"wrote {out}")
        return 0
    raise SystemExit("unknown mode")


if __name__ == "__main__":
    raise SystemExit(main())
