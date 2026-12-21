"""check_ledger.py -- assert every printed computed number of the main paper against the outputs that produce it.

Source:         James M. Hyman, Leading Digits of Primes: Closed Forms to All Orders, Divergence and the Riemann
                Hypothesis (Proc. R. Soc. A, submitted version pending); arXiv:2612.00674
BibTeX key:     hyman2026closed
Source version: v1_44_2, build 2026-12-20 (numbers and labels read from main.aux and esm.aux of that build)

Each row of the ledger is a printed value (or a short list printed together), where it is printed, its label, the
script and output key that produce it, and the tolerance:
  printed digits   the output rounded to the printed decimals equals the printed value
  sig2             two significant figures (a x 10^e)
  bound<= / bound>= the printed value is an upper / lower bound for the output
  rule             a stated rule holds on the computed range
  visual           a figure; checked only through compare_outputs.py
The script reads the JSON files in OUTDIR (data/ for the deposited outputs, or the folder regen_all.sh wrote) and,
for main Figure 1(a), the coordinates printed in the LaTeX source (on arXiv), copied below as FIG1A. It prints one line per row and
exits 1 if any row disagrees, except the rows in KNOWN, which wait for the author's ruling and are reported loudly.
With --write it also writes NUMBER_LEDGER.csv (RCS ledger format plus an output_key column).
The SI is covered for its band section (sec:esm_rh, Steps 3-5; rows L56-L60) only.

Usage: python3 -I tools/check_ledger.py OUTDIR [--write NUMBER_LEDGER.csv]

Author:  James M. Hyman
         Department of Mathematics, Tulane University
         mhyman@tulane.edu
Date:    2026-12-20   Version v1_3_1 (S72: paper v1_44_2, lines as in v1_44_1; v1_3_0: S71, rows L49-L60)
"""
import csv
import json
import math
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = sys.argv[1]
OUT = sys.argv[sys.argv.index("--write") + 1] if "--write" in sys.argv else None
# Rows that disagree and wait for the author's ruling (RCS1 W1): reported, not failing.
KNOWN = {}  # W1 (L18, 6.0e-3 -> 5.9e-3) applied in paper v1_40_0
LOG10 = math.log(10)


# outputs made outside regen_all.sh (records/n1_band_onset, scripts/n3_buthe_certificate.py, scripts/scan_G.c):
# when the folder checked is a regen_all.sh output folder, they are read from the deposited data/
EXTERNAL = ("n1_band_onset", "n3_buthe_cert", "n3_checks", "recount_1e14", "scanG_1e10")


def J(base, name):
    p = os.path.join(base, name + ".json")
    if not os.path.exists(p) and name in EXTERNAL:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "data", name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def dec(s):
    """Number of decimals printed in s (for rounding comparison)."""
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def agree(printed, value, mode="round"):
    """round: value rounded to the printed decimals equals printed. sig2: 2 significant digits (a x 10^e).
    le: value <= printed (printed is an upper bound). ge: value >= printed."""
    p = float(printed)
    if mode == "round":
        return round(value, dec(printed)) == round(p, dec(printed)) or abs(value - p) <= 0.5 * 10 ** -dec(printed) + 1e-15
    if mode == "le":
        return value <= p
    if mode == "ge":
        return value >= p
    if mode.startswith("sig"):
        n = int(mode[3:])
        return float(f"{value:.{n - 1}e}") == float(f"{p:.{n - 1}e}")
    raise ValueError(mode)


def benford(d):
    return math.log10(1 + 1 / d)


def F1(eta, d=1):
    m, f = math.floor(eta), eta - math.floor(eta)
    return (1 + 9 * (d < m) + 9 * f * (d == m)) / (9 * eta)



def ARITH14(n):
    """1.84 K^2 / 10^(K/2) at K = 14, after checking the certified C_upper of the N3 certificate is <= 1.84."""
    assert n["cert_B"]["C_upper"] <= 1.84
    return 1.84 * 14 ** 2 / math.isqrt(10 ** 14)


def BAND14(m, n):
    """Model target at K = 14 plus the arithmetic part (SI Step 5, v1_44_1)."""
    return next(r["target"] for r in m["rows"] if r["K"] == 14) + ARITH14(n)


def MIN_SLACK(m):
    return min(r["target"] - r["certified_upper"] for r in m["rows"])


ROWS = []


def row(id_, printed, where, label, producer, tol, look, note=""):
    ROWS.append(dict(id=id_, printed=printed, where=where, label=label, producer=producer, tol=tol, look=look, note=note))


# ---- Section 1 and Table 1 -------------------------------------------------------------------------------------------
row("L01", "12%; 10.5%", "§1.1 l.182", "sec:intro", "scripts/tables_v1_1_0.py (data/tables_v1_1_0.json, K=6 p)", "round",
    lambda b: [("0.12", J(b, "tables_v1_1_0")["K"]["6"]["p"]["1"]), ("0.105", J(b, "tables_v1_1_0")["K"]["6"]["p"]["9"])],
    "percent written as a fraction; 12% read at 2 decimals")
row("L02", "30.1%; 4.6%", "§1.1 l.182", "sec:intro", "closed form log10(1+1/d)", "round",
    lambda b: [("0.301", benford(1)), ("0.046", benford(9))], "Benford probabilities; no script needed")
row("L03", "0.064 (N=1e8); 0.059 (N=1e18); c_1 = 0.057", "§1.1 l.184", "tab:discovery", "scripts/tables_v1_1_0.py", "round",
    lambda b: [("0.064", J(b, "tables_v1_1_0")["K"]["8"]["Kdelta1"]), ("0.059", J(b, "tables_v1_1_0")["K"]["18"]["Kdelta1"]),
               ("0.057", J(b, "tables_v1_1_0")["c1"]["1"])])
for i, K in enumerate((3, 4, 6, 8, 10, 12, 15, 18)):
    vals = {3: ("0.0377", "0.113", "-0.0218", "-0.065"), 4: ("0.0191", "0.076", "-0.0078", "-0.031"),
            6: ("0.0110", "0.066", "-0.0063", "-0.038"), 8: ("0.0080", "0.064", "-0.0044", "-0.035"),
            10: ("0.0062", "0.062", "-0.0035", "-0.035"), 12: ("0.0051", "0.061", "-0.0029", "-0.035"),
            15: ("0.0040", "0.060", "-0.0023", "-0.034"), 18: ("0.0033", "0.059", "-0.0019", "-0.034")}[K]
    row(f"L04{chr(97 + i)}", " ".join(vals), f"Table 1, row N=10^{K}", "tab:discovery", "scripts/tables_v1_1_0.py", "round",
        (lambda K, vals: lambda b: list(zip(vals, [J(b, "tables_v1_1_0")["K"][str(K)][k] for k in ("delta1", "Kdelta1", "delta9", "Kdelta9")])))(K, vals))
row("L05", "c_1 = 0.057; c_9 = -0.033", "Table 1 last row; §2.1 l.400", "tab:discovery; cor:constants", "scripts/tables_v1_1_0.py", "round",
    lambda b: [("0.057", J(b, "tables_v1_1_0")["c1"]["1"]), ("-0.033", J(b, "tables_v1_1_0")["c1"]["9"])])
row("L06", "0.54; 0.538", "§1.2 l.217", "tab:two_scale_validation", "scripts/two_scale_check.py", "round",
    lambda b: [("0.54", J(b, "two_scale_check")["table4"]["K6_eta2"]["actual_p1"]), ("0.538", J(b, "two_scale_check")["table4"]["K6_eta2"]["two_scale_p1"])])
row("L07", "Xi = -0.1423", "Table 2; §4 eq. Xi (-0.142274798786)", "tab:glance; thm:ll_constants", "scripts/ll_constants_s12.py", "round",
    lambda b: [("-0.1423", float(J(b, "ll_constants_s12")["kappa"])), ("-0.142274798786", float(J(b, "ll_constants_s12")["kappa"]))])
row("L08", "0.27 (RH constant)", "abstract l.122; Table 2; eq. (8); §3 l.598; §5 l.751", "eq:rh_bound", "scripts/rh_constants.py", "le",
    lambda b: [("0.27", J(b, "rh_constants")["C"])], "printed constant is an upper bound for the computed C")
row("L09", "S_d <= 4.85", "§3 l.601", "thm:rh", "scripts/rh_constants.py", "le",
    lambda b: [("4.85", max(float(v["S"]) for v in J(b, "rh_constants")["per_digit"].values()))])
row("L10", "max_d|Delta_d(10^K)| < 0.06/K exactly for K >= 15 (K <= 18 part)", "Table 2; Cor. 3.2; §5", "cor:effective",
    "scripts/tables_v1_1_0.py (kmax)", "rule",
    lambda b: [("K>=15 below, K<=14 above", float(all((J(b, "tables_v1_1_0")["K"][str(K)]["kmax"] < 0.06) == (K >= 15)
                                                       for K in range(3, 19)) or 0) if False else
               ("1" if all((J(b, "tables_v1_1_0")["K"][str(K)]["kmax"] < 0.06) == (K >= 15) for K in range(3, 19)) else "0"))],
    "rule checked on the exact-count range 3 <= K <= 18 only; K = 1, 2 and K > 18 come from other producers")
row("L11", "0.0660 (K=6); 0.0602 (K=14); 0.05997 (K=15); 0.0594 (K=18)", "§3 l.629", "cor:effective", "scripts/tables_v1_1_0.py (kmax)", "round",
    lambda b: [(p, J(b, "tables_v1_1_0")["K"][str(K)]["kmax"]) for p, K in (("0.0660", 6), ("0.0602", 14), ("0.05997", 15), ("0.0594", 18))])
row("L12", "certified 0.0602 (K=20), 0.0601 (K=21); largest 0.05928 at K=27; passes from K=22", "§3 l.629", "cor:effective",
    "scripts/cor32_dusart_certificate.py", "round",
    lambda b: [("0.0602", J(b, "cor32_dusart_certificate")["rows"]["20"]["upper"]), ("0.0601", J(b, "cor32_dusart_certificate")["rows"]["21"]["upper"]),
               ("0.05928", max((v["upper"], int(k)) for k, v in J(b, "cor32_dusart_certificate")["rows"].items() if int(k) >= 27)[0]),
               ("27", float(max((v["upper"], int(k)) for k, v in J(b, "cor32_dusart_certificate")["rows"].items() if int(k) >= 27)[1])),
               ("22", float(J(b, "cor32_dusart_certificate")["passes_for_all_K_from"]))])
row("L13", "margin >= 7.9e-4 for 19 <= K <= 26", "§3 l.626", "cor:effective", "scripts/cor32_certificate.py", "ge",
    lambda b: [("0.00079", min(v["margin_lower"] for k, v in J(b, "cor32_certificate")["rows"].items() if 19 <= int(k) <= 26))])
row("L14", "c_1 = 0.0566 (max_d |c_d|)", "§3 l.619", "cor:effective", "scripts/tables_v1_1_0.py", "round",
    lambda b: [("0.0566", max(abs(v) for v in J(b, "tables_v1_1_0")["c1"].values()))])
# ---- Section 2 -------------------------------------------------------------------------------------------------------
row("L15", "0.121 (predicted), 0.122 (observed) at N=1e6", "§2.1 l.405", "cor:constants", "scripts/tables_v1_1_0.py (K=6 p; 0.121 is inline arithmetic from c_1)", "round",
    lambda b: [("0.121", 1 / 9 + 0.057 / 6), ("0.122", J(b, "tables_v1_1_0")["K"]["6"]["p"]["1"])],
    "the paper rounds c_1 to 0.057 before the arithmetic, as printed")
for eta, vals in ((1, ("0.1221", "0.1111", "0.1205", "0.0016")), (1.5, ("0.3963", "0.4074", "0.3963", "0.0006")),
                  (2, ("0.5373", "0.5556", "0.5380", "0.0007")), (3, ("0.3691", "0.3704", "0.3695", "0.0005")),
                  (5, ("0.2296", "0.2222", "0.2299", "0.0007")), (9, ("0.1328", "0.1235", "0.1330", "0.0006"))):
    key = f"K6_eta{eta}"
    row(f"L16_{eta}", " ".join(vals), f"Table 4, eta={eta}", "tab:two_scale_validation", "scripts/two_scale_check.py; F_1 closed form", "round",
        (lambda key, eta, vals: lambda b: [(vals[0], J(b, "two_scale_check")["table4"][key]["actual_p1"]), (vals[1], F1(eta)),
                                           (vals[2], J(b, "two_scale_check")["table4"][key]["two_scale_p1"]),
                                           (vals[3], J(b, "two_scale_check")["table4"][key]["max_err_two_scale"])])(key, eta, vals))
row("L17", "Decade-only column 0.0016 0.276 0.417 0.249 0.110 0.093; caption 'up to 0.42 at eta = 2'", "Table 4 l.417-l.422; caption l.409; §2.1 l.372",
    "tab:two_scale_validation", "scripts/two_scale_check.py (table4.max_err_decade_only)", "round",
    lambda b: [(p, J(b, "two_scale_check")["table4"][k]["max_err_decade_only"]) for p, k in
               (("0.0016", "K6_eta1"), ("0.276", "K6_eta1.5"), ("0.417", "K6_eta2"), ("0.249", "K6_eta3"), ("0.110", "K6_eta5"),
                ("0.093", "K6_eta9"), ("0.42", "K6_eta2"))],
    "producer added in RCS1 W2 (2026-12-14)")
row("L18", "1.6e-3 -> 1.6e-4 (integer); 4.6e-4 -> 7.5e-5 (half); K^2 gap 0.050-0.057 and 0.016-0.026; limit gap 1.8e-2 -> 5.9e-3; K x gap ~0.11",
    "§2.1 l.430", "fig:hero", "scripts/fig_hero_collapse.py (hero_collapse.json stats)", "sig2 / bounds",
    lambda b: (lambda s: [("1.6e-3", s["6,integer"]["max_gap_two_scale"], "sig2"), ("1.6e-4", s["18,integer"]["max_gap_two_scale"], "sig2"),
                          ("4.6e-4", s["6,half"]["max_gap_two_scale"], "sig2"), ("7.5e-5", s["18,half"]["max_gap_two_scale"], "sig2"),
                          ("0.050", min(s[f"{K},integer"]["K2_gap"] for K in (6, 9, 12, 18)), "ge"),
                          ("0.057", max(s[f"{K},integer"]["K2_gap"] for K in (6, 9, 12, 18)), "le"),
                          ("0.016", min(s[f"{K},half"]["K2_gap"] for K in (6, 9, 12, 18)), "ge"),
                          ("0.026", max(s[f"{K},half"]["K2_gap"] for K in (6, 9, 12, 18)), "le"),
                          ("1.8e-2", s["6,integer"]["max_gap_limit"], "sig2"), ("5.9e-3", s["18,integer"]["max_gap_limit"], "sig2"),
                          ("0.11", s["6,integer"]["K_gap_limit"], "round"), ("0.11", s["18,integer"]["K_gap_limit"], "round")])(J(b, "hero_collapse")["stats"]))
row("L19", "14% (d=1), 6% (d=9); 2.6e-4 (K=7) and 1.0e-5 (K=18) with the second term", "§2.2 l.456", "prop:second_order",
    "scripts/tables_v1_1_0.py (c1, c2, second)", "round / sig2",
    lambda b: (lambda t: [("0.14", t["c2"]["1"] / 6 / t["c1"]["1"]), ("0.06", t["c2"]["9"] / 6 / t["c1"]["9"]),
                          ("2.6e-4", abs(t["K"]["7"]["p"]["1"] - t["K"]["7"]["second"]["1"]), "sig2"),
                          ("1.0e-5", abs(t["K"]["18"]["p"]["1"] - t["K"]["18"]["second"]["1"]), "sig2")])(J(b, "tables_v1_1_0")))
row("L20", "c_d^(3): +0.0549 +0.0145 -0.00001 -0.0066 -0.0099 -0.0118 -0.0129 -0.0137 -0.0144", "§2.2 l.478", "thm:all_orders",
    "scripts/coeff_asymptotics.py", "round",
    lambda b: [(p, J(b, "coeff_asymptotics")[str(d)]["c3"]) for d, p in zip(range(1, 10), ("0.0549", "0.0145", "-0.00001", "-0.0066", "-0.0099",
                                                                                          "-0.0118", "-0.0129", "-0.0137", "-0.0144"))])
row("L21", "Fourier bound O(0.35^n)", "§2.3 l.515", "thm:divergence", "scripts/ex02_general_weight.py (cases.*.eps_bound_*_holds)", "le",
    lambda b: (lambda c: [("0.35", max(float(re.search(r"_([\d.]+)\^", k).group(1)) for v in c.values() for k in v
                                       if k.startswith("eps_bound") and str(v[k]) == "True"))])(J(b, "ex02_general_weight")["cases"]),
    "the script checks the bound with base 0.3442 (held for every case); the paper rounds up to 0.35")
row("L22", "root d = 3.43", "§2.3 l.528, l.554", "cor:divergence", "closed form", "round",
    lambda b: [("3.43", 1 / (10 ** (1 / 9) - 1))])
row("L23", "c_1^(8) = 7.25; t_n = 0.130, 0.142, 0.165, 0.179 at n = 1, 8, 14, 30; Delta_1^B = 0.190", "§2.3 l.531", "cor:divergence; fig:divergence",
    "scripts/coeff_asymptotics.py", "round",
    lambda b: (lambda c: [("7.25", c["c8"]), ("0.130", c["t"]["1"]), ("0.142", c["t"]["8"]), ("0.165", c["t"]["14"]), ("0.179", c["t"]["30"]),
                          ("0.190", c["sigma"])])(J(b, "coeff_asymptotics")["1"]))
row("L24", "w_1 = 0.23607, w_2 = -0.90277", "§2.3 l.531", "cor:divergence", "scripts/j2_example.py", "round",
    lambda b: (lambda w: [("0.23607", float(w[0])), ("-0.90277", float(w[1]))])(J(b, "j2_example")["weights"]),
    "first lookup tried ex02_general_weight.json and found no weights; the README names j2_example.py")
row("L25", "n = 9 against 13 at K = 6; error 1.6K-1.9K x 10^-K for 4 <= K <= 30", "§2.3 l.551", "thm:divergence; fig:divergence",
    "scripts/fig_divergence.py (trunc); scripts/n2_optimal_truncation.py", "exact / bounds",
    lambda b: [("9", float(J(b, "fig_divergence")["trunc"]["6"]["n_best"])), ("13", float(J(b, "fig_divergence")["trunc"]["6"]["n_trunc"]))],
    "the 1.6K-1.9K range (4 <= K <= 30) is not in a deposited JSON key found here")
row("L26", "useful length 0.50K-0.62K (d=1), 0.40K-0.53K (d=9), 10 <= K <= 18; Stirling 0.43K", "§2.3 l.553", "sec:divergence",
    "scripts/useful_length.py", "round",
    lambda b: (lambda u: [("0.50", min(r["first_over_K"] for r in u["rows"]["1"] if r["K"] >= 10)), ("0.62", max(r["first_over_K"] for r in u["rows"]["1"] if r["K"] >= 10)),
                          ("0.40", min(r["first_over_K"] for r in u["rows"]["9"] if r["K"] >= 10)), ("0.53", max(r["first_over_K"] for r in u["rows"]["9"] if r["K"] >= 10)),
                          ("0.43", u["x_star_l"])])(J(b, "useful_length")))
row("L27", "|Delta^B| 0.190 (d=1), 0.0138 (d=3), 0.0142 (d=4); min |t_1| 0.0089123 at eta = 2.428 (d=9)", "§2.3 l.557", "fig:divergence",
    "scripts/coeff_asymptotics.py (sigma); scripts/zero_phases.py", "round",
    lambda b: [("0.190", abs(J(b, "coeff_asymptotics")["1"]["sigma"])), ("0.0138", abs(J(b, "coeff_asymptotics")["3"]["sigma"])),
               ("0.0142", abs(J(b, "coeff_asymptotics")["4"]["sigma"])), ("0.0089123", float(J(b, "zero_phases")["min_abs_t1"])),
               ("2.428", float(J(b, "zero_phases")["digits"]["9"]["tau_zeros_closed"][0]) if isinstance(J(b, "zero_phases")["digits"]["9"]["tau_zeros_closed"], list)
                else float(re.findall(r"[\d.]+", str(J(b, "zero_phases")["digits"]["9"]["tau_zeros_closed"]))[0]))])
row("L28", "singularities at modulus >= 2.906", "§2.3 l.559", "thm:divergence", "scripts/borel_numerator.py (abs_z1)", "round",
    lambda b: [("2.906", float(J(b, "borel_numerator")["abs_z1"]))],
    "a first lookup in ex02_general_weight.json (tau_zero_lambda = 2.90602) also rounds to 2.906 but is a different quantity")
row("L29", "eta_0 = 1.272 (d=1); 6.3099 (d=2), 6.3114 (d=6)", "Fig. 4(c) caption", "fig:divergence", "scripts/fig_divergence.py (zeros)", "round",
    lambda b: (lambda z: [("1.272", z["1"][0]), ("6.3099", [v for v in z["2"] if 6 < v < 7][0]), ("6.3114", [v for v in z["6"] if 6 < v < 7][0])])
    ({k: [float(x) for x in v] for k, v in J(b, "fig_divergence")["zeros"].items()}))
row("L30", "Fig. 2: every t_80 within 0.005 of Delta_d^B", "Fig. 2 caption", "fig:headline", "scripts/coeff_asymptotics.py; scripts/fig_headline.py", "le",
    lambda b: [("0.005", max(abs(J(b, "coeff_asymptotics")[str(d)]["t"]["80"] - J(b, "coeff_asymptotics")[str(d)]["sigma"]) for d in range(1, 10)))])
row("L31", "0.29 to 0.72 for 4 <= K <= 18; bound 61 to 1227 times larger", "§3 l.614, l.640", "fig:esm_rh_gap (SI)", "scripts/models_gap.py; scripts/rh_constants.py",
    "round", lambda b: (lambda g: [("0.29", min(g["endpoints"][str(K)]["gap_li_sqrtN"] for K in range(4, 19))),
                                   ("0.72", max(g["endpoints"][str(K)]["gap_li_sqrtN"] for K in range(4, 19)))])(J(b, "models_gap")),
    "the 61-1227 ratio is in rh_constants.json endpoint_gap_vs_bound (not parsed here)")
row("L32", "a_p = 1.142275; a_zeta = 2.980152; 1.142; 2.980; 0.010 above 2.92 +- 0.05", "§4 eq. (a_p) l.706, l.723", "thm:ll_constants",
    "scripts/ll_constants_s12.py", "round",
    lambda b: (lambda c: [("1.142275", float(c["a_p"])), ("2.980152", float(c["a_zeta"])), ("1.142", float(c["a_p"])), ("2.980", float(c["a_zeta"])),
                          ("0.010", float(c["a_zeta"]) - 2.97)])(J(b, "ll_constants_s12")))
row("L33", "a(K) = 1.319 (K=6), 1.200 (K=15), 1.189 (K=18); 1.015 (K=4), 0.859 (K=5); li-model 1.150, 1.144", "§4 l.723, l.701; §5 l.746",
    "fig:ll_constants", "scripts/ll_constants_s12.py (prime_exact_a_K, prime_model_a_K)", "round",
    lambda b: (lambda c: [("1.319", c["prime_exact_a_K"]["6"]), ("1.200", c["prime_exact_a_K"]["15"]), ("1.189", c["prime_exact_a_K"]["18"]),
                          ("1.015", c["prime_exact_a_K"]["4"]), ("0.859", c["prime_exact_a_K"]["5"]), ("1.150", c["prime_model_a_K"]["100"]),
                          ("1.144", c["prime_model_a_K"]["400"])])(J(b, "ll_constants_s12")),
    "[VERIFY] which K the printed 1.150 and 1.144 refer to; K = 100 and 400 assumed from the li-model table")
row("L34", "LS fit a = 1.048 (primes, K = 4..11); 2.962 (zeros)", "§4 l.725", "fig:ll_constants", "scripts/ll_fits_s34.py", "round",
    lambda b: [("1.048", J(b, "ll_fits_s34")["prime_LS_fit"]["4-11"]), ("2.962", J(b, "ll_fits_s34")["zero_actual_LS_fit"]["3-7"])])
row("L35", "least-squares a = 1.216; residual 18%", "§4 l.734", "thm:ll_constants", "scripts/ll_constants_s12.py", "round",
    lambda b: [("1.216", float(J(b, "ll_constants_s12")["a_least_squares"])), ("0.18", J(b, "ll_constants_s12")["ls_rel_residual"])])
row("L36", "2.938 = ln 2 pi + 1.1", "§4 l.681", "sec:luque_lacasa", "closed form", "round", lambda b: [("2.938", math.log(2 * math.pi) + 1.1)])
for d, key in ((1, "1"), (5, "5"), (9, "9")):
    row(f"L37_{d}", f"Fig. 1(a) coordinates, d = {d}: exact and first-order series (16 points each)", "Fig. 1(a) (pgfplots in main.tex)",
        "fig:hero", "scripts/hero_coords.py", "round",
        (lambda key: lambda b: None)(key), "coordinates copied from the LaTeX source (FIG1A)")
row("L38", "Fig. 1(b)", "Fig. 1(b)", "fig:hero", "scripts/fig_hero_collapse.py", "visual", None, "figure; JSON compared by compare_outputs.py")
row("L39", "Fig. 2", "Fig. 2", "fig:headline", "scripts/fig_headline.py", "visual", None, "figure")
row("L40", "Fig. 3", "Fig. 3", "fig:expansion", "scripts/make_figs_s12.py", "visual", None, "figure fig_expansion.pdf (README table names the producer)")
row("L41", "Fig. 4", "Fig. 4", "fig:divergence", "scripts/fig_divergence.py", "visual", None, "figure")
row("L42", "Fig. 5", "Fig. 5", "fig:ll_constants", "scripts/make_fig_ll_s34.py", "visual", None, "figure")

# Figure 1(a) is drawn by pgfplots in the LaTeX source, which this repository does not carry (it is on arXiv,
# 2612.00674). Its 96 printed coordinates are copied here from the v1_39_1 source.
FIG1A = [  # first-order d = 1, 5, 9, then exact d = 1, 5, 9; as printed in main Figure 1(a) [fig:hero], v1_39_1
    [(3, "0.12996"), (4, "0.12525"), (5, "0.12242"), (6, "0.12054"), (7, "0.11919"), (8, "0.11818"), (9, "0.11740"), (10, "0.11677"), (11, "0.11625"), (12, "0.11582"), (13, "0.11546"), (14, "0.11515"), (15, "0.11488"), (16, "0.11465"), (17, "0.11444"), (18, "0.11425")],
    [(3, "0.10878"), (4, "0.10936"), (5, "0.10971"), (6, "0.10995"), (7, "0.11011"), (8, "0.11024"), (9, "0.11033"), (10, "0.11041"), (11, "0.11048"), (12, "0.11053"), (13, "0.11057"), (14, "0.11061"), (15, "0.11064"), (16, "0.11067"), (17, "0.11070"), (18, "0.11072")],
    [(3, "0.09997"), (4, "0.10276"), (5, "0.10443"), (6, "0.10554"), (7, "0.10634"), (8, "0.10693"), (9, "0.10740"), (10, "0.10777"), (11, "0.10807"), (12, "0.10833"), (13, "0.10854"), (14, "0.10872"), (15, "0.10888"), (16, "0.10902"), (17, "0.10915"), (18, "0.10925")],
    [(3, "0.14881"), (4, "0.13019"), (5, "0.12437"), (6, "0.12211"), (7, "0.12041"), (8, "0.11908"), (9, "0.11807"), (10, "0.11730"), (11, "0.11669"), (12, "0.11619"), (13, "0.11577"), (14, "0.11541"), (15, "0.11511"), (16, "0.11484"), (17, "0.11461"), (18, "0.11441")],
    [(3, "0.10119"), (4, "0.10659"), (5, "0.10999"), (6, "0.10975"), (7, "0.10977"), (8, "0.11003"), (9, "0.11019"), (10, "0.11030"), (11, "0.11039"), (12, "0.11045"), (13, "0.11051"), (14, "0.11056"), (15, "0.11060"), (16, "0.11063"), (17, "0.11066"), (18, "0.11069")],
    [(3, "0.08929"), (4, "0.10334"), (5, "0.10488"), (6, "0.10484"), (7, "0.10581"), (8, "0.10671"), (9, "0.10724"), (10, "0.10764"), (11, "0.10797"), (12, "0.10824"), (13, "0.10846"), (14, "0.10866"), (15, "0.10883"), (16, "0.10897"), (17, "0.10910"), (18, "0.10922")],
]
pts = FIG1A
# order in the source: first-order d=1, 5, 9, then exact d=1, 5, 9
for r in ROWS:
    if r["id"].startswith("L37_"):
        d = r["id"].split("_")[1]
        i = {"1": 0, "5": 1, "9": 2}[d]
        fo, ex = pts[i], pts[i + 3]
        r["printed"] = f"Fig. 1(a) d = {d}: {len(ex)} exact + {len(fo)} first-order points"
        r["look"] = (lambda d, fo, ex: lambda b: [(v, dict(map(tuple, J(b, "hero_coords")[d]["exact"]))[K]) for K, v in ex] +
                     [(v, dict(map(tuple, J(b, "hero_coords")[d]["first_order"]))[K]) for K, v in fo])(d, fo, ex)


def evaluate(r, base):
    if r["look"] is None:
        return r["tol"] if r["tol"] in ("visual",) else "unchecked", []
    try:
        pairs = r["look"](base)
    except Exception as e:  # noqa: BLE001
        return f"lookup error: {type(e).__name__}: {e}", []
    out, bad = [], 0
    for p in pairs:
        printed, value = p[0], p[1]
        mode = p[2] if len(p) > 2 else ("le" if r["tol"] == "le" else "ge" if r["tol"] == "ge" else "round")
        if r["tol"] == "rule":
            ok = printed and value == "1"
        else:
            try:
                ok = agree(printed if "e" not in str(printed) else printed, float(value), mode)
            except (TypeError, ValueError):
                ok = False
        bad += not ok
        out.append((printed, value, mode, ok))
    return ("match" if bad == 0 else f"mismatch ({bad} of {len(out)})"), out



recs, n_vals, failed, known = [], 0, [], []
row("L43", "C = 0.0525 (no hypothesis, 10^14 <= N < 10^26); C = 0.0508 (RH, or N < 10^26); C = 0.108 (no hypothesis)", "§3 l.638; Table 2 l.234", "cor:band",
    "scripts/band_model_certificate.py (rows); scripts/n3_buthe_certificate.py (cert_B); scripts/band_check.py (C_RH, C_unconditional)", "le",
    lambda b: (lambda m, n, c: [("0.0525", BAND14(m, n)), ("0.0508", c["C_RH"]), ("0.108", c["C_unconditional"])])(
        J(b, "band_model_cert"), J(b, "n3_buthe_cert"), J(b, "band_check")),
    "0.0525: certified model part at K = 14 plus 1.84 K^2/10^(K/2) (B\u00fcthe route, v1_44_0); was 0.058 before v1_44_0")
row("L44", "model part 0.0524 at K = 14, 0.0507 at K = 19; 0.0472 for K >= 2001", "§3 l.649", "cor:band",
    "scripts/band_model_certificate.py (B_max_over_K, rows)", "le",
    lambda b: (lambda m: [("0.0524", m["B_max_over_K"]), ("0.0507", next(r["target"] for r in m["rows"] if r["K"] == 19)),
                          ("0.0472", max(r["target"] for r in m["rows"] if str(r["K"]) in (">=2001", ">=5001", ">=10001")))])(
        J(b, "band_model_cert")),
    "certified upper bounds; every row of the certificate must also be ok; was L23 before v1_42_0")
row("L45", "0.0055 (K >= 14) and 5.9e-5 (K >= 19) from Theorem 3.1(ii); 0.058, largest at K = 28 (Dusart)", "§3 l.646", "cor:band",
    "scripts/band_arith_certificate.py (rh_given.per_K_14_26, unconditional.max)", "sig2 / bounds",
    lambda b: (lambda a: [("0.0055", a["rh_given"]["per_K_14_26"]["14"], "sig2"), ("5.9e-5", a["rh_given"]["per_K_14_26"]["19"], "sig2"),
                          ("0.058", a["unconditional"]["max"], "le"), ("28", a["unconditional"]["argmax"], "round")])(J(b, "band_arith_cert")),
    "was L24 before v1_42_0")
row("L46", "0.0501 at K = 19 (digit 1, decade cutoff); within 1.2%", "§3 l.649", "cor:band",
    "scripts/band_check.py (model.max_true_per_K)", "round",
    lambda b: (lambda c, m: [("0.0501", c["model"]["max_true_per_K"]["19"]["value"]),
                             ("1.2", 100 * (next(r["target"] for r in m["rows"] if r["K"] == 19) / c["model"]["max_true_per_K"]["19"]["value"] - 1))])(
        J(b, "band_check"), J(b, "band_model_cert")), "was L25 before v1_42_0")
row("L47", "K = 14: model part 0.0524; below 10^19 the arithmetic part is under 4e-5, which sets C = 0.0525", "§3 l.649", "cor:band",
    "scripts/band_model_certificate.py (rows); scripts/n3_buthe_certificate.py (cert_B)", "round / bounds",
    lambda b: (lambda m, n: [("0.0524", next(r["target"] for r in m["rows"] if r["K"] == 14), "round"),
                             ("4e-5", ARITH14(n), "le"), ("0.0525", BAND14(m, n), "le")])(J(b, "band_model_cert"), J(b, "n3_buthe_cert")),
    "rewritten in v1_3_0 (v1_44_0: B\u00fcthe route replaces 0.0055 and C = 0.058)")
row("L48", "sharp constant c_1^(2) = 0.0469: |C_(d,2)| < c_1^(2) at every other (d, eta)", "§3 l.638", "cor:band",
    "scripts/sharp_c2_certificate.py (c_1^(2), certified)", "round",
    lambda b: (lambda s: [("0.0469", s["c_1^(2)"][0]), ("1", 1.0 if s["certified"] else 0.0)])(J(b, "sharp_c2_cert")),
    "ball-arithmetic certificate; planted fault in records/negative_controls/sharp_c2_cert_planted.json")
row("L49", "sqrt(N) max_d |G_d(N)| <= 1.84 on [10^4, 10^19]; the bound (eq:rh_bound) is 12 times larger at 10^4 and 281 at 10^19",
    "§3 l.616", "sec:rh", "scripts/n3_buthe_certificate.py (cert_B, thm31ii_0p27_logN2)", "le / round",
    lambda b: (lambda n: [("1.84", n["cert_B"]["C_upper"], "le"), ("12", n["thm31ii_0p27_logN2"]["4"] / 1.84, "round"),
                          ("281", n["thm31ii_0p27_logN2"]["19"] / 1.84, "round")])(J(b, "n3_buthe_cert")),
    "N3 (re-certified, XMR-3 L-021); certificate written by a fresh Claude seat, re-certified by ChatGPT")
row("L50", "Remark 3.5: band C = 0.06 from 10 152 722.03, C = 0.058 from 10 176 256.85; at most 0.05742 at N = 100 006 241 from 10^8; below 0.057 from 10^9",
    "§3 l.652", "rem:band_onset", "tools/summarize_external.py (n1_band_onset: onsets, winner, direct_B)", "round / bounds",
    lambda b: (lambda a, m: [("10152722.03", float(a["onset_0.060"][0]), "round"), ("10176256.85", float(a["onset_0.058"][0]), "round"),
                             ("0.05742", float(a["winner"]["upper"]), "round"), ("100006241", a["winner"]["N"], "round"),
                             ("0.057", max(v for k, v in a["direct_B"].items() if int(k) >= 9), "le"),
                             ("0.057", m["B_max_over_K"], "le")])(J(b, "n1_band_onset"), J(b, "band_model_cert")),
    "N1 (ChatGPT interval programs; XMR-3 L-020 rung reproduced, so the paper credits the deposited code); above 10^14 Corollary 3.4")
row("L51", "K^2 times the gap between 0.050 and 0.057 at the integers and between 0.016 and 0.026 between them (K = 6, 9, 12, 18)",
    "§2.1 l.430", "sec:two_scale", "tools/summarize_external.py (n1_band_onset: integer_max, half_max)", "bounds",
    lambda b: (lambda a: [("0.050", min(float(a["integer_max"][k]["lower"]) for k in ("6", "9", "12", "18")), "ge"),
                          ("0.057", max(float(a["integer_max"][k]["upper"]) for k in ("6", "9", "12", "18")), "le"),
                          ("0.016", min(a["half_max"][k] for k in ("6", "9", "12", "18")), "ge"),
                          ("0.026", max(a["half_max"][k] for k in ("6", "9", "12", "18")), "le")])(J(b, "n1_band_onset")),
    "integer range corrected in v1_44_0 (0.056 -> 0.057; K = 6 gives 0.05641)")
row("L52", "Open Problem 1: band C = 0.06 from 10 152 722.03 to 1.101e26; 0.108 with no hypothesis", "§5 l.766", "sec:open_problems",
    "tools/summarize_external.py (n1_band_onset); scripts/band_check.py (C_unconditional)", "round / bounds",
    lambda b: (lambda a, c: [("10152722.03", float(a["onset_0.060"][0]), "round"), ("0.108", c["C_unconditional"], "le")])(
        J(b, "n1_band_onset"), J(b, "band_check")), "")
row("L53", "Open Problem 2: 1.147 at N = 355 111 (digit 3), the largest value of sqrt(N) max_d |G_d| for 10^4 <= N <= 10^10",
    "§5 l.766", "sec:open_problems", "scripts/scan_G.c (via tools/summarize_external.py: scanG_1e10.overall)", "round",
    lambda b: (lambda s: [("1.147", s["overall"]["value"]), ("355111", s["overall"]["N"]), ("3", s["overall"]["d"]),
                          ("10000000000", s["NMAX"])])(J(b, "scanG_1e10")),
    "XMR-3 L-024 (iii) reproduced; also ChatGPT's count-only certificate to 10^12 (L-026, not crossed)")
row("L54", "Table 4 row eta = 9.5: 0.1263, 0.1170, 0.1264, 0.0005, 0.044; caption: digit 9 share 0.0621 against 0.0619",
    "Table 4 l.423; caption l.409", "tab:two_scale_validation", "scripts/two_scale_check.py (table4.K6_eta9.5)", "round",
    lambda b: (lambda r: [("0.1263", r["actual_p1"]), ("0.1170", r["F1"]), ("0.1264", r["two_scale_p1"]), ("0.0005", r["max_err_two_scale"]),
                          ("0.044", r["max_err_decade_only"]), ("0.0621", r["actual_p9"]), ("0.0619", r["two_scale_p9"])])(
        J(b, "two_scale_check")["table4"]["K6_eta9.5"]), "A10 (MACR r13), new in v1_44_1")
row("L55", "Data Accessibility: a Lucy-Hedgehog count agrees with all 127 deposited counts up to 10^14", "Data Accessibility l.823",
    "sec:data", "tools/summarize_external.py (recount_1e14)", "exact",
    lambda b: (lambda r: [("127", r["recounted"]), ("127", r["deposited_le_1e14"]), ("0", r["mismatches"])])(J(b, "recount_1e14")),
    "HR-R6-01 (MACR r13), new in v1_44_1; the recount program is in the N1 deposit")
row("L56", "SI Step 3: smallest certified margin 1.8e-5, at K = 19", "SI l.658", "sec:esm_rh (SI)",
    "scripts/band_model_certificate.py (rows)", "sig2 / bounds",
    lambda b: (lambda m: [("1.8e-5", MIN_SLACK(m), "sig2"), ("19", min(m["rows"], key=lambda r: r["target"] - r["certified_upper"])["K"], "round")])(
        J(b, "band_model_cert")), "A7 (MACR r13): outward-rounded decisions, v1_2_0 of the certificate")
row("L57", "SI Step 3: 0.0524 (K = 14), 0.0507 (19), 0.0493 (30), 0.0478 (100), 0.0474 (K >= 301), 0.0472 (K >= 2001); 3564 points, ratio 0.993; 0.0514 (K = 14), 0.05012 (K = 19)",
    "SI l.658", "sec:esm_rh (SI)", "scripts/band_model_certificate.py (rows); scripts/band_check.py (model)", "round",
    lambda b: (lambda m, c: [("0.0524", next(r["target"] for r in m["rows"] if r["K"] == 14)), ("0.0507", next(r["target"] for r in m["rows"] if r["K"] == 19)),
                             ("0.0493", next(r["target"] for r in m["rows"] if r["K"] == 30)), ("0.0478", next(r["target"] for r in m["rows"] if r["K"] == 100)),
                             ("0.0474", next(r["target"] for r in m["rows"] if str(r["K"]) == ">=301")),
                             ("0.0472", next(r["target"] for r in m["rows"] if str(r["K"]) == ">=2001")),
                             ("3564", c["model"]["points"]), ("0.993", c["model"]["max_true_over_certified_bound"]),
                             ("0.0514", c["model"]["max_true_per_K"]["14"]["value"]), ("0.05012", c["model"]["max_true_per_K"]["19"]["value"])])(
        J(b, "band_model_cert"), J(b, "band_check")), "SI was not covered before v1_3_0")
row("L58", "SI Step 4: 0.0521 (K = 26), 0.0579 (K = 28, the largest), 0.0156 (K = 100), 0.0016 (K = 1000; 0.0015 before v1_44_1, below the certified 0.00153); with B\u00fcthe 1.84 K^2/sqrt(N) < 4e-5, band 0.0525",
    "SI l.669, l.660", "sec:esm_rh (SI)", "scripts/band_arith_certificate.py (unconditional); scripts/n3_buthe_certificate.py (cert_B)", "round / bounds",
    lambda b: (lambda a, n, m: [("0.0521", a["unconditional"]["K26"], "le"), ("0.0579", a["unconditional"]["max"], "round"),
                                ("28", a["unconditional"]["argmax"], "round"), ("0.0156", a["unconditional"]["K100"], "le"),
                                ("0.0016", a["unconditional"]["K1000"], "le"), ("4e-5", ARITH14(n), "le"), ("0.0525", BAND14(m, n), "le")])(
        J(b, "band_arith_cert"), J(b, "n3_buthe_cert"), J(b, "band_model_cert")), "")
row("L59", "SI Step 5: 0.05076 (RH, K = 19), 0.10730 (no hypothesis, K = 28), 0.05244 (K = 14, B\u00fcthe), c_1^(2) = 0.0469, 0.0388 elsewhere",
    "SI l.671", "sec:esm_rh (SI)", "scripts/band_check.py (C_RH, C_unconditional); scripts/sharp_c2_certificate.py", "round",
    lambda b: (lambda c, s, m, n: [("0.05076", c["C_RH"]), ("0.10730", c["C_unconditional"]), ("0.05244", BAND14(m, n)),
                                   ("0.0469", s["c_1^(2)"][0]), ("0.0388", s["max_other"])])(
        J(b, "band_check"), J(b, "sharp_c2_cert"), J(b, "band_model_cert"), J(b, "n3_buthe_cert")),
    "0.05244 new in v1_44_1 (was 0.05790, the pre-v1_44_0 Johnston-only sum)")
row("L60", "SI Step 5 planted faults: 3301 of 3564 values outside with the cubic remainder dropped; all 873 points fail with Step 4's bound / 10",
    "SI l.671", "sec:esm_rh (SI)", "scripts/band_check.py (records/negative_controls)", "exact",
    lambda b: (lambda dc, se: [("3301", dc["model"]["outside_enclosure"]), ("3564", dc["model"]["points"]), ("873", se["eps"]["violations"])])(
        J(os.path.join(REPO, "records", "negative_controls"), "band_check_drop_cubic"),
        J(os.path.join(REPO, "records", "negative_controls"), "band_check_shrink_eps")), "")

for r in ROWS:
    status, vals = evaluate(r, RUN)
    n_vals += len(vals)
    paths = re.findall(r"((?:scripts|tools)/\w+\.py)", r["producer"])
    anchor = re.search(r"\(([^)]*)\)", r["producer"])
    if paths:
        producer = paths[0] + ("#" + anchor.group(1).replace(" ", "_") if anchor else "")
        jname = {"tables_v1_1_0": "tables_v1_1_0", "fig_hero_collapse": "hero_collapse", "fig_divergence": "fig_divergence",
                 "fig_headline": "coeff_asymptotics", "make_figs_s12": "rh_constants", "make_fig_ll_s34": "ll_fits_s34",
                 "band_model_certificate": "band_model_cert", "band_arith_certificate": "band_arith_cert",
                 "sharp_c2_certificate": "sharp_c2_cert"}.get(
            os.path.basename(paths[0])[:-3], os.path.basename(paths[0])[:-3])
        output_key = f"data/{jname}.json" + ("#" + anchor.group(1).replace(" ", "_") if anchor else "")
        extra = "also " + ", ".join(paths[1:]) if len(paths) > 1 else ""
    else:
        producer = "paper/hyman2026closed_v1_44_2.pdf#closed-form" if "closed form" in r["producer"] else ""
        output_key, extra = "", f"producer: {r['producer']}"
    labs = [x.strip() for x in r["label"].split(";")]
    lab = labs[0].replace(" (SI)", "")
    if lab.startswith(("fig:esm", "tab:esm", "sec:esm", "prop:esm")):
        lab = "SI:" + lab
    st = "match" if status == "match" else "mismatch" if status.startswith("mismatch") else "unchecked"
    if st == "mismatch" or status.startswith("lookup error"):
        (known if r["id"] in KNOWN else failed).append((r["id"], status))
    tol = {"round": "printed digits", "le": "bound<=", "ge": "bound>=", "rule": "rule", "sig2 / bounds": "sig2 and bounds",
           "round / sig2": "printed digits and sig2", "exact / bounds": "exact and bounds", "visual": "visual"}.get(r["tol"], r["tol"])
    recs.append(dict(id=r["id"], printed_value=r["printed"], where_printed=r["where"], tex_label=lab, producer=producer,
                     tolerance=tol, asserted="yes" if r["look"] is not None else "no", status=st, output_key=output_key,
                     note="; ".join(x for x in (r["note"], ("other labels: " + ", ".join(labs[1:])) if len(labs) > 1 else "",
                                                 extra, KNOWN.get(r["id"], "") if st == "mismatch" else "") if x)))
    bad = [f"{p} vs {v}" for p, v, m, ok in vals if not ok]
    print(f"{r['id']:<8} {st:<9} {len(vals):3d} values" + (f"  DISAGREE: {'; '.join(bad)[:120]}" if bad else ""))
if OUT:
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(recs[0]))
        w.writeheader()
        w.writerows(recs)
print(f"ledger: {len(recs)} rows, {n_vals} printed values; disagreements {len(failed)}; awaiting ruling {len(known)}")
for i, s in known:
    print(f"AWAITING RULING  {i}: {s} -- {KNOWN[i]}")
for i, s in failed:
    print(f"FAIL  {i}: {s}")
sys.exit(1 if failed else 0)
