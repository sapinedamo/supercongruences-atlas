# Hankel determinants in Sun 80 and 81

> **Earlier scope.** See [Sun 80](HANKEL_85.md) and [Sun 81](SUN81_SECOND.md) for the subsequent congruences and outstanding second digits.

[2019 source, pp. 67–68](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Checks](../tools/check_hankel_81.py) · [Review](REVIEW_81.md)

Both entries have partial results. We prove positivity and parity in 80(i), the first prime digit, 80(ii) for inert primes, and a one-coefficient criterion in the other case. We give a proof proposal for 81(i) and the first digit of 81(ii). The modulo-eight exclusion and general second digits remain.

## Sun 80

Write $B_k=\binom{2k}k$, $C_k=B_k/(k+1)$, $h_n=\sum_k\binom nk^2 C_k$ and $a_n=\sum_k\binom nk^2 k C_k$. Replacing $X^i$ by $(X-c)^i$ in a moment matrix preserves its determinant since both basis changes are unit triangular.

The Catalan numbers are the moments of $\sqrt{(4-x)/x}\,dx/(2\pi)$ on $(0,4)$ by beta integration. With $x$ from this probability law and independent uniform angle $\theta$, $h_n$ is the moment of $|1+\sqrt{x}\exp(i\theta)|^2$, by expanding and averaging. The support is infinite, so the Gram determinant is strictly positive. Modulo two, $\binom nk^2=\binom nk$, hence this Hankel determinant equals the Catalan determinant, which is one. Indeed let $L_{ij}$ count nonnegative walk prefixes from 0 to $2j$ of length $2i$ with steps $\pm1$. Splitting Dyck paths at time $2i$ gives $(C_{i+j})=LL^t$ and $L$ is unit lower triangular. Cutting at time $2i+1$ with endpoints $2j+1$ proves the same for $(C_{i+j+1})$.

### Constant term and rank

Use Laurent variables $u,y$ and put

$$
Q=u+uy+y+1/u+1/(uy)+1/y,\qquad b_j=\operatorname{CT}Q^j.
$$

Take the constant term in $t$ of $(1+t)^n(1+(2+y+1/y)/t)^n$. Extracting the constant term in $y$ gives $h_n+a_n$, and inserting a factor $y$ gives $a_n$. The substitution $t=(1+y)u$ preserves the first constant term and changes the base to $3+Q$. The exponent map $(i,j)\mapsto(i-j,i)$ cycles all six monomials of $Q$. Thus the shifted moments for $a_n,h_n$ are respectively $b_{n+1}/6$ and $b_n-b_{n+1}/6$.

For $p>3$ and $0\le i<p$, $b_{p+i}=0\bmod p$. Indeed $Q^p\equiv Q(u^p,y^p)$, and exponents in $Q^i$ are too small to cancel any term. The shifted $h$ matrix of size $p$ is triangular after column reversal, with diagonal $b_{p-1}$. Its determinant is $(-1)^{(p-1)/2} b_{p-1}\bmod p$. The shifted $a$ matrix has last row and column zero modulo $p$. If $b_{p-1}=0\bmod p$, the last two rows vanish and the determinant is zero modulo $p^2$. Otherwise the leading minor of size $p-1$ is invertible and the Schur complement shows

$$
\det(a_{i+j})_{0\le i,j<p}\equiv0\bmod p^2
\quad\Longleftrightarrow\quad b_{2p-1}\equiv0\bmod p^2.
$$

### Evaluation of the first digit

For $h=(p-1)/2$, expanding first in $u$ gives

$$
b_{p-1}\equiv [y^{p-1}]\big((1-y)^4-12y^2\big)^h.
$$

Indeed the constant term of $(Au+B+C/u)^{p-1}$ modulo $p$ is $(B^2-4AC)^h$, since $\binom{p-1}{2k}\binom{2k}k\equiv\binom hk(-4)^k$. Here $A=1+y,\ B=y+1/y,\ C=1+1/y$. Summing the polynomial over the field gives the negative of the middle coefficient minus one from the leading coefficient. As the quartic has two points at infinity, the middle coefficient is its Frobenius trace modulo $p$.

For $w^2=(1-y)^4-12y^2$ put $X=(w+1-2y)/y^2$. The equation becomes $(X^2-1)y^2+4(X+1)y+10-2X=0$, with discriminant $64(1+((X-1)/2)^3)$. This gives a birational map, by completing the square, to $v^2=1+s^3$. The smooth projective models have the same trace. The trace vanishes for $p\equiv2\bmod3$ since cubing permutes the field. Otherwise it is $2x$ for $p=x^2+3y^2,\ x\equiv1\bmod3$ by the [Jacobi sum argument](DUAL_81.md#a-proposed-proof-of-65).

## Sun 81

Set $g_j=(3j)!/(j!)^3$, $H_m=\det(g_{i+j})_{i,j<m}$, $J_m=\det(g_{i+j+1})_{i,j<m}$, with empty determinants one. Removing the shift by 3 in the definition of $w_n$ leaves moments zero away from $3j$ and equal to $(-1)^jg_j$ there. Group rows and columns by residue modulo three. The zero class gives $H_{m+1}$ and classes 1 and 2 pair off. The diagonal signs cancel and the exchange of equally sized classes of size $r$ gives $(-1)^r$. Thus

$$
W(3m)=(-1)^m H_{m+1}J_m^2,\quad W(3m+2)=(-1)^{m+1}H_{m+1}J_{m+1}^2.
$$

The unpaired dimensions give $W(3m+1)=0$, already reported in Sun's remark. The sequence $g_j$ is the moment sequence of $27XY$ with independent beta variables of parameters $(1/3,2/3)$ and $(2/3,1/3)$ by their moment ratios. This proves strict positivity of both types of minor.

For $j>0$, $6\mid g_j$ by permuting the three equal nonempty parts of an ordered partition. With $s$ the binary digit sum, $v_2(g_j)=3s(j)-s(3j)\ge s(j)$, with valuation one exactly at powers of two. Hence $g_j/6\equiv C_{j-1}\bmod2$ by the factorial formula for Catalan numbers. Factoring 6 from each row in $J_m$ leaves the Catalan determinant modulo two. In $H_{m+1}$ factor from every row except the first. Expansion along the first row modulo two leaves the shifted Catalan determinant. Both are one, proving the positivity and oddness after division by $6^n$ in 81(i).

For 81(ii) take $p=3m+1$. We have $p\mid g_j$ for $m<j\le2m$, so reversal gives $W(p-1)\equiv(-1)^{m/2}g_m^{3m+1}\equiv(-1/p)\binom{2m}m\bmod p$. To identify the sign, use a cubic character reducing to $t^m$ at a prime of the Eisenstein integers over $p$. Its Jacobi sum $J=\sum_t\psi(t)\psi(1-t)$ has norm $p$ by character orthogonality. Indeed in $J\bar J$ substitute $t=sv$ as in the trace argument above. The inner sum of $\psi((1-sv)/(1-v))$ over $v\ne0,1$ is $p-2$ at 1 and $-1-\psi(s)$ otherwise. Modulo $p$ at the chosen prime the sum is zero by degree and its conjugate is $-\binom{2m}m$ by the term of degree $3m$. Also $J\equiv-1\bmod3$. Expand $\zeta_3^i$ to first order at 1, since $(1-\zeta_3)^2$ generates $(3)$, and sum the exponents of the two characters over $t\ne0,1$. Each exponent sum is divisible by three. Consequently $J=(x+3y\sqrt{-3})/2$, $x\equiv1\bmod3$ and $4p=x^2+27y^2$. Unique factorization and the specified residue modulo 3 fix the trace, giving $W(p-1)\equiv-(-1/p)x\bmod p$. The correction modulo $p^2$ does not follow just by reversing the moment matrices.
