#!/usr/bin/env python3
"""signed_errors.py -- signed prime and model errors of the truncated series (main §2.3 [sec:divergence]; round-10 check, S51).

For d = 9 at N = 10^16: p = pi_9(N)/pi(N) from the exact counts, rho_9 from the li-model and the partial sums B_m of the
series in 1/lambda (Gamma-moment coefficients). Reports G_9 = p - rho_9, p - B_m and rho_9 - B_m for m = 1..floor(lambda)
terms, the first index whose term is below |G_9|, and the m that minimises |p - B_m|. Checks the identity
p - B_m = G_9 + (rho_9 - B_m) and that the prime error keeps falling after the crossing.
Plant (--plant): drops the term of index 7 from B_m; the identity check must fail.

Usage: python3 -I signed_errors.py OUT.json [--plant]   (reads data/exact_counts.json next to scripts/)
"""
import json
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import n2_optimal_truncation as n2  # noqa: E402

mp.mp.dps = 60


def main():
    out, plant = sys.argv[1], "--plant" in sys.argv
    pi = json.load(open(os.path.join(HERE, "..", "data", "exact_counts.json")))["pi"]
    K = 16
    cnt = sum(pi[str(10 ** k)] - pi[str(9 * 10 ** (k - 1))] for k in range(1, K + 1))
    tot = pi[str(10 ** K)]
    p = mp.mpf(cnt) / tot
    pieces = [(mp.mpf(9), mp.mpf(10), mp.mpf(1))]
    num, den = n2.li_parts(pieces, mp.mpf(1), K)
    rho = num / den
    lam = K * mp.log(10)
    M = int(mp.floor(lam))
    t = n2.t_from(n2.mu(pieces, mp.mpf(1), M + 2))
    G = p - rho
    rows, B, first_below, ident_ok = [], mp.mpf(0), None, True
    for m in range(M):
        term = mp.factorial(m) * t[m] / lam ** m
        if first_below is None and m > 0 and abs(term) < abs(G):
            first_below = m
        B += 0 if (plant and m == 7) else term
        ident_ok &= abs((p - B) - (G + (rho - B))) < mp.mpf(10) ** -40
        rows.append({"m_terms": m + 1, "model_err": mp.nstr(rho - B, 10), "prime_err": mp.nstr(p - B, 10)})
    errs = [abs(mp.mpf(r["prime_err"])) for r in rows]
    falls = all(errs[i + 1] <= errs[i] for i in range(first_below, M - 1)) if first_below else False
    ident_ok &= abs(mp.mpf(rows[-1]["prime_err"]) - G) < mp.mpf(10) ** -15
    best = min(rows, key=lambda r: abs(mp.mpf(r["prime_err"])))
    rep = {"plant": plant, "count_d9": cnt, "pi_N": tot, "p": mp.nstr(p, 20), "rho9": mp.nstr(rho, 20), "G9": mp.nstr(G, 12),
           "first_index_below_G": first_below, "best": best, "identity_pass": bool(ident_ok),
           "prime_error_falls_after_crossing_pass": bool(falls), "rows": rows}
    rep["all_pass"] = bool(ident_ok and falls)
    json.dump(rep, open(out, "w"), indent=1)
    print("G9", rep["G9"], "first index below |G|", first_below, "best", best, "identity", ident_ok, "falls", falls)


if __name__ == "__main__":
    main()
    import check_exit  # noqa: E402
    sys.exit(check_exit.finish(sys.argv))
