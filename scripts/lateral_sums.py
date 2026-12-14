#!/usr/bin/env python3
"""lateral_sums.py -- lateral Borel sums of the quotient series (S54, SI Proposition A.31 [SI:prop:esm_lateral]).

Claim: on rays of argument +-theta, 0 < theta < arctan(2 pi / ln 10), and for lambda cos(theta) > 1/sin(theta)^2,
    S_pm(lambda) = lambda * int_0^{inf e^{+-i theta}} e^{-lambda zeta} Q(zeta) d zeta
                 = (I_f(N) - C_f +- i pi L_f) / (li(N) +- i pi),
where Q(zeta) = sum t_n zeta^n, I_f(N) = int_2^N f(S(t)) dt / ln t and C_f is the constant of SI Proposition A.26 [SI:prop:esm_D]
(read from data/d_constant.json; C_f is linear in f). Consequences: (N/lambda)(rho_f - S_pm) = D -+ i pi tau
+ (li(2) t_1 - D +- i pi (tau + t_1))/lambda + O(lambda^-2), and D depends on the lower limit of the model.

Checks:
  1. Numerator: Phi_pm(N) = N int_ray e^{-lambda zeta} B(zeta) d zeta, with B the closed form of SI Proposition A.29 [SI:prop:esm_borel],
     equals I_f(N) - C_f +- i pi L_f, at lattice and off-lattice cutoffs N (so Phi - I_f is constant in N), on two
     rays per sign. 40-digit quadrature; tolerance 1e-14 absolute, set by the 15 digits of C_d in d_constant.json.
  2. Quotient: Q solved from its Volterra equation Q + k*Q = B on the ray (trapezoid rule, three meshes, Richardson),
     then Laplace-transformed; agrees with the formula to 1e-8 for three weights, both signs.
  3. Asymptotics: lambda^2 times the remainder of the expansion of (N/lambda)(rho_f - S_+) stays below 3 for
     K = 10..40 and does not grow.
  4. Constant weight: S_pm = 1 exactly. Lower limit: moving it from 2 to 3 shifts D by -I_{2,3}(f) + A_eta I_{2,3}(1);
     for 1_[1,2) at eta = 1 this is (li 3 - li 2)/9, and (N/lambda)(rho^(3) - rho) tends to it.
Plant (--plant): the sign of i pi in the formula reversed; checks 1 and 2 must fail.
Plant (--plant --cf): C_f perturbed by 1e-3 in the claimed formula, sign correct; checks 1 and 2 must fail.

Usage: python3 -I lateral_sums.py OUT.json [--plant [--cf]]
"""
import json
import os
import sys

import mpmath as mp
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 40
ELL = mp.log(10)
TOL_C = mp.mpf(10) ** -14   # C_d are read to 15 significant digits from d_constant.json


def load_C():
    d = json.load(open(os.path.join(HERE, "..", "data", "d_constant.json")))["digits"]
    return {int(k): mp.mpf(v["C"]) for k, v in d.items()}


def C_of(pieces, Cd):
    """C_f for a weight made of whole-digit pieces (C is linear in f; C_1 = -li 2 for the constant weight)."""
    tot = mp.mpf(0)
    for a, b, v in pieces:
        for d in range(int(a), int(b)):
            tot += v * Cd[d]
    return tot


def L_of(pieces):
    return sum(v * mp.log10(mp.mpf(b) / a) for a, b, v in pieces)


def u_intervals(pieces, eta):
    """Intervals of u in [0, ell) where g(u) = f(S(eta e^-u)) equals v, as (alpha, beta, v)."""
    out = []
    le = mp.log(eta)
    for a, b, v in pieces:
        for lo, hi, off in ((mp.mpf(0), le, mp.mpf(0)), (le, ELL, ELL)):
            al, be = max(lo, off + le - mp.log(b)), min(hi, off + le - mp.log(a))
            if be > al:
                out.append((al, be, v))
    return out


def B_mp(zeta, ints):
    s = 1 - zeta
    num = sum(v * (mp.exp(-s * al) - mp.exp(-s * be)) / s for al, be, v in ints)
    return num / (1 - mp.exp(-s * ELL))


def B_np(zeta, ints):
    s = 1 - zeta
    num = sum(complex(v) * (np.exp(-s * float(al)) - np.exp(-s * float(be))) / s for al, be, v in ints)
    return num / (1 - np.exp(-s * float(ELL)))


def I_f(pieces, N):
    K = int(mp.floor(mp.log10(N)))
    eta = N / mp.mpf(10) ** K
    num, den = n2.li_parts(pieces, eta, K)
    return num * N, den * N


def formula(pieces, N, Cd, sign, plant, cf=0):
    If, I = I_f(pieces, N)
    sg = -sign if plant else sign
    return (If - (C_of(pieces, Cd) + cf) + sg * 1j * mp.pi * L_of(pieces)) / (I + mp.li(2) + sg * 1j * mp.pi)


def phi_numerator(pieces, N, theta, sign):
    """N int_ray e^{-lambda zeta} B(zeta) d zeta, with B at the phase of N."""
    lam = mp.log(N)
    K = int(mp.floor(mp.log10(N)))
    ints = u_intervals(pieces, N / mp.mpf(10) ** K)
    w = mp.expj(sign * theta)
    f = lambda r: mp.exp(lam - lam * r * w) * B_mp(r * w, ints) * w  # noqa: E731
    return mp.quad(f, [0, 0.25, 0.5, 1, 2, 4, 8, 16, mp.inf])


def S_quotient_numeric(pieces, N, theta, sign, n):
    """Lateral Laplace sum of Q from a trapezoid solve of Q + k*Q = B on the ray, mesh n on [0, R]."""
    lam = float(mp.log(N))
    K = int(mp.floor(mp.log10(N)))
    ints = u_intervals(pieces, N / mp.mpf(10) ** K)
    w = np.exp(1j * sign * theta)
    R = 16.0
    h = R / n
    r = np.arange(n + 1) * h
    Bv = np.array([B_np(x * w, ints) for x in r])
    kv = 1.0 / (1.0 - r * w) ** 2
    Q = np.zeros(n + 1, dtype=complex)
    Q[0] = Bv[0]
    c = w * h
    for m in range(1, n + 1):
        acc = 0.5 * kv[m] * Q[0] + (np.dot(kv[m - 1:0:-1], Q[1:m]) if m > 1 else 0)
        Q[m] = (Bv[m] - c * acc) / (1 + 0.5 * c)
    e = np.exp(-lam * r * w) * Q
    return lam * w * h * (e.sum() - 0.5 * (e[0] + e[-1]))


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    plant_cf = plant and "--cf" in sys.argv
    cf = mp.mpf("1e-3") if plant_cf else 0
    if plant_cf:
        plant = False   # the C_f plant leaves the sign of i pi correct
    Cd = load_C()
    one = mp.mpf(1)
    cases = {"1_[1,2)": [(1, 2, one)], "1_[9,10)": [(9, 10, one)], "1_[1,5)": [(1, 5, one)]}
    res = {"plant": plant}
    if plant_cf:
        res["plant_cf"] = True

    # 1. numerator identity, lattice and off-lattice cutoffs
    c1, ok1 = [], True
    for name, p in cases.items():
        for N in (mp.mpf(10) ** 4, mp.mpf(370), mp.mpf("2.5e5")):
            for theta in (mp.mpf("0.6"), mp.mpf("1.0")):
                for sign in (1, -1):
                    lhs = phi_numerator(p, N, theta, sign)
                    If, _ = I_f(p, N)
                    sg = -sign if plant else sign
                    rhs = If - (C_of(p, Cd) + cf) + sg * 1j * mp.pi * L_of(p)
                    err = abs(lhs - rhs)
                    ok1 &= bool(err < TOL_C)
                    c1.append({"case": name, "N": mp.nstr(N, 6), "theta": float(theta), "sign": sign, "abs_err": mp.nstr(err, 3)})
    # constant weight: Phi = li(N) - li(2) + li(2) +- i pi
    for sign in (1, -1):
        lhs = phi_numerator([(1, 10, one)], mp.mpf(10) ** 4, mp.mpf("0.8"), sign)
        sg = -sign if plant else sign
        err = abs(lhs - (mp.li(mp.mpf(10) ** 4) + sg * 1j * mp.pi))
        ok1 &= bool(err < mp.mpf(10) ** -18)
        c1.append({"case": "constant", "N": "1e4", "theta": 0.8, "sign": sign, "abs_err": mp.nstr(err, 3)})
    res["numerator_identity"] = {"rows": c1, "pass": bool(ok1)}

    # 2. quotient: Volterra solve on the ray, Richardson over three meshes
    c2, ok2 = [], True
    for name, p in cases.items():
        N = mp.mpf(10) ** 3
        for sign in (1, -1):
            s = [S_quotient_numeric(p, N, 0.95, sign, n) for n in (1024, 2048, 4096)]
            r1 = [(4 * s[i + 1] - s[i]) / 3 for i in range(2)]
            rich = (16 * r1[1] - r1[0]) / 15
            target = complex(formula(p, N, Cd, sign, plant, cf))
            err = abs(rich - target)
            ok2 &= bool(err < 1e-8)
            c2.append({"case": name, "sign": sign, "S_numeric": [rich.real, rich.imag], "formula": [target.real, target.imag], "abs_err": float(err)})
    res["quotient_identity"] = {"rows": c2, "pass": bool(ok2)}

    # 3. asymptotics of (N/lambda)(rho - S_+); 90 digits, since rho - S is of order lambda/N
    mp.mp.dps = 90
    global ELL
    ELL = mp.log(10)
    c3, ok3 = [], True
    for name, p, eta in (("1_[1,2)", cases["1_[1,2)"], one), ("1_[9,10)", cases["1_[9,10)"], one), ("1_[1,5) eta 3.3", cases["1_[1,5)"], mp.mpf("3.3"))):
        t = n2.t_from(n2.mu(p, eta, 4))
        tau = L_of(p) - t[0]
        D = C_of(p, Cd) + mp.li(2) * n2.A_eta(p, eta)
        vals = []
        for K in (10, 20, 30, 40):
            N = eta * mp.mpf(10) ** K
            lam = mp.log(N)
            If, I = I_f(p, N)
            rho = If / I
            S = formula(p, N, Cd, 1, False)
            lhs = (N / lam) * (rho - S)
            pred = D - 1j * mp.pi * tau + (mp.li(2) * t[1] - D + 1j * mp.pi * (tau + t[1])) / lam
            vals.append(float(abs(lhs - pred) * lam ** 2))
        good = max(vals) < 3 and vals[-1] <= vals[0] * 1.5
        ok3 &= bool(good)
        c3.append({"case": name, "D": mp.nstr(D, 12), "tau": mp.nstr(tau, 12), "t1": mp.nstr(t[1], 12),
                   "lambda2_times_remainder_K10_20_30_40": [round(v, 5) for v in vals], "pass": bool(good)})
    res["asymptotics"] = {"rows": c3, "pass": bool(ok3)}

    # 4. constant weight and lower limit
    const_ok = all(abs(formula([(1, 10, one)], mp.mpf(10) ** K, Cd, sg, False) - 1) < TOL_C for K in (3, 10) for sg in (1, -1))
    p = cases["1_[1,2)"]
    Delta = mp.li(3) - mp.li(2)
    shift = Delta / 9
    rows4 = []
    for K in (20, 30, 40):
        N = mp.mpf(10) ** K
        lam = mp.log(N)
        If, I = I_f(p, N)
        rho, rho3 = If / I, If / (I - Delta)
        rows4.append(float((N / lam) * (rho3 - rho) - shift))
    ok4 = const_ok and all(abs(x) * 20 * mp.log(10) < 1 for x in rows4) and abs(rows4[-1]) < abs(rows4[0])
    res["endpoint"] = {"constant_weight_S_equals_1": bool(const_ok), "predicted_shift_(li3-li2)/9": mp.nstr(shift, 15),
                       "gap_K20_30_40": rows4, "pass": bool(ok4)}
    res["all_pass"] = bool(ok1 and ok2 and ok3 and ok4)
    json.dump(res, open(out, "w"), indent=1)
    print("numerator", ok1, "quotient", ok2, [round(r["abs_err"], 12) for r in c2], "asym", ok3, "endpoint", ok4, "all", res["all_pass"])


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
