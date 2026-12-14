# N2 blind report: truncation of the li-model series near its least term

(Saved verbatim from the blind same-family reviewer, S37c, 2026-12-03. Scripts were in the reviewer's own folder /home/claude/n2_blind/: main_table.py, limit_D.py, constants.py, residual.py.)

**Verdict.**
- **The claim is true.** It holds for every K ≥ 1 and every η ∈ [1,10) with C = 31.3F + 6.1T, where T = sup|t_n| from (b).
- **The order λ/N is sharp.** (N/λ)·(error) tends to a constant D(f,η). D is nonzero for both test functions, so the order cannot be improved to √λ/N in general.
- **Source of the error.** The O(1) lower-endpoint constants in I_f and I: the cutoff t = 2 and the pole of 1/ln t at t = 1. The series never sees them. Dividing by I(N) ≈ N/λ turns them into λ/N.

---

## 1. Proof

**Notation.**
- x = 1/λ, M = ⌊λ⌋, θ = λ − M ∈ [0,1).
- λ ≥ ℓ = ln 10 = 2.3026, because N ≥ 10. Hence M ≥ 2 and M/λ ≥ 1 − 1/ℓ = 0.5657.
- c_n = n!/λ^n. This sequence is non-increasing for n ≤ M because c_{n+1}/c_n = (n+1)/λ ≤ 1.
- A_M = Σ_{n<M} n! μ_n x^n, B_M = Σ_{n<M} n! x^n, P_M = Σ_{n<M} b_n x^n.

**Step 0: exact remainder.** Put t = N e^{-u}, so dt/ln t = N e^{-u} du/(λ−u) and u runs over [0, λ − ln 2]. Write 1/(λ−u) = Σ_{n<M} u^n/λ^{n+1} + (u/λ)^M/(λ−u). Then change variable to v = λ − u = ln t. Because η e^{-λ} = 10^{-K}, we have g(λ−v) = f(S(e^v)) =: φ(v). So φ has period ℓ and does not depend on η or K. The result is

  I_f(N) = (N/λ)·A_M + E_f,  E_f = ∫_{-∞}^{λ} φ(v)·[w(v) − e^v·1_{v<ln 2}]/v dv,  w(v) = e^v(1 − v/λ)^M.

The bracket is O(v) at v = 0, so the integrand is regular there. The same holds for f ≡ 1: I(N) = (N/λ)·B_M + E_1.

I checked this identity numerically. Direct quadrature of the E_f integral agrees with I_f − (N/λ)A_M to 12 digits at K = 8 and K = 20, for both test functions.

**Step 1: ratio algebra.**
ρ − A_M/B_M = (B_M·E_f − A_M·E_1)/(B_M·I(N)).

We have B_M ≥ 1 and |A_M|/B_M ≤ F, since |μ_n| ≤ F and the weights are positive. Also I(N) ≥ (N−2)/λ ≥ 0.8·N/λ. Therefore

  |ρ − A_M/B_M| ≤ (|E_f| + F·|E_1|)·λ/(0.8·N).

**Step 2: |E_f| ≤ 15.45F and |E_1| ≤ 9.59.** Split the v-range into [−1,1], [1,λ] and (−∞,−1].

*(i) The piece on [−1,1].*
- On [−1, ln 2): the mean-value theorem gives |(1−v/λ)^M − 1| ≤ |v|·(M/λ)(1+1/λ)^{M−1} ≤ e|v|. So |kernel| ≤ e^{v+1}, and this part contributes at most 2e − 1 = 4.437.
- On [ln 2, 1]: w(v) ≤ e^{θv/λ} ≤ e^{1/ℓ} = 1.544. This part contributes at most 1.544·ln(1/ln 2) = 0.566.
- Total: at most 5.01F.

*(ii) The two outer pieces.* Write φ = φ̄ + φ̃, where φ̄ is the mean of φ over one period and φ̃ has mean zero. The antiderivative Φ̃ of φ̃ is periodic, and |Φ̃| ≤ Fℓ/2: on one period |Φ̃(v)| ≤ 2F·v(ℓ−v)/ℓ. Integration by parts then gives, for any ψ of bounded variation,

  |∫_a^b φ̃ψ| ≤ (Fℓ/2)·(|ψ(a)| + |ψ(b)| + TV(ψ)).

- On [1,λ], take ψ = w/v. The log-derivative of w is 1 − M/(λ−v) ≤ 0 there, because λ − 1 < M. So ψ is decreasing, with ψ(1) ≤ 1.544 and ψ(λ) = 0. Bound: 1.544·ℓF = 3.56F.
- On (−∞,−1], take ψ = (w − e^v)/v. Both w(−s)/s and e^{−s}/s decrease in s, and w(−1) ≤ 1. So |ψ(−1)| ≤ 0.632 and TV(ψ) ≤ 1.368. Bound: ℓF = 2.30F.

*(iii) The mean part.* It equals φ̄·E_mean, where

  E_mean = ∫_1^λ w(s)/s ds − ∫_1^∞ w(−s)/s ds + E_1(1),  with E_1(1) = 0.2194 the exponential integral.

Split at A = √λ, and put x = s/λ ≤ λ^{−1/2} ≤ 0.659.
- On [1,A]: Δ = ln w(s) − ln w(−s) = 2θs/λ − 2M(artanh x − x). Hence |Δ| ≤ 2s/λ + 1.178·s³/λ².
- On [1,A] also max(w(s), w(−s)) ≤ e^{0.659} = 1.933.
- So ∫_1^A |w(s) − w(−s)|/s ≤ 1.933·2.393/√λ ≤ 3.05.
- Tail of w(s): ln w(s) ≤ 1 − 0.2829·s²/λ, so the tail is at most (e/2)·E_1(0.2829) = 1.29.
- Tail of w(−s): ln w(−s) ≤ −0.0943·s²/λ for s ≤ λ, and ≤ −0.307·s for s ≥ λ. So the tail is at most 0.938 + 0.369 = 1.31.
- The two tails are nonnegative and enter with opposite signs, so their difference is at most 1.31.
- Total: |E_mean| ≤ 3.05 + 1.31 + 0.22 = 4.58.

Summing: |E_f| ≤ (5.01 + 4.58 + 3.56 + 2.30)·F = 15.45F. For f ≡ 1 there is no oscillating part, so |E_1| ≤ 9.59. Step 1 then gives

  |ρ − A_M/B_M| ≤ 31.3·F·λ/N.

**Step 3: Cauchy-product truncation.** The relation Σ_j b_j (n−j)! = n! μ_n is equivalent to the packet's definition of t_n. It gives

  A_M − B_M·P_M = −Σ_{k≥M} x^k · Σ_{i+j=k; i,j<M} i!·b_j.

Each term is bounded by c_i·c_j·T. Order each pair so that j ≥ i; then j ≥ M/2. Since c is monotone, the pair sum is at most

  2·Σ_{m=1}^{⌊M/2⌋} (M−2m+1)·c_m·c_{M−m} = 2·c_M·σ_M,  where σ_M = Σ_{m=1}^{⌊M/2⌋} (M−2m+1)/C(M,m).

- σ_M ≤ 1.13 for all M. This is exact rational arithmetic for M ≤ 400 (maximum 1.1214, at M = 8). For M > 400 an elementary bound gives σ_M ≤ 1.013.
- Stirling's bound gives c_M ≤ √(2π)·e^{1/24 + 1/λ}·√λ/N ≤ 4.04·√λ/N. Numerically the supremum of c_M·N/√λ is 2.58.

So |A_M/B_M − P_M| ≤ 9.13·T·√λ/N ≤ 6.1·T·λ/N.

**Conclusion.** |ρ_f(η10^K) − P_M| ≤ (31.3F + 6.1T)·λ/N for every K ≥ 1 and every η ∈ [1,10).

**What the proof uses.**
- f bounded and measurable (through F).
- Periodicity of φ (equivalently of g). This is what gives the bounded antiderivative Φ̃ and the cancellation of the mean part between v > 0 and v < 0. Without periodicity, the pieces ∫_1^λ φw/v and ∫_{−∞}^{−1} φ(w − e^v)/v are each of size about ±φ̄·(1/2)·ln λ, and the argument would only give O(λ·ln λ/N).
- Fact (b), sup|t_n| = T < ∞, used only in Step 3.
- Facts (a) and (c), and any continuity or bounded variation of f, are not used.
- η enters only through T and through N ≥ 10.

The constants are crude. The observed maximum of |err| = |ρ − P_M|·N/λ over 1 ≤ K ≤ 60 is 0.823 for 1_[1,2) and 0.039 for 1_[9,10).

## 2. Sharpness

**Rigorous part (argument sketched).** As K → ∞, w_λ(v) → 1 pointwise.
- The piece on [−1,1] converges by dominated convergence; its kernel is bounded uniformly in λ.
- The oscillating pieces converge after integration by parts. On [1,A] use dominated convergence; beyond A the contribution is at most Fℓ·1.544/A uniformly in λ.
- The mean part converges because E_1(λ) → −li(2). This is the classical fact that the optimally truncated li series has remainder tending to 0. It also follows from the Δ estimate above, splitting at λ^{0.6}.

Hence (N/λ)·(ρ − P_M) → D(f,η), with

  D(f,η) = E_∞(f) + μ_0·li(2) = E_∞(f − μ_0),
  E_∞(h) = lim_{T→∞} [ ∫_{1/T}^{2} h(S(t))·(1−t)/(t ln t) dt + ∫_2^T h(S(t)) dt/(t ln t) ],
  μ_0 = (1/η)·∫_0^η f(S(s)) ds.

D vanishes for constant f; in that case ρ ≡ 1 and the error is 0. For fixed η, D vanishes only on the hyperplane {D(·,η) = 0}. Off that hyperplane, λ/N is the true order and √λ/N is false.

**Closed forms for η = 1** (a = log₁₀2, c = log₁₀9, γ = Euler's constant):
- E_∞(1_[1,2)) = ln(ℓ·sin(πa)/π) + γ − li(2) − Σ_{k≥1} [li(2·10^{−k}) − li(10^{−k})] = −0.932960.
- E_∞(1_[9,10)) = ln(π/sin(πc)) − ln ℓ − γ + li(0.9) − Σ_{m≥2} [li(10^{1−m}) − li(9·10^{−m})] = −0.094724.

A brute-force symmetric decade sum agrees, converging like 1/K′.

**Limits:**
- D(1_[1,2), 1) = −0.8168307.
- D(1_[9,10), 1) = +0.0214052. This is small but clearly nonzero.

**What produces the error.** The series comes entirely from t near N, the endpoint u = 0. The true integrals start at t = 2 and pass the region t ≈ 1, where 1/ln t has its pole. The O(1) constants E_∞(f) and −li(2) belong to that bottom region. In the ratio ρ they cancel only partly, leaving D·λ/N.

**Next term: heuristic, supported by numerics, not proved.** The data fit

  E_1 = −li(2) + √(2π/λ)·(θ − 1/3) + o(λ^{−1/2})  (the classical li terminant),
  E_f − E_∞(f) ≈ L_f·√(2π/λ)·(θ − 1/3).

So the error is approximately (λ/N)·[D + √(2π)·τ·(θ − 1/3)·λ^{−1/2} + O(1/λ)], with τ = L_f − t_0. The √λ/N part is the size of the least term, as expected. A rigorous O(√λ/N) remainder after subtracting D·λ/N would need an O(λ^{−1/2}) rate for E_f → E_∞. I did not prove that rate; my crude argument gives only o(1).

## 3. Numerical check (η = 1)

**Method.**
- ρ_f = I_f/I. I_f is computed as exact decade sums of li, and I = li(N) − li(2).
- μ_n = Σ_k P(n+1; interval endpoints) uses the regularized incomplete gamma function. On u, g = 1 exactly on ((k+1−log₁₀β)ℓ, (k+1−log₁₀α)ℓ].
- t_n comes from the triangular recursion, and b_n = n!·t_n.
- Working precision was 100 digits. Rerunning at 140 digits reproduced every printed digit.

**Values of (ρ − P_M)·N/λ:**

| K | λ | M | θ | f = 1_[1,2) | f = 1_[9,10) |
|---|---|---|---|---|---|
| 4 | 9.21034 | 9 | 0.210 | −0.753246604606259 | 0.0310132154707915 |
| 8 | 18.4207 | 18 | 0.421 | −0.765057195079802 | 0.0178703861851620 |
| 12 | 27.6310 | 27 | 0.631 | −0.761869581620623 | 0.0117813833320709 |
| 16 | 36.8414 | 36 | 0.841 | −0.756075223355011 | 0.00739459663490943 |
| 20 | 46.0517 | 46 | 0.052 | −0.817378399164191 | 0.0268310500039390 |
| 24 | 55.2620 | 55 | 0.262 | −0.805740818716174 | 0.0219605261544654 |
| 28 | 64.4724 | 64 | 0.472 | −0.795416620495385 | 0.0177920732875367 |
| 44 | 101.314 | 101 | 0.314 | −0.809055002838206 | 0.0210679610619426 |
| 60 | 138.155 | 138 | 0.155 | −0.817517440205919 | 0.0233348070198951 |

**Reading the table.**
- Both columns stay bounded and drift toward D = −0.81683 and D = +0.02141.
- The scatter around D is of size λ^{−1/2} and follows θ. The term (err − D)·√λ stays within about [−0.02, 0.46] for 1_[1,2) and [−0.11, 0.04] for 1_[9,10).
- The Cauchy-truncation part (A_M/B_M − P_M)·N/λ is small and shrinks: −0.0016 and +0.0007 at K = 28.
- E_1 ranges from −0.835 to −1.149 and approaches −li(2) = −1.0452.
- The background facts look consistent: t_n stays bounded, and t_138 = 0.18758 approaches τ = 0.18992 for 1_[1,2) (t_138 = −0.06432 vs τ = −0.06535 for 1_[9,10)).

## 4. Literature

- Optimal truncation of the li/Ei asymptotic series, with remainder of order the least term and the (θ − 1/3) terminant, is classical. I believe it goes back to Stieltjes (1886) and is treated in Dingle (1973), Berry–Howls hyperasymptotics and Boyd's 1999 survey. I am citing these from memory and have not checked them.
- The present result is not known to me. That covers truncating the ratio series for ρ_f near its least term, the λ/N bound, and the lower-endpoint constant D(f,η) that makes it sharp.
