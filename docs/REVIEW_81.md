# Review of the 14 partial and 67 previously unlinked entries

> **28 December 2026 update.** The [R16 proof candidate for Sun 78](SUN78_R16.md) raises the 18-entry count to 15 complete proof candidates and 3 partial results. The current 81-entry selection has 52 proposed proofs and three partial results. See the [current review](../catalog/review_81_dec28.csv) and [current 18-entry register](../catalog/project_18.csv). The Dec27 and R5 assessments are historical.

> **27 December 2026 update.** The [two series](SUN_SIX_DEC27.md) cover fourteen of the eighteen entries left partial at R5. The current 81-entry selection has 51 proposed proofs and four partial results. See the [current review](../catalog/review_81_dec27.csv) and [18-entry register](../catalog/project_18_dec27.csv). The original R5 assessment follows.

The recovery audit withdraws the SUN19-053 witness and identifies the existing SUN19-098 corrected proof proposal. The decisions below are the dated historical snapshot. [Current recovery and credit](RECOVERY_44.md).

[Atlas](../README.md#review-of-81-entries) · [Register](../catalog/review_81.csv) · [Source tables](../README.md#source-index)

26 December 2026. The selection consists of the 14 partial groups of the earlier register, each with a single ID, plus the 58 previously unlinked main entries and nine supplementary dual-sequence entries. Sun’s 2019 collection accounts for 55 of the 81. The comparison uses the original numbers, prime domains, weights, cutoffs and precision. The register preserves earlier dated contributions in the main tables. Literature searches and the manuscript comparisons cannot establish that no other proof exists.

| Outcome | Previously partial | Previously unlinked | All reviewed | Sun 2019 subset |
| --- | --- | --- | --- | --- |
| Earlier coverage | 1 | 0 | 1 | 1 |
| Proposed proof | 6 | 31 | 37 | 22 |
| Counterexample to a clause | 2 | 9 | 11 | 9 |
| Partial result | 5 | 13 | 18 | 13 |
| Unresolved in this review | 0 | 13 | 13 | 9 |
| Domain issue | 0 | 1 | 1 | 1 |
| **Total** | **14** | **67** | **81** | **55** |

There are 79 families after merging AT-116 with AT-249 and AT-252 with AT-298. Of the 37 proposals, 35 are distinct at this level. The two additional records are one further family. These are source-level decisions. A proposed proof covers every part of the indicated source statement according to the argument supplied. It remains subject to verification of the proof and its inputs.

Sun 29 was already covered and was left as a cross-reference. AT-032 was already a recorded discrepancy. Sun 65 is kept apart because the last comparison and its table suggest different prime domains. A false component does not resolve the surviving components. Statements depending on the transfer or crystalline comparison arguments retain those dependencies in their proof notes.

The non-strict bound in Sun 15(iii) agrees with the [author copy, page 13](https://www.researchgate.net/profile/Zhi-Wei-Sun/publication/336577970_Open_Conjectures_on_Congruences/links/5da8771092851caa1babda58/Open-Conjectures-on-Congruences.pdf#page=13). See [new derivations](MORE_SUN.md), [the two-thirds cutoff](MORE_TOWERS.md) and [the correction to Sun 54](HEXAGON_00907.md). The [additional period comparisons](../catalog/period_comparisons.csv) are counted separately.

## Reading order

The [follow-up review](PARTIAL_REVIEW.md) identifies the eleven promotions within the 81 and one additional promotion outside it, the remaining partial results and the overlap between 18 and 6.7. The [three device checks](../tools/partial_review/README.md) include the extension to ten million for SW-unit.

For the earlier scope, start with the direct [counterexamples and device results](COMPUTATION_81.md), [Sun 82](SUN82.md) and the [two dual-sequence proofs](DUAL_81.md). The main dependencies to check in the other proposals are the [CM transfer](TOWERS_81.md), [quadratic endpoints](LUCAS_81.md), [Cartier calculation](R24_81.md), [inert comparison](MOMENTS_81.md) and [formal parameter](G_81.md). See [remaining bounds](RESIDUAL_81.md) for the first digits and unrestricted problems.

## Source decisions

### Sun 2019

| Original statement | Argument or check | Scope | Reference |
| --- | --- | --- | --- |
| [SUN19-006](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](RESIDUAL_81.md) | First digit of the base-2 and base-4 identities. Higher digits and the middle sum remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-013](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | The normalized cubic multinomial quotient and affine law remain unverified. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-015](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](MORE_SUN.md) | All four parts including the printed non-strict inequality in (iii). Equality occurs at every even prime power. Telescoping gives (i), reflection gives (ii), and Z.-H. Sun already implies (iv), later refined by Y. Liu. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-017](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](BASE48.md) | A polynomial Pell identity gives divisibility of the dilation numerator by p^(1+v_p(n)) at every length. Reflection gives the reciprocal first digit 4(p/3). The Bernoulli term, the reciprocal correction and the normalized affine law remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-018](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](TRANSFORMS_85.md) | XIV, A. Both square sums for all n and every prime p > 3 at precision 2 + 2vₚ(n). The small-multiplier argument extends by a Laurent coefficient induction. The n = 1 cases also occur in Dual 6.7. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-021](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](TOWERS_85.md) | XII, A–C. All heights in (iii), including 2 and both odd prime classes under the stated congruence on the power. Two cyclic binomial congruences supply the last digit. Theorem F(2)–(3) of HexagonMath 2612.00907v1 for (i)–(ii). | [Source](https://hexagonmath.org/pdf/2612.00907v1#page=5) |
| [SUN19-023](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](TOWERS_81.md) | Theorem G covers (2.24). Proposed transfer from Mao gives (2.25) for all multipliers and reduces (2.26) to its prime sum, which remains to be evaluated in general. | [Source](https://arxiv.org/abs/1910.00779v2) |
| [SUN19-024](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](R5_SUPERCONGRUENCES.md) | VI, Theorem B and Corollary D. Wang and Sun proved (i). Part (ii) follows from two companion periods and the multiplier theorem. Part (iii) is the denominator theorem. Wang and Sun (arXiv:2006.02918v3) for part (i); transfers, CM comparison and two companion periods for the proposed remaining digit. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=137) |
| [SUN19-025](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](TOWERS_81.md) | Proposed proof of (i)–(iii) by CM transfer, explicit branch division and digit carries, including a small-prime extension at 3. Proposition 28.14 already gives (iv). | [Source](https://hexagonmath.org/2612.08173v1) |
| [SUN19-026](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](TOWERS_81.md) | Theorem 14.3 and finite exceptions give (i). Proposed cubic endpoint at 8 for p≥5. The stronger fourth-order harmonic residue in (ii) remains. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=117) |
| [SUN19-027](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](SUN27_82.md) | Theorem 14.4 with a finite exception gives (i). For (ii) a polynomial continuation of the Hessami Pilehrood WZ pair evaluates the fourth digit at every prime. The multiplier lemma transfers it to all n. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=117) |
| [SUN19-029](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Earlier coverage](TOWERS_81.md) | Earlier coverage by combining Z.-H. Sun 5.2, Sun–Ye 1.8 and Theorem E of 2612.00907. No new proof counted. | [Source](https://hexagonmath.org/pdf/2612.00907v1#page=4) |
| [SUN19-030](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](RESIDUAL_81.md) | The full power of 2 in the last divisibility follows termwise. Odd primes and the two normalized cutoffs remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-031](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](EARLY_81.md) | An earlier result covers lower precision. The refinements at −256 and 4096 and the normalized all-n quotients remain. | [Source](https://arxiv.org/pdf/1909.13173#page=2) |
| [SUN19-032](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](RESIDUAL_81.md) | Both divisibilities in (ii) hold at 2. Their odd parts and both prime-power refinements remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-034](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | The Hankel determinant and weighted dilation remain distinct targets. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-037](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | Both dilations and prime refinements require proof. The last prime sum has an inconsistent inner index. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-038](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](EARLY_81.md) | Part (ii) as printed fails at n = 3 (remainder 18 modulo 30). The squared variant and part (i) remain separate. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-039](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | The base-2160 weighted, unweighted and divisibility clauses remain unverified in general. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-040](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](EARLY_81.md) | False for the stated integer shifts. For p = 3, n = 20, ℓ = 1, r = −3 the valuation is 9 against a lower bound of 10. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-048](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](RESIDUAL_81.md) | The first polynomial evaluation follows modulo p. Its second digit and the vanishing statements remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-049](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](EARLY_81.md) | Theorem 6.1 and §12 supply the first sum in (i) for p > 5, including the transfer inputs. The other sum and (ii) remain. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=40) |
| [SUN19-050](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | Weighted sums and divisibility checked on a finite range only. The two quadratic-form tables require independent proofs. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-051](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | Five weighted sums and divisibilities tested on a finite range. The five unweighted tables remain separate. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-052](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](EARLY_81.md) | Both harmonic-square congruences need proofs at the stated precision. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-053](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](EARLY_81.md) | The middle sum in (ii) fails at p = 5 as printed. The six other claims are separate. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-054](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](HEXAGON_00907.md) | Proposed proofs of (i)–(ii), including Mao’s earlier split comparison. Every admissible prime refutes (iii). The proposed replacement is 7p/(6R₇) modulo p². | [Source](https://hexagonmath.org/pdf/2612.00907v1) |
| [SUN19-061](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](MIDDLE_81.md) | Exact reduction of G to two neighboring g values and the first digit of the G-block congruence. Higher precisions and F remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-065](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Domain issue](MIDDLE_81.md) | The last comparison fails at p = 5 under the opening domain (20 versus 0 mod 25). Its adjacent table omits this prime. The listed classes remain separate. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-067](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](MIDDLE_81.md) | Positivity holds at every length by pairing consecutive terms. Integrality and the correction (4.18) require proof. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-069](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](MIDDLE_81.md) | Part (iii) with the printed full second cutoff gives 4 instead of 39 mod 49 at p = 7. The half-cutoff control agrees. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-071](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](COMPUTATION_81.md) | The 3k+1 weight at p=7 gives 238 versus 336 mod 343. The lower precision survives the scan. The other clauses are separate. | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |
| [SUN19-072](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](MIDDLE_81.md) | The two tables and the separate comparison precisions pass the finite scan. Neither an infinite identity nor index symmetry suffices. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-073](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Unresolved in this review](MIDDLE_81.md) | Both unweighted tables and the two weighted comparisons pass the finite scan. The moments remain separate targets. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-074](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](MIDDLE_81.md) | The all-length quotient is a 2-adic unit by the last term and binary carries. Odd-prime integrality and both prime sums remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-075](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](COMPUTATION_81.md) | The two twisted sums at p=7 both give 42 instead of 0 mod 49. Positivity in (ii) follows by pairing. Integrality remains. | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |
| [SUN19-078](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Partial result](MIDDLE_81.md) | For n ≥ 2 the quotient is positive and 2-integral. Odd-prime integrality, dilation and the fifth-power refinement remain. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-080](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](R5_SUPERCONGRUENCES.md) | XV, Theorems A–C. The split second digit is obtained by the level-six lift and norm. All-size and other prime assertions are covered by A and B. Stienstra and Vlasenko for formal-group and lift inputs; the complete argument awaits independent review. | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |
| [SUN19-081](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](R5_SUPERCONGRUENCES.md) | XV, Theorem D. Part (i) has earlier coverage. Part (ii) uses a level-nine norm, factorial blocks and a Jacobi sum for the sign. Trure Turing for earlier positivity and parity, C. Krattenthaler for zeros; prime-order proof candidate awaits independent review. | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |
| [SUN19-082](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](SUN82.md) | Proposed proof for all n and all three sequences. Lucas polynomial comparisons and a Coleman dilogarithm identity give two base sums. Jacobsthal and induction on half-blocks transfer both precisions. | [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) |
| [SUN19-085](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The marked three-torsion point fixes the square-root sign in both families, including the two nonprincipal forms. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-086](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | CM by the order of discriminant −20 gives the Fibonacci cancellation, Lucas sign and weighted moment. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-087](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The degree-two quotient gives the two split classes for the twelfth-index Fibonacci and Lucas sums. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-088](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The order of conductor five and quartic reciprocity fix the nonprincipal sign and the two moments. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-089](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The two Pell arguments have j = 8000. The mixed class gives all three weighted p³ identities. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-090](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | CM by the order of discriminant −24 gives both Pell sums in all specified residue classes. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-091](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The reciprocal two-isogeny gives both split forms for discriminant −88 and the inert zeros. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-092](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The order of discriminant −52 gives the stated principal and inert branches. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-093](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The discriminant −232 class polynomial and the two-isogeny give both split forms and the inert zeros. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-094](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The degree-37 CM certificate gives the stated principal and inert branches. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-095](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The conductor-three order in Q(√−2) and the two-isogeny account for the change of sign. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-096](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The rational j = −3375 model gives the two moments and the stronger cancellation at split primes. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-097](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Proposed proof](LUCAS_81.md) | The j = 16581375 twists give the split moments. The exceptional inert prime 19 is evaluated directly. | [Source](https://hexagonmath.org/2612.00906v1) |
| [SUN19-098](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](LUCAS_81.md) | Part (i) fails at p = 5. The coefficients are proposed to be −4/7 and 16. A proof is proposed for all other clauses, including (ii). | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |
| [SUN19-100](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) | [Counterexample to a clause](LUCAS_81.md) | The weighted Delannoy clause (128k+53) fails for p = 5 modulo 125. The other clauses remain separate. | [Source](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) |

### Other source entries

| Original statement | Argument or check | Scope | Reference |
| --- | --- | --- | --- |
| [AT-005](https://arxiv.org/abs/2608.13192v1) | [Proposed proof](GAUSS_85.md) | XIII, C. Both midpoint classes at precision p³, for p > 3. Sun reports prior p² coverage. Watson and Whipple sums supply the extra digit. | [Source](https://arxiv.org/abs/2608.13192v1) |
| [AT-028](https://arxiv.org/abs/1803.10051v7) | [Counterexample to a clause](TOWERS_81.md) | 4.17(ii) at p=47 gives 81733 for the scaled sextic sum and 64061 for every other term modulo 103823. Theorem 26.1 covers (i). | [Source](https://arxiv.org/pdf/1803.10051v7#page=21) |
| [AT-031](https://arxiv.org/abs/1803.10051v7) | [Proposed proof](GAUSS_85.md) | XIII, E–F. The four inert terms modulo p³, including the correction at the double zero for the unweighted W sum. The chain excludes 2, 3 and 11. Sun–Ye and MS 26.1 cover (i). Theorem F uses the regular crystalline comparison and the polynomial identities in MS §26. | [Source](https://hexagonmath.org/2612.08173v1) |
| [AT-032](https://arxiv.org/abs/1803.10051v7) | [Counterexample to a clause](TOWERS_81.md) | Known discrepancy reconfirmed. The first comparison of 4.21(ii) at p=23 gives 4761 versus 1058 modulo 12167 after cancelling 23. | [Source](https://arxiv.org/pdf/1803.10051v7#page=22) |
| [AT-040](https://arxiv.org/abs/1803.10051v7) | [Proposed proof](GAUSS_85.md) | XIII, D. All nine displays covered together. The seven new reductions use two adjacent sextic blocks and ten direct exceptions. Guo then Mao for display 1. MS 27.1 for display 2. The remaining seven use MS 28.1 at lengths 1 and 2 with its comparison inputs. | [Source](https://hexagonmath.org/2612.08173v1) |
| [AT-058](https://arxiv.org/abs/2005.02081v2) | [Proposed proof](GAUSS_85.md) | XIII, A. All three signatures, every odd prime and all positive multipliers and depths. Earlier special case in Z.-H. Sun, Lemma 5.1. Includes a separate ternary proof. | [Source](https://arxiv.org/abs/2005.02081v2) |
| [AT-059](https://arxiv.org/abs/2005.02081v2) | [Proposed proof](GAUSS_85.md) | XIII, B. All three inert cases, odd multipliers and every depth r ≥ 2 at precision 2r − 1. A centered transfer with a separate argument at 3. | [Source](https://hexagonmath.org/2612.03997v1) |
| [AT-060](https://arxiv.org/abs/2005.02081v2) | [Proposed proof](G_81.md) | A quadratic substitution, Gross–Koblitz and the Hasse invariant give all three split recurrences for every odd multiplier and depth r ≥ 2. | [Source](https://hexagonmath.org/2612.03997v1) |
| [AT-116](https://arxiv.org/abs/2007.12042v4) | [Proposed proof](R24_81.md) | A degree-three elliptic cover and Cartier calculation give 72T/R24 = 5, −5, −77, 77 in the four inert classes. Theorem 14.6 then gives both sums. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=118) |
| [AT-172](https://arxiv.org/abs/2111.04538v2) | [Proposed proof](MOMENTS_81.md) | The weighted base-216 row and the product identity yield both moments in the split and inert classes. | [Source](https://hexagonmath.org/2612.08173v1) |
| [AT-249](https://doi.org/10.3934/math.2022153) | [Proposed proof](R24_81.md) | Same pair as 2.28 in reversed order. The explicit R24 coefficient completes the common inert vector of Theorem 14.6, including p=23. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=118) |
| [AT-252](https://doi.org/10.3934/math.2022153) | [Proposed proof](MOMENTS_81.md) | Both cubic bases, the three weights, all split precisions and the inert table. The second derivative comparison needs independent review. | [Source](https://hexagonmath.org/2612.08173v1) |
| [AT-298](https://arxiv.org/pdf/2007.12042v4#page=19) | [Proposed proof](MOMENTS_81.md) | Reduction of the journal formulas to the earlier moduli, with the same second derivative comparison at inert primes. | [Source](https://hexagonmath.org/2612.08173v1) |
| [AT-302](https://arxiv.org/pdf/2007.12042v4#page=26) | [Proposed proof](MOMENTS_81.md) | The sextic moment identity gives the split reciprocal and inert product. Direct evaluation treats 7. The later edition asks for more. | [Source](https://hexagonmath.org/2612.08173v1) |
| [DUAL-02](https://arxiv.org/abs/1512.00712v5) | [Unresolved in this review](DUAL_81.md) | Reflection leaves the two quadratic forms, the vanishing classes and the weighted sum at full precision unresolved. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-03](https://arxiv.org/abs/1512.00712v5) | [Unresolved in this review](DUAL_81.md) | The mixed product and the 64k+23 moment still require the second digit. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-04](https://arxiv.org/abs/1512.00712v5) | [Partial result](DUAL_81.md) | First digit of the unweighted formula in both classes. Its stronger precisions, weighted sum and integral quotient remain. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-05](https://arxiv.org/abs/1512.00712v5) | [Proposed proof](DUAL_81.md) | A finite binomial reversal and a cubic Jacobi sum give both evaluations, including the split second digit. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-06](https://arxiv.org/abs/1512.00712v5) | [Partial result](DUAL_81.md) | The first two vanishing statements for primes 3 mod 4 follow from Vandermonde and finite differences. Bases −8 and 32 remain. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-07](https://arxiv.org/abs/1512.00712v5) | [Proposed proof](TRANSFORMS_85.md) | XIV, B. All seven formulas. The two unweighted squares coincide with the first truncation of Sun 2019 No. 18. Theorem A, a first-moment telescope and a Catalan endpoint correction. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-08](https://arxiv.org/abs/1512.00712v5) | [Unresolved in this review](DUAL_81.md) | The degree-two generating function identifies the transform. The squared CM values and the 48n+25 weight remain. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-09](https://arxiv.org/abs/1512.00712v5) | [Unresolved in this review](DUAL_81.md) | The linear transform is explicit. All required vanishing classes and the weighted evaluation still need proof. | [Source](https://arxiv.org/abs/1512.00712v5) |
| [DUAL-13](https://arxiv.org/abs/1512.00712v5) | [Proposed proof](DUAL_81.md) | All eight formulas. The exact endpoint identities extend to arbitrary length. The prime-length result extends to p-adic parameters with x(1+x) a unit. | [Source](https://arxiv.org/abs/2506.18287) |
| [EXT-R26-21](https://arxiv.org/abs/1504.01028) | [Partial result](../tools/partial_review/README.md) | CUDA run. SW-unit remains partial. No zero among 332,383 eligible primes through 10,000,000. The uniform assertion is open. MS (29.5). Exact GPU residues with 92 independent CPU comparisons. | [Source](https://hexagonmath.org/2612.08173v1) |
| [EXT-R26-23](https://arxiv.org/abs/2206.11779v1) | [Partial result](RESIDUAL_81.md) | MS §§19.9–19.16 give finite exclusions and a bound on the number of exceptions. A uniform exclusion in the remaining sectors is missing. | [Source](https://hexagonmath.org/2612.08173v1) |
| [EXT-R26-24](https://hexagonmath.org/2612.08046v1) | [Partial result](RESIDUAL_81.md) | Further joint work on the Almkvist–Zudilin equality gives a finite exclusion through 10^(20,000,000) and a logarithmic-in-log count. Universal uniqueness remains open. Revised ternary equality manuscript, Theorem C.10. No assertion of a published upgrade. | [Source](https://hexagonmath.org/2612.08173v1) |

### Additional coverage outside the 81

| Original statement | Argument or check | Scope | Reference |
| --- | --- | --- | --- |
| [AT-250](https://doi.org/10.3934/math.2022153) | [Proposed proof](R24_81.md) | The R24 table and all three reciprocal weights follow from Cartier, the mixed CM row and endpoint terms, including the journal third digits. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=118) |
| [AT-296](https://arxiv.org/pdf/2007.12042v4#page=18) | [Proposed proof](R24_81.md) | The Cartier calculation supplies all eight table entries. Base-216 transfer and the boundary identities give the split evaluations and inert relations. | [Source](https://hexagonmath.org/pdf/2612.08173v1#page=118) |

## Reproduction

Use Python 3.10 or later and SymPy with assertions enabled. Run from the repository root. The two portable GPU driver modes below check CPU samples only. The [CUDA instructions and receipts](COMPUTATION_81.md#reproduction) describe the hardware runs separately. Algebraic certificates, numerical checks and a verification of all theoretical arguments are different levels of evidence.

~~~sh
python3 tools/render_readme.py --check
python3 tools/audit_catalog.py
python3 tools/check_early81.py
python3 tools/check_sun82.py
python3 tools/check_middle_81.py
python3 tools/check_hankel_81.py
python3 tools/check_remaining_81.py
python3 tools/check_frontier_81.py
python3 tools/check_jets_81.py
python3 tools/lucas81_cm.py
python3 tools/lucas81_residues.py
python3 tools/verify_towers_81.py
python3 tools/verify_r24_81.py
python3 tools/g81.py
python3 tools/scan_trinomial_81.py
python3 tools/sw_unit_81.py
python3 tools/check_00907.py
python3 tools/periods82.py
python3 tools/check_quartic82.py
python3 tools/check_catalan82.py
python3 tools/check_sun82extra.py
python3 tools/check_towers82.py
python3 tools/check_harmonic54.py
python3 tools/check_sun27_82.py
python3 tools/check_base48.py
~~~

The earlier public-source matrix and proposal-group CSV are preserved as the baseline. Use the review CSV for the latest disposition of these IDs. AI-assisted research and code were used in this review. The notes record proposals, without a claim of formal verification, independent peer review or first publication.
