# Use of AI tools

This file records how AI tools were used in this work and where the records are. It follows the Royal Society's policy on generative AI, which asks authors to keep and share code that an AI tool wrote and ran.

## Statement in the paper

The paper's statement on the use of AI technologies (manuscript v1_39_1) reads:

> The author used Claude (Anthropic; Opus 5.1–5.5 and Fable 5.2) to edit prose, search and check citations, write and test the Python code, and draft and check proofs. ChatGPT (OpenAI; GPT 6.2) and Kimi (Moonshot AI; K3.1) helped check proofs and code and reviewed drafts independently. These tools were used from November 2025 to December 2026. The author directed the work, decided what to state, prove and include, verified every proof and computation, and takes full responsibility for the article. The code, its outputs and the verification records are deposited (Data Accessibility).

## What this repository holds

**The code.** Every script in `scripts/`, `tools/` and `legacy/`, and the files `regen_all.sh` and `compare_outputs.py`, was written and run by Claude at the author's direction. Each script states its inputs, outputs and usage in its header. No figure was produced by an image-generating model: the figure PDFs are drawn by `matplotlib` scripts, and the remaining figures are drawn in the LaTeX source from tabulated values.

**The outputs.** `data/` holds the output of each script as it was run for the paper. `regen_all.sh` reruns every script into a separate folder, and `compare_outputs.py` compares the new outputs with the deposited ones. Anyone can repeat this check.

**The verification records.**

| Check | Where |
|---|---|
| A second program written separately, with a different prime-counting routine (`sympy` rather than `primecount`), repeats the exact counts to $10^{12}$, the constants of the Riemann hypothesis theorem and the coefficients through fourth order | `scripts/s13_crosschecks.py`, `data/s13_crosschecks.json` |
| Interval-arithmetic certificates for the effective bound | `data/cor32_certificate.json`, `data/cor32_dusart_certificate.json` |
| Further checkers of results stated in the ESM | `data/s14_checks.json`, `data/s17_checks.json` |
| Negative controls: each checker run with a deliberately planted error, to show it detects one | `records/negative_controls/` |
| Closed-form tables checked against the printed values | `scripts/esm_closed_form_tables.py`, `data/esm_closed_form_tables.json` |
| Each headline claim, where it is proved and in which category (proved, conditional, computed, numerical) | `records/hyman2026closed_v1_39_1_ClaimMap.md` |
| Separate proofs: for ESM Propositions A.23–A.27, a fresh conversation given only the statement proved it again and checked it numerically; for ESM Proposition A.30 and the transfer of main Theorem 2.5(v), a fresh sub-agent did the same (its scratch scripts were not kept; neither check is needed to reproduce a published result, since `borel_quotient.py` checks Proposition A.30 numerically and Theorem 2.5(v) rests on the written proof of ESM Proposition A.23, Step 5); for the partial endpoint converse (ESM Section A11, formerly main Proposition 3.3), a fresh conversation or sub-agent given only a packet proved it again (`records/verification/P33_*`); the packets and verbatim reports | `records/verification/` |
| Logs of earlier logged runs | `records/logs/` |

## What this repository does not hold

Conversation transcripts and the independent review reports are not deposited here; the packets and reports of the separate proofs are, in `records/verification/`. This file gives more detail than the paper's statement; ESM Propositions A.27–A.29 were also derived independently by ChatGPT, and ESM Proposition A.31 by both the ChatGPT and the Claude reviewer, in review rounds that are not deposited.
