#!/usr/bin/env python3
"""Exact algebra (sympy) for Proposition P (no two-zero class) and NUMERICAL check of the control.
 Two-zero class {rho, rho'} with x=2^rho, u=2^rho' (x != u), weights mu + mu' = 1, c=(z-1)/9, z=10^rho=10^rho':
   mu x^j + mu' u^j = 1 + (2^j - 1) c  (j=1,2,3),   z (mu/x + mu'/u) = 1 + 4c .
 Claim: these force c in {0,1}.
"""
import sympy as sp
x, u, mu, c = sp.symbols('x u mu c')
mup = 1 - mu
z = 1 + 9*c
eqs = [mu*x + mup*u - (1 + c),
       mu*x**2 + mup*u**2 - (1 + 3*c),
       mu*x**3 + mup*u**3 - (1 + 7*c),
       z*(mu*u + mup*x) - (1 + 4*c)*x*u]
# saturate by (x-u): add t*(x-u)-1
t = sp.symbols('t')
G = sp.groebner(eqs + [t*(x - u) - 1], t, mu, x, u, c, order='lex')
elim = [g for g in G.exprs if g.free_symbols <= {c}]
print("elimination ideal in c (x != u):", [sp.factor(g) for g in elim])
# Claim checked: the elimination ideal forces c in {0, 1}.
claim_ok = bool(elim) and all(set(sp.roots(sp.Poly(g, c)).keys()) <= {0, 1} for g in elim)
G2 = sp.groebner(eqs + [t*(x - u) - 1], t, mu, c, x, u, order='lex')
print("generators free of t, mu:", [sp.factor(g) for g in G2.exprs if not ({t, mu} & g.free_symbols)][:6])

# hand derivation check: p = x+u, q = x*u
p, q = sp.symbols('p q')
e1 = (1 + c)*p - q - (1 + 3*c)
e3 = (1 + 9*c)*(p - 1 - c) - (1 + 4*c)*q
e2 = (1 + c)*(p**2 - q) - q*p - (1 + 7*c)
sol_q = sp.solve(e1, q)[0]
print("e3 after eliminating q:", sp.factor(e3.subs(q, sol_q)))
print("e2 at p=3/4:", sp.factor(e2.subs(q, sol_q).subs(p, sp.Rational(3, 4))))

# ---- control: full-lattice fake cluster, closed forms phi = C*A*m, phi_d = C*A_d*m
import mpmath as mp
mp.mp.dps = 40
L = mp.log(10)
rho0 = mp.mpc(0.75, 14.134725); zz = mp.power(10, rho0)
def b(d, w): return (mp.power(d+1, w) - mp.power(d, w))/w
def Bd(d, w): return b(d, w)/(mp.power(10, w) - 1)
def m(s): return (mp.power(10, 1-s) - 1)/(zz*mp.power(10, -s) - 1)
def A(s): return 1/(1-s)
N = 6
for d in (1, 4, 9):
    f = mp.taylor(lambda s: Bd(d, 1-s)*m(s), 0, N)
    g = mp.taylor(A, 0, N)
    a = mp.taylor(lambda s: Bd(d, 1-s), 0, N)
    r = mp.taylor(lambda s: A(s)*m(s), 0, N)
    co = [mp.fsum((f[i]*g[n-i] - a[i]*r[n-i])*mp.factorial(i)*mp.factorial(n-i) for i in range(n+1)) for n in range(N)]
    pd1 = mp.diff(lambda w: (mp.power(d+1, w) - mp.power(d, w))/(mp.power(10, w) - 1), 1)
    mp1 = mp.diff(m, 0)
    print("d=%d  H^(n+1)(0), n=0..4:" % d, [mp.nstr(abs(v), 5) for v in co[:5]],
          " predicted |H'''(0)| = |m'(0) p_d'(1)| =", mp.nstr(abs(mp1*pd1), 5))
    # Control: H'(0) = H''(0) = 0 and |H'''(0)| = |m'(0) p_d'(1)| (tolerances: pick, at 40 digits).
    claim_ok &= abs(co[0]) < mp.mpf(10) ** -30 and abs(co[1]) < mp.mpf(10) ** -30 and \
        abs(abs(co[2]) - abs(mp1 * pd1)) < mp.mpf(10) ** -20 * abs(mp1 * pd1)
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
print("claim and control:", "PASS" if claim_ok else "FAIL")
raise SystemExit(0 if claim_ok else 1)
