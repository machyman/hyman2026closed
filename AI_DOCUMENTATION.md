# Use of AI tools

This file records how AI tools were used in this work and where the records are. It follows the Royal Society's policy on generative AI, which asks authors to keep and share code that an AI tool wrote and ran.

## Statement in the paper

The paper's statement on the use of AI technologies (manuscript v1_15_1) reads:

> During this work (November 2025 to November 2026), the author primarily used Claude (Anthropic; Opus models 5.1–5.5). Claude wrote and ran the Python code for the exact counts, interval certificates, tables and figures; all of this code is deposited, and no figure was made by an image-generating model. It searched the literature, checked citations against the sources, and drafted and substantively edited text, which the author checked and revised. Several results began as proposals and proof sketches in AI reviews. The author and Claude wrote the proofs given here for these and the other results. Claude checked them by computation and interval arithmetic where possible. ChatGPT (OpenAI; GPT 6.2), Gemini (Google; Neon), DeepSeek, Kimi (Moonshot AI; K3.1), GLM (Zhipu AI; GLM model) and Grok (xAI; 4.7) reviewed the manuscript independently in separate conversations and cross-checked literature claims. The author directed the work, made all decisions about what to state, prove and include, checked the mathematics and the computations, and takes full responsibility for the article. Records of the verification steps and outputs are deposited with the code.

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
| Each headline claim, where it is proved and in which category (proved, conditional, computed, numerical) | `records/hyman2026closed_v1_15_1_ClaimMap.md` |
| Logs of earlier logged runs | `records/logs/` |

## What this repository does not hold

Conversation transcripts and the independent review reports are not deposited here. The paper's statement above describes their role.
