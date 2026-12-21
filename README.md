# Leading Digits of Primes: code and data

This repository holds the code, data and verification records for

> James M. Hyman, *Leading Digits of Primes: Closed Forms to All Orders, Divergence and the Riemann Hypothesis*. Preprint, arXiv:2612.00674 (2026). https://arxiv.org/abs/2612.00674

Every computed number in the paper and its electronic supplementary material (ESM) comes from a script in `scripts/`, run on the inputs in `data/`. The driver `regen_all.sh` reruns them all and logs the run, and `compare_outputs.py` checks the new outputs against the deposited ones.

This release reproduces manuscript **v1_44_2** (December 2026). Table, figure and result numbers below refer to that version.

**Start here:** the [paper](paper/hyman2026closed_v1_44_2.pdf) and its [supplement](paper/hyman2026closed_SI_v1_44_2.pdf); [certificates and checks](CHECKS.md); [where each printed number comes from](NUMBERS.md); [use of AI](AI_DOCUMENTATION.md); [changelog](CHANGELOG.md). The same pages, with a sidebar and search, are at https://machyman.github.io/hyman2026closed/.

## Quick start

Python 3.12 or later (the pinned numpy needs 3.12).

```
python3 -m pip install -r requirements.txt
sh regen_all.sh regen_out                 # about 15 minutes on two cores
python3 compare_outputs.py data regen_out # 42 JSON outputs and 7 figures; 0 failures expected
```

`primecountpy` is required even in the default run: `two_scale_check.py` calls it for the counts between decade cutoffs. `FULL=1 sh regen_all.sh` also recomputes the exact prime counts to $9\cdot10^{18}$ with `primecount` and repeats the independent `sympy` count to $10^{12}$. Both take hours. The half-integer counts of Figure 1 [fig:hero], panel (b) (`data/offgrid_counts.json`) are read as deposited data; `scripts/offgrid_counts.py` recomputes them in about 20 minutes.

**Exit codes.** Every checking script exits nonzero when a check fails, so `regen_all.sh` (which runs under `set -e`) stops at the first failure. Fifteen scripts also take `--plant`, which plants a known error (`lateral_sums.py --plant --cf` plants a second one, in the constant C_f): `d_constant.py`, `next_terms.py`, `rinf_check.py`, `borel_numerator.py`, `borel_quotient.py`, `lateral_sums.py`, `zero_phases.py`, `signed_errors.py`, `ex02_general_weight.py`, `n1_phase_divergence.py`, `n2_optimal_truncation.py`, `s13_crosschecks.py`, `s14_checks.py`, `s17_checks.py` and `cor32_certificate.py`. With `--plant` a script exits 0 only if its checks catch the planted error. `scripts/check_exit.py` implements the rule for the first seven.

## Where each output comes from

One row per step of `regen_all.sh`, in the order it runs them. Inputs are in `data/`; outputs go to the folder named on the command line.

| Step | Script | Inputs | Output | In the paper |
|---|---|---|---|---|
| `exact_counts` (FULL=1) | `scripts/exact_counts.py` | — | `exact_counts.json` | Input `exact_counts.json` (FULL=1 only; hours) |
| `tables_v1_1_0` | `scripts/tables_v1_1_0.py` | `data/exact_counts.json` | `tables_v1_1_0.json` | Main Table 1 [tab:discovery]; SI Tables 8–11 [SI:tab:esm_prime_frequencies]–[SI:tab:esm_verification] (Table 10 [SI:tab:esm_alpha_comparison] also uses `ll_constants_s12.py`; ESM Tables 7–10 before v1_36_0) |
| `two_scale_check` | `scripts/two_scale_check.py` | — | `two_scale_check.json` | Main Table 4 [tab:two_scale_validation], including the Decade-only column (calls `primecount` directly) |
| `check_compare_pi` | `tools/check_compare_pi.py` | `data/compare_endpoints.json`, `data/exact_counts.json` | — (prints a check) | Data check: `compare_endpoints.json` against `exact_counts.json` |
| `esm_closed_form` | `scripts/esm_closed_form_tables.py` | — | `esm_closed_form_tables.json` | Corollary 2.2 [cor:constants]; SI Tables 5–7 [SI:tab:gbl_probs]–[SI:tab:base_scaling] |
| `asymptotics_model` | `scripts/asymptotics.py` | — | `model_endpoints.json` | Theorem 2.4 [thm:all_orders]; model values behind Corollary 3.3 [cor:effective] |
| `e1_offendpoint` | `scripts/e1_offendpoint.py` | — | `e1_offendpoint.json` | Coefficients off the decade cutoffs; SI, after Proposition A.24 [SI:prop:esm_phase] |
| `coeff_asymptotics` | `scripts/coeff_asymptotics.py` | — | `coeff_asymptotics.json` | Corollary 2.6 [cor:divergence]; Figure 2 [fig:headline] and Figure 4 [fig:divergence], panel (a) |
| `ex02_general_weight` | `scripts/ex02_general_weight.py` | — | `ex02_general_weight.json` | Theorem 2.5 [thm:divergence], parts (i)–(iii); SI Proposition A.23 [SI:prop:esm_general_weights] |
| `j2_example` | `scripts/j2_example.py` | — | `j2_example.json` | Degenerate weight with $j = 2$ (§2.3 [sec:divergence]; SI, after Proposition A.23 [SI:prop:esm_general_weights]) |
| `n1_phase_divergence` | `scripts/n1_phase_divergence.py` | — | `n1_phase.json` | Theorem 2.5 [thm:divergence] at every cutoff phase; SI Proposition A.24 [SI:prop:esm_phase] |
| `n2_optimal_truncation` | `scripts/n2_optimal_truncation.py` | — | `n2_trunc.json` | Theorem 2.5 [thm:divergence], part (iv), the bound; SI Proposition A.25 [SI:prop:esm_trunc] |
| `offphase_1overK` | `scripts/offphase_1overK.py` | — | `offphase_1overK.json` | Corollary 2.6 [cor:divergence] in powers of $1/K$; SI, after Proposition A.24 [SI:prop:esm_phase] |
| `d_constant` | `scripts/d_constant.py` | — | `d_constant.json` | Theorem 2.5 [thm:divergence], part (iv), the constant $\mathcal D(f,\eta)$; SI Proposition A.26 [SI:prop:esm_D] |
| `next_terms` | `scripts/next_terms.py` | — | `next_terms.json` | Theorem 2.5 [thm:divergence], part (iv), the next two terms; SI Proposition A.27 [SI:prop:esm_next] |
| `rinf_check` | `scripts/rinf_check.py` | — | `rinf_check.json` | SI Proposition A.28 [SI:prop:esm_rinf], the coefficient of $\lambda^{-3/2}$ |
| `borel_numerator` | `scripts/borel_numerator.py` | — | `borel_numerator.json` | SI Proposition A.29 [SI:prop:esm_borel], the Borel transform of the numerator |
| `borel_quotient` | `scripts/borel_quotient.py` | — | `borel_quotient.json` | SI Proposition A.30 [SI:prop:esm_quotient], the Borel transform of the quotient: local form at 1 and the expansion of t_n in 1/n |
| `lateral_sums` | `scripts/lateral_sums.py` | — | `lateral_sums.json` | SI Proposition A.31 [SI:prop:esm_lateral], the lateral Borel sums of the quotient series and the dependence of D on the lower limit |
| `zero_phases` | `scripts/zero_phases.py` | — | `zero_phases.json` | §2.3 [sec:divergence], the sign rule, the 18 zero phases of the strength and the 10 of the truncation constant; Figure 4 [fig:divergence], panel (c); SI Table 4 [SI:tab:esm_phases] |
| `signed_errors` | `scripts/signed_errors.py` | — | `signed_errors.json` | §2.3 [sec:divergence], signed prime and model errors for digit 9 at 10^16 |
| `useful_length` | `scripts/useful_length.py` | `data/exact_counts.json` | `useful_length.json` | §2.3 [sec:divergence], the useful length of the series |
| `berger_g2_check` | `scripts/berger_g2_check.py` | — | `berger_g2_check.json` | §2.1 [sec:two_scale] (Theorem 2.1 [thm:prime_main]), identity with Berger and Rahmatidehkordi's $g_2$ |
| `c2_closed_form` | `scripts/c2_closed_form.py` | — | — (prints a check) | SI Table 1 [SI:tab:esm_cd2_values] |
| `n4_algebra` | `scripts/n4_algebra.py` | — | — (prints a check) | Algebra check cited in the ESM |
| `n5_control_closedform` | `scripts/n5_control_closedform.py` | — | — (prints a check) | Closed-form control cited in the ESM |
| `rh_constants` | `scripts/rh_constants.py` | `data/exact_counts.json` | `rh_constants.json` | Theorem 3.1 [thm:rh]; SI Table 2 [SI:tab:esm_rh_constants] and Table 3 [SI:tab:esm_effective] |
| `cor32_certificate` | `scripts/cor32_certificate.py` | — | `cor32_certificate.json` | Corollary 3.3 [cor:effective], interval certificate ($16 \le K \le 1000$) |
| `cor32_dusart` | `scripts/cor32_dusart_certificate.py` | `data/exact_counts.json` | `cor32_dusart_certificate.json` | Corollary 3.3 [cor:effective], Dusart enclosures ($K = 19$, $22 \le K \le 10^4$) |
| `band_model` | `scripts/band_model_certificate.py` | — | `band_model_cert.json` | Corollary 3.4 [cor:band], model part: ball arithmetic (python-flint) for every $K \ge 14$ |
| `sharp_c2` | `scripts/sharp_c2_certificate.py` | `scripts/band_model_certificate.py` | `sharp_c2_cert.json` | Corollary 3.4 [cor:band]: the sharp constant $c_1^{(2)}$ (ball and Taylor arithmetic; planted fault in `records/negative_controls/sharp_c2_cert_planted.json`) |
| `band_arith` | `scripts/band_arith_certificate.py` | `data/exact_counts.json` | `band_arith_cert.json` | Corollary 3.4 [cor:band], arithmetic part (Theorem 3.1(ii); Johnston; Dusart Theorem 5.1 and (5.4)) |
| `band_check` | `scripts/band_check.py` | the two band outputs | `band_check.json` | Corollary 3.4 [cor:band]: independent quadrature, the Dusart bound, the constants; planted faults in `records/negative_controls/band_*` (`scripts/build_band.sh` runs all six) |
| `n3_buthe` | `scripts/n3_buthe_certificate.py` | `data/exact_counts.json` | `n3_buthe_cert.json` | SI Step 4 of the band proof: $\sqrt{N}\max_d \lvert G_d(N)\rvert \le 1.84$ on $[10^4, 10^{19}]$ from Büthe's bound (ball arithmetic; not run by `regen_all.sh`; attack and sieve in `records/n3_arith_bound/`) |
| `scan_G` | `scripts/scan_G.c` | — | `scanG_1e10.json` (via `tools/summarize_external.py`) | §5.1 [sec:open_problems]: exact scan of $G_d$ to $10^{10}$ (C; not run by `regen_all.sh`) |
| `n1_band_onset` | `records/n1_band_onset/run.sh` | `data/exact_counts.json`, `data/offgrid_counts.json` | `n1_band_onset.json`, `recount_1e14.json` (via `tools/summarize_external.py`, `tools/check_recount.py`) | Remark 3.5 [rem:band_onset] and the recount in Data Accessibility (interval arithmetic and C++; not run by `regen_all.sh`) |
| `models_gap` | `scripts/models_gap.py` | `data/exact_counts.json` | `models_gap.json` | §3 [sec:rh], gap ranges; SI Figure 1 [SI:fig:esm_rh_gap], $R(x)$-model comparison |
| `rmodel_shift` | `scripts/rmodel_shift.py` | — | `rmodel_shift.json` | SI, $R(x)$-model comparison after Figure 1 [SI:fig:esm_rh_gap] |
| `ll_moments` | `scripts/ll_moments.py` | `data/compare_endpoints.json` | `ll_moments.json` | §4 [sec:luque_lacasa], method-of-moments inputs |
| `ll_constants_s12` | `scripts/ll_constants_s12.py` | `data/ll_moments.json` | `ll_constants_s12.json` | Theorem 4.1 [thm:ll_constants], Corollary 4.3 [cor:ll_any_estimator] |
| `ll_identity_symbolic` | `scripts/ll_identity_symbolic.py` | — | — (prints a check) | Theorem 4.1 [thm:ll_constants], the identity $a_p = 1 - \Xi$ (symbolic) |
| `ll_fits_s34` | `scripts/ll_fits_s34.py` | `data/ll_constants_s12.json` | `ll_fits_s34.json` | §4 [sec:luque_lacasa], finite-range fits for primes and zeta zeros (about 3 minutes) |
| `check_singular` | `scripts/check_singular.py` | — | — (prints a check) | Singular weights after Corollary 4.3 [cor:ll_any_estimator] |
| `check_singular2` | `scripts/check_singular2.py` | — | — (prints a check) | Singular weights after Corollary 4.3 [cor:ll_any_estimator] |
| `esm_rratio_tables` | `scripts/esm_rratio_tables.py` | — | `esm_rratio_tables.json` | ESM applications table of earlier versions; not in v1_44_2 |
| `rratio_endpoints` | `scripts/rratio_endpoints.py` | — | `rratio_endpoints.json` | ESM applications table of earlier versions; not in v1_44_2 |
| `rratio_recompute` | `scripts/rratio_recompute.py` | `data/compare_endpoints.json` | `rratio_recompute.json` | ESM applications table of earlier versions; not in v1_44_2 |
| `tv_base100` | `scripts/tv_base100.py` | — | — (prints a check) | SI Table 7 [SI:tab:base_scaling], TV column |
| `s13_crosschecks` (FULL=1) | `scripts/s13_crosschecks.py` | `data/exact_counts.json`, `data/rh_constants.json` | `s13_crosschecks.json` | Independent second program (FULL=1 only) |
| `s14_checks` | `scripts/s14_checks.py` | — | `s14_checks.json` | SI §F1 [SI:sec:esm_zeros], zero law (Proposition F.2 [SI:prop:zero_law]) and its table check |
| `s17_checks` | `scripts/s17_checks.py` | — | `s17_checks.json` | SI §F1 [SI:sec:esm_zeros], universality (Theorem F.1 [SI:thm:universality]) |
| `hero_coords` | `scripts/hero_coords.py` | `data/exact_counts.json` | `hero_coords.json` | Figure 1 [fig:hero], panel (a), drawn in the LaTeX source from this output |
| `fig_hero_collapse` | `scripts/fig_hero_collapse.py` | `data/exact_counts.json`, `data/offgrid_counts.json` | `fig_hero_collapse.pdf`, `hero_collapse.json` | Figure 1 [fig:hero], panel (b) |
| `fig_divergence` | `scripts/fig_divergence.py` | `data/exact_counts.json` | `fig_divergence.pdf`, `fig_divergence.json` | Figure 4 [fig:divergence] |
| (none) | drawn in TikZ in the SI source | `data/esm_closed_form_tables.json` (key `main_table5_c_d`) | — | SI Figure 3 [SI:fig:esm_duality], the prime-zero duality: bars are the constants c_d and their negatives |
| `fig_headline` | `scripts/fig_headline.py` | output of `coeff_asymptotics` | `fig_headline.pdf` | Figure 2 [fig:headline] |
| `fig_Pd_sawtooth` | `scripts/fig_Pd_sawtooth.py` | — | `Pd_sawtooth.pdf` | SI Figure 2 [SI:fig:esm_sawtooth] |
| `fig_sawtooth_exact` | `scripts/fig_sawtooth_exact.py` | `data/exact_counts.json` | `fig_sawtooth_exact.pdf`, `sawtooth_exact.json` | Legacy: in neither document; its JSON feeds `crosscheck_s25.py` |
| `crosscheck_s25` | `scripts/crosscheck_s25.py` | — | `sawtooth_exact.json` | Cross-check of the sawtooth points |
| `make_figs_s12` | `scripts/make_figs_s12.py` | `data/rh_constants.json`, `data/exact_counts.json`, `data/ll_constants_s12.json` | `(figure files in OUTDIR)` | Figure 3 [fig:expansion] (`fig_expansion.pdf`); SI Figure 1 [SI:fig:esm_rh_gap] (`fig_rh_gap.pdf`) |
| `make_fig_ll_s34` | `scripts/make_fig_ll_s34.py` | `data/ll_constants_s12.json`, `data/ll_fits_s34.json` | `(figure files in OUTDIR)` | Figure 5 [fig:ll_constants] (`fig_ll_constants.pdf`) |

`make_figs_s12.py` also writes an older `fig_ll_constants.pdf`; the driver runs `make_fig_ll_s34.py` after it, which writes the figure printed in the paper. `luque_lacasa.py` is the original Luque–Lacasa calculation and is not legacy: `ll_moments.py` imports two of its functions. Main Tables 2 (results) and 3 (notation) are text. SI Figure 3 [SI:fig:esm_duality] is drawn in the LaTeX source from tabulated values, and so is panel (a) of main Figure 1 [fig:hero]. (The ESM mechanisms table, the eleventh ESM table before v1_36_0, has left the paper.) `legacy/make_figs_s33.py` is kept for history only: it is not in the driver and does not run as deposited (it imports `asymptotics` from `scripts/`).

`compare_outputs.py` compares every numerical output with the deposited one, exactly for integers (an integer on one side and a non-integer on the other is a failure) and to a relative tolerance of $10^{-9}$ otherwise. It checks only that each figure file exists and is nonempty; figures are not compared pixel by pixel. `python3 test_compare_outputs.py` runs its regression tests.

## Inputs

| File | What it is | Source |
|---|---|---|
| `data/exact_counts.json` | $\pi(d\cdot10^k)$ for $d = 1,\dots,10$ and $k \le 18$ | `scripts/exact_counts.py` with `primecount` (Kim Walisch's implementation, via `primecountpy` 0.2.1) |
| `data/offgrid_counts.json` | $\pi$ at the half-integer cutoffs of Figure 1 [fig:hero], panel (b) | `scripts/offgrid_counts.py` |
| `data/compare_endpoints.json` | Digit counts and first-order residuals at $N = 10^K$, $K = 1,\dots,18$ | Assembled by an earlier version of the pipeline; its counts agree with `exact_counts.json` (`tools/check_compare_pi.py`, run by the driver) |
| `data/ll_moments.json`, `data/ll_constants_s12.json`, `data/ll_fits_s34.json`, `data/rh_constants.json` | Inputs that later steps read as deposited | The steps of the same names |

## Repository structure

| Path | Contents |
|---|---|
| `paper/` | The compiled PDFs of the main text and the SI. The LaTeX sources are on arXiv (2612.00674) |
| `scripts/` | Every script the paper names. Each header states its inputs, outputs and usage |
| `data/` | Inputs and the deposited outputs of the scripts, as JSON |
| `records/` | Verification records: the claim map, the planted-error runs of the checkers, logs of earlier runs, the band-onset programs (`records/n1_band_onset/`), the checks of the arithmetic bound (`records/n3_arith_bound/`), and in `records/verification/` the packets and verbatim reports of the separate proofs of ESM Propositions A.23–A.27 and A.30, of main Theorem 2.5 [thm:divergence], part (v), and of the partial endpoint converse (SI Section A11 [SI:sec:esm_endpoint]) |
| `legacy/` | Earlier scripts kept as a record; not needed for any number or figure |
| `tools/` | `check_ledger.py` (printed numbers against outputs; `NUMBER_LEDGER.csv`), `summarize_external.py` and `check_recount.py` (the external logs as JSON), `ledger_page.py` (writes `NUMBERS.md` from the ledger), `check_esm_refs.py` (cross-document numbers, run on the arXiv source) and `check_compare_pi.py` |
| `regen_all.sh`, `compare_outputs.py` | The driver and the comparator |
| `requirements.txt` | Pinned package versions |
| `AI_DOCUMENTATION.md` | How AI tools were used and where the records are |
| `CHECKS.md`, `NUMBERS.md` | Where each certificate and check is; every printed number with its producer |
| `_config.yml`, `_includes/` | The GitHub Pages site (Just the Docs theme; MathJax) |
| `CITATION.cff`, `CHANGELOG.md` | How to cite; changes between releases |
| `LICENSE`, `LICENSE-DATA` | MIT licence for the code; CC BY 4.0 for the data and records |

To rebuild the paper (pdfLaTeX and BibTeX), take the LaTeX source from arXiv (2612.00674) and compile the ESM first so that the cross-document numbers can be checked; `tools/check_esm_refs.py` checks the `\esm…` macros of the main text and the `\main…` macros of the ESM against the other document's `.aux` file.

## Use of AI

AI tools were used in this work; see the article's statement on the use of AI technologies, and `AI_DOCUMENTATION.md`.

## Licence

- Code (`scripts/`, `tools/`, `legacy/`, `regen_all.sh`, `compare_outputs.py`): MIT licence, in `LICENSE`.
- Data and records (`data/`, `records/`): Creative Commons Attribution 4.0 International (CC BY 4.0), in `LICENSE-DATA`.
- `paper/`: the manuscript PDFs, © 2026 James M. Hyman. They are included so that the paper can be read beside the code; they are not covered by either licence above.

## Citation

Please cite the paper; `CITATION.cff` gives the details.

## Contact

James M. Hyman, Department of Mathematics, Tulane University, New Orleans, LA 70118. mhyman@tulane.edu. ORCID 0000-0001-5247-5794.
