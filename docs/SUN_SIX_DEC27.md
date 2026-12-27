# Six Sun manuscripts — 27 December 2026

Santiago Pineda Montoya and Vedran Menđušić. All six submission receipts and successful compile previews were confirmed on 27 December 2026. No public publication date is asserted for these manuscripts. The code archive is already public. All eight full-scope arguments are proposals awaiting independent mathematical verification.

[Atlas](../README.md) · [Manuscript index](../papers/README.md) · [Statement crosswalk](../catalog/sun_six_conjecture_links.csv) · [Effective ledger](../catalog/effective_status_dec27.csv)

## Submitted manuscripts

| Paper | Assigned HexagonMath ID | Deposit state | Pages | Scope |
| --- | --- | --- | --- | --- |
| I · Two interpolation formulas for central binomial sums modulo a prime cube | `2612.09697` | Submitted; receipt confirmed | 7 | Sun 6 |
| II · A terminating deformation and the normalized dilation law at base forty-eight | `2612.09698` | Submitted; receipt confirmed | 10 | Sun 17 |
| III · A fourth-order dilation congruence for a factorial sum at base eight | `2612.09699` | Submitted; receipt confirmed | 12 | Sun 26 |
| IV · Normalized dilations and Bernoulli corrections for two binomial sums of Sun | `2612.09700` | Submitted; receipt confirmed | 17 | Sun 31 |
| V · Delannoy transforms and weighted binomial convolutions modulo prime powers | `2612.09701` | Submitted; receipt confirmed | 23 | Sun 48; Dual 6.4 and 6.6 |
| VI · Franel and Catalan supercongruences at arbitrary prime-power heights | `2612.09702` | Submitted; receipt confirmed | 46 | Sun 61 |

The assigned HexagonMath identifiers are not public version links. All six manuscripts cite [Zenodo 10.5281/zenodo.25699830](https://doi.org/10.5281/zenodo.25699830), CC BY 4.0, version 1.0.0, published 27 December 2026.

## Exact source-entry concordance

| Catalogue ID | Paper and locator | Scope of submitted proof candidate | Earlier credit and inputs |
| --- | --- | --- | --- |
| SUN19-006 | I · Theorem A, Corollary B, Theorem C | Three reciprocal central-binomial congruences modulo a prime cube, including both first moments and the half-cutoff second moment; prime domains as stated. | G.-S. Mao already proved the base-two case; Sun 2011 and 2015 posed the earlier formulations; Mattarei–Tauraso provide related finite-polylogarithm methods. |
| SUN19-017 | II · Theorems A and C, Corollary B; Lemma 7.3 | All three assertions: normalized affine dilation for all positive multipliers, reciprocal correction and prime-cube Bernoulli term. The exceptional prime 205129 has a separate lifting calculation. The infinite series in Remark 17 is excluded. | Wang and Z.-W. Sun proved the earlier prime-length divisibility; their terminating identity is a proof input. |
| SUN19-026 | III · Theorem A; Propositions 6.1 and 7.1 | Unweighted part (i) and the normalized fourth-order weighted part (ii) with arbitrary positive multipliers, including multiples of p and small primes 3 and 5. | Retains the prior Z.-H. Sun partial result and the earlier joint Theorem 14.3 (2612.08173v1) for (i); Beukers for split primes, Feng–Hou for the terminating pair and prime-length evaluation. |
| SUN19-031 | IV · Theorems A and B; Corollary C | Both normalized dilation laws at bases −256 and 4096, the full-length and both half-length congruences, including the last digit at the positive base in its stated prime domain. | Guillera–Zudilin already give the earlier half-truncation at precision p^5; G.-S. Mao, Tauraso and Guillera provide cited inputs. |
| SUN19-048 | V · Theorem B; Section 5; Proposition 5.4 | First binomial-convolution evaluation at base 16 modulo p² and the two weighted evaluations at base 96 at their stated prime classes and precisions. | The proof uses cited evaluations and identities of Long, Sun and Bailey; claims concern the stated weighted refinements. |
| DUAL-04 | V · Theorem A; Section 3; Proposition 3.12 | Integral weighted Delannoy quotient, weighted prime-length congruence, split unweighted formula and the inert third digit. | Retains earlier partial evidence and the companion finite reversal in the manuscript; no new priority claim. |
| DUAL-06 | V · Theorem C; Section 4 | Linear and square Delannoy transforms, including the remaining −8 and 32 specializations. | The manuscript credits S. Guo and V. J. W. Guo for the earlier base-four evaluation; previous Vandermonde and finite-difference cases remain credited. |
| SUN19-061 | VI · Theorems A and B; Sections 3–5, Propositions 3.5, 3.8–3.11, 4.2, 4.4–4.6, 5.1–5.2 | All seven Franel/Catalan assertions: full multiplier normalizations, reciprocal and harmonic prime sums, prime-cube corrections, and Bernoulli correction at arbitrary prime-power height. Two rational certificates for the Catalan correction are alternative derivations, not extra conjectures. | Credits the cited Z.-W. Sun and C. Wang Apéry/Franel congruence literature. The earlier first-digit and endpoint reduction remain part of the record. |

All eight IDs were partial at R5. The two dual-sequence IDs refer to Z.-W. Sun, [arXiv:1512.00712v5](https://arxiv.org/abs/1512.00712v5), not similarly numbered conjectures of Z.-H. Sun. The six 2019 entries belong to [Open conjectures on congruences](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01). Earlier results remain credited; no date of submission establishes public priority.

## Current balance

| Current evidence status | Main (411) | Supplement (42) | All (453) | Sun 2019 (100) |
| --- | --- | --- | --- | --- |
| Earlier complete claim or combined coverage | 128 | 20 | 148 | 4 |
| Complete proof candidate | 72 | 12 | 84 | 28 |
| Partial result | 97 | 5 | 102 | 38 |
| Unresolved; no matching proof or partial result located | 9 | 5 | 14 | 9 |
| Related work / scope only; no established coverage | 57 | 0 | 57 | 7 |
| Refuted clause or printed discrepancy | 44 | 0 | 44 | 13 |
| Domain or version issue | 4 | 0 | 4 | 1 |
| **Total** | 411 | 42 | 453 | 100 |

In the separate 81-entry register: 45 complete candidates, 10 partial results, 13 unresolved, 11 entries with refuted clauses, one earlier solution and one domain issue. The 30-entry follow-up includes 20 complete candidates (19 within the 81 and AIMS 5.34 outside it) and 10 partial results. The original 411 + 42 source records do not change. Counts concern source entries rather than unique formulas or new theorems.

## Reproducibility

The [published archive](https://doi.org/10.5281/zenodo.25699830) is mirrored exactly under [tools/sun_six_dec27/release](../tools/sun_six_dec27/release/). It contains 31 programs, saved records, checksums and a runner. The reference CPU run reproduced 31/31 records. The separate certificates for the Catalan correction in Paper VI have 990/988 relations, 233/237 nonzero multipliers, and 253 coordinates each; this does not double the conjecture count. Finite certificates and test runs cannot establish validity of the symbolic reductions and all-prime/all-height proof arguments.

```sh
cd tools/sun_six_dec27/release
python3 -m pip install -r requirements.txt
python3 run_all.py --integrity-only
python3 run_all.py --jobs 3
```

The manuscript text is a mix of human-written and AI-generated material; some parts, but not all, have been checked and understood by a human. ChatGPT and OpenAI Codex assisted with mathematical exploration, drafting and computation. The deposit receipts are not peer review or formal proof verification.
