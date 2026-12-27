# Sun 2019, Conjecture 81(ii)

[Original statement](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01), p. 68. The argument below gives the first digit and an exact finite-field criterion for the second. It leaves the criterion unproved for general primes. Part (i) is a different assertion. See [Trure Turing's A006077 Hankel determinant project](https://www.trureturing.org/research/sun-a006077-hankel-determinants/) for prior work on the parity and positivity problem.

Let $p=3h+1$ be prime, $s=(-1)^{(p-1)/2}$, $a_j=(3j)!/(j!)^3$, $B=a_h$, and $C=\binom{2h}h$. Define

$$
  g_k=[T^k]\left(\sum_{j=0}^h (a_{h-j}/B)T^j\right)^{-1}
  \quad\text{in }\mathbb F_p.
$$

For Sun's determinant $W(p-1)$ the following congruence holds.

$$
  s W(p-1)\equiv B^p\left(1-3\sum_{k=1}^h k g_k a_{h+k}/B\right)\pmod {p^2}.
$$

Indeed $w_n$ is the moment of $(3-X)^n$ for the linear functional with moments $b_{3j}=a_j$ and $b_{3j+1}=b_{3j+2}=0$. The basis change is triangular with determinant $\pm1$, whose square leaves the Hankel determinant unchanged. Reverse the columns at cost $s$. The resulting Toeplitz matrix has entries $b_{p-1+i-j}$. Its upper triangular part has determinant $B^p$ and inverse with $3k$-th superdiagonal $g_k/B$ modulo $p$. Other positive superdiagonals vanish. Its strictly lower triangular part has $3k$-th subdiagonal $a_{h+k}$ divisible by $p$, since $h+1\le h+k\le 2h<p$. The first-order determinant expansion therefore contributes $(p-3k)g_k a_{h+k}/B$ for each $k$, as claimed.

## Evaluation of the target independently of the determinant

For $4p=x^2+27y^2$ with $x\equiv1\bmod 3$, the target $p/x-x$ is $C\bmod p^2$. Here is a direct proof. Choose an embedding of the Eisenstein integers into $\mathbb Z_p$ and let $\psi$ be the cubic character reducing to $z^{2h}$ with $\psi(0)=0$. Write

$$
 J=\sum_{z\in\mathbb F_p}\psi(z(1-z)).
$$

In $J\overline J$ substitute $z=uv$ with $v$ the variable of the conjugate factor. The $u=1$ contribution is $p-2$. For $u\ne0,1$ the ratio $(1-uv)/(1-v)$ runs through all residues except $1,u$ as $v$ runs over residues other than $0,1$. Thus the remaining contribution is $-\sum_{u\ne0,1}(\psi(u)+\psi(u)^2)=2$. The norm is $p$. The order-three permutation $z\mapsto1/(1-z)$ preserves the summand and has two fixed points of value one. Thus $J\equiv2\bmod 3\mathbb Z[\zeta_3]$, forcing $2J=x+3y\sqrt{-3}$ with $x\equiv1\bmod3$. This fixes the trace for every given representation, since the Eisenstein ring is Euclidean by rounding the two lattice coordinates, and among associates of $J$ and $\overline J$ only the unit $1$ preserves the residue $2$ modulo $3$.

For each nonzero residue choose the lift $t$ satisfying $t^{p-1}=1$. Its cubic character is $t^{2h}$. The character of $1-t$ is congruent modulo $p^2$ to

$$
 (1-t)^{2h}\big(1+2h((1-t)^{p-1}-1)\big).
$$

This follows by lifting $1-t$ to its $p$-th power modulo $p^2$ and expanding. The formula is zero at $t=1$. Summing against $t^{2h}$ and retaining powers divisible by $3h$ gives

$$
 J\equiv (p-1)\left((1-2h)C+4h\binom{5h}h\right)\pmod {p^2}.
$$

Now $5h=2h-1+p$, so with $H_j=\sum_{k=1}^j1/k$,

$$
  \binom{5h}h\equiv\frac C2 (1+p(H_{2h-1}-H_{h-1}))\equiv\frac C2(1+p/(2h))\pmod{p^2},
$$

using $H_{2h}\equiv H_h\bmod p$ by reflection. Therefore $J\equiv-C\bmod p^2$. Its conjugate is $p/J\equiv p/x$ to the same precision. This proves the target identity.

## Remaining finite-field identity

Since $B=C\binom{p-1}h\equiv C(1-pH_h)\bmod p^2$, the first digit of the required determinant follows for every $p\equiv1\bmod3$. Write $q_p(B)=(B^{p-1}-1)/p$. The second digit is equivalent to

$$
 -3\sum_{k=1}^h k g_k \frac{a_{h+k}}{pB}= H_h-q_p(B)\quad\text{in }\mathbb F_p.
$$

The division by $p$ on the left is exact before reduction. The script `verify_hankel81.py` checks this identity by polynomial inversion and also evaluates the original determinant at small primes. The checks do not prove the identity in general.

## A restriction on generalization

For $Q=X+X^{-1}+Y+2Y^{-1}$ take $b_n=\mathrm{CT}\,Q^n$. At $p=5$ we have $b_1=b_{2p-1}=0$ and $B=b_{p-1}=78$ a unit. Nevertheless the determinant of size five is $23\bmod25$, whereas $b_{24}/B\equiv13\bmod25$. These conditions alone do not justify a general unit root quotient formula.
