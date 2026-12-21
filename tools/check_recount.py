"""HR-R6-01: compare the Lucy-Hedgehog recount in the N1 evidence (full-recount.txt) with the paper's deposited
exact counts, and report which deposited arguments <= 10^14 it covers.
Usage: python3 -I check_recount.py RECOUNT.txt EXACT_COUNTS.json"""
import json
import re
import sys

rec = {}
for line in open(sys.argv[1]):
    nums = re.findall(r"\d+", line)
    if len(nums) >= 2:
        rec[int(nums[0])] = int(nums[1])
ex = {int(k): int(v) for k, v in json.load(open(sys.argv[2]))["pi"].items()}
common = sorted(set(rec) & set(ex))
bad = [x for x in common if rec[x] != ex[x]]
dep_14 = sorted(x for x in ex if x <= 10 ** 14)
missing = [x for x in dep_14 if x not in rec]
print(f"recount values {len(rec)}, max argument {max(rec):.3e}; common with deposit {len(common)}; mismatches {len(bad)}")
print(f"deposited arguments <= 1e14: {len(dep_14)}; not in the recount: {len(missing)} {missing[:5]}")
print(f"deposited arguments > 1e12: {sum(1 for x in ex if x > 10 ** 12)}; of those <= 1e14 recounted: "
      f"{sum(1 for x in common if x > 10 ** 12)}")
