# Reading the CM block paper against the original conjectures

[Catalogue](../README.md) · [Exact checks](../tools/check_00907.py) · [Earlier review](REVIEW_81.md)

## Scope of this audit

The article under review is S. Pineda Montoya, [*Supercongruences for factorial blocks at complex multiplication parameters*](https://hexagonmath.org/pdf/2612.00907v1) (**B**). Two companion sources are crucial.

- **D** is S. Pineda Montoya, [*Stationary digit transfer for factorial ratios and supercongruences at double Hasse roots*](https://hexagonmath.org/pdf/2612.00906v1).
- **T** is S. Pineda Montoya and V. Menđušić, [*Supercongruences for Apéry-like sequences and truncated periods*](https://hexagonmath.org/pdf/2612.08173v1).

Below, **proposed proof** includes deductions from these preprints. We adapt T §12.3 (M3) to signatures two and four and compute the next column. We use the digit bounds, transport, Gram identity and marked crystalline comparisons from D and B as stated. Their underlying comparison arguments still merit independent verification. No priority claim is made. For earlier work consult the [public chronology](PRIORITY.md), including Z.-H. Sun [2022](https://arxiv.org/abs/2210.17255v4) and [2026](https://arxiv.org/abs/2611.16834v1), and Z.-H. Sun and D. Ye [2024](https://arxiv.org/abs/2408.09776v4) (**SY**).

**Newly matched scope.** The deductions below give proposed complete coverage of ten records in seven families. One record is [Z.-H. Sun 4.8](https://arxiv.org/abs/1803.10051v7), AT-019. The other nine are the six [AIMS](https://doi.org/10.3934/math.2022153) entries AT-227 and AT-241–245 together with their three compatible predecessors AT-094, AT-108 and AT-110 in the [2020 preprint](https://arxiv.org/abs/2007.12042v4). These are outside the 81-record review. AT-109, AT-111 and AT-112 have incompatible printed clauses. AIMS supplies the corrected targets. The base 648 calculations are consequences of D §9.9 and earlier results. B supplies the still stronger affine evaluation. The separate correction of SUN19-054(iii) below holds at **every** prime in its domain.

### Claims already in B and limits on their scope

| Source | Result and precise scope |
|---|---|
| [Z.-H. Sun 2021, 2.20–2.22](https://arxiv.org/abs/2111.04538v2), AT-162–164 | B, Theorems A–B, Corollary D and §7. Complete 2.20 and 2.21 including 5. The printed split cubic in 2.22 fails at every split prime in its domain. Replacing 1071785 by 1071875 gives all clauses for $p>7$. The similarity of the numbers 2.20–2.22 in the 2020 preprint does not identify the statements. |
| AT-148, same source 2.6 | D §9.9 gives the polynomial moments with 7 excluded in the inert clauses. B Theorem G gives the affine clause modulo $p^4$ and all multipliers, extending to 149 after cancellation of $745/447=5/3$. |
| [Z.-W. Sun 2019](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01), SUN19-021 | Theorem F covers (i) and (ii), with no unit restriction on the binomial in the denominator. The two-thirds cutoff in (iii) is independent. See the [separate analysis](TOWERS_81.md). |
| SUN19-022 | For (2.17), $p>7$, combine the eigenrow at 4096 from B §§4–5 and the endpoint identity (11.1) with Hu–Mao at $n=1$. Indeed $Q(n)\equiv Q(0)\pmod p$ by Theorem 9.1, and the left side reduces to $-8Q(0)/4096$ since $\binom{2n-1}{n-1}=\binom{2n}n/2$. See the [later discussion of four equations](https://isitsolved.com/journal/2612.01607/four-congruences-of-suns-conjecture-22-for-every). This implication concerns one equation out of twelve. |
| SUN19-023 | B Theorem G gives (2.24) at every $p>3$, $n\ge1$. Equations (2.25) and (2.26) have different bases. |
| SUN19-029 | B Theorem E(2)–(3) gives (ii), including divisibility before reduction. For (i), use SY Theorem 1.8 and B Theorem B, with $p=5$ checked below. The displayed cases leave 7 unspecified. Already accounted for in [the 81-record review](REVIEW_81.md). |
| SUN19-020 and AT-028 | SY Theorems 1.1 and 1.8 give the split comparisons with their correct signs. The last equality of SUN19-020(ii) fails at 11. The AT-028 sextic normalization fails at 47. See below for the remaining CM terms. |
| SUN19-052–054 | B §13 uses weighted positive powers. SUN19-052 has inverse binomials, SUN19-053 has different harmonic weights and SUN19-054(iii) has no affine factor. The correction below uses a derivative of the **unweighted** series. |

Additional assertions outside the original catalogue should be tracked at clause level. B Theorem E covers the complete-sum, half-sum and exact denominator statements of [Z.-W. Sun 2011, Conjecture 5.3](https://doi.org/10.1007/s11425-011-4302-x), including denominator 3 precisely for $2n+1$ a power of 3. Theorem G gives [Sun 2012, Conjecture 1.1, (1.4)](https://doi.org/10.1215/ijm/1391178558). In [Sun, *Series with summands involving harmonic numbers*, v9](https://arxiv.org/abs/2210.07238v9), Conjecture 17(iii), (42) for $p>5$, and Conjecture 27(ii), (76) for $p>3$, are covered by B Theorem 13.1 and the second calculation of §13, respectively. The latter uses (13.2) with Theorem 9.4 and separate evaluations at 5 and 7. These observations do not add four whole conjectures to the 2019 list.

## Recovering a third digit

Use the following data. The character $\psi$ multiplies each sum, whereas $\delta$ is the sign of the Frobenius eigenvalue **after** twisting at an inert prime. Write $e=(-1/p)$, $f=(-15/p)$. The letter $a$ in this table scales the common crystalline coefficient $\vartheta$ of B (2.4).

| Base $b$ | $d$ | $z$ | $\psi$ | $\ell$ | $a$ | $\delta$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 64 | 1 | $-4/21$ | $1/882$ | 1 |
| 4096 | 2 | $1/64$ | $e$ | $-5/84$ | $1/882$ | 1 |
| 81 | 4 | $256/81$ | 1 | $-4/35$ | $9/4900$ | 1 |
| $-3969$ | 4 | $-256/3969$ | 1 | $-4/65$ | $9/8450$ | $-1$ |
| $-3375$ | 6 | $-64/125$ | $f$ | $-4/63$ | $25/31752$ | 1 |

Let $g_k$ be $\binom{2k}k^3,(4k)!/(k!)^4,(6k)!/((3k)!(k!)^3)$ at signatures 2, 4, 6 respectively. Put $s_k=\psi g_k/b^k$, $c=(d-1)/d^2$ and write $S,K,T_2$ for the sums against $1,k,k^2$ over $0\le k<p$. Here and below $p>7$, with $p=13$ excluded for $-3969$ until the direct checks. Then $w=1/b$ and $1-z$ are units.

**Column lemma.** In the notation of B Lemma 6.1 the entries $\psi(F_{\rm cl})_{j0}$ equal the three signed moments modulo $p^3$, for $j=0,1,2$. Indeed B (F1)–(F2) give column valuations at least $0,1,2$ for $F(w)$ and the desired first-column identity before transport, modulo $p^3$. Let $P$ be the solution transport from $w$ to $w^p$. The solution starting at $(1,0,0)^t$ has first two successive logarithmic derivatives of its first component zero at $w$, by the companion matrix (F4). Thus its column at $w^p$ is

$$
(1+O(p^3),O(p^2),O(p))^t.
$$

Indeed the ordinary derivatives at $w$ are integral by iterating the differential system with unit denominators, and $n-v_p(n!)\ge3$ for $n\ge3$. Multiplying this column by $F(w)$ proves the lemma, a refinement of B Lemma 6.1 and D Lemma 9.3.

**The septic coefficient.** Suppose $p=7m+r$ with $r=3,5,6$. Set $L=c_r\binom{3m}m$, $(c_3,c_5,c_6)=(-2,8/3,-44/5)$, and $R=\sum_{k=0}^{(p-1)/2}\binom{2k}k^3/(k+1)$. We need

$$
R\equiv-L^2/7\pmod p,\qquad \vartheta\equiv112R+128p\pmod{p^2}.
$$

The second assertion is B (2.4). For the first, [T pp. 127–128](https://hexagonmath.org/pdf/2612.08173v1#page=127), (14.9)–(14.12) and Proposition 15.8 give the quartic period $F(t)=\sum_{k<p}\binom{2k}k\binom{4k}{2k}(t/64)^k$ at $t_0=64/63$. Its value vanishes mod $p$, and $t_0(1-t_0)F'(t_0)=-2(p/3)L/21\bmod p$. By T (N6.8), the truncated quartic $H$ satisfies $H(4t(1-t))\equiv F(t)^2$ coefficientwise mod $p$, where $H(z)=\sum_{k<p}g_k(z/256)^k$. Apply $(z\,d/dz)^2$ at $t_0$. The terms with $F(t_0)$ vanish and the result is $2(-2(p/3)L/21)^2(63/65)^2=72L^2/65^2$. D (9.3) gives $-504R/65^2$ for the same quantity. Cancel to obtain the assertion. This uses the public septic calculation and avoids an unpublished source. The excluded $p=13$ is checked directly. In particular $\vartheta\equiv-16L^2$ is a unit, since $3m<p$ and 11 is split.

**Inert moments.** Put $G_0=cz/(4(1-z))$, $G_1=z/(2(1-z))$, $U=a\vartheta$. By B Lemmas 4.1–4.2, Proposition 4.4 and D Lemma 9.2, modulo $p^3$ one has

$$
\begin{aligned}
 S&=\delta\,2p^2(\ell^2-G_0)/U,\\
 K&=2\ell(S-\delta p),\\
 T_2&=(2\ell^2+2G_1\ell+2G_0)S-\delta(4\ell^2+2G_1\ell)p+\delta U.
\end{aligned}
$$

For clarity, the signed first row of the closed matrix is $\delta p^2(2\ell^2-2G_0,-(2\ell+G_1),1)/U$. The row $(-2\ell,1,0)$ has signed eigenvalue $\delta p$ and the row $(2\ell^2-2G_0,-(2\ell+G_1),1)$ maps to $(\delta U,0,0)$. Reading column zero and eliminating $K$ gives the displayed equations. In D the signed quadratic moment at $-3969$ has $\delta=-1$ because $\psi=1$ but $\varepsilon_4=-1$.

In the order of the five rows above the result for $S$ is

$$
\frac{p^2}{L^2}\left(-11,-\frac9{32},-\frac{50}9,\frac79,-\frac{188}{75}\right)\pmod{p^3}.
$$

The first two entries prove AT-019(ii), since for $r=3,5,6$ the alternative binomials $\binom{\lfloor3p/7\rfloor}m,\binom{\lfloor6p/7\rfloor}{\lfloor2p/7\rfloor},\binom{\lfloor3p/7\rfloor}{m+1}$ equal $\pm L\bmod p$ in their respective cases. For 3 use $(3m+1)/(2m+1)=-2\bmod p$. For 5 reflect $\binom{6m+4}{2m+1}$ to $-\binom{3m+1}{2m+1}$ and use $(3m+1)/(2m+1)=8/3$. For 6 the quotient by $\binom{3m}m$ is $(3m+2)(3m+1)/((m+1)(2m+1))=-44/5$. Part (i) is SY Theorem 1.1.

For AT-028(ii) the last three periods, multiplied respectively by $-9/40$, $45/28$ and $-375/752$, give $5p^2/(4L^2)$ where the denominators are units. The clean sextic statement without division by 47 is $S_{-3375}\equiv-188p^2/(75L^2)$. This leaves the $W$-sequence comparison separate and preserves the [counterexample at 47](TOWERS_81.md#at-028).

## A universal correction of SUN19-054(iii)

At $b=1$, $w^p=w$, so no transport occurs. The $(0,1)$ entry of $F_{\rm cl}$ reduces to $[x]T_1(1)$ modulo $p^3$ by (F1)–(F2). B §13 computes this coefficient as $6p\sum_{k<p}\binom{2k}k^3(H_{2k}-H_k)$. Beyond the midpoint the cube contributes $p^3$ and the harmonic difference loses at most one factor of $p$. Since $2\ell+G_1=-8/9$ and $U=\vartheta/882$, the signed first row above gives

$$
\sum_{k=0}^{(p-1)/2}\binom{2k}k^3(H_{2k}-H_k)
\equiv\frac{7p}{6R}\equiv-\frac{49p}{6L^2}\pmod{p^2}.
$$

Every prime $p>3$ in the indicated inert classes therefore gives valuation exactly one, including $p=5$ by the direct value $130$ and $p=13$ by direct substitution. The [separate comparison](HARMONIC_54.md) gives proposed proofs of (i) and (ii) and credits earlier contributions.

## All reciprocal weights

Write $C,D_2,V_j$ for the sums of $s_k$ divided respectively by $k+1,(k+1)^2,(2k-1)^j$. Use full sums except for $C$ in signature 2, which stops at the midpoint as in AIMS. In the 2020 version that sum is full, but only used modulo $p^2$. Start with

$$
(k+1)^3s_{k+1}=z(k+1/2)(k^2+k+c)s_k.
$$

Summing through $p-2$ after division by $k+1,(k+1)^2,2k+1$ gives the following reductions, by the same polynomial divisions as in [the general calculation](RECIPROCAL_SUMS.md#eliminating-the-reciprocal-weights). The omitted last term $s_{p-1}/p^3\equiv-\psi\bmod p$ follows by Wilson and Fermat. For the sextic, removing multiples of $p$ gives $(6p-6)!/p^5\equiv-1$ and $(3p-3)!/p^2\equiv-1$ with $(p-1)!^3\equiv-1$. In signature 2 the tail through $p-2$ vanishes modulo $p^3$ for $C$. Thus

$$
\begin{aligned}
 C&=2S+K/c-2(1-z)T_2/(cz)-[d\ne2]\psi p^2\pmod{p^3},\\
 D_2&=2(1-1/z)K/c-S/c+(2+1/c)C-\psi p\pmod{p^2},\\
 V_1&=-4(1-z)T_2+(4z-2)K+(4zc-1)S\pmod{p^3}.
\end{aligned}
$$

In signature 2 the recurrence reads $(2k)^3s_k=z(2k-1)^3s_{k-1}$. Divide by $(2k-1)^2$ and $(2k-1)^3$ and expand $(2k)^3=((2k-1)+1)^3$. The combined term at $k=0$ vanishes. Modulo $p^3$ the results are

$$
 V_2=(2z-2)K+(z-2)S-3V_1,\qquad V_3=(z-1)S-3V_1-3V_2 .
$$

In the two cube rows the full inert $V_1$ values to three digits are

$$
 V_1(1)=\frac{1584p^2}{7\vartheta}+\frac{80p}7+\frac{2\vartheta}7,\qquad
 V_1(4096)=-\frac{99p^2}{28\vartheta}-\frac{5p}{28}-\frac{\vartheta}{224}.
$$

Consequently $V_1(1)+64V_1(4096)=0\bmod p^3$. This proves the last, higher-precision comparison in AIMS 5.21. The sign $e$ is already in $V_1(4096)$.

**Inert table.** All entries below use modulus $p^2$ and $R$ as above.

| $b$ | $C$ | $D_2$ | $V_1$ |
|---:|---|---|---|
| 1 | $R$ | $6R+2p$ | $32R+48p$ |
| 4096 | $-64R-66p$ | $-384R-(456+e)p$ | $-R/2-3p/4$ |
| 81 | $3R/2+4p/3$ | $11R+94p/9$ | $16R/9+208p/81$ |
| $-3969$ | $-21R-64p/3$ | $-154R-1612p/9$ | $32R/63+3088p/3969$ |
| $-3375$ | $15R/4+18p/5$ | $69R/2+(963/25-f)p$ | $-8R/15-112p/125$ |

The remaining pairs $(V_2,V_3)$ are $(-96R-96p,192R+144p)$ at 1 and $(3R/2+129p/64,-3R-243p/64)$ at 4096. The three cases in AIMS 5.20 for $R$ follow from $R=-L^2/7\bmod p$. For $r=5,6$ the binomial $\binom{\lfloor3p/7\rfloor}m$ is respectively $L/4,L/2$ modulo $p$.

**Split table.** Write $p=x^2+7y^2$, $Y=y^2$, $P=p^2/Y$. SY Theorems 1.1, 1.8 and 1.16 give $S=2p-28Y+P/28\bmod p^3$ for all five rows. By B Theorem A and D Theorem D, $K=2\ell(S-p)$. To obtain $T_2$, insert the signed first column from the column lemma in the Gram identity $F_{\rm cl}^t\Gamma(z)F_{\rm cl}=p^2\Gamma(z)$ of D Lemma 6.1. The first diagonal entry gives

$$
2(1-z)S T_2=(1-z)K^2+zSK+cz(S^2-p^2)\pmod{p^3}.
$$

Here $S$ is a unit. In the expression for $K^2/S$ use $p^2/S=-P/28\bmod p^3$. Substitution gives the following table with $C,V_1$ read modulo $p^3$ and $D_2$ modulo $p^2$.

| $b$ | $C$ | $D_2$ | $V_1$ |
|---:|---|---|---|
| 1 | $-44Y+2p$ | $-68Y$ | $-36Y+14p-7P/4$ |
| 4096 | $72Y+2p$ | $-1136Y+(64-e)p$ | $22Y-7p/4-7P/256$ |
| 81 | $-100Y/3+2p-p^2$ | $-436Y/9+4p/3$ | $436Y/27-50p/81-23P/324$ |
| $-3969$ | $-196Y/3+2p-p^2$ | $-356x^2/9+188p/9$ | $4204Y/189-7090p/3969-2929P/111132$ |
| $-3375$ | $-188Y/5+2p-fp^2$ | $172Y/25-(7/5+f)p$ | $5084Y/225-2138p/1125-11P/500$ |

At 1 the remaining pair is $(-284Y+34p+23P/4,-804Y-18p-39P/4)$. At 4096 it is $(-17Y+97p/64+5P/256,201Y/16-81p/64-3P/256)$.

This proves the stated coverage for AIMS 5.20–5.24. For [2020, 2.20–2.24](https://arxiv.org/pdf/2007.12042v4#page=13), reduction gives 2.20 and 2.22 as printed. In 2.21, the split cubic $V_3$ at 11 is 27 modulo 121, against the printed 80. The inert $V_2$ at 5 is 8 against 18 modulo 25. In 2.23 and 2.24 the split $V_1$ coefficients of $Y$ need the respective numerators 4204 and 5084. In 2.24 the two inert $C,D_2$ expressions also need replacement by the table. These corrections belong to the journal version.

### A separate consequence at 648

For AT-094 and AT-227 take $d=4$, $z=32/81$, $\psi=1$, $A=(2p+2-2^{p-1})\binom{(p-1)/2}{\lfloor p/4\rfloor}^2$. The inputs from D §9.9 include SY Theorem 1.7, Z.-H. Sun Theorem 3.9 of [the 2022 preprint](https://arxiv.org/abs/2210.17255v4) and Theorem 5.3 of [the 2026 preprint](https://arxiv.org/abs/2611.16834v1). For $p=x^2+4y^2$ put $X=x^2$. D §9.9 gives $S=4X-2p-p^2/(4X)$, $7K+S=p$, $T_2=34X/343-8p/343-13p^2/(686X)$ modulo $p^3$. For $p\equiv3\bmod4$, $p>7$, $S=0\bmod p^2$ by D §9.9 and its double Hasse root criterion, $7K+S=-p$ by B Theorem G, and $T_2=9A/98-9p/343$ modulo $p^2$. Substitution gives

| Class | $C$ | $D_2$ | $V_1$ |
|---|---|---|---|
| Split | $10X/3-4p/3-p^2$ | $(112X-64p)/9$ | $-76X/27+104p/81+67p^2/(324X)$ |
| Inert | $-3A/2-p/3$ | $-11A-10p/9$ | $-2A/9+10p/81$ |

Use the same precisions as in the two tables above. This gives both versions since the earlier split formula is the reduction and $10X/3-4p/3=2p-40y^2/3$.

### Boundary cases and replay

Direct substitution into the defining sums gives the following residues. In this table $S$ is modulo $p^3$, except at 648 and 7 where it is modulo $p^2$. All other columns are modulo $p^2$, except $C,V_1$ at 648 and 5 where they are modulo $p^3$.

| $p$ | $b$ | $S$ | $C$ | $D_2$ | $V_1$ | $V_2$ | $V_3$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 9 | 5 | 0 | 7 | 6 | 6 |
| 3 | 4096 | 0 | 4 | 0 | 2 | 3 | 3 |
| 5 | 1 | 100 | 2 | 22 | 4 | 3 | 4 |
| 5 | 4096 | 75 | 17 | 22 | 14 | 8 | 9 |
| 5 | 81 | 0 | 18 | 2 | 13 | — | — |
| 5 | $-3969$ | 75 | 18 | 2 | 13 | — | — |
| 13 | $-3969$ | 1859 | 157 | 68 | 80 | — | — |
| 5 | 648 | 19 | 55 | 13 | 57 | — | — |
| 7 | 648 | 0 | 25 | 13 | 40 | — | — |

For the higher comparison the pairs $V_1(1),V_1(4096)$ are $(25,11)$ modulo 27 and $(54,89)$ modulo 125. The table verifies the relevant branches directly even where intermediate moment expressions have singular denominators. Run `python -B tools/check_00907.py 211` for the exact rational replay. It checks 1,311 congruences at 46 odd primes, including 22 nonzero harmonic residues. The finite calculation checks the stated exceptional cases and illustrates the general argument.

