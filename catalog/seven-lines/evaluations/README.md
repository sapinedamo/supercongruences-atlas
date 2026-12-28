# Seven Lines · equation and proof index

**[All 7,308 presentations in one table](equations.csv)** · [Named evaluations](#thirty-named-presentations) · [Proof locations](#proof-locations) · [Earlier axis data](../) · [Six classical specializations](#six-classical-specializations)

27 December 2026. The index records the weighted series of Seven Lines and its real continuations. It is separate from the finite-prime supercongruence tables. The family links open smaller copies of the same CSV.

| Family | Presentations | Public source identified | Proof in draft only in this index |
|---|---:|---:|---:|
| [IX-6](IX-6.csv) | 348 | 3 | 345 |
| [VII-14a](VII-14a.csv) | 352 | 1 | 351 |
| [VII-14b](VII-14b.csv) | 2,304 | 4 | 2,300 |
| [VII-2a](VII-2a.csv) | 1,571 | 4 | 1,567 |
| [VII-2b](VII-2b.csv) | 1,268 | 2 | 1,266 |
| [VII-34](VII-34.csv) | 351 | 2 | 349 |
| [VIII-6](VIII-6.csv) | 1,114 | 5 | 1,109 |
| **Total** | **7,308** | **21** | **7,287** |

We count 3,637 axis entries, 3,654 arc entries and 17 additional presentations. Three previously named arc entries are already counted in the arcs. The six duplicate pairs below leave 7,302 different normalized term sequences in the draft classification. This is not a count of new identities.

## Reading an equation

Use the row's family and parameter $x$ in [parameters(i,x)](../catalog.py) to get three pairs $(b_j,c_j)$ and $z$. The family indices in that function, starting at zero, are VIII-6, VII-14a, VII-14b, VII-2a, VII-2b, VII-34 and IX-6. With $T_n(b,c)=[t^n](t^2+bt+c)^n$ the equation is

$$
\sum_{n=0}^\infty (n+W) z^n \prod_{j=1}^3 T_n(b_j,c_j)=\frac{C}{\pi}.
$$

All four numeric columns are rounded for display. A decimal is never the definition of an exact CM value. Read the equation at the input specified by its key and the indicated theorem. The grid key is line / $N$ / sign for $\tau=i\sqrt{N/\ell}$ at the level in the line name. The sign selects the inverse approaching zero. An arc key gives the branch followed by the primitive triple $a,b,c$ for $\tau=(-b+i\sqrt{4ac-b^2})/(2a)$. L and R specify opposite sides of real part $1/3$ on the separated component. Other keys are in the named table. In IX-large the bigger root is the reciprocal of four times the smaller root with the same $N$.

At VII-14b-R/14,-12,3 one must take the limit of the entire summand at $x=1$. The odd coefficients vanish and $a_{2m}=(4m)!/((m!)^4 2304^m)$. Here $W=1/4$ and $C=\sqrt3/2$. The zero in the column for $z$ does not truncate the series.

For example N16 uses $x=9/7$, $W=39/140$ and $C=5750\sqrt3/(63\cdot140)$. In the VIII-6 parametrization put $B=(3-x)(9+x)$. Its left side is

$$
\sum_{n\ge 0}(n+39/140)T_n(1-x,1)T_n(B,9B)^2
\left(\frac{x}{B(3+x)^4}\right)^n .
$$

## Proof locations

The public source column lists a proof of the evaluation, possibly after reduction. It need not prove the whole continuation. “unlisted” means that this index supplies no public proof of that row. It makes no assertion about all literature. The draft column records a written argument under review. A dash means that the public proof is the reference used directly. No entry in this selection is supported solely by a numerical test. The final column before the duplicate marker gives the number of indices in a direct numerical check, including zero coefficients. Direct summation cannot prove an exact identity.

| Code | Where to read the argument |
|---|---|
| SL C | S. Pineda Montoya and V. Menđušić, [Seven Lines of Trinomial Series](https://hexagonmath.org/2612.09664v1), Theorem C, N1–N15 and Z.-W. Sun's VII7. [Original code](https://doi.org/10.5281/zenodo.25697879). |
| SL N15 | The same theorem for the smaller IX-6 root. The two presentations agree by the symmetry of the coefficients. |
| Sun VII | Z.-W. Sun's VII1 and VII2, see V. Menđušić and S. Pineda Montoya, [Nine series of Sun](https://hexagonmath.org/2612.07950v1) and references there. Both VII2 lifts represent the same sum. |
| Classical | The $N=3$ factorial evaluation in the table below, after reindexing. |
| I+ | V. Menđušić and S. Pineda Montoya, *First-moment corrections and CM evaluations on seven real families of trinomial series*, joint working draft. Numbers denote sections unless a result is specified. |
| I+ Cor.B | N16, proposed numerically in Seven Lines (8.3). Menđušić's continuation gives the proof in the draft. This label is distinct from a grid parameter $N=16$. |
| I+ P7 | §27, Proposition 7 on the grid, using the CM transfer of §21. |
| I+ T5 | §24, Theorem 5 on the Fricke circle. |
| I+ T6 | §26, Theorem 6 on the separated VII-14b component. The positive correction on the right arc is essential. The exceptional limiting summand also uses §18. |
| I+ 19, 24, 25 | Intersections with Sun, the cancellation examples and the further real CM evaluations. |
| XVI | Companion draft, §§6–7 on endpoint decisions and enumeration, §10 on coincidence of normalized summands. |

Arc-21 is related to [Zudilin, Theorem 1 and (7)](https://doi.org/10.1017/S0004972713000233) and [Campbell, Cooper and Ye, Table 16](https://arxiv.org/abs/2602.09352). I+ §24 gives the change of variables. No priority claim is attached to that presentation or inferred from the absence of a public reference in the index.

## Thirty named presentations

| Label | Line | Exact x or rule | W approx. | C approx. | Public source | Draft |
|---|---|---|---:|---:|---|---|
| N1 | VII-14a | -1/9 | 0.2720797720798 | 0.2984797915375 | SL C | - |
| N2 | VII-14b | 1/5 | 0.08333333333333 | 3.508204760701 | SL C | - |
| N3 | VII-14b | 1/7 | 0.0467032967033 | 1.840745966799 | SL C | I+ P7 |
| N4 | VII-14b | -1/7 | 0.3379401569057 | 0.2612098718318 | SL C | - |
| N5 | VII-34 | -2/5 | 0.1847721396251 | 0.7604228314912 | SL C | - |
| N6 | VII-2a | 2/9 | 0.228835978836 | 1.535474439979 | SL C | I+ P7 |
| N7 | VII-2b | 1/54 | 0.2054377313416 | 1.372188904983 | SL C | I+ P7 |
| N8 | VII-2b | (33-4sqrt65)/294 | 0.1594314085561 | 0.5603977680664 | SL C | I+ P7 |
| N9 | VIII-6 | 1/3 | 0.2481481481481 | 1.942361219926 | SL C | - |
| N10 | VIII-6 | 1/11 | 0.2022144522145 | 0.77981977763 | SL C | I+ P7 |
| N11 | VIII-6 | 3/65 | 0.1814723285764 | 0.6344411816472 | SL C | I+ P7 |
| N12 | VIII-6 | -3/35 | 0.2237267080745 | 0.6143111622713 | SL C | - |
| N13 | VIII-6 | -3/67 | 0.194721680352 | 0.5617700358188 | SL C | I+ P7 |
| N14 | IX-6 | (2-sqrt3)/4 | 0.1668717948718 | 1.317841500785 | SL C | I+ P7 |
| N15 | IX-6 | (5-sqrt21)/4 | 0.178231292517 | 2.314944526866 | SL C | - |
| Sun-VII7 | VII-34 | 1/4 | 0.1554205088212 | 0.758522875223 | SL C | I+ 19 |
| N16 | VIII-6 | 9/7 | 0.2785714285714 | 1.129171444844 | unlisted | I+ Cor.B |
| VII-2a-N9 | VII-2a | (2+10sqrt2)/49 | 0.2404499285723 | 2.701859979236 | unlisted | I+ 25 |
| Sun-VII2 | VII-2a | 2-4sqrt2/3 | 0.2083333333333 | 0.948590217441 | Sun VII | I+ 19 |
| Sun-VII2b | VII-2a | 2+4sqrt2/3 | 0.2083333333333 | 0.948590217441 | Sun VII | I+ 19 |
| Sun-VII1 | VII-2a | 8 | 0.1266968325792 | 1.745313510019 | Sun VII | I+ 19/24 |
| VII-2a-N5 | VII-2a | 2(1+sqrt10)/9 | 0.2600164957086 | 1.781285299655 | unlisted | I+ 25 |
| Arc-21 | VII-2b | (sqrt21-3)/6 | 0.1913477365386 | 0.4176723154053 | unlisted | I+ T5 |
| Arc-5 | VIII-6 | (27+18sqrt5)/11 | 0.1903536014211 | 1.626845899632 | unlisted | I+ T5 |
| IX-large-2 | IX-6 | larger root, N=2 | 0.2285450980006 | 0.8204376213782 | unlisted | I+ 25 |
| IX-large-3 | IX-6 | larger root, N=3 | 0.1189540252808 | 1.840791199665 | unlisted | I+ 25 |
| IX-large-4 | IX-6 | larger root, N=4 | 0.07876401973653 | 2.595627523577 | unlisted | I+ 25 |
| IX-large-5 | IX-6 | larger root, N=5 | 0.09455544535767 | 2.797059583571 | unlisted | I+ 25 |
| IX-large-6 | IX-6 | larger root, N=6 | 0.1343251474827 | 2.628757634611 | unlisted | I+ 25 |
| IX-large-7 | IX-6 | larger root, N=7 | 0.178231292517 | 2.314944526866 | SL N15 | I+ 25 |

## Six pairs with identical normalized terms

| Pair | First key | Second key |
|---:|---|---|
| 1 | VII-14b/9/- | VII-2b/6,-4,3 |
| 2 | VII-2b/47/- | VII-14b-R/70,-52,11 |
| 3 | VII-2b/59/- | VII-14b-R/98,-68,13 |
| 4 | VII-14b/7/+ | VII-14b-L/98,-56,9 |
| 5 | VII-2a/15/+ | Sun-VII2b |
| 6 | N15 | IX-large-7 |

This comparison fixes the index and the entire normalized weighted summand. A shared field, discriminant or rate does not imply this kind of equality. Reindexing and transformations between different series are a separate question.

## Six classical specializations

These are calibration points of the correction identity, listed separately from the selection above. For the first five, use $\sum_{m\ge0}(m+\lambda)(4m)!X^m/(m!)^4=1/(\pi\sqrt{2N(1-256X)})$. For the last use $\binom{2m}m^3$ and the right side $1/(\pi\sqrt{2(1-64X)})$. See I+ §18 and [Campbell, Cooper and Ye, Theorem 2.4 and Tables 4, 7 and 11](https://arxiv.org/abs/2602.09352). The rational factorial evaluations at 3, 5 and 9 go back to Ramanujan.

| Line | $x$ | $X$ | $\lambda$ | $N$ | Public source |
|---|---|---|---|---:|---|
| VII-14b | $1$ | $1/2304$ | $1/8$ | 3 | Factorial, also the limiting row above |
| VII-14b | $(1+2\sqrt2)/7$ | $1/(256(11+8\sqrt2)^2)$ | $(9-3\sqrt2)/56$ | 7 | Factorial |
| VII-2a | $2$ | $1/2304$ | $1/8$ | 3 | Same factorial value |
| VII-2b | $1/6$ | $1/20736$ | $1/10$ | 5 | Factorial |
| VII-2b | $1/4$ | $1/614656$ | $3/40$ | 9 | Factorial |
| VII-2a | $2+2\sqrt2$ | $(5\sqrt2-7)/8$ | $2/7-\sqrt2/14$ | 2 | Binomial cube |

This is a finite proof index for the seven lines. It does not classify all CM points or assign novelty to every specialization.
