#!/usr/bin/env python3
"""zero_phases.py -- the sign rule, the 18 zero phases of the strength and the 10 zero phases of the truncation constant
(main §2.3 [sec:divergence] and Fig. 4 [fig:divergence], panel (c); SI Table 4 [SI:tab:esm_phases]). Revised S51 after round 10 (VEE-001, VES-003, I15).

For the digit d at cutoff phase eta, P_d(eta) = (1/9 + 1(d < m) + (eta - m) 1(d = m)) / eta with m = floor(eta),
the strength is tau_d(eta) = log10(1 + 1/d) - P_d(eta) (Theorem 2.5 [thm:divergence] with f = 1_[d,d+1); SI Prop. A.24 [SI:prop:esm_phase]), and the leading
truncation constant is D_d(eta) = C_d + li(2) P_d(eta) (SI Prop. A.26 [SI:prop:esm_D]).
Claims checked:
  1. sign rule: tau_d(1) > 0 for d <= 3 and < 0 for d >= 4;
  2. tau_d has exactly two zeros per digit on [1, 10) (sign scan of every smooth piece) and they equal the closed forms
     (d - 1/9)/(1 - log10(1 + 1/d)) and (10/9)/log10(1 + 1/d) for d <= 3, (1/9)/log10(1 + 1/d) for d >= 4;
  3. at each of the 18 zeros: the Gamma-moment recursion gives tau = 0, t_1 agrees with the closed form
     t_1 = P_d(eta) ln(eta) - B'(1)/eta, min |t_1| >= 0.0089 (the printed bound), and n t_n -> -t_1;
  4. D_d has no zero for d <= 4 and exactly two for d = 5..9, at (1/9)/a and (d - 1/9)/(1 - a), a = -C_d/li(2);
     tau_d is nonzero at each of these ten phases.
Plant (--plant) perturbs every check: sign threshold 1/8 for 1/9; closed forms shifted by 0.01 (the recursion is run there);
the scan run on tau_d + 0.2; li(2) replaced by 1 in D_d. Each of checks 1-4 must then fail.

Usage: python3 -I zero_phases.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d_constant as dc  # noqa: E402
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 40
NMAX = 100
T1_BOUND = mp.mpf("0.0089")


def P(d, eta):
    m = int(mp.floor(eta))
    return (mp.mpf(1) / 9 + (1 if d < m else 0) + ((eta - m) if d == m else 0)) / eta


def tau(d, eta):
    return mp.log10(1 + mp.mpf(1) / d) - P(d, eta)


def scan(fun):
    out = []
    for m in range(1, 10):
        a, b = mp.mpf(m), mp.mpf(m + 1) - mp.mpf(10) ** -20
        xs = [a + (b - a) * k / 4000 for k in range(4001)]
        for x0, x1 in zip(xs, xs[1:]):
            if fun(x0) * fun(x1) < 0:
                out.append(mp.findroot(fun, (x0, x1), solver="bisect"))
            elif fun(x0) == 0:
                out.append(x0)
    return out


def closed(d):
    lg = mp.log10(1 + mp.mpf(1) / d)
    return sorted([(d - mp.mpf(1) / 9) / (1 - lg), (mp.mpf(10) / 9) / lg if d <= 3 else (mp.mpf(1) / 9) / lg])


def t1_closed(d, eta):
    """t_1 = P_d(eta) ln eta - B'(1)/eta (Laplace transform of the digit weight; independent of the recursion)."""
    L = mp.log(10)
    Bp = ((d + 1) * mp.log(d + 1) - d * mp.log(d)) / 9 - 10 * L / 81
    if eta > d:
        u = min(eta, mp.mpf(d + 1))
        Bp += u * mp.log(u) - d * mp.log(d)
    return P(d, eta) * mp.log(eta) - Bp / eta


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    li2 = mp.mpf(1) if plant else mp.li(2)
    rep = {"plant": plant, "digits": {}}
    thr = mp.mpf(1) / 8 if plant else mp.mpf(1) / 9
    sign_ok = all((mp.log10(1 + mp.mpf(1) / d) > thr) == (d <= 3) for d in range(1, 10))
    rep["sign_rule"] = {"tau_d(1)": {d: mp.nstr(tau(d, mp.mpf(1)), 6) for d in range(1, 10)}, "pass": bool(sign_ok)}
    count_ok, closed_ok, deg_ok, d_ok = True, True, True, True
    t1s = []
    for d in range(1, 10):
        z = scan((lambda x, d=d: tau(d, x) + mp.mpf("0.2")) if plant else (lambda x, d=d: tau(d, x)))
        c = closed(d)
        count_ok &= len(z) == 2
        closed_ok &= len(z) == 2 and all(abs(a - b) < mp.mpf(10) ** -15 for a, b in zip(sorted(z), c))
        rows = []
        for eta in c:
            e = eta + (mp.mpf("0.01") if plant else 0)
            p = [(mp.mpf(d), mp.mpf(d + 1), mp.mpf(1))]
            t = n2.t_from(n2.mu(p, e, NMAX))
            taue = mp.log10(1 + mp.mpf(1) / d) - n2.A_eta(p, e)
            tc = t1_closed(d, e)
            t1s.append(abs(t[1]))
            ok = bool(abs(taue) < mp.mpf(10) ** -25 and abs(t[1] - tc) < mp.mpf(10) ** -25 and abs(t[1]) >= T1_BOUND
                      and abs(NMAX * t[NMAX] + t[1]) < mp.mpf("0.1") * abs(t[1]))
            deg_ok &= ok
            rows.append({"eta": mp.nstr(eta, 12), "tau": mp.nstr(taue, 3), "t1": mp.nstr(t[1], 10), "t1_closed": mp.nstr(tc, 10),
                         "n_t_n": {n: mp.nstr(n * t[n], 8) for n in (25, 50, 100)}, "pass": ok})
        C, _ = dc.C_f([(mp.mpf(d), mp.mpf(d + 1), mp.mpf(1))])
        a = -C / li2
        zD = scan(lambda x, C=C, d=d: C + li2 * P(d, x))
        expect = [] if d <= 4 else sorted([(mp.mpf(1) / 9) / a, (d - mp.mpf(1) / 9) / (1 - a)])
        dz_ok = len(zD) == len(expect) and all(abs(x - y) < mp.mpf(10) ** -15 for x, y in zip(sorted(zD), expect))
        dz_ok = dz_ok and all(abs(tau(d, x)) > mp.mpf(10) ** -3 for x in zD)
        d_ok &= dz_ok
        rep["digits"][d] = {"tau_zeros_scan": [mp.nstr(x, 12) for x in z], "tau_zeros_closed": [mp.nstr(x, 12) for x in c],
                            "recursion": rows, "C_d": mp.nstr(C, 14), "a_star": mp.nstr(a, 12),
                            "D_zeros": [mp.nstr(x, 12) for x in sorted(zD)],
                            "tau_at_D_zeros": [mp.nstr(tau(d, x), 10) for x in sorted(zD)], "D_zeros_pass": bool(dz_ok)}
        print(d, [mp.nstr(x, 8) for x in c], [r["t1"] for r in rows], "D zeros", [mp.nstr(x, 8) for x in sorted(zD)])
    rep["min_abs_t1"] = mp.nstr(min(t1s), 12)
    rep["count_pass"], rep["closed_form_pass"], rep["degenerate_pass"], rep["D_zeros_pass_all"] = (
        bool(count_ok), bool(closed_ok), bool(deg_ok), bool(d_ok))
    rep["all_pass"] = bool(sign_ok and count_ok and closed_ok and deg_ok and d_ok)
    print("sign", sign_ok, "count", count_ok, "closed", closed_ok, "degenerate", deg_ok, "D zeros", d_ok, "min|t1|", rep["min_abs_t1"])
    print("ALL PASS" if rep["all_pass"] else "SOME FAIL")
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
