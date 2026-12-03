#!/usr/bin/env python3
"""Exact prime counts at every leading-digit boundary d*10^k.

Computes pi(d * 10^k) for d = 1..10 and k = 0..KMAX with primecount
(Kim Walisch's implementation, via the primecountpy binding), and writes
the table incrementally to a JSON file so a cut run loses nothing.

Usage:
    python3 exact_counts.py KMAX OUT.json

Output JSON: {"pi": {"<x>": pi(x), ...}, "seconds": {"<x>": t, ...}}.
Values already present in OUT.json are reused, not recomputed.
"""
import json
import os
import sys
import time

from primecountpy import primecount


def main() -> int:
    kmax = int(sys.argv[1])
    out = sys.argv[2]
    data = {"pi": {}, "seconds": {}}
    if os.path.exists(out):
        with open(out) as fh:
            data = json.load(fh)
    for k in range(0, kmax + 1):
        for d in range(1, 11):
            x = d * 10**k
            if x > 2**63 - 1:  # beyond the binding's signed 64-bit range (pi(10^19) at k = 18); not needed
                continue
            key = str(x)
            if key in data["pi"]:
                continue
            t0 = time.time()
            val = int(primecount.prime_pi(x))
            data["pi"][key] = val
            data["seconds"][key] = round(time.time() - t0, 3)
            with open(out + ".tmp", "w") as fh:
                json.dump(data, fh)
            os.replace(out + ".tmp", out)
        top = str(10**(k + 1)) if str(10**(k + 1)) in data["pi"] else str(9 * 10**k)
        print(f"k={k} done; pi({top})={data['pi'][top]}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
