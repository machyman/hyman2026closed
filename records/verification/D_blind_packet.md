# Blind reconstruction packet: S41 (the constant of the truncation error, and the 1/K normalization off the endpoints)

You are an independent reviewer. Do not read any project files. Work only from this packet. Report the full result in your reply; it will be saved verbatim.

## Shell rules

- Write scripts with the file tool into a folder of your own under `/home/claude/d_blind/`, then run them by path with `python3 -I`.
- Do not use heredocs or long inline `python3 -c`.
- Do not use /tmp.
- One job per command.
- mpmath, sympy and numpy are installed. Keep each run under 15 minutes.

## Definitions

- **Constants and significand.** $\ell = \ln 10$ and $a = \ln 2$. For $t > 0$, $S(t) = 10^{\{\log_{10} t\}} \in [1,10)$.
- **The weight.** $f : [1,10) \to \mathbb R$ is bounded and measurable, with $F = \sup|f|$. Put $G(v) = f(S(e^v))$ for real $v$. It has period $\ell$ and mean $L_f = \ell^{-1}\int_1^{10} f(s)\,ds/s$.
- **The model.** $I_f(N) = \int_2^N f(S(t))\,dt/\ln t$, $I(N) = \int_2^N dt/\ln t$ and $\rho_f(N) = I_f(N)/I(N)$.
- **The cutoff.** Fix $\eta \in [1,10)$, let $N = \eta 10^K$ and $\lambda = \ln N$, and put $M = \lfloor\lambda\rfloor$.
- **The cutoff mean.** $A_\eta(f) = \eta^{-1}[\frac19\int_1^{10} f + \int_1^\eta f]$.
- **The coefficients.** $g(u) = f(S(\eta e^{-u}))$ and $\mu_n = \mathbb E\,g(\Gamma_n)$, where $\Gamma_n$ has density $u^n e^{-u}/n!$. Define $t_n$ by $\sum_{j\le n} t_j/\binom nj = \mu_n$, so that $t_0 = A_\eta(f)$, and put $b_n = n!\,t_n$.

## Facts you may assume

- **(a) Bounded coefficients.** $T = \sup_n|t_n| < \infty$, and $t_n = \tau - (\tau + t_1)/n + O(n^{-2})$ with $\tau = L_f - A_\eta(f)$.
- **(b) Two remainders.** With $\varphi(s) = e^{-s}(1+s/\lambda)^M$,
$$\frac{I_f(N)}{N} = \frac1\lambda\sum_{n<M}\frac{n!\,\mu_n}{\lambda^n} + X_f,\qquad
e^\lambda X_f = \int_{a}^{\lambda} G(\sigma)\varphi(-\sigma)\frac{d\sigma}{\sigma} + \int_{-a}^{\infty} G(-s)\frac{e^{-s}-\varphi(s)}{s}\,ds,$$
and the same with $f \equiv 1$ for $I(N)/N$, with remainder $X_1$.
- **(c) The truncation bound.** $|X_f| \le C F e^{-\lambda}$, and $|\rho_f(N) - \sum_{n<M} b_n\lambda^{-n}| \le C\lambda/N$.

## Claims to test

**Claim 1 (the constant).** Put
$$C_f = \int_a^\infty \frac{G(v) - G(-v)}{v}\,dv + \int_0^a \frac{G(v)(1-e^v) + G(-v)(e^{-v}-1)}{v}\,dv + \int_a^\infty \frac{G(-v)e^{-v}}{v}\,dv .$$
The first integral converges conditionally. Then:
- (i) $e^\lambda X_f = C_f + O(F\lambda^{-1/2})$;
- (ii) $C_1 = -\mathrm{li}(2)$ for $f \equiv 1$;
- (iii) $\dfrac{N}{\lambda}\Bigl(\rho_f(N) - \sum_{n<M} b_n\lambda^{-n}\Bigr) = C_f + \mathrm{li}(2)\,A_\eta(f) + O(\lambda^{-1/2})$, with the implied constant depending on $f$ and $\eta$.

**Claim 2 (the $1/K$ normalization).** Let $\beta_N$ be the coefficient of $K^{-N}$ when $\sum b_n\lambda^{-n}$ is re-expanded in powers of $1/K$, with $\lambda = K\ell + \ln\eta$. Then:
$$\frac{\ell^N\beta_N}{N!} = \frac1\eta\Bigl[\tau + \frac{(\ln\eta - 1)\tau - t_1}{N} + O(N^{-2})\Bigr].$$

## What to return

1. **For each claim:** a proof, the first step you cannot justify, or a counterexample. State the constants you use.
2. **Numerics** for $f = \mathbf 1_{[1,2)}$ at $\eta = 1$:
   - $C_f$, and $C_f + \mathrm{li}(2)/9$, to at least 10 digits, by a method of your choosing;
   - $(N/\lambda)(\rho_f - \sum_{n<M} b_n\lambda^{-n})$ at $K = 30, 45, 60$, from logarithmic integrals at sufficient precision.
3. **Literature:** whether you know either result (say "not known to me" if not).
