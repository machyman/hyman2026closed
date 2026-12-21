# Use of AI tools

This file records how AI tools were used in this work and where the records are. It follows the Royal Society's policy on generative AI, which asks authors to keep and share code that an AI tool wrote and ran.

## Statement in the paper

The paper's statement on the use of AI technologies (manuscript v1_44_2) reads:

> The author used Claude (Anthropic; Claude Opus 5.1–5.5 and Fable 5.2) for prose editing, citation checking, the Python scripts, and writing and checking proofs. ChatGPT (OpenAI, GPT-6.2) checked proofs, proposed some of the results and proof routes, and wrote some of the interval-certificate code; with Kimi (Moonshot AI, K3.1) it also served as an independent reviewer. These tools were used between November 2025 and December 2026. The records of AI use, including the checks of each proof, are in the repository (`AI_DOCUMENTATION.md`, `records/verification`). The author directed the work, decided what to state, prove and include, checked the mathematics, the computations and every reference, and takes full responsibility for the article.

## What this repository holds

**The code.** Every script in `scripts/`, `tools/` and `legacy/`, and the files `regen_all.sh` and `compare_outputs.py`, was written and run by Claude at the author's direction. `scripts/n3_buthe_certificate.py` and the programs in `records/n3_arith_bound/` were written by Claude in a fresh conversation given only a packet. The two interval-arithmetic programs and the recount in `records/n1_band_onset/` were written and run by ChatGPT (OpenAI); Claude reran them and reproduced their numbers. Each script states its inputs, outputs and usage in its header. No figure was produced by an image-generating model: the figure PDFs are drawn by `matplotlib` scripts, and the remaining figures are drawn in the LaTeX source from tabulated values.

**The outputs.** `data/` holds the output of each script as it was run for the paper. `regen_all.sh` reruns every script into a separate folder, and `compare_outputs.py` compares the new outputs with the deposited ones. Anyone can repeat this check.

**The verification records.**

| Check | Where |
|---|---|
| A second program written separately, with a different prime-counting routine (`sympy` rather than `primecount`), repeats the exact counts to $10^{12}$, the constants of the Riemann hypothesis theorem and the coefficients through fourth order | `scripts/s13_crosschecks.py`, `data/s13_crosschecks.json` |
| Interval-arithmetic certificates for the effective bound | `data/cor32_certificate.json`, `data/cor32_dusart_certificate.json`; the certified band: `data/band_model_cert.json`, `data/band_arith_cert.json`, `data/band_check.json`, `data/sharp_c2_cert.json` |
| Where the band begins (Remark 3.5 [rem:band_onset]): two interval-arithmetic programs and the recount to $10^{14}$ | `records/n1_band_onset/`, `data/n1_band_onset.json`, `data/recount_1e14.json` |
| The unconditional bound on the arithmetic part below $10^{19}$ (SI Step 4): certificate, attack, sieve and a separate scan to $10^{10}$ | `scripts/n3_buthe_certificate.py`, `data/n3_buthe_cert.json`, `records/n3_arith_bound/`, `data/n3_checks.json`, `scripts/scan_G.c`, `data/scanG_1e10.json` |
| Further checkers of results stated in the ESM | `data/s14_checks.json`, `data/s17_checks.json` |
| Negative controls: each checker run with a deliberately planted error, to show it detects one | `records/negative_controls/` |
| Closed-form tables checked against the printed values | `scripts/esm_closed_form_tables.py`, `data/esm_closed_form_tables.json` |
| Each headline claim, where it is proved and in which category (proved, conditional, computed, numerical) | `records/hyman2026closed_v1_44_2_ClaimMap.md` |
| Separate proofs: for ESM Propositions A.23–A.27, a fresh conversation given only the statement proved it again and checked it numerically; for ESM Proposition A.30 and the transfer of main Theorem 2.5(v), a fresh sub-agent did the same (its scratch scripts were not kept; neither check is needed to reproduce a published result, since `borel_quotient.py` checks Proposition A.30 numerically and Theorem 2.5(v) rests on the written proof of ESM Proposition A.23, Step 5); for the partial endpoint converse (ESM Section A11, formerly main Proposition 3.3), a fresh conversation or sub-agent given only a packet proved it again (`records/verification/P33_*`); the packets and verbatim reports | `records/verification/` |
| Logs of earlier logged runs | `records/logs/` |

## What this repository does not hold

Conversation transcripts and the independent review reports are not deposited here; the packets and reports of the separate proofs are, in `records/verification/`. This file gives more detail than the paper's statement; ESM Propositions A.27–A.29 were also derived independently by ChatGPT, and ESM Proposition A.31 by both the ChatGPT and the Claude reviewer, in review rounds that are not deposited.
