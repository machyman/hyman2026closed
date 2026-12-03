# Changelog

## v1_15_1 (2026-12-03)

First version of the repository, made after the arXiv v1 posting (arXiv:2612.00674).

- Manuscript v1_15_1: the arXiv v1 text with two typographical corrections in the statement on the use of AI technologies, this repository's address, and one more script in the ESM list (§D3).
- New driver `regen_all.sh` and comparison script `compare_outputs.py`.
- New `scripts/esm_closed_form_tables.py`, which computes main Table 5 and ESM Tables 4–6 from their closed forms and checks them against the printed values.
- New `tools/check_compare_pi.py`, which checks the counts in `data/compare_endpoints.json` against `data/exact_counts.json`.
- Citation key changed from `hyman2026explicit` to `hyman2026closed`.
