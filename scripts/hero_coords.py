"""Exact-count coordinates for hero Fig. 1 [fig:hero], panel (a): pi_d(10^K)/pi(10^K), d = 1, 5, 9, K = 3..18, and 1/9 + c_d/K.
Usage: python3 -I hero_coords.py EXACT.json OUT.json"""
import json
import math
import sys

pi = {int(k): int(v) for k, v in json.load(open(sys.argv[1]))["pi"].items()}
L = math.log(10)
A = {d: (d + 1) * math.log(d + 1) - d * math.log(d) for d in range(1, 10)}
c = {d: (10 / 9 - A[d] / L) / 9 for d in range(1, 10)}
out = {}
for d in (1, 5, 9):
    pts = []
    for K in range(3, 19):
        tot = 1 if d in (2, 3, 5, 7) else 0
        for k in range(1, K):
            tot += pi[(d + 1) * 10**k] - pi[d * 10**k]
        pts.append((K, tot / pi[10**K]))
    out[d] = {"exact": pts, "first_order": [(K, 1 / 9 + c[d] / K) for K in range(3, 19)]}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for d in (1, 5, 9):
    print(d, " ".join(f"({K},{v:.5f})" for K, v in out[d]["exact"]))
    print(" ", " ".join(f"({K},{v:.5f})" for K, v in out[d]["first_order"]))
