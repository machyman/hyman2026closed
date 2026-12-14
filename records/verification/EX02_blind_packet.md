# Blind reconstruction packet: EX-02 (decade-endpoint divergence for log-periodic weights)

You are an independent reviewer. Do not read any project files. Work only from this packet. Report the full result in your reply (it will be saved as `EX02_blind_report.md`).

## Shell rules

Write scripts with the file tool into a folder of your own under `/home/claude/ex02_blind/`, then run them by path with `python3 -I`. Do not use heredocs or long inline `python3 -c`. Do not use /tmp. One job per command. mpmath, sympy and numpy are installed.

## Definitions

- $\ell = \ln 10$. For $t > 0$ the significand is $S(t) = 10^{\{\log_{10} t\}} \in [1, 10)$.
- Let $f : [1,10) \to \mathbb{R}$ be bounded and measurable. Put
  $I_f(N) = \int_2^N f(S(t))\,dt/\ln t$, $I(N) = \int_2^N dt/\ln t$ and $\rho_f(N) = I_f(N)/I(N)$.
- $A_f = \frac19\int_1^{10} f(s)\,ds$ (the uniform mean of $f$) and $L_f = \frac1\ell\int_1^{10} f(s)\,\frac{ds}{s}$ (the logarithmic, or Benford, mean). Put $\tau_f = L_f - A_f$.

## Input result you may use (the case $f = \mathbf 1_{[d,d+1)}$ is proved in the paper; the general case follows by linearity in $f$)

At $N = 10^K$, $K \to \infty$, $\rho_f(10^K) \sim \sum_{n \ge 0} c_f^{(n)} K^{-n}$, an asymptotic expansion to all orders, whose coefficients satisfy
$$\sum_{j=0}^{n} c_f^{(j)}\, T_{n+1-j} = a_{f,n+1} \quad (n \ge 0), \qquad T_{k} = \frac{(k-1)!}{\ell^{k}},$$
$$a_{f,n} = \sum_{j=0}^{n-1}\binom{n-1}{j}\frac{(-1)^j\, m_{f,j}\,\sigma_{n-1-j}}{\ell^{j+1}},\quad m_{f,j} = \int_1^{10} f(s)(\ln s)^j\,ds,\quad \sigma_r = \sum_{i\ge1} i^r 10^{-i}.$$
(These come from writing $I_f(10^K)/10^K = \sum_{k<K} 10^{k-K}\int_1^{10} f(s)\,ds/(k\ell + \ln s)$ and expanding in powers of $1/K$.)

## Claims to test

1. **(Gamma moments.)** With $g(u) = f(e^{i\ell - u})$ for $u \in ((i-1)\ell, i\ell]$, $i \ge 1$, one has $a_{f,n+1} = \ell^{-n-1}\int_0^\infty g(u)\,u^n e^{-u}\,du$, and $c_f^{(0)} = A_f$.
2. **(Leading asymptotic.)** With $t_n = c_f^{(n)}\ell^n/n!$,
   $$t_n = \tau_f - \frac{\tau_f + \ell c_f^{(1)}}{n} + O\Bigl(\frac{1}{n^2}\Bigr).$$
   The claimed error in the moment step is $\bigl|\mathbb E\, g(\Gamma_n) - L_f\bigr| \le 2\sup|f|\cdot 0.3442^{\,n+1}$, where $\Gamma_n$ has density $u^n e^{-u}/n!$.
3. **(Degenerate case.)** If $\tau_f = 0$ and $f$ is not a.e. constant, there is a least $j \ge 1$ with $c_f^{(j)} \neq 0$, and
   $$c_f^{(n)} = -c_f^{(j)}\,\frac{(n-j)!}{\ell^{\,n-j}}\Bigl(1 + O\bigl(\tfrac1n\bigr)\Bigr).$$
4. **(Consequence.)** The series $\sum_n c_f^{(n)} K^{-n}$ diverges for every $K$ unless $f$ is a.e. constant, in which case it terminates after $n = 0$.

## What to return

1. For each claim: an independent proof, or the first step you cannot justify, or a counterexample. State every constant you use.
2. An independent numerical check: for (a) $f = \mathbf 1_{[1,2)}$, (b) $f = \mathbf 1_{[1,2)} + \lambda\,\mathbf 1_{[9,10)}$ with $\lambda$ chosen so that $\tau_f = 0$, and (c) $f \equiv 1$, compute $c_f^{(n)}$ for $n \le 40$ by a method of your choosing, and report $t_n$ against claim 2 or 3. For case (a) also report $c_f^{(1)}, c_f^{(2)}, c_f^{(3)}$ to 4 significant figures.
3. Whether any claim can be sharpened or simplified, and whether you know this result, or its digit special case, in the literature (say "not known to me" if not).
