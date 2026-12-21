"""summarize_external.py -- turn the text outputs behind v1_44_x into JSON for check_ledger.py.

  n1   the N1 certificate log (band onsets; mainlog of the interval programs)  -> n1_band_onset.json
  scan the exact scan of sqrt(N) max_d |G_d| to 1e10 (scan_G.c output)         -> scanG_1e10.json
  rec  the Lucy-Hedgehog recount to 1e14 against data/exact_counts.json       -> recount_1e14.json
Values are copied as printed by those programs (interval endpoints as decimal strings); nothing is recomputed.

Usage: python3 -I summarize_external.py n1 MAINLOG [GRIDLOG ...] OUT.json   (main log first; the grid
       lines with the half-integer maxima are in the other logs)
       python3 -I summarize_external.py scan SCAN.txt OUT.json
       python3 -I summarize_external.py rec RECOUNT.txt EXACT_COUNTS.json OUT.json
Author:  James M. Hyman, Department of Mathematics, Tulane University, mhyman@tulane.edu
Date:    2026-12-20   Version v1_0_0 (S71, A16)
"""
import json
import re
import sys


def lines_of(paths):
    for p in paths:
        yield from open(p, encoding="utf-8")


def n1(paths):
    out = {"integer_max": {}, "half_max": {}, "direct_B": {}}
    roots = []
    for line in lines_of(paths):
        if line.startswith("root "):
            lo, hi = line.split()[1:3]
            roots.append([lo, hi])
        elif line.startswith("winner "):
            p = line.split()
            out["winner"] = {"N": int(p[1]), "pi_1": int(p[2]), "pi": int(p[3]), "lower": p[4], "upper": p[5]}
        elif line.startswith("integer maximum"):
            m = re.match(r"integer maximum \(digits 1,9\) (\d+) digit (\d) phase (\d) signed \[([^,]+),([^\]]+)\]", line)
            out["integer_max"][m.group(1)] = {"digit": int(m.group(2)), "lower": m.group(4), "upper": m.group(5)}
        elif line.startswith("direct ") and " B " in line:
            p = line.split()
            out["direct_B"][p[1]] = float(p[4])            # the last (most refined) run for each K is kept
        elif line.startswith("grid ") and " half " in line:
            p = line.split()
            out["half_max"][p[1]] = float(p[5])
        elif line.startswith("first integer"):
            out.setdefault("first_integer", []).append(int(line.split()[2]))
        elif line.startswith("independently recounted"):
            out["recounted"] = int(line.split()[2])
    out["onset_0.060"], out["onset_0.058"] = roots[0], roots[1]       # first log given must be the main log
    return out


def scan(path):
    out = {"decades": {}}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"K=(\d+) max sqrt\(N\)\|G_d\| ([0-9.]+) at N=(\d+) d=(\d) sign ([+-]1)", line)
        if m:
            out["decades"][m.group(1)] = {"value": float(m.group(2)), "N": int(m.group(3)), "d": int(m.group(4)),
                                          "sign": int(m.group(5))}
        m = re.match(r"overall max ([0-9.]+) at N=(\d+) d=(\d)", line)
        if m:
            out["overall"] = {"value": float(m.group(1)), "N": int(m.group(2)), "d": int(m.group(3))}
        m = re.match(r"NMAX (\d+)", line)
        if m:
            out["NMAX"] = int(m.group(1))
    return out


def rec(path, exact):
    r = {}
    for line in open(path, encoding="utf-8"):
        nums = re.findall(r"\d+", line)
        if len(nums) >= 2:
            r[int(nums[0])] = int(nums[1])
    ex = {int(k): int(v) for k, v in json.load(open(exact))["pi"].items()}
    dep = [x for x in ex if x <= 10 ** 14]
    return {"deposited_le_1e14": len(dep), "recounted": sum(1 for x in dep if x in r),
            "mismatches": sum(1 for x in dep if x in r and r[x] != ex[x]), "max_argument": max(r)}


mode = sys.argv[1]
res = n1(sys.argv[2:-1]) if mode == "n1" else scan(sys.argv[2]) if mode == "scan" else rec(sys.argv[2], sys.argv[3])
json.dump(res, open(sys.argv[-1], "w"), indent=1)
print(mode, "->", sys.argv[-1])
