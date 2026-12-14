#!/usr/bin/env python3
"""useful_length.py -- how many terms of the endpoint series the primes can see (S42, Claude round-8 I03).

For d = 1, 9 and K = 4..18: the first n with |c_d^(n) K^-n| < |G_d(10^K)|, where G_d = pi_d/pi - rho_d from
exact counts, against the least-term index near l K and the Stirling estimate x* l K, x* ln(x*/e) = -1/2.

Usage: python3 -I useful_length.py EXACT.json OUT.json
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 50
L = mp.log(10)


def rho(d, K):
    N = mp.mpf(10) ** K
    num = mp.fsum(mp.li(min((d + 1) * mp.mpf(10) ** k, N)) - mp.li(max(d * mp.mpf(10) ** k, mp.mpf(2)))
                  for k in range(0, K) if (d + 1) * mp.mpf(10) ** k > 2)
    return num / (mp.li(N) - mp.li(2))


def main():
    pi = {int(k): int(v) for k, v in json.load(open(sys.argv[1]))["pi"].items()}
    xs = mp.findroot(lambda x: x * mp.log(x / mp.e) + mp.mpf(1) / 2, 0.19)
    rep = {"x_star": mp.nstr(xs, 6), "x_star_l": mp.nstr(xs * L, 6), "rows": {}}
    one = mp.mpf(1)
    for d in (1, 9):
        t = n2.t_from(n2.mu([(mp.mpf(d), mp.mpf(d + 1), one)], one, 60))
        rows = []
        for K in range(4, 19):
            pid = (1 if d in (2, 3, 5, 7) else 0) + sum(pi[(d + 1) * 10 ** k] - pi[d * 10 ** k] for k in range(1, K))
            G = mp.mpf(pid) / pi[10 ** K] - rho(d, K)
            terms = [abs(t[n] * mp.factorial(n) / (K * L) ** n) for n in range(61)]
            first = next((n for n in range(1, 61) if terms[n] < abs(G)), None)
            least = min(range(1, 61), key=lambda n: terms[n])
            rows.append({"K": K, "G": mp.nstr(G, 4), "first_below_G": first, "least_term_index": least,
                         "first_over_K": round(first / K, 3) if first else None})
            print(f"d={d} K={K:2d} |G|={mp.nstr(abs(G), 3):>9s} first n below |G| = {first} ({first / K:.2f} K), least term n = {least}")
        rep["rows"][d] = rows
    json.dump(rep, open(sys.argv[2], "w"), indent=1)
    print("x* =", rep["x_star"], " x* l =", rep["x_star_l"])


if __name__ == "__main__":
    main()
