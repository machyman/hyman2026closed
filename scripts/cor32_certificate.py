#!/usr/bin/env python3
"""Interval-arithmetic certificate for Corollary 3.2 [cor:effective], 16 <= K <= KMAX (research-exploration R7_3:
no uncontrolled floating-point step inside a proof).

For each decade k and digit d, the li-model integral
    J_{d,k} = 10^k * int_{max(d, 2/10^k)}^{d+1} ds / (k ln10 + ln s)
has a convex positive integrand (on t > 1), so the composite midpoint rule is a rigorous lower
bound and the composite trapezoid rule a rigorous upper bound. Every node value is evaluated in
mpmath interval arithmetic (iv), so rounding is enclosed as well. Summing gives intervals for
I_d(10^K) and I(10^K); then the interval for rho_d - 1/9 and the bound
    K * max_d |rho_d - 1/9| + 0.27 K (K ln 10)^2 10^{-K/2} < 0.06
is checked with interval upper ends only.

--plant FAULT: deliberately corrupt the computation to show the check can fail
  (shift_digit1: add 3e-4/K, above the 2.05e-4 margin, to the upper end of |rho_1 - 1/9| at K = 16).

Usage: python3 cor32_certificate.py KMAX NSUB OUT.json [--plant shift_digit1]
"""
import json
import sys

from mpmath import iv, mp

iv.prec = 96
mp.prec = 96


def decade_bounds(d, k, n):
    """Rigorous [lo, hi] for int over t in [d 10^k, (d+1) 10^k] (t >= 2) of dt/ln t."""
    a = iv.mpf(max(d * 10 ** k, 2))
    b = iv.mpf((d + 1) * 10 ** k)
    if (d + 1) * 10 ** k <= 2:
        return iv.mpf(0), iv.mpf(0)
    h = (b - a) / n
    f = lambda t: 1 / iv.log(t)
    mid = iv.mpf(0)
    for i in range(n):
        mid += f(a + (i + iv.mpf(0.5)) * h)
    mid *= h
    trap = (f(a) + f(b)) / 2
    for i in range(1, n):
        trap += f(a + i * h)
    trap *= h
    return mid, trap


def main() -> int:
    kmax, nsub, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    plant = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == "--plant" else None
    lo = {d: iv.mpf(0) for d in range(1, 10)}
    hi = {d: iv.mpf(0) for d in range(1, 10)}
    L = iv.log(10)
    worst = None
    rows = {}
    ok = True
    for K in range(1, kmax + 1):
        k = K - 1
        for d in range(1, 10):
            m, t = decade_bounds(d, k, nsub)
            lo[d] += m
            hi[d] += t
        if K < 16:
            continue
        Ilo = sum(lo.values(), iv.mpf(0))
        Ihi = sum(hi.values(), iv.mpf(0))
        dev_hi = iv.mpf(0)
        for d in range(1, 10):
            r_lo = lo[d] / Ihi  # rho_d lower end
            r_hi = hi[d] / Ilo  # rho_d upper end
            dev = iv.mpf([r_lo.a, r_hi.b]) - iv.mpf(1) / 9  # rigorous enclosure of rho_d - 1/9
            up = iv.mpf(max(abs(dev.a), abs(dev.b)))
            if plant == "shift_digit1" and K == 16 and d == 1:
                up = up + iv.mpf("3e-4") / K
            dev_hi = iv.mpf(max(dev_hi.b, up.b))
        gap = iv.mpf("0.27") * (K * L) ** 2 / iv.mpf(10) ** (iv.mpf(K) / 2)
        total = K * dev_hi + K * gap
        margin = mp.mpf((iv.mpf("0.06") - total).a)  # rigorous lower end of the margin
        if margin <= 0:
            ok = False
        if worst is None or margin < worst[1]:
            worst = (K, margin)
        if K <= 20 or K % 100 == 0:
            rows[K] = {"K_dev_upper": float(mp.mpf((K * dev_hi).b)), "margin_lower": float(margin)}
    res = {"KMAX": kmax, "NSUB": nsub, "iv_prec_bits": iv.prec, "plant": plant,
           "all_margins_positive_16_to_KMAX": ok, "min_margin": {"K": worst[0], "margin": float(worst[1])},
           "rows": rows}
    json.dump(res, open(out, "w"), indent=1)
    print(f"plant={plant} certified={ok} min margin {float(worst[1]):.3e} at K={worst[0]}")
    # Exit convention of the README (RCS1 W3, 2026-12-14): normal run 0 if certified, 2 if not (unchanged);
    # --plant run 0 if the planted fault was caught (not certified), 1 if it went unnoticed.
    if plant:
        return 0 if not ok else 1
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
