#!/usr/bin/env python3
"""NUMERICAL check (not a proof): closed forms for the full-lattice fake cluster with weights 1/(1-rho_m):
   phi(s)   = sum_m 1/((1-rho_m)(rho_m - s))      ?= C A(s) m(s)
   phi_d(s) = sum_m B_d(rho_m - s)/(1-rho_m)      ?= C A_d(s) m(s)
   C = L z/(10-z), m(s) = (10^{1-s}-1)/(z 10^{-s}-1), z = 10^{rho_0}.
 Direct sums are truncated at |m| <= M (error O(1/M))."""
import mpmath as mp
mp.mp.dps = 25
L = mp.log(10); W = 2j*mp.pi/L
rho0 = mp.mpc(0.75, 14.134725); z = mp.power(10, rho0); C = L*z/(10 - z)
def Bd(d, w): return (mp.power(d+1, w) - mp.power(d, w))/(w*(mp.power(10, w) - 1))
def m(s): return (mp.power(10, 1-s) - 1)/(z*mp.power(10, -s) - 1)
s = mp.mpc(0.2, 0.1); d = 3
errs = []
for M in (500, 4000):
    ph = mp.fsum(1/((1-(rho0+k*W))*((rho0+k*W)-s)) for k in range(-M, M+1))
    phd = mp.fsum(Bd(d, rho0+k*W-s)/(1-(rho0+k*W)) for k in range(-M, M+1))
    print("M=%d  |phi-closed|=%.2e  |phi_d-closed|=%.2e" % (M, abs(ph - C*m(s)/(1-s)), abs(phd - C*Bd(d, 1-s)*m(s))))
    errs.append((abs(ph - C*m(s)/(1-s)), abs(phd - C*Bd(d, 1-s)*m(s))))
# RCS1 W3 (2026-12-14): exit status from the check (0 pass, 1 fail), so set -e in regen_all.sh stops on a failure.
# Pass: both truncation errors fall by more than 4 from M = 500 to 4000 (O(1/M) predicts 8; threshold: pick).
ok = all(errs[1][i] < errs[0][i] / 4 for i in (0, 1))
print("truncation error falls as O(1/M):", "PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
