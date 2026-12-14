# P33 separate proof: comparison with the manuscript (2026-12-09)

Return: `records/verification/P33_blind_report.md` (final review, 9 Dec 2026) and
`records/verification/P33_scripts_and_logs.zip`. Packet: `records/verification/P33_blind_packet.md`.
Checker: Claude Opus 5.5, fresh conversation, packet only.

## Verdicts

| Packet | Manuscript | Checker | Agreement |
|---|---|---|---|
| T1 (i), (ii), corollary | ESM Section A11, formerly main Proposition 3.3 (verbatim) | proved | yes |
| T2 | ESM Lemma "No alias class cancels to all orders" (verbatim, beta* in (1/2, 1)) | proved, for beta* in (0, 1) | yes; checker's range is wider |
| T3 | ESM Remark "The leading-order relation" (one and two points) | proved, digits 1 to 7 suffice | yes; checker uses fewer digits |

## Route

The checker's proof is independent in form and agrees in structure:

- explicit formula with an absolutely convergent zero sum (checker Proposition 1; ESM Lemma explicit). The checker
  uses S1 at height T = x only; the ESM uses Davenport's form with the T restriction removed (cited). Both valid.
- top line by Bohr means over angles (checker 5.2; ESM Lemma "Mean values" and Proposition top).
- part (ii) by the jump of a generating function across one ray, then an atoms argument (checker Lemma 6; ESM Lemma
  "Kinks"), then the no-cancel lemma.
- the logarithmic branch from a pole of A_d on Re s = 1 (checker F1 and (4.1); ESM proof of the no-cancel lemma).

## The checker's open question (A5 item 2)

It asks whether the source proof of (ii) assumes isolated real parts for zeros that share an angle. It does not.
The ESM kinks lemma takes countably many pairs (beta_j, h_j), groups them by equal beta_j, and needs no isolation:
the checker's Lemma 6 is the same statement, proved the same way (one derivative at a time, jumps of step functions).

## Open point named by both

Infinitely many off-line zeros whose angles accumulate at theta_0 while their real parts stay near beta_0
(checker 5.6 item 1 and Section 8; main text after Proposition 3.3 and Open Problem op:endpoint (as of v1_35_1; now ESM Section A11)). Same obstacle.

## Spot checks rerun here (claude-science run run_0rs5ktat6q8me5k37q1s071rbd)

- Remark 2 root of p_2(w) = 1/9: 0.414563668637 + 14.9576858495 i, residual 2.4e-32 (report: 0.41456 + 14.95769 i).
- min over the first 30 zeros of max_d |p_d(rho) - 1/9|: 1.04697 (report: "at least 1.047", rounded).
- Logs: all six final logs end in PASS with controls rejected (check1-5, check4 also at beta = 0.75).

## Independence

The checker disclosed that its environment listed, by title only, a manuscript of the author on this subject (an
account-level memory listing). It reports opening nothing and searching nothing. The proof's route differs in detail
from the ESM's (height of S1, Laplace-form contour, generating variable w = 1/xi), which is consistent with that report.

## Not adopted without Mac's ruling (R-46)

- Widen the no-cancel lemma to beta* in (0, 1); state that T3's relation needs only d = 1..7. Both strengthen stated
  claims; the manuscript does not need them.
- A second cold reader for the jump lemma: two independent proofs now agree; not needed for submission.
