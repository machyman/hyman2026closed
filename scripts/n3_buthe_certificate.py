#!/usr/bin/env python3
"""
MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_1.py

Certified bound, with no hypothesis on the zeros, for
    sqrt(N) * max_d |G_d(N)|,   every real N in [1e4, 1e19],
where G_d(N) = pi_d(N)/pi(N) - I_d(N)/I(N) is the arithmetic part of
hyman2026closed (main l.578; notation table l.319-322).

Input theorem (read at source): J. Buthe, Math. Comp. 87 (2018) 1991-2009,
Theorem 2, eqs. (1.9) and (1.10), published version:
    li(x) - pi(x) <= sqrt(x)/log x * (1.95 + 3.9/log x + 19.5/log^2 x)   2 <= x <= 1e19
    li(x) - pi(x) > 0                                                   2 <= x <= 1e19
li is the principal value (so li(2) - pi(2) = 0.045 > 0, as (1.10) needs).

Two certified statements are computed.
  A ("Buthe only"): every digit-interval endpoint x > 1e4 and the cutoff N itself
     are controlled by (1.9)-(1.10) alone; endpoints x <= 1e4 use pi(x) from this
     script's own sieve. No deposited count is used.
  B ("exact boundaries"): every endpoint below N is a digit boundary m*10^k
     (k <= 18) whose pi is taken from the deposited file exact_counts.json;
     only Delta(N) = pi(N) - li(N) is controlled by (1.9)-(1.10).

Method. On each piece J = [m*10^K, (m+1)*10^K] the set of endpoints below N is
fixed, and (SI l.482-488)
    pi(N) G_d(N) = E + sum_j s_j Delta(x_j) + c(N) Delta(N) - r_d(N) li(2),
    pi(N) = li(N) + Delta(N),
with c = -r_d (digit d frozen on J) or 1 - r_d (digit d growing on J). For fixed
N this is linear in each Delta(x_j) and linear-fractional (positive denominator)
in Delta(N), so its extremes over the boxes Delta in [-U, 0] are at the corners.
Each piece is cut into geometric boxes in N; li, U, sqrt and r_d are monotone,
so their values at the two ends of a box enclose them on the box. Everything
is ball arithmetic (Arb via python-flint), so every reported bound is certified
(rigorous upper bound), apart from the correctness of the deposited counts in B
and of Buthe's computation.

Usage:
  python3 -I THIS.py EXACT_COUNTS.json OUT.json [--npd 2000] [--prec 256]
Environment used: Python 3.13.18, python-flint 0.9.0 (Arb), mpmath not needed.
No random numbers are used (no seed).
"""
import argparse
import json
import math
import sys
import time

from flint import arb, ctx

KMIN, KMAX = 4, 18          # pieces m*10^K .. (m+1)*10^K, K = 4..18 cover [1e4, 1e19]
SMALL = 10**4               # statement A: endpoints x <= SMALL use the own sieve


# ----------------------------------------------------------------------------
# Inputs
# ----------------------------------------------------------------------------
def buthe_U(x, scale=1):
    """Buthe (1.9) right-hand side, as a ball; x an arb > 1. scale is for planted faults."""
    L = x.log()
    return scale * x.sqrt() / L * (arb(195) / 100 + arb(39) / (10 * L) + arb(195) / (10 * L * L))


def sieve_pi_table(limit):
    """pi(n) for every integer 0..limit, by a plain sieve (independent of the deposit)."""
    is_p = bytearray([1]) * (limit + 1)
    is_p[0] = is_p[1] = 0
    for p in range(2, int(limit ** 0.5) + 1):
        if is_p[p]:
            is_p[p * p::p] = bytearray(len(range(p * p, limit + 1, p)))
    out, c = [0] * (limit + 1), 0
    for n in range(limit + 1):
        c += is_p[n]
        out[n] = c
    return out


class Model:
    """Holds counts, li cache and the decomposition for one choice of inputs."""

    def __init__(self, counts, prec=256, uscale=1, sign_fault=False, drop_partial=False):
        ctx.prec = prec
        self.counts = counts                      # dict int -> int, deposited
        self.small_pi = sieve_pi_table(10**5)     # own sieve
        self.uscale = uscale
        self.sign_fault = sign_fault              # planted fault: Delta in [0, U] instead of [-U, 0]
        self.drop_partial = drop_partial          # planted fault: treat the growing piece as frozen
        self._li = {}
        self._U = {}
        self.LI2 = arb(2).li()

    def li(self, x):
        v = self._li.get(x)
        if v is None:
            v = arb(x).li()
            self._li[x] = v
        return v

    def U(self, x):
        v = self._U.get(x)
        if v is None:
            v = buthe_U(arb(x), self.uscale)
            self._U[x] = v
        return v

    def delta_range(self, x):
        """Admissible range of Delta(x) = pi(x) - li(x) from Buthe (1.9)-(1.10)."""
        u = self.U(x)
        if self.sign_fault:
            return arb(0), u
        return -u, arb(0)

    def pi_exact(self, x, source):
        if source == "sieve":
            return self.small_pi[x]
        return self.counts[x]

    def Delta_exact(self, x, source):
        return arb(self.pi_exact(x, source)) - self.li(x)

    # --- the pieces ---------------------------------------------------------
    def growing(self, d, m):
        return m == d and not self.drop_partial

    def endpoints(self, d, K, m):
        """Signed endpoints below N for N in J=[m10^K,(m+1)10^K], excluding N itself.
        Returns list of (sign, x). For m == d the partial interval contributes
        -Delta(d 10^K) here and +Delta(N) through c."""
        pts = []
        for k in range(1, K):
            pts.append((+1, (d + 1) * 10**k))
            pts.append((-1, d * 10**k))
        if m > d:
            pts.append((+1, (d + 1) * 10**K))
            pts.append((-1, d * 10**K))
        elif self.growing(d, m):
            pts.append((-1, d * 10**K))
        return pts

    def X_d(self, d):
        isprime = 1 if d in (2, 3, 5, 7) else 0
        lo = max(d, 2)
        return arb(isprime) - (self.li(d + 1) - self.li(lo))

    def I_d_left(self, d, K, m):
        """I_d(L) at L = m 10^K, exactly as an integral of 1/log t (ball)."""
        s = self.li(d + 1) - self.li(max(d, 2))
        for k in range(1, K):
            s += self.li((d + 1) * 10**k) - self.li(d * 10**k)
        if m > d:
            s += self.li((d + 1) * 10**K) - self.li(d * 10**K)
        return s

    def A_range(self, d, K, m, variant):
        """Range (ball) of E + sum_j s_j Delta(x_j), i.e. pi G + r li2 - c Delta(N)."""
        base = self.X_d(d)
        lo_extra, hi_extra = arb(0), arb(0)
        for s, x in self.endpoints(d, K, m):
            if variant == "B" or x <= SMALL:
                src = "sieve" if (variant == "A") else "deposit"
                base += s * self.Delta_exact(x, src)
            else:
                dlo, dhi = self.delta_range(x)
                # s*Delta ranges over [s*dlo, s*dhi] (s=+1) or [-dhi, -dlo] (s=-1)
                if s > 0:
                    lo_extra += dlo
                    hi_extra += dhi
                else:
                    lo_extra -= dhi
                    hi_extra -= dlo
        return (base + lo_extra).union(base + hi_extra)

    def r_d(self, d, K, m, N, IdL):
        """li-model r_d(N) on piece J (frozen or growing), N an exact float/int."""
        IN = self.li(N) - self.LI2
        if self.growing(d, m):
            return (IdL + self.li(N) - self.li(m * 10**K)) / IN
        return IdL / IN

    def box_bound(self, d, K, m, N1, N2, Arng, IdL):
        """Certified upper bound of sqrt(N)|G_d(N)| over N in [N1, N2] subset J."""
        r = self.r_d(d, K, m, N1, IdL).union(self.r_d(d, K, m, N2, IdL))
        c = (1 if self.growing(d, m) else 0) - r
        A = Arng - r * self.LI2
        Lb = self.li(N1).union(self.li(N2))
        dlo1, dhi1 = self.delta_range(N1)
        dlo2, dhi2 = self.delta_range(N2)
        # Delta(N) ranges over [dlo(N), dhi(N)]; dlo, dhi monotone in N on [1e4, 1e19]
        Dlo = dlo1.union(dlo2)
        Dhi = dhi1.union(dhi2)
        den_lo = Lb + Dlo
        den_hi = Lb + Dhi
        if not (den_lo > 0 and den_hi > 0):
            raise RuntimeError("denominator not certified positive")
        g_a = (A + c * Dlo) / den_lo
        g_b = (A + c * Dhi) / den_hi
        g = max(g_a.abs_upper(), g_b.abs_upper())
        return arb(N2).sqrt().upper() * g

    def pieces(self):
        for K in range(KMIN, KMAX + 1):
            for m in range(1, 10):
                yield K, m, m * 10**K, (m + 1) * 10**K

    @staticmethod
    def box_edges(L, R, npd):
        n = max(1, math.ceil(npd * math.log10(R / L)))
        ratio = (R / L) ** (1.0 / n)
        edges = [L] + [L * ratio**i for i in range(1, n)] + [R]
        for a, b in zip(edges, edges[1:]):
            assert a < b
        return edges


# ----------------------------------------------------------------------------
# Exact G_d at points where pi(N) is known (direct definition, no decomposition)
# ----------------------------------------------------------------------------
def pi_d_direct(counts, small_pi, d, N):
    """pi_d(N) for a digit boundary or tabulated N, from counts at digit boundaries."""
    def P(x):
        return small_pi[x] if x <= 10**5 else counts[x]
    s = 1 if d in (2, 3, 5, 7) else 0
    K = len(str(N)) - 1
    for k in range(1, K + 1):
        a, b = d * 10**k, (d + 1) * 10**k
        if a >= N:
            break
        s += P(min(b, N)) - P(a)
    return s


def I_d_direct(li, d, N):
    """I_d(N) = integral of 1/log t over t in [2,N] with leading digit d."""
    s = arb(0)
    lo, hi = max(d, 2), d + 1
    if hi > lo:
        s += li(min(hi, N)) - li(lo) if N > lo else arb(0)
    K = len(str(int(N))) - 1
    for k in range(1, K + 1):
        a, b = d * 10**k, (d + 1) * 10**k
        if a >= N:
            break
        s += li(min(b, N)) - li(a)
    return s


def G_exact(model, d, N, pi_N, pi_dN):
    I_dN = I_d_direct(model.li, d, N)
    I_N = model.li(N) - model.LI2
    return arb(pi_dN) / arb(pi_N) - I_dN / I_N


# ----------------------------------------------------------------------------
def certify(model, npd, variants=("A", "B"), log=print):
    res = {v: {"max": arb(0), "arg": None, "per_K": {}, "per_d": {}, "per_piece": {}} for v in variants}
    nboxes = 0
    for K, m, L, R in model.pieces():
        edges = model.box_edges(L, R, npd)
        for d in range(1, 10):
            IdL = model.I_d_left(d, K, m)
            for v in variants:
                Arng = model.A_range(d, K, m, v)
                best, barg = arb(0), None
                for N1, N2 in zip(edges, edges[1:]):
                    b = model.box_bound(d, K, m, N1, N2, Arng, IdL)
                    if b > best or barg is None:
                        best, barg = b, (N1, N2)
                R_ = res[v]
                key = f"{K}:{m}:{d}"
                R_["per_piece"][key] = [float(best), barg[0], barg[1]]
                if best > R_["max"]:
                    R_["max"], R_["arg"] = best, (d, K, m, barg[0], barg[1])
                if best > R_["per_K"].get(K, arb(0)):
                    R_["per_K"][K] = best
                if best > R_["per_d"].get(d, arb(0)):
                    R_["per_d"][d] = best
        nboxes += len(edges) - 1
    return res, nboxes


def up(x):
    """A Python float >= the arb x (certified)."""
    f = float(x.abs_upper())
    while not (arb(f) >= x.abs_upper()):
        f = math.nextafter(f, math.inf)
    return f


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("exact_counts")
    ap.add_argument("out")
    ap.add_argument("--offgrid", default=None)
    ap.add_argument("--npd", type=int, default=2000, help="boxes per decade")
    ap.add_argument("--prec", type=int, default=256)
    a = ap.parse_args(argv)
    t0 = time.time()
    counts = {int(k): int(v) for k, v in json.load(open(a.exact_counts))["pi"].items()}
    model = Model(counts, a.prec)
    out = {"inputs": {"exact_counts": a.exact_counts, "npd": a.npd, "prec_bits": a.prec,
                      "buthe": "Math. Comp. 87 (2018), Thm 2, (1.9)-(1.10), published version"}}

    # 0. the deposit agrees with the own sieve where both exist
    mism = [x for x in counts if x <= 10**5 and counts[x] != model.small_pi[x]]
    out["deposit_vs_own_sieve_mismatches_le_1e5"] = mism
    print(f"deposit vs own sieve (x <= 1e5): {len(mism)} mismatches")

    # 1. data check of Buthe's theorem at every deposited count x >= 2
    ratios, positive = [], True
    for x in sorted(counts):
        if x < 2:
            continue
        gap = model.li(x) - counts[x]            # li - pi
        if not (gap > 0):
            positive = False
        ratios.append((x, gap / model.U(x)))
    rmax = max(ratios, key=lambda t: float(t[1]))
    out["buthe_data_check"] = {"n_points": len(ratios), "li_minus_pi_positive_everywhere": positive,
                               "max_ratio_to_U": up(rmax[1]), "at_x": rmax[0]}
    print(f"Buthe data check: {len(ratios)} points, li-pi>0 everywhere: {positive}, "
          f"max (li-pi)/U = {float(rmax[1]):.4f} at x = {rmax[0]:.3g}")

    # 2. identity check at points with known pi(N): decomposition == definition
    pts = [m * 10**K for K in range(KMIN, KMAX + 1) for m in range(1, 10)]
    extra = {}
    if a.offgrid:
        extra = {int(k): int(v) for k, v in json.load(open(a.offgrid))["pi"].items()}
    exact_rows = []
    worst_id = arb(0)
    allpi = dict(counts)
    allpi.update(extra)
    for N in sorted(set(pts) | {x for x in extra if x >= 10**4}):
        K = len(str(N)) - 1
        m = N // 10**K
        piN = allpi[N]
        DN = arb(piN) - model.li(N)
        for d in range(1, 10):
            pidN = pi_d_direct(allpi, model.small_pi, d, N) if N in counts else None
            if pidN is None:
                # off-grid: pi_d(N) = pi_d(L) + [m==d](pi(N) - pi(L)), L = m 10^K
                L = m * 10**K
                pidN = pi_d_direct(counts, model.small_pi, d, L) + (piN - counts[L] if m == d else 0)
            g = G_exact(model, d, N, piN, pidN)
            IdL = model.I_d_left(d, K, m)
            r = model.r_d(d, K, m, N, IdL)
            c = (1 if model.growing(d, m) else 0) - r
            gB = (model.A_range(d, K, m, "B") + c * DN - r * model.LI2) / (model.li(N) + DN)
            diff = (g - gB).abs_upper()
            if diff > worst_id:
                worst_id = diff
            exact_rows.append({"N": N, "d": d, "sqrtN_G": float(arb(N).sqrt() * g),
                               "offgrid": N not in counts})
    out["identity_check_max_abs_diff"] = up(worst_id)
    print(f"identity check (decomposition vs definition) at {len(exact_rows)//9} cutoffs: "
          f"max |diff| <= {up(worst_id):.3e}")
    grid_rows = [r for r in exact_rows if not r["offgrid"]]
    out["exact_sqrtN_G_max_at_135_boundaries"] = max(abs(r["sqrtN_G"]) for r in grid_rows)
    out["exact_sqrtN_G_max_at_offgrid"] = max([abs(r["sqrtN_G"]) for r in exact_rows if r["offgrid"]] or [0])
    dec = {}
    for r in grid_rows:
        K = len(str(r["N"])) - 1
        if r["N"] == 10**K:
            dec[K] = max(dec.get(K, 0), abs(r["sqrtN_G"]))
    out["exact_sqrtN_maxG_decades"] = dec
    print(f"exact sqrt(N)|G| max: boundaries {out['exact_sqrtN_G_max_at_135_boundaries']:.4f}, "
          f"off-grid {out['exact_sqrtN_G_max_at_offgrid']:.4f}; decades "
          f"{min(dec.values()):.4f}..{max(dec.values()):.4f}")

    # 3. point values of statement A at the 135 boundaries (Delta(N) also by Buthe)
    ptA = {}
    for N in pts:
        K = len(str(N)) - 1
        m = N // 10**K
        mx = arb(0)
        for d in range(1, 10):
            b = model.box_bound(d, K, m, N, N, model.A_range(d, K, m, "A"), model.I_d_left(d, K, m))
            if b > mx:
                mx = b
        ptA[N] = up(mx)
    out["A_point_bound_at_boundaries"] = {str(k): v for k, v in ptA.items()}
    out["A_point_bound_max_over_135"] = max(ptA.values())
    out["A_point_bound_decades"] = {K: ptA[10**K] for K in range(KMIN, KMAX + 1)}
    print(f"A at the 135 boundaries (point values): max {max(ptA.values()):.4f}; "
          f"decades K=5: {ptA[10**5]:.4f}, K=18: {ptA[10**18]:.4f}")

    # 4. the certificate over all real N
    res, nb = certify(model, a.npd)
    for v in ("A", "B"):
        R_ = res[v]
        d, K, m, N1, N2 = R_["arg"]
        out[f"cert_{v}"] = {
            "C_upper": up(R_["max"]),
            "attained_in_box": {"d": d, "K": K, "m": m, "N1": N1, "N2": N2},
            "per_K": {K_: up(x) for K_, x in sorted(R_["per_K"].items())},
            "per_d": {d_: up(x) for d_, x in sorted(R_["per_d"].items())},
            "per_piece": R_["per_piece"],
        }
        print(f"[{v}] sup over [1e4,1e19] of sqrt(N) max_d |G_d| <= {up(R_['max']):.5f}  "
              f"(box d={d}, N in [{N1:.6g}, {N2:.6g}])")
        print(f"    per K: " + ", ".join(f"{K_}:{up(x):.3f}" for K_, x in sorted(R_['per_K'].items())))
        print(f"    per d: " + ", ".join(f"{d_}:{up(x):.3f}" for d_, x in sorted(R_['per_d'].items())))
    out["n_boxes_per_digit"] = nb
    # Theorem 3.1(ii) bound for comparison
    out["thm31ii_0p27_logN2"] = {K: 0.27 * (K * math.log(10))**2 for K in range(KMIN, KMAX + 2)}
    out["seconds"] = time.time() - t0
    json.dump(out, open(a.out, "w"), indent=1, default=str)
    print(f"boxes per digit: {nb}; time {out['seconds']:.1f} s; wrote {a.out}")


if __name__ == "__main__":
    main()
