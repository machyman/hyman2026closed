#!/usr/bin/env python3
"""compare_outputs.py -- compare regenerated JSON outputs with the deposited ones.

Usage: python3 -I compare_outputs.py DATA_DIR OUT_DIR [--rtol 1e-9]

For every *.json in OUT_DIR that also exists in DATA_DIR, the two are compared
recursively. Numbers (and strings that parse as numbers) agree if they are equal
within the relative tolerance; keys that record run time ("seconds") are ignored.
PDFs in OUT_DIR are listed with their size. Exit status 1 if any JSON differs.
"""
import json
import math
import os
import sys

IGNORE = {"seconds"}


def num(x):
    if isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        try:
            return float(x)
        except ValueError:
            return None
    return None


def diff(a, b, path, rtol, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k in IGNORE:
                continue
            if k not in a or k not in b:
                out.append(f"{path}/{k}: key only in {'deposited' if k in a else 'regenerated'}")
                continue
            diff(a[k], b[k], f"{path}/{k}", rtol, out)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append(f"{path}: length {len(a)} vs {len(b)}")
            return
        for i, (x, y) in enumerate(zip(a, b)):
            diff(x, y, f"{path}[{i}]", rtol, out)
    else:
        x, y = num(a), num(b)
        if x is not None and y is not None:
            if not (x == y or math.isclose(x, y, rel_tol=rtol, abs_tol=1e-300)
                    or (math.isnan(x) and math.isnan(y))):
                out.append(f"{path}: {a!r} vs {b!r}")
        elif a != b:
            out.append(f"{path}: {str(a)[:60]!r} vs {str(b)[:60]!r}")


def main():
    data, outd = sys.argv[1], sys.argv[2]
    rtol = float(sys.argv[sys.argv.index("--rtol") + 1]) if "--rtol" in sys.argv else 1e-9
    bad = 0
    for name in sorted(os.listdir(outd)):
        p = os.path.join(outd, name)
        if name.endswith(".json"):
            q = os.path.join(data, name)
            if not os.path.exists(q):
                print(f"NEW      {name}")
                continue
            problems = []
            diff(json.load(open(q)), json.load(open(p)), "", rtol, problems)
            if problems:
                bad += 1
                print(f"DIFFERS  {name}: {len(problems)} entries; first: {problems[0]}")
            else:
                print(f"MATCH    {name}")
        elif name.endswith(".pdf"):
            print(f"FIGURE   {name} ({os.path.getsize(p)} bytes)")
    print(f"json files differing: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
