# Statements for independent checking: a square-root bound, with no hypothesis on the zeros of zeta, for the leading-digit remainder of the primes on 10^4 ≤ N ≤ 10^19

**Date:** 2026-12-19. **Version of the source paper:** hyman2026closed v1_42_1.

## 1. Definitions

All logarithms are natural.

1. π(x) is the number of primes p ≤ x, for real x.
2. li(x) is the principal-value integral of 1/log t from 0 to x. In particular li(2) = 1.0451637801… .
3. The leading digit of a real t ≥ 1 is the digit d ∈ {1, …, 9} with d·10^k ≤ t < (d+1)·10^k for some integer k ≥ 0.
4. For a digit d and a real N > 2:
   - π_d(N) is the number of primes p ≤ N whose leading digit is d;
   - I_d(N) is the integral of 1/log t over the set of t ∈ [2, N] whose leading digit is d;
   - I(N) = li(N) − li(2), the integral of 1/log t over all of [2, N];
   - r_d(N) = I_d(N)/I(N);
   - G_d(N) = π_d(N)/π(N) − r_d(N).
5. U(x) = (√x / log x)·(1.95 + 3.9/log x + 19.5/(log x)²), for x > 1.
6. For a real N ≥ 10, K = ⌊log₁₀ N⌋.

## 2. Facts that may be assumed

- **F1.** J. Büthe, "An analytic method for bounding ψ(x)", *Math. Comp.* 87 (2018), no. 312, 1991–2009, doi:10.1090/mcom/3264, Theorem 2, inequalities (1.9) and (1.10), in the published version:
  - (1.9): li(x) − π(x) ≤ U(x) for 2 ≤ x ≤ 10^19;
  - (1.10): li(x) − π(x) > 0 for 2 ≤ x ≤ 10^19.

  The checker should confirm at the source that this is the statement printed there, with these constants and this range, and say which version (published or preprint) was consulted.
- **F2.** The values π(n) for integers n ≤ 10^4, from any reliable table or computation.
- **F3.** The values π(m·10^k) for 1 ≤ m ≤ 9 and 1 ≤ k ≤ 18, as listed in the table of Section 5. Claims 1 and 3 do not use F3; Claims 2, 4, 5, 6 and 7 do.
- **F4** (Claim 5 only). For each K = 14, 15, 16, 17, 18, there are functions F_d(η) and Φ_d(η) of η = N/10^K such that, for every digit d and every real N with 10^K ≤ N < 10^(K+1),

  K²·|r_d(N) − F_d(η) − Φ_d(η)/K| ≤ m_K,

  with m_14 = 0.0523562, m_15 = 0.0519079, m_16 = 0.0515295, m_17 = 0.0512059, m_18 = 0.0509262.

## 3. Claims

**Claim 1.** For every real N with 10^4 ≤ N ≤ 10^19 and every digit d,

  √N · |G_d(N)| ≤ 3.59,

using only F1 and F2.

**Claim 2.** For every real N with 10^4 ≤ N ≤ 10^19 and every digit d,

  √N · |G_d(N)| ≤ 1.84,

using F1, F2 and F3.

**Claim 3.** Using only F1 and F2, the bound of Claim 1 holds in the sharper form √N·max_d |G_d(N)| ≤ a_K for 10^K ≤ N ≤ 10^(K+1), with the values a_K below. Here K ranges over 4, …, 18, and the interval for K = 18 is [10^18, 10^19].

| K | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a_K | 2.53 | 3.29 | 3.54 | 3.59 | 3.56 | 3.51 | 3.46 | 3.42 | 3.39 | 3.36 | 3.34 | 3.32 | 3.31 | 3.29 | 3.28 |

**Claim 4.** (a) The largest value of √N·|G_d(N)| over the 135 points N = m·10^K (1 ≤ m ≤ 9, 4 ≤ K ≤ 18) and the nine digits is 0.7633 to four decimals, attained at N = 4·10^5 and d = 3. (b) At the fifteen points N = 10^K, 4 ≤ K ≤ 18, the quantity √N·max_d |G_d(N)| lies between 0.2906 and 0.7171, with the smallest value at K = 8 and the largest at K = 7 (for d = 9). Both parts use F2 and F3.

**Claim 5.** For K = 14, …, 18 and the bounds b_K of Claim 6, write s_K = m_K + K²·b_K·10^(−K/2). Then max_K s_K < 0.0525. Consequently, if F4 holds, then for every real N with 10^14 ≤ N < 10^19 and every digit d,

  K²·|π_d(N)/π(N) − F_d(η) − Φ_d(η)/K| ≤ 0.0525,  η = N/10^K.

**Claim 6.** Using F1, F2 and F3, √N·max_d |G_d(N)| ≤ b_K for 10^K ≤ N ≤ 10^(K+1), with the values b_K below (the interval for K = 18 is [10^18, 10^19]).

| K | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b_K | 1.72 | 1.84 | 1.44 | 1.54 | 1.54 | 1.32 | 1.49 | 1.46 | 1.37 | 1.25 | 1.39 | 1.37 | 1.27 | 1.33 | 1.41 |

**Claim 7.** At each of the 162 points x of the table in Section 5 and at x = 2, 3, …, 9 (170 points in all), 0 < li(x) − π(x) ≤ 0.868·U(x). The largest ratio (li(x) − π(x))/U(x) is 0.8671 to four decimals, at x = 3·10^5.

## 4. What to return

For each claim, return one of: **verified**, **refuted** (with a counterexample: N, d and the value found) or **not checked**, and for each:

1. the method used, in enough detail to repeat it;
2. whether the arithmetic was certified (interval or ball arithmetic, exact rationals) or floating point, and at what precision;
3. for Claims 1, 2, 3 and 6, the largest value found and where it occurs (N and d). For each, say whether the constant could be lowered using the same facts, and if so, to what;
4. any point where a fact listed in Section 2 seemed insufficient, ambiguous or misquoted;
5. the code, with its environment and any seeds.

## 5. Table for F3 (and for x ≤ 10^4 in F2): π(m·10^k)

| x | π(x) |
|---|---|
| 1·10^1 | 4 |
| 2·10^1 | 8 |
| 3·10^1 | 10 |
| 4·10^1 | 12 |
| 5·10^1 | 15 |
| 6·10^1 | 17 |
| 7·10^1 | 19 |
| 8·10^1 | 22 |
| 9·10^1 | 24 |
| 1·10^2 | 25 |
| 2·10^2 | 46 |
| 3·10^2 | 62 |
| 4·10^2 | 78 |
| 5·10^2 | 95 |
| 6·10^2 | 109 |
| 7·10^2 | 125 |
| 8·10^2 | 139 |
| 9·10^2 | 154 |
| 1·10^3 | 168 |
| 2·10^3 | 303 |
| 3·10^3 | 430 |
| 4·10^3 | 550 |
| 5·10^3 | 669 |
| 6·10^3 | 783 |
| 7·10^3 | 900 |
| 8·10^3 | 1007 |
| 9·10^3 | 1117 |
| 1·10^4 | 1229 |
| 2·10^4 | 2262 |
| 3·10^4 | 3245 |
| 4·10^4 | 4203 |
| 5·10^4 | 5133 |
| 6·10^4 | 6057 |
| 7·10^4 | 6935 |
| 8·10^4 | 7837 |
| 9·10^4 | 8713 |
| 1·10^5 | 9592 |
| 2·10^5 | 17984 |
| 3·10^5 | 25997 |
| 4·10^5 | 33860 |
| 5·10^5 | 41538 |
| 6·10^5 | 49098 |
| 7·10^5 | 56543 |
| 8·10^5 | 63951 |
| 9·10^5 | 71274 |
| 1·10^6 | 78498 |
| 2·10^6 | 148933 |
| 3·10^6 | 216816 |
| 4·10^6 | 283146 |
| 5·10^6 | 348513 |
| 6·10^6 | 412849 |
| 7·10^6 | 476648 |
| 8·10^6 | 539777 |
| 9·10^6 | 602489 |
| 1·10^7 | 664579 |
| 2·10^7 | 1270607 |
| 3·10^7 | 1857859 |
| 4·10^7 | 2433654 |
| 5·10^7 | 3001134 |
| 6·10^7 | 3562115 |
| 7·10^7 | 4118064 |
| 8·10^7 | 4669382 |
| 9·10^7 | 5216954 |
| 1·10^8 | 5761455 |
| 2·10^8 | 11078937 |
| 3·10^8 | 16252325 |
| 4·10^8 | 21336326 |
| 5·10^8 | 26355867 |
| 6·10^8 | 31324703 |
| 7·10^8 | 36252931 |
| 8·10^8 | 41146179 |
| 9·10^8 | 46009215 |
| 1·10^9 | 50847534 |
| 2·10^9 | 98222287 |
| 3·10^9 | 144449537 |
| 4·10^9 | 189961812 |
| 5·10^9 | 234954223 |
| 6·10^9 | 279545368 |
| 7·10^9 | 323804352 |
| 8·10^9 | 367783654 |
| 9·10^9 | 411523195 |
| 1·10^10 | 455052511 |
| 2·10^10 | 882206716 |
| 3·10^10 | 1300005926 |
| 4·10^10 | 1711955433 |
| 5·10^10 | 2119654578 |
| 6·10^10 | 2524038155 |
| 7·10^10 | 2925699539 |
| 8·10^10 | 3325059246 |
| 9·10^10 | 3722428991 |
| 1·10^11 | 4118054813 |
| 2·10^11 | 8007105059 |
| 3·10^11 | 11818439135 |
| 4·10^11 | 15581005657 |
| 5·10^11 | 19308136142 |
| 6·10^11 | 23007501786 |
| 7·10^11 | 26684074310 |
| 8·10^11 | 30341383527 |
| 9·10^11 | 33981987586 |
| 1·10^12 | 37607912018 |
| 2·10^12 | 73301896139 |
| 3·10^12 | 108340298703 |
| 4·10^12 | 142966208126 |
| 5·10^12 | 177291661649 |
| 6·10^12 | 211381427039 |
| 7·10^12 | 245277688804 |
| 8·10^12 | 279010070811 |
| 9·10^12 | 312600354108 |
| 1·10^13 | 346065536839 |
| 2·10^13 | 675895909271 |
| 3·10^13 | 1000121668853 |
| 4·10^13 | 1320811971702 |
| 5·10^13 | 1638923764567 |
| 6·10^13 | 1955010428258 |
| 7·10^13 | 2269432871304 |
| 8·10^13 | 2582444113487 |
| 9·10^13 | 2894232250783 |
| 1·10^14 | 3204941750802 |
| 2·10^14 | 6270424651315 |
| 3·10^14 | 9287441600280 |
| 4·10^14 | 12273824155491 |
| 5·10^14 | 15237833654620 |
| 6·10^14 | 18184255291570 |
| 7·10^14 | 21116208911023 |
| 8·10^14 | 24035890368161 |
| 9·10^14 | 26944926466221 |
| 1·10^15 | 29844570422669 |
| 2·10^15 | 58478215681891 |
| 3·10^15 | 86688602810119 |
| 4·10^15 | 114630988904000 |
| 5·10^15 | 142377417196364 |
| 6·10^15 | 169969662554551 |
| 7·10^15 | 197434994078331 |
| 8·10^15 | 224792606318600 |
| 9·10^15 | 252056733453928 |
| 1·10^16 | 279238341033925 |
| 2·10^16 | 547863431950008 |
| 3·10^16 | 812760276789503 |
| 4·10^16 | 1075292778753150 |
| 5·10^16 | 1336094767763971 |
| 6·10^16 | 1595534099589274 |
| 7·10^16 | 1853851099626620 |
| 8·10^16 | 2111215026220444 |
| 9·10^16 | 2367751438410550 |
| 1·10^17 | 2623557157654233 |
| 2·10^17 | 5153329362645908 |
| 3·10^17 | 7650011911220803 |
| 4·10^17 | 10125681208311322 |
| 5·10^17 | 12585956566571620 |
| 6·10^17 | 15034102021263820 |
| 7·10^17 | 17472251499627256 |
| 8·10^17 | 19901908567967065 |
| 9·10^17 | 22324189231374849 |
| 1·10^18 | 24739954287740860 |
| 2·10^18 | 48645161281738535 |
| 3·10^18 | 72254704797687083 |
| 4·10^18 | 95676260903887607 |
| 5·10^18 | 118959989688273472 |
| 6·10^18 | 142135049412622144 |
| 7·10^18 | 165220513980969424 |
| 8·10^18 | 188229829247429504 |
| 9·10^18 | 211172979243258278 |
