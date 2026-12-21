/* XMR-2 check (Claude) of the attained value M and of the maximum of sqrt(N)|G_d(N)| on [1e4, NMAX], NMAX <= 1e10.
 * G_d = pi_d/pi - I_d/I, I = li - li(2), I_d = integral of 1/log t over the digit-d part of [2, N].
 * Between primes and inside a phase, sqrt(x) G_d is increasing for an inactive digit and decreasing for the
 * active one (derivative sign: p/P + (c/I)(2x/(I log x) - 1) > 0 for the fixed group, since 2x/log x > I(x)
 * for x >= 1e4). So every extreme is at a prime (left limit or value) or at a phase boundary; all are
 * evaluated. li in long double by the series gamma + log log x + sum u^n/(n n!). Floating point, not a
 * certificate. Written in the synthesizer conversation 2026-12-20 without reading the seat's code. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long double R;
static R li(R x) {
    R u = logl(x), s = 0, t = 1;
    for (int n = 1; n < 400; n++) { t *= u / n; R term = t / n; s += term; if (term < 1e-22L * s) break; }
    return 0.5772156649015328606065120900824024L + logl(u) + s;
}
static R LI2;
static long long pid[10], pitot;
static R Ida[10];          /* I_d at the current phase start */
static R Ia;               /* I at the current phase start */
static int act;            /* active digit (current m) */
static double best = 0, bestx = 0; static int bestd = 0, bests = 0; static char bestside = '?';
static double dmax[30]; static double dmaxx[30]; static int dmaxd[30], dmaxs[30];

static void eval(double x, int K, char side) {
    R I = li((R)x) - LI2;
    R sq = sqrtl((R)x);
    for (int d = 1; d <= 9; d++) {
        R Id = Ida[d] + (d == act ? I - Ia : 0);
        R g = sq * ((R)pid[d] / (R)pitot - Id / I);
        double a = fabs((double)g);
        if (a > best) { best = a; bestx = x; bestd = d; bests = g > 0 ? 1 : -1; bestside = side; }
        if (a > dmax[K]) { dmax[K] = a; dmaxx[K] = x; dmaxd[K] = d; dmaxs[K] = g > 0 ? 1 : -1; }
    }
}
static int lead(uint64_t p) { while (p >= 10) p /= 10; return (int)p; }

int main(int argc, char **argv) {
    uint64_t NMAX = (uint64_t)atof(argc > 1 ? argv[1] : "1e8");
    LI2 = li(2.0L);
    uint64_t r = (uint64_t)sqrt((double)NMAX) + 2;
    char *small = calloc(r + 1, 1);
    uint64_t *bp = malloc(sizeof(uint64_t) * (r + 1)); size_t nb = 0;
    for (uint64_t i = 2; i <= r; i++) if (!small[i]) { bp[nb++] = i; for (uint64_t j = i * i; j <= r; j += i) small[j] = 1; }
    const uint64_t SEG = 1u << 22;
    char *seg = malloc(SEG);
    uint64_t *nxt = malloc(sizeof(uint64_t) * nb);
    for (size_t i = 1; i < nb; i++) nxt[i] = bp[i] * bp[i];
    pid[2] = 1; pitot = 1;
    /* phases start at 1e4 (K = 4); count primes below 1e4 first, then set the phase state at 1e4 */
    int K = 4, m = 1; uint64_t H = 10000, nextB = 10000;   /* next phase boundary to process */
    int started = 0;
    for (uint64_t lo = 3; lo <= NMAX; lo += 2 * SEG) {
        uint64_t hi = lo + 2 * SEG; if (hi > NMAX + 1) hi = NMAX + 1;
        memset(seg, 0, SEG);
        for (size_t i = 1; i < nb; i++) {
            uint64_t p = bp[i]; if (p * p >= hi) break;
            uint64_t s = nxt[i];
            for (; s < hi; s += 2 * p) seg[(s - lo) >> 1] = 1;
            nxt[i] = s;
        }
        for (uint64_t n = lo; n < hi; n += 2) {
            if (seg[(n - lo) >> 1]) continue;
            while (nextB < n && nextB <= NMAX) {
                /* phase boundary nextB = m*H: evaluate left limit (old phase) then switch and evaluate */
                double xb = (double)nextB;
                if (started) eval(xb, (m == 1 ? K - 1 : K), 'L');
                /* new phase state: active digit m, I_d at the boundary */
                R Ib = li((R)nextB) - LI2;
                if (!started) {
                    /* I_d(1e4) from scratch: sum over digit blocks of [2, 1e4] */
                    for (int d = 1; d <= 9; d++) {
                        R s = 0; R base = 1;
                        for (int k = 0; k < 4; k++, base *= 10) {
                            R a = d * base, b = (d + 1) * base;
                            if (a < 2) a = 2;
                            if (b > a) s += li(b) - li(a);
                        }
                        Ida[d] = s;
                    }
                    started = 1;
                } else {
                    /* the block of the old active digit is complete: its I_d grew by Ib - Ia */
                    Ida[act] += Ib - Ia;
                }
                Ia = Ib; act = m;
                eval(xb, K, 'B');
                m++; if (m == 10) { m = 1; K++; H *= 10; nextB = H; } else nextB = (uint64_t)m * H;
            }
            if (started) {
                int Kc = (m == 1) ? K - 1 : K;
                eval((double)n, Kc, 'L');
                pid[lead(n)]++; pitot++;
                eval((double)n, Kc, 'R');
            } else { pid[lead(n)]++; pitot++; }
        }
    }
    printf("NMAX %.0f pi %lld\n", (double)NMAX, pitot);
    for (int k = 4; k < 12; k++) if (dmax[k] > 0) printf("K=%d max sqrt(N)|G_d| %.12f at N=%.0f d=%d sign %+d\n", k, dmax[k], dmaxx[k], dmaxd[k], dmaxs[k]);
    printf("overall max %.15f at N=%.0f d=%d sign %+d side %c\n", best, bestx, bestd, bests, bestside);
    return 0;
}
