#!/usr/bin/env python3
"""Regression tests for compare_outputs.diff (S40, RAAR-14-01). Run from code/: python3 test_compare_outputs.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare_outputs as c  # noqa: E402

BIG = 2 ** 53
CASES = [
    ("identical integers", BIG + 1, BIG + 1, False),
    ("neighbouring integers above 2^53", BIG + 1, BIG, True),
    ("integer vs float of a neighbour", BIG + 1, float(BIG), True),
    ("integer vs decimal string", BIG + 1, "9007199254740992.0", True),
    ("integer vs equal float", 5, 5.0, True),
    ("integer strings, equal", "123456789012345678901", "123456789012345678901", False),
    ("integer strings, off by one", "123456789012345678901", "123456789012345678900", True),
    ("floats within tolerance", 0.1, 0.1 + 1e-12, False),
    ("floats outside tolerance", 0.1, 0.1001, True),
    ("nested list, one count off", {"pi": [1, 2, BIG + 3]}, {"pi": [1, 2, BIG + 2]}, True),
]


def main():
    bad = 0
    for name, a, b, should_fail in CASES:
        out = []
        c.diff(a, b, "", 1e-9, out)
        ok = bool(out) == should_fail
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {'difference reported' if out else 'no difference'}")
    print(f"{len(CASES) - bad}/{len(CASES)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
