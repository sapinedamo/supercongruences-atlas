# Five factorial sums on CUDA

[Atlas](../README.md) · [CUDA source](../tools/periods82.cu) · [Driver and CPU checks](../tools/periods82.py) · [Run receipt](../catalog/periods82.json)

At each prime the output has five groups of seven integers. The bases in order are 1, 4096, 81, 216 and 2304. Their numerators are respectively two central binomial cubes, the quartic multinomial, the cubic product and the quartic multinomial. The seven weights in each group are $1,k,k^2,k^3,1/(k+1),1/(k+1)^2,1/(2k-1)$ with $0\le k<p$. Column six in each group uses $p^2$ and the rest use $p^3$.

* For the [discriminant −24 calculation](QUARTIC_82.md) the tests include both linear sums, all five outputs, the binomial table and the inert comparison itself. The 2,583 inert primes use the two-digit residue.
* For bases 1 and 4096 the script checks the unweighted comparison modulo $p^3$ for $p\ne7$. For the first three bases it checks all linear sums modulo $p^3$ and the three inert second moments modulo $p^2$ for $p>7$ in their respective domains, as in [Theorems A and B](https://hexagonmath.org/pdf/2612.00907v1). The count 2,568 includes the inert prime 5 for the unweighted comparison. The upper half omitted from the reciprocal sum defining $R_7$ contributes zero modulo $p^2$. The [additional script](../tools/check_00907.py) tests other coefficients separately.
* For every prime through 251 a CPU calculation computes all 35 outputs directly from integer binomial coefficients and modular inverses, dividing any nonunit denominator in the integers. The sieve output was separately matched to trial division for the full interval. These checks are finite diagnostics.

## Implementation and replay

Run with assertions enabled, from the repository root. The default test uses only Python 3.10+ and the standard library. The symbolic calculation also uses SymPy.

~~~sh
python -B tools/periods82.py
python -B tools/check_quartic82.py
nvcc -O3 -std=c++17 -arch=sm_86 tools/periods82.cu -o periods82
python -B tools/periods82.py --cuda ./periods82
~~~

The last command requires the PrimeLabCUDA 2.0.0 interface on PYTHONPATH. It rejects a CPU fallback. For an independent run without that module, pipe the whitespace-separated primes from primes_cpu(50000) into the executable. The first line reports elapsed kernel milliseconds and each subsequent line holds one vector. Pass each vector to test(p,row) from the driver. The digest uses one ASCII line per prime in increasing order, starting with the prime, then the 35 residues, separated by single spaces with one final LF per line. The timing is excluded.

The device uses 64-bit Montgomery multiplication. With $R=2^{64}$, $m=p^3<2^{47}$ and $n=-m^{-1}\bmod R$, the high halves of $ab$ and $((abn)\bmod R)m$ are added with a carry exactly when the low half of $ab$ is nonzero. The result is below $2m$. The ratio update cancels $2k+1$ before it becomes a nonunit. The last two reciprocal contributions with denominator a power of $p$ use $s_{p-1}/p^3=-1\bmod p$ by Wilson's theorem. The integer part of the computation uses no floating point.

The 26 December 2026 run on a GeForce RTX 3050 6GB Laptop GPU used 64 threads per block and 5,131 primes from 5 to 49,999 inclusive. It returned 25,655 vectors with seven entries each and no failed assertions. CUDA event time was 380.72525 ms for the comparison kernel, excluding process initialization, compilation, transfers and CPU verification. The provider's verified flag is false. The independent prime-list and binomial checks described above are separate from that flag.
