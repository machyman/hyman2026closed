"""Scaled singular weights: w = cross(p'(1), p''(1)) on digits 1-3, normalized to w_1 = 1; print w and W3.
Usage: python3 -I check_singular2.py"""
import mpmath as mp

mp.mp.dps = 50


def p(d, a):
    return ((d + 1) ** a - d ** a) / (10 ** a - 1)


u = [mp.diff(lambda a: p(d, a), 1, 1) for d in (1, 2, 3)]
v = [mp.diff(lambda a: p(d, a), 1, 2) for d in (1, 2, 3)]
z = [mp.diff(lambda a: p(d, a), 1, 3) for d in (1, 2, 3)]
w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
w = [x / w[0] for x in w]
print("w =", [mp.nstr(x, 5) for x in w], " W3 =", mp.nstr(sum(a * b for a, b in zip(w, z)), 5))
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
# Pass: the scaled weights stay singular (w.u = w.v = 0 to 1e-30 at 50 digits) and W3 != 0; thresholds: pick.
W1, W2, W3 = (sum(a * b for a, b in zip(w, y)) for y in (u, v, z))
ok = abs(W1) < mp.mpf(10) ** -30 and abs(W2) < mp.mpf(10) ** -30 and abs(W3) > mp.mpf(10) ** -6
print("scaled singular construction:", "PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
