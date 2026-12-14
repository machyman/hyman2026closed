#!/usr/bin/env python3
"""borel_numerator.py -- the Borel transform of the numerator series (S46, SI Proposition A.29 [SI:prop:esm_borel]).

Claim: with g(u) = f(S(eta e^-u)) (period ell = ln 10), mu_n = E g(Gamma_n) and ghat_m its Fourier coefficients,
    sum_n mu_n z^n = int_0^ell g e^{-(1-z)u} du / (1 - e^{-(1-z) ell}) = sum_m ghat_m / (z_m - z),  z_m = 1 - 2 pi i m / ell,
and mu_n = sum_m ghat_m z_m^{-n-1}, |mu_n - L_f| <= 2 F rho_1^{n+1}, rho_1 = (1 + 4 pi^2/ell^2)^{-1/2}.

Checks, per weight (digit 1 at eta = 1 and 2.5; 1_[1,5) at eta = 3.3):
  1. quotient form = partial sum of sum_n mu_n z^n (n <= 400) at z = 0.5, 0.5i, -0.7 (tolerance 1e-12);
  2. quotient form = symmetric Mittag-Leffler sum (|m| <= 4000) at z = 0.5, 2, 1.5 + 2i, -3 (tolerance 1e-3);
  3. residue: (z - z_1) B(z) at z = z_1 + 1e-20 equals -ghat_1 (tolerance 1e-15);
  4. moments: mu_n = sum_{|m| <= 4000} ghat_m z_m^{-n-1} for 1 <= n <= 60 (tolerance 1e-5);
  5. rate: max_n |mu_n - L_f| / rho_1^{n+1} <= 2 F for n <= 60.
Plant (--plant): z_m = 1 + 2 pi i m / ell in the Mittag-Leffler sum and the moment sum; checks 2 and 4 must fail.

Usage: python3 -I borel_numerator.py OUT.json [--plant]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d_constant as dc  # noqa: E402
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 40
L = mp.log(10)


def pieces_u(p, eta):
    """Intervals of [0, ell) on which g is constant, with its value."""
    cuts = {mp.mpf(0), L}
    for a, b, _ in p:
        for s in (a, b):
            c = mp.log(eta / s)
            while c < 0:
                c += L
            while c >= L:
                c -= L
            cuts.add(c)
    cuts = sorted(cuts)
    out = []
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        if hi - lo > mp.mpf(10) ** -30:
            mid = (lo + hi) / 2
            s = eta * mp.exp(-mid)
            while s < 1:
                s *= 10
            out.append((lo, hi, dc.G(p, s)))
    return out


def lap(pu, w):
    """int_0^ell g(u) e^{-w u} du for the step function g."""
    if abs(w) < mp.mpf(10) ** -30:
        return mp.fsum(v * (hi - lo) for lo, hi, v in pu)
    return mp.fsum(v * (mp.exp(-w * lo) - mp.exp(-w * hi)) / w for lo, hi, v in pu)


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    one = mp.mpf(1)
    cases = [("digit1_eta1", [(one, mp.mpf(2), one)], one),
             ("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5")),
             ("digits1to4_eta3.3", [(one, mp.mpf(5), one)], mp.mpf("3.3"))]
    sgn = 1 if plant else -1
    MX = 4000
    rho1 = (1 + 4 * mp.pi ** 2 / L ** 2) ** mp.mpf(-0.5)
    rep = {"plant": plant, "rho_1": mp.nstr(rho1, 10), "abs_z1": mp.nstr(1 / rho1, 10), "cases": {}}
    allok = True
    for name, p, eta in cases:
        pu = pieces_u(p, eta)
        F = max(abs(v) for _, _, v in p)
        mu = n2.mu(p, eta, 400)

        def B(z):
            return lap(pu, 1 - z) / (1 - mp.exp(-(1 - z) * L))

        gh = {m: lap(pu, 2j * mp.pi * m / L) / L for m in range(-MX, MX + 1)}
        zm = {m: 1 + sgn * 2j * mp.pi * m / L for m in gh}
        Lf = sum(v * mp.log(b / a) for a, b, v in p) / L

        def ML(z):
            return mp.fsum(gh[m] / (zm[m] - z) for m in gh)

        e1 = max(abs(B(z) - mp.fsum(mu[n] * z ** n for n in range(401))) for z in (mp.mpf("0.5"), mp.mpc(0, 0.5), mp.mpf("-0.7")))
        e2 = max(abs(B(z) - ML(z)) for z in (mp.mpf("0.5"), mp.mpf(2), mp.mpc(1.5, 2), mp.mpf(-3)))
        z1 = 1 - 2j * mp.pi / L
        h = mp.mpf(10) ** -20
        e3 = abs(h * B(z1 + h) + gh[1])
        e4 = max(abs(mu[n] - mp.fsum(gh[m] * zm[m] ** (-n - 1) for m in gh)) for n in range(1, 61))
        e5 = max(abs(mu[n] - Lf) / rho1 ** (n + 1) for n in range(61))
        ok = {"series": bool(e1 < 1e-12), "mittag_leffler": bool(e2 < 1e-3), "residue": bool(e3 < 1e-15),
              "moments": bool(e4 < 1e-5), "rate": bool(e5 <= 2 * F)}
        good = all(ok.values())
        allok &= good
        rep["cases"][name] = {"L_f": mp.nstr(Lf, 12), "ghat_1": mp.nstr(gh[1], 10), "err_series": mp.nstr(e1, 3),
                              "err_mittag_leffler": mp.nstr(e2, 3), "err_residue": mp.nstr(e3, 3), "err_moments": mp.nstr(e4, 3),
                              "max_rate_ratio": mp.nstr(e5, 4), "checks": ok, "pass": good}
        print(f"{name:18s} series {mp.nstr(e1, 2)}  ML {mp.nstr(e2, 2)}  residue {mp.nstr(e3, 2)}  moments {mp.nstr(e4, 2)}  "
              f"rate ratio {mp.nstr(e5, 3)} -> {'PASS' if good else 'FAIL'}")
    rep["all_pass"] = bool(allok)
    print("ALL PASS" if allok else "SOME FAIL")
    json.dump(rep, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
