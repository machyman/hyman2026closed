# Verification records: separate proofs

Each pair below is a self-contained packet and the verbatim report that came back. A fresh Claude conversation was given the packet and nothing else: no manuscript, no project files, no earlier reports. It was asked to prove or refute the stated claim, check it numerically with planted controls, and say whether it knew the result. The proposition numbers are those of the ESM of manuscript v1_41_2; the checks were run on v1_30_0, whose numbering they share. The last two pairs (S52) were run by a fresh Claude sub-agent that was told to read the packet and nothing else.

| Packet | Report | ESM result checked |
|---|---|---|
| `EX02_blind_packet.md` | `EX02_blind_report.md` | Proposition A.23 (divergence for general weights) |
| `N1_blind_packet.md` | `N1_blind_report.md` | Proposition A.24 (every cutoff phase) |
| `N2_blind_packet.md` | `N2_blind_report.md` | Proposition A.25 (truncation near the least term) |
| `D_blind_packet.md` | `D_blind_report.md` | Proposition A.26 (the constant of the truncation error) |
| `E_blind_packet.md` | `E_blind_report.md` | Proposition A.27 (the next two terms) |
| `A30_blind_packet.md` | `A30_blind_report.md` | Proposition A.30 (the Borel transform of the quotient) |
| `BV_blind_packet.md` | `BV_blind_report.md` | Theorem 2.5(v) and Proposition A.23, Step 5 (transfer to primes for weights of bounded variation) |
| `P33_blind_packet.md` | `P33_blind_report.md` | ESM Section A11 (the partial endpoint converse; main Proposition 3.3 until v1_35_1), ESM no-cancel lemma and leading-order remark; scripts and logs in `P33_scripts_and_logs.zip`, comparison with the ESM proof in `P33_comparison.md`. The checker saw the manuscript's title in a memory listing and opened nothing |

These checks ran on the same model family that helped write the proofs, so they are independent of the manuscript's text but not of its model. Propositions A.27 to A.29 were also derived independently by a different model family in the round-10 review, which is not deposited. `E_blind_report.md` also sketches a closed form for the $\lambda^{-3/2}$ coefficient; Proposition A.28 now proves it. The writer's intake notes are not part of these records.
