/*
 * MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_3.c
 *
 * Independent check of the deposited counts pi(m*10^k) that statement B uses:
 * a plain segmented sieve of Eratosthenes over the odd numbers (no
 * combinatorial prime counting, so it shares no algorithm with primecount).
 * Prints "x pi(x)" for every digit boundary m*10^k <= LIMIT, k >= 1.
 *
 * Build: gcc -O3 -march=native -o pisieve THIS.c
 * Run:   ./pisieve 100000000000 > PI_SIEVE.txt
 * Environment used: gcc 13.3.0, Linux x86-64. Deterministic (no seed).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

int main(int argc, char **argv) {
    uint64_t limit = argc > 1 ? strtoull(argv[1], 0, 10) : 10000000000ULL;
    /* targets: m*10^k <= limit, k >= 1 */
    uint64_t tg[256]; int nt = 0;
    for (uint64_t p10 = 10; p10 <= limit; p10 *= 10) {
        for (int m = 1; m <= 9; m++) if (m * p10 <= limit) tg[nt++] = m * p10;
        if (p10 > limit / 10) break;
    }
    /* sorted already (k outer, m inner); add limit's own power if it is one */
    uint64_t r = (uint64_t)sqrtl((long double)limit) + 2;
    char *small = calloc(r + 1, 1);
    uint32_t *pr = malloc(sizeof(uint32_t) * (r / 2 + 10)); int np = 0;
    for (uint64_t i = 2; i <= r; i++) if (!small[i]) {
        if (i > 2) pr[np++] = (uint32_t)i;
        for (uint64_t j = i * i; j <= r; j += i) small[j] = 1;
    }
    const uint64_t SEG = 1u << 21;              /* odd numbers per segment */
    unsigned char *seg = malloc(SEG);
    uint64_t *nxt = malloc(sizeof(uint64_t) * np);  /* next odd multiple index */
    for (int i = 0; i < np; i++) { uint64_t p = pr[i]; nxt[i] = (p * p - 1) / 2; }
    /* index j <-> odd n = 2j+1 ; j = 0 is n = 1 (not prime) */
    uint64_t total = 1;   /* the prime 2 */
    int ti = 0;
    uint64_t jmax = (limit - 1) / 2;   /* largest odd <= limit */
    for (uint64_t lo = 0; lo <= jmax && ti < nt; lo += SEG) {
        uint64_t hi = lo + SEG; if (hi > jmax + 1) hi = jmax + 1;
        memset(seg, 1, hi - lo);
        if (lo == 0) seg[0] = 0;
        for (int i = 0; i < np; i++) {
            uint64_t p = pr[i], j = nxt[i];
            if (j >= hi) continue;
            for (; j < hi; j += p) seg[j - lo] = 0;
            nxt[i] = j;
        }
        /* count, emitting every target inside this segment */
        uint64_t j = lo;
        while (ti < nt) {
            uint64_t T = tg[ti];
            uint64_t jt = (T - 1) / 2;    /* last odd index <= T */
            if (T < 3) { printf("%llu %llu\n", (unsigned long long)T, (unsigned long long)(T >= 2)); ti++; continue; }
            if (jt >= hi) break;
            for (; j <= jt; j++) total += seg[j - lo];
            printf("%llu %llu\n", (unsigned long long)T, (unsigned long long)total);
            ti++;
        }
        for (; j < hi; j++) total += seg[j - lo];
    }
    fflush(stdout);
    return 0;
}
