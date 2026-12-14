# Blind reconstruction packet: S45, the next two terms of the truncation error

You are an independent reviewer. Do not read any project files, and work only from this packet. Report the full result in your reply; it will be saved verbatim.

## Shell rules

- Write scripts with the file tool into a folder of your own under `/home/claude/e_blind/`, then run them by path with `python3 -I`.
- Do not use heredocs or long inline `python3 -c`, and do not use /tmp.
- One job per command.
- mpmath, sympy and numpy are installed. Keep each run under 15 minutes.

## Definitions

- **Constants and significand.** $\ell = \ln 10$, $a = \ln 2$, and for $t > 0$, $S(t) = 10^{\{\log_{10} t\}} \in [1,10)$.
- **The weight.** $f : [1,10) \to \mathbb R$ is bounded and measurable, with $F = \sup|f|$. Put $G(v) = f(S(e^v))$ for real $v$. It has period $\ell$ and mean $L_f = \ell^{-1}\int_1^{10} f(s)\,ds/s$.
- **The model.**
  - $I_f(N) = \int_2^N f(S(t))\,dt/\ln t$ and $I(N) = \int_2^N dt/\ln t$;
  - $\rho_f(N) = I_f(N)/I(N)$.
- **The cutoff.** Fix $\eta \in [1,10)$, and let $N = \eta 10^K$, $\lambda = \ln N$, $M = \lfloor\lambda\rfloor$ and $\theta = \lambda - M \in [0,1)$.
- **The cutoff mean.** $A_\eta(f) = \eta^{-1}[\frac19\int_1^{10} f + \int_1^\eta f]$, and $\tau = L_f - A_\eta(f)$.
- **The coefficients.**
  - $g(u) = f(S(\eta e^{-u}))$ and $\mu_n = \mathbb E\,g(\Gamma_n)$, where $\Gamma_n$ has density $u^n e^{-u}/n!$.
  - $t_n$ is defined by $\sum_{j\le n} t_j/\binom nj = \mu_n$, so that $t_0 = A_\eta(f)$.
  - $b_n = n!\,t_n$ and $B_M = \sum_{n<M} b_n\lambda^{-n}$.
- **The constants.**
  - $C_f = \int_a^\infty \frac{G(v) - G(-v)}{v}\,dv + \int_0^a \frac{G(v)(1-e^v) + G(-v)(e^{-v}-1)}{v}\,dv + \int_a^\infty \frac{G(-v)e^{-v}}{v}\,dv$. The first integral converges conditionally.
  - $D = C_f + \mathrm{li}(2)A_\eta(f)$.

## Facts you may assume

- **(a) Bounded coefficients.** $T = \sup_n|t_n| < \infty$, and $t_n = \tau - (\tau + t_1)/n + O(n^{-2})$.
- **(b) Two remainders.** With $\varphi(s) = e^{-s}(1+s/\lambda)^M$,
$$\frac{I_f(N)}{N} = \frac1\lambda\sum_{n<M}\frac{n!\,\mu_n}{\lambda^n} + X_f,\qquad
e^\lambda X_f = \int_{a}^{\lambda} G(\sigma)\varphi(-\sigma)\frac{d\sigma}{\sigma} + \int_{-a}^{\infty} G(-s)\frac{e^{-s}-\varphi(s)}{s}\,ds,$$
and the same with $f \equiv 1$ for $I(N)/N$, with remainder $X_1$.
- **(c) The leading constant.** $(N/\lambda)(\rho_f(N) - B_M) = D + O(\lambda^{-1/2})$, and $C_1 = -\mathrm{li}(2)$.

## Claim to test

$$\frac{N}{\lambda}\bigl(\rho_f(N) - B_M\bigr) = D + \frac{\sqrt{2\pi}\,\tau\,(\theta - \tfrac13)}{\sqrt\lambda} + \frac{\mathrm{li}(2)\,t_1 - D}{\lambda} + O(\lambda^{-3/2}),$$

with the implied constant depending on $f$ and $\eta$ but not on $\theta$.

## What to return

1. **A proof of the claim, or the first step you cannot justify, or a counterexample.** Organize it so a reader can check each step:
   - the expansion of $e^\lambda X_f$ to order $\lambda^{-1}$ inclusive (is there a $1/\lambda$ term in it?);
   - the size of the truncated-product remainder;
   - the quotient.

   State every constant you use.
2. **Numerics.** Compute $R = \lambda^{3/2}\bigl[E - D - \sqrt{2\pi}\tau(\theta - \frac13)\lambda^{-1/2} - (\mathrm{li}(2)t_1 - D)\lambda^{-1}\bigr]$, where $E$ is the left side computed from logarithmic integrals at sufficient precision. Cases:
   - $f = \mathbf 1_{[1,2)}$ at $\eta = 1$;
   - $f = \mathbf 1_{[9,10)}$ at $\eta = 1$;
   - $f = \mathbf 1_{[1,2)}$ at $\eta = 2.5$;

   for $K = 20, 25, \dots, 60$. Also give $D$ and $\mathrm{li}(2)t_1 - D$ for each case to 10 digits, by a method of your choosing.
3. **A control.** Repeat the numerics with the coefficient $\mathrm{li}(2)t_1 - D$ replaced by $\mathrm{li}(2)t_1$, and report whether $R$ still stays bounded.
4. **Literature.** Say whether you know this result; if not, say "not known to me".
