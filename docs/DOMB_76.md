# The denominator 64 in Sun 2019, No. 76

[Priority decision](PRIORITY_90.md#sun19-076) · [Original collection](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · [Finite checks](../tools/check_domb_76.py)

**What appeared earlier.** [Kevin Calderon, *Supercongruences for Domb numbers*](https://arxiv.org/abs/2610.04772) explicitly cites No. 76. [Corollary 1.2](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2) states the ordinary sum for $p>5$. It does not display the second sum with denominator $64^n$. The comparison below deduces that second formula from Calderon and [Frits Beukers, *Supercongruences using modular forms*, v3](https://arxiv.org/abs/2403.03301v3). Deducibility from those papers does not date an explicit announcement of the second formula.

**Two routes to the full statement.** The deduction below is independent of [HexagonMath 2612.08173v1](https://hexagonmath.org/2612.08173v1). The [catalogue entry](TRUNCATED_PERIODS.md#sun19-076) records the separate argument using Theorem 14.4 of that preprint and direct evaluations at 5 and 13. The [test script](../tools/check_domb_76.py) uses the defining binomial sum to check both residues and the coefficient reversal for all 93 primes from 5 through 499. These include 20 and 22 primes in the two split classes, 50 inert primes and the ramified prime 5. The finite checks supplement the argument for arbitrary primes.

## Normalization

Write

$$
D_n=\sum_{j=0}^n\binom nj^2\binom{2j}j\binom{2n-2j}{n-j},
\qquad B_p(t)=\sum_{n=0}^{p-1}D_n(-t)^n.
$$

We need $B_p(-1/64)\equiv B_p(-1)\pmod{p^2}$ for every prime $p>3$, together with the values specified by Sun. At $p=5$ the two residues are both $5$ modulo $25$. Take $p>5$ below.

## Split primes

By [Beukers, §9.7](https://arxiv.org/pdf/2403.03301v3#page=30), the twisted series has parameter

$$
t(\tau)=\left(\frac{\eta(2\tau)\eta(6\tau)}{\eta(\tau)\eta(3\tau)}\right)^6,
\qquad \Gamma=\Gamma_0(6)+\langle 3\rangle .
$$

[Calderon’s Lemma 3.2](https://arxiv.org/html/2610.04772v1#S3.Thmtheorem2) gives $t(\tau_0)=-1$ for $\tau_0=(3+\sqrt{-15})/24$. Applying the eta inversion formula $\eta(-1/z)=\sqrt{-iz}\,\eta(z)$ to the four factors gives $t(-1/(6\tau))=1/(64t(\tau))$. Hence

$$
\alpha=-1/(6\tau_0)=(-3+\sqrt{-15})/6,\qquad
t(\alpha)=-1/64.
$$

For either split class write $p=e x^2+(15/e)y^2$ with $e=1$ or $3$ as in Calderon’s Theorem 1.1. Set $c=6y$ and $d=ex+3y$. Then $6\mid c$, $e\mid d$ and

$$
\pi=c\alpha+d=ex+y\sqrt{-15},\quad
\pi\bar\pi=ep,\quad 6|\alpha|^2=4,\quad
(6/e)(\alpha+\bar\alpha)=-6/e.
$$

Choose the sign of $y$ so that $\pi$ is a $p$-adic unit. This is possible since the norm has valuation one at a split prime. The parameter is $p$-integral. For $e=3$ the matrix with rows $(3,-2)$ and $(6,-3)$ has determinant 3 and fixes $(3+\sqrt{-3})/6$. At that point the nonvanishing weight-two eta quotient of §9.7 has $(6\tau-3)^2=-3$, giving $\chi(W_3)=-1$ as in [Calderon’s Lemma 3.5](https://arxiv.org/html/2610.04772v1#S3.Thmtheorem5). For the identity take $\chi(W_1)=1$.

Thus [Beukers, Theorem 1.16](https://arxiv.org/pdf/2403.03301v3#page=7) gives $B_p(-1/64)\equiv \chi(W_e)\pi^2/e\pmod{p^3}$. Since $\bar\pi$ is divisible by $p$, the identity $\pi^2+\bar\pi^2=(2ex)^2-2ep$ gives, modulo $p^2$,

$$
B_p(-1/64)\equiv
\begin{cases}
4x^2-2p & (p=x^2+15y^2),\\
2p-12x^2 & (p=3x^2+5y^2).
\end{cases}
$$

These are the two split values of $B_p(-1)$ in Calderon’s Theorem 1.1.

## Inert primes

Reducing the defining sum of $D_{p-1}$ modulo $p$ leaves only $j=(p-1)/2$. For all other indices one central binomial coefficient has a carry. The surviving term is $\binom{p-1}{(p-1)/2}^4\equiv1$. The Domb recurrence in Calderon’s equation (1.3), also obtained from the differential operator of Beukers §9.7 by removing the twist, gives

$$
n^3D_n=2(2n-1)(5n(n-1)+2)D_{n-1}-64(n-1)^3D_{n-2}.
$$

Set $R_k=64^k D_{p-1-k}$. At $n=p$ the recurrence gives $R_1\equiv4R_0$ modulo $p$. Substitution of $n=p-k+1$ and multiplication by $64^{k-1}$ shows that $R_k$ satisfies the same recurrence modulo $p$ for $2\le k<p$. Since $k^3$ is invertible in this range, $R_k\equiv D_k$. Reversing the sum and using Fermat’s theorem yields

$$
B_p(-1/64)\equiv B_p(-1)\equiv0\pmod p
$$

by the inert part of Calderon’s Theorem 1.1. To obtain the second digit, use [Calderon’s Lemma 2.4, equation (2.9)](https://arxiv.org/html/2610.04772v1#S2.Thmtheorem4). With $\Delta(X)=(1-X)(1-9X)$ and $w(X)=X/\Delta(X)$, the lemma supplies polynomials $A_p,Q_p$ with

$$
\Delta(X)^{p-1} B_p(w(X))
\equiv A_p(X)^2 + p A_p(X)Q_p(X)\pmod{p^2}.
$$

Take a root $x$ of $9X^2+54X+1$ in the integers of an unramified extension of $\mathbb Q_p$. Its discriminant is $2880$, a unit for $p>5$, so a simple root in a finite residue field lifts. The constant term shows $x$ is a unit. Thus $\Delta(x)=-64x$ is a unit and $w(x)=-1/64$. Reduction in the residue field gives $A_p(x)^2=0$, hence $A_p(x)\equiv0\pmod p$. Both terms on the right now vanish modulo $p^2$. Dividing by the unit on the left proves the required inert zero.

This calculation addresses No. 76 at precision $p^2$. The longer comparisons [AT-025](PRIORITY_90.md#at-025) and [EXT-R26-01](PRIORITY_90.md#ext-r26-01) involve additional sums and precision requirements. The calculation does not assign historical priority for those statements.
