# Eight entries in Sun's 2019 list, Nos. 61–78

[Journal record](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01) · [Author's text, pp. 54–67](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [Exact checks](../tools/check_middle_81.py)

We keep the 2019 numbers and assess the individual formulas. A failed displayed comparison leaves the other clauses separate. The arXiv and HexagonMath searches located related results, discussed below. An unresolved entry records the limit of this comparison, without asserting priority. Write $B_k=\binom{2k}k$, $T_k(b,c)=[x^k]\,(x^2+bx+c)^k$, $T_k=T_k(1,1)$, and $\chi$ for the Legendre symbol at the prime under consideration.

## 61

For [No. 61](SUN2019.md#sun19-061) set $g_n=\sum_j\binom nj^2 B_j$. Then

$$
6G(n)=5g_{n+1}-9g_n.
$$

Indeed $g_n$ is the constant term of $[(X+Y+Z)(X^{-1}+Y^{-1}+Z^{-1})]^n$ by the multinomial theorem and Vandermonde. Multiplication by one more copy gives three diagonal terms and six equal off-diagonal terms. The coefficient for a single transfer from $X$ to $Y$ is $\sum_j\binom nj^2\binom{2j}{j-1}$ by fixing the total $j$ in $X,Y$ and using Vandermonde once more. Since $\binom{2j}{j-1}=B_jj/(j+1)$, substitution gives the identity. In particular

$$
6\sum_{k=n}^{pn-1}G(k)=5(g_{pn}-g_n)-4\sum_{k=n}^{pn-1}g_k .
$$

This gives a first digit for every $n$ and $p>3$. Lucas' theorem gives $g_{pa+i}\equiv g_a g_i\bmod p$ for $0\le i<p$, since carries in $B_j$ force vanishing. Also $\sum_{i<p}g_i\equiv1$. To see this, sum over $j$ first. Only $j\le h=(p-1)/2$ remain. The polynomial $\binom ij^2$ sums to zero modulo $p$ for $j<h$, and for $j=h$ it sums to $-1/(h!)^2$. Wilson's theorem gives $-B_h/(h!)^2\equiv1$. Hence $g_{pn}\equiv g_n$ and $\sum_{k<pn}g_k\equiv\sum_{k<n}g_k$. The exact difference thus vanishes modulo $p$.

The target (4.12) is stronger, including the explicit Bernoulli correction for successive prime powers. The other kernel is $F(k)=\sum_j\binom kj^3(-8)^j$. This argument makes no assertion about (4.11) or the four prime formulas in (ii). Remark 61 of the source points to the earlier one-prime problems.

## 65

[No. 65](SUN2019.md#sun19-065) begins with $p>3$. Its last comparison, read on that entire domain, already fails at $p=5$. From $D_k(x)=\sum_j\binom kj\binom{k+j}j x^j$ the five values at $x=3$ are $1,7,73,847,10321$. Thus

$$
\sum_{k=0}^4D_k(3)^3=1100032340945\equiv20\pmod{25}.
$$

The other side has the factor $\chi(-5)=0$ and the remaining denominators are units at 5. This witness concerns **the standalone comparison only**. The quadratic-form table that follows it has no class for $p=5$. If the comparison is restricted to those classes this example is outside the restricted statement. The exact reflection $D_k(-1-x)=(-1)^kD_k(x)$ in Remark 65 explains the two equalities. The cubic results of [V. J. W. Guo](https://arxiv.org/abs/1412.7724) sum with the extra weight $2k+1$ for integer arguments subject to prime exclusions. Removing that weight is a separate step.

## 67

For [No. 67](SUN2019.md#sun19-067), $T_k$ counts walks of length $k$ returning to zero with steps $-1,0,1$. Appending a zero step is an injection, so $T_{k+1}\ge T_k\ge1$. Consequently $A_k=(105k+44)B_k^2T_k$ is strictly increasing. Pairing $A_{n-1}-A_{n-2}$, then $A_{n-3}-A_{n-4}$ and so on, with a possible final $A_0$, proves strict positivity for every $n$ after division by $2nB_n$. Integrality and (4.18) remain. [H. Pan and Z.-W. Sun's central trinomial result](https://arxiv.org/abs/2012.05121) concerns the unweighted difference $T_{pn}-T_n$. It cannot be applied directly to this weighted sum of squares of central binomial coefficients.

## 69

In [No. 69(iii)](SUN2019.md#sun19-069) take $p=7$, $x=-2$, $y=1$. Then $7=x^2+3y^2$ and $x\equiv1\pmod3$. For the printed second sum in the split case,

$$
\sum_{k=0}^{6}\frac{B_k}{16^k}T_{2k}(4,-3)
=-\frac{781639815}{1048576}\equiv4\pmod{49},
\qquad
\chi(-1)\left(2x-\frac p{2x}\right)=\frac94\equiv39\pmod{49}.
$$

Stopping at $k=3$ gives 39 as well. The half-cutoff control agrees at all six split primes through 43, whereas the full cutoff fails at all six. Neither fact establishes a replacement formula for arbitrary primes. The inert display already uses two half cutoffs. For clarity the script reads the second right side in (ii) as $\chi(-1)(7-3^p)/4$.

## 72 and 73

The [No. 72](SUN2019.md#sun19-072) scan retains $T_k(7,12)$ and $T_{2k}(3,3)$ in (i) and $T_{2k}(9,20)$ and $T_k(19,-20)$ in (ii). It tests the first comparison at $p^3$ for $p\equiv1\pmod4$ and $p^2$ otherwise. For [No. 73](SUN2019.md#sun19-073) it evaluates the two tables separately, using the forms representing $p$ or $2p$ in (i) and $4p$ in (ii). It tests the weights $56k+19$ and $17n+9$ even when a ramified prime is absent from a form table. The [related series preprint](https://hexagonmath.org/2612.07950v1) concerns analytic series. An infinite sum evaluation supplies no congruence for the omitted tail by itself. These finite-prime tests are the only claims here on these two numbers.

## 74

For [No. 74(ii)](SUN2019.md#sun19-074) the quotient is a 2-adic unit for every positive integer $n$. Let $s(j)$ be the number of ones in the binary expansion of $j$. Then $v_2(B_j)=s(j)$ by Kummer. Since $73$ is odd and $576$ even, $T_k(73,576)$ is odd, as is $2800512k+435257$. The last term of the numerator has valuation $s(n-1)$. A term with $d=n-1-k>0$ has valuation

$$
2d+s(k)\ge s(n-1)+2d-s(d)>s(n-1).
$$

The denominator is $n\binom{2n-1}{n-1}=(2n-1)B_{n-1}$, with exactly this last-term valuation. The quotient therefore has valuation zero. To conclude that it is an odd integer one must still prove integrality at odd primes. The two prime-sum evaluations, with their different exclusions, remain separate. The [proof of the related infinite series (VII7)](https://hexagonmath.org/pdf/2612.07950v1#page=1) concerns a different conclusion.

## 78

Write $D_k$ here for the Domb numbers $\sum_j\binom kj^2 B_jB_{k-j}$, and $w(k)=40k^2+26k+5$. In [No. 78](SUN2019.md#sun19-078) the signed numerator divided by $256^{n-1}$ equals the alternating sum starting with $A_0$ of

$$
A_k=w(k)B_k^2 D_k/256^k .
$$

These positive terms decrease strictly. We use the classical Domb recurrence in [§7.1 of the truncated-period preprint](https://hexagonmath.org/pdf/2612.08173v1#page=47), also [Calderon, (1.3)–(1.4)](https://arxiv.org/abs/2610.04772),

$$
k^3D_k=2(2k-1)(5k(k-1)+2)D_{k-1}-64(k-1)^3D_{k-2}.
$$

Inductively $D_k/D_{k-1}\le16k/(k+1)$ for $k\ge1$. The first ratio is 4. For $k\ge2$ substitute the preceding bound in the negative term, obtaining the sharper upper bound $R(k)/k^3$, where $R(k)=2(2k-1)(5k(k-1)+2)-4k(k-1)^2$. Indeed $16k^4-(k+1)R(k)=6k^3+8k^2-10k+4>0$. This sharper bound also holds at $k=1$. Since $B_k/B_{k-1}=2(2k-1)/k$, the desired decrease follows from

$$
256k^5w(k-1)-4(2k-1)^2R(k)w(k)>0.
$$

At $k=1$ the difference is 144. For $k\ge2$ it is
$k^5(3840k-6208)+1440k^4+1776k^3-600k^2-184k+80>0$.
Pairing adjacent terms proves positivity.

The same quotient is 2-integral for $n\ge2$. In $D_j$ with $j>0$, the endpoints contribute $2B_j$, and every interior summand contains two even central binomials. Thus $4$ divides $D_j$. The denominator $n^2 B_n^2=4(2n-1)^2B_{n-1}^2$ has valuation $2+2s(n-1)$. The last summand has at least this valuation. Each earlier summand with $d=n-1-k>0$ has valuation at least $8d+2s(k)\ge2+2s(n-1)$. Odd-prime integrality, the normalized dilation and (4.20) require separate arguments.

## Reproduction

Run **python3 tools/check_middle_81.py** from the repository root. The [script](../tools/check_middle_81.py) uses integer arithmetic and exact rational numbers. It checks the eligible odd primes through 43, with $n=1,\ldots,9$ for 61, $n=1,\ldots,7$ for 67 and 78, and odd $n\le9$ for 69. For the prime-power formula in 61 it checks heights one and two through 13 and height one thereafter. It checks the integer quotients in 67, 74 and 78 through $n=150$ in their stated domains. It requires the seven listed mismatches, one in 65 and six in 69, and rejects unexpected discrepancies.
