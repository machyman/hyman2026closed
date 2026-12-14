# Changelog

## Code audit (2026-12-14, against paper v1_39_1; prepared, not yet pushed)

- `NUMBER_LEDGER.csv` (new): 56 rows covering 259 printed values of the main paper, each tied to the script and output key that produce it; `tools/check_ledger.py` (new) asserts them and now runs last in `regen_all.sh`. One known disagreement (main §2.1 prints 6.0 × 10^-3; the output gives 5.9 × 10^-3) is reported and waits for the author. `NUMBER_LEDGER_SI.csv` (new): a first screen of the SI tables.
- `scripts/two_scale_check.py`: also writes `max_err_decade_only`, the producer of Table 4's "Decade only" column, which had none; `data/two_scale_check.json` regenerated.
- Nine check scripts now exit nonzero when their check fails (`berger_g2_check.py`, `c2_closed_form.py`, `check_singular.py`, `check_singular2.py`, `crosscheck_s25.py`, `ll_identity_symbolic.py`, `n4_algebra.py`, `n5_control_closedform.py`, `offphase_1overK.py`); `data/berger_g2_check.json` and `data/offphase_1overK.json` gain a `pass` key. `cor32_certificate.py --plant` now exits 0 when it catches its planted fault, as the README says.
- References to the paper in code comments and the README carry the v1_39_1 number and its LaTeX label (`Theorem 3.1 [thm:rh]`, `SI Table 7 [SI:tab:base_scaling]`); 19 stale references in code and several in the README corrected (old ESM numbering, SI tables off by one, moved sections). Comment and documentation text only.
- README: `legacy/make_figs_s33.py` is kept for history and does not run; the three R-ratio scripts serve a table no longer in the paper.
- Removed: the root copy of `check_esm_refs.py` (identical to `tools/check_esm_refs.py`) and cache folders; `.gitignore` adds `.ruff_cache/`.

## v1_39_1 (prepared 2026-12-14; not yet pushed)

- `paper/`: v1_39_1 replaces v1_39_0; the Use of AI statement names only the tools that contributed. `AI_DOCUMENTATION.md` quotes it. Claim map v1_39_1.

## v1_39_0 (prepared 2026-12-13; not yet pushed)

No number, figure data or theorem changed.
- `paper/`: v1_39_0 sources and PDFs replace v1_38_0. A remark after Corollary 2.7 states that the strength is shared by every sequence with counting function li(x) + O(x exp(-c sqrt(log x))); Section 3 opens with the two-sided square-root law; a notation sweep; Hurlimann (2016) cited; the data statement gives the mpmath precision range 25 to 100 digits and the licences.
- `scripts/fig_divergence.py`: panel (a) title, panel (b) axis limit; `paper/fig_divergence.pdf` regenerated (`data/fig_divergence.json` byte-identical).
- `scripts/lateral_sums.py`: `--plant --cf` perturbs C_f by 1e-3; checks 1 and 2 fail as they should (`records/negative_controls/lateral_sums_cf_planted.json`). The clean run is unchanged.
- `records/`: claim map v1_39_0 (anchors remapped; row 19c added); `records/verification` names ESM Section A11; `AI_DOCUMENTATION.md` points to the current claim map. README: the source of ESM Figure 3.

## v1_38_0 (prepared 2026-12-13; not yet pushed)

No number, figure data or claim changed.
- `paper/`: v1_38_0 sources and PDFs replace v1_37_1. The strength family is written with a calligraphic T (the author's notation guide v1.4.3); one Discussion sentence now says the gap cannot stay below the square-root scale (Corollary 3.4 is a limsup); the SI proof of Corollary 3.4 writes out the block variation, its absolute constant and the thresholds; a Data Accessibility sentence notes that some script labels predate the notation.
- `scripts/fig_divergence.py`: panel (c) axis label; `paper/fig_divergence.pdf` regenerated (`data/fig_divergence.json` byte-identical).
- `records/`: claim map v1_38_0. README, CITATION.cff and AI_DOCUMENTATION.md: version only.

## v1_37_1 (prepared 2026-12-12; not yet pushed)

Manuscript v1_37_1 is a notation check against the author's notation guide v1.4.1. No claim, number or data changed.
- `paper/`: v1_37_1 sources and PDFs replace v1_37_0. The constants written tau_1, tau_2, tau_3, tau_9 (each equal to Benford's probability minus 1/9) now read Delta_d^B; the companion paper's normalized chi-squared statistic is named in words.
- `scripts/fig_divergence.py`: panel (a) title and docstring say Delta_d^B; `paper/fig_divergence.pdf` regenerated (`data/fig_divergence.json` byte-identical).
- `scripts/rh_constants.py`: Delta(x) = pi(x) - li(x) in the docstring, the helper's name and the printed label. The JSON key `E_negative_on_primes_below_2657` is kept, so `data/rh_constants.json` is byte-identical.
- `records/`: claim map v1_37_1. README, CITATION.cff and AI_DOCUMENTATION.md: version only.

## v1_37_0 (prepared 2026-12-10, updated 2026-12-11; not yet pushed)

Manuscript v1_37_0 merges two lines that both start from v1_34_3: the notation line (v1_35_0, v1_35_1: the author's notation guide, figure labels regenerated) and the content line (v1_35_0, v1_35_1, v1_36_0: the certified formal proof of the Riemann hypothesis recorded in main Remark 3.3, new Corollaries 2.7 and 3.4, Proposition 3.3 moved to ESM Section A11, ESM F2-F7 moved to the companion paper, trims). No code or data changed except as listed.

From the content line:
- Manuscript v1_36_0 (medium bump for Corollary 3.4, ruling R3.1; text trims and an ESM notation note). No code or data changed.
- paper/: v1_36_0 sources and PDFs added; records/: claim map v1_36_0, anchors realigned.
- Manuscript v1_35_1: new Corollary 3.4 (unconditional lower bound at the square-root scale). No code or data changed; the 0.29–0.72 range it quotes is computed from data/rh_constants.json.
- paper/: v1_35_1 sources and PDFs added; records/: claim map v1_35_1.
- `paper/`: v1_35_0 sources and PDFs; `main.bib` with seven new references.
- `records/`: claim map carried to v1_35_0; `negative_controls/lateral_sums_planted.json` added (output of `lateral_sums.py --plant`, run 2026-12-10 on the unmodified script).
- `README.md`: manuscript version, run time (about 15 minutes on two cores), figure count (7), description of `records/verification/`.
- `AI_DOCUMENTATION.md`: the new statement; the separate proof of the endpoint converse listed.
- `CITATION.cff`: version only; the date awaits the author.

From the notation line:

Repository for manuscript v1_37_0, which replaces v1_33_1 in `paper/` and `records/`. The manuscript adds Figure 2 (the normalized coefficients converging to Benford's excess for all nine digits), so the later main figures renumber 3 to 5; it records the separate proof of Proposition 3.3 and rewrites the statement on AI use. After Theorem 3.1 it notes what the zero-free half-plane Re s > 7/8 of an unrefereed 2026 preprint would give (`main.bib` adds `openai2026quasi`). Its notation follows the author's notation guide v1.2 (for example $\kappa$ for the GBL parameter, $F_d$ for the leading term, $\ln 10$ written out); figure labels follow. No claim or data changed.

- `scripts/fig_headline.py` draws Figure 2 from the output of `coeff_asymptotics.py`; `regen_all.sh` runs it and `compare_outputs.py` expects `fig_headline.pdf`.
- `records/verification/` adds the P33 packet, report, scripts and logs, and a comparison note.
- Labels of Figures 1, 2, 4 and 5 and ESM Figures A1 and A2 regenerated in the new notation (data unchanged); Figure 2's bars are now labelled $\Delta_d^{\mathrm B}$.
- README figure numbers, `AI_DOCUMENTATION.md` and `CITATION.cff` (version only; the date awaits the author) updated.

## v1_33_1 (prepared 2026-12-05, updated 2026-12-08; not yet pushed)

Repository for manuscript v1_33_1, which replaces v1_15_1 in `paper/` and `records/`. The manuscript adds the divergence
law of the series (main Section 2.3) and the propositions of ESM Section A behind it. Manuscript v1_33_1 differs from
v1_32_0 in prose (a new abstract among other changes) and in one corrected comparison: the remark after ESM
Proposition A.31 now subtracts in the right order. No claim or data changed.

- `compare_outputs.py` gives the one floating-point-floor residual in `lateral_sums.json` an absolute tolerance of
  1e-12, so a rerun on another platform no longer fails on it; the script's own pass/fail flags are still compared
  exactly. With the old comparator a rerun on Python 3.13 reported 1 failure of 38; with the new one, 0, and three
  planted changes to that file are still caught.

- New scripts for the divergence law and the truncation error: `n1_phase_divergence.py`, `n2_optimal_truncation.py`,
  `useful_length.py`, `offphase_1overK.py`, `d_constant.py`, `next_terms.py`, `rinf_check.py`, `borel_numerator.py`,
  `borel_quotient.py`, `lateral_sums.py`, `zero_phases.py`, `signed_errors.py`, `j2_example.py` and `ex02_general_weight.py`.
- New `fig_divergence.py` (main Figure 3) and `offgrid_counts.py`.
- New `check_exit.py`, which sets each checking script's exit status from its verdicts, and `test_compare_outputs.py`.
- `regen_all.sh` runs the new scripts, and `compare_outputs.py` compares their outputs. The exception is
  `offgrid_counts.py`, which takes about 20 minutes; its counts are read as deposited data.
- `records/negative_controls/` holds the planted-error run of every script that takes `--plant`.
- `records/verification/` holds the packets and verbatim reports of the separate proofs.
- `paper/` holds `fig_divergence.pdf` and the v1_33_1 sources; the claim map is the v1_33_1 one.

The README lists every script, what it reproduces and the expected output.

## v1_15_1 (2026-12-03)

First version of the repository, made after the arXiv v1 posting (arXiv:2612.00674).

- Manuscript v1_15_1: the arXiv v1 text with two typographical corrections in the statement on the use of AI technologies, this repository's address, and one more script in the ESM list (§D3).
- New driver `regen_all.sh` and comparison script `compare_outputs.py`.
- New `scripts/esm_closed_form_tables.py`, which computes main Table 5 and ESM Tables 4–6 from their closed forms and checks them against the printed values.
- New `tools/check_compare_pi.py`, which checks the counts in `data/compare_endpoints.json` against `data/exact_counts.json`.
- Citation key changed from `hyman2026explicit` to `hyman2026closed`.
