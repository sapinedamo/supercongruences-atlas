# Supercongruences of Zhi-Wei Sun

Santiago Pineda Montoya and Vedran Menđušić  
Computational supplement to six research manuscripts, 27 December 2026

The folders correspond to the six manuscripts in order. Every Python program named in the articles is included alongside its saved standard output. No article source, executable binary or network request is needed for the arithmetic. Use the directory of the relevant article when invoking a script individually.

## Reproducing the records

The reference environment uses CPython 3.12.16 on Linux, SymPy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0. Use a fresh virtual environment and install the requirements appropriate to your platform. The first four articles require only the Python standard library. Run Python with assertions enabled.

~~~sh
python3 -m venv env
. env/bin/activate
python3 -m pip install -r requirements.txt
python3 run_all.py --integrity-only
python3 run_all.py --jobs 3
~~~

To check a single paper use e.g. "python3 run_all.py --paper 6". The runner checks SHA-256 digests, executes the scripts in isolated processes and compares standard output to the saved text after normalizing line endings. It exits with a failure status on an unsuccessful computation or different output. The commands.txt files give individual commands for redirection without overwriting records. The file checks.json defines all arguments. Run last31.py on a machine allowing four worker processes. In paper VI the file six.py is a local module imported by digit.py. Keep those files together.

## Scope of the calculations

| Paper | Computations and role |
|---|---|
| I | Direct rational tests of the three congruences at the eligible primes below 101. |
| II | Terminating sums, valuations and normalized dilations. The exceptional example at 205129 uses two evaluations and trial division. |
| III | Exact rational checks for the small-prime matrices and interpolation. Direct sums cover 24 odd primes and 202 weighted pairs, including 32 multiples of the prime. |
| IV | Two shifts, their Taylor coefficients, products, harmonic reductions and 1,226 full checks of the final half-length digit. |
| V | Delannoy transforms, the cubic identity, the inert tails, the convolution lift and the square transforms. |
| VI | Exact identities and numerical tests for the seven formulas, including two separate rational certificates and 99 higher prime powers. |

The programs moments26.py, third_digit.py, six.py, grid_cubic.py and verify_lift.py verify finite algebraic steps or constants discussed in the manuscripts. The program six.py checks the 233 multipliers of the first system of 990 relations. The program grid_cubic.py constructs the second system of 988 relations and checks a different vector with 237 nonzero entries. Both systems have 253 coordinates. A certificate tests the indicated linear combination. Its interpretation, the underlying identities and the passage to arbitrary height require the corresponding proofs. Finite prime and multiplier ranges supply consistency tests only.

## Provenance

ChatGPT and OpenAI Codex assisted with mathematical development, program preparation, document organization and the test runs. No external mathematical validation, publication, priority determination or formal proof checking is implied.
