# Separate-proof packet: the Borel transform of a quotient series (S52, packet A)

You receive statements only. Prove or refute each one from the definitions below, in full. Do not look for proofs elsewhere.

## Definitions

- ℓ = ln 10. For a real sequence μ_0, μ_1, … define t_n recursively by
  Σ_{j=0}^{n} t_j / C(n, j) = μ_n  (n ≥ 0), where C(n, j) is the binomial coefficient.
- The μ_n are Gamma moments of a bounded measurable function g on [0, ∞) with period ℓ:
  μ_n = ∫_0^∞ g(u) u^n e^{-u} du / n!.
  It is known (take it as given) that U(z) = Σ_n μ_n z^n converges for |z| < 1 and continues to the meromorphic function
  U(z) = Σ_{m ∈ ℤ} ĝ_m / (ζ_m − z), with ζ_m = 1 − 2πi m/ℓ and ĝ_m the Fourier coefficients of g (ĝ_0 = L, the mean of g).
  Its poles are simple, at those ζ_m with ĝ_m ≠ 0, with residue −ĝ_m. In particular ζ_0 = 1 is a simple pole of residue −L when L ≠ 0. The other poles have modulus at least |ζ_1| = (1 + 4π²/ℓ²)^{1/2} ≈ 2.906.
- Put τ = L − t_0.
- Q(z) = Σ_n t_n z^n. It is known that t_n is bounded and t_n → τ, so Q has radius of convergence at least 1.
- k(x) = (1 − x)^{-2}. The convolution is (F * G)(z) = ∫_0^z F(z − s) G(s) ds along the segment from 0 to z.
- R is the power series solving R + k * R = −k.

## Statements

S1. Q + k * Q = U on |z| < 1.

S2. Let S be the set of singular points {1} ∪ {ζ_m : ĝ_m ≠ 0}, and let Ω = ℂ minus the rays {rσ : r ≥ 1} for σ ∈ S. Then Q continues analytically to Ω, a star domain about 0, and the continuation satisfies S1 there.

S3. R has radius of convergence at least 1, R(0) = −1 and R'(0) = −1. Moreover R(x) = −Σ_{n ≥ 0} I_{n+1} x^n / n!, where 1 − 1/(Σ_{m≥0} m! x^m) = Σ_{m ≥ 1} I_m x^m as formal series.

S4. There are a δ > 0 and functions A and H, holomorphic on |w| < δ, such that on |w| < δ, w ∉ [0, δ),
  Q(1 + w) = −τ/w + A(w) + H(w) log(−w)
  (principal logarithm), with
  H = Q' + R * Q' − τ R,
  where Q' and R are taken at w (as power series about 0).

S5. H(0) = τ + t_1 and H'(0) = 2t_2 + τ − t_1. Taking upper bank minus lower bank on 0 < w < δ, the jump of Q across the ray is −2πi H(w).

S6. For every J ≥ 0, with H(w) = Σ_j h_j w^j,
  t_n = τ − Σ_{j<J} h_j j! (n − j − 1)! / n! + O(n^{−J−1}).

S7. The jump in S5 is not determined by τ and t_1 alone. (For instance: is there a g with τ = t_1 = 0 but t_2 ≠ 0?) You may argue abstractly; you may take as given that for the step weight g = f(S(e^{-u})), f = w_1 1_{[1,2)} + w_2 1_{[2,3)} + w_3 1_{[3,4)} with suitable real w_i, one has τ = t_1 = 0 and t_2 ≈ −0.003975.

## Report format

For each of S1–S7: verdict (proved / refuted / gap), then the proof, or the counterexample, or the exact step you could not justify. List any hypothesis a statement needs but does not state. Mark any sign or branch convention you had to choose.
