# Final review, packet P33 (S58): a partial converse for leading-digit accuracy at decade endpoints

Independent cold check. Final version, 9 December 2026. This document supersedes
`S58_P33_separate_proof_report.pdf`.

**Bottom line.** T1, T2 and T3 are proved. Nothing is refuted. The audit of my first report
found no error in a verdict or in the logic of a proof. It found one avoidable dependency, one
loose region in a lemma, three numbers rounded or described too loosely, and two gaps in
coverage. All are repaired in Part B, and the proof of T1 now uses S1 exactly as the packet
states it.

---

# Part A. Audit of the first report

## A1. What the audit did

I re-derived every proof step from the packet's definitions, without leaning on the first
write-up. I compared every number in the report with the run logs. I looked for hypotheses used
but not stated, and for claims with no check behind them. I then ran one further check that the
audit showed was missing.

## A2. Accuracy findings

| # | Item | Finding | Action in Part B |
|---|---|---|---|
| 1 | Proposition 1 (explicit formula) | The first proof used the truncated explicit formula with a free height $T$. The packet's S1 gives only $T=x$. The report flagged this but did not remove it. | Reproved from S1 as stated. The price is a boundary term at $t=\lvert\gamma\rvert$, bounded by S2 and S3. The caveat is gone. |
| 2 | Lemma 3 (uniform expansion) | The region of analyticity ended exactly at $\operatorname{Re}s=s_1$, the endpoint of the Watson integral. Cauchy estimates at the endpoint need a margin. | Region widened to $\operatorname{Re}s\le s_2$ with $s_1<s_2<\sigma$. No conclusion changes. |
| 3 | Check 3 tolerance | Reported as "$\le5\times10^{-3}$". The log gives $4.91\times10^{-3}$ and $5.22\times10^{-3}$. | Stated as $\le5.3\times10^{-3}$. |
| 4 | Check 4(c) tolerance | Reported as "$10^{-14}$". The log gives $5.9\times10^{-14}$. | Stated as $\le6\times10^{-14}$. |
| 5 | Working precision | Reported as "25 to 30 digits unless stated", with nothing stated. Check 3 ran at 20 digits, Checks 4(f) and 4(g) at 16, Check 5 in double precision. | Precision listed per check. |
| 6 | Contour $\Gamma$ | The proof takes the detour of $\Gamma$ over $[\tfrac34,\tfrac54]$. The script used a detour over $[\tfrac12,\tfrac32]$. | The two contours are homotopic with no pole between them, so the integrals agree. Now said. |
| 7 | Pole index in T2 | The proof picks $k\in\{1,2\}$. The script tested $k=\pm1$. | Both choices are valid: $k=\pm1$ can fail together only if $\beta^*=\tfrac12$, and the script prints the distance from each ray to the lattice. Now said. |
| 8 | Recognition statement | Three papers are named from memory. I did not verify them, because the packet forbids searching. | Still flagged as unverified. See A5. |

Items I tested and found correct: the algebra of T3 (also solved by SymPy); the residue of
$A_d$ and its sign; the factor $2\pi i/\ell$ in the jump; the sign convention of $\operatorname{Ei}$;
the constants $c_1,c_2$; the identity $G_d\,\pi\,I=D_dI-I_dD$; the monotonicity of
$s+3(1-s)/(2-s)$; and the use of S3 at finitely many $\sigma$ only.

## A3. Completeness findings

| # | Gap | Status |
|---|---|---|
| 1 | The bridge identities for T1 (Check 4) were tested only at a zero on the critical line. T1 concerns $\beta>\tfrac12$. | **Closed.** Check 4 was rerun at the synthetic point $0.75+14.1347\,i$. All seven parts pass (Section 6). |
| 2 | The packet says to keep every script run. Two scripts were edited in place between runs, so superseded versions were overwritten. | **Partly closed.** `RUN_HISTORY.md` lists every run in order, its outcome, and the code that changed. The superseded files themselves were not kept. |
| 3 | Steps that involve infinitely many zeros have no numerical test: the tail estimate in Proposition 1, the continuation of $\Psi_{\rm other}$, Lemma 6 (atoms), and the Bohr mean. | **Open by nature.** No zero off the line is known, so these steps rest on proof alone. |
| 4 | Checks 3 and 4 use the first zero only (plus synthetic points). The packet suggested "one or two". | Check 1 uses two zeros. I judged a second zero unnecessary for Checks 3 and 4, since the identities are analytic in $\rho$. |
| 5 | Not examined: the forward direction (RH implies the bound), T3 for three or more points, other bases. | Outside the packet. Listed in Section 8. |

## A4. Confidence by statement

| Statement | Confidence | Why |
|---|---|---|
| T3 | Very high | Twelve lines of algebra, confirmed symbolically, with a control that detects the one real solution. |
| T2 | High | One explicit local computation. The predicted jump matches numerics to $O(\varepsilon)$, and three wrong residues are rejected. |
| T1 (i) | High | Short: Proposition 1, Lemma 3, a Bohr mean, then T2. |
| T1 (ii) | High, but it is the longest chain | The single-zero facts (Lemmas 4 and 5) are confirmed numerically at two points. The steps that sum over zeros (dominated convergence, identity theorem, Lemma 6) are standard but untestable. This is where a second reader would add most. |

## A5. Suggestions to strengthen

Done in this version:

1. Proposition 1 proved from S1 as stated.
2. Check 4 repeated off the critical line.
3. Tolerances and precisions corrected.
4. Run history written.

Recommended, not done:

1. **A second cold reader for Sections 5.3 and 5.4.** Ask for Lemma 5 to be written with every
   $\varepsilon$, and for an independent derivation of the jump.
2. **Compare the source proof against item 2 of Section 5.6.** Statement (ii) excludes only zeros
   with $10^{i\gamma'}\neq10^{i\gamma}$. Zeros with the same phase and other real parts put their
   cuts on the same ray, and their real parts may accumulate. Any proof of (ii) must deal with
   them. Lemma 6 does. If the source proof assumes the real parts are isolated, it has a gap that
   Lemma 6 closes.
3. **Sharpen the statements in the source.** T2 holds for all $\beta^*\in(0,1)$. T3 needs only the
   digits $1,\dots,7$. Remark 2 (a root of $p_2(w)=\tfrac19$ inside the strip) explains in one
   line why T1 rests on T2 and not on T3.
4. **Verify the three references in Section 1** and the equation numbers in Davenport before any
   of them reaches a manuscript. I did not look them up.
5. **State Lemma 3 with explicit constants** if a quantitative version of (ii) is wanted later.
6. **Extensions worth a look:** T3 for classes of three or more points; a version for real
   exponents $x=10^{K+\vartheta}$, where aliasing disappears.

---

# Part B. The final review

## 1. Recognition and independence

I do not recognize T1, T2 or T3 as published results. The tools are classical: the explicit
formula, Ingham's density theorem, Laplace transforms with Watson's lemma, the
Sokhotski-Plemelj jump, and Bohr mean values. From memory, and not verified, the published work
I know on leading digits of primes (Diaconis 1977; Cohen and Katz 1984; Luque and Lacasa 2009)
does not contain these statements.

One disclosure. The environment I run in lists, by title only, a manuscript of the author on
leading digits of primes and a Riemann hypothesis equivalence. I did not open it, any stored
note, or any earlier conversation, and I did not search the web. Everything below was derived
from the packet.

## 2. Verdicts

| Statement | Verdict | Comment |
|---|---|---|
| T1 (i), (ii), and the corollary | **Proved** | From S1, S2, S3 exactly as stated |
| T2 | **Proved** | Holds for every $\beta^*\in(0,1)$, not only $(\tfrac12,1)$ |
| T3 | **Proved** | Uses only the digits $1,\dots,7$ |

The proof of T1 is complete in its logic, and each estimate is given with its reason. It is
condensed: Watson's lemma, dominated convergence and the identity theorem are applied without
writing out every $\varepsilon$. T1 is a partial converse and no more. Section 5.6 names the one
step that an infinite family of zeros can block.

**Notation.** $\ell=\ln10$. Zeros are $\rho=\beta+i\gamma$, and sums over zeros count
multiplicity. I write $r_d(x)=I_d(x)/I(x)$ for the model proportion that the packet calls
$\rho_d(x)$. For $x>0$, $x^w=e^{w\ln x}$. For $\operatorname{Im}z\ne0$,
$\operatorname{Ei}(z)=\int_{-\infty+i\operatorname{Im}z}^{z}e^{u}u^{-1}\,du$ along the horizontal
line.

## 3. T3: proved

Let $\mathcal C\subset\rho_0+2\pi i\mathbb Z/\ell$ lie on $\operatorname{Re}s=\beta^*\in(0,1)$.
All its points share $q:=10^{\rho}$, and $\lvert q\rvert=10^{\beta^*}\in(1,10)$. Put
$c=(q-1)/9$. Then $c\ne0$ and $c\ne1$. Put $a_\rho=n_\rho/\rho\ne0$, $s=\sum_{\mathcal C}a_\rho$,
and

$$h(x)=\sum_{\rho\in\mathcal C}a_\rho x^{\rho},\qquad f(x)=h(x)-s\,c\,x .$$

Multiply T3's relation for the digit $d$ by $q-1$. It becomes $f(d+1)=f(d)$. The nine relations
sum to $0=0$ because $\sum_dp_d=1$, so at most eight are independent. The relations for
$d=1,\dots,7$ give $f(1)=f(2)=f(4)=f(8)$, that is

$$h(2^n)=s\bigl(1+(2^n-1)c\bigr),\qquad n=1,2,3. \tag{3.1}$$

**One point.** With $X=2^\rho$, (3.1) reads $X=1+c$ and $X^2=1+3c$. Hence $c^2=c$, which is
excluded.

**Two points** $\rho_1$ and $\rho_2=\rho_1+2\pi im/\ell$, $m\ne0$. Put $u_k=2^{\rho_k}$. Then
$u_1\ne u_2$, because $u_2/u_1=e^{2\pi im\log_{10}2}$ and $\log_{10}2$ is irrational. If $s=0$
then $a_2=-a_1$, and (3.1) with $n=1$ gives $u_1=u_2$. So $s\ne0$. Put $\alpha=a_1/s$, so
$\alpha\notin\{0,1\}$, and

$$\alpha u_1^n+(1-\alpha)u_2^n=1+(2^n-1)c\qquad(n=1,2,3).$$

Let $\mu=1+c$ and $\Delta=u_1-u_2$. From $n=1$: $u_1=\mu+(1-\alpha)\Delta$ and
$u_2=\mu-\alpha\Delta$. The second and third central moments of the two-point weight give

$$\alpha(1-\alpha)\Delta^2=(1+3c)-\mu^2=c(1-c),$$

$$\alpha(1-\alpha)(1-2\alpha)\Delta^3=(1+7c)-\mu^3-3\mu\,c(1-c)=c(1-c)(1-2c).$$

Since $c(1-c)\ne0$, division gives $(1-2\alpha)\Delta=1-2c$. Square it and use
$(1-2\alpha)^2=1-4\alpha(1-\alpha)$. Then $\Delta^2-4c(1-c)=(1-2c)^2$, so $\Delta^2=1$. If
$\Delta=1$ then $\alpha=c$ and $(u_1,u_2)=(2,1)$. If $\Delta=-1$ then $\alpha=1-c$ and
$(u_1,u_2)=(1,2)$. Either way $\lvert u_1\rvert\ne\lvert u_2\rvert$. But
$\lvert u_1\rvert=\lvert u_2\rvert=2^{\beta^*}$. This contradiction proves T3. $\square$

**Remark 1.** The excluded solution is real: $(u_1,u_2)=(2,1)$ is $\rho_1=1$, $\rho_2=0$, where
$h$ is affine. The hypothesis that does the work is the common real part in $(0,1)$.

**Remark 2.** For one digit alone the relation can hold. Numerically $p_2(w)=\tfrac19$ at
$w\approx0.41456+14.95769\,i$, inside the strip (Check 2D). So under the one-digit hypothesis of
T1 the leading coefficient $H'_{\mathcal C}(0)$ cannot be assumed nonzero. This is why T1 needs
T2 and not T3.

## 4. T2: proved, for every $\beta^*\in(0,1)$

Let $\Lambda=\rho_0+2\pi i\mathbb Z/\ell$, $P=1+2\pi i\mathbb Z/\ell$, $w_k=2\pi ik/\ell$ and
$t_k=1-w_k\in P$.

**F1. The poles of $A_d$.** $A_d(s)=b_d(1-s)/(10^{1-s}-1)$ is meromorphic with simple poles
exactly on $P$, and

$$R_k:=\operatorname*{Res}_{s=t_k}A_d=-\frac{b_d(w_k)}{\ell}\quad(k\ne0),\qquad R_0=-\log_{10}(1+1/d).$$

Every $R_k$ is nonzero. Indeed $b_d(w_k)=0$ would mean $e^{2\pi ik\log_{10}(1+1/d)}=1$, and
$\log_{10}(1+1/d)$ is irrational: if it were $a/b'$ with integers $a,b'\ge1$, then
$(d+1)^{b'}=d^{\,b'}10^{a}$, so $d^{\,b'}$ divides $(d+1)^{b'}$, so $d=1$, and $2^{b'}=10^{a}$ is
false. For $k\ne0$ the point $t_k$ is not a pole of $A$, whose only pole is $1$. It is not a
pole of $(\rho-\cdot)^{-1}$ or of $M_d(\rho-\cdot)$, whose poles lie on
$\operatorname{Re}=\beta^*<1$. This is the pole asked for in item 2 of the packet.

**F2.** For $\rho\in\mathcal C$, $10^{\rho-u}=q10^{-u}$. So $u\mapsto M_d(\rho-u)$ is meromorphic
with poles in $\Lambda$, and $\lvert M_d(\rho-u)\rvert\le C_K/\lvert\rho\rvert$ on compact
$K\subset\mathbb C\setminus\Lambda$, uniformly in $\rho\in\mathcal C$.

**F3.** $g_{\mathcal C}(\tau):=\sum_{\mathcal C}n_\rho/(\rho-\tau)$ converges locally uniformly
off $\mathcal C$, because $\sum\lvert n_\rho\rvert/\lvert\rho\rvert<\infty$. It is meromorphic
with residue $-n_\rho\ne0$ at each $\rho\in\mathcal C$. Since $\mathcal C\ne\emptyset$,
$g_{\mathcal C}\not\equiv0$.

**Continuation.** Let
$\Omega=\mathbb C\setminus\bigcup_{z\in\Lambda\cup P}\{\lambda z:\lambda\ge1\}$. It is a domain,
star-shaped about $0$. For $t\in\Omega$,

$$H_{d,\rho}(t)=t\int_0^1\Bigl[M_d(\rho-tx)\,A(t(1-x))-A_d(tx)\bigl(\rho-t(1-x)\bigr)^{-1}\Bigr]dx$$

is analytic. By F2 and F3 the series $H_{\mathcal C}=\sum n_\rho H_{d,\rho}$ converges locally
uniformly on $\Omega$, and $H_{\mathcal C}=F_{\mathcal C}*A-A_d*g_{\mathcal C}$ with
$F_{\mathcal C}:=\sum n_\rho M_d(\rho-\cdot)$.

**Choice of the pole.** The open segment $(0,t_k)$ meets $\Lambda$ only if
$\beta^*t_k\in\Lambda$, that is $k\beta^*+\gamma_0\ell/2\pi\in\mathbb Z$. If this held for $k=1$
and $k=2$, then $\beta^*\in\mathbb Z$. So for some $k\in\{1,2\}$ the segment $[0,t_k]$ misses
$\Lambda$. Fix it and write $t_0=t_k$, $R=R_k\ne0$. A small disc $D$ about $t_0$ meets no cut of
$\Omega$ except $\{\lambda t_0:\lambda\ge1\}$: only finitely many cuts enter a bounded set, and
$t_0$ lies on the cut from $z$ only if $z\in(0,t_0]$. (The same argument with $k=\pm1$ works
whenever $\beta^*\ne\tfrac12$. Check 3 uses $k=\pm1$ and prints the distance from each ray to
$\Lambda$.)

**The logarithm.** Write $A_d(u)=R/(u-t_0)+B(u)$ with $B$ analytic near $[0,t_0]$. The functions
$g_{\mathcal C}$, $F_{\mathcal C}$ and $A$ are analytic near $[0,t_0]$. For $t\in D$ off the cut,

$$(A_d*g_{\mathcal C})(t)=R\,g_{\mathcal C}(t-t_0)\operatorname{Log}\Bigl(1-\frac t{t_0}\Bigr)+R\int_0^t\frac{g_{\mathcal C}(t-u)-g_{\mathcal C}(t-t_0)}{u-t_0}\,du+(B*g_{\mathcal C})(t).$$

The last two terms are analytic in $D$, and so is $F_{\mathcal C}*A$. Hence

$$H_{\mathcal C}(t)=-R\,g_{\mathcal C}(t-t_0)\operatorname{Log}\Bigl(1-\frac t{t_0}\Bigr)+E(t),\qquad E\text{ analytic in }D. \tag{4.1}$$

**Conclusion.** If $H_{\mathcal C}\equiv0$ near $0$, then $H_{\mathcal C}\equiv0$ on $\Omega$.
Across the cut the logarithm in (4.1) jumps by $2\pi i$ and $E$ does not. So
$R\,g_{\mathcal C}(\eta t_0)=0$ for all small $\eta>0$, and then $g_{\mathcal C}\equiv0$, against
F3. The logarithmic branch cannot be cancelled: its coefficient is $-R\,g_{\mathcal C}$, the
other convolution is regular at $t_0$, and no relation among the weights makes $g_{\mathcal C}$
vanish. $\square$

**Remark 3.** The proof never uses $\beta^*>\tfrac12$. It uses $0<\beta^*<1$ and arbitrary
nonzero complex weights.

## 5. T1: proved

Throughout, $d$ and $b$ are as in T1, and $x=10^K$.

### 5.1 How the hypothesis becomes analytic information

Let $D_d(K)=\pi_d(10^K)-I_d(10^K)$, $D(K)=\pi(10^K)-I(10^K)$, $\alpha_K=10^{-K}I(10^K)$ and
$\alpha_{d,K}=10^{-K}I_d(10^K)$. Pure algebra gives

$$10^{-K}\,G_d(10^K)\,\pi(10^K)\,I(10^K)=D_d(K)\,\alpha_K-\alpha_{d,K}\,D(K). \tag{5.1}$$

Since $\pi$ and $I$ are of order $10^K/K$, the hypothesis $G_d(10^K)\ll10^{-Kb}$ says that the
right side of (5.1) is $\ll10^{K(1-b)}K^{-2}$.

**Lemma 2 (Laplace forms).** For a zero $\rho$ and $L>0$,

$$\operatorname{Ei}(\rho L)=e^{\rho L}\int_0^\infty\frac{e^{-Ls}}{\rho-s}\,ds,\qquad\text{so}\qquad\lvert\operatorname{Ei}(\rho L)\rvert\le\frac{e^{\beta L}}{\lvert\gamma\rvert L}.$$

For $j\ge1$,

$$u_\rho(j):=\operatorname{Ei}\bigl(\rho\ln((d+1)10^j)\bigr)-\operatorname{Ei}\bigl(\rho\ln(d\,10^j)\bigr)=10^{j\rho}\int_0^\infty e^{-j\ell s}\,b_d(\rho-s)\,ds.$$

Let $\Gamma$ run from $0$ to $+\infty$ along the real axis, except for the detour
$\tfrac34\to\tfrac34+\tfrac i4\to\tfrac54+\tfrac i4\to\tfrac54$. Then, with constants $c_1,c_2$,

$$I(10^K)=10^K\!\int_\Gamma e^{-K\ell s}A(s)\,ds+c_1,\qquad I_d(10^K)=10^K\!\int_\Gamma e^{-K\ell s}A_d(s)\,ds+c_2.$$

*Proof.* Substitute $v=\rho-s$ in the definition of $\operatorname{Ei}$. For the real integrals,
$\operatorname{li}(e^L)=e^L\int_\Gamma e^{-Ls}(1-s)^{-1}ds-i\pi$. The constants cancel in
differences, and $\sum_{j=1}^{K-1}10^{j(1-s)}=(10^{K(1-s)}-10^{1-s})/(10^{1-s}-1)$ on $\Gamma$.
The block $j=0$ and $\operatorname{li}(2)$ go into $c_1,c_2$. Checks 4a, 4b, 4c and 4f confirm
all four identities. (The script uses a wider detour, homotopic to this one.) $\square$

**Proposition 1.** Fix $\sigma\in(\tfrac12,1)$ and let $Z_\sigma$ be the zeros with
$\beta>\sigma$. Then $\sum_{Z_\sigma}1/\lvert\gamma\rvert<\infty$, and uniformly for $y\ge2$

$$\pi(y)-\operatorname{li}(y)=-\sum_{\rho\in Z_\sigma}\operatorname{Ei}(\rho\ln y)+O_\sigma\bigl(y^{\sigma}\ln y\bigr).$$

*Proof.* Put $a(s)=3(1-s)/(2-s)$ and $\kappa=1-a(\sigma)=(2\sigma-1)/(2-\sigma)>0$. By S3 at
$\sigma$, $\sum_{Z_\sigma}1/\lvert\gamma\rvert=2\int T^{-1}dN(\sigma,T)<\infty$. Split
$(\sigma,1]$ by $\sigma=\sigma_0<\dots<\sigma_J=1$ with mesh at most $\kappa/2$. The map
$s\mapsto s+a(s)$ decreases on $[\sigma,1]$, since its derivative $1-3/(2-s)^2$ is negative for
$s>2-\sqrt3$. Hence for every $i$

$$e_i:=\sigma_{i+1}+a(\sigma_i)-1\le\sigma+a(\sigma)-1+\tfrac\kappa2=\sigma-\tfrac\kappa2. \tag{5.2}$$

*Step 1.* With $\Pi(y)=\sum_{n\le y}\Lambda(n)/\ln n=\pi(y)+O(\sqrt y)$, partial summation gives

$$\Pi(y)-\operatorname{li}(y)=\frac{\psi(y)-y}{\ln y}+\int_2^y\frac{\psi(t)-t}{t\ln^2t}\,dt+O(1).$$

*Step 2.* Insert S1 at each $t$, with height $t$. The remainder contributes
$O(\ln y)+\int_2^yO(1/t)\,dt=O(\ln y)$. Every zero has $\lvert\gamma\rvert>14$, so the zero
$\rho$ enters the integral for $t>\lvert\gamma\rvert$ only. The zero terms are

$$-\sum_{\lvert\gamma\rvert<y}\frac1\rho\Bigl[\frac{y^\rho}{\ln y}+\int_{\lvert\gamma\rvert}^y\frac{t^{\rho-1}}{\ln^2t}\,dt\Bigr]=-\sum_{\lvert\gamma\rvert<y}\Bigl[\operatorname{Ei}(\rho\ln y)-\operatorname{Ei}(\rho\ln\lvert\gamma\rvert)+\frac{\lvert\gamma\rvert^{\rho}}{\rho\ln\lvert\gamma\rvert}\Bigr],$$

by integration by parts and $\frac{d}{dt}\operatorname{Ei}(\rho\ln t)=t^{\rho-1}/\ln t$.

*Step 3, the boundary terms.* By Lemma 2 each is at most
$2\lvert\gamma\rvert^{\beta-1}/\ln\lvert\gamma\rvert$. For the zeros with $\beta\le\sigma$, S2
gives $\sum_{\lvert\gamma\rvert<y}\lvert\gamma\rvert^{\sigma-1}\ll y^\sigma\ln y$. For the zeros
with $\sigma_i<\beta\le\sigma_{i+1}$, S3 at $\sigma_i$ and partial summation give
$\sum_{\lvert\gamma\rvert<y}\lvert\gamma\rvert^{\sigma_{i+1}-1}\ll y^{\max(e_i,0)}\ln^6y\ll y^\sigma$,
by (5.2).

*Step 4.* The zeros with $\beta\le\sigma$ and $\lvert\gamma\rvert<y$ contribute
$\sum\lvert\operatorname{Ei}(\rho\ln y)\rvert\le(y^\sigma/\ln y)\sum_{\lvert\gamma\rvert<y}1/\lvert\gamma\rvert\ll y^\sigma\ln y$
by S2.

*Step 5.* It remains to add the zeros of $Z_\sigma$ with $\lvert\gamma\rvert\ge y$. By S3 at
$\sigma_i$,

$$\sum_{\sigma_i<\beta\le\sigma_{i+1},\ \lvert\gamma\rvert\ge y}\frac{y^{\beta}}{\lvert\gamma\rvert\ln y}\ll y^{\sigma_{i+1}}\int_y^\infty\frac{N(\sigma_i,T)}{T^2}\,dT\ll y^{e_i}\ln^5y\ll y^\sigma.$$

Only S1 as stated, S2, and S3 at the finitely many $\sigma_i$ were used. $\square$

**The key display.** For $j\ge1$ neither $d\,10^j$ nor $(d+1)10^j$ is prime, and the block $j=0$
is bounded. So with $E=\pi-\operatorname{li}$,

$$D_d(K)=\sum_{j=1}^{K-1}\bigl[E((d+1)10^j)-E(d\,10^j)\bigr]+O(1).$$

Put $S_\rho(K):=\sum_{j=1}^{K-1}u_\rho(j)$ and

$$m_\rho(K):=S_\rho(K)\,\alpha_K-\alpha_{d,K}\operatorname{Ei}(\rho K\ell).$$

Proposition 1, (5.1) and the hypothesis give, for every $\sigma\in(\tfrac12,1)$ with
$\sigma\ge1-b$,

$$\sum_{\rho\in Z_\sigma}m_\rho(K)\ \ll\ K\,10^{K\sigma}\qquad(K\ge1). \tag{5.3}$$

The series converges absolutely, with $\lvert m_\rho(K)\rvert\ll10^{K\beta}/\lvert\gamma\rvert$.
Display (5.3) is the only place where the hypothesis on $G_d$ enters. Each term has size
$10^{K\beta}$ with $\beta>\sigma$, so (5.3) is a statement of cancellation.

**Lemma 3 (uniform expansion).** Fix $\sigma\in(\tfrac12,1)$. For every $M\ge1$ there is $C_M$
such that for all $\rho\in Z_\sigma$ and $K\ge2$

$$\Bigl\lvert10^{-K\rho}m_\rho(K)-\sum_{m=1}^{M}\frac{H^{(m)}_{d,\rho}(0)}{(K\ell)^{m+1}}\Bigr\rvert\le\frac{C_M}{\lvert\gamma\rvert K^{M+2}},\qquad\sup_{0\le t\le1-\sigma}\bigl\lvert H^{(m)}_{d,\rho}(t)\bigr\rvert\le\frac{C_m}{\lvert\gamma\rvert}.$$

*Proof.* Let $s_1=(2\sigma+1)/4$ and $s_2=(s_1+\sigma)/2$, so $1-\sigma<s_1<s_2<\sigma$. On
$\{-1\le\operatorname{Re}s\le s_2,\ \lvert\operatorname{Im}s\rvert\le1\}$ we have
$\lvert10^{\rho-s}-1\rvert\ge10^{\sigma-s_2}-1>0$ and
$\lvert\rho-s\rvert\ge\lvert\gamma\rvert/2$, so $\lvert M_d(\rho-s)\rvert\le C/\lvert\gamma\rvert$
there. By Lemma 2,

$$10^{-K\rho}S_\rho(K)=\int_0^{s_1}e^{-K\ell s}M_d(\rho-s)\bigl(1-10^{-(K-1)(\rho-s)}\bigr)ds+\sum_{j=1}^{K-1}10^{-(K-j)\rho}\int_{s_1}^{\infty}e^{-j\ell s}b_d(\rho-s)\,ds.$$

Both corrections are $O(K10^{-(K-1)s_1}/\lvert\gamma\rvert)$. Watson's lemma applies to
$\int_0^{s_1}e^{-K\ell s}M_d(\rho-s)\,ds$, to
$10^{-K\rho}\operatorname{Ei}(\rho K\ell)=\int_0^\infty e^{-K\ell s}(\rho-s)^{-1}ds$, and to
$\alpha_K$ and $\alpha_{d,K}$, with constants uniform in $\rho$ (Cauchy estimates on discs of
radius $s_2-s_1$). A product of two such expansions with coefficients $f^{(i)}(0)$ and
$g^{(j)}(0)$ has coefficients $\sum_{i+j=m-1}f^{(i)}(0)g^{(j)}(0)=(f*g)^{(m)}(0)$. This gives the
first bound. For the second, $H_{d,\rho}$ is analytic and $O(1/\lvert\gamma\rvert)$ on a fixed
complex neighbourhood of $[0,1-\sigma]$, because $\operatorname{Re}u\le s_2$ on the path of
integration; then use Cauchy's estimate. Check 4d confirms the expansion to relative error
$10^{-15}$ at $K=160$, $M=8$, on and off the critical line. $\square$

### 5.2 Proof of (i)

Suppose (i) fails: for some $\delta>0$ no zero has $\Theta-\delta<\beta<\Theta$. Shrink $\delta$
so that $\sigma:=\Theta-\delta>1-b\ge\tfrac12$. Then $Z_\sigma$ is nonempty and all its zeros have
$\beta=\Theta$. In particular $\tfrac12<\Theta<1$. Group $Z_\sigma$ into alias classes
$\mathcal C$ with angles $\theta_{\mathcal C}=\gamma\ell\bmod2\pi$. Different classes have
different angles. Divide (5.3) by $10^{K\Theta}$ and use Lemma 3. For every $M$,

$$\sum_{m=1}^{M}\frac{f_m(K)}{(K\ell)^{m+1}}=O(K^{-M-2}),\qquad f_m(K):=\sum_{\mathcal C}H^{(m)}_{\mathcal C}(0)\,e^{iK\theta_{\mathcal C}},\qquad\sum_{\mathcal C}\bigl\lvert H^{(m)}_{\mathcal C}(0)\bigr\rvert<\infty.$$

Induct on $M$. If $H^{(m)}_{\mathcal C}(0)=0$ for all $\mathcal C$ and all $m<M$, then
$f_M(K)=O(1/K)\to0$. For each class the Bohr mean gives

$$H^{(M)}_{\mathcal C}(0)=\lim_{N\to\infty}\frac1N\sum_{K=1}^{N}f_M(K)\,e^{-iK\theta_{\mathcal C}}=0,$$

because $\frac1N\sum_{K\le N}e^{iK(\theta'-\theta)}\to0$ for $\theta'\not\equiv\theta$ and the
series converges absolutely. So every Taylor coefficient of every $H_{\mathcal C}$ vanishes at
$0$. That contradicts T2 with $\beta^*=\Theta$. $\square$

The Bohr mean separates infinitely many angles at once, even a dense set. It can do so only on
the top line, where no larger exponential hides the terms.

### 5.3 The generating function

Let $k(z)=z/(1-z)$. For $\rho\in Z_\sigma$ let
$\mathcal R_\rho=\{10^{-\rho}e^{\ell\tau}:\tau\ge0\}$ be the ray from $10^{-\rho}$ outward, and
write $\operatorname{dist}_\rho(w)$ for the distance from $w$ to $\mathcal R_\rho$. Define

$$U_\rho(w)=\int_0^\infty b_d(\rho-s)\,k(w10^{\rho-s})\,ds,\qquad V_\rho(w)=\int_0^\infty\frac{k(w10^{\rho-s})}{\rho-s}\,ds,\qquad\mathcal S_\rho(w)=\frac{w}{1-w}\,U_\rho(w).$$

**Lemma 4.** (a) For $\lvert w\rvert<10^{-\beta}$: $\sum_KS_\rho(K)w^K=\mathcal S_\rho(w)$,
$\sum_K\operatorname{Ei}(\rho K\ell)w^K=V_\rho(w)$, and

$$\Phi_\rho(w):=\sum_{K\ge1}m_\rho(K)w^K=\int_\Gamma\bigl[A(s)\,\mathcal S_\rho(we^{-\ell s})-A_d(s)\,V_\rho(we^{-\ell s})\bigr]ds+c_1\mathcal S_\rho(\tfrac w{10})-c_2V_\rho(\tfrac w{10}). \tag{5.4}$$

(b) The right side of (5.4) is analytic on
$\{\lvert w\rvert<10^{-1/2}\}\setminus\mathcal R_\rho$, and there

$$\lvert\Phi_\rho(w)\rvert\le\frac{C}{\lvert\gamma\rvert}\Bigl(1+\frac1{\operatorname{dist}_\rho(w)}\Bigr),$$

with $C$ independent of $\rho$.

*Proof.* (a) Sum the geometric series under the integrals of Lemma 2, and note that
$\sum_KS_\rho(K)w^K=\frac{w}{1-w}\sum_ju_\rho(j)w^j$. The interchange is justified because
$\int_\Gamma e^{-K\ell\operatorname{Re}s}\lvert A(s)\rvert\,\lvert ds\rvert\ll1/K$.

(b) The point $10^{-(\rho-s)}$ lies on $\mathcal R_\rho$. So
$\lvert1-w10^{\rho-s}\rvert\ge10^{\beta-s}\operatorname{dist}_\rho(w)$ and
$\lvert k(w10^{\rho-s})\rvert\le\lvert w\rvert/\operatorname{dist}_\rho(w)$. Also
$\lvert k\rvert\le2\lvert w\rvert10^{\beta-s}$ once $\lvert w\rvert10^{\beta-s}\le\tfrac12$, that
is for $s\ge s_w:=\log_{10}(2\lvert w\rvert10^{\beta})\le\log_{10}20$. With
$\lvert b_d(\rho-s)\rvert\le20/\lvert\gamma\rvert$ and
$\lvert\rho-s\rvert\ge\lvert\gamma\rvert$, splitting the $s$-integral at $s_w$ bounds $U_\rho$
and $V_\rho$ by $C\lvert\gamma\rvert^{-1}(1+\lvert w\rvert/\operatorname{dist}_\rho(w))$, and by
$C\lvert w\rvert/\lvert\gamma\rvert$ when $\lvert w\rvert\le10^{-5/4}$. For real $s\ge0$,
$\operatorname{dist}_\rho(we^{-\ell s})\ge e^{-\ell s}\operatorname{dist}_\rho(w)$, so
$we^{-\ell s}\notin\mathcal R_\rho$. On the detour of $\Gamma$ and at $w/10$ the argument has
modulus below $10^{-5/4}$, at distance above $0.04$ from every ray. The $s$-integral converges
because $\mathcal S_\rho(we^{-\ell s})$ and $V_\rho(we^{-\ell s})$ are
$O(e^{-\ell s}/\lvert\gamma\rvert)$ for large $s$, while $A$ and $A_d$ stay bounded on $\Gamma$.
Check 4f confirms (5.4) to $4\times10^{-16}$. $\square$

**Lemma 5 (jump across the ray).** Let $\rho\in Z_\sigma$, $10^{-\rho}=10^{-\beta}e^{-i\theta}$,
and $w_\pm=10^{-u}e^{-i\theta\pm i\varepsilon}$ with $u\in(\tfrac12,1)$. Then
$\lvert\Phi_\rho(w_+)-\Phi_\rho(w_-)\rvert\le C/\lvert\gamma\rvert$ for all $u$ and all small
$\varepsilon>0$. As $\varepsilon\to0^+$, for $u\ne\beta$,

$$\Phi_\rho(w_+)-\Phi_\rho(w_-)\ \longrightarrow\ \frac{2\pi i}{\ell}\,H_{d,\rho}(\beta-u)\,\mathbf 1_{u<\beta}.$$

*Proof.* Put $\tau=\beta-u$ and $x=s-\tau$. Then
$w_\pm10^{\rho-s}=e^{-\ell x\pm i\varepsilon}$ and

$$k(e^{-\ell x+i\varepsilon})-k(e^{-\ell x-i\varepsilon})=2iP_\varepsilon(x),\qquad P_\varepsilon(x)=\frac{\sin\varepsilon}{2(\cosh\ell x-\cos\varepsilon)}\ge0,\qquad\int_{\mathbb R}P_\varepsilon=\frac{\pi-\varepsilon}{\ell}.$$

So $P_\varepsilon$ is $\pi/\ell$ times an approximate identity. Hence
$U_\rho(w_+)-U_\rho(w_-)=2i\int_0^\infty b_d(\rho-s)P_\varepsilon(s-\tau)\,ds$ is bounded by
$C/\lvert\gamma\rvert$ and tends to $\frac{2\pi i}{\ell}b_d(\rho-\tau)\mathbf 1_{\tau>0}$. The
same holds for $V_\rho$ with $(\rho-\tau)^{-1}$. At $w=10^{-(\rho-\tau)}$ we have
$w/(1-w)=1/(10^{\rho-\tau}-1)$, so $\mathcal S_\rho$ jumps by
$\frac{2\pi i}{\ell}M_d(\rho-\tau)$. The variation of the prefactor $w/(1-w)$ contributes
$O(\varepsilon\ln(1/\varepsilon)/\lvert\gamma\rvert)$, because
$\lvert U_\rho(w_\pm)\rvert\ll\ln(1/\varepsilon)/\lvert\gamma\rvert$. In (5.4) only real
$s\in[0,\tfrac34]$ can put $w_\pm e^{-\ell s}$ near the ray, and there $\tau$ is replaced by
$\tau-s$. On the rest of $\Gamma$ and at $w/10$ the difference is
$O(\varepsilon/\lvert\gamma\rvert)$. Dominated convergence in $s$ gives the limit

$$\frac{2\pi i}{\ell}\int_0^{\tau}\Bigl[A(s)M_d(\rho-(\tau-s))-A_d(s)\bigl(\rho-(\tau-s)\bigr)^{-1}\Bigr]ds=\frac{2\pi i}{\ell}H_{d,\rho}(\tau)\qquad(0<\tau<\tfrac12).$$

Checks 4e and 4g confirm the jump and the factor $2\pi i/\ell$, on and off the critical line.
$\square$

**Lemma 6 (atoms).** Let $\beta_j\in(\sigma,1)$ be distinct, and let $H_j$ be analytic near
$[0,1-\sigma]$ with $H_j(0)=0$ and $\sum_j\sup_{[0,1-\sigma]}\lvert H_j^{(m)}\rvert<\infty$ for
every $m$. If

$$F(u):=\sum_jH_j(\beta_j-u)\,\mathbf 1_{u<\beta_j}=0\qquad\text{for all }u\in(\sigma,1),$$

then every $H_j$ vanishes identically.

*Proof.* Differentiate in the sense of distributions, term by term. Suppose $H_j^{(m)}(0)=0$ for
all $j$ and all $m<M$, which holds for $M=1$. Then
$F^{(M)}=\sum_j(-1)^MH_j^{(M)}(\beta_j-u)\mathbf 1_{u<\beta_j}$ has no point masses, and

$$0=F^{(M+1)}=\sum_j(-1)^{M+1}H_j^{(M+1)}(\beta_j-u)\,\mathbf 1_{u<\beta_j}-(-1)^{M}\sum_jH_j^{(M)}(0)\,\delta_{\beta_j}.$$

The first sum is a bounded function. The second is a finite atomic measure with atoms at
distinct points. So every atom vanishes: $H_j^{(M)}(0)=0$. By induction all Taylor coefficients
vanish. $\square$

No isolation of the $\beta_j$ is needed. They may accumulate, and they may be dense in
themselves.

### 5.4 Proof of (ii)

Let $\rho_0=\beta_0+i\gamma_0$ be a zero with $\beta_0>1-b$, put $\theta_0=\gamma_0\ell$, and
suppose (ii) fails for some $\delta$. Failure persists for smaller $\delta$, so take
$\sigma:=\beta_0-\delta>1-b\ge\tfrac12$. Then there is an open sector $S$ about the direction
$e^{-i\theta_0}$ such that every $\rho\in Z_\sigma$ either has $e^{i\gamma\ell}=e^{i\theta_0}$
("same angle") or has its ray $\mathcal R_\rho$ outside $S$ ("other").

*The left side.* By (5.3), $\Phi(w):=\sum_Kw^K\sum_{Z_\sigma}m_\rho(K)$ is analytic in
$\lvert w\rvert<10^{-\sigma}$. That disc contains $10^{-\rho_0}$.

*The right side.* For $\lvert w\rvert<\tfrac1{10}$ the double series converges absolutely, so
$\Phi=\sum_{Z_\sigma}\Phi_\rho$ there. A compact subset of
$S\cap\{\lvert w\rvert<10^{-1/2}\}$ stays at positive distance from every "other" ray: near the
origin because all rays start at modulus at least $\tfrac1{10}$, elsewhere because the rays lie
outside $S$. By Lemma 4(b) and $\sum_{Z_\sigma}1/\lvert\gamma\rvert<\infty$,
$\Psi_{\rm other}:=\sum_{\rm other}\Phi_\rho$ converges locally uniformly on
$S\cap\{\lvert w\rvert<10^{-1/2}\}$ and is analytic there, including on the ray
$R_0=\{re^{-i\theta_0}\}$. Likewise $\Psi_{\rm same}:=\sum_{\rm same}\Phi_\rho$ is analytic on
that set minus $R_0$. The set $(S\cap\{\lvert w\rvert<10^{-\sigma}\})$ minus the part of $R_0$
with $r\ge\tfrac1{10}$ is connected, so by the identity theorem
$\Psi_{\rm same}=\Phi-\Psi_{\rm other}$ on it. The right side is analytic across $R_0$.

*The jump.* So $\Psi_{\rm same}(w_+)-\Psi_{\rm same}(w_-)\to0$, locally uniformly for
$u\in(\sigma,1)$. Test against $\varphi\in C_c(\sigma,1)$. For fixed $\varepsilon$ the sum over
zeros may be integrated term by term. The limit $\varepsilon\to0$ may be taken under the sum by
the uniform bound of Lemma 5. Group the same-angle zeros by real part into alias classes
$\mathcal C_j$ on $\operatorname{Re}s=\beta_j$. The result is

$$\sum_jH_{\mathcal C_j}(\beta_j-u)\,\mathbf 1_{u<\beta_j}=0\qquad(\sigma<u<1),$$

first almost everywhere, then everywhere, since the sum is a uniformly convergent series of
continuous functions. By Lemma 3 the hypotheses of Lemma 6 hold, so every
$H_{\mathcal C_j}\equiv0$ near $0$. The class of $\rho_0$ is one of them. It is nonempty, and its
weights are positive multiplicities with $\sum n_\rho/\lvert\rho\rvert<\infty$. This contradicts
T2. $\square$

### 5.5 The corollary

Suppose only finitely many zeros lie off the critical line and the Riemann hypothesis fails.
Then $\Theta>\tfrac12$ is attained, and for small $\delta$ no zero has real part in
$(\Theta-\delta,\Theta)$. Choose $\varepsilon$ with $\tfrac12+\varepsilon<\Theta$ and apply (i)
with $b=\tfrac12-\varepsilon$. This is a contradiction. $\square$

### 5.6 Where infinitely many zeros could conspire

There are three places where an infinite family could act. One is open. Two are closed.

1. **Open: angles accumulating at $\theta_0$.** The step "$\Psi_{\rm other}$ is analytic across
   $R_0$" needs the rays of the other zeros to stay out of a sector. If zeros with
   $\beta'>\beta_0-\delta$ have angles $\gamma'\ell$ accumulating at $\theta_0$, the bound
   $C/(\lvert\gamma'\rvert\operatorname{dist})$ is not summable near $R_0$. Then
   $\Psi_{\rm other}$ may be singular along $R_0$ and may cancel the jump of the class of
   $\rho_0$. Nothing in S1, S2, S3 excludes this. It is exactly the alternative that (ii) leaves
   standing, and it is the reason T1 does not give $\Theta\le1-b$.
2. **Closed: one angle, many real parts.** Zeros with $e^{i\gamma'\ell}=e^{i\theta_0}$ and other
   real parts put their cuts on the same ray $R_0$. Their jumps overlap, and their real parts
   could accumulate. Lemma 6 shows that they cannot cancel.
3. **Closed: one real part, many angles.** On the top line the angles may be dense. The Bohr
   mean in the proof of (i) separates them all.

## 6. Numerical checks

Software: Python 3.13, mpmath 1.3.0, NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14.0. Each script
writes a log. Every check carries a planted control, and every control behaved as planted.

| Check | Precision | What was tested | Result | Planted control |
|---|---|---|---|---|
| 1 | 30 digits | $H_{d,\rho}(0)=0$; $H'_{d,\rho}(0)=(p_d(\rho)-\tfrac19)/\rho$; Taylor coefficients to order 6. First two zeros, all nine digits. Cauchy integral of the numerical convolution against the convolution rule. | Largest errors $9.8\times10^{-30}$, $1.4\times10^{-29}$, $7.2\times10^{-29}$ | $+\tfrac19$ for $-\tfrac19$: off by at least $0.0106$. $M_d(1)=\tfrac1{10}$: off by at least $5.3\times10^{-4}$. Wrong sign in $H$: off by at least $0.0106$ |
| 2 | 30 digits and double | T3. SymPy solves the moment system: $\{u_1,u_2\}=\{1,2\}$ only. Single points: the largest deviation of $p_d(\rho)$ from $\tfrac19$ over $d$ is at least $1.047$ at each of the first 30 zeros; grid minimum $0.0026$ at $\beta=0.98$, $\gamma=0$. Pairs: smallest singular value at least $0.377$ on the grid. | No solution found. The grid minimum sits at the corner nearest $\rho=1$ | $\rho=1$: relation holds ($2.5\times10^{-31}$). Pair $(1,\,1+2\pi i/\ell)$: singular value $0$. $\rho=1$ with $\tfrac1{10}$: fails ($0.0111$) |
| 3 | 20 digits | T2. Residue $R_k=-b_d(w_k)/\ell$. Jump of $H_{\mathcal C}$ across the cut at $t_0=1\mp2\pi i/\ell$ equals $2\pi iR\,g_{\mathcal C}$. $E=H+Rg\operatorname{Log}$ has no jump. First zero, a synthetic point at $\beta=0.75$, and a two-point class. | Residue to $3\times10^{-22}$. Relative misfit at most $5.3\times10^{-3}$ at $\varepsilon=10^{-4}$, linear in $\varepsilon$ | Wrong sign of $R$, residue of the pole $k=0$, residue of digit $d+1$: the jump of $E$ stays at least $0.34$ (relative) |
| 4 | 25 digits; (f), (g) at 16 | Bridge for T1 at the first zero: (a) to (c) Laplace forms; (d) $10^{-K\rho}m_\rho(K)$ against $\sum_mH^{(m)}(0)/(K\ell)^{m+1}$; (e) jump of $U_\rho$; (f) identity (5.4); (g) jump of $\Phi_\rho$ equals $\frac{2\pi i}{\ell}H_{d,\rho}(t)$. | (a), (b) at most $10^{-23}$; (c) at most $6\times10^{-14}$; (d) $3\times10^{-15}$ at $K=160$, $M=8$; (e) $7\times10^{-6}$ at $\varepsilon=10^{-5}$; (f) $4\times10^{-16}$; (g) $5\times10^{-5}$ ($d=1$), $6\times10^{-4}$ ($d=7$) at $\varepsilon=10^{-3}$ | Wrong-sign $H$ in (d): relative error $0.13$ to $0.26$ at every $K$; in (g): $0.12$ to $0.24$. Factor $2\pi i$ without $1/\ell$ in (e), (g): relative error $1.3$ |
| 4, off line | as Check 4 | The same seven parts at the synthetic point $0.75+14.1347\,i$. Added in the audit. | (a), (b) at most $10^{-23}$; (d) $5\times10^{-16}$ at $K=160$, $M=8$; (e) $7\times10^{-6}$; (f) $4\times10^{-16}$; (g) $6\times10^{-5}$ ($d=1$), $6\times10^{-4}$ ($d=7$) | Wrong-sign $H$ in (d): $0.14$ to $0.40$; in (g): $0.13$ to $0.37$. Missing $1/\ell$: $1.3$ |
| 5 | double | Primes to $10^8$ against the zero sum. See below. | See below | See below |

### Check 5: primes against zeros

A sieve to $10^8$ gives $\pi_d(10^K)$ and $\pi(10^K)$ for $K\le8$. The first 2000 zeros
($\gamma<2515.29$) come from `mpmath.zetazero`, and `mpmath.nzeros` confirms that none is
missing. The identity (5.1) holds to $2\times10^{-17}$ relative. The measured values of
$10^{K/2}\max_d\lvert G_d(10^K)\rvert$ for $K=2,\dots,8$ are $0.63$, $0.44$, $0.36$, $0.59$,
$0.50$, $0.72$, $0.29$. These are data only. They are consistent with exponent $\tfrac12$ and
prove nothing.

The comparison with the zeros uses $\Pi(y)=\sum_{p^k\le y}1/k$, for which the classical formula

$$\Pi(y)-\operatorname{li}(y)=-\sum_\rho\operatorname{Ei}(\rho\ln y)-\ln2+\int_y^\infty\frac{dt}{t(t^2-1)\ln t}$$

is exact. With $E_\Pi=\Pi-\operatorname{li}$ I compared, over $K=4,\dots,8$ and all nine digits,

$$D^\Pi_d(K):=\sum_{j=1}^{K-1}\bigl[E_\Pi((d+1)10^j)-E_\Pi(d\,10^j)\bigr]\quad\text{with}\quad-\sum_\rho S_\rho(K),$$

$$n_K:=D^\Pi_d(K)\,\alpha_K-\alpha_{d,K}\,E_\Pi(10^K)\quad\text{with}\quad-\sum_\rho m_\rho(K)+\alpha_{d,K}\ln2.$$

Relative rms misfit:

| Quantity | 200 zeros | 500 zeros | 1000 zeros | 2000 zeros | Control: $\gamma\to1.01\gamma$ | Control: digit $d+1$ |
|---|---|---|---|---|---|---|
| $D^\Pi_d(K)$ | 0.245 | 0.144 | 0.110 | 0.088 | 1.454 | 1.702 |
| $n_K$ | 0.244 | 0.154 | 0.113 | 0.090 | 1.452 | 1.710 |

Samples with 2000 zeros:

| $K$ | $d$ | $n_K$ measured | $n_K$ predicted |
|---|---|---|---|
| 7 | 1 | 3.006 | 3.050 |
| 7 | 5 | −4.526 | −4.517 |
| 8 | 1 | 9.911 | 9.683 |
| 8 | 5 | −10.037 | −10.157 |

The misfit falls steadily as zeros are added. That is the behaviour of a sharply truncated sum,
and both controls miss by more than the signal. Two limits of this check should be plain.
First, it tests the definitions and signs of $S_\rho$ and $m_\rho$, the bridge from $G_d$ to the
zeros. It cannot test T1 itself, because no zero off the critical line is known. Second, $\pi$
differs from $\Pi$ by the prime-square term, of order $10^{K/2}/K$. That is as large as the sum
over zeros on the critical line, so the $\pi$-based $n_K$ differs visibly from the $\Pi$-based
one (for example $6.57$ against $9.91$ at $K=8$, $d=1$). The proof absorbs this term in its
error, because it follows only zeros with $\beta>\sigma>\tfrac12$.

### What the numerics do not cover

No computation tests a step that sums over infinitely many zeros off the line: the tail bound in
Proposition 1, the continuation of $\Psi_{\rm other}$, Lemma 6, or the Bohr mean. Those rest on
the proofs.

## 7. Scripts

All scripts, the zero list, the logs and the run history are in `P33_scripts_and_logs.zip`.

| File | Purpose |
|---|---|
| `p33_common.py` | Definitions of $p_d$, $b_d$, $M_d$, $A$, $A_d$, $H_{d,\rho}$ from the packet; Taylor routines |
| `check1_H_taylor.py` | Check 1 |
| `check2_T3.py` | Check 2 |
| `check3_T2_branch.py` | Check 3 |
| `check4_borel_jump.py` | Check 4. Set `P33_BETA=0.75` for the off-line run |
| `make_zeros.py`, `zeros.txt` | First 2000 zeros of $\zeta$ by `mpmath.zetazero` |
| `check5_primes.py` | Check 5 |
| `logs/*.log` | Full output of each final run |
| `RUN_HISTORY.md` | Every run in order, its outcome, and what changed between runs |

Three runs were repeated. In Check 2 the first control divided by a zero norm, and the first
root search did not finish in 15 minutes; it was replaced by a grid search with guarded Newton
steps. In Check 4 the first run printed FAIL for part (g) although its numbers were the ones
reported: the pass flag asked every control to miss by $0.3$, and the wrong-sign control for
$d=7$ misses by $0.12$, which is 200 times the true misfit. The criterion was restated relative
to the misfit. No computed number changed in any rerun. The superseded script versions were
edited in place and are not kept as files; `RUN_HISTORY.md` records the changed code.

## 8. What remains open beyond T1

T1 does not show that $G_d(10^K)\ll10^{-Kb}$ forces $\Theta\le1-b$. It shows that a zero to the
right of $1-b$ cannot stand alone: its angle must be a limit of the angles of other zeros with
real parts almost as large, and the top line cannot be the whole story. To close the gap one
must exclude item 1 of Section 5.6, an infinite family of off-line zeros whose phases
$\gamma\ell\bmod2\pi$ pile up at one point while their real parts stay near $\beta_0$. Density
theorems bound how many such zeros exist but say nothing about their phases, so a new idea is
needed there. The unconditional statement "the bound for one digit implies the Riemann
hypothesis" is not proved by these methods. Smaller open points: whether $H'_{\mathcal C}(0)$
can vanish at an actual zero for one digit (Remark 2 shows that algebra alone does not forbid
it); T3 for classes of three or more points; and the forward direction (the Riemann hypothesis
implies the bound), which the packet does not state and I did not check.
