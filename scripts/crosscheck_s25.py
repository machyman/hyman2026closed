"""S25 cross-check of sawtooth_exact.json against independently built tables of the paper.

Checks (tolerance = rounding of the printed table):
 (1) K = 6, eta in {1, 2, 3, 5, 9}: actual pi_1/pi, P_1, P_1 + Phi_1/K against main Table 4 [tab:two_scale_validation] (S11 generator).
 (2) eta = 1, K in {6, 12, 18}: exact pi_d/pi - 1/9 for d = 1, 9 against the observed deviations, now SI Table 9 [SI:tab:esm_error_analysis] (main Table 3 until v1_28_0).
 (3) eta = 1: two-scale value equals 1/9 + c_d/K with c_d from Corollary 2.2 [cor:constants] (closed form, log10).
 (4) planted fault: perturb one exact value by 1e-3 and confirm check (1) fails.
Usage: python3 -I crosscheck_s25.py sawtooth_exact.json
"""
import json
import math
import sys

pts = json.load(open(sys.argv[1]))["points"]


def g(K, m, d, f):
    return pts[f"{K},{m}"][str(d)][f]


T4 = {1: (0.1221, 0.1111, 0.1205), 2: (0.5373, 0.5556, 0.5380), 3: (0.3691, 0.3704, 0.3695),
      5: (0.2296, 0.2222, 0.2299), 9: (0.1328, 0.1235, 0.1330)}
T3 = {6: (0.0110, -0.0063), 12: (0.0051, -0.0029), 18: (0.0033, -0.0019)}


def c(d):
    return (10 / 9 - (d + 1) * math.log10(d + 1) + d * math.log10(d)) / 9


def run(p):
    ok = True
    for m, (a, P, ts) in T4.items():
        got = (p(6, m, 1, "exact"), p(6, m, 1, "P"), p(6, m, 1, "two_scale"))
        good = all(abs(x - y) <= 0.00005 + 1e-12 for x, y in zip(got, (a, P, ts)))
        ok &= good
        print(f"(1) eta={m}: {['%.4f' % x for x in got]} vs {(a, P, ts)} {'OK' if good else 'FAIL'}")
    for K, (d1, d9) in T3.items():
        got = (p(K, 1, 1, "exact") - 1 / 9, p(K, 1, 9, "exact") - 1 / 9)
        good = abs(got[0] - d1) <= 0.00005 and abs(got[1] - d9) <= 0.00005
        ok &= good
        print(f"(2) K={K}: {['%.4f' % x for x in got]} vs {(d1, d9)} {'OK' if good else 'FAIL'}")
    for K in (6, 9, 12, 18):
        for d in (1, 9):
            good = abs(p(K, 1, d, "two_scale") - (1 / 9 + c(d) / K)) < 1e-12
            ok &= good
            if not good:
                print(f"(3) K={K} d={d} FAIL")
    print("(3) eta=1 two-scale = 1/9 + c_d/K:", "OK" if ok else "see above")
    return ok


main_ok = run(g)


def planted(K, m, d, f):
    v = g(K, m, d, f)
    return v + 1e-3 if (K, m, d, f) == (6, 2, 1, "exact") else v


print("--- planted fault (expect FAIL) ---")
planted_ok = run(planted)
print("RESULT:", "PASS" if main_ok and not planted_ok else "CHECK FAILED")
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
sys.exit(0 if main_ok and not planted_ok else 1)
