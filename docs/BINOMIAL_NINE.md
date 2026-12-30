# Nine binomial manuscripts

Santiago Pineda Montoya and Vedran Menđušić · 29 December 2026

[Current balance](../README.md#strict-balance-for-the-453-source-records) · [Manuscript links and file hashes](../catalog/binomial_nine_preprints.csv) · [Source crosswalk](../catalog/binomial_nine_links.csv)

| Paper | Source or starting point | Scope | Limits and earlier contributions |
| --- | --- | --- | --- |
| N19 | [Zhi-Hong Sun, Conjecture 4.28](https://arxiv.org/abs/1803.10051v7) | Theorems A and B cover all seven comparisons modulo p² and the associated trace evaluations. Two more parameters and a split-prime correction modulo p⁴ are included. | The two extra parameters and individual evaluations are not additional entries. Previous results include the split values for −15 and 66. |
| N11 | [Extension of §25 of the earlier joint paper](https://hexagonmath.org/2612.08173v1) | Classification for every odd prime, including zero and nonzero limits, divergence and cluster points. | The earlier computation went through 500,000. Young’s evaluation of the periodic quotient is credited. |
| N7 | [Zhi-Hong Sun, Conjecture 2.13 (2021)](https://arxiv.org/abs/2111.04538v2) | Theorem A treats the two inert moments modulo p² for p > 5, p ≠ 11. Corollary B gives the split formulas modulo p³ with the quadratic correction −199p in place of −199p². | The printed split quadratic formula fails. Earlier work of Sun and Sun–Ye supplies the split inputs. AT-101 concerns different weights. |
| N21 | [Refinement of the earlier uniform limits paper](https://hexagonmath.org/2612.10767v1) | Uniform precision for squared binomial coefficients at every height and every nonnegative exponent, including both classical Apéry sequences. | Theorem A covers p ≥ 5, with a one-digit allowance at 5. Existence of the limit was already known. |
| N16 | [Guo, Conjecture 4.2](https://arxiv.org/abs/1201.0617v3) | Coefficientwise divisibility and parity for signed multinomial sums. | Kang’s binary case is credited. The specialization to fourth powers overlaps earlier work connected to SUN19-049. No new count for that entry. |
| N4 | [Mao and Xiao, question on p. 3177](https://doi.org/10.2298/FIL2609169M) | Strict modulus inequality and Hurwitz stability after removing the simple zero at zero, for two transformed families with arbitrary positive gaps. | The finite sign certificate is part of this computer-assisted proof. The original untransformed families are excluded. |
| N10 | [Zhi-Wei Sun, last prediction in Remark 1.1](https://arxiv.org/abs/1112.1034v11) | Odd constants for positive weights, the correction at the cutoff and deformed reciprocal moments. | SUN19-057 spans additional identities and remains partial. The −8 inner weight in SUN19-061 is a different problem. |
| N18 | [Extension of the earlier interpolation paper](https://hexagonmath.org/2612.09697v1) | Exact polynomial interpolation remainder at every cutoff and sharp coefficient precision at prime powers for p ≥ 5. | The specializations at 2 and 3 appeared earlier. SUN19-006 is already counted. |
| N8 | [Kimoto and Wakayama, Conjecture 3.6](https://doi.org/10.4171/AIHPD/129) | Positive families under valuation conditions and two exact classifications of failures at p = 3. | The unrestricted assertion has counterexamples. The general high-valuation problem is still open. The periodicity argument uses a finite census. |

## Counting rules

The [ledger](../catalog/effective_status_binomial_nine.csv) preserves every ID and the order of the [preceding 453 records](../catalog/effective_status_hypergeom_dec29.csv). The column `pre_nine_status` preserves the previous classification. Only AT-039 changes strict status. AT-155 keeps the discrepancy recorded against the source as printed. N7 concerns positive powers of the index, whereas AT-101 uses reciprocal weights.

The alternative column `intended_status` retains the preceding convention for Liu 6.1-B (AT-007). If its omitted modulus is read as p³, one partial record moves to earlier combined coverage. This changes 151 to 152 and 61 to 60. The corrected split formula in AT-155 remains separate from that convention.

N8 supersedes its shorter draft. The N4 and N8 finite certificates contribute to their proofs. N19 also uses finite evaluations at exceptional primes. The other numerical checks test the formulas on finite ranges. Public deposit and computational checks do not establish independent review or priority.
