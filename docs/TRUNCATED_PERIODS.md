# Supercongruences for Apéry-like sequences and truncated periods

> This register preserves the earlier source comparison. The [81-entry review](REVIEW_81.md) gives the latest decisions for the revisited entries.

[Priority review of 90 proposed proofs](PRIORITY_90.md) · [Evidence by group](../catalog/priority_90_evidence.csv)

[Santiago Pineda Montoya and Vedran Menđušić, *Supercongruences for Apéry-like sequences and truncated periods*](https://hexagonmath.org/2612.08173v1) · HexagonMath 2612.08173v1 · 26 December 2026 · 302 pages · [PDF](https://hexagonmath.org/pdf/2612.08173v1) · [Source](https://hexagonmath.org/src/2612.08173v1) · [Code and reproducibility](https://doi.org/10.5281/zenodo.25647404)

The public record identifies the preprint and its date. The theorem comparisons use the 302-page manuscript and its scope section. The version date is distinct from the manuscript date of 25 December. Neither publication nor a catalogue match certifies mathematical correctness. The Zenodo identifier is for the accompanying code.

## Coverage

[Main table](../catalog/combined_progress.csv) · [All 168 preprint comparisons](../catalog/submitted_truncated_periods.csv) · [Methods](AUDIT.md)

Of 411 source entries, 144 have a comparison here. These include 138 in the AT register and six in Sun 2019. A further 24 records cover other sources or additional problems. The table below counts the preprint column independently, even where a public proof or a discrepancy takes precedence in the dashboard. Some rows correspond to the same mathematics in different editions.

| Preprint evidence | AT | 2019 | Other |
| --- | --- | --- | --- |
| Combined coverage | 0 | 1 | 0 |
| Moment inputs for Atlas proposals | 6 | 0 | 0 |
| Correction refutation claim | 3 | 0 | 0 |
| Partial open | 0 | 0 | 3 |
| Partial proof | 4 | 4 | 0 |
| Proposed proof | 92 | 0 | 21 |
| Scope match | 31 | 1 | 0 |
| Version difference | 2 | 0 | 0 |

The six entries using moment inputs represent [four proposed proofs in the Atlas](RECIPROCAL_SUMS.md). The 113 direct preprint entries include the 13 groups in the [scope review](PROPOSED_PROOFS.md). The table counts source entries before pairing editions. The sole combined entry uses the manuscript and two [finite checks](../tools/verify_sun2019.py). Scope comparisons can cover less than the target. The cited code deposit confers no priority for an article.

## Main results and priority notes

| Source / problem | Earlier public contribution(s) | Preprint scope |
|---|---|---|
| Z.-W. Sun, A26 (2011 v59) | [Zhi-Hong Sun, Theorem 4.3 in v4](https://arxiv.org/abs/1012.4234v4) and [Sun and Ye, Theorem 1.18](https://arxiv.org/abs/2408.09776v4) | [Weighted odd prime powers and exact denominator](PRIORITY_90.md#ext-r26-17) |
| Swisher E.3 and F.3 | [Ordinary and even-height results](PRIORITY_90.md#ext-r26-18) and [F.3 withdrawal history](PRIORITY_90.md#ext-r26-19) | Corollary 29.4 covers both. The authors disclaim priority for the unshifted congruences. |
| SW-shifts | The preceding Swisher literature concerns unshifted or more restricted cutoffs | Bounded-degree valuation law for every nonnegative shift at the stated primes; special cubic version assumes a unit |
| SW-unit | Original Swisher context; [Mazur–Wiles, 1984](https://doi.org/10.1007/BF01388599), class group theorem used | Equivalence with a class-group component and local power test; universal unit assertion **open** |
| Cui–Gu–Tang 1.4 | [Theorem 1.2 of the original paper](https://doi.org/10.1017/S0013091524000294) gives all three initial cases | [All heights with sharpness at n = 0](PRIORITY_90.md#ext-r26-22) |
| Beckwith et al. 1.6 | [Original 2022 preprint](https://arxiv.org/abs/2206.11779v1) and [2023 article](https://doi.org/10.1016/j.jnt.2023.06.007) | Partial ranges and exceptional-prime bound; universal exclusion **open** |
| Almkvist–Zudilin IV-C | [Earlier December 2026 preprint](https://hexagonmath.org/2612.08046v1) | Strengthened digit restrictions and finiteness criteria; unrestricted uniqueness **open** |

## Source entries

### AT-014

[Sun 2018 / PMD 2020 · 4.3](https://arxiv.org/abs/1803.10051) · **Correction or refutation**

Theorem 11.6, p. 100 and §32, p. 286 · Initial case for all stated primes. The tower holds for p>3 and fails at p=3, m=1, r=2.

See [AT-014](PRIORITY.md#at-014) for the public chronology and any arithmetic qualifications.

### AT-015

[Sun 2018 / PMD 2020 · 4.4](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 11.5, pp. 99–100 · The target is p^(2r−1) for all five inert rows and odd m. Earlier congruences establish lower powers. Theorem 11.5 also treats W at p = 3.

[Earlier results and scope](PRIORITY_90.md#at-015)

### AT-016

[Sun 2018 / PMD 2020 · 4.5](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 11.7, pp. 101–104 · Theorem 11.7 reuses earlier work for S and Q. It supplies a separate CM calculation at p ≡ 5, 11 mod 24 and a W argument for arbitrary odd m and r ≥ 2. The extra a row is auxiliary.

[Earlier results and scope](PRIORITY_90.md#at-016)

### AT-017

[Sun 2018 / PMD 2020 · 4.6](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 11.2, p. 94 · Putting j = (p−1)/2 in the Lucas law gives the first digit for all six rows. Theorem 11.2 needs the explicit (5−c^(p−1))/4 correction modulo p² for every odd m and p ∤ c.

[Earlier results and scope](PRIORITY_90.md#at-017)

### AT-018

[Sun 2018 / PMD 2020 · 4.7](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Corollary 11.9, p. 104 · Earlier midpoint congruences reach the first digit. Corollary 11.9 uses the split recurrence and height-two product to obtain the required p² correction for a, W and both Q classes.

[Earlier results and scope](PRIORITY_90.md#at-018)

### AT-023

[Sun 2018 / PMD 2020 · 4.12](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.1 · Both split evaluations were already stated modulo p³. The distinguishing tests in Theorem 14.1 are the two inert coefficients for the ordinary Apéry sum and the inert coefficient for its alternating companion.

[Earlier results and scope](PRIORITY_90.md#at-023)

### AT-024

[Sun 2018 / PMD 2020 · 4.13](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.3 · Theorem 14.3 compares four sums modulo p³ outside 2, 3, 13, 47. The prior Domb evaluation at 8 covers just one split class. The inert ratios and the two Almkvist–Zudilin entries must also be checked.

[Earlier results and scope](PRIORITY_90.md#at-024)

### AT-025

[Sun 2018 / PMD 2020 · 4.14](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.4 · Calderon gives the unweighted Domb component. Sun 4.14 also requires denominator 64, the two cubic sums and the fourth Franel sum, with inert ratios modulo p³. Compare Theorems 6.1 and 14.4 outside 2, 3, 5, 13.

[Earlier results and scope](PRIORITY_90.md#at-025)

### AT-026

[Sun 2018 / PMD 2020 · 4.15](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 7.1, §§7.5–7.8 · The Domb pair 4 and 16 already has both p³ branches. Theorem 7.1 and §§7.5–7.8 include the negative bases, the Almkvist–Zudilin sum and both Franel branches in the longer comparison.

[Earlier results and scope](PRIORITY_90.md#at-026)

### AT-027

[Sun 2018 / PMD 2020 · 4.16](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.5 · The inert Almkvist–Zudilin pair already has the two p³ values. Sun–Ye evaluate the split quartic. Theorem 14.5 brings in the split Almkvist–Zudilin and inert quartic values to compare all three sums.

[Earlier results and scope](PRIORITY_90.md#at-027)

### AT-028

[Sun 2018 / PMD 2020 · 4.17](https://arxiv.org/abs/1803.10051) · **Partial proposal**

Theorem 26.1 · Ordinary branch (i), not every original clause.

See [AT-028](PRIORITY.md#at-028) for the public chronology and any arithmetic qualifications.

### AT-031

[Sun 2018 / PMD 2020 · 4.20](https://arxiv.org/abs/1803.10051) · **Partial proposal**

Theorem 26.1 · Ordinary branch (i), not every original clause.

See [AT-031](PRIORITY.md#at-031) for the public chronology and any arithmetic qualifications.

### AT-032

[Sun 2018 / PMD 2020 · 4.21](https://arxiv.org/abs/1803.10051) · **Partial proposal**

Proof of Corollary 15.10, pp. 137–138 · Split −192 evaluation only, via H3(−9/16). See also the exceptional inert comparison at p=23.

See [AT-032](PRIORITY.md#at-032) for the public chronology and any arithmetic qualifications.

### AT-035

[Sun 2018 / PMD 2020 · 4.24](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.6 · For the split classes the quartic term is already available at p³ after the (p/3) twist. Theorem 14.6 compares four terms and the inert ratios. The original excludes p = 23, which the manuscript also handles without division by 23.

[Earlier results and scope](PRIORITY_90.md#at-035)

### AT-036

[Sun 2018 / PMD 2020 · 4.25](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 14.9 · Vanishing modulo p does not fix the first nonzero digit. Theorem 14.9 supplies the three p² formulas for p > 3 with residues 3, 5, 6 mod 7. The complementary split-prime question is distinct.

[Earlier results and scope](PRIORITY_90.md#at-036)

### AT-037

[Sun 2018 / PMD 2020 · 4.26](https://arxiv.org/abs/1803.10051v7) · **Complete proposal**

Theorem 11.1 · The target is the first moment at −9 for p ≡ 1 mod 3. Theorem 11.1 derives its vanishing modulo p² from support in degrees divisible by three after a change of variable. The related values have different weights or arguments.

[Earlier results and scope](PRIORITY_90.md#at-037)

### AT-040

[Sun 2018 / PMD 2020 · 4.29](https://arxiv.org/abs/1803.10051) · **Partial proposal**

Theorem 27.1 · Second of nine displays, the weighted W sum at −27 modulo p⁴. The seven subsequent W sums require separate matches.

See [AT-040](PRIORITY.md#at-040) for the public chronology and any arithmetic qualifications.

### AT-044

[Sun 2020-A · 2.4](https://arxiv.org/abs/2004.07172v2) · **Complete proposal**

Theorem 4.7 and Corollary 4.8, pp. 33–35 · Zheng’s Theorem 8.1 covers all four assertions. The six weighted sums form three pairs modulo p². Only the unweighted sum at 128 requires p³. The pair at 63 and −4032 excludes p = 7. Theorem 4.7 gives a later proof and Corollary 4.8 treats a more general midpoint.

[Earlier results and scope](PRIORITY_90.md#at-044)

### AT-050

[Sun 2020-A · 3.3](https://arxiv.org/abs/2004.07172v2) · **Complete proposal**

Theorem 2.1, pp. 8–12 for V · The earlier Lucas law gives one digit for every height. Sun 3.3 is an identity at r = 1, so first-level evaluations alone do not settle the higher levels. Theorem 2.1 gives the comparison modulo p^(3r+1) for all m, r ≥ 1 and p > 3.

[Earlier results and scope](PRIORITY_90.md#at-050)

### AT-051

[Sun 2020-A · 3.4](https://arxiv.org/abs/2004.07172v2) · **Complete proposal**

Theorem 2.1, pp. 8–12 for U · Sun and Mao give height-one cases. Theorem 2.1 applies to U(n) = 256^(−n)V(n−1). Clearing the unit gives the factor 256^(mpʳ−mpʳ⁻¹). Divisibility holds for every odd prime, including 3. The extra digit requires p > 3.

[Earlier results and scope](PRIORITY_90.md#at-051)

### AT-052

[Sun 2020-B · 3.1](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 15.2 · Theorem 15.2 lifts the three unweighted sums to p² in both residue classes modulo 3. The extra weighted statements in the journal version of Conjecture 7.10 require separate comparisons.

[Earlier results and scope](PRIORITY_90.md#at-052)

### AT-053

[Sun 2020-B · 3.2](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Propositions 15.4, 15.7 and 15.8 · Propositions 15.4, 15.7 and 15.8 address the split and inert formulas modulo p². The pair 1 and 4096 uses the discriminant −7 classes. The check at 7 is a separate ramified case.

[Earlier results and scope](PRIORITY_90.md#at-053)

### AT-054

[Sun 2020-B · 3.3](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 15.2 · Theorem 15.2 addresses the vanishing of the first moment modulo p² for p ≡ 1 modulo 3. The last line of the journal Conjecture 7.10 restates the target. No matching earlier proof was located.

[Earlier results and scope](PRIORITY_90.md#at-054)

### AT-055

[Sun 2020-B · 3.4](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 5.1, table 1, e=3 · Theorem 5.1 and Table 1 lift the identity to p² at all 11 listed parameters for p > 3 with p ∤ m(108 − m). An evaluation of the triple-binomial side alone does not establish this transformation.

[Earlier results and scope](PRIORITY_90.md#at-055)

### AT-056

[Sun 2020-B · 3.5](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 5.1, table 1, e=4 · Theorem 5.1 and Table 1 lift the identity to p² at all 14 listed parameters for p > 3 with p ∤ m(256 − m). An evaluation of the triple-binomial side alone does not establish this transformation.

[Earlier results and scope](PRIORITY_90.md#at-056)

### AT-057

[Sun 2020-B · 3.6](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 5.1, table 1, e=6 · Theorem 5.1 and Table 1 lift the identity to p² at all 11 listed parameters for p > 3 with p ∤ m(1728 − m). An evaluation of the triple-binomial side alone does not establish this transformation.

[Earlier results and scope](PRIORITY_90.md#at-057)

### AT-063

[Sun 2020-B · 4.1](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 3.1 and §3.5, pp. 13–16 · All seven formulas for p > 3 appear explicitly across two papers by Mao. The first supplies both e = 2 values. The second gives e = 3, 4, 6 at p and e = 3, 4 at 2p. The e = 6 value at 2p is an extra formula already given by Mao. Theorem 3.1 recovers them uniformly at height one.

[Earlier results and scope](PRIORITY_90.md#at-063)

### AT-064

[Sun 2020-B · 4.2](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 3.1 and §3.5, pp. 13–16 · Mao proves the three p−1 formulas. The 2p−1 formulas require coefficients −1504/3, −3196 and −264940/3 times p³ Bₚ₋₃ after subtraction of d^(4(p−1))V(1), for d = 27, 64, 432 respectively. Section 3.5 gives all three. Mao’s central 2p−1 case and the unshifted 2p values are distinct.

[Earlier results and scope](PRIORITY_90.md#at-064)

### AT-065

[Sun 2020-B · 4.3](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 16.3 · Theorem 16.3 supplies the split third digit and the inert term with coefficient 7/4 modulo p³ for p > 3.

[Earlier results and scope](PRIORITY_90.md#at-065)

### AT-066

[Sun 2020-B · 4.4](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Corollaries 15.6 and 15.10 · Corollaries 15.6 and 15.10 address both V⁽³⁾ sums modulo p³. The earlier square identity excludes p = 5 at these two bases.

[Earlier results and scope](PRIORITY_90.md#at-066)

### AT-067

[Sun 2020-B · 4.5](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Propositions 15.7–15.8 and Corollary 15.10 · Proposition 15.8 and Corollary 15.10 give the two V⁽⁴⁾ evaluations at 1 and 4096 modulo p³, with separate inert coefficients. The split and inert classes here exclude p = 7.

[Earlier results and scope](PRIORITY_90.md#at-067)

### AT-068

[Sun 2020-B · 4.6](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Proposition 15.7 and Corollary 15.10 · Proposition 15.7 and Corollary 15.10 give the two V⁽⁴⁾ evaluations at 16 and 256 modulo p³, with separate inert coefficients.

[Earlier results and scope](PRIORITY_90.md#at-068)

### AT-069

[Sun 2020-B · 4.7](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Proposition 15.7 and Corollary 15.10 · Proposition 15.7 and Corollary 15.10 give the two V⁽⁴⁾ evaluations at −8 and −512 modulo p³, with separate inert coefficients.

[Earlier results and scope](PRIORITY_90.md#at-069)

### AT-070

[Sun 2020-B · 4.8](https://arxiv.org/abs/2005.02081v2) · **Correction or refutation**

Theorem 16.3 · Reports false split sign and corrected formula; not proof of original conjecture.

See [AT-070](PRIORITY.md#at-070) for the public chronology and any arithmetic qualifications.

### AT-071

[Sun 2020-B · 4.9](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 16.3 · Theorem 16.3 retains the sign (−1)^{⌊p/3⌋} and adds the split third digit and the inert coefficient −31/12 after removal of the sign, modulo p³.

[Earlier results and scope](PRIORITY_90.md#at-071)

### AT-072

[Sun 2020-B · 4.10](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 3.1, (3.2), p. 13 · The first clause includes m = r = 1 for each of the three parameters. Sun proves this case and Mao also gives m = 2 at height one. Theorem 3.1 establishes cubic divisibility and the stability of the next digit for arbitrary m, r ≥ 1, including p dividing m.

[Earlier results and scope](PRIORITY_90.md#at-072)

### AT-073

[Sun 2020-B · 4.11](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 3.1, (3.3), p. 13 · With N = mpʳ and M = N/p the multiplier is d^(2(N−M)). Sun and Mao cover the case m = r = 1 at p > 3. Theorem 3.1 gives the full comparison across heights with the normalized digit modulo p.

[Earlier results and scope](PRIORITY_90.md#at-073)

### AT-079

[Sun 2020-B · 5.5](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

Theorem 8.2, p. 66, r = 1 for the original statement · Mao gives the −8 sum. Mao and Ni give both sums in Theorem 1.5 with m = 1. Taking m = p^(r−1) there and applying their boundary congruences also yields the higher levels of Theorem 8.2. Sun 5.5 and AIMS 3.1 count once.

[Earlier results and scope](PRIORITY_90.md#at-079)

### AT-080

[Sun 2020-B · 5.6](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

§8.1, (X1), pp. 57–59 · One target with AT-213. Beukers already treats the split pair at the requested precision. Section 8.1 (X1) supplies the inert pair with ratio −2 modulo p².

[Earlier results and scope](PRIORITY_90.md#at-080)

### AT-081

[Sun 2020-B · 5.7](https://arxiv.org/abs/2005.02081v2) · **Complete proposal**

§§8 and 10, Theorems 8.10 and 10.1 · One target with AT-214. Sections 8 and 10, especially Theorems 8.10 and 10.1, address the split values and the inert ratio −2 modulo p³ for p > 3, including 5.

[Earlier results and scope](PRIORITY_90.md#at-081)

### AT-082

[Sun 2020-B · 5.8](https://arxiv.org/abs/2005.02081v2) · **Scope comparison**

§9 and §31.2, version comparison · Earlier statement differs from published AIMS 3.4; do not merge.

See [AT-082](PRIORITY.md#at-082) for the public chronology and any arithmetic qualifications.

### AT-102

[Sun 2020-C · 2.14](https://arxiv.org/abs/2007.12042v4) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The corresponding preprint and journal entries count once.

See [AT-102](PRIORITY.md#at-102) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-106

[Sun 2020-C · 2.18](https://arxiv.org/abs/2007.12042v4) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The corresponding preprint and journal entries count once.

See [AT-106](PRIORITY.md#at-106) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-115

[Sun 2020-C · 2.27](https://arxiv.org/abs/2007.12042v4) · **Scope comparison**

§§4.7–4.9, (N6.12) and (N6.15) · Only the last inert weight comparison at p>23. With C for 1/(k+1) and V for 1/(2k−1), V ≡ −3C/32−3(−1/p)p/8 modulo p². Catalogue comparison only.

See [AT-115](PRIORITY.md#at-115) for the public chronology and any arithmetic qualifications.

### AT-117

[Sun 2020-C · 3.1](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.9, p. 35 · 3.1 and AIMS 6.1 ask for two S sums at 16 modulo p². Mao covers the 2k−1 denominator for p > 3. Theorem 4.9 also gives the k+1 denominator and includes p = 3. The base perturbation is an extra result.

[Earlier results and scope](PRIORITY_90.md#at-117)

### AT-118

[Sun 2020-C · 3.2](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.9 and preprint comparison · 3.2 and AIMS 6.2 require 1/(2k−1) with S at 32, 800 and −768 modulo p² for p > 3, excluding p = 5 at 800. Both split and inert classes modulo 8 matter. The factor 5−4(−1)^((p−1)/2) moves into R₂ in AIMS.

[Earlier results and scope](PRIORITY_90.md#at-118)

### AT-119

[Sun 2020-C · 3.3](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.9 and preprint comparison · 3.3 and AIMS 6.3 concern S at 7 and 25 with 1/(2k−1) modulo p². Check both sets of classes modulo 7, omitting 7 throughout and 5 at 25. AIMS includes p = 3 at 25, where the earlier inert statement required p > 7.

[Earlier results and scope](PRIORITY_90.md#at-119)

### AT-120

[Sun 2020-C · 3.4](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.9 and preprint comparison · 3.4 and AIMS 6.4 involve the signed reciprocal S sums at −32 and 64 modulo p² for p > 3. The two split quadratic forms and the two inert pairs modulo 24 are required. The inert comparison uses a k+1 denominator at 216.

[Earlier results and scope](PRIORITY_90.md#at-120)

### AT-121

[Sun 2020-C · 3.5](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.9, p. 35 · 3.5 and AIMS 6.5 coincide. Mao gives both residue classes for all p > 3. Theorem 4.9 explicitly credits this earlier solution and gives another derivation. The journal article appeared online on 5 May 2025 (DOI 10.1007/s11464-024-0146-x).

[Earlier results and scope](PRIORITY_90.md#at-121)

### AT-122

[Sun 2020-C · 3.6](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.6 and AIMS 6.6 use W at 54, the character (p/3) and 1/(2k−1) modulo p² for p > 3. Both the x²+4y² case and the inert term 2R₁/3−4p/9 are required. Mao’s base −12 is a separate identity.

[Earlier results and scope](PRIORITY_90.md#at-122)

### AT-123

[Sun 2020-C · 3.7](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.7 and AIMS 6.7 concern W at 8 with 1/(2k−1) modulo p² for all odd primes, including 3. In the inert classes 5 and 7 modulo 8, AIMS absorbs a sign-dependent factor into R₂.

[Earlier results and scope](PRIORITY_90.md#at-123)

### AT-124

[Sun 2020-C · 3.8](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.8 and AIMS 6.8 require both W bases −27 and 243 with (p/3)/(2k−1) modulo p² for primes other than 2, 3 and 7. The inert auxiliary sum of central-binomial cubes over k+1 can stop at (p−1)/2 because the omitted tail vanishes modulo p².

[Earlier results and scope](PRIORITY_90.md#at-124)

### AT-125

[Sun 2020-C · 3.9](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.9 and AIMS 6.9 require W at −44 with 1/(2k−1) modulo p² for odd p other than 11, including 3. Compare 4p = x²+11y² and the inert companion sum at 64 with denominator k+1. A result for that companion alone would leave the W identity to prove.

[Earlier results and scope](PRIORITY_90.md#at-125)

### AT-126

[Sun 2020-C · 3.10](https://arxiv.org/abs/2007.12042v4) · **Difference between editions**

Weighted six-sequence table · Altered split formulas excluded from asserted preprint proof; published formula treated separately.

See [AT-126](PRIORITY.md#at-126) for the public chronology and any arithmetic qualifications.

### AT-127

[Sun 2020-C · 3.11](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) and preprint comparison · 3.11 and AIMS 6.11 have two Franel bases. Mao covers the split branch at −4. Theorem 4.1 also covers the inert value −8R₃ at −4 and both branches at 50 modulo p² for p > 3, excluding p = 5 at 50.

[Earlier results and scope](PRIORITY_90.md#at-127)

### AT-128

[Sun 2020-C · 3.12](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) and preprint comparison · 3.12 and AIMS 6.12 require the Franel sum at 96 with 1/(2k−1) modulo p² for p > 3. Both classes of the character (−2/p), the (p/3) factors and the opposite p/6 corrections must agree.

[Earlier results and scope](PRIORITY_90.md#at-128)

### AT-129

[Sun 2020-C · 3.13](https://arxiv.org/abs/2007.12042v4) · **Difference between editions**

Weighted six-sequence table · Altered split formulas excluded from asserted preprint proof; published formula treated separately.

See [AT-129](PRIORITY.md#at-129) for the public chronology and any arithmetic qualifications.

### AT-130

[Sun 2020-C · 3.14](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.7 and preprint comparison · 3.14 and AIMS 6.14 use the Franel sum at 32 with 1/(2k−1) modulo p² for p > 3. Both split forms of discriminant −24 and the inert comparison with the reciprocal sum at 216 enter the claim.

[Earlier results and scope](PRIORITY_90.md#at-130)

### AT-131

[Sun 2020-C · 3.15](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) and preprint comparison · 3.15 and AIMS 6.15 ask for the signed a sum at 54 with 1/(2k−1) modulo p², p > 3, for both residue classes modulo 3. The earlier proposal at the same base concerns AIMS 3.5.

[Earlier results and scope](PRIORITY_90.md#at-131)

### AT-132

[Sun 2020-C · 3.16](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) and preprint comparison · 3.16 and AIMS 6.16 concern a at 100 with 1/(2k−1) modulo p², p > 3 and p ≠ 5. The split x²+2y² value and inert R₂ correction must both include the character (p/3).

[Earlier results and scope](PRIORITY_90.md#at-132)

### AT-133

[Sun 2020-C · 3.17](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.7 and preprint comparison · 3.17 and AIMS 6.17 at −12 use a with 1/(2k−1) for p > 3. The split classes 1 and 5 modulo 12 require precision p². The two inert classes 7 and 11 require only precision p and have different binomial multipliers.

[Earlier results and scope](PRIORITY_90.md#at-133)

### AT-134

[Sun 2020-C · 3.18](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.7 and preprint comparison · 3.18 and AIMS 6.18 use a at 36 with 1/(2k−1) modulo p² for p > 3. The two split forms and the inert comparison with the reciprocal base 216 sum, including the −2p/9 term, are distinct from the corresponding Franel result at 32.

[Earlier results and scope](PRIORITY_90.md#at-134)

### AT-135

[Sun 2020-C · 3.19](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Proposition 4.4 · 3.19 asks for both G sums at 64 for every odd prime. Mao covers the 2k−1 denominator modulo p³ for p > 3. Proposition 4.4 also gives the k+1 sum modulo p² and covers p = 3. Sun’s later CMJ 7.4 is a conjectural restatement of the second clause.

[Earlier results and scope](PRIORITY_90.md#at-135)

### AT-136

[Sun 2020-C · 3.20](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.5 · 3.20 requires the reciprocal G sums at 72 and 576 modulo p² for p > 3, split and inert modulo 4. Theorem 4.5 checks p = 7 separately because the input moments exclude it. Sun’s CMJ 7.5 is another conjecture statement.

[Earlier results and scope](PRIORITY_90.md#at-136)

### AT-137

[Sun 2020-C · 3.21](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.5 · 3.21 requires G at 128 with 1/(2k−1) modulo p² for all odd primes. Theorem 4.5 includes 3 and accounts for the normalization of R₂ at 5 and 7 modulo 8. Sun’s CMJ 7.6 is another conjecture statement.

[Earlier results and scope](PRIORITY_90.md#at-137)

### AT-138

[Sun 2020-C · 3.22](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.5 · 3.22 requires G at 48 and −192 with 1/(2k−1) modulo p² for p > 3, both classes modulo 3. Theorem 4.5 treats p = 5 separately because the input moments exclude it. Sun’s CMJ 7.7 is another conjecture statement.

[Earlier results and scope](PRIORITY_90.md#at-138)

### AT-139

[Sun 2020-C · 3.23](https://arxiv.org/abs/2007.12042v4) · **Correction or refutation**

Corollary 4.6, corrected version · Manuscript reports counterexample and corrected coefficients.

See [AT-139](PRIORITY.md#at-139) for the public chronology and any arithmetic qualifications.

### AT-140

[Sun 2020-C · 3.24](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) and preprint comparison · 3.24 and AIMS 6.19 require Q at −36 and 18 with 1/(2k−1) modulo p², p > 3. Both classes modulo 3 and the sign-dependent corrections at 18 are essential. The unweighted statements at these bases are different problems.

[Earlier results and scope](PRIORITY_90.md#at-140)

### AT-141

[Sun 2020-C · 3.25](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.25 and AIMS 6.20 require A′ at 4 with 1/(2k−1) modulo p² for primes other than 2, 3 and 11. The split case is 2p−2y² for 4p = x²+11y². The inert comparison uses the sum at 64 with k+1 and a 3p correction.

[Earlier results and scope](PRIORITY_90.md#at-141)

### AT-142

[Sun 2020-C · 3.26](https://arxiv.org/abs/2007.12042v4) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) and preprint comparison · 3.26 and AIMS 6.21 concern A′ at 36 with 1/(2k−1) for primes other than 2, 3 and 19. Both ask for p² at split primes. AIMS raises the inert precision from p to p², retaining the companion at (−96)³ and specifying the −1397p/864 correction.

[Earlier results and scope](PRIORITY_90.md#at-142)

### AT-156

[Sun 2021 · 2.14](https://arxiv.org/abs/2111.04538v2) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · The two moments exclude 5. The affine congruence (M6) holds for p > 3, including 5. The proof uses the transfer comparison in §12.3.

See [AT-156](PRIORITY.md#at-156) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### AT-160

[Sun 2021 · 2.18](https://arxiv.org/abs/2111.04538v2) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · Both moments for odd primes other than 5, including p = 3. The proof uses the transfer comparison in §12.3.

See [AT-160](PRIORITY.md#at-160) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### AT-167

[Sun 2021 · 2.25](https://arxiv.org/abs/2111.04538v2) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · Both moments at 64 for p outside {2, 3, 11}. The sextic pair at (−32)³ belongs to 2.26. The proof uses the transfer comparison in §12.3.

See [AT-167](PRIORITY.md#at-167) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### AT-174

[Sun 2021 · 2.32](https://arxiv.org/abs/2111.04538v2) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · Both moments at −27 for p > 5. The inert correction uses the character (p/3). The proof uses the transfer comparison in §12.3.

See [AT-174](PRIORITY.md#at-174) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### AT-177

[Sun 2021 · 2.35](https://arxiv.org/abs/2111.04538v2) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · Both moments for p > 5. The split classes use two forms of discriminant −75. The proof uses the transfer comparison in §12.3.

See [AT-177](PRIORITY.md#at-177) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### AT-179

[Sun 2021 · 3.2](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.2 · The moment concordance identifies this entry; check entire original scope.

See [AT-179](PRIORITY.md#at-179) for the public chronology and any arithmetic qualifications.

### AT-180

[Sun 2021 · 3.3](https://arxiv.org/abs/2111.04538v2) · **Complete proposal**

§7.5, pp. 51–52 · Section 7.5 treats both quadratic and cubic Domb moments at −2 for p > 3, modulo p³ at split primes and p² at inert primes including 5. The earlier results below change the moment or the denominator. No earlier exact match was located.

[Earlier results and scope](PRIORITY_90.md#at-180)

### AT-181

[Sun 2021 · 3.4](https://arxiv.org/abs/2111.04538v2) · **Complete proposal**

§7.5, pp. 51–52 · Section 7.5 treats both quadratic and cubic Domb moments at −32 for p > 3, modulo p³ at split primes and p² at inert primes including 5. The earlier results below change the moment or the denominator. No earlier exact match was located.

[Earlier results and scope](PRIORITY_90.md#at-181)

### AT-185

[Sun 2021 · 3.8](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-185](PRIORITY.md#at-185) for the public chronology and any arithmetic qualifications.

### AT-186

[Sun 2021 · 3.9](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-186](PRIORITY.md#at-186) for the public chronology and any arithmetic qualifications.

### AT-187

[Sun 2021 · 3.10](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-187](PRIORITY.md#at-187) for the public chronology and any arithmetic qualifications.

### AT-188

[Sun 2021 · 3.11](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-188](PRIORITY.md#at-188) for the public chronology and any arithmetic qualifications.

### AT-189

[Sun 2021 · 3.12](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-189](PRIORITY.md#at-189) for the public chronology and any arithmetic qualifications.

### AT-190

[Sun 2021 · 3.13](https://arxiv.org/abs/2111.04538v2) · **Complete proposal**

§7.6, (D12), pp. 52–54 · Section 7.6 (D12) treats the quadratic and cubic Almkvist–Zudilin moments at −9, modulo p³ at split primes and p² at inert primes. The source excludes p = 5 only for the cubic moment. No earlier exact match was located.

[Earlier results and scope](PRIORITY_90.md#at-190)

### AT-191

[Sun 2021 · 3.14](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-191](PRIORITY.md#at-191) for the public chronology and any arithmetic qualifications.

### AT-192

[Sun 2021 · 3.15](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.7 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-192](PRIORITY.md#at-192) for the public chronology and any arithmetic qualifications.

### AT-194

[Sun 2021 · 3.17](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.8 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-194](PRIORITY.md#at-194) for the public chronology and any arithmetic qualifications.

### AT-195

[Sun 2021 · 3.18](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.8 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-195](PRIORITY.md#at-195) for the public chronology and any arithmetic qualifications.

### AT-196

[Sun 2021 · 3.19](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.8 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-196](PRIORITY.md#at-196) for the public chronology and any arithmetic qualifications.

### AT-197

[Sun 2021 · 3.20](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 14.8 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-197](PRIORITY.md#at-197) for the public chronology and any arithmetic qualifications.

### AT-198

[Sun 2021 · 3.21](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-198](PRIORITY.md#at-198) for the public chronology and any arithmetic qualifications.

### AT-199

[Sun 2021 · 3.22](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-199](PRIORITY.md#at-199) for the public chronology and any arithmetic qualifications.

### AT-200

[Sun 2021 · 3.23](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-200](PRIORITY.md#at-200) for the public chronology and any arithmetic qualifications.

### AT-201

[Sun 2021 · 3.24](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.11 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-201](PRIORITY.md#at-201) for the public chronology and any arithmetic qualifications.

### AT-202

[Sun 2021 · 3.25](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.11 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-202](PRIORITY.md#at-202) for the public chronology and any arithmetic qualifications.

### AT-203

[Sun 2021 · 3.26](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-203](PRIORITY.md#at-203) for the public chronology and any arithmetic qualifications.

### AT-204

[Sun 2021 · 3.27](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 15.13 · Includes affine part; full original scope to be matched.

See [AT-204](PRIORITY.md#at-204) for the public chronology and any arithmetic qualifications.

### AT-205

[Sun 2021 · 3.28](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 15.13 · Includes affine part; full original scope to be matched.

See [AT-205](PRIORITY.md#at-205) for the public chronology and any arithmetic qualifications.

### AT-206

[Sun 2021 · 3.29](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.12 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-206](PRIORITY.md#at-206) for the public chronology and any arithmetic qualifications.

### AT-207

[Sun 2021 · 3.30](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.12 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-207](PRIORITY.md#at-207) for the public chronology and any arithmetic qualifications.

### AT-208

[Sun 2021 · 3.31](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.12 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-208](PRIORITY.md#at-208) for the public chronology and any arithmetic qualifications.

### AT-209

[Sun 2021 · 3.32](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Proposition 15.12 and Theorems 15.13, 17.1 · Second/third moments and affine p⁴ claims explicitly mapped; verify each complete original statement.

See [AT-209](PRIORITY.md#at-209) for the public chronology and any arithmetic qualifications.

### AT-210

[Sun 2021 · 3.33](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-210](PRIORITY.md#at-210) for the public chronology and any arithmetic qualifications.

### AT-211

[Sun 2021 · 3.34](https://arxiv.org/abs/2111.04538v2) · **Scope comparison**

Theorem 16.4 · Second and third moments explicitly mapped; all-clause audit not asserted.

See [AT-211](PRIORITY.md#at-211) for the public chronology and any arithmetic qualifications.

### AT-212

[Sun 2022 / AIMS · 3.1](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 8.2, p. 66, r = 1 for the original statement · Mao gives the −8 sum. Mao and Ni give both sums in Theorem 1.5 with m = 1. Taking m = p^(r−1) there and applying their boundary congruences also yields the higher levels of Theorem 8.2. Sun 5.5 and AIMS 3.1 count once.

[Earlier results and scope](PRIORITY_90.md#at-079)

### AT-213

[Sun 2022 / AIMS · 3.2](https://doi.org/10.3934/math.2022153) · **Complete proposal**

§8.1, (X1), pp. 57–59 · One target with AT-213. Beukers already treats the split pair at the requested precision. Section 8.1 (X1) supplies the inert pair with ratio −2 modulo p².

[Earlier results and scope](PRIORITY_90.md#at-080)

### AT-214

[Sun 2022 / AIMS · 3.3](https://doi.org/10.3934/math.2022153) · **Complete proposal**

§§8 and 10, Theorems 8.10 and 10.1 · One target with AT-214. Sections 8 and 10, especially Theorems 8.10 and 10.1, address the split values and the inert ratio −2 modulo p³ for p > 3, including 5.

[Earlier results and scope](PRIORITY_90.md#at-081)

### AT-215

[Sun 2022 / AIMS · 3.4](https://doi.org/10.3934/math.2022153) · **Complete proposal**

(X8) and Theorems 9.1, 9.2 and 9.5 · The four-way comparison (X8) is modulo p² for p > 5. Theorems 9.1, 9.2 and 9.5 address the signed a sum at 9 modulo p³ in all stated classes. Only that last sum carries the third-digit claim in AIMS Conjecture 3.4.

[Earlier results and scope](PRIORITY_90.md#at-215)

### AT-235

[Sun 2022 / AIMS · 5.14](https://doi.org/10.3934/math.2022153) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The corresponding preprint and journal entries count once.

See [AT-235](PRIORITY.md#at-235) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-239

[Sun 2022 / AIMS · 5.18](https://doi.org/10.3934/math.2022153) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The corresponding preprint and journal entries count once.

See [AT-239](PRIORITY.md#at-239) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-248

[Sun 2022 / AIMS · 5.27](https://doi.org/10.3934/math.2022153) · **Scope comparison**

§§4.7–4.9, (N6.12) and (N6.15) · Only the last inert weight comparison at p>23. With C for 1/(k+1) and V for 1/(2k−1), V ≡ −3C/32−3(−1/p)p/8 modulo p². Catalogue comparison only.

See [AT-248](PRIORITY.md#at-248) for the public chronology and any arithmetic qualifications.

### AT-250

[Sun 2022 / AIMS · 5.29](https://doi.org/10.3934/math.2022153) · **Scope comparison**

§§4.7–4.9, (N6.12) and (N6.15) · Only the last inert weight comparison at p>23. With C for 1/(k+1) and V for 1/(2k−1), V ≡ 2C/9−(p/3)p/6 modulo p². Catalogue comparison only.

See [AT-250](PRIORITY.md#at-250) for the public chronology and any arithmetic qualifications.

### AT-259

[Sun 2022 / AIMS · 5.38](https://doi.org/10.3934/math.2022153) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The inert product follows from the polynomial identity in the Atlas.

See [AT-259](PRIORITY.md#at-259) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-260

[Sun 2022 / AIMS · 5.39](https://doi.org/10.3934/math.2022153) · **Moment input for an Atlas proof**

§12.1, (M4)–(M5) and §12.5, pp. 105–109 · The Atlas derives the reciprocal sums from the preprint moments. The inert product follows from the polynomial identity in the Atlas.

See [AT-260](PRIORITY.md#at-260) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#reciprocal-sums) · [Proposed proof](RECIPROCAL_SUMS.md)

### AT-273

[Sun 2022 / AIMS · 6.1](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.9, p. 35 · 3.1 and AIMS 6.1 ask for two S sums at 16 modulo p². Mao covers the 2k−1 denominator for p > 3. Theorem 4.9 also gives the k+1 denominator and includes p = 3. The base perturbation is an extra result.

[Earlier results and scope](PRIORITY_90.md#at-117)

### AT-274

[Sun 2022 / AIMS · 6.2](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.9 · 3.2 and AIMS 6.2 require 1/(2k−1) with S at 32, 800 and −768 modulo p² for p > 3, excluding p = 5 at 800. Both split and inert classes modulo 8 matter. The factor 5−4(−1)^((p−1)/2) moves into R₂ in AIMS.

[Earlier results and scope](PRIORITY_90.md#at-118)

### AT-275

[Sun 2022 / AIMS · 6.3](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.9 · 3.3 and AIMS 6.3 concern S at 7 and 25 with 1/(2k−1) modulo p². Check both sets of classes modulo 7, omitting 7 throughout and 5 at 25. AIMS includes p = 3 at 25, where the earlier inert statement required p > 7.

[Earlier results and scope](PRIORITY_90.md#at-119)

### AT-276

[Sun 2022 / AIMS · 6.4](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.9 · 3.4 and AIMS 6.4 involve the signed reciprocal S sums at −32 and 64 modulo p² for p > 3. The two split quadratic forms and the two inert pairs modulo 24 are required. The inert comparison uses a k+1 denominator at 216.

[Earlier results and scope](PRIORITY_90.md#at-120)

### AT-277

[Sun 2022 / AIMS · 6.5](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.9, p. 35 · 3.5 and AIMS 6.5 coincide. Mao gives both residue classes for all p > 3. Theorem 4.9 explicitly credits this earlier solution and gives another derivation. The journal article appeared online on 5 May 2025 (DOI 10.1007/s11464-024-0146-x).

[Earlier results and scope](PRIORITY_90.md#at-121)

### AT-278

[Sun 2022 / AIMS · 6.6](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.6 and AIMS 6.6 use W at 54, the character (p/3) and 1/(2k−1) modulo p² for p > 3. Both the x²+4y² case and the inert term 2R₁/3−4p/9 are required. Mao’s base −12 is a separate identity.

[Earlier results and scope](PRIORITY_90.md#at-122)

### AT-279

[Sun 2022 / AIMS · 6.7](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.7 and AIMS 6.7 concern W at 8 with 1/(2k−1) modulo p² for all odd primes, including 3. In the inert classes 5 and 7 modulo 8, AIMS absorbs a sign-dependent factor into R₂.

[Earlier results and scope](PRIORITY_90.md#at-123)

### AT-280

[Sun 2022 / AIMS · 6.8](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.8 and AIMS 6.8 require both W bases −27 and 243 with (p/3)/(2k−1) modulo p² for primes other than 2, 3 and 7. The inert auxiliary sum of central-binomial cubes over k+1 can stop at (p−1)/2 because the omitted tail vanishes modulo p².

[Earlier results and scope](PRIORITY_90.md#at-124)

### AT-281

[Sun 2022 / AIMS · 6.9](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.9 and AIMS 6.9 require W at −44 with 1/(2k−1) modulo p² for odd p other than 11, including 3. Compare 4p = x²+11y² and the inert companion sum at 64 with denominator k+1. A result for that companion alone would leave the W identity to prove.

[Earlier results and scope](PRIORITY_90.md#at-125)

### AT-282

[Sun 2022 / AIMS · 6.10](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · AIMS 6.10 uses W at −108 and (p/3)/(2k−1) modulo p² for primes other than 2, 3 and 19. The split value 100y²/9−4p/3 for 4p = x²+19y² differs from 2020-C 3.10. The inert branch uses the companion at (−96)³. Keep the journal result separate.

[Earlier results and scope](PRIORITY_90.md#at-282)

### AT-283

[Sun 2022 / AIMS · 6.11](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) · 3.11 and AIMS 6.11 have two Franel bases. Mao covers the split branch at −4. Theorem 4.1 also covers the inert value −8R₃ at −4 and both branches at 50 modulo p² for p > 3, excluding p = 5 at 50.

[Earlier results and scope](PRIORITY_90.md#at-127)

### AT-284

[Sun 2022 / AIMS · 6.12](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) · 3.12 and AIMS 6.12 require the Franel sum at 96 with 1/(2k−1) modulo p² for p > 3. Both classes of the character (−2/p), the (p/3) factors and the opposite p/6 corrections must agree.

[Earlier results and scope](PRIORITY_90.md#at-128)

### AT-285

[Sun 2022 / AIMS · 6.13](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.7 · AIMS 6.13 covers the Franel sum at 16 with 1/(2k−1) modulo p² for odd p ≠ 5. In the split case 2p = x²+5y² the journal gives −7x²/10+9p/10, unlike 2020-C 3.13. The other split form and the inert comparison at −1024 are also required.

[Earlier results and scope](PRIORITY_90.md#at-285)

### AT-286

[Sun 2022 / AIMS · 6.14](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.7 · 3.14 and AIMS 6.14 use the Franel sum at 32 with 1/(2k−1) modulo p² for p > 3. Both split forms of discriminant −24 and the inert comparison with the reciprocal sum at 216 enter the claim.

[Earlier results and scope](PRIORITY_90.md#at-130)

### AT-287

[Sun 2022 / AIMS · 6.15](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) · 3.15 and AIMS 6.15 ask for the signed a sum at 54 with 1/(2k−1) modulo p², p > 3, for both residue classes modulo 3. The earlier proposal at the same base concerns AIMS 3.5.

[Earlier results and scope](PRIORITY_90.md#at-131)

### AT-288

[Sun 2022 / AIMS · 6.16](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) · 3.16 and AIMS 6.16 concern a at 100 with 1/(2k−1) modulo p², p > 3 and p ≠ 5. The split x²+2y² value and inert R₂ correction must both include the character (p/3).

[Earlier results and scope](PRIORITY_90.md#at-132)

### AT-289

[Sun 2022 / AIMS · 6.17](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.7 · 3.17 and AIMS 6.17 at −12 use a with 1/(2k−1) for p > 3. The split classes 1 and 5 modulo 12 require precision p². The two inert classes 7 and 11 require only precision p and have different binomial multipliers.

[Earlier results and scope](PRIORITY_90.md#at-133)

### AT-290

[Sun 2022 / AIMS · 6.18](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.7 · 3.18 and AIMS 6.18 use a at 36 with 1/(2k−1) modulo p² for p > 3. The two split forms and the inert comparison with the reciprocal base 216 sum, including the −2p/9 term, are distinct from the corresponding Franel result at 32.

[Earlier results and scope](PRIORITY_90.md#at-134)

### AT-291

[Sun 2022 / AIMS · 6.19](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.6, (N6.10) · 3.24 and AIMS 6.19 require Q at −36 and 18 with 1/(2k−1) modulo p², p > 3. Both classes modulo 3 and the sign-dependent corrections at 18 are essential. The unweighted statements at these bases are different problems.

[Earlier results and scope](PRIORITY_90.md#at-140)

### AT-292

[Sun 2022 / AIMS · 6.20](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.25 and AIMS 6.20 require A′ at 4 with 1/(2k−1) modulo p² for primes other than 2, 3 and 11. The split case is 2p−2y² for 4p = x²+11y². The inert comparison uses the sum at 64 with k+1 and a 3p correction.

[Earlier results and scope](PRIORITY_90.md#at-141)

### AT-293

[Sun 2022 / AIMS · 6.21](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · 3.26 and AIMS 6.21 concern A′ at 36 with 1/(2k−1) for primes other than 2, 3 and 19. Both ask for p² at split primes. AIMS raises the inert precision from p to p², retaining the companion at (−96)³ and specifying the −1397p/864 correction.

[Earlier results and scope](PRIORITY_90.md#at-142)

### AT-294

[Sun 2022 / AIMS · 6.22](https://doi.org/10.3934/math.2022153) · **Complete proposal**

Theorem 4.1, §4.13, table (4.7) · AIMS 6.22 adds A′ at 18 with 1/(2k−1) modulo p² for p > 3. Check the split value −4x²/3+26p/27 for p = x²+4y² and the inert value 8p/27−10R₁/9. There is no corresponding item in the 2020-C list.

[Earlier results and scope](PRIORITY_90.md#at-294)

### AT-296

[Sun 2020-C · 2.29](https://arxiv.org/pdf/2007.12042v4#page=18) · **Scope comparison**

§§4.7–4.9, (N6.12) and (N6.15) · Only the last inert weight comparison at p>23. With C for 1/(k+1) and V for 1/(2k−1), V ≡ 2C/9−(p/3)p/6 modulo p². Catalogue comparison only.

See [AT-296](PRIORITY.md#at-296) for the public chronology and any arithmetic qualifications.

### AT-309

[Sun 2021 · 2.36](https://arxiv.org/pdf/2111.04538v2#page=25) · **Proposed proof**

Theorem 12.1, §§12.3–12.7 · Both moments at −1728 for p outside {2, 3, 17}. The proof uses the transfer comparison in §12.3.

See [AT-309](PRIORITY.md#at-309) for the public chronology and any arithmetic qualifications.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### SUN19-024

[Z.-W. Sun 2019 · 24](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Partial proposal**

Proof of Corollary 15.10, pp. 137–138 · Split value in (i) at −192, modulo p³, reducing to p². The earlier Sun theorem covers the inert zero.

See [SUN19-024](SUN2019.md#sun19-024) for the public chronology and any arithmetic qualifications.

### SUN19-025

[Z.-W. Sun 2019 · 25](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Partial proposal**

Theorem A, p. 2 and Proposition 28.14 · Exactly (iv). Multiplication by (−1)^(n−1) gives the positive normalization, with denominator 5 precisely when 2n+1 is a power of 5. See EXT-R26-17.

See [SUN19-025](SUN2019.md#sun19-025) for the public chronology and any arithmetic qualifications.

### SUN19-026

[Z.-W. Sun 2019 · 26](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Partial proposal**

Theorem 14.3, p. 117 · First component of V13 yields (i) outside 3,13,47. The small checks are in tools/verify_sun2019.py.

See [SUN19-026](SUN2019.md#sun19-026) for the public chronology and any arithmetic qualifications.

### SUN19-027

[Z.-W. Sun 2019 · 27](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Partial proposal**

Theorem 14.4, p. 117 · First component of V14 yields the stated branches of (i) except 13, checked separately. No branch at 5.

See [SUN19-027](SUN2019.md#sun19-027) for the public chronology and any arithmetic qualifications.

### SUN19-055

[Z.-W. Sun 2019 · 55](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Scope comparison**

Theorem 14.1, §4.16 after (4.11) · Ordinary and alternating values, with inert p³ refinements. Both split comparisons already follow from earlier public papers.

See [SUN19-055](SUN2019.md#sun19-055) for the public chronology and any arithmetic qualifications.

### SUN19-076

[Z.-W. Sun 2019 · 76](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · **Coverage with finite checks**

Theorem 14.4, p. 117, V14 plus finite checks · Calderon explicitly identifies No. 76. Corollary 1.2 gives only the ordinary Domb sum for p > 5. Theorem 14.4 of 2612.08173v1 covers both sums for p > 3 except 5 and 13. The extra checks at 5 and 13 give (5, 5) and (0, 0) modulo p².

[Earlier results and scope](PRIORITY_90.md#sun19-076)

### EXT-R26-01

[Z.-H. Sun 2015 · 6.1](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.13 · The target is equality modulo p³ at all three denominators for p ≡ 1, 17, 19, 23 mod 30. Calderon supplies the value at 1. Section 28.13 uses Theorem 14.4 for the joint comparison.

[Earlier results and scope](PRIORITY_90.md#ext-r26-01)

### EXT-R26-02

[Z.-H. Sun 2015 · 6.2](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.13 · The Domb evaluations in Sun–Ye cover subsets of the split classes. Section 28.13 compares −8 with 216 on 1, 5, 7, 11 mod 24 and the Domb sum at 8 with the corresponding cubic sum at 8 on 1, 3 mod 8, all modulo p³.

[Earlier results and scope](PRIORITY_90.md#ext-r26-02)

### EXT-R26-03

[Z.-H. Sun 2015 · 6.3](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

Theorem 7.1 and (D2) · Theorem 7.1 and §7.2 link 4 and −32 to the twisted cubic at 108 for every p > 3. The longer chain at −2, 16, 108, 1458 and the binomial cube at 16 is required only for p ≡ 1 mod 3.

[Earlier results and scope](PRIORITY_90.md#ext-r26-03)

### EXT-R26-04

[Z.-H. Sun 2015 · 6.4](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.14 · Sun supplies a first digit. Section 28.14 compares the two sums modulo p² for both split forms, with the sign change at 5 and 11 mod 24, and gives the four zero classes.

[Earlier results and scope](PRIORITY_90.md#ext-r26-04)

### EXT-R26-05

[Z.-H. Sun 2015 · 6.5](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.14 · The original p² target includes p = 7. Section 28.14 transfers the values to the sum at 100 and checks small primes, including 13 and 47 excluded from Theorem 14.3.

[Earlier results and scope](PRIORITY_90.md#ext-r26-05)

### EXT-R26-06

[Z.-H. Sun 2015 · 6.6](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.14 · Both Almkvist–Zudilin sums already have the full p² evaluations. The outstanding comparison in the sources checked is the central-binomial aₖ sum at −12. Section 28.14 treats all three including the zero classes.

[Earlier results and scope](PRIORITY_90.md#ext-r26-06)

### EXT-R26-07

[Z.-H. Sun 2015 · 6.7](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.14 · The original paper already proves both classes modulo p. The p² target is unweighted, so results involving the factor 2k+1 cannot settle it. Section 28.14 reduces (D12).

[Earlier results and scope](PRIORITY_90.md#ext-r26-07)

### EXT-R26-08

[Z.-H. Sun 2015 · 6.8](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

§28.15 · Five weighted sums are documented at p³, beyond the original p² target. Section 28.15 adds positive 9 via (28.13). Mao–Zhao acknowledge Liu’s separate −27 proof in Remark 1.1. Receipt in 2022 alone cannot establish a public announcement date.

[Earlier results and scope](PRIORITY_90.md#ext-r26-08)

### EXT-R26-09

[Z.-H. Sun 2015 · 6.9](https://arxiv.org/abs/1302.1715v8) · **Proposed proof**

Corollary 28.4 · Vanishing modulo p³ at 1458 for p ≡ 5 mod 6. Uses the cubic comparison in §12.3 and a direct check at 5.

[Scope and checks](PROPOSED_PROOFS.md#cubic-moments)

### EXT-R26-10

[Z.-H. Sun 2015 · 6.10](https://arxiv.org/abs/1302.1715v8) · **Complete proposal**

Theorem 6.1 · The fourth-power Franel sum must equal the twisted cubic at −27 modulo p³ for every p > 3. An evaluation of one side or a conjectured relation to Domb sums is insufficient. Theorem 6.1 includes p = 5, with both sides 120 modulo 125.

[Earlier results and scope](PRIORITY_90.md#ext-r26-10)

### EXT-R26-11

[Z.-H. Sun 2015 · 6.11](https://arxiv.org/abs/1302.1715v8) · **Proposed proof**

Theorem 28.1, rows 1–6 · Six weighted sums modulo p³ for p > 5. Exclude 17 in row 2 and 11 in row 4. The proof uses the comparisons in §§28.3–28.5.

[Z.-H. Sun, Theorems 4.6–4.10](https://arxiv.org/abs/2611.16834v1) treats split primes for rows 2–6, as cited in §28.1.

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-12

[Z.-W. Sun, Open Conjectures (2011 v59) · A9](https://arxiv.org/abs/0911.5665v59) · **Proposed proof**

Theorem 28.1, Corollary 28.3 and Theorem 28.5 · Weighted sum, unweighted sum and exact denominator. Only the unweighted formula excludes p = 19 among the admissible primes. These results use the comparisons in §28.

[Z.-H. Sun, 2013](https://doi.org/10.4064/aa159-2-6) gives related CM congruences. [Sun and Ye, Theorem 1.19](https://arxiv.org/abs/2408.09776v4) treat the unweighted split case.

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-13

[Z.-W. Sun, Open Conjectures (2011 v59) · A10](https://arxiv.org/abs/0911.5665v59) · **Proposed proof**

Corollary 28.3 and Theorem 28.5 · The unweighted sum and exact denominator belong to A10. The weighted sum is in the following remark. Only the unweighted formula excludes p = 43 among the admissible primes. These results use the comparisons in §28.

[Z.-H. Sun, 2013](https://doi.org/10.4064/aa159-2-6) gives related CM congruences. [Sun and Ye, Theorem 1.20](https://arxiv.org/abs/2408.09776v4) treat the unweighted split case.

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-14

[Z.-W. Sun, Open Conjectures (2011 v59) · A11](https://arxiv.org/abs/0911.5665v59) · **Proposed proof**

Theorem 28.1, Corollary 28.3 and Theorem 28.5 · Weighted sum, unweighted sum and exact denominator. Only the unweighted formula excludes p = 67 among the admissible primes. These results use the comparisons in §28.

[Z.-H. Sun, 2013](https://doi.org/10.4064/aa159-2-6) gives related CM congruences. [Sun and Ye, Theorem 1.21](https://arxiv.org/abs/2408.09776v4) treat the unweighted split case.

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-15

[Z.-W. Sun, Open Conjectures (2011 v59) · A12](https://arxiv.org/abs/0911.5665v59) · **Proposed proof**

Theorem 28.1, Corollary 28.3 and Theorem 28.5 · Weighted sum, unweighted sum and exact denominator. Only the unweighted formula excludes p = 163 among the admissible primes. These results use the comparisons in §28.

[Z.-H. Sun, 2013](https://doi.org/10.4064/aa159-2-6) gives related CM congruences. [Sun and Ye, Theorem 1.22](https://arxiv.org/abs/2408.09776v4) treat the unweighted split case.

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-16

[Z.-W. Sun, Open Conjectures (2011 v59) · Remark after A10](https://arxiv.org/abs/0911.5665v59) · **Proposed proof**

Theorem 28.1, row 9 · Weighted sum at (−960)³ for p > 5 using the comparisons in §28. This is Zudilin’s (21), recorded in the remark after A10.

[W. Zudilin, (21), p. 7 in v3](https://arxiv.org/pdf/0805.2788#page=7) states the conjecture. Sun credits Zudilin in the [remark after A10](https://arxiv.org/pdf/0911.5665v59#page=10).

[Scope and checks](PROPOSED_PROOFS.md#sextic-sums)

### EXT-R26-17

[Z.-W. Sun, Open Conjectures (2011 v59) · A26](https://arxiv.org/abs/0911.5665v59) · **Complete proposal**

Theorem A and Proposition 28.14 · The unweighted evaluation is covered by earlier work with the small-prime checks in §28.12. Theorem A, Theorems 28.6 and 28.12 and Proposition 28.14 address the normalized 154k+15 sum for odd prime powers and the sign and exact denominator for n > 1. The denominator is 5 when 2n+1 is a power of 5 and 1 otherwise.

[Earlier results and scope](PRIORITY_90.md#ext-r26-17)

### EXT-R26-18

[H. Swisher 2015 · E.3](https://arxiv.org/abs/1504.01028) · **Complete proposal**

Corollary 29.4 · The paragraph after Corollary 29.4 explicitly disclaims priority for the unshifted formulas. Even inert heights b require 3b−2 digits. At odd inert height b = 2r+1, Theorem 18.1 gives 7r+1 digits against 6r+2 for r ≥ 1 and treats the initial case separately. Shifts require their own hypotheses.

[Earlier results and scope](PRIORITY_90.md#ext-r26-18)

### EXT-R26-19

[H. Swisher 2015 · F.3](https://arxiv.org/abs/1504.01028) · **Complete proposal**

Corollary 29.4 · The paragraph after Corollary 29.4 explicitly disclaims priority for the unshifted formulas. Even inert heights b require 3b−2 digits. At odd inert height b = 2r+1, Theorem 29.3 gives 3r digits against 2r+1 for r ≥ 1. The withdrawn claim is excluded. Shifts require their own hypotheses.

[Earlier results and scope](PRIORITY_90.md#ext-r26-19)

### EXT-R26-20

[Swisher extension · SW-shifts](https://arxiv.org/abs/1504.01028) · **Complete proposal**

Theorem 29.14 · This is a question introduced in the 302-page preprint. Theorem 29.14 treats p ≡ 5 modulo 6, heights b ≥ 2 and integer shifts m ≥ 0. The degree bound may depend on p. The simple cubic formula requires the extra unit hypothesis.

[Earlier results and scope](PRIORITY_90.md#ext-r26-20)

### EXT-R26-21

[Swisher extension · SW-unit](https://arxiv.org/abs/1504.01028) · **Partial result**

Theorem C and §29 · Class-group and local-power equivalences; universal nonvanishing remains open.

### EXT-R26-22

[Cui–Gu–Tang 2024 · 1.4](https://doi.org/10.1017/S0013091524000294) · **Complete proposal**

Theorem 30.1 · The source already proves all three progressions at height zero. Theorem 20.1 is a finite stage. Theorem 30.1 proposes all heights a ≥ 0 with bounds 3a+3, 3a+4 and 3a+4, all sharp at n = 0.

[Earlier results and scope](PRIORITY_90.md#ext-r26-22)

### EXT-R26-23

[Beckwith et al. 2022/2023 · 1.6](https://arxiv.org/abs/2206.11779v1) · **Partial result**

Theorems 19.9–19.16 · Finite tests, exceptional-prime count and specified ranges; global exclusion remains open.

### EXT-R26-24

[Almkvist–Zudilin equality · IV-C / 1.1](https://hexagonmath.org/2612.08046v1) · **Partial result**

Corollary 21.3 and Theorems 21.6–21.12 · General uniqueness remains open; conditional finiteness and digit restrictions only.
