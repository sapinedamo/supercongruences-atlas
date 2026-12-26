# Comparing the final eleven proposals with earlier work

[All 90 groups](PRIORITY_90.md) · [Dates, versions and theorem numbers](../catalog/priority_90_evidence.csv) · [Reproduce the comparisons](../tools/check_priority_11.py)

**Review date — 26 December 2026.** Twelve source entries give eleven groups because Sun B 5.5 and AIMS 3.1 are the same two congruences. Five groups had full explicit coverage, five had earlier cases at the requested precision and one had a lower-precision precedent. These labels describe the original targets. A later paper can have a new method or a stronger theorem even when the original target has an earlier proof.

Sun A denotes [New congruences involving Apéry-like numbers](https://arxiv.org/pdf/2004.07172v2). Sun B denotes [Congruences for two types of Apéry-like sequences](https://arxiv.org/pdf/2005.02081v2). The references to Sections 2, 3, 4 and 8 below concern the [302-page preprint](https://hexagonmath.org/2612.08173v1). Dates on author copies distinguish the bibliographic record from the upload containing the formulas. The reference list for each entry links back to the dated evidence.

## AT-004

**One of five at target precision** · [Timeline](PRIORITY_90.md#at-004) · [Sun 2026](https://arxiv.org/html/2608.13192v1) · [Later preprint](https://hexagonmath.org/2612.08013v1)

Remark 4.3, which credits Sun's earlier reference [16], concerns the first moment
$M(t)=\sum_{n=0}^{p-1}(2n+1)V_n(t)^2$ for $p>3$. The numbered Conjecture 4.3 concerns the fifth moment. The substitution $V_n(t)=v_n(2t^2+2t+1)$ sends $t=1/2$ to $5/2$.

- [Yang and Liu](https://doi.org/10.1017/S000497272200020X) give divisibility by $p^2$ away from $t=-1/2\bmod p$. Sun's Corollary 4.3 reaches $p^4$ at $1/2,-1/3,-1/4,-1/6$.
- [Li and Sun, Theorem 3.3](https://arxiv.org/abs/2609.28098v1) are credited with $M(1/2)\equiv-2p^4+19p^6\bmod p^7$ by [Theorem 1.5 and §1.3 of the later text](https://hexagonmath.org/pdf/2612.08013v1#page=7). This attribution follows the explicit theorem comparison in that text.
- Corollaries 13.27–13.28 supply the four negative arguments modulo $p^5$, including $-1/2$. Corollary 11.13 raises the positive half case to $p^8$. A higher-power weight at the same argument would be a different statement.

## AT-006

**Earlier complete proof** · [Timeline](PRIORITY_90.md#at-006) · [Sun 2026, Conjecture 5.2](https://arxiv.org/abs/2608.13192v1) · [Later preprint](https://hexagonmath.org/2612.08016v1)

For either recurrence put $D_n(f)=f_n^2-f_{n-1}f_{n+1}$. Sun asks for $D_n(g)>0$ on $x\leq -1$ and $D_n(v)>0$ on $x\leq -1/8$, for every $n\geq1$. Endpoints and strictness matter. [Krasikov, Theorem 8](https://arxiv.org/pdf/1101.3204#page=11) gives a non-strict tail inequality. The real substitution in [Jianxi Mao and Qiqi Xiao](https://doi.org/10.2298/FIL2609169M) has range $x\geq1/2$.

The Omega Institute's [source commit](https://github.com/the-omega-institute/trureturing/commit/36bed987ab16b09126cc4e0c21f465cd22214bc9) and [pull request 9907](https://github.com/the-omega-institute/trureturing/pull/9907) date both strict statements to **25 September 2026**. The public declarations are GStrict.g_strict_turan and VStrict.v_strict_turan. The merge occurred at 20:41 UTC that day. The [project dossier](https://www.trureturing.org/research/sun-lowercase-turan-conjecture-52/) records both endpoints. Theorem 1.1 of the December preprint credits the formalization. The later paper also studies sign changes, logarithmic counting profiles and the range for positive moment measures.

## AT-011

**Earlier complete proof** · [Timeline](PRIORITY_90.md#at-011) · [Cui and Sun, Conjecture 2.1](https://arxiv.org/abs/2607.12330v1) · [Later preprint](https://hexagonmath.org/2612.08025v1)

The truncation $N$ is any positive integer. For each $m\geq1$ a single family $f_i\in\mathbb Z[y]$ with $\deg f_i=i$ for $0\leq i<m$ must work for all $N$. With $t=1-x$ and
$L_m(s,t)=(2s+1)^{2m}t^m+\sum_{i=0}^{m-1}f_i((2s+1)^2)t^i$, the requested identity is

$$
t^{m+1}\sum_{n=0}^{N-1}(2n+1)^{2m+1}P_n(x)
=N\bigl(L_m(N,t)P_{N-1}(x)-L_m(-N,t)P_N(x)\bigr).
$$

[Wang and Zhong, Theorem 2.2](https://arxiv.org/pdf/2505.05728#page=7) give a related operator. Cui and Sun give the cases $m=1,2,3,4$. The Omega Institute's [3 October issue](https://github.com/the-omega-institute/trureturing/issues/12574) describes the construction. The [4 October pull request](https://github.com/the-omega-institute/trureturing/pull/12793) contains the general theorem, merged at 10:39 UTC. Its [formal specification](https://the-omega-institute.github.io/trureturing-mdbook/Library/Analytic/cuisun2026legendre.html) includes exact degrees and equality of polynomials even at $x=1$. The later preprint compares the operators up to sign in §2. Its converse, uniqueness and optimal truncation results go beyond existence.

The two Lean entries above were checked against the published declarations and dated project records. No fresh Lean build was made for this review.

## AT-044

**Earlier complete proof** · [Timeline](PRIORITY_90.md#at-044) · [Sun A, Conjecture 2.4](https://arxiv.org/pdf/2004.07172v2#page=9) · [Theorem 4.7](TRUNCATED_PERIODS.md#at-044)

Let $C_n=\binom{2n}{n}$ and $G_n=\sum_{k=0}^n C_k^2 C_{n-k}4^{n-k}$. The target contains two types of sums over $0\leq n<p$ for primes $p>3$.

| Summand | Bases | Precision | Zheng |
| --- | --- | --- | --- |
| $n C_nG_n/a^n$ | $72,576$ | $p^2$ | Theorem 6.1 |
| $n C_nG_n/a^n$ | $48,-192$ | $p^2$ | Theorem 6.2 |
| $n C_nG_n/a^n$ | $63,-4032$ for $p\ne7$ | $p^2$ | Theorem 6.5 |
| $C_nG_n/128^n$ | $128$ | $p^3$ | Theorems 7.1 and 7.4 |

For the weighted rows the multipliers on the second sum are respectively $-8,4,64$. The exception at 7 is local to the third row. Sun A, **Theorem** 2.4 gives the last row modulo $p^2$. [Huimin Zheng, Theorem 8.1](https://hexagonmath.org/pdf/2612.03974v1#page=17) brings the four assertions together on [19 December 2026](https://hexagonmath.org/2612.03974v1). Theorem 4.7 is a later derivation. Corollary 4.8 generalizes the midpoint.

## AT-050

**Lower precision only** · [Timeline](PRIORITY_90.md#at-050) · [Sun A, Conjecture 3.3](https://arxiv.org/pdf/2004.07172v2#page=15) · [Theorem 2.1](TRUNCATED_PERIODS.md#at-050)

For the central convolution $V_n=\sum_{k=0}^n C_k^2 C_{n-k}^2$ put $D_r=V_{mp^r}-V_{mp^{r-1}}$. The statement for $p>3$ reads
$D_r\equiv p^{3r-3}D_1\bmod p^{3r+1}$. At $r=1$ both sides are identical. Evaluating $D_1$ at $m=1,2$ supplies inputs without comparing distinct heights.

[Adamczewski, Bell and Delaygue, §8.3.1, A036917](https://arxiv.org/pdf/1603.04187#page=41) give the Lucas property. Taking the last digit zero and $V_0=1$ gives $D_r\equiv0\bmod p$. For $r\ge2$ the right-hand side of Sun's formula also vanishes modulo $p$. The earlier result therefore matches one digit. Theorem 2.1 supplies cubic divisibility at every odd prime and the next digit for $p>3$.

## AT-051

**Earlier divisibility cases** · [Timeline](PRIORITY_90.md#at-051) · [Sun A, Conjecture 3.4](https://arxiv.org/pdf/2004.07172v2#page=15) · [Theorem 2.1](TRUNCATED_PERIODS.md#at-051)

Put $N=mp^r$, $M=N/p$ and $U_n=256^{-n}V_{n-1}$. Multiplying $U_N-U_M$ by $256^N$ gives
$V_{N-1}-256^{N-M}V_{M-1}$. For $p>3$ the factors $256^N$ and $256^{mp}$ agree modulo $p$, so clearing the unit also preserves the normalized digit.

Theorem 3.3 of Sun A gives the divisibility clause at $m=r=1$ for $p>3$. [Mao’s Theorems 1.1 and 1.4](https://www.researchgate.net/publication/356474580_ON_SOME_CONJECTURAL_CONGRUENCES_INVOLVING_APERY-LIKE_NUMBERS_V_n) give the shifted coefficients $-3/2$ and $-124$ at $p-1$ and $2p-1$ modulo $p^4$. The full comparison involves all positive $m,r$, cubic divisibility also at 3, and stability of the normalized digit for $p>3$.

## AT-063

**All seven formulas explicit in earlier work** · [Timeline](PRIORITY_90.md#at-063) · [Sun B, Conjecture 4.1](https://arxiv.org/pdf/2005.02081v2#page=35) · [Theorem 3.1 and §3.5](TRUNCATED_PERIODS.md#at-063)

Use the coefficient of $p^3 B_{p-3}$ in $V_{mp}^{(e)}-V_m^{(e)}$ modulo $p^4$. The central family is $e=2$. Sun B, Theorem 4.2 gives the four leading residues at $p$ modulo $p^3$.

| Parameter | At $p$ | At $2p$ | Earlier source |
| --- | ---: | ---: | --- |
| 2 | 40 | 2624 | [Mao I, Theorem 1.3](https://www.researchgate.net/publication/356474580_ON_SOME_CONJECTURAL_CONGRUENCES_INVOLVING_APERY-LIKE_NUMBERS_V_n) |
| 3 | 132 | 16416 | [Mao II, Theorems 1.1 and 1.3](https://www.researchgate.net/publication/359399603_PROOF_OF_SOME_CONJECTURAL_CONGRUENCES_INVOLVING_APERY-LIKE_SEQUENCES) |
| 4 | 704 | 233984 | Mao II, Theorems 1.1 and 1.3 |
| 6 | 16120 | Outside the question | Mao II, Theorem 1.1 |

The two records are dated November 2021 and March 2022. The texts checked were uploaded on 17 April and 11 July 2022. The first paper gives two of the seven requested values and the second gives five. The additional coefficient $41544000$ for $e=6$ at $2p$ is also in Mao II, equation (1.3) and Remark 1.2. The [journal version](https://doi.org/10.1080/10236198.2024.2446458) is recorded separately as a version. This is explicit coverage across papers with no missing algebraic step. The later contribution is a uniform height formula.

## AT-064

**Three of six earlier** · [Timeline](PRIORITY_90.md#at-064) · [Sun B, Conjecture 4.2](https://arxiv.org/pdf/2005.02081v2#page=36) · [Theorem 3.1 and §3.5](TRUNCATED_PERIODS.md#at-064)

Here the coefficient of $p^3B_{p-3}$ is taken in
$V_{mp-1}^{(e)}-d^{2m(p-1)}V_{m-1}^{(e)}$ modulo $p^4$. The parameters are those of §3 of the 302-page paper.

| $e$ | $d$ | $p-1$ | $2p-1$ |
| ---: | ---: | ---: | ---: |
| 3 | 27 | $-92/27$ | $-1504/3$ |
| 4 | 64 | $-17/2$ | $-3196$ |
| 6 | 432 | $-1705/54$ | $-264940/3$ |

Sun B, Theorem 4.3 gives the three $p-1$ values modulo $p^3$. [Mao II, Theorem 1.2](https://www.researchgate.net/publication/359399603_PROOF_OF_SOME_CONJECTURAL_CONGRUENCES_INVOLVING_APERY-LIKE_SEQUENCES) matches the first column of coefficients exactly despite the different number in its introduction. No earlier match was found for the second column. Mao I at $2p-1$ uses $e=2$. The $2p$ values in Mao II have a different index.

## AT-072

**Earlier cases at height one** · [Timeline](PRIORITY_90.md#at-072) · [Sun B, Conjecture 4.10](https://arxiv.org/pdf/2005.02081v2#page=38) · [Theorem 3.1, (3.2)](TRUNCATED_PERIODS.md#at-072)

For $e=3,4,6$ let $D_r=V_{mp^r}^{(e)}-V_{mp^{r-1}}^{(e)}$. Here the assertion explicitly includes $p^{3r}\mid D_r$. Sun B, Theorem 4.2 therefore supplies a genuine case for $m=r=1$. Mao II, Theorems 1.1 and 1.3 cover $r=1$, $m=1,2$. The additional assertion is that $D_r/p^{3r}\bmod p$ is independent of $r$. Theorem 3.1 supplies both assertions even when $p$ divides $m$.

## AT-073

**Earlier cases at height one** · [Timeline](PRIORITY_90.md#at-073) · [Sun B, Conjecture 4.11](https://arxiv.org/pdf/2005.02081v2#page=38) · [Theorem 3.1, (3.3)](TRUNCATED_PERIODS.md#at-073)

Now use the difference $V_{N-1}^{(e)}-d^{2(N-M)}V_{M-1}^{(e)}$ with $N=mp^r$ and $M=N/p$. The factors $d^2$ are $729,4096,186624$. At $m=r=1$ the divisibility clause is Sun B, Theorem 4.3. Mao II gives the next digit in that case. The proposed comparison concerns every height and multiplier, with the normalized digit independent of $r$.

## AT-079

**Earlier complete proof** · [Timeline](PRIORITY_90.md#at-079) · [Sun B, Conjecture 5.5](https://arxiv.org/pdf/2005.02081v2#page=43) · [AIMS, Conjecture 3.1](https://www.aimspress.com/aimspress-data/math/2022/2/PDF/math-07-02-153.pdf#page=12) · [Theorem 8.2](TRUNCATED_PERIODS.md#at-079)

**AT-212 is the second source number.** Set $f_k=\sum_{j=0}^k\binom{k}{j}^3$ and $Q_n=\sum_{k=0}^n\binom nk(-8)^{n-k}f_k$. Write $\epsilon=(p/3)$ for the Legendre symbol with $p>3$. [Mao, Theorem 1.5 (1.2)](https://www.researchgate.net/publication/379757263_On_three_conjectural_congruences_involving_Domb_numbers_and_Franel_numbers) gives the first sum. [Mao and Ni, Theorem 1.5, fifth and sixth displays](https://www.researchgate.net/publication/379960878_Proof_of_some_supercongruences_involving_Apery-like_sequences_via_their_recursive_formula) give both. Both records say April 2024. Their Remark 1.6 credits Mao for the first case. The texts checked were uploaded on 25 April and 21 December 2024.

The earlier theorem for $m\ge1$ gives, modulo $p^{3+2v_p(m)}$,

$$
\begin{aligned}
\sum_{n=0}^{mp-1}(n+3)Q_n(-8)^{-n}
 &\equiv m^2p^2(-8)^{1-m}(Q_m+9\epsilon Q_{m-1}),\\
\sum_{n=0}^{mp-1}(n-2)Q_n(-9)^{-n}
 &\equiv -m^2p^2(-9)^{1-m}(Q_m+8\epsilon Q_{m-1}).
\end{aligned}
$$

At $m=1$, $Q_0=1$ and $Q_1=-6$ give precisely the two conjectured values $p^2(9\epsilon-6)$ and $p^2(6-8\epsilon)$ modulo $p^3$.

For the higher levels take $m=p^{r-1}$. The modulus becomes $p^{2r+1}$ and $m^2p^2=p^{2r}$, so the remaining factors are needed only modulo $p$. For $a=-8,-9$ we have $a^{1-m}\equiv1\bmod p$. Lucas factorization of the defining sums gives $Q_{pn}\equiv Q_n\bmod p$. Lemma 5.1 of Mao and Ni gives $Q_{pn-1}\equiv\epsilon Q_{n-1}\bmod p$. Iterating yields $Q_m\equiv-6$ and $Q_{m-1}\equiv\epsilon^{r-1}$. The values are consequently $p^{2r}(9\epsilon^r-6)$ and $p^{2r}(6-8\epsilon^r)$ modulo $p^{2r+1}$. This explains why the higher levels in Theorem 8.2 carry no separate claim of priority.

## Finite checks

Run [check_priority_11.py](../tools/check_priority_11.py) with Python 3.10 or later, with assertions enabled. The 1,776 congruence comparisons test formulas and normalizations. Publication dates come from the sources. Finite checks cannot establish a universal proof.

| Test | Range | Congruence checks |
| --- | --- | ---: |
| AT-004 | Five parameters, 24 primes from 5 to 101 | 120 |
| AT-044 | Six weighted values, omitting two at 7, plus 24 midpoint values | 166 |
| AT-063 and AT-064 | Seven and six requested coefficients, respectively, at the same 24 primes | 312 |
| Adjacent specializations | Two shifted central and one extra unshifted value per prime | 72 |
| AT-050, 051, 072, 073 | $p=5,7,11,13,17,19$, also 3 for the central family, $1\leq m\leq6$, $1\leq r\leq5$, $mp^r\leq750$ | 622 divisibility and 280 higher-digit checks |
| AT-079 and AT-212 | 34 pairs $(p,r)$ with $5\le p\le101$ and $p^r\le625$. Two boundary checks and two comparisons per sum | 204 |
| **Total** | | **1,776** |

The recurrence for $Q_n$ is also checked against the defining Franel transform for $0\leq n\leq30$. These 31 integer equalities are outside the modular total.
