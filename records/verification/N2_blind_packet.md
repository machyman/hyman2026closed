# Blind reconstruction packet: N2 (truncation of the divergent li-model series near its least term)

You are an independent reviewer. Do not read any project files. Work only from this packet. Report the full result in your reply (it will be saved as `N2_blind_report.md`).

## Shell rules

Write scripts with the file tool into a folder of your own under `/home/claude/n2_blind/`, then run them by path with `python3 -I`. Do not use heredocs or long inline `python3 -c`. Do not use /tmp. One job per command. mpmath, sympy and numpy are installed. Keep each run under 15 minutes.

## Definitions

- $\ell = \ln 10$. For $t > 0$ the significand is $S(t) = 10^{\{\log_{10} t\}} \in [1, 10)$.
- Let $f : [1,10) \to \mathbb{R}$ be bounded and measurable, $F = \sup|f|$. Put $I_f(N) = \int_2^N f(S(t))\,dt/\ln t$, $I(N) = \int_2^N dt/\ln t$ and $\rho_f(N) = I_f(N)/I(N)$.
- Fix a phase $\eta \in [1, 10)$ and let $N = \eta\cdot10^K$, $K = 1, 2, \dots$. Put $\lambda = \ln N = K\ell + \ln\eta$.
- $g(u) = f(S(\eta e^{-u}))$ for $u \ge 0$; it has period $\ell$. $\Gamma_n$ has density $u^n e^{-u}/n!$ on $(0,\infty)$, and $\mu_n = \mathbb{E}\,g(\Gamma_n)$.
- Define $t_n$ by $\sum_{j=0}^{n} t_j/\binom{n}{j} = \mu_n$ and put $b_n = n!\,t_n$.

## Background you may use

These facts are established and you may assume them:

- (a) $\rho_f(N) \sim \sum_{n\ge0} b_n\lambda^{-n}$ to all orders as $K \to \infty$ (substitute $t = Ne^{-u}$).
- (b) $\sup_n |t_n| =: T < \infty$.
- (c) The series diverges: $t_n \to \tau := L_f - t_0$, where $L_f = \frac1\ell\int_1^{10} f(s)\,ds/s$, and the terms $b_n\lambda^{-n}$ are smallest near $n \approx \lambda$.

## Claim to test

**(Truncation near the least term.)** Let $M = \lfloor\lambda\rfloor$. There is a constant $C$, depending on $f$ and $\eta$ but not on $K$, such that for every $K \ge 1$
$$
\Bigl|\rho_f(\eta 10^K) - \sum_{n<M} b_n\lambda^{-n}\Bigr| \le C\,\frac{\lambda}{N}.
$$

## What to return

1. A proof, or the first step you cannot justify, or a counterexample. State every constant you use, and say which properties of $f$ (boundedness, periodicity of $g$, anything else) the argument needs.
2. Whether the order $\lambda/N$ is sharp, or can be improved to $\sqrt{\lambda}/N$ (the size of the least term) or better, with a reason. If the bound is attained, say what produces the error.
3. An independent numerical check, by a method of your choosing: for $f = \mathbf 1_{[1,2)}$ at $\eta = 1$ and for $f = \mathbf 1_{[9,10)}$ at $\eta = 1$, report $(\rho_f(N) - \sum_{n<M} b_n\lambda^{-n})\cdot N/\lambda$ for $K = 4, 8, 12, \dots, 28$, with $\rho_f$ computed from logarithmic integrals at sufficient precision.
4. Whether you know this result in the literature (say "not known to me" if not).
