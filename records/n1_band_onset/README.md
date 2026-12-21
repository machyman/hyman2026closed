# Band onset below 10^14 (Remark 3.5 [rem:band_onset])

Two interval-arithmetic programs and an exact recount, written and run by ChatGPT (OpenAI) and deposited as it delivered them. The file headers record what the platform showed when they were written.

| File | What it does |
|---|---|
| [`MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_1.py`](MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_1.py) | Primary certificate: fixed-point integer intervals, every operation rounded outward; finds where the band of Corollary 3.4 [cor:band] begins (C = 0.06 and C = 0.058) and the largest value from 10^8 and from 10^9 |
| [`MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_3.py`](MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_3.py) | Second certificate, written separately: `Decimal` intervals with floor and ceiling contexts and its own segmented sieve for the grid counts |
| [`MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_2.cpp`](MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_code_2.cpp) | Exact pi(x) by the Lucy-Hedgehog method for the 126 arguments up to 10^14 (the recount in Data Accessibility) |
| [`run.sh`](run.sh) | Builds the recount, runs both certificates and compares every output with `evidence/` |
| [`MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_statements.md`](MACR_ChatGPT_hyman2026closed_v1_42_1_2026-12-19_dev_EX-07_FINAL_statements.md) | The statements the programs certify |
| `evidence/` | The logs, grids and recount of the original run |
| `source/code/` | The inputs, byte-identical to `data/exact_counts.json`, `data/offgrid_counts.json` and `LICENSE-DATA` |
| [`SHA256SUMS.origin`](SHA256SUMS.origin) | The manifest as delivered; it also lists the review report, which is not deposited |

Run from this folder: `sh run.sh` (needs g++ with OpenMP and Python 3; the recount to 10^14 takes several minutes on four threads). It ends with `PASS both methods and recount`.

`tools/summarize_external.py n1` turns `evidence/mainlog` and `evidence/independent54.log` into `data/n1_band_onset.json`, and `tools/check_recount.py evidence/full-recount.txt data/exact_counts.json` compares the recount with the deposited counts (`data/recount_1e14.json`: 127 of 127 agree). Claude reran `run.sh` and reproduced the numbers in floating point and high precision; that check did not certify them, so the paper credits the certification to these programs.
