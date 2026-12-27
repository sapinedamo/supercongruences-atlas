# Two Catalan Hankel determinants

[Sun 2019, No. 80](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · [Original rank and positivity argument](HANKEL_81.md) · [Binary certificate](../tools/partial_review/check_cartier85.py) · [Independent determinant checks](../tools/partial_review/check_moments85.py)

In the notation of the original rank argument, draft XV gives a proposed proof of the all-size assertion, both digits of the inert congruence and all of part (ii). It leaves the second digit in the split case of (i). All claims await independent checking.

## All sizes

Use $Q=u+uy+y+1/u+1/(uy)+1/y$ and $b_j=\mathrm{CT}(Q^j)$. After translation by three the moments are $v_j=b_j-b_{j+1}/6$ and $b_{j+1}/6$. The monic basis with generating function $(1+t)/(1-Xt+t^2)$ satisfies $P_i P_j=\sum_{k=|i-j|}^{i+j}P_k$ by setting $X=z+z^{-1}$. Thus $H(n)$ is the determinant of the matrix with entries $G_{ij}=\sum_{k=|i-j|}^{i+j}m_k$, where $m_k=\mathrm{CT}((1-y)P_k(Q))$.

The three exact binary calculations give:

- $m_0=1$ and all other $m_i$ are even.
- The diagonal $G_{ii}$ repeats $1,3,7,5,1,7,3,5$ modulo eight.
- $m_{8i-3}+m_{8i+1}=2\bmod 4$ for $i\ge1$, with $m_1=0$.

To see why the certificate covers every index, put $D=(1-t)(1-Qt+t^2)$, $L=(1-y)(1+t)D^3$, $M=(1-t)L$. Use numerators $M,L,(1+t^4)M$ over $D^4$. Apply no initial section, the even section, and sections for bits $1,0,0$ respectively. Each subsequent transition multiplies the numerator by $D^4$, keeps exponent parity $(e,0,0)$, subtracts the parity and halves. This follows from $D^8\equiv D(t^2,u^2,y^2)^4\bmod8$. Fold spatial exponents by the rotations $(i,j)\mapsto(i-j,i)$ and swaps. The constant term survives these symmetries. All successors close on 4, 9 and 2 states respectively. The verifier exhausts this finite graph.

Only the identity and transpositions survive modulo eight. The determinant reduces to the diagonal product minus $4\sum_{i<j} G_{ij}/2$. Only $n=4a+1$ gives diagonal product three modulo four. There the product is $3+4a$ modulo eight. In column $j$ the sum above the diagonal has coefficients $\min(k,2j-k)$ on $m_k$, for $1\le k<2j$. Modulo four only odd indices matter. Summing over columns leaves $m_1+\sum_{i=1}^a(m_{8i-3}+m_{8i+1})=2a\bmod4$. Hence $H(4a+1)=3\bmod8$. Every other order gives one or five modulo eight.

## A divided difference on a cubic

Set $R=XYZ$, $u=X/Y$, $y=Y/Z$ and $P_t=R(Q-t)$. Let $\mathcal C$ keep exponents congruent to $-1$ modulo $p$ in all three variables, subtract $p-1$ and divide by $p$. Let $\sigma$ lift Frobenius on cube roots of unity and take $t$ to $t^p$. Evaluate

$$
K(P)=\mathcal C\left(P^{p-1}\frac{P^p-P^\sigma(X^p,Y^p,Z^p)}p\right)\bmod p.
$$

For $P=F(A\mathbf X)$ this equals $(\det A)^{p-1}K(F)(A^\sigma\mathbf X)$ modulo the Jacobian ideal of $P^\sigma$. Indeed the section alone transforms with this determinant factor by reducing exponents in the truncated ring modulo $X^p,Y^p,Z^p$. The discrepancy between $(A\mathbf X)^{[p]}$ and $A^\sigma\mathbf X^{[p]}$ is a multiple of $p$. After division and first-order expansion, the discrepancy contributes only derivatives of $F^\sigma$, which pass through the section and lie in the ideal.

Use the three Fourier coordinates $S,U,V$ with rows $(1,1,1),(1,\omega,\omega^2),(1,\omega^2,\omega)$ for a primitive cube root $\omega$. Then

$$
P_t=(2S^3-U^3-V^3)/9-t(S^3+U^3+V^3-3SUV)/27.
$$

Modulo $t^2$ the ideal is $(S^2,U^2,V^2)$. In the original variables the output is symmetric with no exponent above two. Only multiples of $R$ and $P_0$ occur. The latter die, and $R$ becomes $-SUV/9$. The coefficient of $SUV$ is therefore $-(b_{2p-1}-(2p-1)t b_{2p-2})/(9p)$. At split primes the constant term in $t$ on the diagonal side is zero since $3\nmid 2p-1$. This gives $b_{2p-1}=0\bmod p^2$, proving (ii) by the final row and column.

At inert primes the determinant factor is $-1$. Write $r=(p+1)/6$, $m=4r-1$, $L=\binom{3r}r$. Only powers of the pure cubes contribute through first order in $t$. Before the determinant factor the coefficient is

$$
\frac{(2p-1)!}{p(m!)^3}(2/729)^m (1-t/6)\equiv (1-t/6)/L\pmod{p,t^2}.
$$

The simplification follows from Wilson reflection and $\binom{3r-1}r\equiv(-1)^r\binom{2r}r/4^r$. Comparing both coefficients gives $b_{2p-1}=9p/L$ and $b_{2p-2}=-3p/(2L)$ modulo $p^2$. Taking the first variation at exponent $p-1$ gives $b_{p-2}\ne0\bmod p$. The final cofactor is $(-1)^{(p-1)/2}$ modulo $p$. Consequently the inert determinant is $-3p(-1)^{(p-1)/2}/L$ modulo $p^2$.

## Split case left open

For $p=x^2+3y^2$ and $x\equiv1\bmod3$ define $d_i$ by inverting $\sum_{i=0}^{p-1}v_{p-1-i}T^i$ modulo $(p,T^p)$. After reversing columns, the strictly lower triangular part is divisible by $p$. The trace of the first correction has $p-i$ entries of offset $i$. The remaining assertion is equivalent to

$$
\sum_{i=1}^{p-1}i d_i v_{p-1+i}/p\equiv ((2x)^{p-1}-1)/p+1/(4x^2)\pmod p.
$$

The divisions by $p$ precede reduction. The checks at 12 split primes through 103 are finite evidence only.
