# Sun 2019, No. 15 · Reflection, block lengths and half sums

[2019 source, pp. 13–14](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [earlier formulation of (ii), Conjecture 5.5](https://arxiv.org/pdf/0911.2415#page=21) · [exact checks](../tools/check_sun82extra.py)

The four parts now have proposed proofs or earlier coverage. The [block argument](SUN15III.md) supplies both assertions of (iii), for all three bases and all positive lengths, with the non-strict valuation bound printed on [page 13](https://www.researchgate.net/profile/Zhi-Wei-Sun/publication/336577970_Open_Conjectures_on_Congruences/links/5da8771092851caa1babda58/Open-Conjectures-on-Congruences.pdf#page=13). Equality occurs at length one and at all even prime powers. This note supplies the remaining arguments. No priority claim is made for the method or the result. Part (iv) was already a direct consequence of two evaluations by Z.-H. Sun.

Let $p$ be an odd prime, $h=(p-1)/2$, $B_k=\binom{2k}k$, $H_n=\sum_{j=1}^n 1/j$, $q=(2^{p-1}-1)/p$. Expansion of $2^p$ modulo $p^2$ gives $2q\equiv \sum_{j=1}^{p-1}(-1)^{j-1}/j=-H_h\bmod p$, since $H_{p-1}=0\bmod p$.

## Part (i)

For $u_k=8^k/B_k^2$, the summand $(2k^2-4k+1)u_k/k^2$ equals $2(u_{k-1}-u_k)$ by taking the ratio. Thus the sum is $2-2u_h$. Modulo $p^2$ we have

$$
B_h^2=\prod_{j=1}^h(1-p/j)^2\equiv1+4pq,\qquad
8^h\equiv (2/p)(1+3pq/2).
$$

The latter follows by squaring $2^h$ and choosing the sign by Euler's criterion. The quotient gives the desired $2-2(2/p)+5(2/p)pq$.

## Part (ii)

Assume $p\equiv3\bmod4$. Set

$$
F(X)=\sum_{k=0}^{p-1}\frac{B_k^2}{16^k}X^k,\qquad
P(X)=\sum_{j=0}^h\binom hj^2X^j\in\mathbb F_p[X].
$$

We prove $F(-1)+F(2)=0\bmod p^3$. We first need a finite logarithm calculation.

### Two weighted evaluations

Write $L(X)=\sum_{j=1}^h\binom hj^2X^j/j$, $Q(X)=\sum_{j=1}^h X^j/j$ over $\mathbb F_p$. Then

$$
L(1)=-2H_h,\qquad 2L(2)-L(-1)=-H_h.
$$

Indeed, integrating $((1+Y)^h-1)/Y$ from $0$ to $Y$ by coefficients gives $\sum_{j=1}^h\binom hjY^j/j=Q(1+Y)-H_h$. Therefore

$$
L(x)+H_h=[t^h]\,(1+t)^hQ(1+xt).
$$

At $x=1$ the contribution of the $j$th power is $\binom{h+j}j/j\equiv(-1)^j\binom hj/j$, whose sum is $-H_h$. At $x=2$ insert $t^h$ and take degree $2h=p-1$. Translation of the variable leaves this coefficient unchanged at degrees up to $3h$, since $\binom d{p-1}=0\bmod p$ for $p\le d\le3h$. Rescaling by 2 also preserves it. Substituting $y=1+2t$ gives

$$
L(2)+H_h=[y^{2h}]\,(y^2-1)^hQ(y)=\frac12\sum_{a=1}^{\lfloor h/2\rfloor}\frac{(-1)^a}a\binom ha,
$$

using $4^h\equiv1$. To identify the last sum use the rational identity

$$
\sum_{j=1}^n\frac{(-1)^j}j\binom nj^2+H_n
=\sum_{a=1}^{\lfloor n/2\rfloor}\frac{(-1)^a}a\binom na.
$$

Both sides vanish at zero. For $n\ge1$ the increment of the left side is $(2nS_n-T_n-n)/n^2$, where $S_n,T_n$ sum $(-1)^j\binom nj^2$ and $j(-1)^j\binom nj^2$ over $0\le j\le n$. These are $[t^n]\,(1-t^2)^n$ and $-n[t^{n-1}]\,(1+t)(1-t^2)^{n-1}$, respectively. Put $a=\lfloor n/2\rfloor$. Substitution gives the increment $((1+2\mathbf1_{2\mid n})(-1)^a\binom{n-1}a-1)/n$. On the right, Pascal's identity gives $(\sum_{j=1}^a(-1)^j\binom nj)/n$, plus $(-1)^a\binom{n-1}a/a$ when $n$ is even. The partial alternating sum yields the same increment. This proves the identity and the evaluations.

### The reflection defect

The Legendre polynomial of degree $h$ evaluated at $1-2X$ has coefficients

$$
(-1)^k\binom hk\binom{h+k}k
=\frac{B_k^2}{16^k}\prod_{j=1}^k\left(1-\frac{p^2}{(2j-1)^2}\right),\quad 0\le k\le h.
$$

The formula follows by consecutive ratios. This polynomial is antisymmetric under $X\mapsto1-X$ by the Rodrigues formula $(d/dX)^h(X^h(1-X)^h)/h!$. Since $p\mid B_k$ for $h<k<p$, $F$ agrees with it modulo $p^2$, and modulo $p$ both give $P$. Hence

$$
H(X)=\frac{F(X)+F(1-X)}{p^2}\bmod p
$$

is a symmetric polynomial. For $\mathcal D f=(X(1-X)f')'-f/4$, the recurrence of $F$ gives $\mathcal D F=-p^2 B_p^2X^{p-1}/16^p$. The operator commutes with reflection, and $B_p^2/16^p\equiv1/4\bmod p$. Thus $\mathcal D P=0$ and

$$
W=X(1-X)(P H'-H P'),\qquad W'=-P(X)(X^{p-1}+(1-X)^{p-1})/4.
$$

With $\ell(X)=\sum_{j=1}^{p-1}X^j/j$ the primitive is

$$
-4W=X^pL(X)+(1-X)^pL(1-X)-\ell(X)-L(1).
$$

Differentiate using $P(1-X)=-P(X)$ and $\ell'(X)=(1-X)^{p-1}-X^{p-1}$. Both sides are symmetric because $\ell(X)$ is the reduction of $(1-X^p-(1-X)^p)/p$. Their difference has derivative zero and degree below $2p$, hence is of the form $c+dX^p$. Symmetry kills $d$ and evaluation at zero kills $c$.

At $X=-1$, $\ell(-1)=-2q=H_h$ in $\mathbb F_p$. The two evaluations therefore give $W(-1)=0$. Also $P(-1)=0$ by pairing $j,h-j$. This root is simple. For multiplicity $2\le r\le h$, the coefficient of order $r-2$ in $\mathcal D P$ would be $-2r(r-1)$ times the leading local coefficient, which is nonzero. Thus $H(-1)=0$, proving (ii), including $p=3$.

## Part (iv) · Earlier coverage

For $p\equiv1\bmod3$, write $p=x^2+3y^2$. Put $C_k=B_k/(k+1)$. The first two formulas of [Z.-H. Sun, Theorem 4.3, p. 28](https://arxiv.org/pdf/2210.17255v4#page=28) give

$$
\sum_{k=0}^h\frac{k C_k^3}{16^k}
=\sum_{k=0}^h\frac{B_k^3}{16^k}\left(\frac1{(k+1)^2}-\frac1{(k+1)^3}\right)
\equiv (2p-24y^2)-(2-24y^2)=2p-2\pmod{p^2}.
$$

[Y. Liu, Corollary 3.1, p. 8](https://borowiecki.dev/pdf/2610.34160#page=8) gives the stronger right side $2p-2+2p^2/y^2$ modulo $p^3$. This extra digit is a separate refinement.

## Checks

Run **python3 tools/check_sun82extra.py** from the repository root for the exact finite identity, the two field evaluations and direct checks of (i), (ii) and (iv). The [earlier script](../tools/check_early81.py) checks (iii). No partial sum over a finite range is used as proof.
