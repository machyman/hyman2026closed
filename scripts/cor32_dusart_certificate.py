#!/usr/bin/env python3
"""Unconditional certificate for Corollary 3.2 [cor:effective] at 19 <= K <= KMAX (S27; MACR round 2, EX-A).

For each K, encloses max_d K|pi_d(10^K)/pi(10^K) - 1/9| in interval arithmetic from
  * exact counts pi(d*10^k), k <= 18 (exact_counts.json, primecount), and
  * dusart2018explicit (Dusart 2018, Ramanujan J. 45) Cor. 5.2, eq. (5.4): for l = ln x,
        x/l (1 + 1/l + 2/l^2) <= pi(x)              (x >= 88789),
        pi(x) <= x/l (1 + 1/l + 2.53816/l^2)         (x > 1),
    used only at x >= 10^19.
Digit-d count up to 10^K: one-digit primes plus, for 1 <= k < K, pi((d+1)10^k) - pi(d 10^k)
(both endpoints composite). The numerator is accumulated decade by decade, so the run is linear in KMAX.
Each count is enclosed as [lower(b) - upper(a), upper(b) - lower(a)]; dividing two enclosures with a
positive denominator is a valid enclosure whatever their dependence.

Writes OUT.json with the upper bound U(K) for every K and the K at which U(K) < 0.06 first holds for good.
Usage: python3 cor32_dusart_certificate.py EXACT.json KMAX OUT.json
"""
import json
import sys
import time

from mpmath import iv

iv.dps = 60
C_HI = iv.mpf("2.53816")
THRESH = iv.mpf("0.06")


def main():
    exact = {int(k): int(v) for k, v in json.load(open(sys.argv[1]))["pi"].items()}
    kmax = int(sys.argv[2])
    out = sys.argv[3]
    t0 = time.time()

    def pi_iv(x):
        if x in exact:
            return iv.mpf(exact[x])
        assert x >= 10**19
        xx = iv.mpf(x)
        l = iv.log(xx)
        lo = xx / l * (1 + 1 / l + 2 / l**2)
        hi = xx / l * (1 + 1 / l + C_HI / l**2)
        return iv.mpf([lo.a, hi.b])

    def count(a, b):
        if a in exact and b in exact:
            return iv.mpf(exact[b] - exact[a])
        A, B = pi_iv(a), pi_iv(b)
        return iv.mpf([B.a - A.b, B.b - A.a])

    num = {d: iv.mpf(1 if d in (2, 3, 5, 7) else 0) for d in range(1, 10)}
    rows = {}
    for K in range(1, kmax + 1):
        k = K - 1
        if k >= 1:
            for d in range(1, 10):
                num[d] = num[d] + count(d * 10**k, (d + 1) * 10**k)
        if K < 19:
            continue
        T = pi_iv(10**K)
        assert T.a > 0
        worst, arg = None, None
        for d in range(1, 10):
            q = num[d] / T - iv.mpf(1) / 9
            u = iv.mpf(K) * iv.mpf(max(abs(q.a), abs(q.b)))
            if worst is None or u.b > worst.b:
                worst, arg = u, d
        rows[K] = {"upper": float(worst.b), "upper_str": iv.nstr(worst.b, 15) if hasattr(iv, "nstr") else str(worst.b),
                   "digit": arg, "pass": bool(worst.b < THRESH.a)}
    fails = [K for K, r in rows.items() if not r["pass"]]
    first_good = (max(fails) + 1) if fails else 19
    res = {"source": "Dusart 2018 Cor 5.2 (5.4) + exact counts to 1e18; mpmath iv, 60 digits",
           "kmax": kmax, "fails": fails, "passes_for_all_K_from": first_good,
           "max_upper_from_first_good": max(r["upper"] for K, r in rows.items() if K >= first_good),
           "rows": rows, "seconds": round(time.time() - t0, 1)}
    json.dump(res, open(out, "w"), indent=0)
    print(f"fails at K = {fails}; passes for every K = {first_good}..{kmax}; "
          f"largest upper bound there {res['max_upper_from_first_good']:.12f}; "
          f"U(27) = {rows[27]['upper']:.12f}; U({kmax}) = {rows[kmax]['upper']:.12f}; {res['seconds']} s")


if __name__ == "__main__":
    main()
