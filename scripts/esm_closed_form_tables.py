#!/usr/bin/env python3
"""esm_closed_form_tables.py -- closed-form tables of hyman2026closed, checked against the printed values.

Computes, from their closed forms,
  Cor. 2.2 [cor:constants]:  c_d = (1/9)(10/9 - (d+1) log10(d+1) + d log10 d), d = 1..9  (b = 10 case below);
  SI Table 5 [SI:tab:gbl_probs]:   GBL probabilities p_d(alpha) = ((d+1)^alpha - d^alpha)/(10^alpha - 1), p_d(0) = log10(1+1/d);
  SI Table 6 [SI:tab:base_constants]:   c_{d,b} = (1/(b-1)) (b/(b-1) - (d+1) log_b(d+1) + d log_b d);
  SI Table 7 [SI:tab:base_scaling]:   c_{1,b}, c_{1,b} * b, 1 - 2 ln 2 / ln b and TV(b) = (1/2) sum |log_b(1+1/d) - 1/(b-1)|;
and asserts that each value printed in the paper equals the computed value rounded to the
printed number of decimals. Writes every computed value to OUT.json.

Usage: python3 -I esm_closed_form_tables.py OUT.json
"""
import json
import sys
from decimal import Decimal, ROUND_HALF_EVEN

import mpmath as mp

mp.mp.dps = 40


def c_db(d, b):
    lb = lambda x: mp.log(x) / mp.log(b)
    return (mp.mpf(b) / (b - 1) - (d + 1) * lb(d + 1) + d * lb(d)) / (b - 1)


def p_gbl(d, a):
    if a == 0:
        return mp.log10(1 + mp.mpf(1) / d)
    return ((d + 1) ** mp.mpf(a) - d ** mp.mpf(a)) / (10 ** mp.mpf(a) - 1)


def tv(b):
    return sum(abs(mp.log(1 + mp.mpf(1) / d) / mp.log(b) - mp.mpf(1) / (b - 1)) for d in range(1, b)) / 2


def agrees(value, printed):
    """True if value rounds to the printed decimal string (same number of decimals)."""
    s = printed.replace("+", "")
    places = len(s.split(".")[1]) if "." in s else 0
    q = Decimal(1).scaleb(-places)
    v = Decimal(mp.nstr(value, 30, strip_zeros=False)).quantize(q, rounding=ROUND_HALF_EVEN)
    return v == Decimal(s).quantize(q) or abs(v - Decimal(s)) <= q / 2 + Decimal("1e-30")


PRINTED_MAIN_T5 = ["+0.056561", "+0.031312", "+0.014915", "+0.002722", "-0.006994",
                   "-0.015074", "-0.021991", "-0.028039", "-0.033412"]
PRINTED_T4 = {  # d -> values at alpha = 0, 0.25, 0.5, 0.75, 1
    1: ["0.301", "0.243", "0.192", "0.147", "0.111"], 2: ["0.176", "0.163", "0.147", "0.129", "0.111"],
    3: ["0.125", "0.126", "0.124", "0.119", "0.111"], 4: ["0.097", "0.104", "0.109", "0.111", "0.111"],
    5: ["0.079", "0.090", "0.099", "0.106", "0.111"], 6: ["0.067", "0.079", "0.091", "0.102", "0.111"],
    7: ["0.058", "0.071", "0.084", "0.098", "0.111"], 8: ["0.051", "0.065", "0.079", "0.095", "0.111"],
    9: ["0.046", "0.059", "0.075", "0.092", "0.111"]}
ALPHAS = [0, 0.25, 0.5, 0.75, 1]
BASES_T5 = [2, 3, 4, 8, 10, 12, 16]
PRINTED_T5 = {  # d -> value per base, None where the table prints '---' or '~0'
    1: ["0.000", "+0.119", "+0.111", "+0.068", "+0.057", "+0.048", "+0.038"],
    2: [None, "-0.119", "-0.015", "+0.032", "+0.031", "+0.029", "+0.025"],
    3: [None, None, "-0.096", "+0.009", "+0.015", "+0.017", "+0.017"],
    4: [None, None, None, "-0.009", "+0.003", "+0.008", "+0.011"],
    5: [None, None, None, "-0.022", "-0.007", "0.000", "+0.006"],
    6: [None, None, None, "-0.034", "-0.015", "-0.006", "+0.002"],
    7: [None, None, None, "-0.044", "-0.022", "-0.011", "-0.001"]}
PRINTED_T6 = {  # b -> c_{1,b}, c_{1,b} b, 1 - 2 ln2/ln b, TV(b)
    3: ["0.1191", "0.357", "-0.262", "0.131"], 5: ["0.0972", "0.486", "0.139", "0.183"],
    8: ["0.0680", "0.544", "0.333", "0.243"], 10: ["0.0566", "0.566", "0.398", "0.269"],
    16: ["0.0378", "0.604", "0.500", "0.314"], 36: ["0.0183", "0.660", "0.613", "0.385"],
    100: ["0.0072", "0.716", "0.699", "0.459"]}


def main():
    out, fails = {}, []
    t5m = {d: c_db(d, 10) for d in range(1, 10)}
    out["main_table5_c_d"] = {d: mp.nstr(v, 15) for d, v in t5m.items()}
    out["main_table5_sum"] = mp.nstr(sum(t5m.values()), 5)
    for d in range(1, 10):
        if not agrees(t5m[d], PRINTED_MAIN_T5[d - 1]):
            fails.append(f"main T5 d={d}")
    out["esm_table4_gbl"] = {}
    for d in range(1, 10):
        row = [p_gbl(d, a) for a in ALPHAS]
        out["esm_table4_gbl"][d] = [mp.nstr(v, 12) for v in row]
        for v, s in zip(row, PRINTED_T4[d]):
            if not agrees(v, s):
                fails.append(f"ESM T4 d={d} printed {s}")
    out["esm_table5_c_db"] = {}
    for d in range(1, 8):
        row = [c_db(d, b) if d <= b - 1 else None for b in BASES_T5]
        out["esm_table5_c_db"][d] = [None if v is None else mp.nstr(v, 12) for v in row]
        for v, s, b in zip(row, PRINTED_T5[d], BASES_T5):
            if s is not None and not agrees(v, s):
                fails.append(f"ESM T5 d={d} b={b} printed {s} computed {mp.nstr(v, 6)}")
    out["esm_table6_base_scaling"] = {}
    for b, printed in PRINTED_T6.items():
        c1 = c_db(1, b)
        row = [c1, c1 * b, 1 - 2 * mp.log(2) / mp.log(b), tv(b)]
        out["esm_table6_base_scaling"][b] = [mp.nstr(v, 12) for v in row]
        for v, s, name in zip(row, printed, ["c1b", "c1b*b", "1-2ln2/lnb", "TV"]):
            if not agrees(v, s):
                fails.append(f"ESM T6 b={b} {name} printed {s} computed {mp.nstr(v, 6)}")
    out["checks_failed"] = fails
    out["overall"] = "PASS" if not fails else "FAIL"
    with open(sys.argv[1], "w") as fh:
        json.dump(out, fh, indent=1)
    print(out["overall"], "failures:", len(fails))
    for f in fails:
        print("  ", f)


if __name__ == "__main__":
    main()
