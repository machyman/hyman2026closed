#!/usr/bin/env python3
"""Interval certificate for the model part of the certified two-scale band (S66, P4; main l.735 open question).

Source:        J. M. Hyman, Leading Digits of Primes: Closed Forms to All Orders, Divergence and the
               Riemann Hypothesis (hyman2026closed), manuscript.
Source version: v1_42_0 (main and SI), build 2026-12-18; implements Corollary 3.4 [cor:band]
Equations implemented: Theorem 2.1 [thm:prime_main], Eqs. (3)-(4) [eq:Pd, eq:Phi_d];
                       Theorem 2.4 [thm:all_orders], Eq. (7) [eq:recursion] (definitions of m_{d,j},
                       nu_{d,j}, S_r, a_{d,n}); ESM Section A8 [SI:sec:esm_all_orders], Steps 2-4 of the proof.

What it proves (for every integer K >= KMIN = 14 and every eta in [1, 10), digit d = 1..9):
    K^2 |r_d(eta 10^K) - F_d(eta) - Phi_d(eta)/K|  <=  B(K),
with r_d = I_d/I the li-model of the main paper. The bound B(K) is certified per integer K for
KMIN <= K <= KIND and on bands K >= K_a beyond, so it holds for every K >= 14. The enclosures of
the tails hold for every K >= 1 (at K = 1 the sums they bound are 3.855 < 3.9 and 2.149 < 2.15, and both decrease in K);
the monotonicity in K is used only for the bands.

Method. Put u = 1/(K ln 10). For k = K - i (i = 1..K-1), 1/(k ln10 + log s) = u/(1 - x),
x = u(i ln10 - log s) in [0, i/K]; for the partial decade (i = 0), x = -u log s in [-u ln10, 0]. With
1/(1-x) = 1 + x + x^2 + x^3/(1-x),
    n_d := (I_d(N)/10^K)/u = alpha_d + u beta_d + u^2 gamma_d + E_d,
where alpha_d = L a_{d,1}, beta_d = L^2 a_{d,2}, gamma_d = L^3 a_{d,3} (L = ln 10, a_{d,n} of Eq. (7) [eq:recursion])
and E_d collects the cubic remainders, the decades i >= K (absent from the finite sum) and the decade
[2, 10). Summing over d gives n = alpha + u beta + u^2 gamma + E with alpha = eta. Then exactly
    K^2 e_d = [X_d + u(Ebar_d - B_d gamma/alpha) - u^2 B_d E3/alpha] / (L^2 n),
with F_d = alpha_d/alpha, B_d = beta_d - F_d beta, X_d = gamma_d - F_d gamma - B_d beta/alpha,
E3 = E/u^3, Ebar_d = (E_d - F_d E)/u^3. X_d/(L^2 alpha) = C_{d,2}(eta) of Eq. (7) [eq:recursion].
In the paper's notation (H_d = E_d/(u^3 L^4), H = sum_d H_d, T_n of Theorem 2.4) the same identity reads
    K^2 (r_d - F_d - Phi_d/K) = [C_{d,2} T_1 + (H_d - F_d H - Phi_d T_3)/K - Phi_d H/K^2]
                                / (T_1 + T_2/K + T_3/K^2 + H/K^3),
which is the form printed in the ESM.
Rigorous enclosures of E_d/u^3:
    cubic part, i >= 1:  [sum_{i<K} w_i P_d(i), sum_{i<K} w_i P_d(i) K/(K-i)],  w_i = 10^-i,
                         P_d(i) = int_d^{d+1} (i L - log s)^3 ds  (0 <= x <= i/K);
    cubic part, i = 0:   -nu_{d,3}(eta) [1 - 1/K, 1];
    tails:               decades i >= K:  -[0, 3.9 10^-K (K L)^3];  decade [2,10): [0, (K L)^4 10^-K / ln 2].
For a band K >= K_a every K-dependent enclosure is monotone in K (checked in the script), so the
values at K_a with u in [0, 1/(K_a L)] cover the whole band.
Everything is evaluated in arb ball arithmetic (python-flint), over eta-boxes on each piece
[m, m+1]; nu_{d,j} uses the monotone antiderivative at the box ends. Boxes whose bound exceeds the
target are bisected (to width 1e-7) before the target is declared failed.

--plant FAULT, controls that must be caught:
    drop_cubic : drop the i >= 1 cubic remainder from E_d (used by band_check.py: the enclosure then
                 misses the directly computed value at the sample points);
    shift_phi  : add 0.002 to Phi_1 (the fixed target 0.06 then fails at K = 19, the only case run; at K = 14 the
                 shift, 0.028, is too small to break 0.06).

Author:  James M. Hyman, Department of Mathematics, Tulane University, mhyman@tulane.edu
Date:    2026-12-20   Version v1_2_0 (A7: outward-rounded decisions; v1_1_0 2026-12-18 KMIN 19 -> 14, R-66.2)
Usage:   python3 band_model_certificate.py OUT.json [--nbox 360] [--kind 300] [--kmin 14] [--plant FAULT]
         (about 2 minutes; KIND = 300 certifies each K = 14..300, then bands K >= 301, 401, 601, 1001, 2001, 5001, 10001)
"""
import json
import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

ctx.prec = 160

# ── Constants  (Theorem 2.4 [thm:all_orders]: m_{d,j}, S_r) ───────────────────────────────
L = arb(10).log()
LN2 = arb(2).log()


def frac(q):
    return arb(q.numerator) / arb(q.denominator)


def S_exact(r):
    """S_r = sum_{i>=1} i^r 10^-i, exact rational for r <= 3 (x = 1/10)."""
    x = Fraction(1, 10)
    forms = {0: x / (1 - x), 1: x / (1 - x) ** 2, 2: x * (1 + x) / (1 - x) ** 3,
             3: x * (1 + 4 * x + x * x) / (1 - x) ** 4}
    return forms[r]


S = [frac(S_exact(r)) for r in range(4)]
assert S_exact(2) == Fraction(110, 729)           # Theorem 2.4: S_2 = 110/729


def fact(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def antider(j, s):
    """int (log s)^j ds = s sum_{i<=j} (-1)^{j-i} j!/i! (log s)^i  (increasing in s on s >= 1)."""
    ls = s.log()
    return s * sum(((-1) ** (j - i) * arb(fact(j)) / arb(fact(i)) * ls ** i for i in range(j + 1)), arb(0))


M = {d: [antider(j, arb(d + 1)) - antider(j, arb(d)) for j in range(4)] for d in range(1, 10)}


def binom3(l):
    return (1, 3, 3, 1)[l]


def P(d, i):
    """P_d(i) = int_d^{d+1} (i L - log s)^3 ds >= 0 for i >= 1."""
    iL = arb(i) * L
    return sum((binom3(l) * iL ** (3 - l) * (-1) ** l * M[d][l] for l in range(4)), arb(0))


P3 = {d: sum((binom3(l) * L ** (3 - l) * S[3 - l] * (-1) ** l * M[d][l] for l in range(4)), arb(0))
      for d in range(1, 10)}                       # sum_{i>=1} w_i P_d(i)


def hull(a, b):
    return a.union(b)


def upper(x):
    """A float >= every point of the ball x (A7: outward rounding, not float(mid + rad))."""
    u = x.upper()
    f = float(u)
    while not (arb(f) >= u):
        f = math.nextafter(f, math.inf)
    return f


def lower(x):
    """A float <= every point of the ball x."""
    v = x.lower()
    f = float(v)
    while not (arb(f) <= v):
        f = math.nextafter(f, -math.inf)
    return f


def dec(t):
    """The decimal target t as an Arb ball (a float target such as 0.0524 means the decimal 0.0524)."""
    return arb(f"{t:.10g}")


# ── K-dependent enclosures of E_d/u^3 apart from nu_{d,3}  ──────────────────────────────────
def excess(d, K):
    """sum_{i=1}^{K-1} w_i P_d(i) i/(K-i)  (the K/(K-i) - 1 part of the cubic remainder)."""
    return sum((arb(10) ** (-i) * P(d, i) * i / (K - i) for i in range(1, K)), arb(0))


def kcase(Ka, exact):
    """Enclosures for one integer K (exact=True) or for the band K >= Ka (exact=False)."""
    KL = arb(Ka) * L
    t3 = arb("2.15") * L ** 3 * arb(Ka) ** 3 * arb(10) ** (-Ka)   # decades i >= K, cubic part
    zt = arb("3.9") * arb(10) ** (-Ka) * KL ** 3                    # decades i >= K, (1+x+x^2) part
    ct = KL ** 4 * arb(10) ** (-Ka) / LN2                           # decade [2,10)
    tails = hull(-(t3 + zt), ct)
    cub = {}
    for d in range(1, 10):
        if exact:
            fin = sum((arb(10) ** (-i) * P(d, i) for i in range(1, Ka)), arb(0))
            cub[d] = hull(fin, fin + excess(d, Ka)) + tails
        else:
            cub[d] = hull(P3[d], P3[d] + excess(d, Ka)) + tails
    if exact:
        u = 1 / (arb(Ka) * L)
        invK = arb(1) / Ka
    else:
        u = hull(arb(0), 1 / (arb(Ka) * L))
        invK = hull(arb(0), arb(1) / Ka)
    return {"u": u, "invK": invK, "cub": cub, "nu3fac": hull(1 - invK, arb(1))}


def band_monotone_check(Ka):
    """Each K-dependent enclosure used for the band K >= Ka is nonincreasing in K for K >= Ka.
    excess(K): consecutive difference -sum a_i i/((K-i)(K+1-i)) + a_K, a_i = w_i P_d(i) i; it is < 0
    when a_K (K-1) K <= a_1, and 10^-K K^2 (K+1)(K-1)(K L)^3 >= a_K(K+1)K(K-1) decreases for K >= 19.
    The tails are of the form K^a 10^-K with a <= 4, decreasing for K >= 2."""
    ok = True
    for d in range(1, 10):
        a1 = arb("0.1") * P(d, 1)
        lhs = arb(10) ** (-Ka) * arb(Ka) ** 2 * (Ka + 1) * (Ka - 1) * (arb(Ka) * L) ** 3
        ok = ok and bool(lhs < a1)
    return ok


# ── Box evaluation  (Theorem 2.1 [thm:prime_main]; Eq. (7) [eq:recursion]) ────────────────
def nu_box(d, m, lo, hi, j):
    if d < m:
        return M[d][j]
    if d > m:
        return arb(0)
    base = antider(j, arb(m))
    return hull(antider(j, lo) - base, antider(j, hi) - base)


def eval_box(m, lo, hi, kc, plant=None):
    """Return {d: enclosure of K^2 e_d} on eta in [lo, hi] (inside the piece [m, m+1])."""
    eta = hull(lo, hi)
    g = {d: nu_box(d, m, lo, hi, 0) for d in range(1, 10)}
    n1 = {d: nu_box(d, m, lo, hi, 1) for d in range(1, 10)}
    n2 = {d: nu_box(d, m, lo, hi, 2) for d in range(1, 10)}
    n3 = {d: nu_box(d, m, lo, hi, 3) for d in range(1, 10)}
    al = {d: S[0] + g[d] for d in range(1, 10)}
    be = {d: L * S[1] - S[0] * M[d][1] - n1[d] for d in range(1, 10)}
    ga = {d: L ** 2 * S[2] - 2 * L * S[1] * M[d][1] + S[0] * M[d][2] + n2[d] for d in range(1, 10)}
    u, invK = kc["u"], kc["invK"]
    e3 = {}
    for d in range(1, 10):
        cub = kc["cub"][d]
        if plant == "drop_cubic":
            cub = arb(0)
        e3[d] = cub - n3[d] * kc["nu3fac"]
    A = eta                                           # alpha = sum_d alpha_d = eta
    B = sum(be.values(), arb(0))
    G = sum(ga.values(), arb(0))
    E3 = sum(e3.values(), arb(0))
    n = A + u * B + u ** 2 * G + u ** 3 * E3
    out = {}
    for d in range(1, 10):
        F = al[d] / A
        Bd = be[d] - F * B
        Xd = ga[d] - F * G - Bd * B / A
        others = E3 - e3[d]
        Ebar = e3[d] * (1 - F) - F * others
        out[d] = (Xd + u * (Ebar - Bd * G / A) - u ** 2 * Bd * E3 / A) / (L ** 2 * n)
        if plant == "shift_phi" and d == 1:           # Phi_1 + 0.002 changes K^2 e_1 by -0.002 K
            out[d] = out[d] - arb("0.002") / (u * L)
    return out


def certify(kc, target, nbox, plant=None, min_width=1e-7):
    """Check |K^2 e_d| <= target on [1,10) for every d; bisect boxes that fail. Returns (ok, worst, nboxes)."""
    worst, count, ok = 0.0, 0, True
    for m in range(1, 10):
        stack = []
        for b in range(nbox):
            stack.append((arb(m) + arb(b) / nbox, arb(m) + arb(b + 1) / nbox))
        while stack:
            lo, hi = stack.pop()
            vals = eval_box(m, lo, hi, kc, plant)
            count += 1
            w = max(upper(abs(v)) for v in vals.values())
            if all(abs(v) <= dec(target) for v in vals.values()):
                worst = max(worst, w)
                continue
            mid = (lo + hi) / 2
            mid = arb(mid.mid())
            pv = eval_box(m, mid, mid, kc, plant)
            if float((hi - lo).mid()) < min_width or max(upper(abs(v)) for v in pv.values()) > target:
                return False, max(worst, w), count     # fails at a point (or at the width floor): stop
            count += 1
            stack.extend([(lo, mid), (mid, hi)])
    return ok, worst, count


def point_sup(kc, nbox, plant=None):
    """Largest |K^2 e_d| at the box midpoints: the estimate from which the target is set."""
    best = 0.0
    for m in range(1, 10):
        for b in range(nbox):
            x = arb(m) + (arb(b) + arb("0.5")) / nbox
            vals = eval_box(m, x, x, kc, plant)
            best = max(best, max(upper(abs(v)) for v in vals.values()))
        x = arb(m)
        vals = eval_box(m, x, x, kc, plant)
        best = max(best, max(upper(abs(v)) for v in vals.values()))
    return best


def main() -> int:
    args = sys.argv[1:]
    out = args[0]
    nbox = int(args[args.index("--nbox") + 1]) if "--nbox" in args else 360
    kind = int(args[args.index("--kind") + 1]) if "--kind" in args else 300
    kmin = int(args[args.index("--kmin") + 1]) if "--kmin" in args else 14
    plant = args[args.index("--plant") + 1] if "--plant" in args else None
    slack = 0.0002
    cases = [(K, True) for K in range(19 if plant == "shift_phi" else kmin, kind + 1)]
    bands = [kind + 1, 401, 601, 1001, 2001, 5001, 10001]
    cases += [(Ka, False) for Ka in sorted(set(b for b in bands if b > kind))]
    t0 = time.time()
    rows, all_ok = [], True
    fixed_target = 0.06 if plant == "shift_phi" else None
    for Ka, exact in cases:
        if not exact and not band_monotone_check(Ka):
            all_ok = False
            rows.append({"K": f">={Ka}", "ok": False, "reason": "band monotonicity check failed"})
            continue
        kc = kcase(Ka, exact)
        est = point_sup(kc, 90, plant)
        target = fixed_target if fixed_target else math.ceil((est + slack) * 1e4) / 1e4
        ok, worst, count = certify(kc, target, nbox, plant)
        all_ok = all_ok and ok
        rows.append({"K": Ka if exact else f">={Ka}", "point_sup": est, "target": target,
                     "certified_upper": worst, "ok": ok, "boxes": count})
        print(f"K {'' if exact else '>='}{Ka}: point sup {est:.6f}, target {target}, "
              f"certified max {worst:.6f}, ok={ok}, boxes {count}, {time.time() - t0:.0f} s", flush=True)
        if plant == "shift_phi" and Ka == 19:
            break
    bound = max(r["target"] for r in rows if "target" in r)
    res = {"script": "band_model_certificate.py v1_2_0 (A7 outward rounding)", "arb_prec_bits": ctx.prec, "nbox": nbox,
           "kmin": kmin, "plant": plant, "all_ok": all_ok, "B_max_over_K": bound, "rows": rows,
           "seconds": round(time.time() - t0, 1)}
    json.dump(res, open(out, "w"), indent=1)
    print(f"plant={plant} certified={all_ok}; sup over K >= {kmin} of the certified bound = {bound}")
    if plant == "shift_phi":
        return 0 if not all_ok else 1
    return 0 if all_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
