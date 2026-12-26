# The missing quartic comparison at discriminant −24

[Atlas](../README.md) · [Exact algebra](../tools/check_quartic82.py) · [Finite calculations](PERIODS_82.md)

**Proposed proof for AT-173, AT-251 and AT-297.** These are two problems, since [Sun 2020-C, 2.30](https://arxiv.org/pdf/2007.12042v4#page=18) is the lower-precision version of [Sun 2022, 5.30](https://doi.org/10.3934/math.2022153). The moments are [Sun 2021, 2.31](https://arxiv.org/pdf/2111.04538v2). Sun and Ye [Theorem 1.12](https://arxiv.org/abs/2408.09776v4) give the split unweighted sum. Sun [Theorems 2.2 and 5.8](https://arxiv.org/abs/2611.16834) treats the split linear and reciprocal inputs. The additional step below is a second derivative comparison modulo $p^2$ at inert primes.

The argument uses [Pineda Montoya and Menđušić, §§4 and 14.3, Theorem 14.6](https://hexagonmath.org/pdf/2612.08173v1#page=118) (MS) and the [stationary transfer](https://hexagonmath.org/2612.00906v1). Its status depends on the canonical quotient and crystalline comparison in those preprints and the [Cartier calculation](R24_81.md). This is a derivation for independent review.

## Notation and common identities

Let $p>3$ be prime, $e=(p/3)$ and $r=(2/p)$ in Legendre notation. Use subscripts 3 and 4 for
$$
s_{3,k}=\binom{2k}k^2\binom{3k}k/216^k,\qquad
s_{4,k}=\binom{2k}k^2\binom{4k}{2k}/2304^k .
$$
Write $S,K,T,U,C,D,V$ for sums from $k=0$ to $p-1$ of these terms multiplied respectively by $1,k,k^2,k^3,1/(k+1),1/(k+1)^2,1/(2k-1)$. Work with rational sums after cancellation. In formulas without subscripts take signature 4.

For $z=1/9$ and $c=3/16$ the recurrence
$(k+1)^3 s_{4,k+1}=z(k+1/2)(k^2+k+c)s_{4,k}$ and MS (14.1) give
$$
\begin{aligned}
16ST&=8K^2+SK+3(S^2-p^2)/16,\\
8U&=3T/2+11K/16+3S/32,\\
C&=2S+16K/3-256T/3-p^2,\\
D&=-256K/3-16S/3+22C/3-p,\\
V&=-32T/9-14K/9-11S/12 .
\end{aligned}
$$
Read $D$ modulo $p^2$ and the other equations modulo $p^3$. For $U$ sum the recurrence as written. For $C,D$ divide successively by $k+1,(k+1)^2$ before summing. The left ends at $T+p^2s_{4,p}$ and $K+ps_{4,p}$ respectively, with $s_{4,p}\equiv 24/2304=1/96\bmod p$ by Lucas. For $V$ cancel $2k+1$ on the right and use $8j^3/(2j-1)=4j^2+2j+1+1/(2j-1)$ on the left. The endpoint at $j=p$ is divisible by $p^3$. These operations retain both exceptional denominators.

The first moments are
$$
6K_3+S_3\equiv ep,\qquad 8K+S\equiv ep\pmod{p^3}.
$$
For the first use the [base-216 row](TOWERS_81.md#at-172-input). For the second adjoin $(d,b,A,C,m,s)=(4,2304,8,1,6,-3)$ to the [multiplier lemma](TOWERS_81.md#proposed-multiplier-lemma) and take $n=1$. In that notation $t=2\sqrt2/3$, $\rho=1+\sqrt2$ and $\ell=-1/16$. The [certificate](../tools/check_quartic82.py) verifies the monic degree-six endomorphism identity (2), coprimality and the mixed differential. The sign is fixed since $-m(1-z)/s=16/9$, and $b-256=2^{11}$ is a unit. All uses below at $p\le23$ can instead be checked by direct summation with [periods82.py](../tools/periods82.py).

## Split primes

If $er=1$, take $a=1$ for $p=x^2+6y^2$ and $a=2$ for $p=2x^2+3y^2$. Then $e=1,-1$ respectively. Write $L=4ax^2$. By MS Theorem 14.6, $eS=L-2p-p^2/L\bmod p^3$. Divide the product identity by $16S$, a unit, and substitute $K=(ep-S)/8$ into the other four identities. The result is
$$
\begin{aligned}
256eT&=3L-8p-4p^2/L,&4096eU&=13L+12p-16p^2/L,\\
3eC&=L+2p-3ep^2,&9eD&=70L-(148+9e)p,\\
72eV&=-55L+98p+56p^2/L .
\end{aligned}
$$
This gives the split coefficients after using $L=4p-24y^2/a$.

## Inert primes

For $er=-1$, MS gives $S_3=S=0\bmod p^2$. We claim
$$
128T\equiv36rT_3-(2r+1)ep\pmod{p^2}. \tag{1}
$$
To prove this for $p>23$, put $X=1-2\sqrt2/3$, $Y=2-X$ and take the odd parameter $u=(X-Y)(x-X)/(x-Y)$ of the Fricke involution $x\mapsto(1/9-x)/(1-x)$. This is the chart of MS (N6.7) rescaled so $u_x(X)=1$. Use
$$
\begin{gathered}
P=x(1-x)(1-9x),\quad M_3=(1+3x)^2,\quad M_4=1+18x-27x^2,\\
t_3=27x(1-x)^2/(1+3x)^3,\qquad t_4=64x/M_4^2,\\
z=4t_3(1-t_3),\quad w=4t_4(1-t_4),\quad
B=M_4/M_3,\quad J=u_xP/M_3 .
\end{gathered}
$$
Let $F=H_{3,p}(z)$ and $G=H_{4,p}(w)$ in MS notation. Explicitly sum $s_{3,k}(2z)^k$ and $s_{4,k}(9w)^k$ over $0\le k<p$. Their central arguments are $1/2,1/9$. Write $\sigma$ for Frobenius on constants, $U_*$ for the canonical image parameter, and use primes for derivatives in $u$ at zero.

By MS (N6.4)–(N6.6) and §14.3, $G=BF/B^\sigma(U_*)$, and $U_*JF/J^\sigma(U_*)=-pu$ through degree two modulo $p^2$. In this chart parity holds because the Fricke involution commutes with the quotient. The double zero of $F\bmod p$ is the inert case of (N6.5). Since $U_*\equiv u^p\bmod p$ has at most a simple pole modulo $p^2$, its square has no terms of degree below three at this precision. Hence, through degree two,
$$
G\equiv \frac{B}{\sigma(B(0))}
\left(F+p u\,\frac{\sigma(J(0)\ell)}{J}\right),\qquad
\ell=(\log B)'.
$$
All logarithmic derivatives mean rational quotients by units. Denote $(\log z)',(\log w)',(\log J)'$ by $a,b,q$ respectively, and the second logarithmic derivatives of $z,w$ by $a_2,b_2$. Since $B(0)=\sqrt2$, the constant quotient is $r$. The linear coefficient gives $bK=r(aK_3+p\sigma(J(0)\ell)/J(0))$. Eliminate this last term from the second derivative using $F(0)=0\bmod p^2$ to obtain
$$
 b^2T+b_2K=r\big(a^2T_3+(a_2+2qa)K_3\big)+2(\ell-q)bK .
$$
Direct differentiation, using $u_{xx}(X)=-2/(X-Y)$, gives
$$
a/b=3\sqrt2/8,\quad q=a/6,\quad\ell=q-b/8,\quad
(a_2+2qa)/b^2=-3/32,\quad -1/4-b_2/b^2=-1/16 .
$$
Here $b=-36-24\sqrt2$ has norm $144$, a unit. Thus $T=9rT_3/32-3rK_3/32-K/16$, proving (1). Direct sums at $13,17,19,23$ cover the other inert primes.

Since $C_3=3ep/4-9T_3\bmod p^2$ by [the cubic recurrence](R24_81.md#cubic-reciprocal-sums-at-296-and-at-250), (1) gives the following five residues modulo $p^2$.
$$
\begin{aligned}
128eT&=4C_3-(1+e)p,&1024eU&=6C_3+(19-3e)p/2,\\
3eC&=-8C_3+(2e+4)p,&9eD&=-176C_3+(35e-8)p,\\
36eV&=-4C_3+(e-6)p .
\end{aligned}
$$
For the final table let $R=\binom{(p-1)/2}{\lfloor p/24\rfloor}\binom{(p-1)/2}{\lfloor5p/24\rfloor}$. At split primes $3C\equiv eS_3$ and at inert primes $3C\equiv-8eC_3$ modulo $p$. Using the [Cartier calculation](R24_81.md) gives $3C/R\equiv 1,1,-1,-1,5,5,-77,-77$ in residue classes $1,5,7,11,13,17,19,23\bmod24$. This includes the table required by both editions.
