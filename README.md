# Leading Digits of Primes: code and data

This repository holds the code, data and verification records for

> James M. Hyman, *Leading Digits of Primes: Closed Forms to All Orders, Divergence and the Riemann Hypothesis*. Preprint, arXiv:2612.00674 (2026). https://arxiv.org/abs/2612.00674

Every computed number in the paper and its electronic supplementary material (ESM) comes from a script in `scripts/`, run on the inputs in `data/`. The driver `regen_all.sh` reruns them all and logs the run, and `compare_outputs.py` checks the new outputs against the deposited ones.

Repository version: **v1_15_1** (2026-12-03). The arXiv v1 text is manuscript v1_15_0 with the completed AI statement; v1_15_1 corrects two typographical errors in that statement, points to this repository and lists one more script in ESM §D3. No result changes.

## Quick start

Python 3.10 or later.

```
python3 -m pip install -r requirements.txt
sh regen_all.sh regen_out                 # about 4 minutes
python3 compare_outputs.py data regen_out # every regenerated JSON should report MATCH
```

On 2026-12-03, a run from a fresh copy of this repository reproduced all 22 deposited JSON outputs (`records/logs/regen_all_2026-12-03.log`). The six figures it wrote matched the figures in `paper/` pixel for pixel at 100 dpi. Three of them differ in bytes only through the creation date stored in the PDF.

`FULL=1 sh regen_all.sh` also recomputes the exact prime counts to $9\cdot10^{18}$ with `primecount` and repeats the independent `sympy` count to $10^{12}$. Both take hours.

To rebuild the paper (pdfLaTeX and BibTeX; compile the ESM first, so the cross-document numbers can be checked):

```
cd paper
pdflatex hyman2026closed_SI_v1_15_1 ; bibtex hyman2026closed_SI_v1_15_1 ; pdflatex hyman2026closed_SI_v1_15_1 ; pdflatex hyman2026closed_SI_v1_15_1
pdflatex hyman2026closed_v1_15_1    ; bibtex hyman2026closed_v1_15_1    ; pdflatex hyman2026closed_v1_15_1    ; pdflatex hyman2026closed_v1_15_1
```

The two documents give each other's numbers through macros (`\esm…` in the main text, `\main…` in the ESM). `tools/check_esm_refs.py` checks them against the other document's `.aux` file.

## Repository structure

| Path | Contents |
|---|---|
| `paper/` | LaTeX sources of the main text and the ESM, `main.bib`, the figure PDFs they include, and the compiled PDFs |
| `scripts/` | Every script the paper names. Each header states its inputs, outputs and usage |
| `data/` | Inputs (the exact prime counts and two derived tables) and the deposited outputs of the scripts, as JSON |
| `records/` | Verification records: the claim map, the planted-error runs of the checkers (`negative_controls/`) and logs of earlier runs (`logs/`) |
| `legacy/` | Earlier scripts kept as a record: `make_figs_s33.py` and the driver `regen_s27.sh`. They are not needed for any number or figure. `make_figs_s33.py` writes figure files with the same names as the current scripts, so do not run it |
| `tools/` | `check_esm_refs.py` (cross-document numbers) and `check_compare_pi.py` (checks the counts stored in `data/compare_endpoints.json` against `data/exact_counts.json`) |
| `regen_all.sh` | Runs every generator in order and writes to an output folder, never over `data/` or `paper/` |
| `compare_outputs.py` | Compares regenerated JSON with the deposited JSON, to a relative tolerance of $10^{-9}$ |
| `requirements.txt` | Pinned package versions |
| `AI_DOCUMENTATION.md` | How AI tools were used and where the records are |
| `CITATION.cff` | How to cite this repository and the paper |
| `CHANGELOG.md` | Changes between repository versions |
| `LICENSE`, `LICENSE-DATA` | MIT licence for the code; CC BY 4.0 for the data and records |

## Inputs

| File | What it is | Source |
|---|---|---|
| `data/exact_counts.json` | $\pi(d\cdot10^k)$ for $d = 1,\dots,10$ and $k \le 18$ (171 values) | `scripts/exact_counts.py` with `primecount` (Kim Walisch's implementation, via `primecountpy` 0.2.1) |
| `data/compare_endpoints.json` | Digit counts and first-order residuals at $N = 10^K$, $K = 1,\dots,18$ | Assembled by an earlier version of the pipeline. Its counts agree with `exact_counts.json` at all 180 entries (`tools/check_compare_pi.py`, run by `regen_all.sh`) |
| `data/ll_moments.json` | Method-of-moments inputs for the Luque–Lacasa constants | `scripts/ll_moments.py` from `compare_endpoints.json` |

## Where each table and figure comes from

**Main text**

| Item | Generator | Inputs | Output |
|---|---|---|---|
| Tables 1 and 2 | `tables_v1_1_0.py` | `exact_counts.json` | `tables_v1_1_0.json` |
| Tables 3 and 4 | Text (summary and notation); no data | | |
| Table 5 | `esm_closed_form_tables.py` (closed form, checked against the printed values) | none | `esm_closed_form_tables.json` |
| Table 6 | `two_scale_check.py` (calls `primecount` directly) | none | `two_scale_check.json` |
| Figure 1(a) | `hero_coords.py`; the panel is drawn in the LaTeX source from its output | `exact_counts.json` | `hero_coords.json` |
| Figure 1(b) | `fig_hero_collapse.py` | `exact_counts.json` | `fig_hero_collapse.pdf` |
| Figure 2 | `fig_Pd_sawtooth.py` | none | `Pd_sawtooth.pdf` |
| Figure 3 | `make_figs_s12.py` | `rh_constants.json`, `exact_counts.json`, `ll_constants_s12.json` | `fig_expansion.pdf` |
| Figure 4 | `fig_sawtooth_exact.py`; points checked by `crosscheck_s25.py` | `exact_counts.json` | `fig_sawtooth_exact.pdf`, `sawtooth_exact.json` |
| Figure 5 | `make_fig_ll_s34.py` | `ll_constants_s12.json`, `ll_fits_s34.json` | `fig_ll_constants.pdf` |

**Results in the main text**

| Result | Scripts |
|---|---|
| Coefficients of the expansion to all orders, and their checks against the li-model | `asymptotics.py`, `e1_offendpoint.py` |
| Coefficient asymptotics (divergence) | `coeff_asymptotics.py` |
| Identity with Berger and Rahmatidehkordi's $g_2$ | `berger_g2_check.py` |
| Constants of the Riemann hypothesis theorem | `rh_constants.py` |
| Effective bound (Corollary 3.2) | `cor32_certificate.py` (interval certificate, $16 \le K \le 1000$), `cor32_dusart_certificate.py` (Dusart enclosures, $K = 19$ and $22 \le K \le 10^4$) |
| Gap ranges and the $R(x)$-model comparison | `models_gap.py`, `rmodel_shift.py` |
| Luque–Lacasa constants and the identity $a_p = 1-\kappa$ | `ll_moments.py`, `ll_constants_s12.py`, `ll_identity_symbolic.py` |
| Finite-range Luque–Lacasa fits, primes and actual zeta zeros | `ll_fits_s34.py` (zeros counted with `mpmath.nzeros`; about 3 minutes) |
| Singular weights after the any-estimator corollary | `check_singular.py`, `check_singular2.py` |
| Independent second program | `s13_crosschecks.py` (exact counts to $10^{12}$ with `sympy`, the RH constants, the coefficients to fourth order) |

**ESM**

| Item | Generator |
|---|---|
| Table 1 | `c2_closed_form.py` |
| Tables 2 and 3 | `rh_constants.py` |
| Tables 4, 5 and 6 | `esm_closed_form_tables.py`; the TV column of Table 6 also by `tv_base100.py` |
| Tables 7, 8, 9 and 10 | `tables_v1_1_0.py`; Table 9 also uses `ll_constants_s12.py` |
| Table 11 | Text (taxonomy); no data |
| Applications table (unnumbered) | `esm_rratio_tables.py`, `rratio_endpoints.py`, `rratio_recompute.py` |
| Figure 1 | `make_figs_s12.py` (`fig_rh_gap.pdf`) |
| Figures 2 and 3 | Drawn in the LaTeX source from tabulated values |
| Checks cited in the ESM | `s14_checks.py`, `s17_checks.py`, `n4_algebra.py`, `n5_control_closedform.py` |

`make_figs_s12.py` also writes an older `fig_ll_constants.pdf`; `regen_all.sh` runs `make_fig_ll_s34.py` after it, which writes the figure printed in the paper. `luque_lacasa.py` is the original Luque–Lacasa calculation. The ESM keeps it as a legacy record, and `ll_moments.py` imports two of its functions, so it stays in `scripts/`.

## Verification records

- `records/hyman2026closed_v1_15_1_ClaimMap.md`: each headline claim, where it is stated and proved, and whether it is proved, conditional, computed or numerical.
- `data/cor32_certificate.json`, `data/cor32_dusart_certificate.json`: the interval certificates.
- `data/s13_crosschecks.json`, `data/s14_checks.json`, `data/s17_checks.json`: outputs of the separately written checkers.
- `records/negative_controls/`: the same checkers run with a planted error (`--plant`). Each one fails, as it should.
- `records/logs/`: logs of earlier logged runs.
- `regen_out/regen_all.log` (after you run the driver): the log of your own run.

## Use of AI

AI tools were used in this work; see the article's statement on the use of AI technologies, and `AI_DOCUMENTATION.md`.

## Licence

- Code (`scripts/`, `tools/`, `legacy/`, `regen_all.sh`, `compare_outputs.py`): MIT licence, in `LICENSE`.
- Data and records (`data/`, `records/`): Creative Commons Attribution 4.0 International (CC BY 4.0), in `LICENSE-DATA`.
- `paper/`: the manuscript, © 2026 James M. Hyman. It is included so that the paper can be rebuilt and checked; it is not covered by either licence above.

## Citation

Please cite the paper; `CITATION.cff` gives the details.

## Contact

James M. Hyman, Department of Mathematics, Tulane University, New Orleans, LA 70118. mhyman@tulane.edu. ORCID 0000-0001-5247-5794.
