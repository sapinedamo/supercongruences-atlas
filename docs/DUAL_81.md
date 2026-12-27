# Nine dual-sequence entries

> **Earlier scope.** [Draft XIV](TRANSFORMS_85.md) now covers all seven formulas in 6.7.

[Review](REVIEW_81.md) · [Source, §6, pp. 27–32](https://arxiv.org/pdf/1512.00712v5#page=27) · [Exact checks](../tools/check_frontier_81.py)

These are the numbers of Z.-W. Sun's *Supercongruences involving dual sequences*. The same section numbers occur in other papers on different sequences. Below $p$ is an odd prime, $h=(p-1)/2$, and $\chi$ is the Legendre symbol at $p$. Write

$$
d_k(x)=\sum_{j=0}^k\binom kj\binom xj 2^j,\qquad
L(x)=\sum_{k=0}^{p-1}\binom xk d_k(x).
$$

## A proposed proof of 6.5

We prove the two evaluations for $p>3$. For every $p$-integral $x$ with least residue $a$, reversing the triangular sum gives

$$
L(x)\equiv\sum_{j=0}^a 2^j\binom aj^2 2^{a-j}
=2^a\binom{2a}a\pmod p.
$$

Here the inner sum is evaluated using $\binom ak\binom kj=\binom aj\binom{a-j}{k-j}$. In particular $L(x)$ vanishes modulo $p$ if $a>h$.

**First sum at inert primes.** For $p=6b-1$ take $x=-2/3$, so $a=2b-1$. Reflecting the top entry modulo $p$ gives $\binom{2a}a\equiv-\binom{4b-1}{2b-1}=-\binom{4b}{2b}/2$. In turn

$$
\binom{4b}{2b}=4^{2b}\binom{2b-1/2}{2b}
\equiv4^{2b}\binom{-b}{2b}
=\frac{4^{2b}}3\binom{3b}b.
$$

Thus $L(-2/3)\equiv-\binom{3b}b/3$, since $2^{6b-2}\equiv1$.

**Second sum.** For $x=-1/6$ the least residue is $(5p-1)/6>h$ at $p\equiv5\bmod6$. For $p=6b+1$ it is $b$, giving

$$
L(-1/6)\equiv 2^b(-4)^b\binom{3b}b
=\chi(-2)\binom{3b}b\pmod p
$$

where the last equality is in the residue field. We detail the trace normalization. The trace $A=-\sum_u\chi(1+u^3)$ of $Y^2=1+X^3$ is congruent to $\binom{3b}b$ by summing $(1+u^3)^{3b}$ and retaining degree $p-1$. For a cubic character $\psi$ extended by zero, counting preimages of $-u^3$ gives $A=-J-\bar J$ for $J=\sum_t\psi(t)\chi(1-t)\in\mathbb Z[\zeta_3]$. Its norm is $p$. Indeed, in $J\bar J$ put $t=sv$ for the two indices $t,v$ with $v\ne0$. The inner sum of $\chi((1-sv)(1-v))$ over $v\ne0$ is $p-2$ at $s=1$ and $-1-\chi(s)$ for $s\ne0,1$ by completing the square. The elementary identity $\sum_z\chi(z^2-d)=-1$ for $d\ne0$ follows by counting $(z-w)(z+w)=d$. The two nontrivial character sums now give the norm.

The curve has a point of order two at $(-1,0)$ and a flex of order three at $(0,1)$, so $A\equiv2\bmod6$. The even trace of $-J$ gives $-J=x+y\sqrt{-3}$ with integral $x,y$ and $x\equiv1\bmod3$. This fixes $2x=A$ for every representation in Sun's statement. Indeed the Eisenstein integers are norm-Euclidean, and of the six unit multiples of each conjugate factor only the real signs preserve integral coordinates, since $x,y$ have opposite parity. This proves the claimed $\chi(-2)2x$.

**Extra digit of the first sum at split primes.** Let $p=3m+1$, $m$ even, $a=2m$ and $x=-2/3=a-2p/3$. The generating series $(1+t)^x/(1-t)^{x+1}$ gives $d_k(x)=(-1)^k d_k(-1-x)$. Reverse the sum and use the alternating partial binomial identity to obtain exactly

$$
L(x)=\sum_{j<p}2^j\binom{-1-x}j\binom xj
                 \binom{x-j-1}{p-1-j}.
$$

For $j\ne a$ the last two factors equal $p\binom xp\binom{p-1}j/(x-j)$. In the product defining $\binom xp$ the sole numerator divisible by $p$ is $x-a$, so $\binom xp\equiv-2/3\bmod p$. Since $-1-x=m-p/3$, only $j\le m$ survive in this part modulo $p^2$. After division by $p$, this part is congruent to

$$
\frac23\sum_{j=0}^m\binom mj\frac{(-2)^j}{m+1+j}
=\frac{2^{-m}}3(B+D),\qquad
B=\frac1{(2m+1)\binom{2m}m},\quad
D=\sum_{j=0}^m\frac{\binom mj}{m+1+j}.
$$

The equality follows by integrating $u^m(1-u)^m$ from 0 to 2, splitting at 1 and using even $m$. All integrals are rational polynomial evaluations with unit denominators. Reversing $j$ gives $D\equiv-\sum_j\binom mj/(m+j)$. Therefore

$$
2D\equiv\sum_{j=-1}^m\frac{\binom mj-\binom m{j+1}}{m+1+j}
=\sum_{j=-1}^m\frac{2j+1-m}{(m+1)(m+1+j)}
  \binom{m+1}{j+1}\equiv\frac{2^{m+2}}{m+1}.
$$

Here $2j+1-m\equiv2(m+1+j)$ and binomials outside their range are zero. Thus $D\equiv3\cdot2^m$, $B\equiv3/\binom{2m}m$. The omitted term $j=a$, divided by $p$, equals $-2^{2m}/\binom{2m}m$ modulo $p$, since

$$
p^{-1}\binom{m-p/3}{2m}\equiv\frac1{3m\binom{2m}m}
\equiv-\frac1{\binom{2m}m},
$$

and the other two binomials reduce to 1. The reciprocal terms cancel by $2^{3m}\equiv1$. We get $L(-2/3)\equiv p\bmod p^2$, completing 6.5.

## Results for 6.4 and 6.6

The first lemma gives $L(-1/3)=0\bmod p$ for $p\equiv2\bmod3$ and $L(-1/4)=0\bmod p$ for $p\equiv3\bmod4$. At $p=6b+1$, $L(-1/3)\equiv2^{2b}\binom{4b}{2b}\equiv\binom{3b}b=2x\bmod p$, by reflecting the top entry and the trace calculation. These are the first digits of 6.4. Its two stronger precisions, the weighted congruence and the integral quotient need further work.

In 6.6 take $p=4b+3$. Since $d_n(-1/4)^2=d_n(-3/4)^2$ and $-3/4\equiv b$, the values agree modulo $p$ with a polynomial in $n$ of degree at most $2b<h$. Thus the weight $\binom{2n}n/4^n\equiv(-1)^n\binom hn$ annihilates it by finite differences. This proves the second zero as well, including $p=3$. The bases $-8$ and $32$ remain to be evaluated.

## Part (ii) of 6.7

Write $U_n(x)=\sum_k\binom nk\binom{2k}k x^k$ and let $V_n(x)$ use Catalan numbers in place of central binomials. For $0\le n<p$, $U_n$ equals the value modulo $p$ of a polynomial $P_x(n)$ truncated at $k=h$, with leading coefficient $\binom{2h}h x^h/h!$. Consequently

$$
\sum_{n<p}U_n(x)U_n(y)\equiv\chi(-xy)
$$

for unit arguments. Only degree $p-1$ contributes, and $(h!)^2\equiv-(-1)^h$. This proves the mixed assertion at $x=1/2,y=-1/6$ and both unweighted squares to one digit.

Put $d=1+4x$. Pascal's identity gives $2xV_n=dU_n-U_{n+1}$ exactly. The polynomial $(dP_x(n)-P_x(n+1))/(2x)$ has leading coefficient twice that of $P_x$, so its squared sum is $4\chi(-1)$. At $n=p-1$ its value is one larger than $V_{p-1}$ because $U_p\equiv1+2x$ and $P_x(p)=1$. Also $U_{p-1}\equiv\sum_k\binom hk(4x)^k=\chi(d)$. Thus

$$
\sum_{n<p} V_n^2\equiv4\chi(-1)+\frac{1+x}{x}-\frac{d}{x}\chi(d).
$$

The last two terms are $3-6\chi(3)$ and $-5+2\chi(3)$ respectively. This proves all of (ii). The two-digit statements in (i) remain separate.

## Residual targets

For 6.2 and 6.3 the same reflection gives the parameters $-2/3,-5/6$ in the product. The square and mixed product have different central-binomial signs. The moment equations involve weights $8k+3$ and $64k+23$, so an unweighted CM value alone is insufficient. For 6.8 and 6.9, extracting the coefficient of $t^n$ from $(1-2(1+2x)t+(1+4x)t^2)^{-1/2}$ identifies $U_n(1/2)=T_n(2,1/4)$. In 6.8 it occurs squared. In 6.9 it is linear, with two further vanishing tests at 64 and 256. None of these identities establishes the target precision.

## A proposed proof of all eight congruences in 6.13

See the [general parameter extension](CATALAN_82.md) and the [original displays on p. 32](https://arxiv.org/pdf/1512.00712v5#page=32). Take $d=2,3,4,6$, respectively, with the original bounds $p>2,3,3,5$. Set $a=1/d$, $c=a(1-a)$, $x=-a$, $s=\langle x\rangle_p$, $e=(-1)^s$, $u=1-c$, and

$$
A_j=\binom{x}j\binom{-1-x}j,\quad
G_n=\sum_{j=0}^n(-1)^j\binom nj A_j,\quad
V_n=\sum_{j=0}^n(-1)^j\binom nj\frac{A_j}{j+1}.
$$

The four $V_n$ are precisely the inner sums at $-16,-27,-64,-432$, including the term $j=p-1$. We prove a single pair of formulas. Put $Z=\sum_{n<p}G_n^2$. Then

$$
\begin{aligned}
\sum_{n<p}V_n^2&\equiv Z/c+p^2u(u-e)/c^2\pmod{p^3},\\
\sum_{n<p}(n+1)V_n^2&\equiv p^2eu/(2c)+p^3u(u-e)/c^2\pmod{p^4}.
\end{aligned}
$$

### Two exact telescopings

Set $H_n=(n+1)^2(G_n-G_{n+1})$, $H_{-1}=0$. Then $H_n-H_{n-1}=cG_n$. This follows by substituting $f(t)=(1-t)^{-1}\sum A_j(-t/(1-t))^j$ into $(t(1-t)^2 f')'=(1-c-t)f$ using $(j+1)^2 A_{j+1}=(j^2+j+c)A_j$. Comparing coefficients gives the stated difference. Also $(n+1)V_n=\sum_{k=0}^nG_k=H_n/c$ by the hockey-stick identity.

Let $P=G_p$, $R=G_{p-1}$, $H=H_{p-1}=p^2(R-P)$ and $M=\sum_{n<p}(2n+1)G_n^2$. Summation by parts in $\sum H_n(G_n-G_{n+1})$ gives $c^2\sum V_n^2=cZ-PH$. The same calculation with factor $n+1$ gives

$$
c^2\sum(n+1)V_n^2
=c\sum(n+1)G_n^2+\sum_{n=1}^{p}G_nH_{n-1}-(p+1)PH.
$$

Twice the middle sum is $M-p^2P^2-c^2\sum V_n^2$ by expanding the squared differences. Also the first difference of $n^2G_n^2+G_nH_{n-1}+H_{n-1}^2/c$ is $(2n+1)G_n^2$ by direct substitution. Hence $M=p^2PR+H^2/c$, and

$$
c^2\sum(n+1)V_n^2
=\frac{c+1}2 M-(p+1/2)PH-p^2P^2/2
\equiv cp^2PR/2-p^3P(R-P)\pmod{p^4}.
$$

### Endpoint cancellation

Write $L=\sum_{j=1}^s1/j$. We claim $R\equiv e(1-2pL)$ and $P\equiv u(1+2pL)$ modulo $p^2$. To see this, the polynomial $\sum_{j<p}A_j$ equals $e$ at $x=s$ and $s-p$ by Vandermonde and symmetry. Thus it is $e$ modulo $p^2$ at $x$ by division by the two monic linear factors. Modulo $p$, $A_j$ becomes $b_j=(-1)^j\binom sj\binom{s+j}j$ through $s$, zero afterwards. We use

$$
\sum_{j=0}^s b_j L_j=2eL,\qquad \sum_{j=1}^s b_j/j=-2L,
\qquad L_j=\sum_{i=1}^j1/i .
$$

The first identity follows by differentiating $\sum b_j j!/(1+t)_j=(t-s)_s/(1+t)_s$ at zero, by Chu–Vandermonde. The second follows from the constant term at $t=0$ of $\sum b_j/(t+j)=t^{-1}\prod_{i=1}^s(i-t)/(i+t)$, verified by residues. Consequently $(-1)^j\binom{p-1}j\equiv1-pL_j$ gives the formula for $R$.

For $x=s+p\delta$, removing the unique multiple of $p$ gives $\binom xp\equiv\delta(1+pL)\bmod p^2$. The remaining first-order logarithmic sum is $L_s-L_{p-1-s}\equiv0$. For $-1-x$ replace $\delta$ by $-1-\delta$ and $s$ by $p-1-s$. Since $p\equiv\pm1\bmod d$, $\delta$ is $-a$ or $a-1$, so $A_p\equiv c(1+2pL)$. Expanding $P$ leaves $1-A_p-p\sum_{j=1}^s b_j/j$, as required. This proves $PR\equiv eu\bmod p^2$ and both formulas.

### Literature input and substitution

The only remaining sum is $Z$. For $d=2$ it is $e\bmod p^3$ by [Long, Osburn and Swisher](https://arxiv.org/abs/1404.4723), also stated as (1.4) of Sun. For $d=3,4,6$ use [C. Wang and S.-J. Wang](https://arxiv.org/abs/2506.18287) on Sun 6.10, or [Z.-H. Sun, Corollary 5.1](https://arxiv.org/pdf/2608.13192v1#page=36). The factor is $pe(1+2\delta)/(1+2x)$, with unit denominator. Substitution gives the following values modulo $p^3$ for $Z$.

| $d$ | $c$ | $e$ | $Z$ | $u/c$ |
|---|---|---|---|---|
| 2 | $1/4$ | $\chi(-1)$ | $\chi(-1)$ | $3$ |
| 3 | $2/9$ | $\chi(-3)$ | $p$ | $7/2$ |
| 4 | $3/16$ | $\chi(-2)$ | $p\chi(2)$ | $13/3$ |
| 6 | $5/36$ | $\chi(-1)$ | $p\chi(3)$ | $31/5$ |

The signs follow by reducing $p$ modulo $4,6,8,12$, respectively. Inserting each row gives both displays at its base, including the shared correction $u(u-e)/c^2$. No assumption on the digit-transfer preprints is needed here.
