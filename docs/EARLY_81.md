# Sun 2019, twenty entries through No. 54

**Subsequent results.** See [No. 15](MORE_SUN.md), [No. 17](BASE48.md), [No. 54(i)–(ii)](HARMONIC_54.md) and [the universal correction of 54(iii)](HEXAGON_00907.md). The following table is the previous review.

This review uses [the 2019 journal record](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) and [the author's text](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). The comparison covers the register, related preprints on arXiv and HexagonMath, and the formulas themselves. “Unresolved” records a gap in this review. It makes no claim of absolute priority or nonexistence of a proof. A counterexample to one clause disproves a conjunction but leaves its other clauses to be assessed on their own.

## Clause register

| Number | Assessment | Scope and remaining question |
|---|---|---|
| [6](SUN2019.md#sun19-006) | [Partial](RESIDUAL_81.md) | First digit of the base-2 and base-4 identities. Higher digits and the middle sum remain. |
| [13](SUN2019.md#sun19-013) | Unresolved | The normalized cubic multinomial quotient and affine law remain unverified. |
| [15](SUN2019.md#sun19-015) | [Partial](SUN15III.md) | Proposed proof of both claims of (iii) for all three bases. Parts (i), (ii) and (iv) remain separate. |
| [17](SUN2019.md#sun19-017) | Unresolved | The base-48 prime, reciprocal and affine statements require separate proofs. |
| [18](SUN2019.md#sun19-018) | [Partial](RESIDUAL_81.md) | A Lucas block argument gives the first digit of both numerators for every n. The required precision is 2+2vₚ(n). |
| [30](SUN2019.md#sun19-030) | [Partial](RESIDUAL_81.md) | The full power of 2 in the last divisibility follows termwise. Odd primes and the two normalized cutoffs remain. |
| [31](SUN2019.md#sun19-031) | Partial | The base −256 and 4096 refinements and normalized all-n quotients are not covered by the lower precision result. |
| [32](SUN2019.md#sun19-032) | [Partial](RESIDUAL_81.md) | Both divisibilities in (ii) hold at 2. Their odd parts and both prime-power refinements remain. |
| [34](SUN2019.md#sun19-034) | Unresolved | The Hankel determinant and weighted dilation remain distinct targets. |
| [37](SUN2019.md#sun19-037) | Unresolved | Both dilations and prime refinements require proof. The last prime sum has an inconsistent inner index. |
| [38](SUN2019.md#sun19-038) | Refuted | Part (ii) as printed fails at n = 3 (remainder 18 modulo 30). The squared variant and part (i) remain separate. |
| [39](SUN2019.md#sun19-039) | Unresolved | The base-2160 weighted, unweighted and divisibility clauses remain unverified in general. |
| [40](SUN2019.md#sun19-040) | Refuted | False for the stated integer shifts. For p = 3, n = 20, ℓ = 1, r = −3 the valuation is 9 against a lower bound of 10. |
| [48](SUN2019.md#sun19-048) | [Partial](RESIDUAL_81.md) | The first polynomial evaluation follows modulo p. Its second digit and the vanishing statements remain. |
| [49](SUN2019.md#sun19-049) | Partial | Theorem 6.1 and §12 supply the first sum in (i) for p > 5, including the transfer inputs. The other sum and (ii) remain. |
| [50](SUN2019.md#sun19-050) | Unresolved | Weighted sums and divisibility checked on a finite range only. The two quadratic-form tables require independent proofs. |
| [51](SUN2019.md#sun19-051) | Unresolved | Five weighted sums and divisibilities tested on a finite range. The five unweighted tables remain separate. |
| [52](SUN2019.md#sun19-052) | Unresolved | Both harmonic-square congruences need proofs at the stated precision. |
| [53](SUN2019.md#sun19-053) | Unresolved | Previous witness withdrawn; see the corrected transcription below. |
| [54](SUN2019.md#sun19-054) | Refuted | Part (iii) fails at p = 5, with 130 ≡ 5 mod 25. Parts (i) and (ii) are separate. |

## 15 · All three bases

A [proposed proof of both assertions in (iii)](SUN15III.md) covers every stated prime, length and base. The inverse-square half sum (i), the comparison modulo $p^3$ in (ii) and the Catalan cube in (iv) remain separate.

## 31 · Precision

J. Guillera and W. Zudilin proved the half cutoff modulo $p^5$, as recorded by [G.-S. Mao, p. 2, just before Theorem 1.1](https://arxiv.org/pdf/1909.13173#page=2). Mao supplies both cutoffs at $r=1$ and extends to powers. Indeed $(1/2)_k/k!=\binom{2k}k/4^k$, so the fifth power times $(-4)^k$ gives precisely the base $-256$. At the first height the discarded tail is a multiple of $p^5$ term by term. The two $p^5 B_{p-3}$ coefficients at the next precision in 31(ii) are different.

## 38 · Missing squares

In [38(ii), p. 34](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences), write $b_i=\binom{2i}i$. The inner expression as transcribed is $\sum_{j=0}^k5^j b_j b_{k-j}/\binom kj$. For $k=0,1,2$ this gives $1,12,166$. At $n=3$ the total is

$$
5\cdot576^2 + 33\cdot576\cdot2\cdot12 + 61\cdot6\cdot166
=2175828\equiv18\pmod{30}.
$$

The divisor required is $3\binom52=30$. Squaring both inner central binomials instead gives $2928480$, divisible by 30. This is a control for a possible typographical issue. It proves nothing about all lengths for the altered formula.

## 40 · Integer shifts

Take $p=3,n=20,\ell=1,r=-3$ in [40, p. 36](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). The condition on $n$ holds. The sum is

$$
\sum_{j=0}^6(-1)^j\binom{20}{3j}(j+1)
=1-2280+116280-671840+629850-93024+1330=-19683=-3^9.
$$

The right side is $\lfloor(20-3-1)/2\rfloor+v_3\binom91=8+2=10$. No extension of binomial coefficients to negative upper arguments is involved. Changing $r$ by $p$ preserves the residue class but changes the weight. Restricting $0\le r<p$ would be a different problem. The weaker estimate attributed to Wan in Remark 40 survives this test.

There is also an infinite family. For $p=2,\ell=1,r=-1$ and $n\equiv2\pmod 8$, $n\ge10$, the sum over odd $k$ equals $-2^{n-3}(n+2)$ by the odd binomial sum and its derivative at 1. Its valuation is $n-1$, while the proposed bound is $n-3+v_2(n-2)\ge n$.

## 49 · The fourth Franel sum

For $p>5$, [S. Pineda Montoya and V. Menđušić, Theorem 6.1](https://hexagonmath.org/pdf/2612.08173v1#page=40) identifies $\sum_{k<p}S_k(1)$ modulo $p^3$ with $(p/3)\sum_{k<p}\binom{2k}k^2\binom{3k}k(-27)^{-k}$. Use the row $b=-27$ in [§12.1](https://hexagonmath.org/pdf/2612.08173v1#page=105), with the transfer inputs specified there. On the inert side [§12.3](https://hexagonmath.org/pdf/2612.08173v1#page=107) gives zero modulo $p^2$. On the split side (M5) gives the second sum as $\delta(4ax^2-2p)$ modulo $p^2$, where $p=ax^2+(15/a)y^2$ and $a=1,3$. For $a=1$ we have $(p/3)=1$ and for $a=3$ we have $(p/3)=-1$. Thus $\delta=(p/3)$ cancels the prefactor. This accounts for the two values in [49(i)](SUN2019.md#sun19-049). It is a consequence of the cited proposal and its inputs.

## 53 · Reciprocal harmonic sum

In [53(ii), middle formula, p. 48](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) the numerator is $3H_k-1/k$. At $p=5$ the left side is $3631/3024$ and the right side is $-61/6$. Their difference is $34375/3024$, of valuation 5 at 5, above the required 3. The former calculation used a different numerator and is withdrawn. See the [recovery audit](RECOVERY_44.md#sun19-053).

## 54 · A lost digit

The prime $p=5$ satisfies $p>3$ and $p\equiv5\pmod7$ in [54(iii)](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). The three terms give $0+8/2+216(7/12)=130\equiv5\pmod{25}$. It does vanish modulo 5.

## Reproduction

Run **python3 tools/check_early81.py** from the repository root. The [standard-library script](../tools/check_early81.py) reproduces the witnesses and the corrected reading of No. 53. It checks both parts of 15(iii) at all three bases through lengths 6561, 2401, 121, 361, 529 and 961 for primes 3, 7, 11, 19, 23 and 31 respectively, testing the power formula at each eligible even exponent. For 50–51 it checks the seven divisibilities through 100 and the weighted prime congruences for eligible odd primes through 37. No unweighted quadratic-form table is inferred from those tests.
