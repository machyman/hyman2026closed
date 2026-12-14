#!/usr/bin/env python3
"""offphase_1overK.py (S40, VES-002): at a fixed phase eta, the coefficients of rho_f(eta 10^K) in powers of 1/K.

With lambda = K l + a, a = ln eta, lambda^{-n} = (K l)^{-n} (1 + a/(K l))^{-n}, so the coefficient of K^{-N} is
beta_N = l^{-N} sum_{n=1}^{N} b_n binom(N-1, n-1) (-a)^{N-n}.  Claim: l^N beta_N / N! -> tau / eta, with
next term (a tau - tau - t_1)/(eta N).

Usage: python3 -I offphase_1overK.py OUT.json
"""
import json
import sys

import mpmath as mp

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 60
NMAX = 80


def main():
    one = mp.mpf(1)
    rep = {}
    for name, pieces, eta in (("digit1_eta2.5", [(one, mp.mpf(2), one)], mp.mpf("2.5")),
                              ("digit1_eta7.3", [(one, mp.mpf(2), one)], mp.mpf("7.3")),
                              ("digit9_eta5", [(mp.mpf(9), mp.mpf(10), one)], mp.mpf(5))):
        t = n2.t_from(n2.mu(pieces, eta, NMAX))
        b = [t[n] * mp.factorial(n) for n in range(NMAX + 1)]
        a = mp.log(eta)
        Lf = sum(v * mp.log(bb / aa) for aa, bb, v in pieces) / n2.L
        tau = Lf - t[0]
        rows = []
        for N in (10, 20, 40, 60, 80):
            beta = mp.fsum(b[n] * mp.binomial(N - 1, n - 1) * (-a) ** (N - n) for n in range(1, N + 1)) / n2.L ** N
            s = n2.L ** N * beta / mp.factorial(N)
            pred = (tau + (a * tau - tau - t[1]) / N) / eta
            rows.append({"N": N, "normalized": mp.nstr(s, 10), "tau_over_eta": mp.nstr(tau / eta, 10),
                         "two_term_prediction": mp.nstr(pred, 10), "N2_residual": mp.nstr(N * N * (s - pred), 6)})
            print(name, N, mp.nstr(s, 8), mp.nstr(tau / eta, 8), mp.nstr(pred, 8), mp.nstr(N * N * (s - pred), 5))
        # Pass: N^2 times (normalized - two-term prediction) settles, |r(80) - r(60)| < 0.05 |r(60)|, as an
        # O(N^-2) remainder requires (threshold: pick).
        r60, r80 = (mp.mpf(x["N2_residual"]) for x in rows if x["N"] in (60, 80))
        rep[name] = {"tau_lambda": mp.nstr(tau, 12), "rows": rows, "pass": bool(abs(r80 - r60) < 0.05 * abs(r60))}
    json.dump(rep, open(sys.argv[1], "w"), indent=1)


if __name__ == "__main__":
    main()
    # RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
