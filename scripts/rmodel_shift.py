#!/usr/bin/env python3
"""Scaled shift sqrt(N) * (R-model proportion - li-model proportion) at N = 10^K, every digit, every K in a range.
Checks main §3 [sec:rh] (the R(x)-model paragraph; SI Figure 1 [SI:fig:esm_rh_gap]). S35: every integer K (was K = 6, 9, 12, 15, 18), with the maximizing digit.

Usage: python3 -I rmodel_shift.py OUT.json [KMIN=4] [KMAX=18]
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 40


def digit_sum(F, d, N):
    tot = mp.mpf(0)
    k = 0
    while d * mp.mpf(10) ** k < N:
        lo = max(d * mp.mpf(10) ** k, mp.mpf(2))
        hi = min((d + 1) * mp.mpf(10) ** k, N)
        if hi > lo:
            tot += F(hi) - F(lo)
        k += 1
    return tot


def main():
    out = sys.argv[1]
    kmin = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 18
    rows = {}
    for K in range(kmin, kmax + 1):
        N = mp.mpf(10) ** K
        I = mp.li(N) - mp.li(2)
        R = mp.riemannr(N) - mp.riemannr(2)
        s = {d: float(mp.sqrt(N) * (digit_sum(mp.riemannr, d, N) / R - digit_sum(mp.li, d, N) / I)) for d in range(1, 10)}
        dmax = max(s, key=lambda d: abs(s[d]))
        rows[K] = {"shift": s, "max_abs": abs(s[dmax]), "argmax_digit": dmax}
        print(K, "max", round(abs(s[dmax]), 5), "digit", dmax, flush=True)
    sub = {K: r for K, r in rows.items() if 6 <= K <= 18}
    summary = {"max_abs_6_18": max(r["max_abs"] for r in sub.values()) if sub else None,
               "argmax_digits_6_18": sorted({r["argmax_digit"] for r in sub.values()}),
               "max_abs_all": max(r["max_abs"] for r in rows.values())}
    print("summary", summary)
    json.dump({"rows": rows, "summary": summary}, open(out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
