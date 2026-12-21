#!/usr/bin/env python3
"""
MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_2.py

Attack on the certificate of code_1 (same folder): convergence in the box
width, an independent-path Monte Carlo, planted faults, extreme cases, a
check of one line of Buthe's proof, and the consequence for the band constant
of Corollary 3.4 (cor:band, certified two-scale band) below 1e19.

Usage:
  python3 -I THIS.py EXACT_COUNTS.json OFFGRID_COUNTS.json BAND_MODEL_CERT.json \
         PI_SIEVE.txt OUT.json
Environment used: Python 3.13.18, python-flint 0.9.0 (Arb). Monte Carlo seed
20261219 (random.Random). Ball arithmetic at 256 bits throughout; the Monte
Carlo draws N as IEEE doubles, which are exact inputs to Arb.
"""
import importlib.util
import json
import math
import pathlib
import random
import sys
import time

from flint import arb

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "c1", HERE / "MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_1.py")
c1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c1)

SEED = 20261219


def load_counts(p):
    return {int(k): int(v) for k, v in json.load(open(p))["pi"].items()}


def piece_of(N):
    """(K, m) with m*10^K <= N < (m+1)*10^K; N = 1e19 goes to (18, 9)."""
    K = int(math.floor(math.log10(N)))
    if 10**K > N:
        K -= 1
    if N >= 10**(K + 1):
        K += 1
    if K > 18:
        K = 18
    m = min(9, int(N // 10**K))
    return K, m


def point_bound(model, d, N, variant):
    K, m = piece_of(N)
    return model.box_bound(d, K, m, N, N, model.A_range(d, K, m, variant), model.I_d_left(d, K, m))


def box_bound_at(model, d, N, variant, npd):
    K, m = piece_of(N)
    L, R = m * 10**K, (m + 1) * 10**K
    edges = model.box_edges(L, R, npd)
    for a, b in zip(edges, edges[1:]):
        if a <= N <= b:
            return model.box_bound(d, K, m, a, b, model.A_range(d, K, m, variant), model.I_d_left(d, K, m)), (a, b)
    raise RuntimeError("no box")


def faulty_box_bound(model, d, K, m, N1, N2, Arng, IdL, end):
    """Planted fault: every N-dependent factor taken at one end of the box only."""
    Ne = N1 if end == "left" else N2
    r = model.r_d(d, K, m, Ne, IdL)
    c = (1 if model.growing(d, m) else 0) - r
    A = Arng - r * model.LI2
    Lb = model.li(Ne)
    U1 = model.U(Ne)
    g = max(((A - c * U1) / (Lb - U1)).abs_upper(), (A / Lb).abs_upper())
    return arb(Ne).sqrt() * g


def realized_sqrtN_G(model, d, N, variant, choose):
    """sqrt(N) G_d(N) by the DEFINITION pi_d/pi - I_d/I, with hypothetical pi(x) =
    li(x) + Delta(x) wherever the certificate leaves pi(x) unknown. choose(x, s, U)
    returns the Delta value at an unknown point x (s = sign with which it enters,
    0 for x = N)."""
    K, m = piece_of(N)

    def pi_at(x, s):
        if variant == "A" and x <= c1.SMALL:
            return arb(model.small_pi[x])
        if variant == "B":
            return arb(model.counts[x])
        return model.li(x) + choose(x, s, model.U(x))

    piN = model.li(N) + choose(N, 0, model.U(N))
    s = arb(1 if d in (2, 3, 5, 7) else 0)
    for k in range(1, K + 1):
        a, b = d * 10**k, (d + 1) * 10**k
        if a >= N:
            break
        top = piN if b > N else pi_at(b, +1)
        s += top - pi_at(a, -1)
    IdN = c1.I_d_direct(model.li, d, N)
    IN = model.li(N) - model.LI2
    G = s / piN - IdN / IN
    return arb(N).sqrt() * G


def containment_failures(model, counts, xmin=2):
    """Deposited Delta(x) outside the range that the model assumes, x >= xmin."""
    bad = []
    for x in sorted(counts):
        if x < xmin:
            continue
        D = arb(counts[x]) - model.li(x)
        lo, hi = model.delta_range(x)
        if not (D >= lo and D <= hi):
            bad.append(x)
    return bad


def identity_failures(model, counts, offgrid, tol=1e-30):
    """Points where the decomposition differs from the definition by > tol."""
    allpi = dict(counts)
    allpi.update(offgrid)
    pts = sorted({m * 10**K for K in range(4, 19) for m in range(1, 10)} | {x for x in offgrid if x >= 10**4})
    bad, worst = [], arb(0)
    for N in pts:
        K, m = piece_of(N)
        piN = allpi[N]
        DN = arb(piN) - model.li(N)
        for d in range(1, 10):
            L = m * 10**K
            pidN = c1.pi_d_direct(counts, model.small_pi, d, L) + (piN - counts[L] if m == d else 0)
            g = c1.G_exact(model, d, N, piN, pidN)
            IdL = model.I_d_left(d, K, m)
            r = model.r_d(d, K, m, N, IdL)
            c = (1 if model.growing(d, m) else 0) - r
            gB = (model.A_range(d, K, m, "B") + c * DN - r * model.LI2) / (model.li(N) + DN)
            diff = (g - gB).abs_upper()
            if diff > worst:
                worst = diff
            if diff > tol:
                bad.append((N, d))
    return bad, worst, len(pts)


def main():
    exact_p, off_p, band_p, sieve_p, out_p = sys.argv[1:6]
    t0 = time.time()
    counts = load_counts(exact_p)
    offgrid = load_counts(off_p)
    out = {}
    M = c1.Model(counts)

    # 1. independent check of deposited counts by the own segmented sieve (code_3)
    sv = {}
    for line in open(sieve_p):
        x, p = line.split()
        sv[int(x)] = int(p)
    agree = [x for x in sv if x in counts and counts[x] == sv[x]]
    disagree = [x for x in sv if x in counts and counts[x] != sv[x]]
    out["sieve_check"] = {"n_compared": len(agree) + len(disagree), "disagree": disagree,
                          "max_x": max(sv)}
    print(f"[1] own sieve vs deposit: {len(agree)} agree, {len(disagree)} disagree, up to {max(sv):.0e}")

    # 2. convergence of the certificate in the box width
    conv = {}
    for npd in (250, 1000, 4000, 16000):
        res, nb = c1.certify(c1.Model(counts), npd)
        conv[npd] = {v: c1.up(res[v]["max"]) for v in ("A", "B")}
        if npd == 4000:
            perK4000 = {v: {K: c1.up(x) for K, x in res[v]["per_K"].items()} for v in ("A", "B")}
        print(f"[2] npd {npd:6d}: C_A <= {conv[npd]['A']:.5f}, C_B <= {conv[npd]['B']:.5f}")
    out["convergence"] = conv
    # the sup of the bound function: its value at the maximizing point itself
    supA = c1.up(point_bound(M, 1, 2 * 10**7, "A"))
    supB = c1.up(point_bound(M, 3, 3 * 10**5, "B"))
    out["point_values_at_argmax"] = {"A_d1_N2e7": supA, "B_d3_N3e5": supB}
    print(f"    point value of the bound at the argmax: A (d=1, N=2e7) {supA:.5f}, "
          f"B (d=3, N=3e5) {supB:.5f}")

    # 3. Monte Carlo through the definition, with admissible hypothetical Delta values
    rng = random.Random(SEED)
    nmc = 3000
    viol = {"A": 0, "B": 0}
    ratio_max = {"A": 0.0, "B": 0.0}
    for i in range(nmc):
        N = 10 ** rng.uniform(4, 19)
        d = rng.randint(1, 9)
        for v in ("A", "B"):
            pb = point_bound(M, d, N, v)
            bb, _ = box_bound_at(M, d, N, v, 4000)
            mode = i % 3
            if mode == 0:     # uniform in the admissible range
                cache = {}

                def choose(x, s, U):
                    if x not in cache:
                        cache[x] = -U * rng.random()
                    return cache[x]
                vals = [realized_sqrtN_G(M, d, N, v, choose)]
            else:             # the corners that push the numerator down or up
                vals = []
                for push in (+1, -1):
                    for dn in (0, 1):
                        def choose(x, s, U, push=push, dn=dn):
                            if s == 0:
                                return -U if dn else arb(0)
                            return -U if s * push > 0 else arb(0)
                        vals.append(realized_sqrtN_G(M, d, N, v, choose))
            for val in vals:
                # a violation is a realized value CERTAINLY above the bound (ball comparison)
                if abs(val) > pb or abs(val) > bb:
                    viol[v] += 1
                rt = float(abs(val).mid()) / float(pb.mid())
                ratio_max[v] = max(ratio_max[v], rt)
    out["monte_carlo"] = {"n_draws": nmc, "seed": SEED, "violations": viol,
                          "max_realized_over_point_bound": ratio_max}
    print(f"[3] Monte Carlo ({nmc} draws, seed {SEED}): violations {viol}; "
          f"max realized/bound A {ratio_max['A']:.6f}, B {ratio_max['B']:.6f}")

    # 4. planted faults
    faults = {}
    good = containment_failures(M, counts)
    faults["correct_model_containment_failures"] = len(good)
    for name, kw in (("sign_flipped", {"sign_fault": True}), ("U_times_0.85", {"uscale": arb(85) / 100}),
                     ("U_times_0.5", {"uscale": arb(1) / 2})):
        Mf = c1.Model(counts, **kw)
        bad = containment_failures(Mf, counts)
        resf, _ = c1.certify(Mf, 250)
        faults[name] = {"containment_failures": len(bad), "of": sum(1 for x in counts if x >= 2),
                        "first": bad[:5], "certificate_would_report_A_B": [c1.up(resf["A"]["max"]),
                                                                            c1.up(resf["B"]["max"])]}
        print(f"[4] fault {name}: data containment fails at {len(bad)} of "
              f"{faults[name]['of']} points; the unchecked certificate would report "
              f"A {faults[name]['certificate_would_report_A_B'][0]:.3f}, B {faults[name]['certificate_would_report_A_B'][1]:.3f}")
    print(f"    correct model: containment fails at {len(good)} points")
    # offset li: (1.10) read with li(x) - li(2)
    off_fail = [x for x in sorted(counts) if x >= 2 and not (M.li(x) - M.LI2 - counts[x] > 0)]
    faults["offset_li_in_1_10"] = {"failures": len(off_fail), "first": off_fail[:8]}
    print(f"    fault offset li in (1.10): li(x)-li(2)-pi(x) > 0 fails at {len(off_fail)} points, first {off_fail[:6]}")
    # dropping the partial interval
    for name, Mx in (("correct", M), ("drop_partial", c1.Model(counts, drop_partial=True))):
        bad, worst, npts = identity_failures(Mx, counts, offgrid)
        on_grid = [b for b in bad if b[0] not in offgrid]
        faults[f"identity_{name}"] = {"failures": len(bad), "on_grid_failures": len(on_grid),
                                      "n_points": npts, "max_diff": c1.up(worst)}
        print(f"[4] identity check, {name}: {len(bad)} failures ({len(on_grid)} at the 135 boundaries) "
              f"over {npts} cutoffs x 9 digits; max |diff| {c1.up(worst):.2e}")
    # box enclosure taken at the left end only
    rng2 = random.Random(SEED + 1)
    fb, cb, n = {"left": 0, "right": 0}, 0, 0
    for i in range(2000):
        N = 10 ** rng2.uniform(4, 19)
        d = rng2.randint(1, 9)
        K, m = piece_of(N)
        edges = M.box_edges(m * 10**K, (m + 1) * 10**K, 50)
        for a, b in zip(edges, edges[1:]):
            if a <= N <= b:
                break
        Ar, IdL = M.A_range(d, K, m, "B"), M.I_d_left(d, K, m)
        fbb = {e: faulty_box_bound(M, d, K, m, a, b, Ar, IdL, e) for e in ("left", "right")}
        cbb = M.box_bound(d, K, m, a, b, Ar, IdL)
        for push in (+1, -1):
            for dn in (0, 1):
                def choose(x, s, U, push=push, dn=dn):
                    if s == 0:
                        return -U if dn else arb(0)
                    return -U if s * push > 0 else arb(0)
                val = abs(realized_sqrtN_G(M, d, N, "B", choose))
                n += 1
                for e in ("left", "right"):
                    fb[e] += bool(val > fbb[e])
                cb += bool(val > cbb)
    faults["one_end_only_box"] = {"npd": 50, "tests": n, "violations_left_end_only": fb["left"],
                                  "violations_right_end_only": fb["right"], "violations_correct": cb}
    print(f"[4] fault box evaluated at one end only (npd 50): corner values certainly above it: "
          f"left end {fb['left']} of {n}, right end {fb['right']} of {n}; correct enclosure: {cb}")
    out["faults"] = faults

    # 5. extreme cases
    ext = {}
    for v in ("A", "B"):
        ext[f"{v}_N1e4"] = max(c1.up(point_bound(M, d, 10**4, v)) for d in range(1, 10))
        ext[f"{v}_N1e19"] = max(c1.up(point_bound(M, d, 10**19, v)) for d in range(1, 10))
        ext[f"{v}_N1e19_minus"] = max(c1.up(point_bound(M, d, 10**19 * (1 - 2**-40), v)) for d in range(1, 10))
    # continuity across the 134 interior junctions, with exact Delta(N)
    worst = arb(0)
    for K in range(4, 19):
        for m in range(1, 10):
            N = (m + 1) * 10**K
            if N >= 10**19:
                continue
            Kr, mr = piece_of(N)
            DN = arb(counts[N]) - M.li(N)
            for d in range(1, 10):
                vals = []
                for (KK, mm) in ((K, m), (Kr, mr)):
                    IdL = M.I_d_left(d, KK, mm)
                    r = M.r_d(d, KK, mm, N, IdL)
                    c = (1 if M.growing(d, mm) else 0) - r
                    vals.append((M.A_range(d, KK, mm, "B") + c * DN - r * M.LI2) / (M.li(N) + DN))
                dd = (vals[0] - vals[1]).abs_upper()
                if dd > worst:
                    worst = dd
    ext["junction_continuity_max_diff"] = c1.up(worst)
    out["extremes"] = ext
    print(f"[5] extremes: A at 1e4 {ext['A_N1e4']:.4f}, at 1e19 {ext['A_N1e19']:.4f}; "
          f"B at 1e4 {ext['B_N1e4']:.4f}, at 1e19 {ext['B_N1e19']:.4f}; "
          f"junction continuity max |diff| {ext['junction_continuity_max_diff']:.2e}")

    # 6. one line of Buthe's proof of Lemma 3 (a = 10)
    li10 = arb(10).li()
    theta10 = arb(210).log()
    Apv = arb(4) - li10 + (10 - theta10) / arb(10).log()
    Aoff = arb(4) - (li10 - M.LI2) + (10 - theta10) / arb(10).log()
    out["buthe_lemma3_a10"] = {"principal_li": float(Apv.mid()), "offset_li": float(Aoff.mid())}
    print(f"[6] Buthe Lemma 3, a = 10: pi(10)-li(10)+(10-theta(10))/log 10 = {float(Apv.mid()):.4f} "
          f"(principal li); {float(Aoff.mid()):.4f} (li - li(2))")

    # 7. consequence for the band constant of cor:band below 1e19
    bm = json.load(open(band_p))
    model_up = {r["K"]: r["certified_upper"] for r in bm["rows"]}
    band = {}
    for v in ("A", "B"):
        rows = {}
        for K in range(14, 19):
            # K^2 |G_d(N)| <= K^2 * C_K / sqrt(N) <= K^2 * C_K / 10^(K/2) for N in [10^K, 10^(K+1)]
            arith = arb(K * K) * arb(perK4000[v][K]) / arb(10) ** (arb(K) / 2)
            tot = arb(model_up[K]) + arith
            rows[K] = {"model_part_deposited": model_up[K], "arith_part": c1.up(arith), "sum": c1.up(tot)}
        band[v] = {"rows": rows, "max_sum": max(r["sum"] for r in rows.values())}
    band["paper_arith_part_K14_via_0p27logN2"] = 0.27 * 196 * (14 * math.log(10))**2 / 10**7
    out["band_consequence"] = band
    print(f"[7] band constant on [1e14, 1e19]: model + arithmetic part <= {band['A']['max_sum']:.5f} (A), "
          f"{band['B']['max_sum']:.5f} (B); the paper's arithmetic part at K = 14 is "
          f"{band['paper_arith_part_K14_via_0p27logN2']:.5f}")

    # 8. the directions file's [P09] figures against statement A's point values
    pv = {K: max(c1.up(point_bound(M, d, 10**K, "A")) for d in range(1, 10)) for K in (5, 18)}
    allpv = max(max(c1.up(point_bound(M, d, m * 10**K, "A")) for d in range(1, 10))
                for K in range(4, 19) for m in range(1, 10))
    out["p09_comparison"] = {"A_point_K5": pv[5], "A_point_K18": pv[18], "A_point_max_135": allpv,
                             "directions_file_says": {"K5": 3.65, "K18": 3.09, "max_135": 4.12}}
    print(f"[8] statement A at decade cutoffs: K=5 {pv[5]:.3f}, K=18 {pv[18]:.3f}, max over 135 {allpv:.3f} "
          f"(directions file: 3.65, 3.09, 4.12)")

    out["seconds"] = time.time() - t0
    json.dump(out, open(out_p, "w"), indent=1, default=str)
    print(f"time {out['seconds']:.0f} s; wrote {out_p}")


if __name__ == "__main__":
    main()
