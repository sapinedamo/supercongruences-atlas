# Exact arithmetic and edition checks

[Dashboard](../README.md) · [Machine-readable witnesses](../catalog/clause_checks.csv) · [Methods](AUDIT.md)

The 27 cases below are local to a printed version and a specified clause. Nineteen have unequal residues at unit bases with integral sides, five have a negative valuation on the right, and three require separate domain analysis because the prime divides the base. Rows may record a known exception, a typographical error, or a change already made in a later edition. The catalogue makes no claim about who first noticed a discrepancy. A counterexample to one universal clause says nothing about other clauses or an amended formula.

Evaluate a rational congruence by checking whether the valuation of the full difference is at least the requested exponent. The scripts reduce after cancellation. Where a scale is shown, the residues are those of the scaled sides. The original valuations and the stated range determine the conclusion.

## Reproduction

Use Python 3.10 or later with assertions enabled from the repository root. These scripts use the standard library only.

~~~sh
python3 tools/verify_sun2019.py
python3 tools/verify_clauses.py
python3 tools/verify_editions.py
python3 tools/check_lucas.py
python3 tools/check_reciprocal_sums.py --limit 251
python3 tools/check_domb_76.py
python3 tools/check_priority_11.py
python3 tools/check_proposals_17.py --limit 499
python3 tools/render_readme.py --check
python3 tools/audit_catalog.py
~~~

The first three scripts test the witnesses and several exceptional primes. The fourth checks 363 selected branches at primes through 97 for numbers 85–100. In particular the tested branch of number 99 differs from the failed branch below. The fifth checks the [four proposed proofs in the Atlas](RECIPROCAL_SUMS.md) in 667 instances through 251. Passing these finite checks cannot establish a universal statement. The sixth script checks both [Domb sums for No. 76](DOMB_76.md) and their coefficient reversal for all 93 primes from 5 through 499. The seventh checks [the V, G and Q specializations](COMPARISONS_11.md#finite-checks) independently. The eighth checks [all 17 proposals](PROPOSED_PROOFS.md#finite-checks), including the four reciprocal families, through 499. The final two commands verify that the README, the 90 priority decisions and both figures agree with the underlying catalogue.

| Entry | Clause | Input | Left | Right | Modulus |
| --- | --- | --- | --- | --- | --- |
| [AT-014](#at-014) | 4.3, second formula | p=3, m=1, r=2 | 36 | 9 | 81 |
| [AT-032](#at-032) | 4.21(ii) | p=23 | 4761 | 1058 | 12167 |
| [AT-090](#at-090) | 2.2, first sum, p ≡ 2 mod 3 | p=5 | 0 | 17 | 25 |
| [AT-093](#at-093) | 2.5, second sum | p=5, x=1, y=1 | 4 | 24 | 25 |
| [AT-105](#at-105) | 2.17, second sum, p ≡ 1 mod 8 | p=89, x=9, y=2 | 3096 | 7902 | 7921 |
| [AT-109](#at-109) | 2.21, fourth sum | p=5, p ≡ 5 mod 7 | 8 | 18 | 25 |
| [AT-111](#at-111) | 2.23, third sum | p=11, x=2, y=1 | 45 | 39 | 121 |
| [AT-112](#at-112) | 2.24, third sum | p=11, x=2, y=1 | 73 | 9 | 121 |
| [AT-153](#at-153) | 2.11, cubic | p=5 | 19 | 24 | 25 |
| [AT-154](#at-154) | 2.12, quadratic | p=5 | 9 | nonintegral (v_5=-1) | 25 |
| [AT-155](#at-155) | 2.13, quadratic | p=7, x=2, y=1 | 283 | 24 | 343 |
| [AT-159](#at-159) | 2.17, quadratic | p=5 | 9 | nonintegral (v_5=-1) | 25 |
| [AT-161](#at-161) | 2.19, quadratic | p=7 | 48 | 8 | 49 |
| [AT-168](#at-168) | 2.26, quadratic | p=7 | 1 | nonintegral (v_7=-1) | 49 |
| [AT-175](#at-175) | 2.33, quadratic | p=11 | 79 | nonintegral (v_11=-1) | 121 |
| [AT-178](#at-178) | 3.1, cubic | p=3, x=y=1 | 22 | 13 | 27 |
| [AT-184](#at-184) | 3.7, cubic | p=3, x=y=1 | 4 | 13 | 27 |
| [AT-193](#at-193) | 3.16, quadratic, third branch | p=11 | 23 | 46 | 121 |
| [AT-238](#at-238) | 5.17, first sum | p=3, x=1, y=1 | 16 | 25 | 27 |
| [AT-262](#at-262) | 5.41(iii) | p=5, scale=p^43 | 1 | 0 | 5 |
| [AT-301](#at-301) | 2.34(i), first sum | p=101, p ≡ 6 mod 19 | 16 | 78 | 101 |
| [AT-303](#at-303) | 2.36 | p=11, scale=p^54 | 7 | 0 | 11 |
| [AT-310](#at-310) | 2.37, quadratic | p=5 | 4 | nonintegral (v_5=-1) | 25 |
| [SUN19-020](#sun19-020) | 20(ii), last equality | p=11 | 1095 | 236 | 1331 |
| [SUN19-045](#sun19-045) | 45(ii), first sum | p=7 | 21 | 24 | 49 |
| [SUN19-068](#sun19-068) | 68(ii), last sum | p=3 | 8 | 5 | 9 |
| [SUN19-099](#sun19-099) | 99(i), first v sum | p=19 | 317 | 355 | 361 |

### AT-014

[AT-014](PRIORITY.md#at-014) · [Source](https://arxiv.org/abs/1803.10051v7) · [Test](../tools/verify_clauses.py)

4.3, second formula, p=3, m=1, r=2. LHS 36, RHS 9 mod 81. The prime 3 is allowed in the printed tower. Difference has valuation 3, below 4.

### AT-032

[AT-032](PRIORITY.md#at-032) · [Source](https://arxiv.org/abs/1803.10051v7) · [Test](../tools/verify_clauses.py)

4.21(ii), p=23. LHS 4761, RHS 1058 mod 12167. First comparison. The factor 161 has a prime divisor 23. Difference has valuation 2, below 3.

### AT-090

[AT-090](PRIORITY.md#at-090) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.2, first sum, p ≡ 2 mod 3, p=5. LHS 0, RHS 17 mod 25. Domain issue. The printed p>3 includes a nonunit base. The twist is zero in Q. AIMS 5.2 excludes p=5.

### AT-093

[AT-093](PRIORITY.md#at-093) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.5, second sum, p=5, x=1, y=1. LHS 4, RHS 24 mod 25. Split square denominator. AIMS 5.5 replaces 7 by 8.

### AT-105

[AT-105](PRIORITY.md#at-105) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.17, second sum, p ≡ 1 mod 8, p=89, x=9, y=2. LHS 3096, RHS 7902 mod 7921. Split square denominator. AIMS 5.17 uses a different coefficient of p.

### AT-109

[AT-109](PRIORITY.md#at-109) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.21, fourth sum, p=5, p ≡ 5 mod 7. LHS 8, RHS 18 mod 25. Inert reciprocal-square weight. AIMS 5.21 replaces −3p/64 by 129p/64.

### AT-111

[AT-111](PRIORITY.md#at-111) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.23, third sum, p=11, x=2, y=1. LHS 45, RHS 39 mod 121. Split weight 1/(2k−1). AIMS 5.23 replaces 2102 by 4204 and adds a term of order p².

### AT-112

[AT-112](PRIORITY.md#at-112) · [Source](https://arxiv.org/abs/2007.12042v4) · [Test](../tools/verify_editions.py)

2.24, third sum, p=11, x=2, y=1. LHS 73, RHS 9 mod 121. Split weight 1/(2k−1). AIMS 5.24 replaces 2542 by 5084 and adds a term of order p².

### AT-153

[AT-153](PRIORITY.md#at-153) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.11, cubic, p=5. LHS 19, RHS 24 mod 25. Inert branch at the endpoint p=5. Difference has valuation 1, below 2.

### AT-154

[AT-154](PRIORITY.md#at-154) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.12, quadratic, p=5. LHS 9, RHS nonintegral (v_5=-1) mod 25. Evaluate the entire right side before testing integrality. Difference has valuation -1, below 2.

### AT-155

[AT-155](PRIORITY.md#at-155) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.13, quadratic, p=7, x=2, y=1. LHS 283, RHS 24 mod 343. Printed middle term contains p twice. A single p changes the test. Difference has valuation 1, below 3.

### AT-159

[AT-159](PRIORITY.md#at-159) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.17, quadratic, p=5. LHS 9, RHS nonintegral (v_5=-1) mod 25. Inert branch with 5 dividing both coefficient denominators. Difference has valuation -1, below 2.

### AT-161

[AT-161](PRIORITY.md#at-161) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.19, quadratic, p=7. LHS 48, RHS 8 mod 49. Inert branch with 7 dividing the coefficient denominators. Difference has valuation 0, below 2.

### AT-168

[AT-168](PRIORITY.md#at-168) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.26, quadratic, p=7. LHS 1, RHS nonintegral (v_7=-1) mod 49. Here (7/11) is negative and 7 divides 539. Difference has valuation -1, below 2.

### AT-175

[AT-175](PRIORITY.md#at-175) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

2.33, quadratic, p=11. LHS 79, RHS nonintegral (v_11=-1) mod 121. Class 11 modulo 30, where 11 divides 1089. Difference has valuation -1, below 2.

### AT-178

[AT-178](PRIORITY.md#at-178) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

3.1, cubic, p=3, x=y=1. LHS 22, RHS 13 mod 27. The odd prime 3 is admitted. Difference has valuation 2, below 3.

### AT-184

[AT-184](PRIORITY.md#at-184) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

3.7, cubic, p=3, x=y=1. LHS 4, RHS 13 mod 27. The odd prime 3 is admitted. Difference has valuation 2, below 3.

### AT-193

[AT-193](PRIORITY.md#at-193) · [Source](https://arxiv.org/abs/2111.04538v2) · [Test](../tools/verify_clauses.py)

3.16, quadratic, third branch, p=11. LHS 23, RHS 46 mod 121. The printed residue 11 occurs in two branches. Only the third is tested. Difference has valuation 0, below 2.

### AT-238

[AT-238](PRIORITY.md#at-238) · [Source](https://doi.org/10.3934/math.2022153) · [Test](../tools/verify_editions.py)

5.17, first sum, p=3, x=1, y=1. LHS 16, RHS 25 mod 27. Split first weight. The domain excludes only 2 and 7. The character (3/3) is zero.

### AT-262

[AT-262](PRIORITY.md#at-262) · [Source](https://doi.org/10.3934/math.2022153) · [Test](../tools/verify_editions.py)

5.41(iii), p=5, scale=p^43. LHS 1, RHS 0 mod 5. Domain issue. Inert prime dividing the base. The original sides have valuations -43 and 2. Residues shown after scaling, sufficient to disprove the literal congruence modulo p³. No conclusion for unit bases.

### AT-301

[AT-301](PRIORITY.md#at-301) · [Source](https://arxiv.org/pdf/2007.12042v4#page=24) · [Test](../tools/verify_editions.py)

2.34(i), first sum, p=101, p ≡ 6 mod 19. LHS 16, RHS 78 mod 101. Split residue table. AIMS 5.34 puts class 6 with class 4 and uses denominator 342.

### AT-303

[AT-303](PRIORITY.md#at-303) · [Source](https://arxiv.org/pdf/2007.12042v4#page=26) · [Test](../tools/verify_editions.py)

2.36, p=11, scale=p^54. LHS 7, RHS 0 mod 11. Domain issue. Inert prime dividing the base. The original sides have valuations -54 and -1. Residues shown after scaling, sufficient to disprove the literal congruence modulo p³. No conclusion for unit bases.

### AT-310

[AT-310](PRIORITY.md#at-310) · [Source](https://arxiv.org/pdf/2111.04538v2#page=25) · [Test](../tools/verify_clauses.py)

2.37, quadratic, p=5. LHS 4, RHS nonintegral (v_5=-1) mod 25. Here (-123/5) is negative and 5 divides 9225. Difference has valuation -1, below 2.

### SUN19-020

[SUN19-020](SUN2019.md#sun19-020) · [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Test](../tools/verify_sun2019.py)

20(ii), last equality, p=11. LHS 1095, RHS 236 mod 1331. The four terms give 1095, 1095, 1095, 236. The last two quartic sums have different printed twists.

### SUN19-045

[SUN19-045](SUN2019.md#sun19-045) · [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Test](../tools/verify_sun2019.py)

45(ii), first sum, p=7. LHS 21, RHS 24 mod 49. The printed right side is −24(6/p). Also fails at 11 and 13.

### SUN19-068

[SUN19-068](SUN2019.md#sun19-068) · [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Test](../tools/verify_sun2019.py)

68(ii), last sum, p=3. LHS 8, RHS 5 mod 9. The sum is 51. After division by 3 the quotient 17 is 8 modulo 9. Also fails at 11.

### SUN19-099

[SUN19-099](SUN2019.md#sun19-099) · [Source](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Test](../tools/verify_sun2019.py)

99(i), first v sum, p=19. LHS 317, RHS 355 mod 361. Use x=2, y=1, v_0=2 and v_1=7. The expression 8x²−2p also fails at 31.
