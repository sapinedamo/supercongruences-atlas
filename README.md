# Supercongruences Atlas

A public, source-numbered index of conjectures, proofs, counterexamples and refinements concerning Apéry-like sequences, binomial and hypergeometric sums, p-adic congruences and related arithmetic identities.

**Literature audit — 26 December 2026**

[All 311 entries and priority](catalog/public_progress.csv) · [Readable chronological proof history](docs/PRIORITY.md) · [All dated contributions (CSV)](catalog/public_proof_history.csv) · [Original sources](catalog/public_sources.csv) · [Public preprints](papers/README.md) · [Extended Sun catalogue](docs/EXTENDED_CATALOG.md) · [Submitted truncated-periods manuscript](docs/TRUNCATED_PERIODS.md)

## Research progress at a glance

**411 source-numbered entries** in the two primary registers: the previous 311 entries plus the complete [Sun 2019 collection (100 entries)](docs/SUN2019.md). The two registers are counted separately below to preserve original edition numbering.

| Public evidence status | Source entries |
|---|---:|
| Public full-proof claim located | **32** |
| Public refutation claim located | **1** |
| Public refutation/correction of a clause | **1** |
| Public partial proof located | **16** |
| Related result or scope match requiring closer comparison | **19** |
| No statement-level match confirmed during this search pass | **242** |
| **Total source-numbered entries** | **311** |

A targeted literature search was performed for every source-numbered entry. **69 entries now have linked public literature**, with **97 contribution records** in the chronological register. A full-proof claim identifies the scope asserted by the cited work, not independent certification. The remaining entries are not automatically open. Some entries are the same mathematical conjecture in different editions, and one is a remark; the figures are catalogue coverage, not counts of distinct mathematical problems solved.

| Original source family | Entries | Linked literature |
|---|---:|---:|
| Sun 2026 | 6 | 5 |
| Liu 2024 | 4 | 2 |
| Cui–Sun 2026 | 1 | 1 |
| Sun 2018 / PMD 2020 | 29 | 1 |
| Sun 2020-A | 12 | 8 |
| Sun 2020-B | 37 | 9 |
| Sun 2020-C | 67 | 10 |
| Sun 2021 | 72 | 17 |
| Sun 2022 / AIMS | 83 | 16 |

## Submitted manuscript: truncated periods (302 pages)

[**Supercongruences for Apéry-like sequences and truncated periods**](docs/TRUNCATED_PERIODS.md), S. Pineda Montoya and V. Menđušić, manuscript dated 25 December 2026, reported submitted to HexagonMath on 26 December. The public article URL has not yet been verified. Related code and data DOI: [10.5281/zenodo.25647404](https://doi.org/10.5281/zenodo.25647404) (as cited in the submission; not the paper DOI).

| Original source family | Catalogue entries addressed by submission |
|---|---:|
| Sun 2018 / PMD 2020 | 10 |
| Sun 2020-A | 3 |
| Sun 2020-B | 20 |
| Sun 2020-C | 24 |
| Sun 2021 | 32 |
| Sun 2022 / AIMS | 24 |
| **Total already in the 311-entry catalogue** | **113** |

The [complete concordance](catalog/submitted_truncated_periods.csv) also contains **24 supplementary scope records** from the 2015 Domb/Almkvist–Zudilin paper (distinct from the dual-sequence paper), A9–A12, A26, Swisher, Cui–Gu–Tang, Beckwith et al. and the ternary equality. It distinguishes proof claims (63 existing catalogue entries), partial results (4), dependent claims (6), scope matches (36), corrections/refutations (2) and differences between original and published formulas (2). These are not counts of distinct new proofs.

| Problem | Submission's stated progress |
|---|---|
| A26 | Weighted congruence at all odd prime-power heights and exact denominator; earlier unweighted results credited |
| Swisher E.3 / F.3 | All stated classes claimed, with earlier ordinary cases credited |
| SW-shifts | Bounded-degree valuation law for nonnegative shifts; cubic special form under the unit condition |
| Cui–Gu–Tang 1.4 | Three sharp congruences at every height claimed |
| SW-unit | Equivalent class-group and local-power criteria; universal nonvanishing remains open |
| IV-C | Stronger digit restrictions and finiteness criteria; unrestricted uniqueness remains open |
| Beckwith 1.6 | Partial ranges and exceptional-prime bound; universal exclusion remains open |

The 113 mapped entries include one with earlier linked public literature. **181 of the 311 entries now have either a linked public contribution or a submission-level mapping.** The submission is excluded from public-proof counts pending public release. Prior dated public work takes precedence; no claim of new priority is made by the submission mapping.

## Priority and later contributions

The table below illustrates the new chronology; **the complete 311-row table is [here](catalog/public_progress.csv)**, with individual detailed references and dates in the [statement-by-statement history](docs/PRIORITY.md). Earlier announcements without a publicly verified proof, weaker results and later stronger results are distinguished. Dates refer to the located public record, not receipt dates. First located does not mean absolute priority.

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

## Additional original collections

The [extended public-source register](docs/EXTENDED_CATALOG.md) adds the fourteen conjectures from Z.-W. Sun's *Supercongruences involving dual sequences*, selected A-numbered statements (including A26), and independently matched earlier/later proofs from other editions. These are not included in the 311-entry counts. The complete 2019 numbered collection now has its own register below; a formula-equivalence crosswalk between editions remains to be completed.

## Sun 2019: all 100 original numbered conjectures

[Readable catalogue and chronology](docs/SUN2019.md) · [100-row CSV](catalog/sun2019_progress.csv) · [Dated contributions CSV](catalog/sun2019_proof_history.csv) · [Search audit log](catalog/priority_search_2026-12-26.csv)

| Public evidence status (2019 collection) | Entries |
|---|---:|
| related-only | 1 |
| no-confirmed-match | 79 |
| public-partial-proof | 16 |
| public-full-proof-claim | 1 |
| scope-candidate | 3 |
| **Total** | **100** |

**21 linked entries** and **33 contribution records**. Across the two primary registers, **90 of 411** have linked public literature; the sum is source-entry coverage, not a count of unique problems solved. Separate arXiv and HexagonMath searches were run for every 2019 number and the previous 243 unmatched entries were re-queried. [Sun 2019 original](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01). No-match rows are not certified open. The 2019 register includes preliminary scope candidates and is not exhaustive.

## Public research papers and reproducibility

- [Public preprint index](papers/README.md): 10 core preprints and 10 companion papers, attributed individually with links, authorship, page counts and reproducibility archives.
- [Selected public proof literature](docs/PUBLIC_PROOFS.md): methods and references, including results not yet matched to a specific original clause.
- [Code and reproducibility archive cited by December 2026 papers](https://doi.org/10.5281/zenodo.25642275).
- [Stationary digit transfer and factorial-block code archive](https://doi.org/10.5281/zenodo.24996866).
- [Companion period and reciprocal-π code archive](https://doi.org/10.5281/zenodo.25640132).

## Open scope and next steps

- The unrestricted Almkvist–Zudilin equality a(3n)=a(n) remains explicitly open in [HexagonMath 2612.08046v1](https://hexagonmath.org/2612.08046v1); a large finite exclusion does not settle the unbounded statement.
- Separate higher-height Liu-type comparisons from the stated mod p⁴ result in [2612.08028v1](https://hexagonmath.org/2612.08028v1).
- Check the 242 entries without a confirmed public statement-level match (112 have a submission-level mapping) for exact-equivalent formulas, older preprints, journal versions, formal proofs and different conjecture numbering. Also verify the 19 scope candidates before treating them as proof matches.
- Record subsequent proof versions and genuinely different proofs even when an earlier proof already exists. Preserve exact statement, prime range, truncation, modulus and all hypotheses.

**How to contribute:** Link the original conjecture version and exact theorem or counterexample; provide the first publicly available date and subsequent versions; identify partial results and alternate proofs. A computation or a weaker congruence is not a proof of a universally quantified statement. No internal notes are used as public proof evidence.
