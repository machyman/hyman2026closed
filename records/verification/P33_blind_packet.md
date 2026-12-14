# Separate-proof packet: a partial converse for leading-digit accuracy at decade endpoints (S58, packet P33)

You receive statements only. Prove or refute each one from the definitions below, in full. Do not look for proofs elsewhere, and do not search for any paper this may come from. Say at the start whether you recognize any statement as a known published result, and from where.

## Definitions

- ℓ = ln 10. For x > 0, the leading digit of x is the first digit of its decimal significand S(x) = x/10^{⌊log₁₀ x⌋} ∈ [1, 10).
- π(x) counts primes ≤ x; π_d(x) counts primes ≤ x with leading digit d ∈ {1, …, 9}.
- I_d(x) = ∫ dt/ln t over the points t ∈ [2, x] with leading digit d, and I(x) = Σ_d I_d(x) = li(x) − li(2). The model proportion is ρ_d(x) = I_d(x)/I(x).
- The arithmetic part is G_d(x) = π_d(x)/π(x) − ρ_d(x).
- Zeros of ζ(s) in the critical strip are ρ = β + iγ, counted with multiplicity n_ρ. Θ = sup β over all zeros.
- The points 10^ρ = 10^β e^{iγℓ}. Two zeros are aliased if their difference is a nonzero integer multiple of 2πi/ℓ (same β, same 10^ρ). An alias class is an equivalence class under equality of 10^ρ. The angle of a zero is γℓ mod 2π.
- p_d(w) = ((d+1)^w − d^w)/(10^w − 1), extended to complex w; b_d(w) = ((d+1)^w − d^w)/w; M_d(w) = b_d(w)/(10^w − 1) = p_d(w)/w.
- A(s) = 1/(1 − s); A_d(s) = M_d(1 − s). Convolution (f ∗ g)(t) = ∫₀ᵗ f(u) g(t − u) du.
- For a zero ρ and digit d: H_{d,ρ} = M_d(ρ − ·) ∗ A − A_d ∗ (ρ − ·)^{−1}, a function of t near 0.

## Standard results you may use without proof

- S1. The truncated explicit formula for ψ(x) (Davenport, *Multiplicative Number Theory*, §17), giving ψ(x) = x − Σ_{|γ|<x} x^ρ/ρ + O(ln² x).
- S2. The number of zeros with T − 1 < γ < T + 1 is O(ln T), and Σ_{0<γ<T} 1/|ρ| = O(ln² T).
- S3. Ingham's density theorem: N(σ, T) = O(T^{3(1−σ)/(2−σ)} ln⁵ T), where N(σ, T) counts zeros with β > σ and 0 < γ ≤ T. You may use it at finitely many fixed σ ∈ (1/2, 1).

Anything else you use must be proved or cited as a standard textbook result, with the citation.

## Statements

**T1 (the target).** Suppose that for one digit d and some b ∈ (0, 1/2] we have G_d(10^K) ≪ 10^{−Kb} for all integers K ≥ 1, and suppose Θ > 1 − b. Then:
- (i) for every δ > 0 there is a zero with real part in (Θ − δ, Θ);
- (ii) for every zero β + iγ with β > 1 − b and every δ > 0, the points 10^{iγ'} of the zeros β' + iγ' with β' > β − δ and 10^{iγ'} ≠ 10^{iγ} accumulate at 10^{iγ}.

In particular, if ζ has only finitely many zeros off the critical line, then G_d(10^K) ≪_ε 10^{−K(1/2−ε)} for every ε > 0, for one digit d, implies the Riemann hypothesis.

**T2 (no alias class cancels).** Let β* ∈ (1/2, 1). Let 𝒞 be a nonempty set of points ρ₀ + 2πim/ℓ on Re s = β*, with nonzero complex weights n_ρ and Σ_𝒞 |n_ρ|/|ρ| < ∞, and fix a digit d. Then H_𝒞 := Σ_{ρ∈𝒞} n_ρ H_{d,ρ} is not identically zero near t = 0.

**T3 (no small class cancels at leading order).** For an alias class 𝒞 of one or two points on Re s = β* ∈ (0, 1), with nonzero weights, the relation Σ_𝒞 n_ρ (p_d(ρ) − 1/9)/ρ = 0 cannot hold for all nine digits d simultaneously.

## What to check

1. Prove or refute T1, T2 and T3 in full. Where the hypothesis on G_d enters T1, say how you turn it into analytic information, and identify the step where infinitely many zeros could, in principle, conspire.
2. For T2, check in particular that a pole of A_d not shared by the other factors exists, and that the logarithmic branch it produces cannot be cancelled.
3. Check numerically what can be checked: for example, compute H_{d,ρ}(t) and its first Taylor coefficients for one or two of the first zeros of ζ, confirm H_{d,ρ}(0) = 0 and H'_{d,ρ}(0) = (p_d(ρ) − 1/9)/ρ, and test T3's relation for single and paired points. Include a planted control (for example a deliberately wrong residue or a wrong sign) and show that it fails.
4. Keep and return every script you run.

## Report format

For each of T1–T3: verdict (proved / refuted / gap), then the proof, the counterexample, or the exact step you could not justify. Then the numerical checks with their planted controls, the scripts, and one paragraph on what remains open beyond T1.
