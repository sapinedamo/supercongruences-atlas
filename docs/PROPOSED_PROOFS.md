# Scope and checks for 17 proposed proofs

[Programme](../README.md#programme-scope) · [Group register](../catalog/proposal_groups.csv) · [Preprint concordance](TRUNCATED_PERIODS.md) · [Arithmetic checks](#finite-checks)

**13 groups** have arguments in S. Pineda Montoya and V. Menđušić, [*Supercongruences for Apéry-like sequences and truncated periods*](https://hexagonmath.org/2612.08173v1) (MS). **Four groups** have derivations in the [Atlas](RECIPROCAL_SUMS.md) using moments from MS. Two of the latter appear in two editions. These 17 groups therefore correspond to 19 source entries.

A proposed proof identifies an argument and its scope. The [priority review of 90 other groups](PRIORITY_90.md) has a different purpose. Its 218 comparisons do not cover the 17 groups here. This review checks how the statements match, identifies the mathematical inputs and supplies finite tests. It does not establish an order of discovery for the proofs or certify the entire chain of arguments.

## Cubic moments

[Z.-H. Sun, 2021, v2](https://arxiv.org/abs/2111.04538v2) gives the six targets for [MS, Theorem 12.1](https://hexagonmath.org/pdf/2612.08173v1#page=105). For the quadratic and cubic moments the precision is $p^3$ at split primes and $p^2$ at inert primes. The affine sum in 2.14 has its own range and precision. In the table, a check is one comparison with the stated residue or denominator, through 499.

| Source | Group | Base | Domain and scope | Checks |
| --- | --- | ---: | --- | ---: |
| 2.14 | [AT-156](TRUNCATED_PERIODS.md#at-156) | 1458 | Two moments for $p>5$ and the affine sum (M6) modulo $p^4$ for $p>3$ | 277 |
| 2.18 | [AT-160](TRUNCATED_PERIODS.md#at-160) | 8 | Odd $p$ other than 5 | 186 |
| 2.25 | [AT-167](TRUNCATED_PERIODS.md#at-167) | 64 | $p\ne 2,3,11$. The sextic sums on the [following page](https://arxiv.org/pdf/2111.04538v2#page=17) are 2.26 | 184 |
| 2.32 | [AT-174](TRUNCATED_PERIODS.md#at-174) | −27 | $p>5$, with the character $(p/3)$ in the inert classes | 184 |
| 2.35 | [AT-177](TRUNCATED_PERIODS.md#at-177) | −8640 | $p>5$. Use the two split forms according to $p$ modulo 15 | 184 |
| 2.36 | [AT-309](TRUNCATED_PERIODS.md#at-309) | −1728 | $p\ne 2,3,17$ | 184 |
| [2015, 6.9](https://arxiv.org/pdf/1302.1715v8#page=16) | [EXT-R26-09](TRUNCATED_PERIODS.md#ext-r26-09) | 1458 | Unweighted sum modulo $p^3$ for $p\equiv5\bmod 6$ | 48 |

The last row uses [MS, Corollary 28.4](https://hexagonmath.org/pdf/2612.08173v1#page=233). For $p>7$ the inert comparison sends the first basis vector into the line spanned by $J$. Its first coordinate vanishes because $2[J]_0=2(-1/15)^2-(2/25)/9=0$. Formula (M3) gives the third digit. The direct sum at 5 is zero modulo 125. This deduction uses the cubic comparison even though the corollary is in the sextic section.

## Sextic sums

[Z.-H. Sun, 2015, v8](https://arxiv.org/pdf/1302.1715v8#page=16) and [Z.-W. Sun, 2011, v59, pp. 9–11](https://arxiv.org/pdf/0911.5665v59#page=9) use different numbering. Row numbers below refer to [MS, §28.1](https://hexagonmath.org/pdf/2612.08173v1#page=229). Theorem 28.1 at $n=1$ gives the weighted sum modulo $p^3$. [Corollary 28.3](https://hexagonmath.org/pdf/2612.08173v1#page=233) gives the unweighted sum modulo $p^2$, strengthened to $p^3$ in the split case. Theorem 28.5 gives the reduced denominator for all $n\ge2$.

| Source | Group | Row | Clauses checked | Checks |
| --- | --- | ---: | --- | ---: |
| 6.11 | [EXT-R26-11](TRUNCATED_PERIODS.md#ext-r26-11) | 1–6 | Six weighted sums for $p>5$, excluding 17 in row 2 and 11 in row 4 | 550 |
| A9 | [EXT-R26-12](TRUNCATED_PERIODS.md#ext-r26-12) | 8 | Weighted and unweighted sums for $p>3$, denominator | 683 |
| A10 | [EXT-R26-13](TRUNCATED_PERIODS.md#ext-r26-13) | 9 | Unweighted sum for $p>5$, denominator | 589 |
| Remark after A10 | [EXT-R26-16](TRUNCATED_PERIODS.md#ext-r26-16) | 9 | Weighted sum for $p>5$ | 92 |
| A11 | [EXT-R26-14](TRUNCATED_PERIODS.md#ext-r26-14) | 10 | Both sums for $p>5$ except 11, denominator | 679 |
| A12 | [EXT-R26-15](TRUNCATED_PERIODS.md#ext-r26-15) | 11 | Both sums for $p>5$ except 23 and 29, denominator | 677 |

For A9–A12 omit $p=q$ only in the unweighted test, where $q=19,43,67,163$ respectively. The two cases of the source require a nonzero Legendre symbol. In the denominator test the expected value is 3 precisely when $2n+1$ is a power of 3, and 1 otherwise. For earlier unweighted split evaluations see [Sun and Ye, Theorems 1.19–1.22](https://arxiv.org/abs/2408.09776v4).

**Attribution for the remark.** [W. Zudilin, *Ramanujan-type supercongruences*, (21), p. 7](https://arxiv.org/pdf/0805.2788#page=7) conjectured this weighted congruence. The [preprint](https://arxiv.org/abs/0805.2788) first appeared on 19 May 2008. We checked (21) in v3 of 14 October 2008. [Sun, p. 10](https://arxiv.org/pdf/0911.5665v59#page=10) credits Zudilin. The factorial factor satisfies

$$
\frac{(1/2)_k(1/6)_k(5/6)_k}{(k!)^3}=\frac{(6k)!}{1728^k(3k)!(k!)^3}.
$$

Both sides start at 1 and have equal successive ratios. Multiplication by $(-1)^k/80^{3k}$ gives the base $(-960)^3$ of row 9 with weight $5418k+263$. The remark and A10 use the same base and different assertions. The register counts the remark once and identifies it as such.

## Reciprocal sums

The [Atlas derivations](RECIPROCAL_SUMS.md) treat reciprocal weights using MS §12.1, (M4), (M5) and §12.5. The [2020 preprint](https://arxiv.org/abs/2007.12042v4) and [2022 journal article](https://doi.org/10.3934/math.2022153) use different labels. The precision and normalization for base 8 also differ.

| Group | Second entry | Source numbers | Base | Checks |
| --- | --- | --- | ---: | ---: |
| [AT-102](PRIORITY.md#at-102) | [AT-235](PRIORITY.md#at-235) | 2.14 and 5.14 | 1458 | 279 |
| [AT-106](PRIORITY.md#at-106) | [AT-239](PRIORITY.md#at-239) | 2.18 and 5.18 | 8 | 466 |
| [AT-259](PRIORITY.md#at-259) | — | 5.38 | −8640 | 227 |
| [AT-260](PRIORITY.md#at-260) | — | 5.39 | −1728 | 221 |

The [polynomial calculation](RECIPROCAL_SUMS.md#deriving-the-product-congruence) derives the product identity for $p>3$ from the recurrence, retaining the last coefficient of the truncated differential equation. The inert constants $11/2$ and $83/34$ then use the moment inputs. The four deductions belong to the Atlas. A reference to MS credits the inputs.

## Transfer and comparison

A citation alone gives no reason to classify a proposal separately. The preprint explicitly states which inputs it assumes in Theorems 12.1 and 28.1 and Corollary 28.4. Here are the relevant checks and the boundaries of this review.

- **Regular parameters.** [Reference 16, Lemma 6.1, p. 26](https://hexagonmath.org/pdf/2612.00906v1#page=26) gives the Gram identity and the eigenvalue restriction for a row with vanishing third coordinate and nonzero second coordinate. The mixed row $(-\ell,1/2,0)$ in MS §12.3 has this form. [Lemma 6.4, p. 32](https://hexagonmath.org/pdf/2612.00906v1#page=32) compares the transfer projectively away from the excluded discs. In the cubic table the primes dividing $b(b-108)$ above 7 are 11 for base 64 and 17 for base −1728. Both are excluded by the source.
- **Precision of (M3).** [Reference 17, Lemma 6.1, p. 22](https://hexagonmath.org/pdf/2612.00907v1#page=22) states the closed first column modulo $p^2$. MS §12.3 supplies the further digit. Before transport the row has orders at least $(0,1,2)$ with first entry $S_j$ modulo $p^3$. In column zero the linear Taylor term uses only the last coordinate. The quadratic term has zero in row zero because $C_{00}=(C^2)_{00}=(\theta C)_{00}=0$ for the companion matrix. Their orders are therefore at least 3. Higher terms have order at least $m-v_p(m!)\ge3$ for $m\ge3$ and $p>7$. This accounts for the extra digit given the transfer estimates.
- **Small and branch primes.** [Reference 16, Lemma A.3, pp. 74–75](https://hexagonmath.org/pdf/2612.00906v1#page=74) explicitly treats signatures 2 and 4 at 5 and 7. MS §28.3 gives a separate argument for signature 6. When $p$ divides $b-1728$, MS §§28.4–28.5 use a separate comparison and residue calculation. The replay checks the original prime sums at those primes in the listed rows. It does not reprove the analytic continuation, the extension to signature 6 or the general endpoint estimate.
- **Scope of verification.** The underlying transfer and crystalline comparison theorems have not been independently reproved here. The arithmetic below tests the source statements. It does not replace the arguments for all primes, heights or endpoints. The separate A26 argument in MS Theorem 28.6 lies outside these 17 groups.

## Finite checks

Run Python 3.10 or later from the repository root.

~~~sh
python3 tools/check_proposals_17.py --limit 499
~~~

The [script](../tools/check_proposals_17.py) uses direct binomial sums, modular arithmetic and integer greatest common divisors. It calls the [reciprocal verifier](../tools/check_reciprocal_sums.py) for the four Atlas proposals. All **5,710 comparisons** passed for the eligible primes through 499 and $2\le n\le499$. The rows above count 1,106 quadratic or cubic moments, 93 affine sums, 48 vanishing sums, 916 weighted sextic sums, 362 unweighted sextic sums, 1,992 denominators and 1,193 reciprocal comparisons. The latter include distinct checks for the two editions at base 8. The coefficient identities and auxiliary product checks are additional consistency tests and do not enter this total.
