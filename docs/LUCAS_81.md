# Quadratic arguments in Sun's 2019 list

This note gives **proposed proofs** for Nos. 85–97 of [Zhi-Wei Sun, *Open conjectures on congruences* (2019), pp. 72–84](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). Sections 7–9 include two counterexamples to Nos. 98 and 100, with a proposed correction for No. 98. The congruences have the hypotheses and precisions of the [journal version](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01). The proof depends on the preprints below. Its status is a proposal for review. The absence of an exact match in the literature search establishes no priority claim.

## Sources and scope

- [S. Pineda Montoya, *Stationary digit transfer for factorial ratios and supercongruences at double Hasse roots*, v1](https://hexagonmath.org/2612.00906v1), Corollary 2.5, Lemmas 6.1, 6.3, 6.4, 8.6 and the proof of Lemma 8.1, supply the digit matrix and its comparison with the elliptic symmetric square. We use signature two in §§1–6 and signatures three and six in §§7–8.
- [V. Menđušić and S. Pineda Montoya, *Integral difference quotients and cubic Fricke supercongruences*, §3.2.1](https://arxiv.org/abs/2612.30971) explain comparison at two distinct unramified endpoints and the trace normalization for signature four. We give the signature-two normalization below.
- [S. Pineda Montoya and V. Menđušić, *Supercongruences for Apéry-like sequences and truncated periods*, §§12.2–12.3](https://hexagonmath.org/pdf/2612.08173v1#page=105) give a rational-function certificate and the first-column argument for signature three. We adapt these arguments to quadratic arguments in three signatures.
- Related methods include [Z.-H. Sun and D. Ye, *Supercongruences via Beukers' method*](https://arxiv.org/abs/2408.09776). A value at one rational argument does not by itself evaluate the two quadratic arguments or their weighted sums.

- Standard inputs are Deuring's CM reduction theorem, the classification of endomorphism algebras of elliptic curves over finite fields and good-reduction specialization of prime-to-characteristic torsion (see Silverman, *The Arithmetic of Elliptic Curves*, Chapters III, V and VII, and *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter II). We use Vélu, *Isogénies entre courbes elliptiques*, C. R. Acad. Sci. Paris A 273 (1971), A238–A241, for the normalized kernel sum. For quadratic forms and Gaussian quartic reciprocity see Cox, *Primes of the Form x² + ny²*, Chapters 1 and 3, and Ireland and Rosen, *A Classical Introduction to Modern Number Theory*, Chapter 9.

## 1. The two arguments

Write $D^2=A^2-4B$, $a=(A+D)/2$, $a'=(A-D)/2$. Define

$$
z=64a^r/b,\quad S(z)=\sum_{k=0}^{p-1}\binom{2k}{k}^3(z/64)^k,\quad K(z)=\theta S(z),\quad\theta=z\partial_z .
$$

Primes on algebraic expressions replace $D$ by $-D$. Apply the operations $U(f)=(f-f')/D$ and $V(f)=f+f'$ to $S,K$. Binet's formula identifies them with Sun's two Lucas sums and their first moments. We first assume $p>7$, $p\nmid n D^2$ and $z(1-z)$ a unit at both places. Section 6 checks all exceptions.

| No. | A | B | r | b | n | $\ell$ when used |
|---|---:|---:|---:|---:|---:|---|
|86|1|−1|6|64|5|$-1/8-D/40$|
|87|1|−1|12|−64|10| |
|88|1|−1|24|64|25|$-1/8-D/24$|
|89|2|−1|3|−8|2|$-1/7-D/56$|
|90|2|−1|4|−64|6| |
|91|2|−1|12|−64|22| |
|92|3|−1|6|64|13| |
|93|5|−1|12|−64|58| |
|94|12|−1|6|64|37| |
|95|10|1|4|−64|18| |
|96|5|8|4|−4096|7|$-1/8-D/168$|
|97|16|1|3|−1|7|$-8/57-2D/399$|

Put $h^2=1-z$, $t=(1+h)/2$, $C=-z/(4(1-z))$. On the Legendre curve $y^2=x(x-1)(x-t)$ change $x=t+hX$, $y=h^{3/2}Y$. We obtain

$$
E_z:\ Y^2=X(X^2+X+C),\qquad \eta=dx/y=h^{-1/2}\omega,\quad \omega=dX/Y .
$$

In the coordinate $q=X+1/3$ write $P=C-1/3, Q=2/27-C/3$. Then $Y^2=q^3+Pq+Q$. The connection has
$\nabla_\theta\eta=(-1/6+q/2)\eta$ in cohomology. Indeed solve
$4Pu-6Qv=-\theta P$, $6Qu+4P^2v/3=-\theta Q$ for the coefficients of $\nabla_\theta\omega$ by the differential reduction in §8.1 of *Stationary digit transfer*. Add $z/(4(1-z))$ to $u$ for the factor $h^{-1/2}$.

### An exact CM check

For all rows except No. 93 choose $\alpha^2=-n$. The [certificate program](../tools/lucas81_cm.py) constructs monic coprime $N,M$ of degrees $n,n-1$ in the quadratic field and verifies

$$
(q^3+Pq+Q)(N'M-NM')^2=M(N^3+n^2PNM^2-n^3QM^3).
$$

Only here primes mean derivatives. Specifically write $W=N/M$ and $H(s)=sW(1/s)=1+O(s^2)$. Solve
$(1+Ps^2+Qs^3)(H-sH')^2=H^3+n^2Ps^2H-n^3Qs^3$ through degree $2n-1$. The coefficient of the new unknown in degree $j$ is $-(2j+1)$. The reverse denominator with constant coefficient one kills degrees $n+1$ through $2n-1$ of its product with $H$. Reverse the product through degree $n$ for the numerator. The final polynomial check is independent of series precision.

The map $(q,Y)\mapsto (W/\alpha^2,W'Y/\alpha^3)$ fixes infinity and has degree $n$. Its action on $\eta$ is $\alpha$. If $\rho=-[q^{n-2}]M$, Vélu's formula gives $[W\eta]=[(nq-\rho)\eta]$ by summing translates over the kernel. Hence $\nu=\nabla_\theta\eta-\ell\eta$ has eigenvalue $-\alpha$ for $\ell=-1/6+\rho/(4n)$. This proves the CM field and computes all needed coefficients without a numerical identification of singular moduli.

### No. 93, a smaller certificate

Here use the classical CM theorem on the ring class polynomial (for example Cox, *Primes of the Form x² + ny²*, Chapter 3). The only primitive reduced forms of discriminant $-232$ are $(1,0,58),(2,0,29)$. Their $j$ values are obtained at nomes $q^2,q$ with $q=\exp(-\pi\sqrt{58})$. Their trace and norm are integers. For $T=z+1/z=-384238402$, direct substitution in $j=64(4-z)^3/z^2$ gives the candidate trace and norm
$64[64(T^2-2)-49T+24]$ and $4096(17-4T)^3$.

The function check93 in the certificate program encloses both invariants to within $1/2$ of these integers. Here are the error controls. Machin's formula with 85 terms in each arctangent bounds the error in $\pi$ by $10^{-115}$. Integer square root gives a lower bound for $\sqrt{58}$ within $10^{-100}$. Rounding their product down at 100 places and allowing ten units on either side therefore suffices. Decimal exponential is correctly rounded at 110 significant digits and the bounds are widened by $10^{-100}$. For $0<u<10^{-10}$ the tail after degree six of $u j(u)$ is at most $10(1000u)^7$. Indeed the coefficients are nonnegative by the product formula $E_4^3/\prod(1-u^k)^{24}$, and the value at $1/1000$ is less than ten by $\sigma_3(k)\le k^4$ and $\prod(1-u^k)^{24}\ge1-24u/(1-u)$. The first seven coefficients, obtained by multiplying these series, are in the code. This integer identification proves the claimed CM field.

## 2. Transfer at a nonrational argument

Work over an unramified extension containing the parameters and the CM eigenvalues. Let $\sigma$ be arithmetic Frobenius, $R=\sigma h/h$, $\chi=(-n/p)$ the quadratic character. Let $F$ be the signature-two digit matrix at $w=z/64$, followed by Taylor transport from $w^p$ to $\sigma w$. Rows act from the fibre at $t$ to that at $\sigma t$ in the basis $e_j=\nabla_\theta^j(\eta^2)$, $0\le j\le2$. The digit comparison cited above gives
$F=c_p(\mathrm{Sym}^2\Phi)^{-1}$ where $\Phi:H^1(E_{\sigma t}^{\rm Leg})\to H^1(E_t^{\rm Leg})$ is linearized crystalline Frobenius. Indeed the lift over $w^p$ and $\sigma t$ have equal residue and the comparison is horizontal. No equality of the two endpoint fibres is used.

Here $c_p=p^2$. Lemma 8.6 gives $(c_p/p^2)^6=1$. For $t\in\mathbb Z_p$ reducing away from $0,1,1/2$, the geometric trace of the scaled inverse square is $(c_p/p^2)(a_p^2-p)$, where $a_p$ is the trace of the Legendre curve. Only the first column of the digit matrix survives modulo $p$, so its trace is $S(4t(1-t))$. With $m=(p-1)/2$ and $H_p(t)=\sum_{k=0}^m\binom mk^2t^k$, Euler's criterion applied to the cubic gives $a_p\equiv(-1)^mH_p(t)$. Clausen's identity with the quadratic change of variable gives

$$
S(4t(1-t))\equiv\left(\sum_{k=0}^{p-1}\binom{2k}k^2(t/16)^k\right)^2\pmod{p^2}.
$$

Indeed the formal identity agrees through degree $p-1$ and all higher coefficients of these polynomials vanish modulo $p^2$ since an index above $m$ is required. Modulo $p$ the right side is $H_p(t)^2$. Since $m<p-3$ some admissible residue has nonzero value. Thus $c_p/p^2\equiv1\pmod p$, which fixes the sixth root.

The first entries of $e_0F,e_1F$ equal $S,K$ modulo $p^3$. Before Taylor transport the rows have entries $(S_j+O(p^3),O(p),O(p^2))$ by Corollary 2.5 and integral division by the regular pivot $1-z^p$. The logarithmic increment is divisible by $p$. In the first column the linear transport term sees only the third component, the quadratic one only the last two, since the companion matrix begins with rows $(0,1,0),(0,0,1)$. Higher terms have valuation at least $j-v_p(j!)\ge3$.

The alternating pairing of $\eta,\nu$ is a constant times $1/h$ since that of $\omega,q\omega$ is constant. Frobenius multiplies the cup product by $p$, so its determinant between these bases is $p/R$. The CM endomorphism extends under good reduction. For the class-polynomial argument only the field and its ordinary or supersingular reduction are needed. The other endomorphisms and isogenies are defined via rational functions over unramified extensions. Their rational-function presentations need no assumption on the leading coefficients of reduced denominators because the maps extend by good reduction. Naturality preserves the eigenlines for $\chi=1$ and interchanges them for $\chi=-1$. Consequently the mixed class $\eta\nu$ maps under $F$ to $\chi pR\,\sigma(\eta\nu)$. Its row is $(-\ell,1/2,0)$, proving

$$
K\equiv 2\ell S-2\chi pR\,\sigma\ell\pmod{p^3}.\tag{1}
$$

If $\chi=-1$, Deuring's reduction theorem gives supersingularity and $H_p(t)=0$ on the residue field. The squared polynomial above gives $S\equiv0\pmod{p^2}$. Differentiation gives $K\equiv0\pmod p$ since $h$ is a unit. This proves all inert zeros. No. 89 also uses (1).

## 3. The split formula

Suppose $\chi=1$. Choose the indicated isogeny $\psi:E_{\sigma z}\to E_z$ of degree $m$ with $\psi^*\omega=c\,\sigma\omega$. Compose its reduction after relative Frobenius to get an endomorphism $\pi$ of degree $mp$. In the ordinary reduction the endomorphism algebra is the CM field $\mathbb Q(\sqrt{-n})$, by the ordinary elliptic endomorphism theorem. The conjugate $\lambda$ of the eigenvalue on the holomorphic line is a unit, since the composition kills differentials in the special fibre and $p\nmid m$. Here the line is read on the CM lift via the extended CM action. Its two eigenvalues are conjugates because the action preserves trace and norm. The factor from $\eta=\omega/\sqrt h$ makes the eigenvalue of $\Phi$ between holomorphic lines $\pi/(c\sqrt R)$. Taking the first column of the inverse square yields

$$
S(z)\equiv R c^2\lambda^2/m^2\pmod{p^3}.\tag{2}
$$

For fixed $z$ take $m=c=1$. For $\sigma z=1/z$ take $m=2$, $c^2=-2$. Indeed the quotient by $(0,0)$ on $E_{\sigma z}$ has coordinates $X+1+C^\sigma/X,Y(1-C^\sigma/X^2)$, coefficients $-2,1-4C^\sigma$ and invariant differential unchanged. Division of the coordinates by $c^2,c^3$ gives $E_z$ since $1-4C^\sigma=4C$.

For fixed $z$ with $p=x^2+ny^2$, the unit root squared is the same at both arguments and is $4x^2-2p\pmod{p^2}$. Indeed the factor of norm $p$ is unique up to units and conjugation, the unit condition picks the same embedding, and the trace squared is $4x^2$. For Nos. 95, 96 and 97 use $2,7,7$ respectively in place of $n$ in the norm representation. For No. 88 the order restriction is justified below. For reciprocal arguments of degree two with even squarefree $n$, $p=2x^2+(n/2)y^2$ gives $\pi=\pm2x\pm y\sqrt{-n}$, so $\lambda^2/2\equiv2(4x^2-p)\pmod{p^2}$. The norm-$2$ prime is ramified, and the unit condition again selects the factor above $p$. No. 95 instead has $\pi=\pm2y\pm x\sqrt{-2}$ and $\lambda^2/2\equiv-2(2x^2-p)$.

## 4. Reciprocal pairs

For Nos. 86, 92, 94, and the principal case of 88, $z$ is fixed. In each case $R=(-1)^y$ for $p=x^2+ny^2$. Indeed all two-torsion on $E_z$ is rational precisely if $1-4C=1/(1-z)$ is a square, equivalently $R=1$. The corresponding condition on Frobenius is $\pi\equiv1$ modulo twice the endomorphism ring, because an endomorphism killing the full two-torsion factors through multiplication by two. For $n=5,13,37$ the order $\mathbb Z[\sqrt{-n}]$ is maximal, so this condition is exactly $2\mid y$.

For $n=25$ the reduction still has endomorphism order $\mathbb Z[5i]$. Otherwise it has $i$ and $5i$ kills all five-torsion. Specialization at $p\ne5$ would then force the same divisibility on the lift, giving an automorphism $i$, impossible since $j=64(4-z)^3/z^2\ne1728$. This proves the sign in this case too. Formula (2) gives $U(S)=0\pmod{p^3}$ and $V(S)\equiv(-1)^y(8x^2-4p)\pmod{p^2}$. For No. 88, replacing $x$ by the odd coordinate of the sum of two squares absorbs the sign. Formula (1) gives
$K\equiv2\ell(-1)^y(4x^2-3p)\pmod{p^2}$, which gives exactly No. 86's weighted formula and both principal moments of No. 88.

For Nos. 87, 90, 91, 93, 95 write $g=a^{r/2}$, $H=a^{r/4}$, $T=g+1/g$, $J=(g-1/g)/D$, $M=HH'$. Then $z=-g^2$, $h=H\sqrt T$. Write $e=(-1/p)$. The table follows from the quadratic characters in Sun's cases.

| No. | $T$ | $J$ | $M$ | $(T/p)$ fixed | $(T/p)$ switched |
|---|---:|---:|---:|---|---|
|87|18|8|−1|$e$|$-e$|
|90|6|2|−1|$e$|$e$|
|91|198|70|−1|$e$|$e$|
|93|19602|3640|−1|$e$|$-e$|
|95|98|10|1|$e$|$e$|

For fixed arguments $R=e$, giving $U(S)\equiv0\pmod{p^3}$ and $V(S)\equiv e(8x^2-4p)\pmod{p^2}$. When Sun writes $(-1)^y$ instead, equality follows from the form modulo four. For switched arguments $R=M(T/p)/g$, so (2) gives
$(U(S),V(S))\equiv M(T/p)(J,-T)\lambda^2/2\pmod{p^2}$.
Substitute the two norm formulas at the end of §3. This yields the coefficient pairs $(16,-36),(-4,12),(-140,396),(7280,-39204)$ multiplying $e(4x^2-p)$ and $(-20,196)$ multiplying $e(2x^2-p)$ in No. 95.

### No. 88, switched arguments

Let $g=a^{12}=161+72\sqrt5$. Here $h=a^6\sqrt{-144\sqrt5}$ and $R=\iota/g$, with $\iota^2=-1$, $\iota\equiv5^{(p-1)/4}\pmod p$. Write $p=x^2+Y^2$, $x$ odd, $Y$ even, and choose the sign of $Y$ so that $\beta=x+iY$ is a unit at the chosen place. The Gaussian unit root of norm $2p$ in the order $\mathbb Z[5i]$ is $\lambda=\pm(1+s i)\beta$, where $s=\pm1$ satisfies $Y+sx\equiv0\pmod5$. This determines $s$ since $p$ is a nonsquare modulo five and hence $Y/x\equiv\pm1\pmod5$.

We claim $\iota=s i$. Choose the overall sign of $\beta$ so its conjugate is primary. By Gaussian quartic reciprocity applied to the primary factors $-1\pm2i$ of $5$, the two reciprocity signs cancel and
$(5/\bar\beta)_4=(\bar\beta/5)_4$.
In the residue field of $-1+2i$, $i=-2$. The two factors of the latter symbol, written in this field, give $(x+2Y)/(x-2Y)=(1-2s)/(1+2s)=-2s$ modulo five. The inverse for the second factor comes from conjugating the fourth roots of unity. This proves the claim by the definition of the quartic symbol at $\bar\beta$ and uniqueness of lifts of fourth roots of unity.

Consequently $S\equiv\beta^2/g$ by (2). Since $\beta^2\equiv4x^2-2p\pmod{p^2}$, the two outputs are $-144(4x^2-2p)$ and $322(4x^2-2p)$. Modulo $p$ use $K=2\ell S$ with $1/g=161-72D$. This gives $U(K)=110x^2/3$ and $V(K)=-82x^2$.

## 5. The remaining pairs

No. 96 has $h=3a/8$. For split primes $D$ is fixed and $R=1$. With $L=\lambda^2\equiv4x^2-2p\pmod{p^2}$ we have $S\equiv L$ modulo $p^3$ and $K\equiv2\ell(L-p)$ modulo $p^3$. Thus $U(S)$ vanishes at the stronger precision, $V(S)\equiv8x^2-4p$, and the moments are $(3p-4x^2)/42$ and $(3p-4x^2)/2$ modulo $p^2$.

For Nos. 89 and 97 the conjugate curves have identical $j$, respectively $8000$ and $16581375$. Choose $h=5+2D$ and $255+16D$, respectively. On a switch, the isomorphism in short coordinates uses $c^2=Q'P/(QP')$, verified by $c^4=P'/P$, $c^6=Q'/Q$. Thus $Rc^2$ equals $3-D$ and $-127+8D$, respectively. On a fixed argument $R=c=1$. These equalities are computed in the number field before reduction. In particular, $Rc^2$ has norm one and is integral in both rows, so $c$ is a unit wherever $h,h'$ are units. A vanishing reduction of $P$ or $Q$ does not introduce a further exclusion.

Let $L$ again be the square of the unit root of norm-$p$ Frobenius up to the isomorphism. For split primes put $S=(Rc^2)L$ and apply (1). The resulting rows hold modulo $p^3$.

| No. | Action | $U(S)$ | $V(S)$ | $U(K)$ | $V(K)$ |
|---|---|---|---|---|---|
|89|fixed|0|$2L$|$(p-L)/14$|$4(p-L)/7$|
|89|switch|$-2L$|$6L$|$(5L+31p)/14$|$(-8L-44p)/7$|
|97|fixed|0|$2L$|$8(p-L)/399$|$32(p-L)/57$|
|97|switch|$16L$|$-254L$|$-776L/399-50248p/3591$|$1760L/57+37984p/171$|

The three affine combinations in No. 89 cancel $L$ exactly and leave $4p,-132p,62p$. For the remaining assertions insert $L\equiv4x^2-2p\pmod{p^2}$. In the switched split case of No. 97, $p\equiv3\pmod4$ forces $y$ odd. For No. 89 at inert primes (1) gives $(14U(K),7V(K))\equiv(-p,-4p)$ when fixed and $(-31p,44p)$ when switched. The two cases are $p\equiv7,5\pmod8$, respectively, precisely the two requested signs.

## 6. Exceptional places and reproducibility

The odd prime divisors of the norms of $1-z$, in row order from 86 to 97, are respectively
$\varnothing,\{3\},\{3,5\},\{7\},\{3\},\{3,11\},\{3\},\{3,11\},\{3,7\},\{7\},\{3\},\{3,19\}$.
The union with odd divisors of $nD^2$ and primes below eight is contained in $\{3,5,7,11,13,19,29,37\}$. The [finite check](../tools/lucas81_residues.py) computes the original Lucas recurrences from $(0,1)$ and $(2,A)$ and tests every applicable formula directly, retaining the special exclusions of 3 and 19. Run from the repository root with Python 3 and SymPy, with assertions enabled.

```sh
python tools/lucas81_cm.py
python tools/lucas81_residues.py 101
```

The second command includes every exceptional place and also checks the generic formulas on a sample of good primes. All checks use integers or exact rationals. Only the exceptional evaluations are needed in addition to the algebraic argument.

## 7. No. 85 and the choice of square root

We use the same first-column argument for signature three. Write
$f(t)=\sum_{k<p}\binom{2k}k\binom{3k}k(t/27)^k$,
$z=4t(1-t)$, and
$S_3(z)=\sum_{k<p}\binom{2k}k^2\binom{3k}k(z/108)^k$.
For signature six below replace the coefficients of $f$ by $(6k)!/((3k)!(2k)!k!)$ and $27$ by $432$. Replace those of $S_3$ by $(6k)!/((3k)!k!^3)$ and $108$ by $1728$ to obtain $S_6$.

In either signature $d=3,6$, Clausen's identity gives $S_d(z)\equiv f(t)^2\pmod{p^2}$. To check truncation, the valuation of each coefficient of $f$ at $k<p$ is the number of thresholds $p/d,(d-1)p/d$ exceeded. Thus for $i+j\ge p$ the product of coefficients has valuation at least two. For $S_d$ the extra factor $\binom{2k}k$ makes each term with $2k\ge p$ vanish at this precision. This also justifies differentiation of the congruence as a polynomial.

The signature-three model is $Y^2=X^3+(X+t/27)^2/4$. Its Hasse invariant, obtained by extracting degree $p-1$ of the cubic raised to $m=(p-1)/2$, equals $f(t)$ modulo $p$. Indeed the coefficient of $(t/27)^k$ is $4^{k-m}\binom mk\binom{2m-2k}k$. For signature six use $Y^2=X^3+X^2/4-t/432$, where the corresponding coefficient of $(t/432)^k$ is $(-1)^k4^{3k-m}\binom m{3k}\binom{3k}k$. Reducing $m$ to $-1/2$ gives the claimed coefficients. Thus the trace normalization in §2 works unchanged, since the Hasse polynomial has constant one and degree at most $\lfloor p/d\rfloor$. Formula (2) for these models with their original differentials has **no factor $R$** because there is no scaling of the differential. In (1) the factor $R$ remains in signature three, since the coefficient of the second-kind differential is $-3/(2t-1)$ by §12.2 of *Supercongruences for Apéry-like sequences and truncated periods*.

For (i) take $d_0=5$, $t=(1+\sqrt5)/2$. For (ii) take $d_0=2$, $t=(2+\sqrt2)/4$. Let $T_t=(0,t/54)$, a point of order three by the tangent line. In short coordinates $q=X+1/12$ the coefficients are
$P=t/54-1/48$, $Q=t^2/2916-t/648+1/864$.
The routine signature3 in the certificate program checks these facts by the same rational-function identity as §1, replacing $n^2P,-n^3Q$ by $c^4P_{1-t},c^6Q_{1-t}$ for maps to the partner.

- There is a degree-three map from either curve to its partner with differential $c=\sqrt{-3}$ and kernel generated by its marked point. The reverse normalized map is the negative of its dual.
- There is a map $\tau:E_t\to E_{1-t}$ of degree $d_0$ with differential $\sqrt{d_0}$, sending $T_t$ to $\epsilon T_{1-t}$, with $\epsilon=-1,+1$ respectively.
- The endomorphism with differential $\alpha=\sqrt{-3}\sqrt{d_0}$ yields $\ell=-2/15,-1/12$ respectively, by the kernel sum and connection of §12.2. Equivalently it is $\psi\tau$ with $\psi:E_{1-t}\to E_t$ the degree-three map.

All the primes in No. 85 split in the CM field. For $\sigma t=t$, $p=x^2+3d_0 y^2$, Frobenius has trace $2x$ with $x\equiv1\pmod3$. Indeed the trace has magnitude $2|x|$ by the norm representation and uniqueness up to units and conjugation, and $T_t$ is rational so the trace is $p+1$ modulo three. By the Hasse formula $f(t)\equiv2x\pmod p$. Squaring and using (2) gives
$f(t)\equiv2x-p/(2x)\pmod{p^2}$.

For $\sigma t=1-t$, write $p=3a^2+d_0 b^2$, $b\equiv1\pmod3$. The composition $\psi F_{\rm rel}$ has norm $3p$, hence equals $3a_0+b_0\alpha$ with $a_0=\pm a$, $b_0=\pm b$, since three is ramified. Cancelling $\psi$ gives $F_{\rm rel}=a_0\widehat\psi+b_0\tau$. On $T_t$ this forces $b_0=\epsilon b$. The eigenvalue $\pi=3a_0+b_0\alpha$ on differentials vanishes modulo $p$. Its conjugate $\lambda$ therefore reduces to $-2b_0\alpha$. On the quotient by holomorphic differentials the multiplier of $\psi$ is $3/c=-c$ by duality, and that of relative Frobenius is the Hasse invariant $f(t)$ by the Cartier formula. Thus $f(t)\equiv2b_0\sqrt{d_0}\pmod p$. Formula (2) gives $f(t)^2\equiv-\lambda^2/3\equiv4d_0 b^2-2p\pmod{p^2}$. The unique lift with this sign is

$$
f(t)\equiv 2\epsilon b\sqrt{d_0}-\frac{p}{2\epsilon b\sqrt{d_0}}\pmod{p^2}.
$$

Finally (1) and differentiation give
$t f'(t)\equiv\ell(1-2t)(f(t)-Rp/f(t))/(1-t)\pmod{p^2}$ with $R=1,-1$ on the fixed and switched branches. Apply $U,V$ to $f$ and $t f'$, using divisors $\sqrt5,2\sqrt2$ in the two cases. On the fixed branches $V(f)=4x-p/x$, the two $U(t f')$ are $-2(2x-p/x)/15,(2x-p/x)/6$ and the affine $V$ combinations are $4x,-2x$. On the switched branches $U(f)=p/(5b)-4b,2b-p/(4b)$ respectively. The pairs $(U(t f'),V(t f'))$ are $(4b/3,4b/3)$ and $(b/3,4b/3)$, as required.

## 8. No. 98, a counterexample and proposed corrected statement

### Part (i)

At $p=5=1^2+2^2$, the two sums are $19,18$ modulo 25. The printed values are $12,14$. In the branch $p\equiv5\pmod{12}$ replace the two multipliers $8/7,-32$ of $(xy/3)xy$ by **$-4/7,16$**, where the parentheses denote the Legendre symbol. The following argument gives the corrected values and retains the other branches.

Take $z=-3(12+7\sqrt3)/2$, $t=(9+3\sqrt3)/4$. In §7's signature-three short model $Q=0$, $P=(3+2\sqrt3)/144$, so the curve has CM by $\mathbb Z[i]$. The divisor for $U$ is $14\sqrt3$. Inert zeros follow from the square identity in §7. When $p\equiv1\pmod{12}$ the parameter and marked three-torsion point are rational modulo $p$. Frobenius acts as the identity on this point and its multiple by $i$. These points are independent since $X^2+1$ is irreducible modulo three. Consequently the Gaussian Frobenius is one modulo three and its real coordinate has square $x^2$ in $p=x^2+9y^2$. Formula (2) without $R$ gives the same unit root squared modulo $p^3$ at both points. Thus $U=0\pmod{p^3}$ and $V=8x^2-4p\pmod{p^2}$.

When $p\equiv5\pmod{12}$ use the isomorphism from the conjugate short model with scaling $c^4=P'/P=-(2-\sqrt3)^2$. Let the composition with relative Frobenius be $\pi=x+iy$. The quantity $C=(xy/3)xy$ is independent of signs or permutation. Write $s=(xy/3)$. On the marked point $T$, the abscissa of $\pi T$ is that of $T+s iT$. Since $q(T)=1/12$, $Y(T)=t/54$ and $iT=(-q(T),iY(T))$, the addition formula gives $-si(2+\sqrt3)/12$. The same abscissa from the isomorphism is $1/(12c^2)$. Hence $c^2=si(2-\sqrt3)$, with the sign fixed already by reduction. As $\pi$ is divisible by $p$ at the chosen place, $\bar\pi^2\equiv-4ixy\pmod{p^2}$. Formula (2) without $R$ gives $S_3\equiv4(2-\sqrt3)C$. Taking $U,V$ proves the correction.

### Part (ii)

Set $z=1728(360+161\sqrt5)/819200$, $h^2=1-z$, $t=(1+h)/2$. The short signature-six model of §7 has coefficients $-1/48,-h/864$. Rescale the short abscissa by $h$ and ordinate by $h^{3/2}$ to get $P=-1/(48h^2), Q=-1/(864h^2)$ and differential factor $h^{-1/2}$. The routine signature6 verifies the polynomial identity from §1 with scale $(1+\sqrt{-35})/2$ of norm nine, proving CM by the maximal order of discriminant $-35$.

For $(p/35)=-1$ the square identity gives the two inert zeros whenever the Lucas divisor $322\sqrt5$ is a unit. For $(p/5)=(p/7)=1$ both arguments are fixed. The split prime has $4p=x^2+35y^2$ since the two reduced forms of discriminant $-35$ are $(1,1,9)$ and $(3,1,3)$, the second representing only nonsquares modulo five among units. Thus (2) now **with** $R$ gives $S_6\equiv R\lambda^2\pmod{p^3}$ at either argument, with common $\lambda^2\equiv x^2-2p\pmod{p^2}$. The product of the two signs equals $(-1/p)$ since

$$
(1-z)(1-z')=-\frac{(7\cdot19\cdot31)^2}{2^{18}5^3}.
$$

Equal signs give the claimed $U$ cancellation and $V=\pm(2x^2-4p)\pmod{p^2}$. Opposite signs give $V=0\pmod{p^3}$. For §§7–8 the additional exceptional primes beyond $3,5,7$ are $11$ in part (i), and $19,23,31$ in part (ii). All applicable assertions at these primes are included in the same residue script, with the printed exclusion of 23 for the inert $U$ sum. In §7 the only additional possible divisors of the model parameters are already among $2,3,5,7$.

## 9. No. 100, failure at the third power

Take $p=5=2\cdot1^2+3\cdot1^2$. The first five central Delannoy numbers are $1,3,13,63,321$, and $u_k(6,1)$ begins $0,1,6,35,204$. Therefore the five residues of $(128k+53)D_k^3u_k(6,1)$ modulo 125 are $0,12,113,115,110$. They sum to **100 modulo 125**, whereas $30p$ is **25 modulo 125**. This refutes the printed clause on p. 84. The failure also occurs at 29, where the left side minus $30p$ is $21025$ modulo $29^3$. Both differences are divisible by $p^2$. This is no proof of a general replacement modulo $p^2$, and the other clauses require independent treatment.
