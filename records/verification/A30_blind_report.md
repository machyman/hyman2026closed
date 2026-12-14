# Blind check A (S52): the Borel transform of the quotient

Checker: a fresh Claude sub-agent (Opus, high effort) given only packet_A30_continuation.md. It could not write to its scratch folder, so the report below is the text it returned, recorded here as received.

# Report A: blind check of packet A30 (S52), statements S1 to S7

**I could not save the report.** The harness blocked writing /home/claude/s52_blindA/report_A.md, so the full report is below. The numerical script is at /home/claude/s52_blindA/check.py. I read only the packet. The verdicts rest on the proofs; the numbers are only sanity checks.

## Verdicts

| | Verdict | Note |
|---|---|---|
| S1 | **proved** | identity of power series, then of functions on the unit disk |
| S2 | **proved** | Neumann series on Ω; uniqueness along rays |
| S3 | **proved** | via the formal map Φ(Σa_n x^n) = Σ a_n n! y^n; I_m are the indecomposable-permutation numbers 1, 1, 3, 13, 71, 461 |
| S4 | **proved** | as stated, including the sign of −τR; a local Volterra equation for A with analytic forcing, plus uniqueness |
| S5 | **proved** | the jump is −2πi H, with upper bank = Im w → 0⁺ and principal Log |
| S6 | **proved** | Flajolet–Odlyzko transfer; uses \|ζ_m\| ≥ 2.9 for m ≠ 0 |
| S7 | **proved** | follows from S5 because H'(0) = 2t_2 + τ − t_1; an abstract existence proof (Vandermonde) does not need the step-weight example |

No statement is false as written. I found no missing hypothesis that matters. Three small points:
- **S2.** 1 belongs in S even when L = 0. U is then regular at 1, but the kernel k still forces the cut [1,∞).
- **S6.** The formula needs n > J−1, so that (n−j−1)! is defined. The error is sharp: it equals −h_J J! n^{−J−1} + O(n^{−J−2} log n).
- **S7.** The value t_2 ≈ −0.003975 matches the normalization w_3 = 1, with w ≈ (0.236073, −0.902773, 1), which gives t_2 = −0.0039748. Under any other normalization t_2 scales linearly.

**Conventions:**
- Log is the principal logarithm.
- "Upper bank" means w = x + i0 with 0 < x < δ.
- Each convolution is taken along [0, z], or along any homotopic path on which the integrand is holomorphic.

## Preliminaries

**(P1) Convolution of power series.** Let F = Σ a_p z^p and G = Σ b_q z^q. Then
[z^{N+1}](F*G) = Σ_{p+q=N} a_p b_q p! q!/(N+1)!.
So Φ(F*G) = y Φ(F) Φ(G). Since Φ is a bijection on formal series, * is commutative and associative.
Because p! q!/(p+q+1)! ≤ 1, the double series converges absolutely on a common disk of convergence. So the convolution of the functions equals the convolution of the series there.

**(P2) Analyticity.** If F and G are holomorphic on a star domain D about 0, then
(F*G)(z) = z ∫_0^1 F((1−t)z) G(tz) dt
is holomorphic on D.

**(P3) Uniqueness.** A Volterra equation of the second kind on a segment, with a bounded kernel, has only the zero solution among continuous functions. This is Gronwall's inequality.

**(P4) Moments.** μ_n = Σ_m ĝ_m ζ_m^{−(n+1)}. The first terms of t are
- t_0 = μ_0
- t_1 = μ_1 − μ_0
- t_2 = μ_2 − μ_1/2 − μ_0/2

## S1. Proved

1. Write k = Σ (m+1) z^m.
2. By (P1), [z^n](k*Q) = Σ_{j<n} t_j (n−j)(n−j−1)! j!/n! = Σ_{j<n} t_j/C(n,j).
3. So [z^n](Q + k*Q) = Σ_{j≤n} t_j/C(n,j) = μ_n.
4. Q and k both have radius at least 1, so by (P1) the identity holds as functions on |z| < 1. ∎

## S2. Proved

**Ω is open, connected and star-shaped.**
- Since |ζ_m| → ∞, the closed rays are locally finite. Their union is closed, so Ω is open.
- If tz = rσ with 0 < t ≤ 1 and r ≥ 1, then z = (r/t)σ lies on the same ray. So Ω is a star domain about 0, hence connected.
- The poles of U lie in S, so U is holomorphic on Ω.

**Bounds on compact sets.** Let K ⊂ Ω be compact. Its star hull K* is compact and lies in Ω. Since 1 ∉ K*, we have |k| ≤ M_k on K*. Also |U| ≤ M_U on K*.

**Neumann series.**
1. Set V_0 = U and V_n = −k*V_{n−1}. Each V_n is holomorphic on Ω by (P2).
2. On K, |V_n(z)| ≤ M_U M_k^n |z|^n/n!.
3. So Q̃ = Σ V_n converges locally uniformly to a holomorphic function on Ω, and Q̃ + k*Q̃ = U.
4. On |z| < 1, Q̃ = Q, by (P3) or by the unique coefficient recursion.
5. By the identity theorem, the continuation satisfies S1 on all of Ω. ∎

The cut [1,∞) comes from the kernel: k(z−s) is singular exactly when 1 ∈ [0, z]. The other rays come from the poles of U.

## S3. Proved

**Initial values.** The recursion is r_n + Σ_{j<n} r_j/C(n,j) = −(n+1).
- n = 0 gives r_0 = −1.
- n = 1 gives r_1 + r_0 = −2, so r_1 = −1.

**Closed form.**
1. Let E(y) = Σ m! y^m. Then Φ(k) = (E − 1)/y.
2. Applying Φ to R + k*R = −k gives Φ(R)·E = −(E − 1)/y.
3. So Φ(R) = −(1 − 1/E)/y = −Σ_{m≥1} I_m y^{m−1}.
4. Hence r_n = −I_{n+1}/n!.

**Radius at least 1.**
- From m! = Σ_{k=1}^m I_k (m−k)!, I_m counts indecomposable permutations of [m]. Split a permutation into its first indecomposable block and the rest.
- So 0 ≤ I_m ≤ m!, which gives |r_n| ≤ n + 1.
- The radius is in fact exactly 1, since r_n/(n+1) → −1 numerically.

Numerically, R + k*R + k = 0 holds exactly, and r_n = −I_{n+1}/n! agrees to 1e−60. ∎

## S4. Proved

**(a) Equation for H.** Set H := Q' + R*Q' − τR, holomorphic on |w| < 1. Since R + k + k*R = 0,

H + k*H = Q' + τk.  (★)

**(b) Local equation for q.**
1. Take r_0 = 1/4, |w| < r_0, w ∉ [0,∞), and q(v) = Q(1+v). Then q is holomorphic on V' = {|v| < 3/4, v ∉ [0,∞)}.
2. Deform the segment [0, 1+w] to the path 0 → 1/2 → 1+w. The triangle with vertices 0, 1/2, 1+w contains neither w nor any point of [1,∞), because arg(1+w) lies strictly between 0 and arg w.
3. Taylor-expand Q about w on [0, 1/2]. This gives
∫_0^{1/2} Q(s)(s−w)^{−2} ds = −Q(w)/w − Q'(w) Log(−w) + (holomorphic).
Principal Log is continuous on the segment from −w to 1/2 − w.
4. Use U(1+w) = −L/w + (holomorphic) and Q(w)/w = t_0/w + (holomorphic). Then
q(w) = −τ/w + Q'(w) Log(−w) + B(w) − ∫_{−1/2}^w k(w−v) q(v) dv.

**(c) Substitute A.** Set A := q + τ/v − H Log(−v) on V'. Then:
- ∫ k(w−v)(−τ/v) dv = −τ k(w) Log(−w) + (holomorphic).
- Integrating by parts with Ψ(v,w) = ∫_0^v k(w−u) H(u) du gives ∫ k(w−v) H(v) Log(−v) dv = (k*H)(w) Log(−w) + (holomorphic).

The coefficient of Log(−w) is then Q' + τk − k*H − H, which is 0 by (★). So

A(w) + ∫_{−η}^w k(w−v) A(v) dv = B₇(w),

with η = r_0/4 and B₇ holomorphic on |w| < r_0.

**(d) A extends.**
1. On the disk D* = {|w + η| < 2η}, the Neumann series gives a holomorphic solution Ã.
2. D* ∩ V' is star-shaped about −η. By (P3), A = Ã there.
3. So A extends holomorphically to |w| < δ := η.

This gives Q(1+w) = −τ/w + A(w) + H(w) Log(−w) on the slit disk. ∎

**Cross-check of the jump.** I also took boundary values directly in the Volterra equation. For z = x + i0, the path passes below the k-pole at s = w and above the pole of Q at s = 1. The residues give D + k*D = −2πi(Q' + τk), which is (★) again.

## S5. Proved

**Values at 0.**
- H(0) = Q'(0) − τR(0) = t_1 + τ.
- (R*Q')'(0) = R(0)Q'(0) = −t_1.
- So H'(0) = 2t_2 − t_1 − τR'(0) = 2t_2 + τ − t_1.

**Jump.** On the upper bank Log(−w) = ln w − iπ; on the lower bank it is ln w + iπ. The terms −τ/w and A are continuous across the ray. So the jump (upper minus lower) is −2πi H(w), under the stated convention.

**Numerical check.** For a generic real trigonometric weight with τ ≈ −0.1406, both identities hold to 60 digits. ∎

## S6. Proved

1. Q is holomorphic on {|z| < 2.9, z ∉ [1,∞)}. This contains a Δ-domain at 1, and Q is bounded away from 1 there.
2. Near 1, by S4,
Q = τ/(1−z) + Σ_{j≤J} h_j (z−1)^j Log(1−z) + P + Rem,
where P is the Taylor polynomial of A of degree J, and Rem = O(|1−z|^{J+1} |log|1−z||).
3. By the Flajolet–Odlyzko transfer, [z^n] Rem = O(n^{−J−2} log n), and [z^n] P = 0 for n > J.
4. Exactly, [z^n](z−1)^j Log(1−z) = −j!(n−j−1)!/n! for n > j.
5. The j = J term is O(n^{−J−1}), which gives the statement.

**Numerical check.** n^{J+1}·err tends to −h_J J! for J = 0, …, 6. For example, at J = 0 the values at n = 50, 100, 200 are 0.3055, 0.3038, 0.3030, against a limit of 0.3022. ∎

## S7. Proved

The jump is −2πi H, and H'(0) = 2t_2 + τ − t_1. So the jump depends on t_2.

**With the given example.** The given g has τ = t_1 = 0 and H'(0) = 2t_2 ≠ 0. The weight g ≡ 0 has the same τ and t_1, but H ≡ 0. So the two jumps differ.

**Abstract proof, without the example.**
1. The constant mode does not contribute to τ, t_1 or t_2.
2. For m ≠ 0, write x_m = 1/ζ_m. The three functionals have rows −x, x² − x, and x³ − x²/2 − x/2.
3. These rows are triangular combinations of x, x², x³.
4. For three distinct modes the determinant is x_1x_2x_3 times the Vandermonde determinant, which is nonzero. So (τ, t_1, t_2) can take any value, including (0, 0, 1).
5. For real g, use modes ±1 and ±2. The real-g subspace is a real form of ℂ⁴, and the complex map has rank 3, so the real map has rank 3 too.

**Numerical check of the example.** The kernel of (τ, t_1) on the steps [1,2), [2,3), [3,4) is w ≈ (0.236073, −0.902773, 1). It gives t_2 = −0.0039748, matching the packet. ∎

## For the main session

Nothing new about the user came up, and no memory content was used.
