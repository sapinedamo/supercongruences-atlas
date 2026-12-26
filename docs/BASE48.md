# Sun 2019, No. 17 · A block congruence and the reciprocal first digit

[Conjecture 17 and Remark 17, pp. 14–15](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Exact checks](../tools/check_base48.py)

Let $p>3$ be prime, $\chi=(p/3)$, and define

$$
A_k=\binom{4k}{2k}\binom{2k}k48^{-k},\qquad
t_k=\frac{2k}{2k+1}A_k,\qquad S(N)=\sum_{k=0}^{N-1}t_k.
$$

Here $t_k=\binom{4k}{2k+1}\binom{2k}k48^{-k}$, so the rational notation is integral at $p$ after cancellation. We propose the following two partial results, with $n$ any positive integer.

$$
S(pn)-\chi S(n)\equiv0\pmod{p^{1+v_p(n)}},\qquad
p^2\sum_{k=1}^{p-1}\frac1{k(2k-1)A_k}\equiv4\chi\pmod p.
$$

At $n=1$ the first assertion gives the digit explicitly mentioned in Sun's Remark 17. The proof adapts the logarithmic derivative method of [S. Pineda Montoya and V. Menđušić, §§8.9–8.10, pp. 66–70](https://hexagonmath.org/pdf/2612.08173v1#page=66) using a different polynomial identity. No priority claim is made. Neither the Bernoulli value modulo $p^3$, the correction $4p$ in the second congruence, nor the normalized affine law in (2.9) follows from the bounds here.

## A polynomial Pell identity

Let $\operatorname{CT}$ denote extraction of the constant Laurent coefficient in $x$. Set

$$
v=\frac{(1+x)^4}{12x^2},\quad G=1-v,\quad D=(1+x)^4-12x^2,\quad
T_j=\operatorname{CT} xG^j.
$$

We first show for every positive odd $m$ and $s\ge1$,

$$
T_{(mp^s-1)/2}\equiv \chi T_{(mp^{s-1}-1)/2}\pmod{p^s}. \tag{1}
$$

The following explicit polynomials supply a logarithmic derivative.

$$
a=x^6+12x^5+45x^4+44x^3-33x^2+43,\qquad
b=x^4+10x^3+30x^2+22x-11.
$$

Multiplication gives $a^2-Db^2=1728$ and $a'=6xb$. With $y=\sqrt D$ expanded at $x=0$ with constant 1, put $U=a+by$. This is a unit in $\mathbb Z_p[[x]]$ because $U(0)=32$. Differentiating the constant norm gives $(by)'=aa'/(by)=6xa/y$ in the fraction field. Consequently for $\theta=x\,d/dx$,

$$
L=\frac{\theta U}{U}=\frac{6x^2}{y}.
$$

In a ring of integers containing $c$ with $c^2=-1/12$ put $w=cy/x$, so $w^2=G$ and $x/w=L/(6c)$. Use the coefficient automorphism $c\mapsto\chi c$, with substitution $x\mapsto x^p$, to define $\sigma$. This is well defined since $(-1/12\mid p)=(-3\mid p)=(p/3)$ by quadratic reciprocity. In the nonsquare case the quadratic extension is unramified and conjugation induces Frobenius on its residue field. In the square case use the identity on coefficients. Thus $\sigma w\equiv w^p\bmod p$, and powering gives

$$
w^{mp^s}\equiv V=(\sigma w)^{mp^{s-1}}\pmod{p^s}.
$$

All Laurent series here have finite negative part. Since $U^p/\sigma U\in1+p\mathbb Z_p[[x]]$, the series $J=p^{-1}\log(U^p/\sigma U)$ is integral by the logarithm expansion, whose $i$th term after division by $p$ has valuation at least $i-1-v_p(i)\to\infty$. The relation $\theta\sigma=p\sigma\theta$ gives $L-\sigma L=\theta J$. Also $\theta V=mp^s V\sigma(\theta w/w)$ is divisible by $p^s$. Hence

$$
\operatorname{CT} (L-\sigma L)V=-\operatorname{CT} J\theta V\equiv0\pmod{p^s}.
$$

It follows that the left side of (1) is congruent to

$$
\frac{1}{6c}\operatorname{CT}\sigma(Lw^{mp^{s-1}})
=\frac{1}{6c}\sigma\!\left(6c\,T_{(mp^{s-1}-1)/2}\right)
=\chi T_{(mp^{s-1}-1)/2},
$$

proving (1).

## Returning to Sun's cutoff

Put $a_k^*=\binom{2k}k/4^k$ and $P_N(v)=\sum_{k<N}a_k^*v^k$. We have $S(N)=\operatorname{CT} x P_N(v)$ by extracting the coefficient of $x^{2k-1}$ in $(1+x)^{4k}$. Expand around $v=1$,

$$
P_N(1-G)=\sum_{j=0}^{N-1}d_{N,j}G^j,\qquad
d_{N,j}=(-1)^j\sum_{k=j}^{N-1}a_k^*\binom kj
=(-1)^j\frac{2N a_N^*}{2j+1}\binom{N-1}j .
$$

For the last equality subtract the formula at $N=k$ from the one at $N=k+1$ using $a_{k+1}^*/a_k^*=(2k+1)/(2k+2)$. In particular the left expression proves integrality even if the last denominator is divisible by $p$.

Let $N=pn$ and $s=v_p(N)$. The terms with $p\nmid2j+1$ vanish modulo $p^s$. Otherwise write $j=pi+(p-1)/2$ with $0\le i<n$. We claim

$$
d_{N,j}\equiv d_{n,i}\pmod{p^s}.
$$

Indeed $(-1)^j\binom{N-1}j=\prod_{\ell=1}^j(1-N/\ell)$ has product over $p\mid\ell$ equal to $(-1)^i\binom{n-1}i$ and all other factors are $1\bmod p^s$. Similarly $a_N^*/a_n^*\equiv1\bmod p^s$ by separating the multiples of $p$ in $\prod_{\ell=1}^{N}(1+N/\ell)$ and using $4^{N-n}\equiv1\bmod p^s$. Since $2j+1=p(2i+1)$, the quotient $d_{N,j}/d_{n,i}$ is $1\bmod p^s$, proving the claim by integrality.

Put $e=v_p(2i+1)$. By (1), $T_j-\chi T_i$ is divisible by $p^{1+e}$. The formula for $d_{n,i}$ gives $v_p(d_{n,i})\ge s-1-e$. These bounds yield $d_{N,j}T_j\equiv\chi d_{n,i}T_i\bmod p^s$ for every retained index. Summation gives the first proposed congruence.

## Reflection for the reciprocal sum

Write $h=(p-1)/2$, $\alpha=1/4$, $\beta=3/4$. Since $A_k=(4/3)^k(\alpha)_k(\beta)_k/(k!)^2$ with rising factorials, reversing the last $j$ factors at $p$ gives the exact identity, $1\le j<p$,

$$
\frac{p^2}{(p-j)(2(p-j)-1) A_{p-j}}=
\frac{t_j}{2A_p}
\frac{\prod_{r=0}^{j-1}(1-p/(r+\alpha))(1-p/(r+\beta))}
{(1-p/j)(1-2p/(2j+1))\prod_{r=1}^{j-1}(1-p/r)^2}.
$$

All denominator factors are units, including $1-2p/(2j+1)=-1$ at $j=h$. The only exceptional numerator factors occur when $4r+1$ or $4r+3$ equals $p$ or $3p$, giving $-3$ or $-1/3$. For $1\le j\le\lfloor p/4\rfloor$ the displayed quotient after $t_j/(2A_p)$ is $1\bmod p$. For larger $j$ the coefficient $t_j$ vanishes modulo $p$ except at $h$. Indeed $v_p(A_j)=\lfloor4j/p\rfloor-\lfloor2j/p\rfloor$ for $j<p$, and only $2h+1$ contributes a denominator factor $p$. At $h$ the numerator contains just the exceptional factor $-3$, so the quotient reduces to $3$.

Finally $A_p\equiv1/4\bmod p$ by the binomial expansion modulo $p$. We have $t_h\equiv\chi\bmod p$ because $\binom{2p-2}{p-1}/p\equiv-1\bmod p$ by separating the factor $p$, $\binom{p-1}h\equiv(-1)^h$ and $48^h\equiv(3/p)$. Summing the reflection gives $2S(p)+4t_h\equiv4\chi\bmod p$. This proves the second partial result.

Run **python3 tools/check_base48.py** for the Pell certificate, the two residue classes, higher powers and a rational check of every reflected term at small primes.
