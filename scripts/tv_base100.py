"""TV(b) = (1/2) sum_{d=1}^{b-1} |log_b(1+1/d) - 1/(b-1)| for SI Table 7 [SI:tab:base_scaling] (S34 fills the b = 100 cell).
Usage: python3 -I tv_base100.py"""
import mpmath as mp

mp.mp.dps = 40
for b in (3, 5, 8, 10, 16, 36, 100):
    tv = sum(abs(mp.log(1 + mp.mpf(1) / d) / mp.log(b) - mp.mpf(1) / (b - 1)) for d in range(1, b)) / 2
    print(b, mp.nstr(tv, 12))
