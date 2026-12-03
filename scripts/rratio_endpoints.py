#!/usr/bin/env python3
"""Stability of the R-ratio 'anomalies' across decade-endpoint cutoffs.

For N = 10^4, 10^5, 10^6: phi(n), sigma(n), tau(n) over n <= N; squarefree
integers and semiprimes up to N; perfect squares up to N (by value).
Reports alpha_hat and the mean-ratio excess R - R_GBL(alpha_hat).
Only decade endpoints are used, so the two-scale (significand) effect is absent.

Usage: python3 rratio_endpoints.py OUT.json
"""
import json
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from rratio_recompute import sieve_arith, summarize  # noqa: E402


def main() -> int:
    res = {}
    for K in (4, 5, 6):
        N = 10 ** K
        phi, sigma, tau, sqf, Om = sieve_arith(N)
        n = np.arange(1, N + 1)
        res[f"phi_1e{K}"] = summarize(values=phi[1:].tolist())
        res[f"sigma_1e{K}"] = summarize(values=sigma[1:].tolist())
        res[f"tau_1e{K}"] = summarize(values=tau[1:].tolist())
        res[f"squarefree_1e{K}"] = summarize(values=n[sqf[1:]].tolist())
        res[f"semiprimes_1e{K}"] = summarize(values=n[Om[1:] == 2].tolist())
        res[f"squares_upto_1e{K}"] = summarize(values=[k * k for k in range(1, math.isqrt(N) + 1)])
    with open(sys.argv[1], "w") as fh:
        json.dump(res, fh, indent=1)
    print(f"{'sequence':20s} {'alpha':>6s} {'excess':>8s}")
    for k, v in res.items():
        print(f"{k:20s} {v['alpha_hat']:6.3f} {v['excess_mean']:+8.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
