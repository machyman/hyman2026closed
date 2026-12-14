"""Check the singular-estimator construction (ChatGPT VES-001): weights w = u x v on digits 1-3
with u = p'(1), v = p''(1); report W1, W2, W3 = w . p'''(1). Usage: python3 -I check_singular.py"""
import mpmath as mp

mp.mp.dps = 60


def p(d, a):
    return ((d + 1) ** a - d ** a) / (10 ** a - 1)


def der(d, k):
    return mp.diff(lambda a: p(d, a), 1, k)


u = [der(d, 1) for d in (1, 2, 3)]
v = [der(d, 2) for d in (1, 2, 3)]
z = [der(d, 3) for d in (1, 2, 3)]
w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
W1 = sum(a * b for a, b in zip(w, u))
W2 = sum(a * b for a, b in zip(w, v))
W3 = sum(a * b for a, b in zip(w, z))
print("W1 =", mp.nstr(W1, 5), " W2 =", mp.nstr(W2, 5), " W3 =", mp.nstr(W3, 12))
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
# Pass: the construction is singular (W1 = W2 = 0 to 1e-40 at 60 digits) and W3 != 0 (|W3| > 1e-6); thresholds: pick.
ok = abs(W1) < mp.mpf(10) ** -40 and abs(W2) < mp.mpf(10) ** -40 and abs(W3) > mp.mpf(10) ** -6
print("singular construction:", "PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
