# Periods, Lucas weights and exceptional primes

[Scope and sources](../../docs/COMPARISON_REVIEW.md) · [Main receipt](jets84.json) · [Second pass](inert19.json)

The full run used an RTX 3050 6GB Laptop GPU, NVCC 12.9, 64 threads per block, a bound of 50,000 and the PrimeLabCUDA 2.0.0 wheel sieve in one batch. The independent trial-division list matched the sieve. The sieve's own verification flag is separate. No CPU fallback occurred. Prime generation took 7.6639 ms of reported compute time. CUDA events measured 5,153.51562 ms for the first kernel run. Neither timing includes the host-side checks.

## Reproduction

From this folder with Python 3.12 and assertions enabled, the first two commands use standard-library arithmetic. Run the last three lines with an NVIDIA CUDA compiler and GPU. The portable driver generates the prime list on the CPU and runs the residue kernel on the GPU. The optional flag --cuda in place of --portable also reproduces GPU sieving when primelab 2.0.0 is installed.

~~~sh
python -B jets84.py
python -B inert19.py
nvcc -O3 -std=c++17 jets84.cu -o jets84
python -B jets84.py --portable ./jets84
python -B inert19.py ./jets84
~~~

The short runs produce jets84.log and inert19.log on standard output. For the long runs compare digest and counts with the JSON receipts. Hardware and time are outside the checksums. The first SHA-256 covers one ASCII line per prime, followed by its 113 integer coordinates separated by spaces with an LF terminator. The second pass first checks the full digest, then records the prime, the signed reciprocal residue and the factorial product on each line. Prime 19 is excluded in that pass. At 5 it uses a direct integer calculation.

## Arithmetic and scope

The 113 slots consist of four coordinates per Lucas row for 14 rows, followed by three moments at 19 rational parameters. Nonunit bases have zero placeholders and are excluded from the claims. The kernel uses Montgomery products modulo p cubed below 2^47. Each prime is checked against the Lucas formulas, the quadratic identity, eligible transfer identities at multiplier one, sextic linear weights and split or inert periods, with explicit handling of seven branch pairs. The input bound is part of the arithmetic specification. Direct binomial formulas check all slots for the 52 primes through 251.

The first receipt records 176,815 Lucas assertions, 97,479 quadratic identities, 46,178 comparisons at multiplier one, 20,513 sextic weight checks, 20,506 regular sextic evaluations, seven exceptional products and 2,588 inert cubic comparisons. Several tests use the same residues. They cannot verify a uniform statement or substitute for the geometric comparison.

## Exact certificates and separate checks

Use Python with SymPy 1.14 for check_cm15.py and sextic_cm84.py. The latter can benefit from python-flint. Run each file from this directory. The check_cm15 and sextic_cm84 logs record the modular and algebraic certificates. The remaining checks use only the standard library.

~~~sh
python -B check_cm15.py
python -B sextic_cm84.py
python -B check_cubic_pair.py
python -B check_sextic.py
python -B check_floor84.py
~~~

The last script checks the 18 rational carry coefficients, the corrected three-digit factorial expression for 272 split pairs across six discriminants and 92 cases at discriminant −19. The 46 small inert values and the wider diagnostic range still leave the [inert derivative evaluation](../../docs/CM19.md) unproved.

## Algebraic maps and branch cases

Run the following in the same folder. SymPy is required. The optional python-flint backend can speed up exact field operations. V_certificates reconstructs 18 maps. V_residues includes 3 as well as the higher primes, whereas the CUDA range starts at 5. The ninth exceptional branch and multiplier tests use verify_towers_81.py.

~~~sh
python -B V_certificates.py
python -B V_residues.py 251
python -B verify_towers_81.py
python -B check_branches_83.py
~~~
