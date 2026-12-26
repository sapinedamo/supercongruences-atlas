# Three proposed proofs covering four records

[Review](REVIEW_81.md) · [Rational checks](../tools/check_frontier_81.py) · [Symbolic checks](../tools/check_jets_81.py)

The sources are [2021, 2.30](https://arxiv.org/abs/2111.04538v2), [2020-C, 2.31 and 2.35](https://arxiv.org/abs/2007.12042v4) and [AIMS, 5.31](https://doi.org/10.3934/math.2022153). The two 2.31/5.31 records share an argument and differ in precision.

We use S. Pineda Montoya and V. Menđušić, [*Supercongruences for Apéry-like sequences and truncated periods*, v1](https://hexagonmath.org/2612.08173v1), denoted by MS. The inputs are Theorems 14.4 and 14.6, Theorem 28.1 with Corollary 28.3 and the canonical quotient in §§4 and 14.3. We also use the [CM calculations for 216](TOWERS_81.md#at-172-input) and [the cubic pair](TOWERS_81.md#at-252-and-at-298-inputs). These arguments inherit the transfer and crystalline comparison hypotheses of those preprints. The second-order local comparison below is an additional proposal for review.

## Common identities

For the cubic take $g_k=\binom{2k}k^2\binom{3k}k$, $N=108$, $c=2/9$. For the sextic take $g_k=(6k)!/((3k)!(k!)^3)$, $N=1728$, $c=5/36$. Put $z=N/b$ and $s_k=g_k/b^k$. Write $S,K,T,U$ for the sums with weights $1,k,k^2,k^3$ and $C,D,V$ for those with weights $(k+1)^{-1},(k+1)^{-2},(2k-1)^{-1}$, always $0\le k<p$. Reduce rational sums after cancellation. Put $e=(p/3)$.

The recurrence $(k+1)^3s_{k+1}=z(k+1/2)(k^2+k+c)s_k$ gives, modulo $p^3$,

$$
\begin{aligned}
(1-z)U&=z(3T/2+(c+1/2)K+cS/2),\\
V&=-4(1-z)T+(4z-2)K+(4zc-1)S,\\
2(1-z)ST&=(1-z)K^2+zSK+cz(S^2-p^2).
\end{aligned}
$$

Sum the recurrence directly and after division by $2k+1$. The omitted polynomial endpoint has valuation at least three by Legendre's formula. For the last equality use the [polynomial calculation](RECIPROCAL_SUMS.md) with $a_k=g_k/N^k$. It uses only the recurrence and $a_p\equiv a_1=c/2\bmod p$ by Lucas. In the cubic case the same reference gives

$$
C=2S+9K/2-9(1-z)T/z-p^2\pmod{p^3},\quad
D=9(1-1/z)K-9S/2+13C/2-p\pmod{p^2}.
$$

These follow from division by $k+1$ and $(k+1)^2$, retaining $s_{p-1}/p^3\equiv-1\bmod p$.

## AT-302

Here $p>5$, $b=(-960)^3$, $z=-1/512000$, $d=(-15/p)$. The source has no case at $p=43$. MS §28 row nine gives $5418K+263S\equiv263dp\bmod p^3$. Eliminate $ST$ to get

$$
SV\equiv-2(1-z)K^2-2(1-z)SK+(2zc-1)S^2+2czp^2\pmod{p^3}.
$$

For $p\ne7,43$ put $a=263/5418$, so $K=a(dp-S)$. At inert primes $S=0\bmod p^2$, giving $SV/p^2\equiv-2(1-z)a^2+2cz=-933889/198144000\bmod p$. At $p=7$ direct summation gives $S=196$, $V=222$, $SV=294$ modulo 343.

At split primes $4p=x^2+43y^2$, $dS\equiv x^2-2p=2p-43y^2=:L\bmod p^2$ is a unit. Divide by $S$ and use $(p-L)^2/L\equiv L-2p\bmod p^2$ to get

$$
dV=-2(1-z)a^2(L-2p)-2(1-z)a(p-L)+(2zc-1)L
=\frac{140501}{3600}y^2-\frac{4384321}{2304000}p\pmod{p^2}.
$$

This concerns the earlier 2.35 only.

## AT-172

Here $p>3$, $b=216$, $z=1/2$ and $6K+S=ep\bmod p^3$. In the split case put $L=4x^2$ for $p=x^2+6y^2$ and $L=8x^2$ for $p=2x^2+3y^2$. MS Theorem 14.6 gives $S=L-2p-p^2/L$. Substitution into the product identity and the cubic recurrence gives

$$
T=\frac L{24}-\frac p{12}+\frac{ep}{18}-\frac{5p^2}{36L},\qquad
U=\frac{23L}{432}-\frac{23p}{216}+\frac{11ep}{54}-\frac{43p^2}{216L}\pmod{p^3}.
$$

The two forms have $e=1,-1$, respectively. At inert primes $S=0\bmod p^2$, $K=ep/6\bmod p^2$. The formula for $C$ gives $T=-C/9+ep/12$. Thus $U=3T/2+13K/18+S/9=-C/6+53ep/216\bmod p^2$. This includes $k=p-1$. The primes through 23 are also covered by the direct rational checks.

## AT-252 and AT-298

Here $p>5$. Use subscripts 1 and 2 for $b=-27,3375$, with $z_1=-4,z_2=4/125$. The first moments satisfy $K_i=k_i(ep-S_i)$ modulo $p^3$ with $k_1=4/15$, $k_2=4/33$ away from 11.

### Split primes

Write $p=ax^2+(15/a)y^2$, with $a=1,3$ and $e=1,-1$, respectively. Set $Y=y^2/a$, $L=4ax^2=4p-60Y$. By MS Theorem 14.4 both $S_i=e(L-2p-p^2/L)$ modulo $p^3$. Solve the product identity for $T_i$ by dividing by $2(1-z_i)S_i$, a unit. Substituting the first moments and $p^2/L\equiv-p^2/(60Y)$ gives

$$
\begin{aligned}
C_1&=e(-84Y+2p)-p^2,& C_2&=e(60Y+2p)-p^2,\\
D_1&=-96eY-(1-e)p,&D_2&=e(-1320Y+37p)-p,\\
V_1&=e(148Y/3-26p/9+p^2/(36Y)),\\
V_2&=e(3508Y/75-1954p/1125-287p^2/(22500Y)).
\end{aligned}
$$

Read $D_i$ modulo $p^2$ and the other four modulo $p^3$. This gives both versions by reduction.

### Inert primes

MS §14.3 gives $S_i=0\bmod p^2$ for $p>23$. With $n=\lfloor p/3\rfloor$, $j=\lfloor p/15\rfloor$ and $(c_7,c_{11},c_{13},c_{29})=(16,4,256,64)$, equation (9.3) and §14.3 give $T_1=c_{p\bmod30}\binom nj^2/(450\cdot5^n)\bmod p$. Hence

$$
C_1\equiv \frac{c_{p\bmod30}}{40\cdot5^n}\binom nj^2\pmod p.
$$

The comparison one digit beyond MS (14.4) is

$$
T_2\equiv \frac{100}{121}T_1+\frac{536}{3993}ep\pmod{p^2}. \tag{J}
$$

Using $C_1=9K_1/2+45T_1/4\bmod p^2$, insertion into the reciprocal formulas yields

$$
\begin{aligned}
D_1&=13C_1/2+(3e-1)p,&V_1&=-16C_1/9-8ep/3,\\
C_2&=-20C_1-12ep,&D_2&=-130C_1-(1+111e)p,\\
V_2&=-64C_1/225-152ep/375\pmod{p^2}.
\end{aligned}
$$

For $p=7,11,13$ the five comparisons and the table are checked directly in the linked script. This covers the exceptional inert primes with no division by a slope.

### Proposed second derivative comparison

We detail the extra parity input for (J). In the notation of (N6.2) and (14.2) put

$$
X=-3+4\sqrt5/3,\quad P=x(1-x)(1-9x),\quad M=(1+3x)^2,\quad
t=27x(1-x)^2/(1+3x)^3,\quad z=4t(1-t).
$$

Let $m=(1/9-x)/(1-x)$, $v=z\circ m$ and $D=m'P(M\circ m)/((P\circ m)M)$. At $X$, $(z,v,D)=(-4,4/125,-5/2)$. Here $D$ denotes the change of period. Use an odd parameter $u$ at $X$ with $du/dx=1$ there.

The period ratio $\alpha=(3+\sqrt{-15})/6$ in row 14 satisfies $3\alpha^2-3\alpha+2=0$. The matrix with rows $(3,-4),(6,-3)$ fixes it, has determinant 15 and square $-15I$. It gives a self-isogeny with cyclic kernel of order 15 and derivative $-1$ on the period ratio. Take the germ $g$ of the correspondence at the point, choosing the kernel and the two central level markings via the projections to the elliptic moduli curve. Both projections are étale locally for $p>23$. Indeed the isogeny and the level-six marking have order prime to $p$, and $j=27(1+8t)^3/(t(1-t)^3)$ at $X$ and its conjugate avoids 0 and 1728 there. Markings lift uniquely on the corresponding formal neighbourhoods by étaleness. The dual kernel is carried to the same kernel since the dual endomorphism is its negative. The germ is an involution by the dual isogeny relation. Thus $u=(x-x\circ g)/2$ has the required derivative and parity.

As in [MS, pp. 28–29](https://hexagonmath.org/pdf/2612.08173v1#page=29), canonical quotient commutes with this correspondence. On the ordinary locus the prime-to-$p$ isogeny carries the connected canonical subgroup isomorphically to its counterpart. Both quotients induce the same point with the transported torsion in the conjugate correspondence. The equality holds in the localized ring modulo $p^2$ and hence in the meromorphic Laurent expansions at the missing point. This argument does not evaluate a canonical subgroup at a supersingular curve.

Write $U$ for the image coordinate at the conjugate centre, $\sigma$ for arithmetic Frobenius on constants, $J=(du/dx)P/M$ and $H=H_{3,p}(z)$. By MS (N6.4)–(N6.5) and §14.3, $U$ is odd, $U\equiv u^p\bmod p$ and has at worst a simple pole modulo $p^2$. The series $E=JH/J^\sigma(U)$ is even with a double zero modulo $p$, and $UE=-pu$ through degree two modulo $p^2$. Writing $j_0=J(0)$ and $q=J'(0)/j_0$ in coordinate $u$, we get

$$
H'(0)=-p\,\sigma(J'(0))/j_0,\qquad
UH=-p\,\sigma(j_0)(u-qu^2)/j_0
$$

at the same precisions. Expand $H=E J^\sigma(U)/J$ and use $H(0)=0\bmod p^2$. Terms with $U^2$ cannot contribute in these degrees because $p>23$.

Let $a=(\log z)'$, $b=(\log v)'$, $l=(\log D)'$ at zero in coordinate $u$. Since $j_0a=1-2t(X)=\pm\sqrt5$, its Frobenius factor is $(5/p)=-e$. Now $H'(0)=aK_1=ak_1ep$, so $q=k_1a\bmod p$. This determines $u_{xx}=k_1a-(\log(P/M))_x\bmod p$ at $X$. Put $a_2=(\log z)_{xx}-a u_{xx}$ and $b_2=(\log v)_{xx}-b u_{xx}$.

The quotient in MS §14.3 is $H_{3,p}(v)=DH/D^\sigma(U)\bmod p^2$. Its first derivative gives $bK_2=aK_1+p\sigma(j_0)\sigma(l)/j_0$. Its second derivative, using the quadratic term of $UH$, gives

$$
b^2T_2+b_2K_2=a^2T_1+a_2K_1+2laK_1+
2(l-q)(bK_2-aK_1)\pmod{p^2}.
$$

Here $D(X)$ is rational, so the constant multiplier is one. Direct differentiation gives $a/b=10/11$, $l-k_1a=-k_2b$, $(a_2+2k_1a^2)/b^2=200/363$ and $(-2k_2b^2-b_2)/b^2=-38/363$, the last two modulo $p$. Thus the extra coefficient is $(200k_1-38k_2)/363=536/3993$. This proves (J) under the stated comparison inputs. The symbolic calculation checks these rational identities only. The geometric parity argument merits independent review.
