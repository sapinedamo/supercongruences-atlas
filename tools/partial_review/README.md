# Reproducing the follow-up calculations

[Scope by source number](../../docs/PARTIAL_REVIEW.md) · [All decisions](../../catalog/partial_review_30.csv)

Run the following commands from this folder, with Python 3.11 or newer and assertions enabled. The interpolation check uses SymPy 1.14.0. All other portable checks use the standard library. Each named text file is an expected stdout record. A direct integer determinant check can take several minutes.

~~~sh
python3 check_triangles.py
python3 check_interpolation.py
python3 XIII_check.py
python3 verify_transforms.py
python3 check_cartier85.py
python3 check_moments85.py
python3 verify_hankel81.py
~~~

| Argument | Independent calculation | Record |
|---|---|---|
| XII, A–C | 40 product identities, 2,070 ordered triples, 6 rectangles and 167 prime powers through 2,000 | [triangles](check_triangles.txt) |
| XII, Appendix A | Symbolic identity and 50 primes through 251. The last congruence is a target under test. | [interpolation](check_interpolation.txt) |
| XIII, A–F | Direct transforms, recurrence, two block lengths, small primes and the three-block correction at 37 regular primes | [transfer](XIII_check.txt) |
| XIV | Four small-prime matrices, seven formulas at 24 primes and 610 prime-power cases | [transforms](verify_transforms.txt) |
| XV, Lemma 3.1 | Exact graph traversal for parity, diagonal and paired indices. There are 4, 9 and 2 reachable states. All 30 transitions enter the proof. | [binary certificate](check_cartier85.txt) |
| XV, Theorem B | Exact determinants for 60 consecutive orders and both prime classes at 25 primes through 103. The split second digit is experimental. | [determinants](check_moments85.txt) |
| Sun 81(ii) | Reciprocal series at 80 primes and 9 determinants. Includes a counterexample to a more general quotient rule. | [criterion](verify_hankel81.txt) |

## Three hardware runs

The records come from an NVIDIA GeForce RTX 3050 6GB Laptop GPU. The sieve used the PrimeLabCUDA Python interface reporting 2.0.0, backend cuda, fallback false. Its own optional verification flag was off. The drivers compare the entire prime list independently with CPU enumeration and then compare the indicated subset of the arithmetic results. The timing named compute_ms in the nested object measures the sieve only. The GPU results are finite tests.

With CUDA Toolkit 12.9, a supported host compiler and the primelab module on PYTHONPATH, run the commands below. On Windows use the corresponding .exe names. Adjust sm_86 if needed for another GPU. The externally installed sieve is optional for the kernels, which also accept an ascending list of eligible primes separated by spaces on standard input. The Python drivers without arguments run only a small CPU sample.

~~~sh
nvcc -arch=sm_86 -std=c++17 -O3 heights85.cu -o heights85
nvcc -arch=sm_86 -std=c++17 -O3 inert85.cu -o inert85
nvcc -arch=sm_86 -std=c++17 -O3 weight_two85.cu -o weight_two85
python3 heights85.py --cuda ./heights85
python3 inert85.py ./inert85
python3 weight_two85.py ./weight_two85
~~~

- [heights85.json](heights85.json) covers 6,055 primes from 5 through 59,999. There were 3,041 primes congruent to two modulo three. Each row is the prime followed by the four coordinates defined by direct() in [heights85.py](heights85.py). All 52 primes through 251 were checked independently. The extra height-two test uses the inert primes through 61. The digest uses space-separated decimal fields and a trailing LF per row.
- [inert85.json](inert85.json) covers all 3,036 primes above 3 congruent to three modulo four through 59,999 except 11. The four raw residues are the two sextic sums at 12³ and 66³, the quartic sum at 648, and the W sum at 54, all modulo p³. The first row at 7 is 98, 49, 196, 147. The driver's digest uses the prime and four residues with the same encoding. It compares all 27 admissible primes through 251 with the defining sums. The kernel uses consecutive factorial ratios, the W recurrence and Montgomery multiplication using the high half of the unsigned product. In particular p³ is below 2^48 and 24(6n+1)(2n+1)(6n+5) is below 2^64 throughout. The 12³ formula alone at 11 is tested separately in [XIII_check.py](XIII_check.py).
- [weight_two85.json](weight_two85.json) covers 332,383 primes congruent to five modulo six through 10,000,000. The first digit in MS (29.5) is $9\sum_{j=1}^{\lfloor p/3\rfloor} j^{-2}\bmod p$. The kernel accumulates fractions and reduces them by a binary tree with one final inversion. All 92 sampled CPU calculations match. The last admissible prime is 9,999,971. The two checksums are the sums of residues and of prime times residue. There were no zeros. Universal nonvanishing remains open.

The two digest fields and the exact checksums are the reproducible comparisons across hardware. Timings can vary.
