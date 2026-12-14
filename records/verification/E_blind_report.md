# S45 blind review report (verbatim)

Seat: fresh Claude sub-agent (Opus 5.5; same model family as the writer), packet `E_blind_packet.md` only. Received 2026-12-04. Scripts: /home/claude/e_blind/ (s45_main.py), mp.dps = 160.

---

## S45 blind review: the claim holds

I read only the packet. Scripts are in /home/claude/e_blind/ (main script: /home/claude/e_blind/s45_main.py), run with `python3 -I` at mp.dps = 160. Nothing was deleted.

**Verdict.** I prove the claim below from facts (a)–(c), and the numerics confirm it. R stays bounded in all three cases and tends to a value I derive in closed form, R_∞(θ). The control fails as it should: it grows like |D|·√λ.

### 1. Proof

**Notation.**
- P_f = Σ_{n<M} n! μ_n λ^{-n}, and P_1 is the same sum with f ≡ 1.
- Since n! μ_n = Σ_j b_j (n−j)!, the sum P_f is the truncated Cauchy product of Σ b_j λ^{-j} and Σ k! λ^{-k}.
- So P_f = B_M P_1 − Q, where Q = Σ_{j,k<M, j+k≥M} b_j k! λ^{-j-k}. This Q is the truncated-product remainder.
- With Δ := λ I(N)/N = P_1 + λ X_1, fact (b) gives the exact identity

  E := (N/λ)(ρ_f − B_M) = [e^λX_f − B_M e^λX_1 − e^λQ/λ] / Δ.

**Step 1: e^λX_f to order λ^{-1}. There is no 1/λ term.**

Define ψ̂(u) = e^u(1−u/λ)^M for u < λ and ψ̂(u) = 0 for u ≥ λ. Note that φ(s) = ψ̂(−s).

Subtract C_f from formula (b) piece by piece: [a,∞), [0,a] and [−a,0]. The constant a cancels completely, and

  e^λX_f − C_f = lim_{V→∞} ∫_{−V}^{V} G(u) H(u) du,  where H(u) = (ψ̂(u)−1)/u.

H is smooth at 0 and behaves like −1/u at ±∞.

Write G = L_f + G̃, where G̃ is periodic with mean zero.

*Constant part.* This gives L_f·r(λ), where r(λ) = PV∫ψ̂(u)/u du = ∫_0^∞(ψ̂(v) − φ(v))/v dv. Equivalently, r = li(N) − (N/λ)P_1, so e^λX_1 = −li(2) + r.

*Oscillating part.* This part is exponentially small:
- Let P(u) = ∫_0^u G̃. It is periodic and Lipschitz.
- Integrating by parts gives J = −∫P H'. The constant mean of P drops out because H(±∞) = 0.
- Expand in Fourier series with ω_n = 2πn/ℓ. Then J = Σ_{n≠0} c_n F(ω_n), where c_n are the Fourier coefficients of G̃ and |c_n| ≤ 2F.
- Here F(ω) = ∫e^{iωu}H du = −i∫_ω^∞ Ψ(s) ds, with Ψ the Fourier transform of ψ̂:
  Ψ(ω) = e^{(1+iω)λ} M! / (λ^M (1+iω)^{M+1}).
- Since e^λ M! λ^{-M} ≈ √(2πλ), we get |J| ≤ C·F·√λ·(1+ω_1²)^{−(M−1)/2}.
- Here ω_1 = 2π/ℓ = 2.72875 and 1 + ω_1² = 8.4461. So |J| = O(√λ e^{−1.067λ}).

Therefore e^λX_f = C_f + L_f r(λ) + O(e^{−cλ}) with c ≈ 1.067.

*Expansion of r, uniform in θ.*
- Put v = √λ x and M = λ − θ.
- In ln ψ̂ and ln φ, odd powers of x carry half-integer powers of λ, and even powers carry integer powers.
- Hence ψ̂ − φ = 2e^{even}·sinh(odd) contains only odd powers of λ^{−1/2}.
- The tails beyond v ≈ λ^{0.6} are exponentially small.
- Gaussian moments then give

  r(λ) = √(2π)(θ − 1/3)λ^{−1/2} + c_{3/2}(θ)λ^{−3/2} + O(λ^{−5/2}),
  with c_{3/2}(θ) = √(2π)(θ³/6 − θ/12 + 1/540).

So e^λX_f = C_f + L_f√(2π)(θ−1/3)λ^{−1/2} + 0·λ^{−1} + O(λ^{−3/2}).

The 1/λ coefficient is zero. Two facts force this: the parity structure of r, and the oscillating part being exponentially small.

**Step 2: size of the truncated-product remainder.**
- Group the terms of Q by j + k = M + p with p ≥ 0.
- Bound Σ 1/C(m,j) by its end terms, and use (M−1)! λ^{1−M} e^λ ≈ √(2πλ).
- This gives |e^λQ/λ| ≤ C·T·λ^{−3/2}.
- The two corners of the sum (j small, and k small) give the leading term:
  e^λQ/λ = √(2π)(t_1 + τ)λ^{−3/2} + O(λ^{−2}).
- Numerically, the ratio of e^λQ/λ·λ^{3/2} to √(2π)(t_1+τ) goes 1.07 → 1.02 as λ goes from 46 to 139.

**Step 3: the quotient.**
- From Step 1: E·Δ = C_f + li(2)B_M + (L_f − B_M) r − e^λQ/λ + O(e^{−cλ}).
- B_M = t_0 + t_1/λ + O(T λ^{−2}).
- Δ = Σ_{k<M} k! λ^{−k} + O(λ e^{−λ}) = 1 + 1/λ + 2/λ² + O(λ^{−3}), so 1/Δ = 1 − 1/λ + O(λ^{−2}).
- L_f − t_0 = τ, and C_f + li(2)t_0 = D. Hence

  E = D + √(2π)τ(θ−1/3)λ^{−1/2} + (li(2)t_1 − D)/λ + R_∞(θ)λ^{−3/2} + O(λ^{−2}),
  with R_∞(θ) = τ√(2π)(θ³/6 − θ/12 + 1/540) − √(2π)(t_1+τ)(θ + 2/3).

- Every bound is uniform for θ ∈ [0,1), so the claim holds with an implied constant depending only on f and η.
- The 1/λ coefficient has two sources: li(2)·t_1/λ from B_M, and −D/λ from 1/Δ.

**Constants used.**
- ℓ = ln 10 and a = ln 2
- li(2) = 1.0451637801174927848
- √(2π)
- ω_1 = 2π/ℓ = 2.72875
- c = ½ ln(1 + ω_1²) ≈ 1.067
- c_{3/2}(θ) and R_∞(θ) as above
- T from fact (a), and C_1 = −li(2) from fact (c)

### 2. Numerics

**How each quantity was computed.**
- μ_n came from exact Gamma-CDF sums over the u-intervals, for n ≤ 150.
- t_n came from the triangular inversion. As a check, t_0 = A_η to within 10^{−161}.
- I_f(N) is a sum of li differences over the decades; I(N) = li(N) − li(2).
- C_f is computed exactly from its three integrals: log-sums with nsum, quadrature, and sums of E1. Richardson and Euler–Maclaurin summation agree to 10^{−37}.
- R_ctrl is defined below in section 3. Rpred is R_∞(θ).

| Case | D | li(2)t_1 − D | Other constants |
|---|---|---|---|
| 1_{[1,2)}, η=1 | −0.8168306585 | 0.9529497141 | τ = 0.18991888455, t_1 = 0.13023705778, C_f = −0.93295996741 |
| 1_{[9,10)}, η=1 | 0.02140520932 | −0.1018133580 | τ = −0.06535362055, t_1 = −0.07693353920, C_f = −0.09472409959 |
| 1_{[1,2)}, η=2.5 | −0.4684427318 | 0.3689613299 | τ = −0.14341444878, t_1 = −0.09518259606, C_f as in case 1 |

**Case f = 1_{[1,2)}, η = 1**

| K | λ | θ | R | Rpred | R_ctrl |
|---|---|---|---|---|---|
| 20 | 46.0517 | 0.0517 | −0.46377 | −0.57766 | 5.0794 |
| 25 | 57.5646 | 0.5646 | −0.90480 | −0.99536 | 5.2926 |
| 30 | 69.0776 | 0.0776 | −0.50360 | −0.59940 | 6.2853 |
| 35 | 80.5905 | 0.5905 | −0.93489 | −1.01508 | 6.3980 |
| 40 | 92.1034 | 0.1034 | −0.53673 | −0.62112 | 7.3024 |
| 45 | 103.616 | 0.6163 | −0.96190 | −1.03461 | 7.3528 |
| 50 | 115.129 | 0.1293 | −0.56646 | −0.64281 | 8.1980 |
| 55 | 126.642 | 0.6422 | −0.98692 | −1.05395 | 8.2053 |
| 60 | 138.155 | 0.1551 | −0.59419 | −0.66446 | 9.0068 |

**Case f = 1_{[9,10)}, η = 1**

| K | θ | R | Rpred | R_ctrl |
|---|---|---|---|---|
| 20 | 0.0517 | 0.26192 | 0.25661 | 0.11666 |
| 25 | 0.5646 | 0.44950 | 0.44164 | 0.28709 |
| 30 | 0.0776 | 0.26951 | 0.26618 | 0.09161 |
| 35 | 0.5905 | 0.45605 | 0.45051 | 0.26390 |
| 40 | 0.1034 | 0.27818 | 0.27573 | 0.07275 |
| 45 | 0.6163 | 0.46364 | 0.45931 | 0.24575 |
| 50 | 0.1293 | 0.28722 | 0.28528 | 0.05755 |
| 55 | 0.6422 | 0.47163 | 0.46805 | 0.23075 |
| 60 | 0.1551 | 0.29643 | 0.29481 | 0.04484 |

**Case f = 1_{[1,2)}, η = 2.5**

| K | λ | θ | R | Rpred | R_ctrl |
|---|---|---|---|---|---|
| 20 | 46.968 | 0.9680 | 1.06168 | 0.95164 | 4.2721 |
| 25 | 58.481 | 0.4809 | 0.77209 | 0.69342 | 4.3544 |
| 30 | 69.994 | 0.9938 | 1.04371 | 0.96340 | 4.9628 |
| 35 | 81.507 | 0.5068 | 0.77044 | 0.70852 | 4.9996 |
| 40 | 93.020 | 0.0197 | 0.46083 | 0.41042 | 4.9788 |
| 45 | 104.533 | 0.5326 | 0.77571 | 0.72350 | 5.5651 |
| 50 | 116.046 | 0.0455 | 0.47041 | 0.42665 | 5.5167 |
| 55 | 127.558 | 0.5585 | 0.78413 | 0.73835 | 6.0748 |
| 60 | 139.071 | 0.0714 | 0.48198 | 0.44287 | 6.0063 |

**What the numbers show.**
- R is bounded in all three cases, including θ near 0 and near 1.
- R − Rpred shrinks like λ^{−1/2}. In case 1 it goes 0.114 → 0.070, and (R − Rpred)·√λ stays near 0.8. That is the expected λ^{−2} term of E.

**Diagnostics.**
- **No 1/λ term in e^λX_f.** The quantity e^λX_f − C_f − L_f r was computed directly from li and μ_n. It is 1.6e−23 at λ = 46, 2.4e−28 at λ = 58 and 4e−39 at λ = 81, about e^{−1.1λ}. At K = 55–60 it sits at about 1e−61 to 2e−61, which looks like a precision floor.
- **No λ^{−2} term in r.** λ·[λ^{3/2}(r − √(2π)(θ−1/3)λ^{−1/2}) − c_{3/2}(θ)] stays within ±0.017. This confirms c_{3/2} and that the λ^{−2} term is absent.
- **Check on D.** If D were off by δ, R would shift by about −δλ^{3/2}. Since R tracks Rpred to within 0.07 at λ^{3/2} ≈ 1600, D is right to about 1e−5 independently of how it was computed.

### 3. Control

Replacing (li(2)t_1 − D) by li(2)t_1 gives R_ctrl = R − D√λ exactly. So R_ctrl stays bounded only if D = 0.
- **Case 1** (D = −0.817): R_ctrl grows 5.08 → 9.01, and R_ctrl/√λ ≈ 0.75 → 0.77, approaching −D. Unbounded.
- **Case 3** (D = −0.468): R_ctrl grows 4.27 → 6.01, and R_ctrl/√λ ≈ 0.51, approaching −D. Unbounded.
- **Case 2** (D = 0.0214): the drift is slow because D is small, but it is clear when rows with the same θ-phase are compared. At small θ, R_ctrl falls 0.117 → 0.092 → 0.073 → 0.058 → 0.045, while R rises. R_ctrl − Rpred goes −0.140 → −0.250, which is −D√λ. Unbounded, as predicted.

### 4. Literature

The scalar piece, li(e^λ) minus its truncated series ≈ √(2π)(θ−1/3)λ^{−1/2}, is the classical near-optimal-truncation remainder of the exponential/logarithmic-integral series, in the Stieltjes (1886) and Dingle "terminant" tradition. I cannot confirm the next coefficient c_{3/2} = √(2π)(θ³/6 − θ/12 + 1/540) from memory.

The weighted statement for ρ_f − B_M, with the coefficients √(2π)τ(θ−1/3) and li(2)t_1 − D, is not known to me.

Nothing in this report came from the user's memory.
