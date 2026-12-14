#!/usr/bin/env python3
"""offgrid_counts.py -- exact pi(N) at off-grid cutoffs N = (m + 1/2) 10^K, m = 1..8, K = 6, 9, 12, 18 (S38).

These cutoffs lie between the digit boundaries of exact_counts.json, so the figure of the two-scale collapse
(main Figure 1 [fig:hero], panel (b)) shows the closed form Phi_d between integer values of eta, not only at them. m = 9 is left out:
9.5 * 10^18 exceeds the 64-bit range of primecountpy.prime_pi.

The output is written after every value, and an existing OUT.json is resumed (values already present are kept),
because the K = 18 counts take about two minutes each.

Usage: python3 -I offgrid_counts.py OUT.json
"""
import json
import os
import sys
import time

import primecountpy

KS = (6, 9, 12, 18)
MS = range(1, 9)


def main():
    path = sys.argv[1]
    out = json.load(open(path)) if os.path.exists(path) else {"source": "primecountpy.prime_pi", "pi": {}}
    for K in KS:
        for m in MS:
            N = (2 * m + 1) * 10 ** K // 2
            if str(N) in out["pi"]:
                continue
            t = time.time()
            out["pi"][str(N)] = int(primecountpy.prime_pi(N))
            print(f"K={K} m={m}.5 N={N} pi={out['pi'][str(N)]} ({time.time() - t:.1f} s)", flush=True)
            json.dump(out, open(path, "w"), indent=1)
    json.dump(out, open(path, "w"), indent=1)
    print("complete:", len(out["pi"]), "values")


if __name__ == "__main__":
    main()
