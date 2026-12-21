# Sharp thresholds and a fixed-start maximum for decimal leading digits of primes

## Definitions

Let $N\ge10$ be real, $K=\lfloor\log_{10}N\rfloor$, $\eta=N/10^K$, $m=\lfloor\eta\rfloor$, and $d\in\{1,\ldots,9\}$. Write $\pi(N)$ for the number of primes $p\le N$, and $\pi_d(N)$ for the number of these whose first decimal digit is $d$. Let $[S]$ be the indicator of $S$. Logs without a base are natural. Put

$$
\begin{aligned}
L&=\log 10,& A_d&=(d+1)\log(d+1)-d\log d,\\
c_d&=(10/9-A_d/L)/9,& U_d&=1/9+[d<m]+(\eta-m)[d=m],\\
E_d&=1/9+c_dL+(1-A_d)[d<m]\\
&\quad+(\eta-m-\eta\log\eta+m\log m)[d=m],\\
F_d&=U_d/\eta,&
\Phi_d&=\frac{F_d}{L}\left(\frac{E_d}{U_d}-1+\log\eta\right),\\
D_d(N)&=K^2\left(\pi_d(N)/\pi(N)-F_d-\Phi_d/K\right),&
D(N)&=\max_d|D_d(N)|.
\end{aligned}
$$

For $U=1.101\cdot10^{26}$ and $C>0$, let $T_C(U)$ be the least real $t\in[10,U)$ such that $D(N)\le C$ for every real $t\le N<U$, if the least such $t$ exists. Define $T_C(\infty)$ analogously.

## Facts that may be assumed

Elementary analysis and arithmetic are allowed. Write $\operatorname{li}(x)=\mathrm{PV}\int_0^x dt/\log t$.

* J. Büthe, “An analytic method for bounding $\psi(x)$,” *Mathematics of Computation* **87** (2018), 1991–2009, Theorem 2, (1.9) and (1.10). For $2\le x\le10^{19}$,
  $$
  0<\operatorname{li}(x)-\pi(x)\le
  \frac{\sqrt{x}}{\log x}
  \left(1.95+\frac{3.9}{\log x}+\frac{19.5}{(\log x)^2}\right).
  $$
* D. R. Johnston, *The Ramanujan Journal* **59** (2022), 1307–1321, Corollary 3.3. For $2657\le x<U$, $|\pi(x)-\operatorname{li}(x)|<\sqrt{x}\log x/(8\pi)$, with the circle constant in the denominator.
* For conditional claims only, L. Schoenfeld, *Mathematics of Computation* **30** (1976), 337–360, (6.18). Under the Riemann hypothesis the preceding inequality holds for every $x\ge2657$.

No numerical claim about digit proportions is an assumption.

## Claims

1. For all real $10^{12}\le N<10^{13}$, $D(N)\le0.0574459768$. For all real $10^{13}\le N<10^{14}$, $D(N)\le0.0550959386$.
2. For every real $10^8\le N<10^{14}$, $D(N)<0.058$. For each of $C=0.06,0.058$, the smallest integer $k\ge1$ with $10^k<10^{14}$ for which $D(N)\le C$ throughout $[10^k,10^{14})$ is $8$.
3. Both least thresholds exist. Each lies strictly between the indicated exact decimal endpoints.

| $C$ | Lower endpoint | Upper endpoint |
|---|---:|---:|
| 0.060 | 10152722.02778837576761917850 | 10152722.02778837576761917851 |
| 0.058 | 10176256.84831819646699189286 | 10176256.84831819646699189287 |

4. At each threshold $T=T_C(U)$, $D_1(T)=D(T)=C$. On $[\lfloor T\rfloor,T)$, $D_1(N)>C$. The least integer cutoffs are $10\,152\,723$ and $10\,176\,257$, respectively. The same two real thresholds apply with upper endpoint $10^{14}$.
5. Assuming the Riemann hypothesis, $T_C(\infty)=T_C(U)$ for the two constants above.
6. For $6\le K\le18$, let $M_K=\max_{d\in\{1,9\},\ m\in\{1,\ldots,9\}}|D_d(m10^K)|$. Each maximum occurs at $d=m=1$. The minimum over these $K$ is in $(0.05032061878246,0.05032061878247)$ and the maximum in $(0.05957258673192,0.05957258673193)$.

7. For every real $10^9\le N<U$, $D(N)<0.057$. For $10^{12}\le N<10^{13}$, $D(N)<0.055$, and for $10^{13}\le N<10^{14}$, $D(N)<0.054$.
8. On $[10^8,U)$ the unique maximizer of $|D_d(N)|$ over cutoffs and digits is $(N,d)=(100006241,1)$. The maximum equals
   $$
   64\left(\frac{686408}{5761815}-F_1(1.00006241)-\frac{\Phi_1(1.00006241)}8\right)
   $$
   and lies strictly between 0.05742284268966998893 and 0.05742284268966998894. The same maximum and uniqueness hold with upper endpoint $10^{14}$.
9. Under the Riemann hypothesis claims 7 and 8 also hold with $U$ replaced by infinity.

## Requested return

Give a separate verdict on each numbered claim, with a proof, a reproducible counterexample or a precise unresolved step. Report the assumptions used, how real cutoffs and endpoints are covered, and which numerical comparisons are rigorous. State any dependence on unverified inputs. Distinguish the finite and conditional conclusions.
