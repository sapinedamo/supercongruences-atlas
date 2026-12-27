# Regular crystalline comparison in Papers IV and V

## Outcome

The two drafts now contain candidate proofs of all 17 distinct targets in their part of the comparison review. The classification concerns mathematical coverage of the specified statements. It does not certify formal verification, journal acceptance, author approval or chronological priority.

| Original target | Location | Status and decisive step |
|---|---|---|
| Z.-H. Sun, PMD 4.8 | IV, Theorem A | Complete candidate. Known split calculation of Sun and Ye combined with the inert evaluation of the common unit. |
| Z.-H. Sun, earlier 2.20 and AIMS 5.20 | IV, Sections 6–7, 10 | Complete candidate. Distinguish the full sum and the half sum at the last index. |
| Z.-H. Sun, AIMS 5.21 | IV, Corollary C and Sections 6–7 | Complete candidate for the corrected journal statement. The earlier 2.21 fails at 5 and 11. |
| Z.-H. Sun, earlier 2.22 and AIMS 5.22 | IV, Sections 6–7, 10 | Complete candidate. The upper endpoint at base 81 contributes the Wilson correction. |
| Z.-W. Sun 2019, 85 | V, Theorem C | Complete candidate. The order-three point fixes both signs and the two switched cases. |
| 86 | V, Corollary D(a) | Complete candidate. Degree 5 and parity of the second coordinate. |
| 87 | V, Corollary D(b) | Complete candidate. Degree 10 and the degree-two return, including stronger cancellation for 11 and 19 modulo 40. |
| 88 | V, Corollary D(a), Section 8 | Complete candidate. The Gaussian order, unit choice and quartic reciprocity fix the switched sign. |
| 89 | V, Corollary D(c) | Complete candidate. The equal-invariant return and elimination of the unit square give the three cubic-precision affine evaluations. |
| 90 | V, Corollary D(b) | Complete candidate. Degree 6 with fixed and switched conjugates. |
| 91 | V, Corollary D(b) | Complete candidate. Degree 22 with the reciprocal twist at 2. |
| 92 | V, Corollary D(a) | Complete candidate. Degree 13 with the rational two-torsion sign. |
| 93 | V, Corollary D(b) | Complete candidate. Degree 58, with the full exact polynomial certificate. |
| 94 | V, Corollary D(a) | Complete candidate. Degree 37 with parity sign. |
| 95 | V, Corollary D(b) | Complete candidate. Degree 18 and the norm calculation in the field of discriminant −8. |
| 96 | V, Corollary D(d), Section 10 | Complete candidate. Includes the ramified prime 7 by direct computation. |
| 97 | V, Corollary D(d), Section 10 | Complete candidate. The moment exclusion at 19 is necessary. |

The two editions of a problem contribute only one target when the claims agree. The counterexamples to the earlier 2.21 are reported separately. The exact counterexample to Sun 54(iii) at 5 and the universal correction in Paper IV are outside this group of 17. Parts 54(i) and (ii) are treated in the same paper. The two PMD targets 4.9–4.10 have a separate finite pairing proof for the inert branches.

## What changed

1. Each paper reconstructs the analytic digit matrix for its two signatures. The interpolation includes the multiples of the prime in each incomplete factorial block. Finite-difference reduction gives both the integral coefficients and the strict-neighborhood bound for the matrix and its inverse.
2. The Picard–Fuchs identity is checked as an exact differential. Two distinct unipotent invariant lines force absolute irreducibility of the symmetric square. The smooth projective family lifts as a hypersurface. The manuscripts use [Étesse, Theorem 3.1](https://arxiv.org/abs/0910.4435) and [Kedlaya, Lemma 2.3.6 and Remark 2.3.7](https://arxiv.org/abs/1912.13073) for direct images, change of base, uniqueness and change of lift.
3. The companion map acts in the inverse pullback direction. Its determinant at a transported rational fibre fixes the sixth power of the scalar, and the trace at a regular ordinary rational residue fixes the root of unity. This is done before unramified scalar extension. Thus a switch of sheets cannot introduce an independent scalar.
4. Paper IV reconstructs the isogeny multiplier 9/2, the mixed sign, the two exchanged rows and the common unit. Its integrality and invertibility follow from the first and last columns. The elementary finite-difference formula supplies the relation to the reciprocal sum without a circular appeal to the inert evaluation. The auxiliary septic calculation uses a separate direct check at 13.
5. Paper V checks the exact return multipliers and conjugate endpoint for each class of parameters. It uses the cyclic connection on both fibres, including the factor from their pairings. The nonprincipal Gaussian branch uses a conductor-five order and a local quartic sign. The finite exceptional primes are handled individually in Section 10.

## Provenance and verification

Methodological sources include the public preprints [2612.00906v1](https://hexagonmath.org/pdf/2612.00906v1), [2612.00907v1](https://hexagonmath.org/pdf/2612.00907v1) and [2612.08173v1](https://hexagonmath.org/pdf/2612.08173v1). The drafts contain their own proofs of the regular comparisons. The original external inputs for previously known period evaluations and for geometric cohomology remain cited. No claim is made about a ramified or singular endpoint beyond the individual arguments in the papers.

The four CPU scripts V_certificates.py, V_residues.py 251, check_00907.py and check_harmonic54.py were run with assertions enabled. The Lucas calculations give 1,779 scalar tests and 2,214 polynomial-moment tests, with 18 exact algebraic map certificates. The six-base calculation gives 1,311 tests at 46 odd primes through 211. All completed successfully. Such tests check arithmetic and finite certificates. The arguments for general primes are the analytic and algebraic proofs in the manuscripts.
