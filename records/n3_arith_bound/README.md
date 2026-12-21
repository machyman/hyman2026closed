# Unconditional bound on the arithmetic part below 10^19 (SI Step 4)

The certificate is `scripts/n3_buthe_certificate.py` (output `data/n3_buthe_cert.json`): from Buthe's explicit bound (Math. Comp. 87 (2018), Theorem 2) and the exact counts, it certifies sqrt(N) max_d |G_d(N)| <= 1.84 for every real N in [10^4, 10^19]. It was written by Claude in a fresh conversation given only a packet. ChatGPT (OpenAI) re-certified the bound independently; that re-certification is not deposited.

| File | What it does |
|---|---|
| [`MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_2.py`](MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_2.py) | Attacks the certificate: convergence in the box width, an independent Monte Carlo path, planted faults, extreme cases; output `data/n3_checks.json` |
| [`MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_3.c`](MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_code_3.c) | A plain segmented sieve that recounts the digit-boundary counts the certificate uses |
| [`MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_statements.md`](MACR_Claude_hyman2026closed_v1_42_1_2026-12-19_dev_EX-09_statements.md) | The statements certified |
| `*_output.txt`, `*_output.json` | The outputs of the original run (`code_1` is `scripts/n3_buthe_certificate.py`) |

`scripts/scan_G.c` is a separate exact scan of G_d to 10^10, written by Claude as a crossed check (`data/scanG_1e10.json`, through `tools/summarize_external.py`).
