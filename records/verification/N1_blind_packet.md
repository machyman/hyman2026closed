# Blind reconstruction packet: N1 (divergence at every fixed cutoff phase)

You are an independent reviewer. Do not read any project files. Work only from this packet. Report the full result in your reply (it will be saved as `N1_blind_report.md`).

## Shell rules

Write scripts with the file tool into a folder of your own under `/home/claude/n1_blind/`, then run them by path with `python3 -I`. Do not use heredocs or long inline `python3 -c`. Do not use /tmp. One job per command. mpmath, sympy and numpy are installed.

## Definitions

- $\ell = \ln 10$. For $t > 0$ the significand is $S(t) = 10^{\{\log_{10} t\}} \in [1, 10)$.
- Let $f : [1,10) \to \mathbb{R}$ be bounded and measurable. Put $I_f(N) = \int_2^N f(S(t))\,dt/\ln t$, $I(N) = \int_2^N dt/\ln t$ and $\rho_f(N) = I_f(N)/I(N)$.
- Fix a phase $\eta \in [1, 10)$ and let $N = \eta\cdot10^K$, $K \to \infty$ through the integers. Put $\lambda = \ln N = K\ell + \ln\eta$.
- $L_f = \frac1\ell\int_1^{10} f(s)\,\frac{ds}{s}$ (Benford mean) and $A_\eta = \frac1\eta\Bigl[\frac19\int_1^{10} f(s)\,ds + \int_1^{\eta} f(s)\,ds\Bigr]$. Put $\tau_\eta = L_f - A_\eta$.
- $g_\eta(u) = f(S(\eta e^{-u}))$ for $u \ge 0$; it has period $\ell$. $\Gamma_n$ has density $u^n e^{-u}/n!$ on $(0,\infty)$.

## Background you may use

At decade endpoints ($\eta = 1$) it is known that $\rho_f(10^K)$ has an asymptotic expansion in powers of $1/K$ to all orders, that the coefficients $c^{(n)}$ satisfy $\sum_{j=0}^n t_j/\binom{n}{j} = \mathbb{E}\,g_1(\Gamma_n)$ with $t_j = c^{(j)}\ell^j/j!$, and that the series diverges for every $K$ unless $f$ is constant almost everywhere. The question is whether the same holds at every fixed phase $\eta$.

## Claims to test

1. **(Expansion in $1/\lambda$.)** $\rho_f(\eta 10^K) \sim \sum_{n\ge0} b_n\lambda^{-n}$ to all orders, where $t_n = b_n/n!$ satisfies
   $$\sum_{j=0}^{n} \frac{t_j}{\binom{n}{j}} = \mu_n(\eta) := \mathbb{E}\,g_\eta(\Gamma_n), \qquad t_0 = A_\eta .$$
   (Hint: substitute $t = N e^{-u}$ in both integrals.)
2. **(Limit and rate.)** $\mu_n(\eta) \to L_f$ geometrically, and $t_n = \tau_\eta - (\tau_\eta + t_1)/n + O(n^{-2})$.
3. **(Degenerate phase.)** If $\tau_\eta = 0$ and $f$ is not a.e. constant, there is a least $j \ge 1$ with $t_j \ne 0$, and $t_n\binom{n}{j} \to -t_j$.
4. **(Divergence in $1/K$.)** The asymptotic expansion of $\rho_f(\eta10^K)$ in powers of $1/K$ exists to all orders and has radius of convergence zero unless $f$ is a.e. constant; in particular its terms are unbounded for every $K$.
5. **(Digit case.)** For $f = \mathbf 1_{[d,d+1)}$, $A_\eta = P_d(\eta) := [1 + 9\cdot\mathbf 1(d < m) + 9\phi\cdot\mathbf 1(d = m)]/(9\eta)$, where $m = \lfloor\eta\rfloor$ and $\phi = \eta - m$.

## What to return

1. For each claim: an independent proof, or the first step you cannot justify, or a counterexample. State every constant you use. For claim 4, say exactly which properties of formal and asymptotic series the argument needs.
2. An independent numerical check: for $f = \mathbf 1_{[1,2)}$ at $\eta = 2.5$ and at the phase $\eta_0 \in [1,2)$ where $P_1(\eta_0) = \log_{10} 2$, compute $t_n$ for $n \le 40$ by a method of your choosing, report it against claims 2 and 3, and compare the series truncated near its least term with $\rho_f(N)$ computed directly from logarithmic integrals at $K = 8$.
3. Whether any claim can be sharpened, and whether you know this result in the literature (say "not known to me" if not).
