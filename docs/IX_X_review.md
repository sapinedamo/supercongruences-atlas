# Modular and Cartier review of the eight additional families

The eight families below have full proof candidates in the stated versions. This is an audit of the arguments and their dependencies. It establishes no claim of bibliographic priority or peer review.

| Catalogue entries | Question | Proposed proof | Boundary and earlier results |
|---|---|---|---|
| AT-116, AT-249 | Sun 2020 2.28 and AIMS 5.28 | IX A, §§3–6 | Cartier traces at inert primes. The pole calculation applies from 13, including 13 itself. The quadratic boundary identity independently recovers the two unweighted residues. |
| AT-172 | Sun 2021 2.30 | IX B and C | Cubic second and third moments at split and inert primes, including direct verification at 5 through 23. |
| AT-173 | Sun 2021 2.31 | IX B and C | Quartic second and third moments. Prior split reductions and Guo–Zudilin's linear weight are credited. |
| AT-251, AT-297 | AIMS 5.30 and Sun 2020 2.30 | IX B–D | All reciprocal weights and all eight residue classes. AIMS 5.29 and Sun 2020 2.29 are covered separately, outside the eight. |
| AT-094, AT-227 | Sun 2020 2.6 and AIMS 5.6 | X C | At 648 Sun already supplies the inert inputs and two-digit versions. Retaining the final term changes C by minus p squared and D by minus p. The split third digit also follows from Sun's product and linear weights. |
| AT-244 | AIMS 5.23 | X C | Journal coefficients at −3969. The earlier erroneous 2.23 is excluded. |
| AT-245 | AIMS 5.24 | X C | Journal coefficients at −3375 with the common character. The earlier erroneous 2.24 is excluded. |
| AT-252, AT-298 | AIMS 5.31 and Sun 2020 2.31 | X B | Exact modular equation for the two cubic parameters, degree-five isogeny and level-three involution. Direct calculation for all primes 7 through 47. |

## Details of the comparison

- IX uses principal parts of orders at most twelve, with odd primitive denominators through eleven. Tracing the regular forms gives both signs. The local Fricke parameter exchanges the poles correctly, and the quotient is evaluated at the ordinary generic point before Laurent expansion. At split primes both displayed Hecke branches have unit leading coefficient after division by the root variable to the power p. The determinant and eigenvalue columns were transposed in two rows of the earlier display and are corrected.
- X §4 computes the derivative at discriminant −15 directly. The polynomial of bidegree (6,6) has a pole divisor of degree at most 72 after pullback to the curve of level 30. Its cusp expansion vanishes through degree 72. The norm of the derivative with respect to the second variable is −2^30·3^10·5·7^2. The resulting constants 4/15 and 4/33 follow without comparison at infinitely many primes.
- X §5 gives a second proof of the inert moment inputs at discriminant −7. A level-seven Fricke involution and the Legendre source compare the three signatures at a common j-invariant. The argument uses the modular quotient of [the joint preprint](https://hexagonmath.org/pdf/2612.08173v1), §4 and Lemma 4.2. It does not require a transfer-to-crystalline normalization. The extra finite evaluations for 13, 17 and 19 agree with the displayed formulas. The split moment inputs come directly from Sun and Ye and Sun.
- The product involving C in X A is [Sun's Corollaries 2.2–2.4](https://arxiv.org/html/2611.16834v2). The product involving V follows by combining this with [Sun's Theorem 5.1](https://arxiv.org/abs/2210.17255v4). The combined derivation and subsequent coefficient evaluations should be distinguished from priority for either identity.
- The common source at discriminant −15 still uses the binomial evaluation in [the joint preprint](https://hexagonmath.org/pdf/2612.08173v1), p. 121. The simple pole and the parity calculation are made explicit. The comparisons at ordinary primes use [Beukers, Proposition 5.1 and proof of Theorem 1.22](https://arxiv.org/abs/2403.03301).
- The file check_cm15.py reproduces the exact modular equation and the discriminant −7 derivative data. Direct checks of the displayed exceptional cases are in check_cubic_pair.py, check_00907.py and the quartic scripts. Finite tests serve only as checks outside the enumerated boundary cases.
