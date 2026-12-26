# The two-thirds truncation at the prime 2

**Proposed proof of the binary case of SUN19-021(iii).** In [Z.-W. Sun, Conjecture 21](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01), the exponent of the modulus is $a+5+(-1)^p$. At $p=2$ one needs six extra digits, and the admissible heights are $a=2r$. For every $r\ge1$ we obtain
$$
\sum_{k=0}^{\lfloor 2\cdot 4^r/3\rfloor}(21k+8)\binom{2k}k^3
\equiv 8\cdot4^r\pmod{2^{2r+6}}. \tag{1}
$$
The [odd-prime reduction](TOWERS_81.md#sun19-021-and-the-two-thirds-cutoff) still requires the first admissible height as the prime varies.

## Why a second sum helps

Write $B_n=\binom{2n}n$, $m_r=2(4^r-1)/3$ and $n_r=m_r+1$. Thus $m_0=0$, $m_{r+1}=4m_r+2$ and $m_r\equiv2\bmod8$ for $r\ge1$. The Andersen identity, in the form used in [*Supercongruences for factorial blocks at complex multiplication parameters*, §12](https://hexagonmath.org/pdf/2612.00907v1), is
$$
\sum_{k=0}^{n-1}(21k+8)B_k^3
=4n B_n\sum_{k=0}^{n-1}\binom{n-1+k}{k}^2.
$$
Put $b_m(k)=\binom{m+k}k^2$ and $A_m(f)=\sum_{k=0}^m b_m(k)f(k)$. We will prove the recurrence
$$
A_{m_{r+1}}(1)+2A_{m_r}(1)\equiv0\pmod{2^{r+4}}\qquad(r\ge1). \tag{2}
$$

## Exact division into four residue classes

For nonnegative integers $m,k$ define $L=4m+2$ and
$$
U_m(k)=\frac{\binom{4m+4k}{4k}}{\binom{m+k}{k}}
=\prod_{i=1}^m\frac{h(i+k)}{h(i)},\qquad h(i)=(4i-3)(2i-1)(4i-1).
$$
The product follows by removing the multiples of four and the factors of two in each block. Write $R_s(m,k)=b_L(4k+s)/b_m(k)$ for $0\le s\le3$. With $t=m+k$, the four ratios are
$$
R_0=U_m(k)^2\left(\frac{(4t+1)(2t+1)}{(4m+1)(2m+1)}\right)^2,\qquad
R_1=R_0\left(\frac{4t+3}{4k+1}\right)^2,
$$
$$
R_2=4R_1\left(\frac{t+1}{2k+1}\right)^2,\qquad
R_3=R_2\left(\frac{4t+5}{4k+3}\right)^2 .
$$
All denominators on the right are odd. Let $T_m f(k)=\sum_{s=0}^3 R_s(m,k)f(4k+s)$. The last block lacks its fourth term. Consequently
$$
A_{4m+2}(f)=A_m(T_m f)-b_m(m)R_3(m,m)f(4m+3). \tag{3}
$$
For $m=m_r$, the boundary coefficient has valuation exactly $2r+2$. Indeed $m_r$ has $r$ binary ones, $v_2(B_m)$ equals the number of binary ones of $m$, and $t+1=2m+1$ is odd.

Let $\mathcal L$ consist of functions from the nonnegative integers to $\mathbb Z_2$ that are constant modulo 2 and satisfy $v_2(f(k')-f(k))\ge v_2(k'-k)$ when $k'\ne k$. Write $d=v_2(k'-k)$. From the four ratios,
$$
v_2(\Delta R_s)\ge d+2,\qquad
v_2\left(\Delta\sum_s R_s\right)\ge d+3, \tag{4}
$$
where $\Delta$ takes the difference at $k',k$. For the first assertion, each squared odd linear factor of even slope has differences divisible by $2^{d+2}$, also after inversion. The factor 4 gives this estimate directly for $R_2$. For the second assertion, group the sum as $R_0(1+R_1/R_0)+R_2(1+((4t+5)/(4k+3))^2)$. The parentheses are even, and the squares of odd factors of slope four have differences divisible by $2^{d+3}$.

The two odd $R_s$ and the common parity of $f$ give $T_m f\equiv0\bmod2$. Differences of $f(4k+s)$ have valuation at least $d+2$. Hence $T_m f/2\in\mathcal L$ for $f\in\mathcal L$. Induction in (3), retaining the boundary of valuation $2r+2$, gives
$$
A_{m_r}(\mathcal L)\subseteq2^r\mathbb Z_2. \tag{5}
$$

## Two consecutive transfers

Let $J_m=T_m 1+2$ and $G_m=T_m J_{4m+2}$. We claim that for $m\equiv2\bmod8$,
$$
G_m\in32\mathcal L. \tag{6}
$$
First $J_m\equiv4\bmod8$ because $R_0,R_1$ are odd squares and $R_2\equiv R_3\bmod8$. By (4), $v_2(\Delta J_m)\ge d+3$. In $\Delta G_m$ the changes in the $J_{4m+2}(4k+s)$ terms contribute multiples of $2^{d+5}$. For changes in $R_s$, split $J_{4m+2}$ as $4+(J_{4m+2}-4)$ and apply the two bounds of (4). This proves $v_2(\Delta G_m)\ge d+5$.

It remains to show $G_m(0)\equiv G_m(1)\equiv0\bmod64$. The required values are
$$
\begin{aligned}
(R_s(m,0))_{s=0}^3&\equiv(1,9,4,4)\pmod{16},\\
(R_s(m,1))_{s=0}^3&\equiv(9,1,0,0)\pmod{16},\\
(J_{4m+2}(i))_{i=0}^7&\equiv(4,28,52,12,36,60,20,44)\pmod{64}.
\end{aligned}
$$
Here $h(i)^2$ is periodic modulo 32 with period 8, so $U_m(k)^2\bmod32$ depends only on $m\bmod8$ for fixed $k$. For the first two lines one can therefore use $m=2$. In the last line $U_{4m+2}(i)^2$ is multiplied by an even factor, and $4m+2\equiv10\bmod32$. All remaining rational factors squared are unchanged modulo 64 on replacing $4m+2$ by 10. This gives the displayed finite calculation. The two dot products are 512 and 384 modulo 64, respectively. Thus (6) follows from the difference bound by comparing any $k$ to its parity representative.

Now write $m=m_{r-1}$, $L=m_r$ for $r\ge2$. Applying (3) twice to the left side of (2) gives $A_m(G_m)$ and two boundary corrections. Their valuations are at least $2r+2$ and $2(r-1)+2+2$ respectively, the latter using $4\mid J_L$. Both are at least $r+4$. By (5) and (6), $v_2(A_m(G_m))\ge r-1+5=r+4$. The initial recurrence at $r=1$ follows from $A_2(1)=46$ and $A_{10}(1)\equiv4\bmod32$. This proves (2).

## The remaining binary unit

From the product for $U$,
$$
\frac{B_{4n-1}}{2B_n}=U_n(n)\frac{n}{8n-1}.
$$
For $n\equiv3\bmod8$, the reduction $h(i)\equiv3(2i-1)\bmod8$ has period four. The complete periods in the product cancel, leaving $U_n(n)\equiv U_3(3)\equiv3\bmod8$. Thus $B_{n_{r+1}}/(2B_{n_r})\equiv-1\bmod8$ for $r\ge1$, since $n_{r+1}=4n_r-1$. Equation (2) shows that $A_{m_r}(1)/2^r$ changes sign modulo 8 at the same step. The units at $r=1$ give
$$
n_1\frac{B_{n_1}}{2^2}\frac{A_{m_1}(1)}{2}=3\cdot5\cdot23\equiv1\pmod8.
$$
Their product stays 1 modulo 8 because $n_r\equiv3\bmod8$. Andersen's identity now gives (1).

The script **python tools/check_towers82.py** checks the finite residues and evaluates a separate sample of the sums. The all-height conclusion uses (2)–(6).

## A uniform result for odd primes

The following is a second proposed proof, for one fewer digit than the conjectured precision at **every** odd prime. Put $F(n)=\sum_{k=0}^{n-1}(21k+8)B_k^3$. For $p$ odd and $a>0$ with $p^a\equiv1\bmod3$ we obtain
$$
F((2p^a+1)/3)\equiv8p^a\pmod{p^{a+3}}. \tag{7}
$$
We also give a finite obstruction for the last digit.

### A discrete antiderivative

Let $m$ be any positive integer, $q=3m+1$, $C=\binom{2m}m$, and $w_m(k)=\binom{2m}{m+k}/C$ for $-m\le k\le m$. Then
$$
\frac{F(2m+1)}{8q}
=\prod_{i=1}^m\left(1-\frac{q^2}{i^2}\right)^2
\left(1-2q^2\sum_{k=1}^m\frac{w_m(k)^2}{k^2-q^2}\right). \tag{8}
$$

Indeed take the polynomial $V$ of degree at most $4m+1$ with $V(0)=0$ and $V(y+1)-V(y)=\binom{y}{2m}^2$. Its existence and uniqueness follow by taking finite differences in the binomial basis. Since the right side has double zeros at $0,\ldots,2m-1$, all the values $V(j)$ for $0\le j\le2m$ are zero and the derivatives there equal a common constant $c$. With $D(t)=\prod_{j=-m}^m(t-j)$, partial fractions give
$$
\frac{V(m+t)}{D(t)^2}=\sum_{j=-m}^m \frac{c}{D'(j)^2(t-j)}.
$$
The numerator is of lower degree than the denominator and the apparent double poles are simple. The leading coefficient of $V$ is $1/((4m+1)(2m)!^2)$. Comparing coefficients at infinity and using
$$
\sum_{j=-m}^m D'(j)^{-2}=\frac{1}{(2m)!^2}\binom{4m}{2m}
$$
by Vandermonde gives $c=1/((4m+1)\binom{4m}{2m})$. On the other hand
$$
V(m+q)=\sum_{k=0}^{2m}\binom{2m+k}{k}^2,\qquad
4(2m+1)B_{2m+1}c=8.
$$
Substitution in the Andersen identity and pairing $j,-j$ proves (8).

### A polynomial congruence

Let $p>3$, $l=\lfloor p/3\rfloor$ and $b=p-1-2l$. Then
$$
Y_l:=\sum_{k=1}^l\frac{1+w_l(k)^2}{k^2}\equiv0\pmod p. \tag{9}
$$
In $\mathbb F_p[X]$ take $P(X)=\prod_{i=l+1}^{p-l-1}(1+X/i)$. It satisfies $P(-X)=P(X)$ since the index interval is stable under $i\mapsto p-i$. For $1\le k\le l$,
$$
P(k)=\prod_{j=1}^k\frac{p-l-1+j}{l+j}\equiv(-1)^k w_l(k)\pmod p.
$$
It vanishes at all remaining nonzero residues other than $\pm1,\ldots,\pm l$. Consequently
$$
2\sum_{k=1}^l w_l(k)^2/k^2
=\sum_{t\in\mathbb F_p^\times}P(t)^2/t^2
=-[X^2]P(X)^2=\sum_{i=l+1}^{p-l-1}i^{-2}
=-2\sum_{k=1}^l k^{-2}
$$
in $\mathbb F_p$. The coefficient extraction uses $2b-2<p-1$ and $p>3$. This proves (9).

### First heights and the missing digit

For $p\equiv1\bmod3$ take $q=p$, $m=l$. Expanding (8) gives
$$
F(2m+1)/(8p)\equiv1-2p^2Y_l\pmod{p^4}.
$$
Thus (9) supplies (7) at height one. The remaining condition for (iii) at this prime is exactly $Y_l\equiv0\bmod p^2$.

For $p\equiv2\bmod3$ put $q=p^2$, $c_0=2l+1$, $m=pl+c_0$. Then $2m=pc_0+l$, and $v_p(C)=1$. For $k=pt$, $1\le t\le l$, the coefficient $\binom{2m}{m+pt}$ also has valuation one and
$$
w_m(pt)\equiv \frac{l!^2}{(l+t)!(l-t)!}=w_l(t)\pmod p.
$$
Indeed $(pj+i)!/p^j\equiv(-1)^j j!i!\bmod p$ for $0\le i,j<p$, and the lower digits of $m\pm pt$ are both $c_0$. Define the integral quantity
$$
Z_p=\sum_{t=1}^l\frac{1+w_m(pt)^2}{t^2}
+\frac{p^2}{C^2}\sum_{\substack{1\le k\le m\\p\nmid k}}\frac{\binom{2m}{m+k}^2}{k^2}.
$$
Expansion of (8) at this height gives
$$
F(2m+1)/(8p^2)\equiv1-2p^2 Z_p\pmod{p^4}. \tag{10}
$$
For the first product, only $p\mid i$ matters modulo $p^4$. In the second factor, for $p\nmid k$ the multiplier $w_m(k)^2$ has valuation at least $-2$, so replacing $k^2-p^4$ by $k^2$ costs at least six digits of absolute valuation in the normalized expression. For $k=pt$ the corresponding error has valuation at least four.

The first sum defining $Z_p$ is zero modulo $p$ by (9). Write $m+k=pj+i$. The binomial in the remaining sum reduces to $\binom{c_0}j\binom li$ by Lucas' theorem. Its nonzero contributions lie exactly in $l+1\le j\le c_0$, $0\le i\le l$. This rectangle automatically excludes $p\mid k$, since $i<c_0$. The sum modulo $p$ therefore splits into a factor depending on $i$ and
$$
\sum_{j=l+1}^{c_0}\binom{c_0}j^2=\tfrac12\binom{2c_0}{c_0}\equiv0\pmod p.
$$
Here $c_0$ is odd and $p<2c_0<2p$. Hence $Z_p\equiv0\bmod p$. This proves (7) at height two. By (10) the remaining condition for (iii) at this prime is precisely $Z_p\equiv0\bmod p^2$.

For clarity, the [height argument](TOWERS_81.md#sun19-021-and-the-two-thirds-cutoff) propagates (7) as well. In the split case the difference between consecutive cutoffs after multiplying the preceding one by $p$ lies in $p^{3a}\mathbb Z_p$, enough for $a\ge2$. In the other case the height-two input in (4) of that argument now lies in $p^5\mathbb Z_p$, which still puts the braces in $p^2\mathbb Z_p$ after removing $p^3$. The same digit and carry calculation therefore gives $L_{2r}-p^2 L_{2r-2}\in p^{3r+2}\mathbb Z_p$ for $r\ge2$. Since $3r+2\ge2r+3$, induction proves (7). The stronger height argument applies unchanged if the displayed conditions on $Y_l,Z_p$ are met.
