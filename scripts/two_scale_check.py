#!/usr/bin/env python3
"""Check the two-scale theorem off decade endpoints.

1. Continuity of Phi_d(eta) at integer eta, using the paper's closed form
   (main Eq. (4) [eq:Phi_d]; main_v25.tex in 2026-11): Phi_d = (P_d/L) (E_d/D_d - (1 - ln eta)).
2. Exact pi_d(eta*10^K)/pi(eta*10^K) (primecount) against P_d + Phi_d/K and
   against the li-model rho_d(eta*10^K), for K = 6 and the eta of Table 4 [tab:two_scale_validation],
   plus a wider sweep.

S71 (A10, 2026-12-20): eta = 9.5 added to the Table 4 rows; F_1 and digit-9 errors recorded.

Usage: python3 two_scale_check.py OUT.json
"""
import json
import math
import sys

import mpmath as mp
from primecountpy import primecount

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "scripts"))
from asymptotics import rho  # noqa: E402

L = math.log(10)
C1 = {1: 0.056561, 2: 0.031312, 3: 0.014915, 4: 0.002722, 5: -0.006994,
      6: -0.015074, 7: -0.021991, 8: -0.028039, 9: -0.033412}
A = {d: (d + 1) * math.log(d + 1) - d * math.log(d) for d in range(1, 10)}


def paper_P_Phi(d, eta):
    m = math.floor(eta)
    f = eta - m
    g = (1.0 if d < m else 0.0) + (f if d == m else 0.0)
    B = eta * math.log(eta) - m * math.log(m)
    h = ((1 - A[d]) if d < m else 0.0) + ((f - B) if d == m else 0.0)
    D = 1 / 9 + g
    E = 1 / 9 + C1[d] * L + h
    P = D / eta
    Phi = P / L * (E / D - (1 - math.log(eta)))
    return P, Phi


def exact_props(N):
    """pi_d(N)/pi(N) for d = 1..9, by counting primes below each digit boundary."""
    K = int(math.floor(math.log10(N) + 1e-12))
    piN = int(primecount.prime_pi(N))
    out = {}
    for d in range(1, 10):
        tot = 1 if d in (2, 3, 5, 7) else 0
        for k in range(1, K + 1):
            lo = d * 10 ** k
            hi = min((d + 1) * 10 ** k, N + 1)
            if hi <= lo:
                continue
            tot += int(primecount.prime_pi(hi - 1)) - int(primecount.prime_pi(lo - 1))
        out[d] = tot / piN
    assert abs(sum(out.values()) - 1) < 1e-12
    return out


def main() -> int:
    res = {"continuity": {}, "table4": {}, "sweep": {}}
    # 1. continuity of P_d and Phi_d at each integer eta = m
    worst = 0.0
    for m in range(2, 10):
        for d in range(1, 10):
            Pl, Fl = paper_P_Phi(d, m - 1e-9)
            Pr, Fr = paper_P_Phi(d, m + 1e-9)
            worst = max(worst, abs(Pl - Pr), abs(Fl - Fr))
    res["continuity"]["max_jump_P_or_Phi_at_integers"] = worst
    print(f"max |jump| of P_d or Phi_d across integer eta: {worst:.2e}")
    # 2. Table 4 [tab:two_scale_validation] rows and a sweep, K = 6
    for K, etas, tag in ((6, [1, 1.5, 2, 3, 5, 9, 9.5], "table4"),
                         (6, [1.25, 2.5, 4, 6.5, 8, 9.9], "sweep"),
                         (12, [1.5, 2, 3, 5, 9], "sweep")):
        for eta in etas:
            N = int(round(eta * 10 ** K))
            ex = exact_props(N)
            r = rho(mp.mpf(N))
            two = {d: sum(paper_P_Phi(d, eta)[i] / (K ** i) for i in (0, 1)) for d in range(1, 10)}
            e_two = max(abs(ex[d] - two[d]) for d in ex)
            e_rho = max(abs(ex[d] - float(r[d])) for d in ex)
            # Decade-cutoff formula 1/9 + c_d/log10 N applied off the cutoffs: the "Decade only" column of
            # Table 4 [tab:two_scale_validation] and the "42 percentage points" of §2.1 [sec:two_scale] (v1_39_1; RCS1 W2).
            e_dec = max(abs(ex[d] - (1 / 9 + C1[d] / math.log10(N))) for d in ex)
            res[tag][f"K{K}_eta{eta}"] = {"actual_p1": ex[1], "two_scale_p1": two[1],
                                          "max_err_two_scale": e_two, "max_err_li_model": e_rho,
                                          "max_err_decade_only": e_dec, "F1": paper_P_Phi(1, eta)[0],
                                          "actual_p9": ex[9], "two_scale_p9": two[9],
                                          "err_d9_two_scale": abs(ex[9] - two[9]),
                                          "err_d9_decade_only": abs(ex[9] - (1 / 9 + C1[9] / math.log10(N)))}
            print(f"K={K:2d} eta={eta:<5} actual p1={ex[1]:.4f} two-scale p1={two[1]:.4f} "
                  f"max err two-scale={e_two:.2e} li-model={e_rho:.2e}")
    with open(sys.argv[1], "w") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
