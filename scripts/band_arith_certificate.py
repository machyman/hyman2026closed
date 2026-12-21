#!/usr/bin/env python3
"""Certificate for the arithmetic part of the certified two-scale band (S66, P4; main l.735).

Source:        J. M. Hyman, hyman2026closed, manuscript v1_42_0 (main and SI), build 2026-12-18; implements Corollary 3.4 [cor:band].
Equations implemented: Theorem 3.1 [thm:rh] (the identity for G_d in its proof outline, part (ii));
                       Corollary 3.3 [cor:effective] part (b) (Johnston's range);
                       SI Lemma A.9 [SI:lem:esm_dusart_tail] (integration by parts for I(x)).
External inputs, read in this conversation:
    dusart2018explicit, Theorem 5.1: for x >= 4e9,
        pi(x) = x/l (1 + 1/l + 2/l^2 + O*(7.32/l^3)),  l = ln x;
    dusart2018explicit, Corollary 5.2, Eq. (5.4) and the proof of Theorem 5.1: for x >= 88789,
        pi(x) >= x/l (1 + 1/l + 2/l^2);
    johnston2022improving, Corollary 3.3 with (3.6): |pi(x) - li(x)| < sqrt(x) ln x/(8 pi), 2657 <= x <= 1.101e26.

Bounds K^2 max_d |G_d(N)|, G_d = pi_d(N)/pi(N) - r_d(N), over every real N >= 10^19:

(A) given the certified proof of RH (main Remark 3.2 [rem:rh_status]), or unconditionally for N <= 1.101e26:
    |G_d| <= 0.27 (log N)^2 / sqrt(N) (Theorem 3.1(ii)); K^2 times this is largest at N = 10^K within a
    decade and decreases in K for K >= 19.

(B) unconditionally, K >= 26: from the identity
        G_d pi(N) = sum over digit-d interval endpoints e <= N of +-Delta_I(e) + theta Delta_I(N) + (one-digit part),
    with Delta_I = pi - I, I(x) = li(x) - li(2), |theta| <= 1 and |one-digit part| <= 1/ln 2 < 1.45:
        |G_d| <= [sum_e eps(e) + eps(N) + 1.45] / pi_low(N),  pi_low(N) = N/l (1 + 1/l + 2/l^2).
    eps(e) = |Delta_I(e)| exactly for e <= 9e18 (exact counts), Johnston + li(2) up to 1.101e26, and above
        eps_D(x) = 6 x/l^4 (1 + 4/l + 40/l^2) + c1,
    from Dusart: with h(x) = I(x) - x/l(1 + 1/l + 2/l^2) - 6x/l^4 one has h' = 24/l^5 and h(2) > -71.1, so
    h(x) lies in [-71.1, 24 A0 + 24 x/l^5 (1 + 10/l)] with A0 = int_2^{e^12} dt/log^5 t (for x >= e^12, using
    (x/l^5 (1 + 10/l))' >= 1/l^5 for l >= 12); then -6x/l^4 - 24x/l^5(1+10/l) - 24 A0 <= Delta_I <= 1.32 x/l^4 + 71.1.
    On each piece eta in [m, m+1) the endpoint set is fixed and both (S + 1.45)/pi_low(N) and eps_D(N)/pi_low(N)
    decrease in N, so the supremum over the piece is the value at eta = m. Computed for 26 <= K <= KMAX;
    an analytic bound covers K > KMAX (KMAX >= 10^4).

--plant shrink_eps uses eps_D/10; band_check.py tests eps_D against Dusart's enclosure minus I(x)
    computed directly, and that test must fail for the planted bound.

Author:  James M. Hyman, Department of Mathematics, Tulane University, mhyman@tulane.edu
Date:    2026-12-20   Version v1_2_0 (A7: outward-rounded decisions; v1_1_0 2026-12-18 part (A) from K = 14, R-66.2)
Usage:   python3 band_arith_certificate.py EXACT.json OUT.json [--kmax 10000] [--plant shrink_eps]
"""
import json
import math
import sys
import time

from flint import arb, ctx

ctx.prec = 128
L = arb(10).log()
PI = arb.pi()
LI2 = arb(2).li()
JOHNSTON_TOP = 1101 * 10 ** 23                     # 1.101e26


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


def A0_upper(n=40000):
    """Upper Riemann sum of the decreasing integrand 1/log^5 t on a geometric grid of [2, e^12]."""
    a, b = arb(2), arb(12).exp()
    r = (b / a) ** (arb(1) / n)
    tot, t = arb(0), a
    for _ in range(n):
        t2 = t * r
        tot += (t2 - t) / t.log() ** 5
        t = t2
    return tot


def main() -> int:
    args = sys.argv[1:]
    exact = {int(k): int(v) for k, v in json.load(open(args[0]))["pi"].items()}
    out = args[1]
    kmax = int(args[args.index("--kmax") + 1]) if "--kmax" in args else 10000
    plant = args[args.index("--plant") + 1] if "--plant" in args else None
    t0 = time.time()

    h2 = -(2 / LN2() + 2 / LN2() ** 2 + 4 / LN2() ** 3 + 12 / LN2() ** 4)
    assert -h2 < arb("71.1")
    A0 = A0_upper()
    c1 = max(71.1, upper(24 * A0)) + 1
    dfac = arb("0.1") if plant == "shrink_eps" else arb(1)

    def eps_D(x):
        xx = arb(x)
        l = xx.log()
        return dfac * 6 * xx / l ** 4 * (1 + 4 / l + 40 / l ** 2) + c1

    def eps(e):
        if e in exact:
            return abs(arb(exact[e]) - (arb(e).li() - LI2))
        if e <= JOHNSTON_TOP:
            assert e >= 2657
            xx = arb(e)
            return xx.sqrt() * xx.log() / (8 * PI) + LI2
        return eps_D(e)

    def pi_low(x):
        xx = arb(x)
        l = xx.log()
        return xx / l * (1 + 1 / l + 2 / l ** 2)

    # (A) RH-given / Johnston range
    rhA = {K: upper(arb("0.27") * K ** 2 * (K * L) ** 2 / arb(10) ** (arb(K) / 2)) for K in range(14, 27)}
    ratio_ok = all(bool(((arb(K + 1) / K) ** 4) / arb(10).sqrt() < 1) for K in range(14, 200))

    # (B) unconditional, 26 <= K <= kmax: cumulative endpoint sums per digit for levels k = 1..K-1
    cum = {d: arb(0) for d in range(1, 10)}
    rowsB, worstB = {}, (0.0, None)
    for k in range(1, kmax + 1):
        K = k + 1                                       # after adding level k, sums cover k <= K-1
        for d in range(1, 10):
            cum[d] += eps(d * 10 ** k) + eps((d + 1) * 10 ** k)
        if K < 26:
            continue
        best = 0.0
        for mpiece in range(1, 10):
            N0 = mpiece * 10 ** K
            den = pi_low(N0)
            epsN = eps_D(N0)
            for d in range(1, 10):
                s = cum[d]
                if d < mpiece:
                    s = s + eps(d * 10 ** K) + eps((d + 1) * 10 ** K)
                elif d == mpiece:
                    s = s + eps(d * 10 ** K)
                val = upper(K ** 2 * (s + epsN + arb("1.45")) / den)
                best = max(best, val)
        rowsB[K] = best
        if best > worstB[0]:
            worstB = (best, K)
        if K == kmax:
            break
    # analytic tail K > kmax (kmax >= 10^4): see the docstring of tail_bound
    tail = tail_bound(kmax + 1, c1)
    res = {"script": "band_arith_certificate.py v1_2_0 (A7 outward rounding)", "plant": plant, "A0_upper": upper(A0), "c1": c1,
           "rh_given": {"per_K_14_26": rhA, "max": max(rhA.values()), "decreasing_beyond": ratio_ok},
           "unconditional": {"K26": rowsB.get(26), "K30": rowsB.get(30), "K100": rowsB.get(100),
                             "K1000": rowsB.get(1000), "Kmax": rowsB.get(kmax), "max": worstB[0],
                             "argmax": worstB[1], "times_K_max": max(K * v for K, v in rowsB.items()),
                             "tail_beyond_kmax": tail},
           "per_K": {K: v for K, v in rowsB.items() if K <= 60 or K % 500 == 0},
           "seconds": round(time.time() - t0, 1)}
    json.dump(res, open(out, "w"), indent=1)
    print(f"plant={plant}  (A) max K^2|G| = {res['rh_given']['max']:.3e} at K = 14 (decreasing: {ratio_ok})")
    print(f"(B) K^2|G| <= {rowsB[26]:.5f} (K=26), {rowsB[30]:.5f} (30), {rowsB[100]:.5f} (100), "
          f"{rowsB[1000]:.6f} (1000); max {worstB[0]:.5f} at K = {worstB[1]}; max K*bound {res['unconditional']['times_K_max']:.4f};"
          f" tail beyond {kmax}: {tail:.2e}; {res['seconds']} s")
    return 0


def LN2():
    return arb(2).log()


def tail_bound(K0, c1):
    """Analytic bound of K^2 |G_d| for all K >= K0 >= 10^4.
    Endpoints with k >= 3K/4 have l_e >= (3/4) K L, so eps_D(e) <= 6 (4/3)^4 (1.08) e/(K L)^4 + c1; their sum
    with eps(N) is at most 5.12 N times that (sum of endpoints <= 2.12 10^K + 2N <= 4.12 N). Endpoints with
    k < 3K/4 contribute at most sum e <= 2.3 10^{3K/4+1}. pi_low(N) >= N/((K+1) L). The resulting bound
    5.12 * 6 * 1.08 (4/3)^4 (K+1)/(K^2 L^3) + K^2 (K+1) L [2.3 10^{1 - K/4} + (2K + 4)(c1 + 1.45) 10^{-K}]
    decreases in K, so its value at K0 covers every K >= K0."""
    K = arb(K0)
    main = arb("5.12") * 6 * arb("1.08") * (arb(4) / 3) ** 4 * (K + 1) / (K ** 2 * L ** 3)
    small = K ** 2 * (K + 1) * L * (arb("2.3") * arb(10) ** (1 - K / 4) + (2 * K + 4) * (c1 + arb("1.45")) * arb(10) ** (-K))
    return upper(main + small)


if __name__ == "__main__":
    raise SystemExit(main())
