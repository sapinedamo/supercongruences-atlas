# Multiplier congruences and exceptional comparisons

We use the numbering of [Z.-W. Sun, *Open Conjectures on Congruences*](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) and [Z.-H. Sun, arXiv:1803.10051v7](https://arxiv.org/abs/1803.10051v7). The transfer arguments below are **proposed proofs**. In particular, the extension at 3 and the disc calculation at 5 require independent review. The algebraic identities and bounded polynomial reductions are certificates used in the arguments. The separate tests through 101 and 500 are diagnostics.

| ID | Result of the review | Outstanding part |
|---|---|---|
| SUN19-021 | Theorem F in [B] covers (i)–(ii). Below, (iii) reduces to one height at each odd prime | [Odd-prime final digit](MORE_TOWERS.md). The binary case has a proposed proof |
| SUN19-023 | Theorem G in [B] covers (2.24). Mao's prime evaluation extends below to every multiplier in (2.25) | Prime evaluation in (2.26) |
| SUN19-024 | The unweighted cases have prior coverage. Below, (iii) has a denominator proof and (ii) reduces to one multiplier | Bernoulli evaluation in (ii) at $n=1$ |
| SUN19-025 | The argument below covers (i)–(iii). Proposition 28.14 of [T] supplies (iv) | Independent review |
| SUN19-026 | Part (i) is covered. A cubic endpoint with carries follows below for $p\ge5$ | The extra power of $pn$ and harmonic value in (ii), including the separate prime 3 |
| SUN19-027 | The stated cases in (i) are covered. Below, (ii) reduces to one multiplier | [Prime evaluation supplied](SUN27_82.md). Independent review pending |
| SUN19-029 | Prior results cover both parts | None |
| AT-028, AT-032 | Two literal counterexamples in the inert comparisons | Revised statements would require separate proofs |
| AT-031 | Theorem 26.1 of [T] gives (i) | (ii) |
| AT-040 | The first two displays are covered | Displays 3–9 |

The three public preprints used throughout are

- **[D]** S. Pineda Montoya, [*Stationary digit transfer for factorial ratios and supercongruences at double Hasse roots*](https://hexagonmath.org/pdf/2612.00906v1), §§2–4, 6 and 8, Appendix A.
- **[B]** S. Pineda Montoya, [*Supercongruences for factorial blocks at complex multiplication parameters*](https://hexagonmath.org/pdf/2612.00907v1), especially Proposition 5.1 and §§9–11.
- **[T]** S. Pineda Montoya and V. Menđušić, [*Supercongruences for Apéry-like sequences and truncated periods*](https://hexagonmath.org/pdf/2612.08173v1), §§12, 14–15 and 26–28.

See [the chronological record](SUN2019.md) and [the Apéry-like record](PRIORITY.md) for earlier work by clause. No priority claim follows from the absence of a located reference.

## SUN19-021 and the two-thirds cutoff

**Proposed height reduction.** For each odd prime $p\ne3$, it suffices to prove part (iii) at the least admissible exponent, namely 1 if $p\equiv1\pmod3$ and 2 if $p\equiv2\pmod3$. This gives, in particular, the full towers at 5 and 7.

Write $B_j=\binom{2j}j$, $g(j)=B_j^3$, $f(j)=21j+8$, $F(n)=\sum_{j<n}f(j)g(j)$, $t_a=\lfloor2p^a/3\rfloor$, and $L_a=F(t_a+1)$. The input from [Theorem F of B](https://hexagonmath.org/pdf/2612.00907v1#page=5) is
$$
E(n)=F(pn)-pF(n)\in p^4n^4g(n)\mathbb Z_p.
$$
At 5 use the paragraph **The regular cubic at five** in [B, §12.2], which proves this inclusion even though the stronger residue in (i) excludes 5.

For $0\le j<p$ let $D_j(M)=g(pM+j)/g(M)$. Cancellation in the factorials gives
$$
\frac{B_{pM+j}}{B_M}=
\frac{B_{pM}}{B_M}
\frac{\prod_{i=1}^{2j}(2pM+i)}{\prod_{i=1}^j(pM+i)^2}.
$$
The first quotient is 1 modulo $p^2$ by deleting the multiples of $p$ and grouping the other factors into complete blocks, since $\sum_{i=1}^{p-1}1/i\equiv0\pmod p$. Thus $D_j(M)$ modulo $p^2$ depends only on $M\bmod p$. For $j>p/2$ write
$D_j(M)=p^3(2M+1)^3U_j(M)$. Then $U_j(M)$ is a unit and is independent of $M$ modulo $p$, by extracting the single numerator factor with $i=p$.

If $p\equiv1\pmod3$, all digits of $t_a$ equal $c=2(p-1)/3$. For $a\ge2$ put $M=t_{a-1}$. Adding $M$ to itself gives $a-1$ carries, and so does adding $M+1$ to itself, since $c+1<p$. Therefore
$$
L_a-pL_{a-1}=E(M+1)-g(M)\sum_{j=c+1}^{p-1}f(pM+j)D_j(M)
\in p^{3a}\mathbb Z_p.
$$
As $3a\ge a+4$, induction proves the reduction.

For $p\equiv2\pmod3$, put $h=(2p-1)/3$, $l=(p-2)/3$. The digits of $t_{2r}$ alternate $h,l$ from left to right. Write $M=t_{2r-2}$, $N=pM+h=t_{2r-1}$ and
$$
V(N)=\sum_{j=l+1}^{p-1} f(pN+j)D_j(N),\quad
Z(M)=\sum_{j=h+1}^{p-1} f(pM+j)U_j(M).
$$
Subtracting the two tails of the complete prefixes gives the exact identity
$$
L_{2r}-p^2L_{2r-2}
=E(N+1)+pE(M+1)-g(M)p^3(2M+1)^3
\{U_h(M)V(N)+pZ(M)\}. \tag{4}
$$

Assume the assertion at height 2. With $r=1$, $M=0$, $N=h$, $L_0=8$, the left side of (4) is in $p^6\mathbb Z_p$. The endpoint terms are in $p^5\mathbb Z_p$ since $B_{h+1}$ has a carry. Hence $U_h(0)V(h)+pZ(0)\equiv0\pmod{p^2}$, so $V(h)\equiv0\pmod p$. For arbitrary $r$, $V(N)\equiv V(h)\pmod{p^2}$, $U_h(M)\equiv U_h(0)\pmod p$ and $Z(M)\equiv Z(0)\pmod p$. Consequently the braces in (4) are in $p^2\mathbb Z_p$ for all $r$.

The digits $h$ generate carries and $l$ stops them, even after incrementing the last digit of $M$ or $N$ by one. Thus $v_p(g(M))=v_p(g(M+1))=3(r-1)$ and $v_p(g(N+1))=3r$. For $r\ge2$ the three terms on the right of (4) have valuations at least $3r+4,3r+2,3r+2$. Each is at least $2r+4$. This proves the induction for even exponents and finishes the reduction.

At 5 the check is $F(17)\equiv200\pmod{5^6}$, and at 7 it is $F(5)\equiv56\pmod{7^5}$. In both cases all admissible heights now follow. The [further analysis](MORE_TOWERS.md) addresses the binary case and the first heights at odd primes.


## SUN19-029

In (i), $p=7$ belongs to neither stated branch. For $p\equiv3,5,6\pmod7$, [Z.-H. Sun, Theorem 5.2, p. 18](https://arxiv.org/pdf/1012.3898#page=18) gives zero modulo $p^2$. For $p\equiv1,2,4\pmod7$, [Z.-H. Sun and D. Ye, Theorem 1.8, p. 5](https://arxiv.org/pdf/2408.09776v4#page=5) gives the ordinary evaluation modulo $p^3$. Discarding its term divisible by $p^2$ gives $4x^2-2p$ as required.

For (ii), set $g_k=(4k)!/(k!)^4=\binom{2k}k^2\binom{4k}{2k}$. Write $S(n)$ and $V(n)$ for the sums of $(35k+8)g_k/81^k$ through $n-1$ and $(n-1)/2$ respectively, taking $n$ odd in the latter. [Theorem E(2)–(3), p. 4](https://hexagonmath.org/pdf/2612.00907v1#page=4) gives

$$
\frac{81^n(S(pn)-pS(n))}{(pn)^4g_n}\equiv52B_{p-3}\pmod p,
\qquad
\frac{V(pn)-pV(n)}{p^2n(2n-1)g_{(n-1)/2}}\in\mathbb Z_p.
$$

The first is (2.30). Multiplication of the second by $2n-1$ gives exactly the integrality claimed, even when that factor is divisible by $p$. Taking $n=p^{a-1}$ shows that the normalized half sums at heights $a$ and $a-1$ agree modulo $p^a$. For $a\ge2$ it suffices to use the height-one value $V(p)/p\equiv8+8pq_p(3)=8\cdot3^{p-1}\pmod{p^2}$.

For the half sum see [Theorem C.4, p. 95](https://hexagonmath.org/pdf/2612.00907v1#page=95) and [Corollary C.5 and its proof, pp. 98–99](https://hexagonmath.org/pdf/2612.00907v1#page=99). At 5 and 7 the proof computes $(V(p)-8p)/p^2$ as $104/243$ and $264952/177147$, respectively. For the full sum see [Theorem C.7, p. 102](https://hexagonmath.org/pdf/2612.00907v1#page=102) and [Corollary C.9, p. 107](https://hexagonmath.org/pdf/2612.00907v1#page=107).

## Exact comparisons in the 2018 list

Write $D_d(b)=\sum_{k=0}^{p-1}g_d(k)b^{-k}$ with

$$
g_3(k)=\binom{2k}k^2\binom{3k}k,\quad
g_4(k)=\binom{2k}k^2\binom{4k}{2k},\quad
g_6(k)=\binom{2k}k\binom{3k}k\binom{6k}{3k}.
$$

Write $W_n=\sum_{3j\le n}\binom n{3j}\binom{2j}j\binom{3j}j(-3)^{n-3j}$.

### AT-028

[Conjecture 4.17(ii), p. 21](https://arxiv.org/pdf/1803.10051v7#page=21) includes $p=47$, which is 5 modulo 7. In the order of its five entries, the residues modulo $47^3=103823$ are

| $W$ at $-27$ | Quartic at $81$ | Quartic at $-3969$ | Sextic at $(-15)^3$ | Binomial value |
|---:|---:|---:|---:|---:|
| 64061 | 64061 | 64061 | **81733** | 64061 |

All entries include the printed factors. Since $752=16\cdot47$, first evaluate $D_6((-15)^3)\equiv2907044\pmod{47^4}$. Divide by 47, then multiply by $-375\left(\frac{-15}{47}\right)/16$. The last entry is $45\cdot47^2/(256\binom{18}{6}^2)$. The difference is $8\cdot47^2$, of valuation exactly two. This refutes the printed chain. It leaves the ordinary part (i) of [T, Theorem 26.1] intact. Excluding 47 alone would still leave a universal assertion to prove.

### AT-032

The [previously recorded discrepancy](CHECKS.md#at-032) in [4.21(ii), pp. 22–23](https://arxiv.org/pdf/1803.10051v7#page=22) survives exact cancellation. At $p=23$, $D_3(-192)$ is 4761 and $(800/161)\left(\frac{10}p\right)D_6(-12288000)$ is 1058 modulo 12167. The factor $161=7\cdot23$ requires one extra input digit. The difference is $7\cdot23^2$.

### AT-031 and AT-040

[Theorem 26.1 of T](https://hexagonmath.org/pdf/2612.08173v1#page=219) settles the ordinary clause of 4.20 with the factorial evaluations cited there. For 4.20(ii) the explicit target is $5p^2/(12\binom{(p-3)/2}{(p-3)/4}^2)$. The script checks all four sums against that target at each of the 11 admissible primes through 101.

For 4.29, [V. J. W. Guo](https://arxiv.org/abs/1404.6978) gives the lower precision of the Franel sum, [G.-S. Mao](https://arxiv.org/abs/2111.08778) gives its fourth digit, and [Theorem 27.1 of T](https://hexagonmath.org/pdf/2612.08173v1#page=225) gives the second display. For the other seven sums the tests use

$$
\sum_{k=0}^{p-1}(Ak+C)\binom{2k}kW_k b^{-k}\equiv Cp\left(\frac{s}{p}\right)\pmod{p^2}.
$$

| $b$ | $A$ | $C$ | $s$ |
|---:|---:|---:|---:|
| 8 | 7 | 3 | −2 |
| 54 | 7 | 2 | −3 |
| −44 | 14 | 3 | −11 |
| −108 | 38 | 7 | −3 |
| 243 | 133 | 26 | −3 |
| −972 | 602 | 85 | −3 |
| −5292 | 4154 | 481 | −3 |

The script verifies 166 eligible pairs with $3<p\le101$, omitting $p\mid b$. Neither test establishes a general congruence.

## Proposed multiplier lemma

Put $N=108$ for $d=3$ and $N=256$ for $d=4$, $w=1/b$, $z=Nw$, $f(x)=Ax+C$ and $S(n)=\sum_{k<n}f(k)g_d(k)w^k$. Let $\chi=\left(\frac{s}{p}\right)$.

| $d$ | $b$ | $A$ | $C$ | $m$ | $s$ | primes $p\ge5$ dividing $b-N$ |
|---:|---:|---:|---:|---:|---:|---|
| 3 | −192 | 5 | 1 | 3 | −3 | 5 |
| 4 | −1024 | 20 | 3 | 5 | −1 | 5 |
| 4 | −12288 | 28 | 3 | 9 | −3 | 7 |
| 4 | 20736 | 10 | 1 | 10 | −2 | 5 |
| 4 | −82944 | 260 | 23 | 13 | −1 | 5, 13 |
| 3 | −27 | 15 | 4 | 15 | −3 | 5 |
| 3 | 8 | 10 | 3 | 2 | 1 | 5 |
| 3 | 216 | 6 | 1 | 6 | −3 | none |

**Claim.** For every prime $p\ge5$ and every $n\ge1$,

$$
R(n)=\frac{b^n(S(pn)-\chi p S(n))}{(pn)^3g_d(n)}
\in\mathbb Z_p,\qquad R(n)\equiv R(1)\pmod p. \tag{1}
$$

For $b=-1024$ at $p=3$ we need only
$S(3n)-\gamma S(n)\in3n^3g_4(n)\mathbb Z_3$ for some $\gamma\in3\mathbb Z_3$.

### Algebraic certificates

Set $t=\sqrt{1-z}$, taking $t=-5/4$ for $b=-192$, and $\tau=(1-t)/2$. Use the models in [D, §6.2] and [T, §12.2]. For the translated equation $Y^2=x^3+Px+Z$ the coefficients are

$$
(P,Z)=
\begin{cases}
(\tau/54-1/48,\ \tau^2/2916-\tau/648+1/864)&d=3,\\
(\tau/4-1/3,\ 2/27-\tau/12)&d=4.
\end{cases}
$$

Put $\eta=dx/Y$, $\theta=z\,d/dz$ and $\Delta=4P^3+27Z^2$. Then $\theta\tau=\tau(1-\tau)/t$ and reduction modulo exact differentials gives $\nabla_\theta\eta=(u+vx)\eta$ with

$$
u=-\frac{2P^2\theta P+9Z\theta Z}{2\Delta},\qquad
v=\frac{9Z\theta P-6P\theta Z}{2\Delta}.
$$

Take $\alpha^2=-m$. The routine **check** in [verify_towers_81.py](../tools/verify_towers_81.py) constructs monic coprime $U,B$ of degrees $m,m-1$ over $\mathbb Q(t)$ and verifies the polynomial identity

$$
(x^3+Px+Z)(U'B-UB')^2=B(U^3+m^2PUB^2-m^3ZB^3). \tag{2}
$$

Solve successively for $h_j$ from $(1+Pq^2+Zq^3)(h-qh')^2=h^3+m^2Pq^2h-m^3Zq^3$ with $h_0=1,h_1=0$, through $2m-1$. The multiplier of the new coefficient in left minus right is $-(2j+1)$. Determine $B^*(q)$ of degree at most $m-1$ and constant one by making $[q^j]B^*h=0$ for $m<j<2m$. Reverse $B^*$ and the degree-$m$ truncation of $B^*h$ to get $B,U$. Only (2), the degrees, coprimality and the following eigenline check are needed.

Write $X=U/B$, $\rho=-[x^{m-2}]B$. Equation (2) gives the endomorphism $(X/\alpha^2,X'Y/\alpha^3)$. The normalized quotient calculation in [T, pp. 105–106] gives $[X\eta]=[(mx-\rho)\eta]$ by summing translations by kernel points. Hence $\eta$ has eigenvalue $\alpha$ and $\nu=\nabla_\theta\eta-\ell\eta$ has eigenvalue $-\alpha$, where $\ell=u+v\rho/(2m)$. The eight exact values of $\ell$ in table order are $-1/10,-3/40,-3/56,-1/20,-23/520,-2/15,-3/20,-1/12$. Each equals $-C/(2A)$, so $f(\nabla_\theta)\eta^2=2A\eta\nu$. This mixed line has the same rational coordinates on conjugate sheets. Finally $-m(1-z)/s$ is a nonzero rational square in each row.

### Transfer at a regular prime

In the restricted series ring $\mathcal A=\mathbb Z_p\langle x\rangle$ use [D, §§2–4]

$$
H=(x+1/2)(x+1/d)(x+1-1/d),\qquad K_aQ=x^3Q(x)-NaH(x)Q(x+1),
$$

$$
T_wf=\sum_{r=0}^{p-1}w^r\Phi_r(x)f(px+r),\qquad
\Phi_r(j)=g_d(pj+r)/g_d(j)\quad(j\ge0).
$$

For $p\ge5$ the required digit estimates are $\Phi_0\in1+p^3x\mathcal A$, $v_p([x^j]\Phi_0)\ge j/2$ and $v_p([x^j]\Phi_r/\Phi_0)\ge j$, with coefficient extraction applied to the entire ratio. These are [D, Lemma 2.2, Corollary 2.5 and Appendix A]. To include $d=3$ at 5 and 7 in Appendix A, use the factorial factors $2,3,1$ with weights $1,1,-5$. In the zero digit the substitutions $x\mapsto2x,3x$ preserve the bounds in Lemma A.2. In the other digits the numerator multiples of $p$ have multiplicity $\lfloor2r/p\rfloor+\lfloor3r/p\rfloor$, exactly $v_p(g_3(r))$ since $3r<p^2$. The remaining factors are $(1+pux)^{\pm1}$ with integral $u$. The comparison proof in Lemma A.3 applies because the exponent denominators divide 6, the four punctures are distinct, and the cubic discriminant is a unit away from $\tau=0,1,\infty$. A regular nonzero Teichmüller class exists at each prime.

When $1-z$ is a unit, both quadratic extensions are unramified by the table. The comparison of [D, Lemmas 6.1, 6.4, 8.1] identifies closed transfer projectively with inverse symmetric-square crystalline Frobenius. The endomorphism extends by good reduction. Frobenius preserves or exchanges its eigenlines according to $\left(\frac{-m}p\right)$. Consequently the mixed row has an eigenvalue $\gamma$ with $\gamma^2=p^2$ by the Gram identity. For clarity, [T, (M4), pp. 106–107] computes the determinant at the Teichmüller lift $a$ of $w$. The determinant divided by $p^3$ before closing is

$$
(1-Nw)^{3(p-1)/2}
\left(\frac{1-Nw^p}{(1-Nw)^p}\right)^{3/2}
$$

with the second factor congruent to one. At $a$ its square is one and its residue is $\left(\frac{1-z}p\right)$. Transport conjugates the closed matrices. The determinant on the two lines is $\left(\frac{-m}p\right)\gamma^3$, giving $\gamma=\chi p$.

Set
$$
G_\gamma=(w^p/a)^x T_wf-\gamma(w/a)^x f. \tag{3}
$$
The regular remainder modulo $K_a$ vanishes. Indeed (3) is $(T_a-\gamma)((w/a)^xf)$, and multiplication by $(w/a)^x$ induces transport on the quotient [B, Proposition 5.1]. The division and transport proof uses only the stated bounds and unit $1-Na$ here. The coefficients of degrees at least three are in $p^3\mathbb Z_p$ by the digit bounds and $v_p([x^j]\kappa^x)\ge j-v_p(j!)$ for $\kappa\in1+p\mathbb Z_p$. The remainder fixes degrees below three and has norm at most one. Thus $G_\gamma=K_aQ$ with $Q\in p^3\mathcal A$.

In fact $Q/p^3$ is constant modulo $p$. Write $T_wf=\Phi_0 V$. Then $V(0)=S(p)\in p\mathbb Z_p$ by the constant term of (3), and $[x^j]V\in p^j\mathbb Z_p$. Hence $(\Phi_0-1)V$ vanishes modulo $p^4$. The two exponential factors in (3) give degree at most three modulo $p^4$, since $j-v_p(j!)\ge4$ for $j\ge4$ and $p\ge5$. A nonconstant reduction of $Q/p^3$ would have its highest coefficient multiplied by the unit $1-Na$ three degrees higher, a contradiction.

### AT-172 input

In the last row $m=6$, $t=\sqrt2/2$, $\rho=1/3+\sqrt2/6$, $\ell=-1/12$. Every prime $p>3$ is regular. Thus (3) at zero gives $\sum_{k<p}(6k+1)g_3(k)/216^k\equiv p\left(\frac p3\right)\pmod{p^3}$, since $\left(\frac{-3}p\right)=\left(\frac p3\right)$.

### AT-252 and AT-298 inputs

For either $b=-27$ or $3375$ define $S_b=D_3(b)$ and $K_b=\sum_{k<p}kg_3(k)b^{-k}$. Write $\epsilon=\left(\frac p3\right)$. The row $b=-27$ gives the first formula below. For the second, apply the regular calculation with $d=3$, $b=3375$, $A=33$, $C=4$, $m=15$. The extra certificate in the script gives $t=11\sqrt5/25$, $\rho=5/6+7\sqrt5/15$, $\ell=-2/33$. Since $-15(1-z)=-3(11/5)^2$, the sign is again $\epsilon$. Every $p>5$ except 11 is regular. At 11 direct summation gives $S_{3375}=242$ and $K_{3375}=1018$ modulo 1331. Thus for all $p>5$,

$$
15K_{-27}+4S_{-27}\equiv4\epsilon p,\qquad
33K_{3375}+4S_{3375}\equiv4\epsilon p\pmod{p^3}.
$$

The second relation must be used without division by 11 at $p=11$. For any further individual evaluation at that prime the direct values above are available.


### The branch primes

For $p\mid b-N$ in the table put $a=1/N$ in (3). Now $K_ax^{j-2}$ has degree $j$ and leading coefficient $-(2j-1)/2$. Division of $x^j$ to a remainder of degree at most one loses at most
$$
L_j=\sum_{i=2}^j v_p(2i-1)=v_p((2j)!)-v_p(j!)\le j/(p-1)+\log_p(2j)
$$
digits. Each divisor occurs at most once along a descending path. The bound follows by counting odd multiples of each power of $p$. Series with coefficient valuations at least $j/2-O(1)$ therefore admit termwise division.

We use the comparison argument of [T, Lemma 28.2, pp. 231–232] to obtain $\gamma^{12}=p^{12}$ and zero remainder for $G_\gamma$. Here are the details of the specialization, including 5. On the disc $T=1-2\tau$, $|T|_p<1$, the models in [D, Lemma 6.3] are smooth. Horizontal dual sections paired with $\eta^2$ solve $\theta^3 y=zH(\theta)y$ with $z=1-T^2$. Since $[x^2]H=3/2$, the initial orders are $0,1,2$ by the indicial polynomial proportional to $j(j-1)(j-2)$. The equation is invariant under $T\mapsto-T$. The two even solutions are analytic in $z$ around 1 and have independent $(y(1),\theta y(1))$. Pairing a polynomial $P$ by $(P(\theta)y)(1)$ kills $K_a$ by $\theta z=z(\theta+1)$, hence evaluates its remainder. The loss estimate extends the pairing to our series.

Using the lift $T\mapsto T^p$, put $w(T)=(1-T^2)/N$, $z'=1-T^{2p}$ and $\kappa=Nw(T)^p/z'$. By [D, Lemmas 6.4, 8.5–8.6], pairing $\kappa^x T_{w(T)}f$ at $z'$ on the outer annulus gives the pairing of $c$ times the inverse geometric Frobenius applied to $f(\nabla_\theta)\eta^2$, where $c^6=p^{12}$. Taylor transport changes $z'$ to $Nw(T)^p$. The identity continues over the punctured disc. Indeed on $|T|_p\le p^{-\delta}$ one uses radius $p^{-\min(2p\delta,1/4)}$ about 1 for the even solutions. Each differentiation costs at most $p^{1/4}$ in norm, against series decay $p^{-j/2}$. On the geometric side the comparison is constant in horizontal frames after transport, and multiplication by $T^2$ clears the possible pole of $\theta$.

Specialize at $t$, working over $\mathbb Q_p(t,\sqrt{-m})$ with ramification index and residue degree at most two. Transport from $t^p$ to a residue Frobenius lift $\sigma(t)$ is crystalline since divided powers of a maximal-ideal element have valuations at least $j/2-(j-1)/(p-1)>0$ and tend to zero. Naturality for the extended endomorphism sends the conjugate mixed line to the original one. The mixed coordinates are rational and the test solutions even, so the two pairings give zero remainder in (3) for the scaled inverse multiplier $\gamma$. The constant remainder of $(w/a)^xf$ is a unit, as also certified below. Thus $\gamma\in\mathbb Q_p$. The two geometric steps compose to $p^2$-power Frobenius on the reduction, of determinant $p^2$ on first cohomology. Its mixed multiplier is $\pm p^2$, giving $\gamma^2=c^2/(\pm p^2)$ and the asserted twelfth power.

**Finite certificate for the last digits.** Use the candidate $\gamma_0=\chi p$. Interpolate $G_{\gamma_0}$ at $0,\ldots,28$ over $\mathbb Q$, using (3) and the exact factorial values. This is reduction modulo the monic polynomial $\prod_{i=0}^{28}(x-i)$, so reduction of each higher monomial has integral coefficients, with no factorial loss. For $j\ge29$,
$$
\lceil j/2\rceil-L_j\ge j/4-\log_5(2j)>4.
$$
Thus both the omitted terms and their interpolations contribute zero modulo $p^4$ to the quotient and remainder. The same argument applies to $(w/a)^x f$ for checking a unit. Its constant remainder is $C\bmod p$, since for degree $j\ge2$ the order before division is at least $j-1-v_p((j-1)!)$ and this exceeds $L_j$. For $2\le j\le 8$ the inequality follows by counting odd multiples directly, and thereafter from $L_j\le j/4+\log_5(2j)$.

The routine **branch** performs rational Newton interpolation and descending division. In all eight cases both remainder coefficients are zero modulo $p^4$, $Q\in p^3\mathcal A$, and $[x^j]Q\in p^4\mathbb Z_p$ for $j>0$. The final column lists $-Q(0)/p^3\bmod p$.

| $b$ | $p$ | $\chi$ | residue |
|---:|---:|---:|---:|
| −192 | 5 | −1 | 0 |
| −1024 | 5 | 1 | 3 |
| −12288 | 7 | 1 | 4 |
| 20736 | 5 | −1 | 4 |
| −82944 | 5 | 1 | 0 |
| −82944 | 13 | 1 | 3 |
| −27 | 5 | −1 | 1 |
| 8 | 5 | 1 | 0 |

Subtracting the two remainder equations gives $\gamma\equiv\gamma_0\pmod{p^4}$. Reduction is injective on twelfth roots of unity at these primes, so $\gamma=\gamma_0$. This identifies the exact quotient as well.

### The regular prime 3 at base −1024

Only a first digit is needed. Here $d=4$, $z=-1/4$, $1-z=5/4$ is a unit. The long model $Y^2=X^3+X^2+\tau X/4$ has unit discriminant, and $\sqrt5,\sqrt{-5}$ lie in unramified extensions. We spell out the weakened estimates replacing Appendix A of [D] at this prime.

For the zero digit, remove the multiples of 3 in the factorials. For the remaining blocks the logarithm uses
$$
\log((1+3y)(1+3y/2))=
\sum_{s\ge1}\frac{(-1)^{s+1}3^s(1+2^{-s})}{s}y^s.
$$
Sum from $y=0$ to $4x-1$ and subtract four times the sum through $x-1$. The polynomial sum of powers has denominators dividing $\operatorname{lcm}(1,\ldots,s+1)$ by expansion in falling factorials. The coefficient bounds are at least $s-v_3(s)-\lfloor\log_3(s+1)\rfloor\ge (s+1)/8+1/2$ for $s\ge1$ (check $s\le5$ directly, then use $s-2\log_3(s+1)$). Exponentiation loses at most $(k-1)/2$ digits in its $k$th term. Hence $\Phi_0\in1+3x\mathcal A$ with coefficient orders at least $j/8$. For $r=1,2$, $4r<9$, and each multiple of 3 in the numerator consumes one of the $\lfloor4r/3\rfloor$ available digits of $g_4(r)$. Thus $[x^j]\,(\Phi_r/\Phi_0)\in3^j\mathbb Z_3$.

The proof of [D, Proposition 4.1] uses integrality of $H$, the unit $1-Na$ and convergence of $\prod_{i\ge0}\Phi_0(3^ix)$ to a unit, all just verified. In [D, Lemma 6.1] take $2p\epsilon_{\rm oc}<1/8$ for overconvergence. The reflection of the zero digit still holds by the logarithmic bound above. For [D, Lemma 6.4], the four punctures $0,1,1/2,\infty$ remain distinct, the exponent denominators divide four, and the monodromy computation is in characteristic zero. The nonzero class 2 is regular. The proof of [D, Lemma 8.1] therefore applies to the mixed line exactly as at a regular prime above. In particular $\gamma^2=9$. All positive-degree coefficients of (3) now lie in $3\mathbb Z_3$, so vanishing of the remainder gives $G_\gamma=K_a Q$ with $Q\in3\mathcal A$.

### Telescoping and consequences

Multiplication of (3) at $x=j$ by $g_d(j)a^j$ and summation through $j=n-1$ gives
$$
S(pn)-\gamma S(n)=-n^3 g_d(n)a^n Q(n)
$$
by $g_d(j+1)(j+1)^3=NH(j)g_d(j)$. This proves the required weak estimate at 3 and (1) at every $p\ge5$, since $a/w\equiv1\pmod p$. No coprimality assumption on $ng_d(n)$ occurs.

- **SUN19-023.** [G.-S. Mao, Theorem 1.2](https://arxiv.org/pdf/1910.00779v2) evaluates $S(p)-3\chi p$ at $b=-1024$ as $3p^3E_{p-3}\bmod p^4$. Since $g_4(1)=24$, (1) gives $R(n)/b\equiv E_{p-3}/8$ for every $n$. This is (2.25). For (2.26) the remaining prime identity is $S(p)-23\chi p\equiv(5/3)p^3E_{p-3}\pmod{p^4}$ at $b=-82944$.
- **SUN19-024 and SUN19-027.** By (1) it suffices to prove $R(1)\equiv-40B_{p-2}(1/3)/9$ and $R(1)\equiv-3B_{p-2}(1/3)$ respectively. The branch table gives 0 and 1 at 5, as required.
- **SUN19-026.** Formula (1) gives only a cubic normalization at 8. The additional order and the harmonic coefficient in (2.27) remain to be derived.

## Proposed denominator proof for SUN19-024(iii) and SUN19-025(i)–(iii)

Take the first four rows of the multiplier lemma and $B_n=\binom{2n}n$. The quantities in question are
$$
A_n=\frac{\sum_{k=0}^{n-1}f(k)g_d(k)b^{n-1-k}}{\lambda n(2n+1)B_n},
\qquad \lambda=1\ (d=3),\quad \lambda=2\ (d=4),\quad n\ge2.
$$

For an odd prime $p$ put $c(n)=v_p(B_n)$, $D(n)=c(n)+v_p(n)+v_p(2n+1)$. Each $q=p^a$, $a\ge1$, contributes one to $D(n)$ precisely when $n\bmod q$ is zero or at least $(q-1)/2$. With $t=k\bmod q$ the local contribution to $v_p(g_d(k))$ is $\lfloor2t/q\rfloor+\lfloor3t/q\rfloor$ for $d=3$ and $\lfloor4t/q\rfloor$ for $d=4$. These are nondecreasing in $t$ and at least one for $t\ge(q-1)/2$. In particular $v_p(g_d(k))\ge c(k)+v_p(2k+1)$.

**Odd primes away from the base.** We prove $v_p(S(n))\ge D(n)$ by strong induction as in [T, §28.7]. The starting case $n=1$ is immediate, including $p=3$ when $b=-1024$ and $f(0)=3$. For $1\le M<n$ the endpoint and the induction hypothesis give
$$
v_p(S(pM))\ge 1+v_p(M)+c(M).
$$
This suffices at $n=pM$. Write $n=pM+r$ with $0<r<p$, $h=(p-1)/2$. If $r<h$ then $D(n)=c(M)$. Every term from $pM$ through $pM+r-1$ has factorial valuation at least $v_p(g_d(M))$ by monotonicity in each higher digit. This covers $M=0$ too. If $r\ge h$, then
$$
D(n)=1+c(M)+v_p(2M+1)=1+c(M+1)+v_p(M+1),
$$
using $B_{M+1}/B_M=2(2M+1)/(M+1)$. Apply the endpoint with $M+1<n$, then subtract the tail from $pM+r$ through $pM+p-1$. The first digit of every term supplies at least one and the higher digits supply at least $v_p(g_d(M))$. This proves the bound.

**At two.** Let $j=n-1-k$ and $s_2$ denote binary digit sum. The denominator valuation is $v_2(\lambda)+1+s_2(n-1)\le v_2(\lambda)+1+s_2(k)+j$. We have $v_2(g_4(k))=3s_2(k)$, $v_2(g_3(k))\ge2s_2(k)$ and $v_2(b)\ge6$. These bounds suffice termwise because $k+j\ge1$.

**At three dividing the base.** Here $v_3(b)\ge1$. For $j\ge1$, whenever $q=3^a\ge6j+9$ contributes to $D(n)$, the residue of $k=n-1-j$ is at least $(q-3)/2-j\ge q/3$. The factorial therefore supplies that digit. If $j\ge2$ then $3^{j+1}\ge6j+9$ and $b^j$ supplies all smaller powers. For $j=1$, the only possible missed power besides 3 is 9. A deficit there requires $n\equiv4\pmod9$, so $k\equiv2\pmod3$ and the factorial supplies at least two digits already at 3. Thus every earlier term has valuation at least $D(n)$.

For $j=0$ the only possible deficit is $q=3$, $n\equiv1\pmod3$. The weight $28k+3$ supplies the missing digit in SUN19-025(ii). In the other two rows $5k+1$ and $10k+1$ are units when $k=n-1\equiv0\pmod3$. Let $e=v_3(2n+1)>0$. If $2n+1=3^e$, the first $e$ ternary digits of $n$ are all one and the higher digits are zero. At $k=n-1$, the contribution from 3 is zero and those from $9,\ldots,3^e$ are each one. All higher contributions vanish. Thus the last term has valuation $e-1=D(n)-1$ and cannot cancel with earlier terms.

Otherwise let $h\ge e$ be the first position at or above $e$ with a nonzero ternary digit $a$, counting the units position as zero. For $q=3^{h+1}$ the residue of $n$ is $a q/3+(3^e-1)/2$. If $a=2$, the factorial at $k=n-1$ contributes at least two. If $a=1$, maximality of $e$ implies $h>e$, so this power contributes zero to the denominator and at least one to the factorial. Both possibilities compensate the deficit at 3.

This proves precisely the denominator 3 exception in SUN19-024(iii) and SUN19-025(iii), and integrality in SUN19-025(i)–(ii). For the last two, the alternating terms of $S(n)$ have strictly decreasing magnitudes. The initial ratios are $24\cdot23/(3\cdot1024)$ and $24\cdot31/(3\cdot12288)$. Thereafter the ratio is below $2\cdot256/|b|$. Hence $(-1)^{n-1}A_n>0$. Finally [Proposition 28.14 of T](https://hexagonmath.org/pdf/2612.08173v1#page=240) gives the fourth part of SUN19-025 after the printed overall sign change.

## Reproduction

Run **python tools/verify_towers_81.py** with Python 3.10 or later and SymPy, with assertions enabled. The script uses rational arithmetic and exact quadratic fields. It checks the two exceptional comparisons, the 2018 finite tests and denominators for $2\le n\le500$, all nine CM certificates, and the eight branch reductions. The analytic comparisons in [D] and their use here are mathematical inputs that the script does not verify.

