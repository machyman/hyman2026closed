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
