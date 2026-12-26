# Supercongruences Atlas

A public, source-numbered index of conjectures, proofs, counterexamples and refinements concerning Apéry-like sequences, binomial and hypergeometric sums, p-adic congruences and related arithmetic identities.

**Literature audit — 26 December 2026**

[**Main table · 411 entries**](catalog/combined_progress.csv) · [Sun 2019 · 100 entries](docs/SUN2019.md) · [209 previously unmatched](catalog/pending_209.csv) · [100 × 24 paper matrix](catalog/sun2019_papers.csv) · [58 without linked evidence](catalog/unlinked.csv)

## Progress by source entry

**151 of the 209 previously unmatched entries now have evidence.** The remaining 58 include 48 in the 2019 collection and ten elsewhere. Partial results, related papers and discrepancies all count as evidence. The number of open mathematical problems cannot be inferred from this tally.

The [302-page submission](docs/TRUNCATED_PERIODS.md) is included in the main table alongside public contributions, with a separate public status and the manuscript locator. The [230-entry audit](catalog/review_230.csv) covers all 100 numbers in the 2019 journal article and the 209 previously unmatched rows. These sets overlap in 79 identifiers. **Read each column separately.** Each row of a source edition receives one dashboard status. A conjecture can have many parts or reappear under a different number.

| Best documented evidence | All sources | Sun 2019 | Previously unmatched |
| --- | --- | --- | --- |
| Public full-proof claim | 40 | 1 | 4 |
| Covered by combining public results | 3 | 2 | 1 |
| Public refutation claim | 5 | 0 | 4 |
| Public clause correction or refutation | 1 | 0 | 0 |
| Exact discrepancy in a printed clause | 27 | 4 | 27 |
| Submitted proof claim | 75 | 0 | 13 |
| Submission plus finite checks | 1 | 1 | 0 |
| Submitted correction or refutation | 2 | 0 | 0 |
| Conditional deduction in this audit | 6 | 0 | 6 |
| Public partial proof | 110 | 36 | 77 |
| Related work, report or candidate | 33 | 7 | 16 |
| Submitted partial proof | 4 | 1 | 1 |
| Submitted dependent claim | 6 | 0 | 0 |
| Versions differ | 2 | 0 | 0 |
| Submitted scope comparison | 38 | 0 | 2 |
| No result linked | 58 | 48 | 58 |
| **Total** | 411 | 100 | 209 |

There are **222** entries with at least one public record and **144** with a submission comparison. They overlap in **21** entries. Of the 66 without either, eight have a reproducible arithmetic discrepancy as their sole evidence. All 27 discrepancies are flagged separately in the combined table. See [counting rules and mathematical deductions](docs/AUDIT.md).

## Which results changed the picture?

| Source | Earlier contributions and coverage | What is still separate |
|---|---|---|
| [Sun 2019, 29](docs/SUN2019.md#sun19-029) | [Z.-H. Sun](https://arxiv.org/abs/1012.3898v2) and [Sun–Ye](https://arxiv.org/abs/2408.09776v4) cover (i). [Theorem E](https://hexagonmath.org/2612.00907v1) covers (ii). | Combined implication, with credit by part. |
| [Sun 2019, 55](docs/SUN2019.md#sun19-055) | [Wang–Sun](https://arxiv.org/abs/1910.06856) prove (i). [Beukers](https://arxiv.org/abs/2403.03301v3) and [Sun–Ye](https://arxiv.org/abs/2408.09776v4) give (ii). | The later submission also treats these values. |
| [Sun 2019, 66](docs/SUN2019.md#sun19-066) | Earlier [Wang–Sun](https://arxiv.org/abs/1910.06850) and [Y. Zhang](https://doi.org/10.11845/sxjz.2020131b) results precede the general formula in [W. Zhang, Y. Zhang and J. Wu, 2025](https://doi.org/10.13471/j.cnki.acta.snus.ZR20240034). | Full claim follows by the multiplier substitution. |
| [Sun 2019, 76](docs/SUN2019.md#sun19-076) | [K. Calderon](https://arxiv.org/abs/2610.04772) explicitly cites 76. [The submitted Theorem 14.4](docs/TRUNCATED_PERIODS.md#sun19-076) and [checks at 5 and 13](tools/verify_sun2019.py) give both sums. | The second base in Calderon's corollary could not be checked. Public priority for the complete pair remains unassigned. |
| [Sun 2019, 20(ii)](docs/CHECKS.md#sun19-020), [45(ii)](docs/CHECKS.md#sun19-045), [68(ii)](docs/CHECKS.md#sun19-068), [99(i)](docs/CHECKS.md#sun19-099) | Exact discrepancies at 11, 7, 3 and 19, respectively. | Other parts and possible corrections require separate proofs. |
| [AT-008](docs/PRIORITY.md#at-008), [AT-038](docs/PRIORITY.md#at-038), [AT-045](docs/PRIORITY.md#at-045), [AT-148](docs/PRIORITY.md#at-148) | Four full public matches in the baseline, respectively [Mao](https://doi.org/10.13140/RG.2.2.23378.73922), [Mao](https://doi.org/10.1007/s11464-024-0146-x), [Zheng](https://hexagonmath.org/2612.01552v1) and [Theorem 9.7 with Corollary 9.8](https://hexagonmath.org/2612.00906v1). | The fourth has preceding partial results. |
| [AIMS 5.37](docs/PRIORITY.md#at-258) | [Sun–Ye, 1.22](https://arxiv.org/abs/2408.09776v4) and [Z.-H. Sun, 4.5](https://arxiv.org/abs/2611.16834) together cover the stated split classes. | The [endpoint correction](docs/AUDIT.md#other-source-editions) is needed. |
| AIMS [5.50](docs/PRIORITY.md#at-271) and [5.51](docs/PRIORITY.md#at-272) · 2020-C [2.40](docs/PRIORITY.md#at-307) and [2.41](docs/PRIORITY.md#at-308) | [Corollary 5.4](https://hexagonmath.org/2612.08051v1) gives refutations in both editions. | Four source rows represent two predictions. |

### The submitted paper in the main table

[*Supercongruences for Apéry-like sequences and truncated periods*](docs/TRUNCATED_PERIODS.md) was reported submitted to HexagonMath on 26 December 2026. A public article URL has yet to be verified. The [code DOI](https://doi.org/10.5281/zenodo.25647404) identifies the related reproducibility deposit. The [168 comparison records](catalog/submitted_truncated_periods.csv) include 144 primary and 24 supplementary items. The 144 include 76 proof claims before status precedence, six conditional deductions made in this audit, and comparisons at other levels of precision. They do not establish 144 new solutions.

Of the six 2019 comparisons, [24](docs/SUN2019.md#sun19-024), [25](docs/SUN2019.md#sun19-025), [26](docs/SUN2019.md#sun19-026) and [27](docs/SUN2019.md#sun19-027) concern individual parts. The [A26 denominator](docs/TRUNCATED_PERIODS.md#ext-r26-17) matches **25(iv)** alone. Numbers 55 and 76 are detailed above. The register also records the general questions about the Swisher unit, Beckwith et al. 1.6 and unrestricted Almkvist–Zudilin uniqueness.

## Breakdown by edition

| Source | Entries | Previously unmatched | Now without evidence | With manuscript comparison |
| --- | --- | --- | --- | --- |
| Sun 2026 | 6 | 1 | 1 | 0 |
| Liu 2024 | 4 | 2 | 0 | 0 |
| Cui–Sun 2026 | 1 | 0 | 0 | 0 |
| Sun 2018 / PMD 2020 | 29 | 19 | 0 | 17 |
| Sun 2020-A | 12 | 1 | 0 | 3 |
| Sun 2020-B | 37 | 8 | 3 | 21 |
| Sun 2020-C | 67 | 33 | 3 | 30 |
| Sun 2021 | 72 | 23 | 1 | 35 |
| Sun 2022 / AIMS | 83 | 43 | 2 | 32 |
| Z.-W. Sun 2019 | 100 | 79 | 48 | 6 |

## How to use the register

- [2019 article](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · [100 comparisons](catalog/sun2019_progress.csv) · [dated contributions](catalog/sun2019_proof_history.csv)
- [Other original editions](catalog/public_sources.csv) · [311 public status records](catalog/public_progress.csv) · [dated contributions](catalog/public_proof_history.csv) · [extended sources](docs/EXTENDED_CATALOG.md)
- [Exact calculations](docs/CHECKS.md) · [27 witnesses](catalog/clause_checks.csv) · [conditional deductions for six source entries](docs/CONDITIONAL.md) · [consistency checks](tools/audit_catalog.py)
- [Publication and code index](papers/README.md) · [selected proof literature](docs/PUBLIC_PROOFS.md)

## Priority and later contributions

The table below illustrates the chronology; **the complete 311-row table is [here](catalog/public_progress.csv)**, with individual detailed references and dates in the [statement-by-statement history](docs/PRIORITY.md). Earlier announcements without a publicly verified proof, weaker results and later stronger results are distinguished. Dates refer to the located public record, not receipt dates. First located does not mean absolute priority.

| Original conjecture | Earliest located public contribution | Later proof / extension | Scope |
|---|---|---|---|
| Sun 2018 / PMD 2020, 4.29 | [V. J. W. Guo, 2014](https://arxiv.org/abs/1404.6978) | [G.-S. Mao, 2021](https://arxiv.org/abs/2111.08778) | Earlier mod p³; later mod p⁴ |
| Sun 2020-A, 2.1–2.2 | [J.-C. Liu and H.-X. Ni, 2021](https://doi.org/10.21136/CMJ.2021.0384-20) | — | Two G-number congruences |
| Sun 2020-A, 2.3 | [Huimin Zheng, 18 December 2026](https://hexagonmath.org/2612.03955v1) | — | All six branches modulo p² claimed; Lean check reported, source not included |
| Sun 2020-A, 3.2 | [G.-S. Mao, 2021](https://www.researchgate.net/publication/356474580_ON_SOME_CONJECTURAL_CONGRUENCES_INVOLVING_APERY-LIKE_NUMBERS_V_n) | [Z.-H. Sun and D. Ye, 2024](https://arxiv.org/abs/2408.09776v4) | Base 32 and other ordinary branches; total scope not verified |
| Sun 2020-B, 5.1 | [G.-S. Mao and L. Wang, 2024](https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/abs/proof-of-some-conjectural-congruences-involving-apery-and-aperylike-numbers/379AFC672231F9B2710592698C35F222), candidate scope | [J.-C. Liu, March 2024](https://arxiv.org/abs/2403.19503); [April 2024](https://arxiv.org/abs/2404.16636) | Index congruences by sequence; partial coverage |
| Sun 2021, 3.5–3.6 | [G.-S. Mao and Y. Liu, 2021](https://arxiv.org/abs/2112.00511v3), related | [G.-S. Mao and M. J. Schlosser, 23 December 2021](https://arxiv.org/abs/2112.12732v1) | Full proof claimed in the latter paper; check small-prime hypotheses |
| Sun 2022 / AIMS, 3.5–3.7 | [O. Babanskyy, October 2026](https://hexagonmath.org/2610.00578v1) (earlier aiXiv deposit reported) | [3.6](https://hexagonmath.org/2611.00550v1), [3.7](https://hexagonmath.org/2611.00551v1) | Three separate proof claims; prior coefficient antecedents in history |
| Sun 2022 / AIMS, 5.47–5.49 | [Z.-H. Sun, 2022](https://arxiv.org/abs/2204.10132), partial for 5.48 | [G.-S. Mao, 2025](https://www.researchgate.net/publication/397251915_Conjectural_congruences_involving_product_of_two_binomial_coefficients) | Three proof claims, with earlier partial results |
| Sun 2026, 4.1 | [ElonSG / Omega, 6 November 2026](https://github.com/the-omega-institute/trureturing/issues/27219), reported announcement | [S. Pineda Montoya and V. Menđušić, 26 December 2026](https://hexagonmath.org/2612.08013v1) | Reported earlier announcement; later general refutation claim |
| Sun 2026, 4.2–4.3 | [Y.-T. Li and Z.-H. Sun, 23 September 2026](https://arxiv.org/abs/2609.28098v1) | [S. Pineda Montoya and V. Menđušić, 26 December 2026](https://hexagonmath.org/2612.08013v1) | Seven earlier clauses; claims remaining three and stronger precision |
| Sun 2026, 5.2 | [Omega Institute, 2026](https://www.trureturing.org/research/sun-lowercase-turan-conjecture-52/) | [26 December 2026 preprint](https://hexagonmath.org/2612.08016v1) | Formal proof record (exact public date unresolved) and proof/extension claims; sequence not asserted |
| Cui–Sun 2026, 2.1 | [Omega Institute, October 2026](https://the-omega-institute.github.io/trureturing-mdbook/Library/Analytic/cuisun2026legendre.html) | [26 December 2026 preprint](https://hexagonmath.org/2612.08025v1) | Formal telescoper proof record; later classification and uniqueness |
| Liu 2024, 6.2 | [26 December 2026 preprint](https://hexagonmath.org/2612.08028v1) | — | All-n branches mod p⁴; higher-height input identified separately |
| Sun 2021, 2.20–2.21 | [Z.-H. Sun, November 2026](https://arxiv.org/abs/2611.16834v1) | [S. Pineda Montoya, 9 December 2026](https://hexagonmath.org/2612.00907v1) | Earlier split evaluations; later claims of inert and full scope |
| Sun 2021, 2.23–2.24 | [B. Chisholm et al., 2013](https://doi.org/10.3390/math1010009) | [S. Pineda Montoya, 9 December 2026](https://hexagonmath.org/2612.00906v1) | Earlier inert mod p² antecedent; later height-one and stronger affine claims |
