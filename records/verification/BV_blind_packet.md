# Separate-proof packet: transfer to primes for weights of bounded variation (S52, packet B)

You receive statements only. Prove or refute each one from the definitions below, in full. Do not look for proofs elsewhere.

## Definitions

- S(x) = x / 10^{⌊log10 x⌋} ∈ [1, 10) is the significand of x > 0.
- N = η · 10^K, with η ∈ [1, 10) fixed and K → ∞ an integer. π(x) counts primes ≤ x. li is the logarithmic integral.
- For a bounded function f on [1, 10):
  I_f(N) = ∫_2^N f(S(t)) dt / ln t,  ρ_f(N) = I_f(N) / I_1(N),  P_f(N) = Σ_{p ≤ N} f(S(p)) / π(N).
- Var(f) is the total variation of f on [1, 10), taken over all finite partitions with f evaluated pointwise (so a function that differs from a smooth one at a single point has variation at least twice the jump there).
- You may use the Prime Number Theorem with the de la Vallée Poussin error term: |π(x) − li(x)| ≤ C_0 x exp(−c_0 √(ln x)) for x ≥ 2, with absolute constants C_0, c_0 > 0.

## Statements

T1. (Uniform threshold discrepancy.) There are absolute constants C, c > 0 such that, for all N = η 10^K with K ≥ 1,
  sup_{1 ≤ s ≤ 10} | #{p ≤ N : S(p) < s}/π(N) − I_{1_{[1,s)}}(N)/I_1(N) | ≤ C e^{−c√K}.

T2. (Transfer.) For every f of bounded variation on [1, 10), whatever its values at individual points,
  |P_f(N) − ρ_f(N)| ≤ C Var(f) e^{−c√K},
  with absolute constants C, c (they may differ from those of T1).

T3. T2 fails for some bounded measurable f, so bounded variation (or some regularity) cannot simply be dropped.

T4. Consequently, if ρ_f(η10^K) has an asymptotic expansion Σ b_n λ^{−n} to all orders in λ = ln N (known for bounded measurable f), then P_f(η10^K) has the same asymptotic expansion for every f of bounded variation.

## Report format

For each of T1–T4: verdict (proved / refuted / gap), then the proof, or the counterexample, or the exact step you could not justify. State where you used that f is defined pointwise, and whether the constants depend on η.
