# Trinomial sums and the weight-two unit test

[Review](REVIEW_81.md) · [2019 text, pp. 60–64](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) · [MS, Theorem 29.12](https://hexagonmath.org/pdf/2612.08173v1#page=255)

## Two exact counterexamples

Use $T_k(b,c)=\sum_j\binom{k}{2j}\binom{2j}j b^{k-2j}c^j$. All denominators below are units at 7. The argument concerns the 2019 wording, without transferring the discrepancies to other editions.

- **71.** The first seven $T_k(2,3)$ are $1,2,10,44,214,1052,5284$. Cubing each, multiplying by $(3k+1)(-64)^{-k}$ and adding gives 238 modulo 343. The target $7(-2/7)$, with parentheses denoting the Legendre symbol, is $-7\equiv336$. The difference is $-98$ modulo 343 and has valuation exactly two. The conjectured third digit fails.
- **75(i).** The first seven $T_k(22,441)$ are $1,22,1366,68860,3962470,227426452,13399501564$. The cubic sums at $(-80)^3$ and $16^3$ both give 7 modulo 49 before twisting. Both signs are negative, hence both give 42 instead of 0 in the explicitly listed class $7\bmod15$. This leaves the equality between the two twists intact at this prime.

## General deductions

For $\Delta=b^2-4c$ a unit at an odd prime $p$ and $h=(p-1)/2$, the generating series $(1-2bt+\Delta t^2)^{-1/2}$ agrees through degree $p-1$ modulo $p$ with $(1-2bt+\Delta t^2)^h$. Reversal gives $T_{p-1-k}\equiv\Delta^{h-k}T_k$. Hence for $S(d)=\sum_{k<p}T_k^3/d^k$ at any unit $d$,

$$
S(d)\equiv(\Delta/p)\, S(\Delta^3/d)\pmod p.
$$

At $-8,-32,-1280$ for $\Delta$, this links respectively $8$ to $-64$, $-64$ to $512$ and $(-80)^3$ to $16^3$. In 75 the resulting character is exactly the ratio of the two twists. In 71 it is $(-2/p)$, which agrees with $(3/p)$ on the split classes only. A distinct vanishing statement is needed in the other classes. This gives a first-digit comparison, without claiming the second.

The **positivity** in all three quotients in 75(ii) holds for every positive length. The positive base case is immediate. For the two alternating cases absorb the outer sign and compare consecutive even and odd terms in the resulting alternating sum. For $c=s^2$, the integral average of $(b+2s\cos\theta)^k$ is $T_k$. For even $k$ this gives $T_{k+1}\le(b+2s)T_k$. For the first sum and $k\ge2$ the ratio of magnitudes is at most $(409/283)(64/80)^3<1$, and for the third at most $(13117/9127)(252/288)^3<1$. The first pair in each sum uses the sharper ratios $(157/31)(22/80)^3$ and $(5137/1147)(62/288)^3$, both less than one. Each pair is positive, as is any remaining even term. Integrality is a separate question.

## Device calculations

The runs used a GeForce RTX 3050 6 GB Laptop GPU, PrimeLabCUDA 2.0.0 for prime lists, and the two CUDA C++ programs here for arithmetic. Neither run used a fallback. The sieve field *verified* is false. Each Python driver independently checked the entire input prime list and the indicated samples. The sieve timing is for prime generation alone.

- [Driver](../tools/scan_trinomial_81.py), [kernel](../tools/trinomial_81.cu), [run record](../catalog/trinomial_81_run.json). There are 5,130 primes from 7 to 50,000 inclusive. Each thread uses $(k+1)T_{k+1}=(2k+1)bT_k-k\Delta T_{k-1}$ up to $k=p-2$, from the derivative of the generating series. Each product is reduced before the next multiplication. With $p\le1447$ the modulus $p^3$ fits below the square root of the signed 64-bit maximum, as does $p^2$ up to 50,000. CPU direct binomial sums checked all nine residues for the 23 primes through 101 in this interval.
- [Unit driver](../tools/sw_unit_81.py), [kernel](../tools/sw_unit_81.cu), [run record](../catalog/sw_unit_81_run.json). For **EXT-R26-21**, equation (29.5) identifies the unit test with nonvanishing of $9\sum_{j=1}^{(p-2)/3}j^{-2}$ modulo $p$ for primes $p\equiv5\bmod6$. Each of 256 lanes accumulates a fraction $A/B$ and the tree merges by $(A,B),(C,D)\mapsto(AD+BC,BD)$ modulo $p$. Every denominator is a unit. There were no zeros among 174,321 primes through 5,000,000. The last prime was 4,999,961. The CPU independently checked 90 residues by individual inverse powers. This is a finite test. The class-group criterion of MS Theorem C still requires a uniform exclusion of zero.

| Zero-based columns | Test | Precision | Disagreements |
|---|---|---|---:|
| 0–3 | 71, four unweighted sums against the form table | $p^2$ | 0 |
| 4 | 71, weight $3k+2$ | $p^2$ | 0 |
| 5 | 71, weight $3k+1$ | $p^2$ for 5,130 primes | 0 |
| 5 | Same column at the printed precision | $p^3$ for 226 primes | 225 |
| 6–7 | 75(i), two unweighted sums | $p^2$ | 1 each, both at 7 |
| 8 | 75(i), weight $126k+31$ | $p^2$ | 0 |

The sweep includes 46,170 sum values, not counting a second time the weaker reading of column 5. It starts at 7 for the joint domain and omits the admissible prime 5 in 71. A possible reformulation would lower the precision of the last weighted congruence in 71 and separate $p=7$ in 75(i). These changes have no proof here.

### Reproduction

Run from the repository root. Set PYTHONPATH to the directory containing the PrimeLabCUDA primelab module and its executable for the device runs. Both Python programs without arguments run portable direct checks. The CUDA architecture used here was sm_86.

~~~sh
python3 tools/scan_trinomial_81.py
python3 tools/sw_unit_81.py
nvcc -O3 -std=c++17 -arch=sm_86 tools/trinomial_81.cu -o trinomial_81
nvcc -O3 -std=c++17 -arch=sm_86 tools/sw_unit_81.cu -o sw_unit_81
python3 tools/scan_trinomial_81.py --cuda ./trinomial_81
python3 tools/sw_unit_81.py ./sw_unit_81
~~~

On Windows, use the corresponding executable paths with the .exe extension in a Visual Studio developer shell. Compare the numerical fields, not the runtime.
