# Three dilation congruences in Sun 82

**Proposed proof for review.** The source is [Z.-W. Sun, Open Conjectures on Congruences, No. 82 and Remark 82, pp. 68–69](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). The remark reports the weaker denominator $p^2n$. The argument below treats the full powers of $pn$. It uses Jacobsthal's congruence and the Coleman dilogarithm. No priority claim is intended.

Write $N=pn$, $r=v_p(N)$, and sum over $0\le 2k\le N$. Put

$$
a_N=\sum_k(-1)^k\binom N{2k}\binom{N-k}k,\quad
b_N=\sum_k\binom Nk^2\binom{N-k}k,\quad
c_N=\sum_k\binom N{2k}^2\binom{N-k}k .
$$

We claim $a_N-a_{N/p}\in p^{2r}\mathbb Z_p$ for $p>3$, and $b_N-b_{N/p},c_N-c_{N/p}\in p^{3r}\mathbb Z_p$ for $p>5$.

## 1. Two comparison sums

Set $d(N,k)=\frac N{N-k}\binom{N-k}k$ and

$$
T_1(N)=\sum_{1\le 2k\le N}(-1)^k d(N,k),\qquad
T_2(N)=\sum_{1\le 2k\le N}\frac Nk d(N,k).
$$

We first show $T_e(N)-T_e(N/p)\in p^{(e+1)r}\mathbb Z_p$, with $p>3$ for $e=1$ and $p>5$ for $e=2$. For the first sum the classical Lucas polynomial expansion gives $1+T_1(N)=\zeta_6^N+\zeta_6^{-N}$, as also follows by the recurrence $u_N=u_{N-1}-u_{N-2}$ starting at $2,1$. This is unchanged on replacing $N$ by $N/p$.

Let $\alpha,\beta$ be the roots of $X^2-X-1$ and $V_j=\alpha^j+\beta^j$. Directly

$$
\frac{T_2(N)}N=\sum_{1\le j<N}\frac{V_j-1}{j}+\frac{2(V_N-1)}N .
$$

Indeed $N/(k(N-k))=1/k+1/(N-k)$, and summing the two binomial terms over $N$ gives the generating series
$(1+(1-X)^{-1})\log((1-X)/(1-X-X^2))$.

### The unit-index sums

Work in the unramified splitting field for $p>5$, with arithmetic Frobenius $\sigma$. Use the standard branch $\log p=0$. For $x=\alpha,\beta$ write $X=\sigma x$, $M=N/p$, $\lambda=\log(x^p/X)\in p\mathcal O$, so $Xe^\lambda=x^p$. Set

$$
f(x)=-\log(1-x)+p^{-1}\log(1-x^p),\qquad
g(x)=\operatorname{Li}_2(x)-p^{-2}\operatorname{Li}_2(x^p).
$$

Here $\operatorname{Li}_2$ is the Coleman function. We use R. Coleman, *Dilogarithms, regulators and p-adic L-functions*, Invent. Math. 69 (1982), 171–208, §§5–6, also discussed in [Dilogarithme p-adique](https://archive.numdam.org/item/GAU_1982-1983__10_2_A3_0/) and [On linear congruence relations related to 2-adic dilogarithms, p. 4](https://www.numdam.org/article/PMB_1996____A5_0.pdf#page=4).

On $|1-x|_p=1$, $|x|_p\le1$, the two functions are the continuations of the unit-index series $\sum_{p\nmid j,j>0}x^j/j^i$ for $i=1,2$. For clarity, modulo $p^t$ their rational representatives are

$$
\frac{\sum_{1\le j<p^t,\ p\nmid j}x^j/j^i}{1-x^{p^t}} .
$$

These form compatible integral approximations by periodicity. To justify continuation, an overconvergent representative is obtained by writing the unit index as $a+pj$ and expanding $(a+pj)^{-i}$. It is
$$
\sum_{a=1}^{p-1}\frac{x^a}{a^i}
\sum_{m\ge0}\binom{-i}m(p/a)^m
\left[(Y\,d/dY)^m(1-Y)^{-1}\right]_{Y=x^p}.
$$
The rational derivative has denominator $(1-Y)^{m+1}$ and an integral numerator of degree at most $m$. Hence the factor $p^m$ ensures uniform convergence even on a slightly larger domain where $|x|$ and $|1-x^p|^{-1}$ are bounded by constants sufficiently close to 1. On the original affinoid the limit agrees with the rational representatives by the rigid identity principle, since they have the same series at zero. The indicated Coleman differences have that series too. Uniqueness of Coleman analytic continuation on a connected domain therefore identifies them with this representative, by [A. Besser, Corollary 4.13](https://arxiv.org/pdf/math/0011269#page=14). The denominators are units at both roots. Splitting off the tail at $N$ and using $(j+N)^{-1}\equiv j^{-1}-Nj^{-2}\pmod {p^{2r}}$ on unit indices gives

$$
\sum_{1\le j<N,\ p\nmid j}\frac{x^j}j
\equiv(1-x^N)f(x)+Nx^Ng(x)\pmod{p^{2r}}.
$$

This manipulation holds first for the power series and then for the rational representatives modulo $p^{2r}$. The constant $-1$ in $V_j-1$ contributes zero at this precision. Indeed pairing $j,N-j$ reduces the unit reciprocal sum to $-N/2$ times the reciprocal-square sum modulo $p^{2r}$. The latter sum vanishes modulo $p^r$ by complete unit blocks and multiplication by 2. Constant terms on multiples of $p$ and at the endpoint cancel exactly.

### The terms indexed by multiples of the prime

Subtract $T_2(M)/(pM)$ from $T_2(N)/N$, pairing the two roots downstairs by Frobenius. The multiples of $p$ and the endpoint for each root contribute exactly

$$
\frac1p\int_0^\lambda\left(\frac{y-y^M}{1-y}+2y^M\right)dt,\qquad y=Xe^t .
$$

This follows by integrating the finite geometric sum. In this integral replace $y^M$ by $x^N(1+M(t-\lambda))$ modulo $p^{2r}$ after integration and division by $p$. To justify the precision, put $t=\lambda u$. The terms of degree $j\ge2$ from the exponential have factor $(M\lambda)^j/j!$. The coefficients of degree $i$ of $(1-Xe^{\lambda u})^{-1}$ have valuation at least $i-v_p(i!)$ by expanding around $X$. Integration of $u^i(u-1)^j$ has value $(-1)^j i!j!/(i+j+1)!$. The resulting valuation is at least $rj+i-v_p((i+j+1)!)\ge2r$ for $p\ge7$, $j\ge2$, since $v_p((m+1)!)\le m-2$ for $m\ge2$. The factor $\lambda/p$ is integral.

The term independent of $x^N$ cancels $f(x)$ by integrating $y/(1-y)$ and using $1-X=\sigma(1-x)$, **after summing over the two roots**. In detail the residual independent term per root is $-\log(1-x)+p^{-1}\log(1-X)$, and the two logarithms sum to zero over the roots since $(1-\alpha)(1-\beta)=-1$.

The coefficient of $x^N$ at order zero in $N$ is

$$
-f(x)+p^{-1}\{\lambda+\log(1-x^p)-\log(1-X)\}
=\log(x(1-x))-p^{-1}\log(X(1-X))=0.
$$

For the coefficient of $Nx^N$, integrating by parts using $d\operatorname{Li}_2(y)/dt=-\log(1-y)$ gives

$$
g(x)+p^{-2}\left\{-\lambda^2/2+\lambda\log(1-X)
+\operatorname{Li}_2(x^p)-\operatorname{Li}_2(X)\right\}
=D(x)-p^{-2}D(X),
$$

where $D(x)=\operatorname{Li}_2(x)-\frac12\log^2x$ and $\log(1-X)=-\log X$.

For completeness $D(x)=0$ at either root. The Coleman reflection, inversion and duplication identities are

$$
L(z)+L(1-z)=-\log z\log(1-z),\quad
L(z)+L(1/z)=-\tfrac12\log^2 z,\quad
L(z^2)=2L(z)+2L(-z),
$$

where $L=\operatorname{Li}_2$. They follow by differentiation and Coleman continuation, with $L(1)=L(-1)=0$ in this normalization. Since $1-x=-1/x$ and $1-x^2=-x$, the first two give $L(-x)=L(x)-3\log^2x/2$. The third and reflection at $x^2$ give $5L(x)=5\log^2x/2$. This proves the comparison for $T_2$ after multiplying by $N$.

## 2. A common difference formula

Use $B(k)=\binom{2k}k$, $\epsilon_1(k)=1$, $\epsilon_2(k)=(-1)^k$ and

$$
\mu_e(k)=\frac{\epsilon_e(k)}{k^e}
\left(B(k)-\mathbf1_{p\mid k}B(k/p)\right)\qquad (k>0).
$$

An omitted term with nonintegral argument is always interpreted as zero. We use [Osburn, Sahu and Straub, Lemma 2.1, equation (19)](https://arxiv.org/pdf/1312.2195#page=5), Jacobsthal's congruence. For $p\ge5$ the quotient $\binom uv/\binom{u/p}{v/p}$ differs from 1 by a multiple of $p^{v_p(uv(u-v))}$ when both arguments are multiples of $p$ and $0<v<u$. At an endpoint it equals 1. In particular, for $s=v_p(k)$,

$$
\mu_e(k)\in B(k)p^{(3-e)s}\mathbb Z_p .
$$

Define the products
$$
F_j=\prod_{0<i<j}(1-N/i),\qquad K_k=\prod_{k<i<2k}(1-N/i).
$$

Each positive-index summand of our five sequences has the form
$C N^e\epsilon_e(k) B(k)W_N(k)/k^e$ with the following data, by expanding factorials.

| Sequence | $e$ | $C$ | $W_N(k)$ |
|---|---:|---:|---|
| $T_1$ | 1 | $-1/2$ | $K_k$ |
| $T_2$ | 2 | $-1/2$ | $K_k$ |
| $a$ | 1 | $-1/4$ | $K_k(1-N/k)F_{2k}$ |
| $b$ | 2 | $1/2$ | $K_k(1-N/k)F_k^2$ |
| $c$ | 2 | $1/8$ | $K_k(1-N/k)F_{2k}^2$ |

For a sequence $S$ in the table we claim

$$
\frac{S_N-S_{N/p}}{C N^e}
\equiv\sum_{\substack{1\le2k\le N\\p^r\nmid k}}\mu_e(k)W_N(k)
\pmod{p^r}. \tag{1}
$$

Pair the index $k$ divisible by $p$ with $k/p$ downstairs. If $s\ge r$, the original binomial products for $a,b,c$ change by a relative multiple of $p^{3r}$ by Jacobsthal, so their differences are negligible. For $T_1,T_2$ the rational prefactors multiplying $\binom{N-k}k$ are unchanged. When $s=r$ these prefactors are integral unless $v_p(N-k)>r$. In that case the extra $v_p(N-k)-r$ in Jacobsthal cancels this denominator. When $s>r$, Jacobsthal gives at least $2r+s$, enough to absorb the possible loss $s-r$ in $N/k$.

For $0<s<r$ one has $W_N(k)/W_{N/p}(k/p)\equiv1\pmod {p^{r+2s}}$. Indeed deleting the multiples of $p$ from $F_k$ or $F_{2k}$ gives the corresponding Jacobsthal quotient with upper index $N$. The same deletion in $K_k$ gives their ratio. The factor $1-N/k$ is unchanged. Moreover $B(k)W_N(k)$ is integral since $B(k)K_k=2(-1)^{k-1}\binom{N-k-1}{k-1}$, the $F$ factors are signed binomial coefficients and $1-N/k$ is integral. This also holds downstairs. Division by $k^e$ loses at most $2s$, which proves (1) for these terms. The indices prime to $p$ contribute exactly the asserted terms.

## 3. A half-block argument

Fix $e$, with its corresponding range of primes. For $P=p^r$ split the positive offsets below $P$ into

$$
I_0(P)=[1,(P-1)/2],\qquad I_1(P)=[(P+1)/2,P-1]
$$

using integer endpoints. We will show inductively, for $c=0,1$ and every integer $a\ge0$,

$$
\sum_{d\in I_c(P)}\mu_e(aP+d)\equiv0\pmod {p^r}. \tag{2}
$$

The same induction will prove the right side of (1) vanishes for every row of the table.

### Removing a shift

Put $A=aP$, $k=A+d$, $s=v_p(d)<r$, and let

$$
R_A(d)=
\frac{\prod_{1\le i\le2d,\ P\nmid i}(1+2A/i)}
{\prod_{1\le i\le d}(1+A/i)^2}.
$$

All factors are units congruent to one modulo $p$. The exact central binomial decomposition is
$B(k)=B(A)B(d)(1+2a)^c R_A(d)$ for $d\in I_c(P)$. For $s>0$, $R_A(d)/R_{A/p}(d/p)\equiv1\pmod {p^{r+2s}}$, using the new block size $P/p$ downstairs. Indeed the factors at multiples of $P$ are omitted on both sides, and the remaining unit-index products are Jacobsthal quotients for $\binom{2A+2d}{2d}$ and $\binom{A+d}{d}^2$. Likewise $B(A/p)/B(A)\equiv1\pmod {p^{3r}}$ for $A>0$, with equality for $A=0$. (At $r=1$ the case $s>0$ never occurs.)

After factoring out the common high-index factor, this gives

$$
\frac{\mu_e(A+d)}{\epsilon_e(A)B(A)(1+2a)^c}
\equiv R_A(d)\mu_e(d)\pmod {p^r}. \tag{3}
$$

In detail the two relative errors lose at most $es$ on division by $d^e$, and replacing $k^{-e}$ by $d^{-e}$ after combining the terms costs a relative $p^{r-s}$, absorbed by $v_p(\mu_e(d))\ge s$. For $s=0$ the second binomial is absent, and the same denominator estimate applies.

### Factoring the other weights

Set $q=N/P$ and use a half-block contained in $1\le2k\le N$, so $2a+c<q$. For factors of $K_k$ with index divisible by $P$ the entire product is
$$
\prod_{j=a+1}^{2a+c}(1-q/j)
=(-1)^{a+c}\frac{\binom{q-a-1}{a+c}}{\binom{2a+c}{a+c}}.
$$

Multiplication by $B(A)(1+2a)^c$ makes this integral. Indeed $B(A)/B(a)$ is a unit by Jacobsthal, and the quotient $B(a)(1+2a)^c/\binom{2a+c}{a+c}$ equals $1$ for $c=0$ and $a+1$ for $c=1$. Similarly the high factors of $F_k,F_{2k}$ are signed binomial coefficients, since the upper endpoints after division by $P$ are $a,2a+c$. The factor $1-N/k$ can be replaced by 1 after (3), since $r-s+v_p(\mu_e(d))\ge r$.

Thus each weighted half-block sum in (1), modulo $p^r$, is an integral constant times
$$
\sum_{d\in I_c(P)}\mu_e(d)U(d), \tag{4}
$$
where $U$ is the product of $R_A$ and the factors in $K_k,F_k,F_{2k}$ whose indices have valuation below $r$, with the indicated multiplicities. For the unweighted shifted sums in (2) use only $R_A$.

### Discarding the unit factors

Assume (2) through level $r-1$. In (4), successively adjoin to 1 the factors of $U$ in decreasing order of index valuation $t=r-1,\ldots,0$. Each stage changes the product by a multiple of $p^{r-t}$. For $t>0$ that change is constant on each smaller half-block of length $(p^t-1)/2$ between consecutive multiples and midpoints of $p^t$ in the offset variable. Indeed for offsets not divisible by $p^t$ the lists of retained factors depend only on $\lfloor d/p^t\rfloor$ and $\lfloor2d/p^t\rfloor$, since $A$ is divisible by $p^t$. The interval $I_c(P)$ is a union of these half-blocks and isolated multiples of $p^t$, because $P/p^t$ is odd. The sums of $\mu_e(d)$ over the former vanish modulo $p^t$ by the induction hypothesis. On the latter each individual value is divisible by $p^t$. The stage $t=0$ costs $p^r$ termwise. Thus (4) equals the unweighted base half-block sum modulo $p^r$, including at $r=1$ where no induction hypothesis is required.

### Closing the induction

Use (1) first for $T_e$ at $N=P$. Section 1 gives zero on the left. The sole half-block has $a=c=0$ and high factor 1. Hence $\sum_{I_0(P)}\mu_e(d)$ vanishes modulo $p^r$. Next use $N=2P$. The endpoint $k=P$ is excluded from (1). The two half-blocks have high factors 1 and $1-2=-1$, so $\sum_{I_1(P)}\mu_e(d)$ vanishes as well. Formula (3) and the preceding unit-factor argument now give (2) at level $r$ for every shift. Finally (4) vanishes for every row and every $q$ prime to $p$, proving all three claimed congruences by (1).

The [exact arithmetic checks](../tools/check_sun82.py) test the formulas at selected levels. The proof uses the two comparison sums and the induction above independently of those finite runs.
