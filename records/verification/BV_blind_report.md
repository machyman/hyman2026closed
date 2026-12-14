# Blind check B (S52): transfer to primes for weights of bounded variation

Checker: a fresh Claude sub-agent (Opus, high effort) given only packet_BV_transfer.md. It could not write to its scratch folder, so the report below is the text it returned, recorded here as received.

All four statements check out: T1 to T4 are proved, and none is false as written. The harness would not let me write /home/claude/s52_blindB/report_B.md, so the full report is below and nothing was saved there. I read only the packet file and opened nothing else under /mnt/user-data/outputs.

## Verdicts

| | Verdict | Constants |
|---|---|---|
| T1 | **Proved** | Absolute, and uniform in η and s. Any c < c_0·√(ln10/2) works; a finer split of the decades gives any c < c_0·√ln10. |
| T2 | **Proved**, with the **same** C and c as T1 | It is the Koksma inequality: \|P_f − ρ_f\| ≤ Var(f)·D_N, where D_N is the left side of T1. Uniform in η. |
| T3 | **Proved** (true as stated) | f = 1_A with A = {S(p) : p prime} gives \|P_f − ρ_f\| = 1 for every N. No bound in ‖f‖_∞ alone holds, even for continuous f. |
| T4 | **Proved** | The transfer error is uniform in η. The b_n = b_n(η,f) and the O_M constants are those of ρ_f. |

Two points need care:
- **The pointwise definition of Var is essential to T2.** Under essential variation, T2 is false.
- **T2 needs no new constants.** It holds with the C and c of T1, so the packet's allowance that they "may differ" is unnecessary.

I also checked the parenthetical premise in T4, that ρ_f has an all-orders expansion for bounded measurable f. It is correct; a sketch is under T4.

**Notation.**
- L(x) = ∫_2^x dt/ln t = li(x) − li(2), so I_1(N) = L(N).
- μ_N = (1/π(N)) Σ_{p≤N} δ_{S(p)}.
- ν_N is the push-forward of 1_{[2,N]}(t) dt/ln t under S, divided by L(N).

Both μ_N and ν_N are Borel probability measures on [1,10). Then P_f = ∫f dμ_N and ρ_f = ∫f dν_N. On each decade S is a smooth bijection, so ν_N is absolutely continuous. Write D_N = sup_{1≤s≤10} |μ_N[1,s) − ν_N[1,s)|, the left side of T1.

---

## T1: proved

**PNT in the form used.** For x ≥ 2,

|π(x) − L(x)| ≤ C_0 x e^{−c_0√ln x} + li(2) ≤ C_1 x e^{−c_0√ln x}.

The second inequality holds because x e^{−c_0√ln x} is continuous, positive and tends to ∞, so it has a positive minimum on [2,∞). Also, #{p < x} differs from π(x) by at most 1.

**Decomposition.** Fix s ∈ [1,10]. Since N < 10^{K+1}, only the decades k = 0..K matter. Define

- A(s) = #{p ≤ N : S(p) < s} = Σ_k #{p ∈ [10^k, s10^k) ∩ [2,N]},
- B(s) = I_{1_[1,s)}(N) = Σ_k ∫ over the same sets of dt/ln t.

In decade k, both endpoints of the interval lie in [10^k, 10^{k+1}].

- **Low decades, k ≤ K/2.** The crude bound |count − integral| ≤ 10^{k+1}(1 + 1/ln2) ≤ 3·10^{k+1} gives a total of at most 4·10^{K/2+1}.
- **High decades, K/2 < k ≤ K.** In each decade the count is a difference of π at the two endpoints, up to ±1 per endpoint, and the integral is the same difference of L. Every endpoint x satisfies x ≤ 10^{k+1} and ln x > (K/2) ln10. So the decade error is at most 2 + 2C_1·10^{k+1}·e^{−c_1√K}, with c_1 = c_0√(ln10/2). The total is at most 2(K+1) + 23·C_1·10^K·e^{−c_1√K}.

Hence, uniformly in s and η,

|A − B| ≤ E_K := 4·10^{K/2+1} + 2(K+1) + 23·C_1·10^K·e^{−c_1√K}.

**Normalisation.** Since B/L(N) ≤ 1,

|A/π(N) − B/L(N)| ≤ |A − B|/π(N) + |π(N) − L(N)|/π(N).

From L(N) ≥ (N−2)/ln N and the PNT bound, π(N) ≥ N/(3 ln N) for N ≥ N_0, with N_0 absolute. Also ln N < (K+1) ln10. So both terms are at most C·K·e^{−c_1√K}, which is at most C′e^{−c√K} for any c < c_1 once K ≥ K_0.

For 1 ≤ K < K_0, the left side of T1 is at most 1, since both ratios lie in [0,1]. Enlarging C to e^{c√K_0} covers these K. Only 10^K ≤ N < 10^{K+1} was used, so C and c are absolute and do not depend on η. ∎

**Numerical check** (η = 2.5, K = 3 to 6): D_N ≈ 1.7e−2, 5.7e−3, 1.2e−3, 5.9e−4.

---

## T2: proved, with T1's constants

**Claim.** |P_f − ρ_f| ≤ Var(f)·D_N ≤ C·Var(f)·e^{−c√K}.

1. **Closed initial segments.** For a < 10, [1,a] = ∩_n [1, a+1/n). Continuity from above of finite measures gives |μ[1,a] − ν[1,a]| ≤ D_N.
2. **Monotone g.** Let g be nondecreasing and bounded on [1,10), with G = sup g. Then g(x) − g(1) = ∫_{g(1)}^{G} 1[g(x) > u] du. The set {(x,u) : g(x) > u} is Borel, so Fubini gives
   ∫g dμ − ∫g dν = ∫_{g(1)}^{G} (μ{g>u} − ν{g>u}) du.
   Each {g > u} is an up-set, so its complement is ∅, [1,a) or [1,a]. Both measures have mass 1, so by Step 1 each integrand is at most D_N in absolute value. Hence |∫g dμ − ∫g dν| ≤ (G − g(1))·D_N.
3. **Pointwise Jordan decomposition.** Write f(x) = f(1) + P(x) − Nv(x), where P and Nv are the positive and negative variations of f on [1,x]. Both are nondecreasing and vanish at 1, and P + Nv = V_f[1,x]. Every finite partition of [1,10) lies in some [1,x] with x < 10, so sup P + sup Nv = Var(f). The constant f(1) cancels because both measures have mass 1. Step 2 applied to P and to Nv gives |P_f − ρ_f| ≤ Var(f)·D_N. ∎

**Where pointwise is used.** μ_N is atomic on the countable set {S(p)}, so P_f sees the values of f at individual points. Step 3 needs the pointwise variations to control them. With essential variation, T2 is false: f = 1_{{S(p)}} has essential variation 0, yet P_f − ρ_f = 1. Under the packet's definition that f has Var = ∞, so T2 is vacuous for it.

**Constants.** They are those of T1, independent of η and of f apart from the factor Var(f).

**Numerical check.** For f = 1_[1,3) + 5·1_{x_0}, with x_0 the significand of the largest prime ≤ N, the observed |P_f − ρ_f| was 2.0e−2, 2.7e−3, 2.5e−4 and 2.9e−5 for K = 3 to 6. Each value is below Var·D_N.

---

## T3: proved (true)

Let A = {S(p) : p prime} and f = 1_A. A is countable, hence Borel and Lebesgue-null, so f is bounded and measurable. For every N:
- P_f = 1, since every prime has its significand in A;
- ρ_f = ν_N(A) = 0, since ν_N is absolutely continuous.

So the gap stays at 1 for all K, and no bound of the form C(f)·ε(K) with ε(K) → 0 can hold. This f is not of bounded variation under the pointwise definition.

**Stronger remark.** Fix K and ε > 0. Take a continuous f with 0 ≤ f ≤ 1 that equals 1 at the finitely many points S(p), p ≤ N, and is supported in neighbourhoods of total ν_N-measure below ε. Then P_f − ρ_f > 1 − ε. So no rate bounded by ‖f‖_∞ alone holds, even for continuous f; some regularity norm, such as Var, is needed.

---

## T4: proved

**Hypothesis.** For each M, ρ_f = Σ_{n≤M} b_n λ^{−n} + O_{M,η,f}(λ^{−M−1}).

**Proof.** By T2, |P_f − ρ_f| ≤ C·Var(f)·e^{−c√K}. Since λ ≤ (K+1) ln10, the quantity λ^{M+1}·e^{−c√K} is bounded in K by an absolute A_M. So the difference is O_M(Var(f)·λ^{−M−1}) for every M, and P_f has the same expansion with the same b_n. The extra error term is uniform in η. ∎

**Premise check: true.** Substitute t = N e^{−u}. Since S(N e^{−u}) = S(η e^{−u}),

I_f/N = ∫_0^{λ−ln2} f(S(ηe^{−u})) e^{−u} (λ−u)^{−1} du.

For u ≤ λ/2, expand (λ−u)^{−1} in powers of u/λ. The range u > λ/2 contributes O(e^{−λ/2}). This gives

I_f/N = Σ_{n≤M} m_n λ^{−n−1} + O_M(‖f‖_∞ λ^{−M−2}), with m_n(η,f) = ∫_0^∞ f(S(ηe^{−u})) u^n e^{−u} du.

Since m_0(1) = 1, dividing by the series for I_1 gives an expansion of ρ_f with b_0 = m_0(η,f).
- The b_n depend on η and f.
- The error constants depend only on M and ‖f‖_∞, so they are uniform in η.
- The series is only asymptotic: m_n grows like n!.

---

## Summary of dependence

- **Pointwise definition of f:** used in T2 Step 3. It is also what keeps T3's counterexample outside T2.
- **η:** no constant in T1 or T2 depends on it, since only 10^K ≤ N < 10^{K+1} was used. In T4 the b_n depend on η, but the transfer error does not.

Files are in /home/claude/s52_blindB:
- chk.py
