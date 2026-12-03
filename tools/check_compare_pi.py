"""Check that the prime counts stored in compare_endpoints.json agree with exact_counts.json.

Usage: python3 -I check_compare_pi.py COMPARE.json EXACT.json
"""
import json, sys

cmp_ = json.load(open(sys.argv[1]))
ex = {int(k): int(v) for k, v in json.load(open(sys.argv[2]))["pi"].items()}
n = bad = 0
for K, row in cmp_.items():
    K = int(K)
    pi = row.get("pi")
    if pi is not None:
        n += 1
        if ex.get(10 ** K) != int(pi):
            bad += 1
            print("pi mismatch K", K, pi, ex.get(10 ** K))
    pid = row.get("pid")
    if isinstance(pid, dict):
        for d, v in pid.items():
            n += 1
            lo, hi = int(d) * 10 ** (K - 1), (int(d) + 1) * 10 ** (K - 1)
            if lo in ex and hi in ex:
                want = ex[hi] - ex[lo]
                # some K store cumulative counts over all decades
                if int(v) != want:
                    dd = int(d)
                    # k = 0: the single integer d (boundaries d*10^k, k >= 1, are not prime)
                    tot = (1 if dd in (2, 3, 5, 7) else 0) + sum(
                        ex[(dd + 1) * 10 ** k] - ex[dd * 10 ** k] for k in range(1, K))
                    if int(v) != tot:
                        bad += 1
                        print("pid mismatch K", K, d, v, want, tot)
print("checked", n, "mismatches", bad)
