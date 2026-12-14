#!/usr/bin/env python3
"""j2_example.py -- a step weight on digits 1-3 with tau_f = c_f^(1) = 0 (S37, review round 7, C1).

Builds f = w1 1_[1,2) + w2 1_[2,3) + w3 1_[3,4) with (w1, w2, w3) the cross product of the tau row and the t_1 row,
so tau_f = t_1 = 0 exactly; checks the first nonzero index j = 2 and the growth t_n C(n,2) -> -t_2.
Uses the Gamma-moment routines of ex02_general_weight.py (imported from its folder).

Usage: python3 -I j2_example.py PATH_TO_ex02_DIR OUT.json
"""
import json
import sys

sys.path.insert(0, sys.argv[1])
import mpmath as mp  # noqa: E402
import ex02_general_weight as ex  # noqa: E402

mp.mp.dps = 40
L = mp.log(10)
NMAX = 60


def row(d):
    p = [(mp.mpf(d), mp.mpf(d + 1), mp.mpf(1))]
    E = ex.E_moments(p, 1)
    A = mp.mpf(1) / 9
    Lf = mp.log10(mp.mpf(d + 1) / d)
    return Lf - A, E[1] - A          # tau, t_1


r = [row(d) for d in (1, 2, 3)]
a = [x[0] for x in r]
b = [x[1] for x in r]
w = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
m = max(abs(x) for x in w)
w = [x / m for x in w]
pieces = [(mp.mpf(d), mp.mpf(d + 1), w[i]) for i, d in enumerate((1, 2, 3))]
E = ex.E_moments(pieces, NMAX)
t = ex.t_from_E(E)
tau = sum(w[i] * a[i] for i in range(3))
ratios = {n: mp.nstr(t[n] * mp.binomial(n, 2) / (-t[2]), 8) for n in (10, 20, 40, 60)}
c2 = t[2] * 2 / L ** 2
out = {"weights": [mp.nstr(x, 20) for x in w], "tau_f": mp.nstr(tau, 5), "t1": mp.nstr(t[1], 5),
       "t2": mp.nstr(t[2], 15), "c2": mp.nstr(c2, 15), "t_n_C(n,2)/(-t2)": ratios}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
