# S41 blind reconstruction: report

(Saved verbatim from the blind sub-agent a42036a0adde1e311, 2026-12-04. Packet: D_blind_packet.md. Scripts: /home/claude/d_blind/s41.py, claim2.py.)

I worked only from the packet. My scripts are in /home/claude/d_blind/: s41.py runs the constant and the truncation numerics, and claim2.py checks the 1/K re-expansion. I took facts (a), (b) and (c) as given.

**Verdict:**
- **Claim 1 (i), (ii) and (iii): true.** Proofs are below. The λ^{-1/2} error term is genuinely present and oscillates with θ = {λ}.
- **Claim 2: true.** The proof is below, and a numerical check at η = 3 confirms it.

Notation: θ = λ − M ∈ [0,1), L = ln η, and T = sup|t_n|. Since φ(s) = e^{-s}(1+s/λ)^M, its log-derivative is φ'/φ = −(θ+s)/(λ+s).

## Claim 1(i): e^λ X_f = C_f + O(Fλ^{-1/2})

**Step 1: split the right side of (b).** Put ψ₋(v) = φ(−v)·1_{v<λ} and ψ₊(v) = φ(v). Splitting the second integral of (b) at s = a gives

e^λX_f = J₁ + J₂ + J₃, where
- J₁ = ∫_a^∞ [G(v)ψ₋(v) − G(−v)ψ₊(v)] dv/v,
- J₂ = ∫_{−a}^{a} G(−s)(e^{−s} − φ(s)) ds/s,
- J₃ = ∫_a^∞ G(−v)e^{−v} dv/v.

J₃ is already the third term of C_f.

**Step 2: J₂.** On |s| ≤ a we have ln φ(s) = −s + M ln(1+s/λ) = O(|s|/λ), so |1 − φ(s)| ≤ C|s|/λ. Replacing φ by 1 therefore costs O(F/λ). With φ replaced by 1, the s ∈ [−a,0) part is ∫_0^a G(v)(1−e^v)/v after putting v = −s. The s ∈ [0,a] part is ∫_0^a G(−v)(e^{−v}−1)/v. Together these are the second term of C_f.

**Step 3: J₁, symmetric and antisymmetric parts.** Write m = (ψ₋+ψ₊)/2, d = (ψ₋−ψ₊)/2 and h(v) = G(v) − G(−v). Then

J₁ = ∫ h·m/v + ∫ (G(v)+G(−v))·d/v.

Both G(v) and G(−v) have period ℓ and mean L_f. So h has mean zero, and its primitive H(V) = ∫_a^V h satisfies |H| ≤ 2Fℓ. This makes ∫_a^∞ h/v conditionally convergent. Integrating by parts, with H(a) = 0 and (1−m)/v → 0 at infinity:

|∫_a^∞ h/v − ∫_a^∞ h·m/v| ≤ 2Fℓ · TV_{[a,∞)}((1−m)/v).

**Step 4: the bounds needed for Step 3.**
- *Bounds on φ for s ≥ 0.* Since ln(1+x) ≤ x − x²/6 for 0 ≤ x ≤ 1, we get φ(s) ≤ e^{−s²/(12λ)} for 0 ≤ s ≤ λ. For x ≥ 1, ln(1+x) ≤ x ln 2, so φ(s) ≤ e^{−(1−ln2)s} for s ≥ λ.
- *Bound on φ(−σ) for 0 ≤ σ ≤ λ.* Since ln(1−x) ≤ −x − x²/2, φ(−σ) ≤ e^{θσ/λ − Mσ²/(2λ²)} ≤ e·e^{−σ²/(4λ)}.
- *Continuity at σ = λ.* φ(−λ) = 0 when M ≥ 1, so m has no jump there.
- *Derivative bounds.* |φ'(v)| = φ(v)(θ+v)/(λ+v). Also |d/dσ φ(−σ)| = e^σ(1−σ/λ)^{M−1}|θ−σ|/λ, and the prefactor e^σ(1−σ/λ)^{M−1} is at most C e^{−σ²/(4λ)}. Hence ∫_a^∞ |m'|/v ≤ (C/λ)∫(1 + 1/a) e^{−cv²/λ} dv = O(λ^{−1/2}).
- *Size of 1 − m.* For v ≤ √λ, |1−m| ≤ Cv²/λ. Otherwise |1−m| ≤ C. Hence ∫_a^∞ |1−m|/v² = O(λ^{−1/2}).
- *Conclusion for the total variation.* TV((1−m)/v) ≤ ∫|m'|/v + ∫|1−m|/v² = O(λ^{−1/2}).
- *The antisymmetric part d.* For 0 < v < λ write φ(±v) = e^{E(v)±O(v)}. Here E(v) = (M/2)ln(1−v²/λ²) ≤ −v²/(4λ). The odd part is O(v) = −θv/λ + M(artanh(v/λ) − v/λ). For v ≤ λ/2, |O(v)| ≤ v/λ + (4/9)v³/λ² ≤ v/λ + (2/9)v²/λ.
  - So |d| ≤ e^{E}|sinh O| ≤ C e^{−cv²/λ}(v/λ + v³/λ²).
  - This gives ∫_a^{λ/2} |d|/v = O(λ^{−1/2}).
  - For v ≥ λ/2, d is O(e^{−cλ}).
  - The second piece of J₁ is therefore O(Fλ^{−1/2}).

**Step 5: conclusion.** Adding the pieces, e^λX_f = C_f + O(Fλ^{−1/2}), with an absolute constant. Every step is rigorous.

**The λ^{−1/2} term is real, not slack.** The leading part of ∫(G(v)+G(−v))·d/v is

2L_f ∫ e^{−v²/(2λ)}(θ/λ − v²/(3λ²)) dv = √(2π)·L_f·(θ − 1/3)·λ^{−1/2}.

I derived this coefficient by a leading-order computation; it is not a full proof. The numerics match it closely:
- For f ≡ 1, the predicted √λ·(e^λX₁ + li 2) is −0.641, 0.709 and −0.447 at K = 30, 45 and 60. The computed values are −0.6413, 0.7091 and −0.4469.
- For f = 1_{[1,2)}, the prediction is −0.193 at K = 30. The computed value is −0.1931.

## Claim 1(ii): C₁ = −li(2)

With f ≡ 1, the first integral of C_f vanishes. So

C₁ = ∫_0^a (e^{−v} − e^{v})/v dv + E₁(a).

The first integral equals −2Σ_{k odd} a^k/(k·k!). Also E₁(a) = −γ − ln a − Σ_k (−a)^k/(k·k!). Adding the two gives −γ − ln a − Σ_k a^k/(k·k!) = −Ei(a) = −Ei(ln 2) = −li(2). Checked numerically to 160 digits.

## Claim 1(iii): the normalized error tends to C_f + li(2)A_η(f)

**Step 1: a Cauchy-product identity.** From Σ_{j≤n} t_j/C(n,j) = μ_n we get

n!μ_n = Σ_j b_j (n−j)!.

Formally, then, Σ n!μ_n λ^{−n} = (Σ b_j λ^{−j})(Σ k! λ^{−k}).

**Step 2: the truncated version.** Write P_f = λ^{−1}Σ_{n<M} n!μ_n λ^{−n}, P₁ for the same sum with f ≡ 1, and B_M = Σ_{n<M} b_n λ^{−n}. Then

P_f = P₁B_M − R, where R = λ^{−1}Σ_{j,k<M, j+k≥M} b_j k! λ^{−j−k}.

**Step 3: R is negligible.** k!λ^{−k} decreases for k < M ≤ λ. So the inner sum over k from M−j to M−1 is at most j·(M−j)!λ^{−(M−j)}. Then

|R| ≤ (T/λ)·M!·λ^{−M}·Σ_j j/C(M,j) ≤ C T λ^{−1/2} e^{−λ}.

So N|R| = O(λ^{−1/2}). The true size is O(λ^{−3/2}); this crude bound is enough.

**Step 4: the exact error.** Since I_f/N = P_f + X_f and I/N = P₁ + X₁,

ρ_f − B_M = (X_f − X₁B_M − R)/(I/N).

**Step 5: the limits of the pieces.**
- λ·I/N = 1 + O(1/λ).
- B_M = b₀ + O(T/λ) = A_η(f) + O(1/λ), because Σ_{1≤n<M} n!/λ^n = O(1/λ).
- By (i) and (ii), e^λX_f = C_f + O(λ^{−1/2}) and e^λX₁ = −li(2) + O(λ^{−1/2}).

**Step 6: conclusion.** Multiplying through,

(N/λ)(ρ_f − B_M) = C_f + li(2)A_η(f) + O(λ^{−1/2}).

The implied constant depends on F, T and C_f. The claim is proved, given (a) and (b).

**Leading correction (heuristic).** The coefficient of λ^{−1/2} is √(2π)·τ·(θ − 1/3), with τ = L_f − A_η. It oscillates with θ = {λ}. At K ≤ 60 the O(1/λ) terms are of comparable size: these are −(C_f + li2·A)/λ and li(2)·b₁/λ. Including them reproduces the observed residuals to about 10^{−3}.

## Claim 2: the 1/K normalization

**Step 1: re-expand.** Write λ = Kℓ(1 + L/(Kℓ)) and expand (1 + L/(Kℓ))^{−n}. The n = 0 term contributes nothing for N ≥ 1, so

ℓ^Nβ_N = Σ_{n=1}^N b_n C(N−1, n−1)(−L)^{N−n}.

**Step 2: divide by N!.** Putting r = N − n,

ℓ^Nβ_N/N! = Σ_{r=0}^{N−1} t_{N−r}(1 − r/N)(−L)^r/r!.

This identity is exact.

**Step 3: insert fact (a).** Write t_n = τ − (τ+t₁)/n + ε_n with |ε_n| ≤ D/n² for all n ≥ 1. For r ≤ N/2,

t_{N−r}(1 − r/N) = τ − τr/N − (τ+t₁)/N + O((1+r²)/N²).

The terms with r > N/2, and the tail r ≥ N of the exponential series, are O(T·e^{|L|}·|L|^{N/2}/(N/2)!). With 0 ≤ L < ln 10 this is superexponentially small.

**Step 4: sum.** Using Σ(−L)^r/r! = 1/η and Σ r(−L)^r/r! = −L/η,

ℓ^Nβ_N/N! = η^{−1}[τ + ((L−1)τ − t₁)/N + O(N^{−2})].

This is exactly the claim. At η = 1 it reduces to fact (a), as it should.

**Numerical check.** I took f = 1_{[1,2)} and η = 3, where A_η = 10/27. I computed β_N by direct power-series re-expansion, independent of the identity in Step 2. N²·(lhs − prediction) was 0.0835, 0.0692, 0.0642, 0.0624 and 0.0619 at N = 10, 20, 40, 80 and 120. It stays bounded and converges.

## Numerics for f = 1_{[1,2)}, η = 1

These were computed at 160 digits. Here x = log₁₀2.

**Closed form for C_f.** Grouping the conditionally convergent integral by period, ∫_a^∞(G(v) − G(−v))/v equals Σ_{m≥1} ln(1 − a²/(mℓ)²). This is legitimate because the integral converges. So

C_f = ln(sin(πx)/(πx)) − [Ei(a) − γ − ln a] + Σ_{m≥1}[E₁(mℓ − a) − E₁(mℓ)].

| Piece | Value |
|---|---|
| ln(sin(πx)/(πx)) | −0.1537768960355374005947511 |
| −[Ei(a) − γ − ln a] | −0.8344610357976242512505160 |
| Σ_m [E₁(mℓ − a) − E₁(mℓ)] | 0.0552779644182602389419474 |
| **C_f** | **−0.9329599674149014129033197** |
| **C_f + li(2)/9** | **−0.8168306585129577701428098** |

The pieces were cross-checked by direct summation and by quadrature.

**The normalized error from exact logarithmic integrals.** I used I_f(10^K) = Σ_{k=1}^{K−1}[li(2·10^k) − li(10^k)] and I = li(10^K) − li(2). The μ_n come from regularized incomplete gamma functions, and the t_n from the defining recursion. The check t₀ = 1/9 holds. Fact (a) also checks: n²(t_n − τ + (τ+t₁)/n) → about −0.32.

| K | λ | M | θ | (N/λ)(ρ_f − B_M) | minus C_f + li(2)/9 | × √λ |
|---|---|---|---|---|---|---|
| 30 | 69.0776 | 69 | 0.078 | −0.81856311605983143076 | −0.001732 | −0.0144 |
| 45 | 103.616 | 103 | 0.616 | −0.79531072901844939946 | +0.021520 | +0.2191 |
| 60 | 138.155 | 138 | 0.155 | −0.81751744020591943937 | −0.000687 | −0.0081 |

**Supporting diagnostics:**

| K | e^λX_f − C_f | e^λX₁ + li(2) |
|---|---|---|
| 30 | −0.02323 | −0.07716 |
| 45 | +0.02097 | +0.06966 |
| 60 | −0.01145 | −0.03802 |

Times √λ, these follow √(2π)L_f(θ−1/3) and √(2π)(θ−1/3) respectively. The values are consistent with convergence to C_f + li(2)/9 at a θ-dependent λ^{−1/2} rate, as Claim 1(iii) states.

## Literature

- The li(2) shift is elementary.
- The λ^{−1/2} correction to the optimally truncated li(x) series is a known kind of result. It is the Stieltjes/Dingle terminant of the exponential integral, as in the work of Dingle and of Berry and Howls on optimal truncation. The specific form √(2π)(θ − 1/3)λ^{−1/2} matches that kind of result, but I have not checked it against a specific reference.
- The weighted constant C_f, and the identity for (N/λ)(ρ_f − B_M): not known to me.
- The 1/K normalization in Claim 2: not known to me.
