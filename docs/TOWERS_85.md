# Two-thirds truncation and a separate interpolation at −192

[Sun's original list](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · [Earlier two-thirds question](https://arxiv.org/abs/1001.4453v20) · [Full and half cutoffs](https://hexagonmath.org/pdf/2612.00907v1) · [Guillera's parameter](https://sites.math.rutgers.edu/~zeilberg/expmath/GuilleraSlides.pdf#page=20)

## Change in coverage

Of the eight previously partial entries reviewed here, **one now has proposed proofs for every clause**. The other seven remain partial. The classification concerns mathematical coverage in this collection. Independent human review is pending.

| Sun 2019 | Coverage | Outstanding question |
|---|---|---|
| 17 | Block divisibility and first reciprocal digit as in the earlier base-48 note | The Bernoulli value, reciprocal correction and normalized affine law |
| **21** | **Complete proposal**. Parts (i) and (ii) are covered by Pineda Montoya, Theorem F(2)–(3). Part (iii) is Theorem A of XII. | No remaining clause of this number. The earlier 2011 conjecture contains a separate assertion outside this count. |
| 23 | (2.24) covered by the earlier factorial-block paper. (2.25) follows from the transfer in VI and the earlier prime evaluation. | The prime value in (2.26) at −82944 |
| **24** | Part (i) has prior coverage and VI proposes (iii) and reduces (ii) to the prime case. Appendix A of XII reduces that case to the second digit of a half-length sum for p>7. | Prove the final displayed second-digit condition below uniformly. |
| 26 | Part (i) and the cubic estimate at 8 for p≥5 | Extra order and harmonic coefficient in (ii), including the separate prime 3 |
| 30 | Full 2-primary factor in the last divisibility | The odd factors and the two cutoffs with their refinements |
| 31 | Lower precision at −256 from earlier work | Refinements at −256 and 4096, and normalized all-length statements |
| 32 | Both 2-primary divisibilities in (ii) | Both odd parts and normalized refinements in (i) |

## How 21(iii) is completed

Set $B_s=\binom{2s}s$, $w_s(k)=\binom{2s}{s+k}/B_s$ and

$$D(s,t)=H_s^{(2)}+H_t^{(2)}+2\sum_{k=1}^{\min(s,t)}w_s(k)w_t(k)/k^2.$$

With $C=D(s,t)+D(t,u)+D(u,s)$ and $h=(p-1)/2$, Theorem B of XII proves two cyclic congruences for every prime $p>3$.

- $C\equiv0\bmod p^2$ when $s+t+u=p-1$ and $0\le s,t,u\le h$.
- $p^2 C\equiv-2\bmod p$ when $s+t+u=2p-1$ and $h<s,t,u<p$.

Moving one unit from one coordinate to another preserves the indicated residues. The respective boundary triples are $(h,h,0)$ and $(h+1,h+1,p-2)$. The central triples give the previously missing digit, including the auxiliary identity $cB_l^2T_l\equiv1\bmod p$ at $p=3l+2$. A count of carries limits the correction to one or two leading digits at all heights. The binary case follows directly from the same product identity.

## The exact open step for 24(ii)

For $p>7$ put $h=(p-1)/2$, $l=\lfloor p/3\rfloor$, $a=(2^{p-1}-1)/p$, $b=(3^{p-1}-1)/p$ and

$$S=\sum_{j=1}^h(-9/16)^j\frac{(-1/6)_j(1/6)_j(j-1)!}{(1/2)_j^3}(5j-3/2).$$

Proposition A.1 of XII proves $6S\equiv -2a+3b\bmod p$ and reduces the prime case to

$$6S\equiv -2a+3b+p(a^2-3b^2/2-5H_l^{(2)}/6)\pmod{p^2}.$$

At 5 and 7 direct evaluation of the original prime sum gives 620 and 1379 modulo the fourth powers, respectively, in agreement with the target. For p>7 only the first digit of the shifted sum is established here. The second digit passed all 50 test primes from 11 through 251.

## Reproduction

- Run **python3 check_triangles.py** with Python 3.10+ to check 40 rational product identities, all 2,070 ordered triples at primes from 5 through 43, six rectangles, and 167 prime powers through 2000.
- Run **python3 check_interpolation.py** with SymPy 1.14.0 to verify the certificate algebraically and test all four nodes, the shifted product and the reduction through 251.
- The separate **heights85.json** records a CUDA check of the central and adjacent indices over 6,055 primes through 59,999, including 3,041 primes congruent to 2 modulo 3. Its prime list agrees with the CPU list. No uniform claim rests on those tests.

