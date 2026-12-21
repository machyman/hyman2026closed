# Certificates and checks

Each result below rests on a computation or a check, and this page says where to find it. Numbers and file names refer to manuscript v1_44_2. Section, theorem and equation numbers carry the label they come from in square brackets.

## Exact prime counts

- $\pi(d \cdot 10^k)$ at every digit boundary up to $9 \cdot 10^{18}$ comes from the `primecount` library ([`scripts/exact_counts.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/exact_counts.py), output [`data/exact_counts.json`](https://github.com/machyman/hyman2026closed/blob/main/data/exact_counts.json)).
- A count by a different method, the Lucy–Hedgehog algorithm, agrees with all 127 deposited counts up to $10^{14}$ ([`records/n1_band_onset/`](https://github.com/machyman/hyman2026closed/tree/main/records/n1_band_onset); comparison in [`data/recount_1e14.json`](https://github.com/machyman/hyman2026closed/blob/main/data/recount_1e14.json)). Above $10^{14}$ the counts rest on `primecount` alone.
- A second program written separately, with `sympy` in place of `primecount`, repeats the counts to $10^{12}$, the constants of Theorem 3.1 [thm:rh] and the coefficients of Theorem 2.4 [thm:all_orders] through fourth order ([`scripts/s13_crosschecks.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/s13_crosschecks.py)).

## Certified bounds

| Result | What is certified | Where |
|---|---|---|
| Corollary 3.3 [cor:effective] | The model values and the Dusart enclosures for $K = 19$ and $22 \le K \le 10^4$, in interval arithmetic | [`cor32_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/cor32_certificate.py), [`cor32_dusart_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/cor32_dusart_certificate.py) |
| Corollary 3.4 [cor:band], model part | The model part for every $K \ge 14$, in ball arithmetic (`python-flint`). Every acceptance compares the whole ball with the target, rounded outward | [`band_model_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/band_model_certificate.py) |
| Corollary 3.4 [cor:band], arithmetic part | The bound on the arithmetic part from Theorem 3.1(ii) [thm:rh], Johnston's verification and Dusart's bounds | [`band_arith_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/band_arith_certificate.py) |
| Corollary 3.4 [cor:band], checks | The enclosures against direct quadrature, and the constants | [`band_check.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/band_check.py); [`build_band.sh`](https://github.com/machyman/hyman2026closed/blob/main/scripts/build_band.sh) runs all of them with their planted faults |
| Corollary 3.4 [cor:band], sharp constant | $c_1^{(2)} = 0.0469$ | [`sharp_c2_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/sharp_c2_certificate.py) |
| SI Section A9 [SI:sec:esm_rh], Step 4 | $\sqrt{N}\max_d \lvert G_d(N)\rvert \le 1.84$ for every real $N$ in $[10^4, 10^{19}]$, from Büthe's bound and the exact counts | [`n3_buthe_certificate.py`](https://github.com/machyman/hyman2026closed/blob/main/scripts/n3_buthe_certificate.py); its attack program and sieve in [`records/n3_arith_bound/`](https://github.com/machyman/hyman2026closed/tree/main/records/n3_arith_bound) |
| Remark 3.5 [rem:band_onset] | Where the band begins below $10^{14}$: two interval-arithmetic programs written separately | [`records/n1_band_onset/`](https://github.com/machyman/hyman2026closed/tree/main/records/n1_band_onset) |

The outputs of every certificate are in [`data/`](https://github.com/machyman/hyman2026closed/tree/main/data). [`scripts/scan_G.c`](https://github.com/machyman/hyman2026closed/blob/main/scripts/scan_G.c) is a separate exact scan of $G_d$ to $10^{10}$, used as a crossed check.

## Planted errors

Each checker was also run with a deliberately planted error, to show that it fails when it should. Those runs are in [`records/negative_controls/`](https://github.com/machyman/hyman2026closed/tree/main/records/negative_controls). Scripts that take `--plant` say so in their headers.

## Separate proofs

For several results of the electronic supplementary material, a fresh conversation given only a self-contained packet proved the statement again and checked it numerically. The packets and the verbatim reports are in [`records/verification/`](https://github.com/machyman/hyman2026closed/tree/main/records/verification), with an index of which result each pair checks.

## Printed numbers

[Printed numbers](NUMBERS.md) lists every number the paper prints from a computation, with the script and output that produce it. `tools/check_ledger.py` compares them on each release; for v1_44_2 it finds no disagreement.

## Reproducing everything

The [home page](README.md) gives the quick start: `regen_all.sh` reruns every script, and `compare_outputs.py` compares the new outputs with the deposited ones. The band-onset programs, the arithmetic-bound certificate and the scan of $G_d$ run separately, as their folders and headers explain.
