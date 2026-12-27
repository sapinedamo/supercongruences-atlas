# Remaining branches and lower bounds

> **Earlier scope.** The [follow-up](PARTIAL_REVIEW.md) supersedes the scope for Sun 18 and the finite bounds where indicated.

[Review](REVIEW_81.md) · [Sun 2019](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Additional exact tests](../tools/check_remaining_81.py)

## First digits and divisibility

**Sun 6.** Put $h=(p-1)/2$, $H_j^{(r)}=\sum_{i=1}^j i^{-r}$ and $B_k=\binom{2k}k$. We obtain the first digit of the first and third formulas. Modulo $p$ one has $B_k/4^k\equiv(-1)^k\binom hk$ for $k<p$. Integrating the binomial expansion after removing the constant term gives

$$
\sum_{k=1}^{p-1}\frac{B_k x^k}k
\equiv \sum_{k=1}^h\frac{(1-4x)^k-1}k.
$$

At $x=1/2$ this is $H_{\lfloor h/2\rfloor}-2H_h=-H_h/2$ modulo $p$. Indeed reflection $i\mapsto p-i$ takes the odd indices up to $h$ to the even indices above $h$, giving $H_{\lfloor h/2\rfloor}=3H_h/2$. For the third formula the binomial sum with $1/k^2$ instead is $-(H_h^2+H_h^{(2)})/2$ at $x=1/4$. This follows by expanding $\prod_{j=1}^h(1+t/j)^{-1}$ to second order using its partial fractions. Pairing $i,p-i$ gives $H_h^{(2)}=0\bmod p$ for $p>3$ and $H_{p-1}=0\bmod p^2$. This gives the third target modulo $p$. The other digits and the middle formula remain unproved here.

**Sun 18.** The transforms $U_n$ of [dual problem 6.7](DUAL_81.md#part-ii-of-67) are central coefficients of $(t+b+c/t)^n$ with $b=1+2x$, $c=x^2$, for $x=1/2,-1/6$. Thus $U_{pm+i}\equiv U_m U_i\bmod p$ for $0\le i<p$, since the extreme exponents in the factor of degree $i$ are strictly inside $(-p,p)$. Summing squares over $n$ blocks gives

$$
\sum_{k<pn}U_k^2\equiv(-1/p)\sum_{j<n}U_j^2\pmod p.
$$

The first-block evaluation is proved in the linked calculation. The requested precision is $2+2v_p(n)$, so this lower bound concerns the numerator only.

**Sun 30 and 32.** Both 2-primary divisibility conditions in 32(ii) and the 2-primary part of the last statement of 30 hold for every $n>1$. Let $s(k)$ count binary ones. Since $v_2(B_k)=s(k)$ and $v_2(n)+s(n)=1+s(n-1)$, the required valuations are $2+2s(n-1)$ in 30 and $4+3s(n-1)$ in 32. Set $j=n-1-k$. In 30 each summand has valuation at least $6j+4s(k)$, and in 32 at least $8j+7s(k)$ at either base. Use $s(n-1)\le s(k)+j$. For $j\ge1$ both bounds suffice, and for $j=0$ use $s(n-1)\ge1$. This leaves the odd part and the separate prime-power statements.

**Sun 48.** In the convolution defining $p_n(1)$ the two central binomial indices can be restricted to $[0,h]$ modulo $p$. Their sum is then at most $p-1$, so

$$
\sum_{n<p}\frac{p_n(1)}{16^n}
\equiv\left(\sum_{k=0}^h\binom hk^2\right)
       \left(\sum_{j=0}^h\binom hj(-1/4)^j\right)
=\binom{2h}h(3/4)^h\equiv(-3/p).
$$

This gives the first digit only. Indices above $h$ in the second factor matter modulo $p^2$.

## Range of the additional tests

The [test program](../tools/check_remaining_81.py) uses integer and rational arithmetic, with Bernoulli and Euler numbers and determinants from SymPy. It checks eligible primes through 43. Precisions are those in the paper unless stated otherwise.

| Source | Tested portion |
|---|---|
| 6, 52 | Three central binomial and two harmonic formulas |
| 13 | Integrality and affine differences at $n=1,2,3,4$ in their respective domains |
| 17 | The two prime sums, excluding the multiplier assertion |
| 18 | Both squares at $n=1,2,3$ |
| 30, 32 | Prime corrections in 30 and both $n=1$ dilations in 32 |
| 34 | The determinant in (i) |
| 37 | Three prime sums, interpreting the inconsistent sixth-parameter inner index as $0\le j\le k$ |
| 39 | The weighted prime sum |
| 48 | All three polynomial evaluations |
| Dual 6.2, 6.3, 6.8, 6.9 | All displayed prime sums, with their individual classes and cutoffs |

All comparisons passed. In particular the repaired indexing of 37 is a test of a possible interpretation. The script does not settle that editorial question. The remaining tests for 50–51 and 72–73 are in the [early](EARLY_81.md) and [middle](MIDDLE_81.md) reviews.

## Two unrestricted problems

**EXT-R26-23.** For [Beckwith et al., Conjecture 1.6](https://arxiv.org/abs/2206.11779v1) we used [the 302-page preprint, Theorems 19.9–19.16](https://hexagonmath.org/2612.08173v1). In sector $-1$ the existing ranges cover $Q\le10^5$ with either $\ell\le10^5$ or $r<\ell$, and $\ell\le10^5,r>433$ with arbitrary $Q$. In sector zero they cover $\ell\le97,Q\le10^{11}$. The infinite-square-class estimate leaves isolated primes possible. In the subcase $r<\ell$, sector $-1$ and $Q\nmid24t-r$, Theorem 19.12 also restricts any remaining search at fixed $Q$ to

$$
r<\ell\le 1+\left\lfloor\frac{r(Q^2-1)}{2Q(r+1)}\right\rfloor.
$$

In particular $r+1<Q/2$ there, by $\ell>r$ and integrality. This gives a finite set of pairs at each fixed prime, with no bound independent of $Q$. The obstruction to a full proof is uniform exclusion of the identity in Theorem 19.9 outside the one-class cases.

**EXT-R26-24.** Combine [the ternary equality preprint](https://hexagonmath.org/2612.08046v1) with [MS Corollary 21.11](https://hexagonmath.org/pdf/2612.08173v1#page=196). For a hypothetical additional solution the simultaneous lower bounds on signed ternary weights at multipliers $1,5,7,11,13,17,19,23$ are $495,485,501,500,486,494,486,480$. Thus if $n=\sum_{i=1}^s\epsilon_i3^{a_i}n_i$ with signs $\epsilon_i$, $a_i\ge0$ and integer $n_i$, then for each multiplier $B$ the sum of the weights of the $Bn_i$ is at least the corresponding bound. This follows by concatenating signed expansions and normalizing, which never increases the number of terms. For example any construction using pieces with $w_3(7n_i)\le5$ needs at least 101 pieces. Neither this restriction, the odd-part restriction nor sparsity rules out a single solution with arbitrarily complicated digits. The general uniqueness assertion remains open in this review.
