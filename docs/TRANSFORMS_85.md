# Square sums at reciprocal parameters

* [Sun 6.7](https://arxiv.org/abs/1512.00712v5) has a proposed proof of all seven formulas in Corollary B. The first two congruences are exactly the case n = 1 of the next entry.
* [Sun 2019, No. 18](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) has a proposed proof for both denominators, all positive n and all primes p > 3 in Theorem A. The two-coordinate differential argument covers small prime-to-p factors. Section 6 removes this restriction by induction using bivariate Laurent polynomials.
* These are overlapping statements. No priority is claimed. Run `python3 verify_transforms.py` to reproduce the finite table and the supplementary tests.

## From small multipliers to every positive integer

Let $a=(1+d)/2$, $c=(d-1)/4$, $T(X)=a+c(X+X^{-1})$, $F=T(X)T(Y)$ and $G_m(Z)=\sum_{i<m}Z^i$ for $d=3,1/3$. The square sum is $S_m=\mathrm{CT}\ G_m(F)$. Write $\chi=(-1/p)$, $q=p^r$ and $F_q=F(X^q,Y^q)$. The section $C_q$ keeps both exponents divisible by $q$ and divides them by $q$. Define

$$
 B_{r,j}=C_q\left(G_q(F)(F^q-F_q)^j\right),\qquad
 D_{r,j}=B_{r,j}-\chi B_{r-1,j}.
$$

The support lies in $[-j,j]^2$. Expansion gives $S_{qm}-\chi S_{qm/p}=\mathrm{CT}\sum_{j\ge0}D_{r,j}[Z^j]G_m(F+Z)$. Sections 2–5 of XIV treat $2m<p$ at every height, including $m=1,2$. These give the required $2r$ digits for $D_{r,0}$ and the constant term of $D_{r,1}$. For the induction use

$$
 L_{kj}=[Z^j]G_p(F+Z)((F+Z)^p-F_p)^k,\qquad
 D_{r+1,k}=C_p\sum_jD_{r,j}L_{kj}.
$$

Since $v_p(L_{kj})\ge\max(0,k-\lfloor j/p\rfloor)$, the target bound $2r+\max(0,j-2)$ at height $r$ yields $2r+k$ at the next height for $k\ge1$. At level one use $p\mid F^p-F_p$. Only $k=1$ lacks one digit.

Write $K=D_{r,1}/p^{2r-1}$. Inversion and exchange leave three coefficients. For $p\ge11$ using $m=1,2,3,4$ gives $\mathrm{CT}(K F^\ell)=0\bmod p$ for $\ell=0,1,2$. This evaluates one quadratic at three distinct points. At $5,7$ take the constant terms of $K G_p'(F)$ and $K L_{11}/p$ using the already proved cases $m=1,2$ at the next height. The determinants with the central row are $3,2,6,4$ in order $(5,3),(5,1/3),(7,3),(7,1/3)$. Each is a unit. This supplies the missing digit at every height.

[Exact checks](../tools/partial_review/verify_transforms.py) cover the four finite matrices, all seven dual formulas for 24 primes and 610 prime-power instances.
