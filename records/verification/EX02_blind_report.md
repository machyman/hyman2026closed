<!-- Provenance: blind reconstructor sub-agent (general-purpose, same model family as the writer; fresh context; packet EX02_blind_packet.md only; no project files). Returned 2026-12-03, about 7 minutes, 8 tool calls. Saved verbatim by the main session. Verification rung: 2 (independently checked, same family). -->

# EX-02 blind report: decade-endpoint divergence for log-periodic weights

I worked only from the packet. Scripts are in `/home/claude/ex02_blind/`: `coeffs.py` (two independent coefficient routes), `checks.py` (the moment constant, a closed form, a direct check against ρ_f) and `second_order.py` (the 1/n² term out to n = 160). Everything ran in mpmath at 40 to 120 digits.

**Verdict: all four claims hold.** Claim 2's moment bound holds with room to spare. The proof splits by n: for n ≥ 2 it uses Fourier/Poisson summation; for n = 0, 1 I computed the error exactly (a plain Fourier bound fails at n = 1). Claims 2 and 3 merge into one statement, sharpened below.

## 0. A reformulation used throughout

Put μ_n = E g(Γ_n) = M_n/n!, where M_n = ∫_0^∞ g(u) uⁿ e^{-u} du, and δ_n = μ_n − L_f.

- Multiply the packet recursion by ℓ^{n+1} and use t_j = c^{(j)}ℓ^j/j!. It becomes **Σ_{j=0}^n t_j / C(n,j) = μ_n** for n ≥ 0.
- Write ‖f‖ for ess sup|f|. Then |μ_n| ≤ ‖f‖.
- g is ℓ-periodic: g(u) = f(e^{iℓ−u}) on each period. Its period mean is (1/ℓ)∫_0^ℓ f(e^{ℓ−v}) dv = (1/ℓ)∫_1^{10} f(s) ds/s = L_f.

## 1. Claims

### Claim 1 (Gamma moments): proved

The coefficient a_{f,n} is the K^{−n} coefficient of Σ_{i≥1} 10^{−i} ∫_1^{10} f(s) ds/(Kℓ − iℓ + ln s), with i = K − k.

Expand 1/(Kℓ − u) with u = iℓ − ln s. The K^{−(n+1)} coefficient is ℓ^{−n−1} Σ_i 10^{−i} ∫ f(s)(iℓ − ln s)ⁿ ds. Binomial expansion gives the packet's formula for a_{f,n+1}.

Now substitute s = e^{iℓ−u} on u ∈ ((i−1)ℓ, iℓ]. Then 10^{−i} ds = −e^{−u} du, so
Σ_i 10^{−i} ∫ f(s)(iℓ − ln s)ⁿ ds = Σ_i ∫_{(i−1)ℓ}^{iℓ} g(u) uⁿ e^{−u} du = M_n.

Swapping sum and integral is justified by Σ_i ∫|g| uⁿ e^{−u} ≤ ‖f‖ n!. Hence **a_{f,n+1} = ℓ^{−n−1} M_n.**

For c^{(0)}: T_1 = 1/ℓ and a_{f,1} = M_0/ℓ, so c^{(0)} = M_0 = Σ_i 10^{−i} ∫_1^{10} f = (1/9)∫f = A_f.

The f ≡ 1 case gives M_n = n!, so a_{1,n+1} = T_{n+1}. This is consistent with the packet.

**Minor caveat on the input.** The packet's parenthetical formula includes k = 0, whose integrand f(s)/ln s is not integrable at s = 1 when f(1) ≠ 0. The true integral starts at t = 2. The correction is O(10^{−K}·K) and does not affect the 1/K expansion. The same holds for the region u near Kℓ, where expanding 1/(Kℓ − u) fails.

### Claim 2 (leading asymptotic): proved

**The moment bound.** The exact worst case is R_n = ∫_0^ℓ |w_n(v) − 1/ℓ| dv, where w_n(v) = Σ_{i≥0} p_n(v + iℓ) and p_n is the Γ(n+1) density. That is:
- sup over ‖f‖ ≤ 1 of |μ_n − L_f| equals R_n;
- the sup is attained by f = sign(w_n − 1/ℓ) transported to [1,10).

Constants: a = 2π/ℓ = 2.728752, r_k = (1 + a²k²)^{−1/2}, r_1 = 0.344090049, q = (1 + 1/a²)^{1/2} = 1.0650346.

**For n ≥ 1:**
- Poisson summation gives w_n(v) − 1/ℓ = (1/ℓ) Σ_{k≠0} (1 + iak)^{−(n+1)} e^{iakv}. The series converges absolutely, and w_n is continuous with bounded variation.
- The k = ±1 pair contributes exactly (4/π) r_1^{n+1} to the L¹ norm.
- The other terms contribute at most 2Σ_{k≥2} r_k^{n+1}, and r_k/r_1 ≤ q/k.
- So R_n ≤ r_1^{n+1} [4/π + 2q^{n+1}(ζ(n+1) − 1)].

The bracket equals 2.736 at n = 1, 1.7614 at n = 2 and 1.4851 at n = 3, and it decreases after that. So R_n ≤ 2·0.3442^{n+1} is rigorous for n ≥ 2. At n = 1 this route is not enough.

**n = 0 and n = 1, computed exactly** (w_0 = (10/9)e^{−v}; w_1 = e^{−v}(10v/9 + 10ℓ/81)):
- R_0 = 0.537687, against the bound 0.6884.
- R_1 = 0.153941, against 0.236947.

The claimed bound therefore holds for every n ≥ 0. Numerically, R_n/(2·0.3442^{n+1}) lies in [0.628, 0.781] for n ≤ 40, and R_n/((4/π) r_1^{n+1}) → 1.

**The t_n asymptotic.** Since t_0 = A_f, the recursion reads t_n = τ + δ_n − Σ_{j=1}^{n−1} t_j/C(n,j).

Let s_n = Σ_{j=1}^{n−1} 1/C(n,j). Then s_n ≤ 2/3 for all n, and s_n = 2/n + O(n^{−2}).

1. **Boundedness.** |μ_n − t_0| ≤ 2‖f‖ and B_1 ≤ 2‖f‖, so by induction |t_n| ≤ 6‖f‖ for all n.
2. **First approximation.** Hence t_n = τ + O(1/n).
3. **Splitting the sum.** Separate the j = 1 and j = n−1 terms from the middle. The middle obeys Σ_{j=2}^{n−2} 1/C(n,j) ≤ 10/((n−1)(n−2)) for n ≥ 5.
4. **Result.** Insert t_{n−1} = τ + O(1/n) and δ_n = O(r_1^n):
   t_n = τ − (t_1 + τ)/n + O(n^{−2}).
   Here t_1 = ℓc^{(1)} = μ_1 − A_f. ∎

Note that this step only needs δ_n = O(n^{−2}); the 0.3442 constant is not used.

### Claim 3 (degenerate case): proved

**Existence of j.** Suppose c^{(k)} = 0 for all k ≥ 1. Then μ_n = A_f for all n, so ∫(g − A_f) uⁿ e^{−u} du = 0 for all n. Polynomials are dense in L²(e^{−u}du) (Laguerre completeness), so g = A_f a.e. Because u ↦ s is a diffeomorphism on each period, f = A_f a.e. This contradicts the hypothesis.

**Identifying j.** With τ = 0 we have t_0 = L. The recursion then gives t_i = δ_i up to the first nonzero term. So j is the least k ≥ 1 with μ_k ≠ L_f, and t_j = δ_j.

**The asymptotic.** For n > j, put v_n = t_n·C(n,j). Use the identity C(n,i)C(i,j) = C(n,j)C(n−j, i−j). With N = n − j and V_N = v_{N+j}:

V_N = −t_j + ε_N − Σ_{m=1}^{N−1} V_m/C(N,m), where ε_N = C(N+j, j)·δ_{N+j} = O(N^j r_1^N).

This is the same recursion as in claim 2, with constant term −t_j + ε_N. The same argument gives V_N = −t_j + O(1/N). So t_n = −t_j/C(n,j)·(1 + O(1/n)), which is exactly
c^{(n)} = −c^{(j)}(n−j)!/ℓ^{n−j}·(1 + O(1/n)). ∎

### Claim 4 (consequence): proved

Note c^{(n)}K^{−n} = t_n·n!/(Kℓ)ⁿ.

- **f a.e. constant (= a):** μ_n = a = t_0, so the recursion forces t_n = 0 for n ≥ 1. The series terminates, and ρ_f ≡ a exactly.
- **τ ≠ 0:** |terms| ~ |τ|·n!/(Kℓ)ⁿ → ∞.
- **τ = 0, f not constant:** |terms| ~ |c^{(j)}| ℓ^j (n−j)!/(Kℓ)ⁿ → ∞.

So the series diverges for every K > 0.

## 2. Numerical check (n ≤ 40)

Two independent routes:
- **Route A:** μ_n from exact regularized incomplete-gamma sums, then the recursion Σ t_j/C(n,j) = μ_n.
- **Route B:** the packet's a_{f,n} (built from m_{f,j} and σ_r = Li_{−r}(1/10)), then the triangular solve.

They agree to a relative 4e-120 (case a) and 6e-118 (case b).

**Case (a), f = 1_{[1,2)}.** A_f = 0.111111, L_f = 0.301030, τ = 0.189919.
- **c^{(1)} = 0.05656, c^{(2)} = 0.04694, c^{(3)} = 0.05487** (more digits: 0.0565612355, 0.0469366454, 0.0548687987).
- ℓc^{(1)} = 0.130237 = μ_1 − A_f.
- The claim-2 prediction is τ − 0.320156/n.

| n | t_n | claim-2 prediction | n²·(t_n − pred) |
|---|---|---|---|
| 5 | 0.117824 | 0.125888 | −0.202 |
| 10 | 0.152535 | 0.157903 | −0.537 |
| 20 | 0.172917 | 0.173911 | −0.398 |
| 30 | 0.178849 | 0.179247 | −0.358 |
| 40 | 0.181701 | 0.181915 | −0.343 |

The last column converges, which confirms the O(n^{−2}) error. Extended to n = 160 with two-step Richardson extrapolation, it gives −0.30855. The sharp prediction in section 3 is −0.308535.

**Case (b), f = 1_{[1,2)} + λ·1_{[9,10)}.** λ = (1/9 − log₁₀2)/(log₁₀(10/9) − 1/9) = 2.9060193292. This gives A_f = L_f = 0.434002.
- j = 1, and c^{(1)} = −0.0405341 (t_1 = δ_1 = −0.0933333).
- c^{(2)} = 0.0129842, c^{(3)} = 0.0130365.
- The ratio t_n/pred3 is the computed t_n over claim 3's leading term.

| n | t_n | n·(t_n/pred3 − 1) |
|---|---|---|
| 10 | 0.0071787 | −2.31 |
| 20 | 0.0042080 | −1.97 |
| 40 | 0.0022261 | −1.84 |

This is O(1/n) relative error, as claimed. The column tends to the sharp value −(2 − 2δ_2/δ_1) = −1.738. The residual against the sharp two-term form, n²(v_n − pred), settles near −0.38.

**Case (c), f ≡ 1.** c^{(0)} = 1. For 1 ≤ n ≤ 40, |c^{(n)}| ≤ 4e-87; that is zero at the working precision, since n!/ℓⁿ reaches about 1e33. t_n = 0.

**Direct check of the input expansion (case a).** I computed ρ_f(10^K) exactly from li and compared it with the series truncated at its smallest term:

| K | \|ρ − S_{n*−1}\| | n* |
|---|---|---|
| 5 | 8.4e-5 | 11 |
| 8 | 1.4e-7 | 18 |
| 12 | 2.1e-11 | 27 |
| 20 | 1.6e-19 | 40 |

The smallest term grows again after n*, as claim 4 requires. Optimal truncation is accurate to roughly 10·10^{−K}, which is the scale of the endpoint corrections.

## 3. Sharpenings

1. **Clean recursion.** The packet's recursion is equivalent to **Σ_{j=0}^n t_j/C(n,j) = E g(Γ_n)**. In particular ℓc^{(1)} = μ_1 − A_f, and τ_f + ℓc^{(1)} = μ_1 + L_f − 2A_f.

2. **Exact closed form.** Let b_m be the coefficients of 1/Σ n!xⁿ. Then b_0 = 1 and b_m = −I_m for m ≥ 1, where I_m counts indecomposable permutations (1, 1, 3, 13, 71, 461, …; OEIS A003319). For n ≥ 1:
   **t_n = (1/n!) Σ_{k=0}^n δ_k k! b_{n−k}**, with δ_0 = −τ.
   This was verified to 1e-121 in cases (a) and (b). It follows from Σ_k k!·b_{n−k} = 0 for n ≥ 1.

3. **One unified theorem for claims 2 and 3.** Let j = min{k ≥ 0 : δ_k ≠ 0}; it exists exactly when f is not a.e. constant. Then
   **t_n·C(n,j) = −δ_j + (2δ_j − (j+1)δ_{j+1})/n + O(n^{−2}).**
   - j = 0 recovers claim 2, because −δ_0 = τ and 2δ_0 − δ_1 = −(τ + t_1).
   - j ≥ 1 recovers claim 3, with c^{(j)} = δ_j·j!/ℓ^j.

   A full 1/n expansion follows from I_m/m! = 1 − 2/m − 1/m² − … (checked numerically). For example, when τ ≠ 0:
   t_n = τ − (2τ + δ_1)/n + (2δ_1 − 2δ_2 − τ)/n² + O(n^{−3}).
   Case (a) confirms the n^{−2} coefficient.

4. **Better moment constant.** One can replace "2‖f‖·0.3442^{n+1}" by "(osc f/2)·R_n", since ∫(w_n − 1/ℓ) = 0, with:
   - R_n ≤ 1.563 r_1^{n+1} for all n ≥ 0 (the worst case is n = 0);
   - R_n ≤ 1.49 r_1^{n+1} for n ≥ 1;
   - R_n ~ (4/π) r_1^{n+1};
   - r_1 = (1 + 4π²/ℓ²)^{−1/2} = 0.344090.

   So the factor 2 can become 4/π + o(1), and 0.3442 is just r_1 rounded up.

5. **Interpretation.** The series is the 1/K expansion of ∫_0^{Kℓ} g e^{−u} du/(Kℓ − u) divided by the same integral with g ≡ 1. Both are Stieltjes-type series with a pole at u = Kℓ, which corresponds to t = 1, the endpoint of the last decade. The ratio keeps factorial growth unless all moments of g − L vanish, which happens only when f is constant.

## 4. Literature

- **Prime leading digits.** That the leading digits of primes have no natural density, while the li-weighted ratio tends to 1/9 at rate O(1/K), goes back to Whitney (Amer. Math. Monthly, 1972) and Cohen–Katz (J. Number Theory, 1984). I cite these from memory.
- **The 1/Σ n!xⁿ coefficients.** That they count indecomposable permutations, with the expansion 1 − 2/m − …, is due to Comtet (1972; *Advanced Combinatorics*). Similar factorial-convolution coefficients appear in Panaitopol's (2000) asymptotic formula for π(x). I cite this from memory and did not check it.
- **The result itself.** An all-orders 1/K expansion of digit-weighted li ratios, its Gamma-moment form, and divergence for every non-constant f: not known to me. The same holds for the digit special case.

## Memory note

I did not use the memory store for this task, and I have nothing to add to it.
