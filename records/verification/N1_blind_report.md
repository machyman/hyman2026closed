<!-- Provenance: blind reconstructor sub-agent (general-purpose, same model family; fresh context; packet N1_blind_packet.md only). Returned 2026-12-03. Saved verbatim by the main session. Verification rung: 2. -->

## N1 blind report: divergence at every fixed cutoff phase

I worked only from the packet. Scripts are in /home/claude/n1_blind/ (coeffs.py, coeffs_lib.py, direct.py, borel.py, scaling.py). I ran each with `python3 -I`, using mpmath at 50–60 digits.

**Verdict:** all five claims hold. I have a proof for each and found no counterexample. The numerics agree with every claim.

**Constants used throughout:**
- ℓ = ln 10 = 2.302585093
- ω = 2π/ℓ = 2.728752
- r₁ = (1+ω²)^{-1/2} = 0.344090049
- L_f(1_[1,2)) = log₁₀2 = 0.301029995664
- ‖·‖ is the sup norm.

---

### Claim 1 (expansion in 1/λ): proved

**Substitution.** Put t = Ne^{-u}. Then dt/ln t = N e^{-u} du/(λ-u). Also S(Ne^{-u}) = S(ηe^{-u}) = g_η(u), because 10^K drops out of the fractional part. So:
- I_f(N) = N ∫₀^{λ-ln2} g_η(u) e^{-u} du/(λ-u)
- I(N) is the same with g ≡ 1.

**Watson step.** Fix M. Expand 1/(λ-u) = Σ_{n<M} u^n λ^{-n-1} + (u/λ)^M/(λ-u). Then:
- I_f(N)/N − Σ_{n<M} n! μ_n λ^{-n-1} equals ∫₀^{λ-ln2} g e^{-u}(u/λ)^M/(λ-u) du minus Σ_{n<M} λ^{-n-1} ∫_{λ-ln2}^∞ g u^n e^{-u} du.
- The second piece is O(λ^M e^{-λ}).
- In the first piece, the part u ≤ λ/2 is at most ‖f‖ (2/λ) λ^{-M} M! = O(λ^{-M-1}).
- On u ≥ λ/2 the integrand is at most ‖f‖ e^{-u}/ln 2, so that part is O(e^{-λ/2}).

Hence I_f(N)/N ~ Σ n! μ_n λ^{-n-1}, with |μ_n| ≤ ‖f‖. The same holds for I with μ_n = 1.

**Ratio.** The denominator's leading coefficient is 1 ≠ 0, so ρ_f ~ B(x) = M(x)/F(x) as formal series, with x = 1/λ, M = Σ n! μ_n x^n and F = Σ n! x^n. Comparing coefficients gives Σ_j b_j (n−j)! = n! μ_n. Dividing by n! gives Σ_j t_j/C(n,j) = μ_n.

**The value of t₀.** Substitute v = ηe^{-u}:
- t₀ = μ₀ = (1/η) ∫₀^η f(S(v)) dv.
- ∫₀¹ f(S(v)) dv = Σ_{k≥1} 10^{-k} ∫₁^{10} f = (1/9) ∫₁^{10} f.
- So t₀ = A_η. ∎

### Claim 2 (limit and rate): proved

**Limit of μ_n.** g_η has period ℓ, and its mean over a period is ∫₀¹ f(10^y) dy = L_f. Let p_n be the density of Γ_n mod ℓ. Its Fourier coefficients are E e^{-iω_k Γ_n} = (1+iω_k)^{-(n+1)}, with ω_k = kω. For n ≥ 1 the series converges absolutely, so:
- sup|p_n − 1/ℓ| ≤ (2/ℓ) Σ_{k≥1} r_k^{n+1}, where r_k = (1+k²ω²)^{-1/2}.
- Hence |μ_n − L_f| ≤ 2‖f−L_f‖ Σ_{k≥1} r_k^{n+1} ≤ 3.47 ‖f−L_f‖ r₁^{n+1} for n ≥ 1.
- The constant comes from 1 + ((1+ω²)/ω²)(π²/6 − 1) = 1.7315.

The rate r₁ is sharp whenever ĝ₁ ≠ 0, because μ_n − L_f = Σ_{k≠0} ĝ_k (1−iω_k)^{-(n+1)}.

**Exact inversion.** Every permutation splits uniquely into indecomposable blocks. So 1/F = 1 − Σ_{n≥1} I_n x^n, where I_n ≥ 0 counts the indecomposable permutations of [n] (I₁..I₈ = 1, 1, 3, 13, 71, 461, 3447, 29093). Therefore I_n ≤ n!.

From I_n = n! − Σ_{k=1}^{n−1} I_k (n−k)!:
- The k = 1 and k = n−1 terms each give 1/n.
- The terms with 2 ≤ k ≤ n−2 are bounded by Σ 1/C(n,k) = O(n^{-2}).
- So I_n/n! = 1 − 2/n + O(n^{-2}). The next term is −1/n².

**Formula for t_n.** Write μ_n = L_f − τ[n=0] + ε_n, with ε₀ = 0 and ε_n = μ_n − L_f for n ≥ 1. Then exactly, for n ≥ 1:

  t_n = τ I_n/n! + ε_n − Σ_{m=1}^{n−1} ε_m I_{n−m} m!/n!

I checked this identity numerically to 1e-35 for n ≤ 60.

**Expansion.** The m = 1 term is −ε₁/n + O(n^{-2}). The terms with 2 ≤ m ≤ n−2 are at most Σ|ε_m|/C(n,2) = O(n^{-2}), since ε is summable. The m = n−1 term and ε_n are geometrically small. So t_n = τ(1 − 2/n) − ε₁/n + O(n^{-2}). Since t₁ = μ₁ − t₀ = τ + ε₁, this gives t_n = τ − (τ+t₁)/n + O(n^{-2}). ∎

### Claim 3 (degenerate phase): proved

**Existence of j.** The system for t_j is triangular with unit diagonal. So t_j = 0 for all j ≥ 1 if and only if μ_n = t₀ = L_f for all n (using τ = 0). In that case ∫₀^∞ (g−L_f) u^n e^{-u} du = 0 for every n. Then all derivatives at s = 1 of the Laplace transform of g − L_f vanish. That transform is analytic on Re s > 0, so it is identically 0, and g = L_f a.e. Over one period, u ↦ S(ηe^{-u}) is a diffeomorphism onto [1,10) minus one point. So f = L_f a.e. Contrapositive: if f is not a.e. constant, a least such j exists.

**Limit.** Now ε_m = 0 for m < j and ε_j = t_j. The exact formula reads t_n = ε_n − Σ_{m=j}^{n−1} ε_m I_{n−m} m!/n!. Multiply by C(n,j):
- The m = j term equals −t_j (I_{n−j}/(n−j)!) → −t_j.
- For j+1 ≤ m ≤ n−j−1, C(n,m) ≥ C(n,j+1). These terms total at most ((j+1)/(n−j)) Σ|ε| → 0.
- For m ≥ n−j, the terms are at most n^j |ε_m| = O(n^j r₁^{n−j}) → 0.

So C(n,j) t_n → −t_j, at rate O(1/n). ∎

### Claim 4 (divergence in 1/K): proved

**Change of variable.** λ^{-1} = h(y) := y/(ℓ(1+cy)), with y = 1/K and c = log₁₀η ∈ [0,1). Here h is analytic at 0, h(0) = 0 and h′(0) = 1/ℓ ≠ 0. The β-series is Q = P∘h, where P(x) = Σ b_n x^n.

- **The expansion exists.** Σ_{n<M} b_n h(y)^n is analytic for y < 1/c. Its Taylor coefficients below order M agree with those of Q, because h^n = O(y^n). The remainder is O(λ^{-M}) = O(K^{-M}).
- **Radius zero.** Suppose Q had a positive radius of convergence. Then P = Q∘h^{-1}, with h^{-1}(x) = ℓx/(1−cℓx), would also converge, so |t_n| = |b_n|/n! ≤ C Rⁿ/n!. But claim 2 gives t_n → τ, and claim 3 gives |t_n| ≳ n^{-j}. Both contradict super-exponential decay unless f is a.e. constant, in which case ρ is constant.
- **Unbounded terms.** If β_n K₀^{-n} were bounded for some K₀, Abel's lemma would give radius ≥ 1/K₀. So the terms are unbounded for every K. The same holds for the 1/λ series.

**Properties of series that the argument uses:**
1. Poincaré asymptotic expansions are unique, even along the integer sequence K → ∞.
2. Asymptotic expansions are closed under quotient by a series with nonzero constant term, given by the formal quotient.
3. Substituting an analytic h with h(0) = 0 into an asymptotic series gives an asymptotic series, given by formal composition.
4. Formal composition is associative, and h has a formal (here convergent) inverse because h′(0) ≠ 0.
5. Composing convergent series (inner one with zero constant term) gives a convergent series.
6. Abel's lemma / Cauchy–Hadamard.

No Borel summability or resurgence is needed.

### Claim 5 (digit case): proved

For f = 1_[d,d+1): ∫₁^{10} f = 1, and ∫₁^η f equals 1 if d < m, φ if d = m, and 0 if d > m. Substituting into A_η gives P_d(η). ∎

---

### Numerical check: f = 1_[1,2)

μ_n is an exact sum of regularized incomplete gammas over the intervals u ∈ (ln η − ln 2 + kℓ, ln η + kℓ] (clipped at 0). t_n then follows by triangular solve, for n ≤ 60.

**Claim 2 check.** |μ_n − L_f|/r₁^{n+1} stays bounded and oscillates, with maximum 0.56 at η₀ and 0.53 at η = 2.5. So the rate r₁ is confirmed.

**η = 2.5.** A = 4/9, τ = −0.143414448780, t₁ = −0.0951825961, t₂ = −0.1054770402.

| n | t_n |
|---|---|
| 10 | −0.115251 |
| 20 | −0.130669 |
| 40 | −0.137271 |
| 60 | −0.139361 |

So t_n → τ. The quantity n²(t_n − τ + (τ+t₁)/n) equals 0.430, 0.326, 0.285 and 0.2756 at n = 10, 20, 40, 60. That is bounded, as claim 2 requires, and it tends to the predicted 0.2592 (see Sharpenings).

**η₀ = 8/(9(1 − log₁₀2)) = 1.27171249606524.** Here τ = 0 (residual 4e-62), and j = 1 with t₁ = −0.0655967442, so claim 3 predicts n t_n → 0.06560.

| n | n·t_n |
|---|---|
| 10 | 0.05148 |
| 20 | 0.05972 |
| 40 | 0.06287 |
| 60 | 0.06382 |

The values approach 0.06560 at rate O(1/n). The first values are t₂ = 0.0182624, t₃ = 0.0192836, t₄ = 0.0110298.

**Comparison at K = 8.** ρ_direct is computed from li differences with lower limit 2.

| | η = 2.5 | η₀ |
|---|---|---|
| λ | 19.33697 | 18.66105 |
| ρ_direct | 0.43886807251063 | 0.29764018812918 |
| Least term in 1/λ (index, size) | n = 19, 5.7e-9 | n = 19, 2.7e-10 |
| Optimal truncation | 0.43886810655577 | 0.29764027411653 |
| Optimal − direct | 3.4e-8 | 8.6e-8 |
| Least term in 1/K (index, size) | n = 18, 5.9e-9 | n = 19, 2.7e-10 |
| 1/K truncation − direct | 3.5e-8 | 8.6e-8 |

Partial sums run away past n ≈ 30. For example, at η = 2.5 the error at n < 39 is −2e-5, and at η₀ it is 1e-6.

**Why the residual gap is not an error.** The gap of 3–9e-8 is O(λ/N), which is beyond all orders. It comes from the lower limit 2 and from the jump of g at u = λ. To confirm this I computed the median (principal-value) Borel sum. The Borel transform is Σ μ_n ζⁿ = G(1−ζ), where G is the Laplace transform of g. It is meromorphic, with a simple pole at ζ = 1 of residue L_f and complex poles at 1 ± ikω. I checked it against the series at ζ = 0.3 to 15 digits.

- Optimal truncation − Borel = −7.7e-10 at η = 2.5 and −9.3e-12 at η₀. Both are well below the least term.
- (ρ_direct − ρ_Borel)/(λ/N) = −0.437, −0.442, −0.449, −0.454, −0.456 for K = 5, 6, 8, 10, 12 at η = 2.5. At η₀ the values are −0.564 to −0.598.

So the direct value matches the series as well as any all-orders expansion can. No convention for the lower limit can do better than O(λ/N).

---

### Sharpenings (each proved by the same endpoint-term bookkeeping)

1. **Explicit rate in claim 2:** |μ_n − L_f| ≤ 3.47 ‖f−L_f‖ r₁^{n+1} for n ≥ 1, with r₁ = 0.34409. This is sharp if ĝ₁ ≠ 0.
2. **Exact formula** for t_n via indecomposable permutations (claim 2 above). It gives a full expansion in 1/n whose k-th coefficient depends only on τ, t₁, …, t_k. The next term is t_n = τ − (τ+t₁)/n + (t₁ − τ − 2t₂)/n² + O(n^{-3}). This uses I_n/n! = 1 − 2/n − 1/n² + O(n^{-3}). Numerically, n³ times the remainder is about 0.98 at η = 2.5 and about −0.26 at η₀ for n = 60, so it stays bounded.
3. **Coefficients of the 1/K series.** Exactly, β_n ℓⁿ/n! = Σ_{k=0}^{n−1} t_{n−k} ((n−k)/n) (−ln η)^k/k!. By dominated convergence:
   - β_n ~ (τ/η) n!/ℓⁿ.
   - When τ = 0: β_n ~ −(t_j/η) n!/(C(n,j) ℓⁿ).

   Numerically, β_n ℓⁿ/n! = −0.05662 at n = 60 against the limit −0.057366. In the degenerate case β_n ℓⁿ/(n−1)! = 0.05019 against 0.051581. The least term in 1/K is then about (|τ|/η) √(2πKℓ) 10^{-K}, which predicts 6.2e-9 against 5.9e-9 observed.
4. **Claim 3 strengthened:** C(n,j) t_n = −t_j + O(1/n). Also, b_n = n! t_n ≥ c n!/n^j, so the 1/λ series is Gevrey-1 at every phase.

### Literature

- **Ingredients that are classical:**
  - The divergent expansion li(x) ~ (x/ln x) Σ n!/lnⁿx and its optimal truncation (for example Dingle 1973).
  - The inverse of Σ n! xⁿ counts indecomposable permutations: Comtet, C. R. Acad. Sci. Paris A 275 (1972); *Advanced Combinatorics* (1974); OEIS A003319.
  - Coefficient asymptotics for functions of factorially divergent series: E. A. Bender, J. London Math. Soc. (2) 9 (1975). This covers the I_n/n! expansion and the type of argument in claim 2.
  - The non-Benford behaviour of prime leading digits in natural density, with oscillation in the cutoff: Whitney 1972, Diaconis 1977, Cohen–Katz 1984.
- **This result:** an all-orders expansion of ρ_f at a fixed phase, the Γ_n/binomial-inverse structure, the degenerate-phase analysis and divergence at every phase. This is not known to me.

### Memory

I used none and have nothing new to save.
