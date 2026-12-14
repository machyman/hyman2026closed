#!/usr/bin/env python3
"""borel_quotient.py -- local form of the quotient's Borel transform at zeta = 1 (S52, SI Proposition A.30 [SI:prop:esm_quotient]).

Q(z) = sum t_n z^n, where t_n solves sum_j t_j / binom(n, j) = mu_n (main Theorem 2.5 [thm:divergence], part (i)). The proposition states
    Q(1 + w) = -tau / w + A(w) + H(w) log(-w),   H = Q' + R*Q' - tau R,
with R the resolvent of the kernel k(x) = (1 - x)^-2 (R + k*R = -k, convolution from 0), and, by singularity
analysis, the asymptotic expansion to every order J
    t_n = tau - sum_{j<J} h_j j! (n-j-1)! / n! + O(n^(-J-1)),   H(w) = sum_j h_j w^j.

Checks, for each case:
  1. R from the Volterra power series equals -sum_n I_(n+1) x^n / n!, I_m the indecomposable permutations
     (1 - 1/sum m! x^m = sum I_m x^m), for n < 40.
  2. h_0 = tau + t_1 and h_1 = 2 t_2 + tau - t_1.
  3. For J = 0..5 the scaled remainder  -e_J(n) n! / (J! (n-J-1)!)  tends to h_J: at n = NMAX its distance from h_J
     is below 4 (J + 2)^2 / n  times max(1, |h_J|, |h_(J+1)|), and it is closer to h_J at NMAX than at NMAX/2.
  4. The j = 2 weight (tau = t_1 = 0): h_0 = 0 and h_1 = 2 t_2 != 0, so the jump -2 pi i H(w) starts at -4 pi i t_2 w,
     while the zero weight (same tau and t_1) has no jump; a constant weight gives H = 0.
Plant (--plant): drops the term R*Q' from H; checks 2 and 3 must fail for the cases with t_1 != 0.

Usage: python3 -I borel_quotient.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 80
NMAX = 240
JMAX = 5


def series_conv(a, b, n):
    """Coefficients of (A*B)(x) = int_0^x A(x-s) B(s) ds for power series A, B, through x^(n-1)."""
    out = [mp.mpf(0)] * n
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j + 1 < n:
                out[i + j + 1] += ai * bj * mp.factorial(i) * mp.factorial(j) / mp.factorial(i + j + 1)
    return out


def resolvent(n):
    """R + k*R = -k with k = sum (m+1) x^m, solved order by order."""
    k = [mp.mpf(m + 1) for m in range(n)]
    R = [mp.mpf(0)] * n
    for m in range(n):
        kr = series_conv(k[:m], R[:m], m + 1)[m] if m > 0 else mp.mpf(0)
        R[m] = -k[m] - kr
    return R


def indecomposable(n):
    """I_1..I_n from 1 - 1/sum m! x^m."""
    f = [mp.factorial(m) for m in range(n + 1)]
    inv = [mp.mpf(1)] + [mp.mpf(0)] * n
    for m in range(1, n + 1):
        inv[m] = -sum(f[i] * inv[m - i] for i in range(1, m + 1))
    return [-inv[m] for m in range(1, n + 1)]


def H_coeffs(t, tau, R, J, plant):
    dQ = [(n + 1) * t[n + 1] for n in range(J + 1)]
    RQ = series_conv(R[:J + 1], dQ, J + 1)
    return [dQ[j] + (0 if plant else RQ[j]) - tau * R[j] for j in range(J + 1)]


def analyse(name, pieces, eta, R, plant):
    L = sum(v * mp.log10(mp.mpf(b) / a) for a, b, v in pieces)
    t = n2.t_from(n2.mu(pieces, mp.mpf(eta), NMAX))
    tau = L - t[0]
    h = H_coeffs(t, tau, R, JMAX + 1, plant)
    rep = {"case": name, "eta": str(eta), "L_f": mp.nstr(L, 20), "t0": mp.nstr(t[0], 20), "t1": mp.nstr(t[1], 20),
           "t2": mp.nstr(t[2], 20), "tau": mp.nstr(tau, 20), "h": [mp.nstr(x, 15) for x in h[:JMAX + 1]]}
    ok2 = abs(h[0] - (tau + t[1])) < mp.mpf(10) ** -50 and abs(h[1] - (2 * t[2] + tau - t[1])) < mp.mpf(10) ** -50
    rows, ok3 = [], True
    for J in range(JMAX + 1):
        def scaled(n):
            e = t[n] - tau + sum(h[j] * mp.factorial(j) * mp.factorial(n - j - 1) / mp.factorial(n) for j in range(J))
            return -e * mp.factorial(n) / (mp.factorial(J) * mp.factorial(n - J - 1))
        s_hi, s_lo = scaled(NMAX), scaled(NMAX // 2)
        scale = max(mp.mpf(1), abs(h[J]), abs(h[J + 1]))
        d_hi, d_lo = abs(s_hi - h[J]), abs(s_lo - h[J])
        good = d_hi < 4 * (J + 2) ** 2 * scale / NMAX and (d_hi < d_lo or d_hi < mp.mpf(10) ** -30)
        ok3 &= bool(good)
        rows.append({"J": J, "h_J": mp.nstr(h[J], 12), "scaled_at_NMAX": mp.nstr(s_hi, 12), "scaled_at_NMAX/2": mp.nstr(s_lo, 12),
                     "pass": bool(good)})
    rep.update({"h0_h1_pass": bool(ok2), "asymptotic_rows": rows, "asymptotic_pass": bool(ok3)})
    return rep, t, tau, h


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    R = resolvent(40)
    I = indecomposable(41)
    ok1 = all(abs(R[n] + I[n] / mp.factorial(n)) < mp.mpf(10) ** -60 for n in range(40))
    cases = [("digit 1, eta = 1", [(1, 2, 1)], 1), ("digit 9, eta = 1", [(9, 10, 1)], 1),
             ("1_[1,5), eta = 3.3", [(1, 5, 1)], mp.mpf("3.3"))]
    reps = []
    for name, pieces, eta in cases:
        rep, *_ = analyse(name, pieces, eta, R, plant)
        reps.append(rep)
    j2 = n2.j2_pieces()
    rep, t, tau, h = analyse("j = 2 weight on digits 1-3, eta = 1", j2, 1, R, plant)
    ok4 = abs(tau) < mp.mpf(10) ** -50 and abs(t[1]) < mp.mpf(10) ** -50 and abs(h[0]) < mp.mpf(10) ** -50 \
        and abs(h[1] - 2 * t[2]) < mp.mpf(10) ** -50 and abs(t[2]) > mp.mpf("0.003")
    rep["jump_leading_coefficient_of_w"] = mp.nstr(-4 * mp.pi * t[2], 15) + " i"
    reps.append(rep)
    const = [(1, 10, mp.mpf("0.7"))]
    tc = n2.t_from(n2.mu(const, mp.mpf(1), 12))
    tauc = sum(v * mp.log10(mp.mpf(b) / a) for a, b, v in const) - tc[0]
    hc = H_coeffs(tc, tauc, R, 6, plant)
    ok4 &= all(abs(x) < mp.mpf(10) ** -50 for x in hc)
    res = {"plant": plant, "NMAX": NMAX, "resolvent_equals_indecomposable_pass": bool(ok1),
           "R_first": [mp.nstr(x, 10) for x in R[:8]], "I_first": [mp.nstr(x, 10) for x in I[:8]],
           "cases": reps, "j2_and_constant_pass": bool(ok4)}
    res["all_pass"] = bool(ok1 and ok4 and all(r["h0_h1_pass"] and r["asymptotic_pass"] for r in reps))
    json.dump(res, open(out, "w"), indent=1)
    for r in reps:
        print(r["case"], "tau", r["tau"][:12], "h0/h1", r["h0_h1_pass"], "asym", r["asymptotic_pass"],
              [x["scaled_at_NMAX"] for x in r["asymptotic_rows"]])
    print("resolvent", ok1, "j2/const", ok4, "all_pass", res["all_pass"])


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
