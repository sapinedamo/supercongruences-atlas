# A proposed proof of Sun 15(iii)

The numbering is from [Z.-W. Sun, Open Conjectures on Congruences, 2019, pp. 13–14](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). This is a repository argument for review. For all four parts see the [complete argument](MORE_SUN.md). The [printed inequality on page 13](https://www.researchgate.net/profile/Zhi-Wei-Sun/publication/336577970_Open_Conjectures_on_Congruences/links/5da8771092851caa1babda58/Open-Conjectures-on-Congruences.pdf#page=13) is non-strict. Equality holds already at length one.

Let $p\equiv3\pmod4$ be prime, $m\in\{8,-16,32\}$ and $c_k=\binom{2k}k^2/m^k$. For every $n\ge1$ we claim

$$
v_p\left(\sum_{k<n}c_k\right)\ge\left\lceil v_p(n)/2\right\rceil,\qquad
\sum_{k<p^{2n}}c_k\equiv(-p)^n\pmod {p^{n+2}}.
$$

All sums over unspecified lower indices start at zero.

## 1. A block estimate

Write $h=(p-1)/2$, $z=16/m$. For $0\le d<p$ put $W_d(a)=c_{pa+d}/c_a$ at nonnegative integers $a$. These weights are integral at $p$ and satisfy

$$
a\equiv b\pmod {p^t}\quad\Longrightarrow\quad W_d(a)\equiv W_d(b)\pmod {p^{t+1}}\quad(t\ge0).
$$

Indeed, with $U(j)$ the product of the positive integers through $j$ prime to $p$, the ratio of the two unsquared binomials is

$$
\frac{U(2pa)}{U(pa)^2}
\frac{\prod_{i=1}^{2d}(2pa+i)}{\prod_{i=1}^d(pa+i)^2}.
$$

When $a$ increases by $p^t$, the top product of units gains two full reduced residue systems modulo $p^{t+1}$ and each bottom product gains one. The short quotient is unchanged to this precision, as is $m^{-(p-1)a-d}$ by Fermat and powering.

The sum of the weights at zero vanishes modulo $p$. In fact it reduces to $\sum_{d=0}^h\binom hd^2z^d=[X^h]\,(1+X)^h(X+z)^h$. This coefficient is zero at $z=-1$ by parity. At $z=2$ it is the coefficient of $X^{p-1}$ in $[X(X+1)(X+2)]^h$. Translating by one preserves this coefficient modulo $p$, since $\binom j{p-1}$ is divisible by $p$ for $p\le j\le3h<2p-1$. After translation the polynomial is $(X^3-X)^h$, which is odd. Reciprocity gives the assertion for $z=1/2$.

For integral functions on the nonnegative integers put $Tf(a)=\sum_{d<p} W_d(a)f(pa+d)$. Call $f$ Lipschitz if input agreement modulo $p^t$ implies the same output agreement for $t\ge0$. Say it gains a digit if the output agreement is modulo $p^{t+1}$. The weight estimate shows that $T$ takes Lipschitz functions to functions gaining a digit. A function gaining a digit is constant modulo $p$, so its transform is divisible by $p$ and division by $p$ leaves a Lipschitz function. Starting with the constant one, which gains a digit, this proves

$$
\sum_{ap^b\le k<(a+1)p^b} c_k=c_a T^b1(a)
\in c_a p^{\lceil b/2\rceil}\mathbb Z_p .
$$

Partitioning a sum of length $n$ into blocks with $b=v_p(n)$ proves the first claim.

## 2. Deformation to a polynomial

Let $r=2n$, $N=p^r$, $H=(N-1)/2$ and $B=H/2$. We prove

$$
\sum_{k<N} c_k \equiv P_H(1-2z)\pmod {p^{n+2}},
$$

where $P_H$ is the Legendre polynomial. The finite hypergeometric expansion, or Rodrigues' formula, gives the right side exactly as

$$
\sum_{k<N} c_k\prod_{j=1}^k \left(1-\frac{N^2}{(2j-1)^2}\right).
$$

The factor with $j=H+1$ is zero. Expand the difference by telescoping products from the left. For $1\le j\le H+1$ each term has a factor $N^2/(2j-1)^2$, an integral product of preceding factors and the tail $\sum_{j\le k<N}c_k$. Set $b=v_p(2j-1)$. When $b>0$ the tail begins at the offset $(p^b+1)/2$ in a block of length $p^b$. The complete subsequent blocks contribute valuation at least $\lceil b/2\rceil$. For the initial fragment, the last $b$ digits of $k$ exceed the string consisting of $b$ copies of $h$. Partition by the first differing digit read from the left and its value. A fixed prefix of length $u\ge1$ consists of $u-1$ copies of $h$ and one digit exceeding $h$. It leaves a complete block of length $p^{b-u}$. Doubling its block index forces at least $u$ carries, hence the squared central binomial of that index has valuation at least $2u$ by Kummer's theorem. The block estimate gives at least

$$
2u+\lceil(b-u)/2\rceil\ge 2+\lceil(b-1)/2\rceil.
$$

For $b<r$, the total bound $2(r-b)+\lceil b/2\rceil\ge n+2$ suffices, also when $b=0$. For $b=r$, there is only the initial fragment, which gives $n+2$. This proves the deformation.

## 3. The central coefficient

Write $H_i=(p^i-1)/2$, $B_i=H_i/2$ for even $i$, $C_i=\binom{H_i}{B_i}$, and $Q=(2^{p-1}-1)/p$. We show

$$
C_r\equiv(-p)^n(1+pQ/2)\pmod {p^{n+2}}.
$$

Set $p=4q+3$, $d=3q+2$. Separating multiples of $p$ twice in the factorials gives the exact identity

$$
\frac{C_r}{p C_{r-2}}
=\frac{U(H_r)U(H_{r-1})}{U(B_r)^2 U(\lfloor B_r/p\rfloor)^2}.
$$

Here $\lfloor B_r/p\rfloor=(p^{r-1}-3)/4$ and $H_{r-1}=2\lfloor B_r/p\rfloor+1$.

For $r\ge4$ a complete block of $p^2$ consecutive units, meaning the unit factors in $p^2$ consecutive integers, has product $-1$ modulo $p^2$ by inverse pairing. Both numerator endpoints have remainder $H_2$ modulo $p^2$, with quotient parities even and odd respectively. The two denominator endpoints have remainders $B_2,3B_2$. Pairing $j$ with $p^2-j$ gives $U(H_2)^2\equiv1$ (there are $p(p-1)/2$ units in this half, an odd count) and $(U(B_2)U(3B_2))^2\equiv1$. The ratio is thus $-1$ modulo $p^2$.

For $r=2$ let $L_j=\sum_{i=1}^j i^{-1}$, $L_0=0$. For $0\le c<p$,

$$
U(ap+c)\equiv (p-1)!^a c!(1+apL_c)\pmod {p^2}
$$

by expanding each complete block, using $L_{p-1}\equiv0\pmod p$. Since $H_2=hp+h$ and $B_2=qp+d$, the ratio becomes

$$
(p-1)!\left(\frac{h!}{d!\,q!}\right)^2
(1+p(hL_h-2qL_d)).
$$

Pairing complementary factors gives $(p-1)!\equiv-(h!)^2(1-pL_h)$, $d!\,q!\equiv(-1)^q(p-1)!(1+pL_q)$ modulo $p^2$, and $L_d\equiv L_q$ modulo $p$. Thus the ratio is

$$
-\{1+p((h+1)L_h-2(q+1)L_q)\}\equiv-(1+pQ/2).
$$

Indeed $L_h\equiv-2Q$ by expanding $2^p$ modulo $p^2$ and summing the alternating reciprocals. Pairing the odd reciprocals through $h$ with the even reciprocals above $h$ gives $L_h-L_q/2\equiv-(L_h-L_q)/2$, hence $L_q\equiv3L_h/2\equiv-3Q$. This proves the displayed ratio, including $p=3$. Iteration proves the claim.

At $z=1/2$ we have $P_H(0)=C_r2^{-H}$ since $B_r$ is even. Since $H/(p-1)\equiv1/2\pmod p$, we have $2^H\equiv1+pQ/2\pmod {p^2}$, proving the second assertion for $m=32$.

## 4. Translating the coefficient

For the other bases the arguments are $3,-3$. Since $H$ is even it suffices to consider $3$. Rodrigues' formula gives

$$
P_H(3)=[X^{2H}]\,(X(X+1)(X+2))^H
=C_r+\sum_{i=1}^{B_r}(-1)^i\binom{H}{B_r+i}\binom{N-1+2i}{2i}.
$$

For $b=v_p(i)$ the last binomial has valuation exactly $r-b$ by writing it as $\frac N{2i}\prod_{j=1}^{2i-1}(1+N/j)$. The middle binomial has valuation at least $\lceil b/2\rceil$. Indeed the low $b$ digits in both addends $B_r\pm i$ agree with $B_r$. For each odd $j\le b$ its remainder modulo $p^j$ is $(3p^j-1)/4$, which causes a carry on doubling. Thus only $b\ge r-2$ can contribute modulo $p^{n+2}$.

Put $D=p^{r-2}$ and write $i=Da$, $1\le a\le B_2$. We have $B_r=DB_2+B_{r-2}$ and $H=DH_2+H_{r-2}$. The leading unit of the middle binomial is the product of the leading units of $C_{r-2}$ and $\binom{H_2}{B_2+a}$, and their valuations add. To see this directly, iterate $j!=p^{\lfloor j/p\rfloor}\lfloor j/p\rfloor!U(j)$ and use $U(j)\equiv(-1)^{\lfloor j/p\rfloor}(j\bmod p)!\pmod p$. The sign in the factorial quotient is the parity of its valuation and there is no carry across the digit boundary since $2B_{r-2}=H_{r-2}$. The last binomial has leading term $p^2/(2a)$ with relative error divisible by $p$. As every retained product has valuation at least $n+1$, this gives

$$
P_H(3)-C_r\equiv C_{r-2}\,E\pmod {p^{n+2}},\qquad
E=\frac{p^2}{2}\sum_{a=1}^{B_2}\frac{(-1)^a}a\binom{H_2}{B_2+a}\pmod{p^3}.
$$

We evaluate this short sum in two parts.

* For $a=pu$, $1\le u\le q$, the factorial calculation just used gives
$\binom{H_2}{B_2+pu}/C_2\equiv\binom{2q}{q+u}/\binom{2q}q\pmod p$. Indeed both low digits are $d$, with one carry, and the upper denominator digits are $q+u,q-u$. The contribution is
$$
-\frac{p C_2}2 (L_{2q}-L_q)\equiv p^2(1+Q/2)\pmod{p^3}.
$$
Here $\sum_{u=1}^q(-1)^u\binom{2q}{q+u}/u=-\binom{2q}q(L_{2q}-L_q)$ follows by comparing the linear coefficient in $\binom{2q+x}q=\sum_{u=0}^q\binom{2q}{q-u}\binom xu$, and $L_{2q}=L_h-1/h$.
* For $a=pu+s$ with $1\le s<p$, Lucas' theorem leaves exactly $s=q+1+t$ with $0\le t\le h$, $0\le u\le q$. The contribution is
$$
\frac{p^2}2(-1)^{q+1}
\sum_{u=0}^q(-1)^u\binom h{q+1+u}
\sum_{t=0}^h\frac{(-1)^t}{q+1+t}\binom ht
=\frac{p^2}2(-1)^{q+1}\binom{2q}q\frac{q!\,h!}{d!}
\pmod{p^3}.
$$
The first sum telescopes by Pascal's identity, and the second follows by integrating $x^q(1-x)^h$ from zero to one. Using $d!\,q!\equiv(-1)^q(p-1)!$ and $(p-1)!\equiv-(h!)^2$ modulo $p$, the factor $(-1)^{q+1}\binom{2q}q\,q!\,h!/d!$ reduces to $1/h\equiv-2$. This part gives $-p^2$.

Consequently $E\equiv p^2Q/2\pmod{p^3}$, and $C_{r-2}\equiv(-p)^{n-1}\pmod {p^n}$ even at $r=2$. Since $(-p)^{n-1} p^2 Q/2=-(-p)^n pQ/2$, adding to $C_r$ cancels the correction and gives $P_H(3)\equiv(-p)^n\pmod {p^{n+2}}$. Together with the deformation this proves both assertions in (iii).
