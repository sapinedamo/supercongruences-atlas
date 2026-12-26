# The other harmonic clauses and two cubic period comparisons

[Atlas](../README.md) · [Discriminant seven and part (iii)](HEXAGON_00907.md) · [Exact checks](../tools/check_harmonic54.py)

This note gives proposed proofs of **SUN19-054(i)–(ii)** and the unweighted **AT-020 and AT-021**, using [Z.-W. Sun 2019](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) and [Z.-H. Sun 4.9 and 4.10](https://arxiv.org/abs/1803.10051v7). Part (iii) of No. 54 remains false as printed. Together the notes give a proposed corrected version of the whole entry. For the regular bases we assume the digit-transfer formulas and crystalline comparison of [D](https://hexagonmath.org/pdf/2612.00906v1), §§5–6, 8, as in [B](https://hexagonmath.org/pdf/2612.00907v1), §2. We adapt [the first-column argument](https://hexagonmath.org/pdf/2612.08173v1#page=106) in §12.3 (M3) of the paper on truncated periods.

For $h=(p-1)/2$, $b$ one of $-8,64,-512,16,256$, use **untwisted** notation

$$
 s_k=\binom{2k}k^3 b^{-k},\qquad
 (S_b,K_b,T_b)=\sum_{k<p}s_k(1,k,k^2),\qquad
 A_b=\sum_{k=0}^h s_k(H_{2k}-H_k).
$$

Here $H_j$ denotes the $j$th harmonic number, $H_0=0$, $e=(-1)^h$, $t=(2/p)$, $w=1/b$ and $z=64w$. The cube tail past $h$ vanishes modulo $p^3$, also after multiplication by $k$ or $k^2$. The harmonic tail vanishes modulo $p^2$. Assume $p>7$ until the end.

## Two columns at regular bases

Exclude $b=64$, so that $z(1-z)$ is a unit. By the column estimate in [the CM calculation](HEXAGON_00907.md#recovering-a-third-digit), column zero of the closed matrix $M=F(w)P(w^p,w)$ is $(S_b,K_b,T_b)^t$ modulo $p^3$. Column one satisfies

$$
 M_{01}\equiv 6p A_b+S_b\log(w^{p-1})\pmod{p^3}.
$$

Indeed $F_{01}$ equals the linear coefficient of the digit transfer of the constant one modulo $p^3$, giving $6pA_b$ by the derivative formula in B §13. Write $\lambda=\log(w^{p-1})\in p\mathbb Z_p$. The logarithmic Taylor series has column one $(\lambda+O(p^3),1+O(p^2),O(p))^t$, since the first two rows of the companion matrix are $(0,1,0),(0,0,1)$. The last two entries of the first row of $F$ are divisible by $p,p^2$ respectively, proving the formula.

At a double Hasse root D Proposition 5.3 gives $S_b\in p^2\mathbb Z_p$, $K_b\in p\mathbb Z_p$, $T_b$ a unit, $F_{01}\equiv0\bmod p^2$ and $F_{11}\equiv p\chi\bmod p^2$ with $\chi=-((1-z)/p)$ in Legendre notation. The last two statements follow from $J_{01}=0,J_{11}=\chi$ there and the integral quadratic remainder. The same orders and residues hold for $M$ by the above transport, since $K_b\in p\mathbb Z_p$. Also $M_{21}\equiv0\bmod p$. Put $\kappa=K_b/p\bmod p$.

Use D Lemma 6.1, $M^t\Gamma M=p^2\Gamma$ with

$$
\Gamma=\begin{pmatrix}
-z/4&-z/2&1-z\\-z/2&z-1&0\\1-z&0&0
\end{pmatrix}.
$$

Its $(0,0)$ and $(0,1)$ entries give

$$
 \frac{S_b}{p^2}\equiv\frac{(1-z)\kappa^2-z/4}{2(1-z)T_b},\qquad
 \frac{A_b}{p}\equiv\frac{\chi\kappa-z/(2(1-z))}{6T_b}\pmod p .
$$

In the second entry only $(1-z)T_b M_{01}-(1-z)K_b M_{11}$ survives modulo $p^3$, with value $-zp^2/2$. This method avoids comparing normalized eigenvectors on different curves.

## The four inert evaluations

For $p\equiv2\bmod3$ put $B=\binom h{\lfloor p/6\rfloor}$ and use bases 16 and 256. For $p\equiv3\bmod4$ put $C=\binom{h-1}{\lfloor p/4\rfloor}$ and use bases $-8$ and $-512$. We obtain the following table in $\mathbb F_p$.

| $b$ | $z$ | $\chi$ | $\kappa$ | $T_b$ | $S_b/p^2$ | $A_b/p$ where needed |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 4 | 1 | $1/3$ | $-2B^2/9$ | $-1/B^2$ | — |
| 256 | $1/4$ | $e$ | $e/6$ | $-2eB^2/9$ | $e/(8B^2)$ | 0 |
| $-8$ | $-8$ | $-1$ | $-1/3$ | $2C^2/9$ | $3/(4C^2)$ | $7/(12C^2)$ |
| $-512$ | $-1/8$ | $-t$ | $-t/6$ | $2tC^2/9$ | $t/(8C^2)$ | $t/(6C^2)$ |

Here are the inputs giving the first five columns.

1. The finite Clausen identity of D Lemma 5.1 at signature two gives $S(z)=P(u)^2\bmod p$ with $z=4u(1-u)$ and $P(u)=\sum_{k\le h}\binom hk^2u^k$. The coefficient $[X^{p-1}]\,(X(X-1)(X-u))^h$ is $(-1)^h P(u)$. It vanishes at $u=-1$ for $p\equiv3\bmod4$ since $h$ is odd. For $z=4$, translate to the cubic $X^3+aX+q$ with $a=(u-u^2-1)/3$ and $q=u(1+u)/3-2(1+u)^3/27$. The coefficient is invariant mod $p$ under translation since $\binom j{p-1}$ vanishes for $p\le j\le3h$. At $u(1-u)=1$ we have $a=0$, $q^2=-1/27$. If $p=6m+5$, the exponent $2h=6m+4$ is absent. Thus these are double roots by D Lemma 5.1. Reversal $S(z)=(-z)^h S(1/z)$ modulo $p$ follows by writing $s_k\equiv(-z)^k\binom hk^3$. This supplies the other two roots.
2. At $z=4$ differentiating the translated coefficient gives $P'(u)=(-1)^h h(1-2u)\binom{3m+1}m q^m/3$. The derivative in $q$ contributes zero by the same exponent restriction. Hence $T_{16}=2h^2\binom{3m+1}m^2q^{2m}/9$ modulo $p$. Here $q^{2m}=(-3)^{-3m}=-9$ by Euler's criterion and $\binom{3m+1}m/B=(2m+2)/(3m+2)=-2/3$. This gives the displayed first entry.
3. At $-8$ use [Z.-H. Sun, Theorem 2.7](https://arxiv.org/abs/2210.17255v4). The first reciprocal sum with denominator $k+1$ is $\binom h{\lfloor p/4\rfloor}^2/2=2C^2\bmod p$ since $h=2\lfloor p/4\rfloor+1$. The reciprocal reduction in [the preceding note](HEXAGON_00907.md#all-reciprocal-weights) expresses it as $-8(1-z)T_b/z\bmod p$, yielding $T_{-8}$. Twice differentiating reversal at each double root gives $T(z)=(-z)^h T(1/z)$. This accounts for both other second moments.
4. For $16,-8$ the weighted inputs are $3K_b+S_b\equiv p,ep\bmod p^2$ respectively by [Guillera–Zudilin](https://arxiv.org/abs/1004.4337). For $256,-512$ use $6K_b+S_b\equiv ep,etp\bmod p^2$ by [Long](https://arxiv.org/abs/0912.0197) and [Swisher](https://arxiv.org/abs/1504.01028), also recorded in Sun 2019 Remark 22(b). Since $S_b=0\bmod p^2$, these give $\kappa$. The character column follows by quadratic reciprocity. The final two columns now follow by substitution.


## The singular parameter and the split evaluations

Let $G=\Gamma_p(1/4)^4$ and $q=(2^{p-1}-1)/p$. [Long and Ramakrishna, Theorems 3 and 29](https://arxiv.org/pdf/1403.5232) give $S_{64}=-G$ at split primes and $S_{64}=-p^2G/16$ at inert primes modulo $p^3$, and $S_{-512}=-tG$ at split primes. [Tauraso, (23) and (26)](https://arxiv.org/pdf/1701.00729) gives by subtracting half the first evaluation from the second

$$
 A_{64}\equiv\begin{cases}
 -G(q-pq^2/2)&p\equiv1\bmod4,\\
 -pG/24&p\equiv3\bmod4
 \end{cases}\pmod{p^2}.
$$

For $p=4m+3$, $1/4\equiv m+1\bmod p$, so $G\equiv(m!)^4=4/C^2\bmod p$ by Morita's definition and Wilson's identity $(h!)^2=1\bmod p$. Thus $S_{64}=-p^2/(4C^2)\bmod p^3$ and $A_{64}=-p/(6C^2)\bmod p^2$.

For the regular split bases the holomorphic square is an eigenrow of the closed Frobenius. We detail why this holds. For $z=4$ and $z=-8$ the Legendre curves just used have $j=0,1728$, respectively. Their endomorphisms include multiplication by a primitive cube or fourth root on the differential. The two reciprocal values $z=1/4,-1/8$ have $j=54000,287496$ by $j=64(4-z)^3/z^2$. These are degree-two quotients of the first pair over an unramified extension. Indeed, translate $y^2=x^3+1$ at $-1$ and $y^2=x^3-x$ at $1$, giving $y^2=x(x^2+a x+b')$ with $(a,b')=(-3,3),(3,2)$. Quotient by $(0,0)$ as in B Lemma 3.3, replacing $(a,b')$ by $(-2a,a^2-4b')$. The resulting invariants are $256(a_{\rm new}^2-3b'_{\rm new})^3/((b'_{\rm new})^2(a_{\rm new}^2-4b'_{\rm new}))$, as claimed. All models have unit discriminant for $p>7$ and can be identified after an unramified extension since the scale of an isomorphism between the short models has unit twelfth power and $p\nmid12$. Conjugating the root-of-unity endomorphism with the isogeny and its dual multiplies its differential eigenvalues by 2.

In the split classes the eigenvalues are fixed by arithmetic Frobenius. Naturality and the projective comparison in B (F8) therefore preserve the holomorphic eigenline, and the first coordinate row, its square, is an eigenrow of $M$ as in B Lemma 4.2(2). Hence $M_{01}=0$. For $|b|=2^j$ at the four regular bases the column calculation gives

$$
 A_b\equiv S_b\,\frac{j}{6}(q-pq^2/2)\pmod{p^2},
$$

by expanding $\log(1+pq)$ through degree two. [Sun and Ye, Theorems 1.2 and 1.3](https://arxiv.org/abs/2408.09776v4) give the split evaluations for $16,256$ and $-8$. [Beukers, Theorem 1.18](https://arxiv.org/abs/2403.03301v3) explains the normalization at $64,-512$ of Long–Ramakrishna. In particular the squared unit root is $4x^2-2p-p^2/(4x^2)$ when $p=x^2+y^2$ and $x$ is odd, by solving the quadratic with trace $2x$ and norm $p$ modulo $p^3$. This proves the split formulas in AT-020 and AT-021. At inert primes the table and the singular calculation give exactly their remaining clauses, since $(-1)^{(p+1)/4}=t$ when $p\equiv3\bmod4$.

## Conclusion for No. 54

The two character classes now give, modulo $p^2$,

$$
\begin{aligned}
 A_{-8}&=A_{64}/2=t A_{-512}/3 &&(p\equiv1\bmod4),\\
 A_{-8}&=-7A_{64}/2,\qquad A_{64}=-t A_{-512} &&(p\equiv3\bmod4),\\
 2A_{16}&=e A_{256} &&(p\equiv1\bmod3),\\
 A_{256}&=0 &&(p\equiv2\bmod3).
\end{aligned}
$$

The split comparison of $64$ and $-512$ already follows from [G.-S. Mao, Theorem 1.1 and Remark 1.2](https://doi.org/10.1016/j.jmaa.2024.128651), using Tauraso. We attribute these earlier cases at their stated precision. We have made no claim of priority for the other comparisons.

For the small primes, the following table gives $(S_b\bmod p^3,A_b\bmod p^2)$ by direct substitution, excluding inapplicable rows. At 3 the two equations in part (i) can be read without dividing by 3.

| $p$ | $-8$ | $64$ | $-512$ | $16$ | $256$ |
|---:|---|---|---|---|---|
| 3 | (0,4) | (18,4) | (9,4) | — | — |
| 5 | (19,21) | (19,17) | (106,12) | (100,15) | (50,0) |
| 7 | (245,0) | (147,14) | (98,35) | (149,26) | (194,46) |

Run `python -B tools/check_harmonic54.py` with assertions enabled to check the comparisons directly for all odd primes through 211. The script uses rational sums and no transfer operator. These finite tests are separate from the proposed proof.

