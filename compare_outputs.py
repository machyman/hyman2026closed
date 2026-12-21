#!/usr/bin/env python3
"""compare_outputs.py -- check a regeneration run against the deposited outputs.

Usage: python3 -I compare_outputs.py DATA_DIR OUT_DIR [--mode default|full] [--rtol 1e-9]

Every output the chosen mode of regen_all.sh must produce is listed below. The check fails
(exit 1) if any expected file is missing from OUT_DIR, if a JSON file differs from the deposited one,
or if an expected figure is empty. Integers, and numeric strings without a decimal point or exponent,
must agree exactly; other numbers agree to the relative tolerance. Keys named "seconds" (run times)
are ignored. Files in OUT_DIR that are not expected are listed but do not fail the check.
"""
import json
import math
import os
import sys

EXPECTED_JSON = [
    "tables_v1_1_0.json", "two_scale_check.json", "esm_closed_form_tables.json", "model_endpoints.json",
    "e1_offendpoint.json", "coeff_asymptotics.json", "ex02_general_weight.json", "j2_example.json", "n1_phase.json", "n2_trunc.json", "offphase_1overK.json", "d_constant.json", "next_terms.json", "rinf_check.json", "borel_numerator.json", "borel_quotient.json", "lateral_sums.json", "zero_phases.json", "signed_errors.json", "useful_length.json", "hero_collapse.json", "fig_divergence.json", "berger_g2_check.json",
    "rh_constants.json", "cor32_certificate.json", "cor32_dusart_certificate.json", "models_gap.json",
    "rmodel_shift.json", "ll_moments.json", "ll_constants_s12.json", "ll_fits_s34.json",
    "esm_rratio_tables.json", "rratio_endpoints.json", "rratio_recompute.json", "s14_checks.json",
    "s17_checks.json", "hero_coords.json", "sawtooth_exact.json",
    "band_model_cert.json", "band_arith_cert.json", "band_check.json", "sharp_c2_cert.json"]
EXPECTED_JSON_FULL = ["exact_counts.json", "s13_crosschecks.json"]
EXPECTED_PDF = ["fig_hero_collapse.pdf", "Pd_sawtooth.pdf", "fig_expansion.pdf",
                "fig_rh_gap.pdf", "fig_ll_constants.pdf", "fig_divergence.pdf", "fig_headline.pdf"]
IGNORE = {"seconds"}
# Absolute tolerance for check residuals at the floating-point floor, per (file, key). The script's own
# pass/fail flags are still compared exactly, so a residual that crosses the script's tolerance still fails.
ABS_TOL = {("lateral_sums.json", "abs_err"): 1e-12}
CURRENT = {"file": ""}


def as_int(x):
    if isinstance(x, bool):
        return None
    if isinstance(x, int):
        return x
    if isinstance(x, str) and x.strip().lstrip("+-").isdigit():
        return int(x)
    return None


def as_float(x):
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
            else:
                diff(a[k], b[k], f"{path}/{k}", rtol, out)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append(f"{path}: length {len(a)} vs {len(b)}")
            return
        for i, (x, y) in enumerate(zip(a, b)):
            diff(x, y, f"{path}[{i}]", rtol, out)
    else:
        ia, ib = as_int(a), as_int(b)
        if ia is not None and ib is not None:
            if ia != ib:
                out.append(f"{path}: integer {ia} vs {ib}")
            return
        if ia is not None or ib is not None:
            # an integer on one side must be an integer on the other: no silent float fallback (counts above 2^53)
            out.append(f"{path}: type mismatch, {a!r} vs {b!r}")
            return
        x, y = as_float(a), as_float(b)
        if x is not None and y is not None:
            atol = ABS_TOL.get((CURRENT["file"], path.rsplit("/", 1)[-1]), 1e-300)
            if not (x == y or math.isclose(x, y, rel_tol=rtol, abs_tol=atol) or (math.isnan(x) and math.isnan(y))):
                out.append(f"{path}: {a!r} vs {b!r}")
        elif a != b:
            out.append(f"{path}: {str(a)[:60]!r} vs {str(b)[:60]!r}")


def main():
    data, outd = sys.argv[1], sys.argv[2]
    mode = sys.argv[sys.argv.index("--mode") + 1] if "--mode" in sys.argv else "default"
    rtol = float(sys.argv[sys.argv.index("--rtol") + 1]) if "--rtol" in sys.argv else 1e-9
    want = EXPECTED_JSON + (EXPECTED_JSON_FULL if mode == "full" else [])
    bad = 0
    for name in want:
        p, q = os.path.join(outd, name), os.path.join(data, name)
        if not os.path.exists(p):
            bad += 1
            print(f"MISSING  {name}")
            continue
        problems = []
        CURRENT["file"] = name
        diff(json.load(open(q)), json.load(open(p)), "", rtol, problems)
        if problems:
            bad += 1
            print(f"DIFFERS  {name}: {len(problems)} entries; first: {problems[0]}")
        else:
            print(f"MATCH    {name}")
    for name in EXPECTED_PDF:
        p = os.path.join(outd, name)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            bad += 1
            print(f"MISSING  {name}")
        else:
            print(f"FIGURE   {name} ({os.path.getsize(p)} bytes)")
    extra = sorted(set(os.listdir(outd)) - set(want) - set(EXPECTED_PDF) - set(EXPECTED_JSON_FULL) - {"regen_all.log"})
    for name in extra:
        print(f"EXTRA    {name}")
    print(f"mode {mode}: expected {len(want)} JSON + {len(EXPECTED_PDF)} figures; failures: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
