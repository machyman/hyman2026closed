#!/usr/bin/env python3
"""Independent checks and the combined constants of the certified two-scale band (S66, P4).

Source:        hyman2026closed v1_42_0 (main and SI), build 2026-12-18; checks Corollary 3.4 [cor:band].
Equations used: Theorem 2.1 [thm:prime_main], Eqs. (3) [eq:Pd] and (4) [eq:Phi_d] (closed forms of F_d
                and Phi_d, with c_d of Corollary 2.2 [cor:constants]); the li-model r_d = I_d/I defined
                before Theorem 2.4 [thm:all_orders].

1. Model part, by a route that shares no algebra with band_model_certificate.py: r_d(eta 10^K) from
   direct mpmath quadrature of 1/log t over the digit intervals (40 digits), F_d and Phi_d from the
   paper's closed forms. At every sample point the true K^2 e_d must (i) lie inside the certificate's
   point enclosure (eval_box) and (ii) not exceed the certified bound B(K) of band_model_cert.json.
2. Arithmetic part: at x = c 10^k (10 <= k <= 300) Dusart's enclosure [M3(x), M3(x) + 7.32 x/l^4] minus
   I(x) = li(x) - li(2) (arb) must lie inside [-eps_D(x), eps_D(x)] (the bound used by band_arith_certificate.py).
3. Combination: C_RH = max_{K>=19} B(K) + (A)(K), C_unc = max_{K>=19} B(K) + [(A)(K) for K <= 25,
   (B)(K) for K >= 26], and C_14_25 = max_{14<=K<=25} B(K) + (A)(K) (no hypothesis: Johnston covers N < 10^26).

--plant drop_cubic : evaluate the certificate enclosure without the cubic remainder; check 1(i) must fail.
--plant shrink_eps : use eps_D/10 in check 2; it must fail.

Author:  James M. Hyman, Department of Mathematics, Tulane University, mhyman@tulane.edu
Date:    2026-12-18   Version v1_1_0 (K = 14 and 16 sampled; C_14_25, R-66.2)
Usage:   python3 band_check.py DIR [--plant drop_cubic|shrink_eps]
         (DIR holds band_model_certificate.py, band_model_cert.json, band_arith_cert.json)
"""
import importlib.util
import json
import os
import random
import sys

import mpmath as mp
from flint import arb

mp.mp.dps = 40
SEED = 20261215


def load_cert(dirname):
    spec = importlib.util.spec_from_file_location("bmc", os.path.join(dirname, "band_model_certificate.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ── Closed forms of Theorem 2.1  (Eqs. (2)-(3) [eq:Pd, eq:Phi_d]) ───────────────────────────
LN10 = mp.log(10)


def c_d(d):          # Corollary 2.2 [cor:constants]
    return (mp.mpf(10) / 9 - (d + 1) * mp.log10(d + 1) + d * mp.log10(d)) / 9


def F_Phi(d, eta):
    m = int(mp.floor(eta))
    fr = eta - m
    g = (1 if d < m else 0) + (fr if d == m else 0)
    F = (1 + 9 * g) / (9 * eta)
    A = (d + 1) * mp.log(d + 1) - (d * mp.log(d) if d > 0 else 0)
    Nn = eta * mp.log(eta) - (m * mp.log(m) if m > 1 else 0)
    U = mp.mpf(1) / 9 + g
    E = mp.mpf(1) / 9 + c_d(d) * LN10 + (1 - A) * (1 if d < m else 0) + (fr - Nn) * (1 if d == m else 0)
    Phi = F / LN10 * (E / U - (1 - mp.log(eta)))
    return F, Phi


def model_points(cert, bounds, plant):
    rng = random.Random(SEED)
    full = {}
    worst_ratio, n_out, n_pts = 0.0, 0, 0
    max_true = {}
    for K in (14, 16, 19, 20, 22, 25, 30, 40, 60):
        for d in range(1, 10):          # complete decades k = 1..K-1 and [2,10): independent of eta
            tot = mp.fsum(mp.mpf(10) ** (k - K) * mp.quad(lambda s: 1 / (k * LN10 + mp.log(s)), [d, d + 1])
                          for k in range(1, K))
            if d >= 2:
                tot += mp.mpf(10) ** (-K) * mp.quad(lambda s: 1 / mp.log(s), [d, d + 1])
            full[(K, d)] = tot
        etas = [mp.mpf(m) for m in range(1, 10)] + [mp.mpf(m) + mp.mpf("1e-6") for m in range(1, 10)]
        etas += [mp.mpf(10) - mp.mpf("1e-6")] + [mp.mpf(rng.uniform(1, 10)) for _ in range(25)]
        kc = cert.kcase(K, True)
        for eta in etas:
            part = {}
            for d in range(1, 10):
                hi = min(mp.mpf(d + 1), eta)
                part[d] = mp.quad(lambda s: 1 / (K * LN10 + mp.log(s)), [d, hi]) if hi > d else mp.mpf(0)
            Id = {d: full[(K, d)] + part[d] for d in range(1, 10)}
            I = mp.fsum(Id.values())
            m = int(mp.floor(eta))
            x = arb(mp.nstr(eta, 35))
            enc = cert.eval_box(m, x, x, kc, "drop_cubic" if plant == "drop_cubic" else None)
            for d in range(1, 10):
                F, Phi = F_Phi(d, eta)
                true = K ** 2 * (Id[d] / I - F - Phi / K)
                lo = float(enc[d].mid() - enc[d].rad())
                hi_ = float(enc[d].mid() + enc[d].rad())
                n_pts += 1
                if not (lo - 1e-15 <= float(true) <= hi_ + 1e-15):
                    n_out += 1
                worst_ratio = max(worst_ratio, abs(float(true)) / bounds[K])
                if K not in max_true or abs(float(true)) > max_true[K][0]:
                    max_true[K] = (abs(float(true)), d, float(eta))
    return {"points": n_pts, "outside_enclosure": n_out, "max_true_over_certified_bound": worst_ratio,
            "max_true_per_K": {K: {"value": v[0], "digit": v[1], "eta": v[2]} for K, v in max_true.items()}}


def eps_check(plant):
    L = arb(10).log()
    LI2 = arb(2).li()
    cert_c1 = 71.1 + 1 + 500            # generous; the certificate's c1 is smaller and only matters at small x
    fac = arb("0.1") if plant == "shrink_eps" else arb(1)
    bad, n = 0, 0
    for k in range(10, 301):
        for c in ("1", "2.5", "7"):
            x = arb(c) * arb(10) ** k
            l = x.log()
            M3 = x / l * (1 + 1 / l + 2 / l ** 2)
            I = x.li() - LI2
            lo, hi = M3 - I, M3 + arb("7.32") * x / l ** 4 - I
            e = fac * 6 * x / l ** 4 * (1 + 4 / l + 40 / l ** 2) + cert_c1
            n += 1
            if not (float((lo + e).mid()) >= 0 and float((e - hi).mid()) >= 0):
                bad += 1
    return {"points": n, "violations": bad}


def main() -> int:
    args = sys.argv[1:]
    dirname = args[0]
    plant = args[args.index("--plant") + 1] if "--plant" in args else None
    cert = load_cert(dirname)
    mres = json.load(open(os.path.join(dirname, "band_model_cert.json")))
    ares = json.load(open(os.path.join(dirname, "band_arith_cert.json")))
    B = {}
    for r in mres["rows"]:
        if isinstance(r["K"], int):
            B[r["K"]] = r["target"]
        else:
            B[r["K"]] = r["target"]
    res = {"plant": plant}
    if plant in (None, "drop_cubic"):
        res["model"] = model_points(cert, {K: B[K] for K in (14, 16, 19, 20, 22, 25, 30, 40, 60)}, plant)
    if plant in (None, "shrink_eps"):
        res["eps"] = eps_check(plant)
    if plant is None:
        rhA = {int(k): v for k, v in ares["rh_given"]["per_K_14_26"].items()}
        perB = {int(k): v for k, v in ares["per_K"].items()}
        # Beyond the listed K, bound B(K) by its maximum over the remaining rows and the arithmetic part
        # by its overall maximum (A decreases in K; the (B) maximum covers every K >= 26 including the tail).
        b_after = lambda K0: max(v for k, v in B.items() if not isinstance(k, int) or k >= K0)
        c_rh = max([B[K] + rhA[K] for K in range(19, 27)] + [b_after(27) + rhA[26]])
        unc_max = max(ares["unconditional"]["max"], ares["unconditional"]["tail_beyond_kmax"])
        c_unc = max([B[K] + rhA[K] for K in range(19, 26)] +
                    [B[K] + perB[K] for K in range(26, 61)] + [b_after(61) + unc_max])
        res["C_RH"] = c_rh
        res["C_unconditional"] = c_unc
        res["C_14_25"] = max(B[K] + rhA[K] for K in range(14, 26))
        res["C_14_25_argmax"] = max(range(14, 26), key=lambda K: B[K] + rhA[K])
        res["B_14"] = B[14]
        res["B_19"] = B[19]
    json.dump(res, open(os.path.join(dirname, f"band_check{'_' + plant if plant else ''}.json"), "w"), indent=1)
    print(json.dumps(res))
    if plant == "drop_cubic":
        return 0 if res["model"]["outside_enclosure"] > 0 else 1
    if plant == "shrink_eps":
        return 0 if res["eps"]["violations"] > 0 else 1
    ok = res["model"]["outside_enclosure"] == 0 and res["model"]["max_true_over_certified_bound"] <= 1 \
        and res["eps"]["violations"] == 0
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
