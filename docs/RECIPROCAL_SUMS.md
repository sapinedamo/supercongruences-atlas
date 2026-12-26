# Four proposed proofs for reciprocal binomial sums

[17 proposed proofs](PROPOSED_PROOFS.md) · [Catalogue](../README.md#programme-scope) · [Replay](../tools/check_reciprocal_sums.py)

The Atlas derives these four proposals from the moment formulas in the preprint. Two families appear in two editions, giving six source entries. The preprint supplies the moments. The derivations for the original reciprocal sums are given here.

| Denominator base | [Z.-H. Sun, 2020, v4](https://arxiv.org/abs/2007.12042v4) | [Z.-H. Sun, AIMS Math. 7 (2022)](https://doi.org/10.3934/math.2022153) | Prime domain |
|---|---|---|---|
| 1458 | 2.14, AT-102 | 5.14, AT-235 | $p>3$ |
| 8 | 2.18, AT-106 | 5.18, AT-239 | Odd primes |
| −8640 | — | 5.38, AT-259 | $p>5$ |
| −1728 | — | 5.39, AT-260 | $p>3$. None of its cases applies at 17. |

## Assumptions and scope

The source for the assumed moment values is S. Pineda Montoya and V. Menđušić, *Supercongruences for Apéry-like sequences and truncated periods*, [HexagonMath 2612.08173v1](https://hexagonmath.org/2612.08173v1), 26 December 2026, §12, pp. 105–109. See the table in §12.1, (M4), (M5) and §12.5. Theorem 12.1 there addresses polynomial moments from [Sun, 2021](https://arxiv.org/abs/2111.04538v2), a different list from the two in this table. We state the exact inputs below so the reductions can be checked without the manuscript.

The manuscript makes its results subject to the transfer results of [Pineda Montoya, 2612.00906v1](https://hexagonmath.org/2612.00906v1) and [Pineda Montoya, 2612.00907v1](https://hexagonmath.org/2612.00907v1), references [16] and [17] there. This note takes the displayed moment inputs as hypotheses. For the product congruence see also the specialization $a=-1/3$ associated with Theorem 2.1 in [Z.-H. Sun, *Congruences involving the products of three binomial coefficients II*](https://arxiv.org/abs/2611.16834). We derive the identity directly below. The moment inputs still require the comparisons listed in the [scope review](PROPOSED_PROOFS.md#transfer-and-comparison).

## Eliminating the reciprocal weights

Take $p>7$ prime in one of the stated cases. Put $z=108/b$, $c=2/9$ and

$$
s_k=\binom{2k}{k}^{2}\binom{3k}{k} b^{-k},
\qquad (S,K,T)=\sum_{k=0}^{p-1}s_k(1,k,k^2).
$$

Use the full rational sums

$$
(C,D,V)=\sum_{k=0}^{p-1}s_k
\left(\frac1{k+1},\frac1{(k+1)^2},\frac1{2k-1}\right).
$$

Congruences are in the $p$-adic sense, after cancelling rational factors. A prime on a sum drops the term $k=p-1$. Since $s_k=(2k)!(3k)!/((k!)^5 b^k)$, Wilson's theorem and Fermat's little theorem give $s_{p-1}/p^3\equiv-1\pmod p$. Indeed $(2p-2)!/p$ and $(3p-3)!/p^2$ both reduce to $-1$, and so does $(p-1)!^5 b^{p-1}$. Thus $C=C'-p^2\bmod p^3$ and $D=D'-p\bmod p^2$.

The recurrence is

$$
(k+1)^3s_{k+1}=z(k+1/2)(k^2+k+c)s_k.
$$

Sum it for $0\le k\le p-2$ after dividing in turn by $k+1$, $(k+1)^2$ and $2k+1$. The first two divisions give exactly

$$
T=z(T'+K'/2+cS'-cC'/2),\qquad
K=z(K'-S'/2+(c+1/2)C'-cD'/2).
$$

The third gives $(4T+2K+S+V)/8=z(T'+K'+cS')/2$ by polynomial division of $k^3/(2k-1)$. The contribution at zero to the combined left side is zero. Since $S',K',T'$ can be replaced by the full moments modulo $p^3$, the reductions are

$$
\begin{aligned}
C &\equiv 2S+\tfrac92 K-9(1-z)T/z-p^2 &&\pmod{p^3},\\
D &\equiv 9(1-1/z)K-\tfrac92 S+\tfrac{13}2 C-p &&\pmod{p^2},\\
V &\equiv (4z-4)T+(4z-2)K+(8z/9-1)S &&\pmod{p^3}.
\end{aligned}
$$

When the inputs are supplied modulo $p^2$ only, all three conclusions are read modulo $p^2$.

## Split primes

In the first two rows put $X=x^2$. For the last two write $4p=ax^2+(h/a)y^2$, take $X=ax^2$, and put $d=1$ for $a=1$, $d=-1$ for $a=3$. Use $h=75$ at $-8640$ and $h=51$ at $-1728$. For $75$ the classes $1,4\bmod 15$ use $a=1$ and $7,13\bmod 15$ use $a=3$. For $51$ the characters $(p/3),(p/17)$ are both equal to $d$. Throughout, $e=(-1/p)$ and $H=p^2/X$.

The assumed moment inputs modulo $p^3$ are as follows.

| Base and split condition | $S$ | $K$ | $T$ |
|---|---|---|---|
| $1458$, $p=x^2+3y^2$ | $4X-2p-H/4$ | $2(ep-S)/15$ | $(56X-14(2+e)p)/1125-7H/2250$ |
| $8$, $p=x^2+2y^2$ | $4X-2p-H/4$ | $3(p-S)/10$ | $87X/250-213p/500+39H/2000$ |
| $-8640$, $h=75$ | $d(X-2p-H)$ | $(dp-S)/9$ | $d(4X/729-35p/1458+H/486)$ |
| $-1728$, $h=51$ | $d(X-2p-H)$ | $7(dp-S)/51$ | $d(2X/289-191p/5202+47H/5202)$ |

Substitution gives the following values. The $S$ entries in the last two rows above are themselves the unweighted assertions in the two AIMS conjectures.

| Base | $C$ modulo $p^3$ | $D$ modulo $p^2$ | $V$ modulo $p^3$ |
|---|---|---|---|
| $1458$ | $2ep-p^2$ | $42X-(22+2e)p$ | $-61S/81-44ep/243$ |
| $8$ | $11X/2-7p/2-p^2$ | $31X/4-29p/4$ | $-X+7p/2+17H/8$ |
| $-8640$ | $d(11X/2-20p)-p^2$ | $d(122p-199X/4)-p$ | $d(-29X/36+517p/360+31H/40)$ |
| $-1728$ | $d(83X/34-132p/17)-p^2$ | $d(366p/17-655X/68)-p$ | $d(-475X/612+547p/408+17H/24)$ |

At base 8 use $X=p-2y^2$ and $H\equiv-p^2/(2y^2)\pmod{p^3}$. This recovers AIMS 5.18. Reduction to $p^2$ also gives the split part of 2020-C 2.18. For the last two rows substitute $X=4p-(h/a)y^2$ wherever the source uses $y^2$ and $H\equiv-ap^2/(hy^2)\pmod{p^3}$ for the last $V$ entry. For instance that entry becomes $d(475y^2/(12a)-127p/72-ap^2/(72y^2))$, giving both signs in 5.39.

## Inert primes

For the first two bases use the journal normalizations. Write $L_j=\sum_{i=1}^j1/i$ and $e=(-1/p)$.

$$
\begin{aligned}
R_2&=(5-4e)\left(1+(4+2e)p-4(2^{p-1}-1)-\tfrac p2 L_{\lfloor p/8\rfloor}\right)
\binom{(p-1)/2}{\lfloor p/8\rfloor}^{2},\\
R_3&=\left(1+2p+\tfrac43(2^{p-1}-1)-\tfrac32(3^{p-1}-1)\right)
\binom{(p-1)/2}{\lfloor p/6\rfloor}^{2}.
\end{aligned}
$$

Assume $S\equiv0\pmod{p^2}$ and the following $K,T$ values at the same precision. The last three columns follow from the reductions.

| Base and condition | $K$ | $T$ | $C$ | $D$ | $V$ |
|---|---|---|---|---|---|
| $1458$, $p\equiv2\bmod3$ | $2ep/15$ | $8R_3/75-14ep/1125$ | $-12R_3+2ep$ | $-78R_3-(1+2e)p$ | $-32R_3/81-44ep/243$ |
| $8$, $p\equiv5,7\bmod8$ | $3p/10$ | $-3R_2/200-63p/250$ | $-R_2/8-3p/4$ | $-13R_2/16-27p/8$ | $-3R_2/4+3p$ |

In 2020-C the factor $5-4e$ lies outside the definition of $R_2$. Its values $1$ and $9$ account for the coefficients $-13/16$ and $-117/16$ in the square denominator. The two 1458 statements already use the same precisions.

## Deriving the product congruence

We give the algebraic step independently of the moment evaluations. Let $p>3$ and $p\nmid b$. Write $m=b/27$ and keep $z=108/b=4/m$. In the indeterminate $u$ define

$$
a_k=\frac{\binom{2k}{k}^2\binom{3k}{k}}{108^k},\qquad
F=\sum_{k=0}^{p-1}a_k u^k,\qquad \theta=u\frac{d}{du},\quad G=\theta F,\quad J=\theta^2 F.
$$

With $c=2/9$, the coefficient recurrence above gives the exact polynomial identity

$$
\left[\theta^3-u(\theta+1/2)(\theta^2+\theta+c)\right]F=-p^3a_p u^p .
$$

Indeed, only the coefficient of $u^p$ survives truncation. Apply the product rule to

$$
I=(1-u)(2FJ-G^2)-uFG-cuF^2.
$$

The terms involving $GJ$ and $G^2$ cancel. The result is

$$
\theta I = 2F\left[(1-u)\theta^3 F-u\left(\tfrac32J+(c+\tfrac12)G+\tfrac c2F\right)\right]
=-2p^3a_p u^p F.
$$

As $I(0)=0$, the coefficient of $u^{p+k}$ in $I$ is $-2p^3a_pa_k/(p+k)$ for $0\le k<p$. Only $k=0$ contributes modulo $p^3$. Lucas' theorem and Fermat's little theorem give $a_p\equiv 12/108=1/9\pmod p$. Consequently $I(z)\equiv -czp^2\pmod{p^3}$ since $z^p\equiv z\pmod p$. Substituting $F(z)=S$, $G(z)=K$ and $J(z)=T$ yields

$$
2(1-z)ST\equiv (1-z)K^2+zSK+czS^2-czp^2\pmod{p^3}.
$$

The first reciprocal reduction gives $C'\equiv 2S+\tfrac92 K-9(1-z)T/z\pmod{p^3}$. This step uses only $p>3$, as the dropped term of each polynomial moment is divisible by $p^3$. Multiply by $S$ and eliminate $ST$ to obtain

$$
SC'\equiv S^2-\frac{9(1-z)}{2z}K^2+p^2
=S^2+\frac{9(4-m)}8 K^2+p^2\pmod{p^3}.
$$

### The two inert products

For the two bases below use the inert moment values of (M4) and §12.5 for $p>7$.
Here $S\equiv0\pmod{p^2}$, so replacing $C'$ by $C$ changes nothing modulo $p^3$. The input values of $K/p$ below are needed only modulo $p$.

| Base and condition | $m$ | $K/p$ | Coefficient of $p^2$ in $SC$ |
|---|---|---|---|
| $-8640$, $p\equiv2\bmod3$ | $-320$ | $-(p/5)/9$ | $1+9\cdot324/(8\cdot81)=11/2$ |
| $-1728$, $(-51/p)=-1$ | $-64$ | $7(p/3)/51$ | $1+9\cdot68\cdot49/(8\cdot51^2)=83/34$ |

The last column gives the inert clauses of 5.38 and 5.39 modulo $p^3$.

## Small primes and replay

The geometric input above is used only for $p>7$. The table below gives the full direct checks at the remaining eligible primes. Each residue is shown with its modulus. For 2020-C 2.18 reduce the split row at $p=3$ to modulus 9 and use the normalization just described in the inert rows.

| $p$ | $b$ | Direct residues |
|---|---|---|
| 3 | 8 | $C=13$ mod 27, $D=4$ mod 9, $V=5$ mod 27 |
| 5 | 1458 | $(C,D,V)=(3,2,18)$ mod 25 |
| 5 | 8 | $(C,D,V)=(3,2,18)$ mod 25 |
| 5 | −1728 | $(S,C,V)=(57,69,80)$ mod 125, $D=10$ mod 25 |
| 7 | 1458 | $(C,V)=(280,225)$ mod 343, $D=28$ mod 49 |
| 7 | 8 | $(C,D,V)=(47,22,16)$ mod 49 |
| 7 | −8640 | $(S,C,V)=(256,246,115)$ mod 343, $D=11$ mod 49 |
| 7 | −1728 | $SC=49$ mod 343 |

Run [check_reciprocal_sums.py](../tools/check_reciprocal_sums.py) from the tools directory using Python 3.9 or later.

~~~sh
python3 check_reciprocal_sums.py
python3 check_reciprocal_sums.py --limit 7
~~~

The verifier checks the rational coefficient identities on each basis vector for $(X,p,H,p^2)$, discarding the last two components for $D$ modulo $p^2$. It checks the inert formulas and product constants, then computes the original finite sums with exact fractions and tests the printed values. The default limit 97 gives 296 direct comparisons over 91 eligible prime/base pairs. The second command restricts the finite checks to the eight small cases. For every tested pair with $p>3$ it also checks both $I(z)$ and the identity for $SC'$ separately from the direct comparison count. These checks do not certify the transfer results.
