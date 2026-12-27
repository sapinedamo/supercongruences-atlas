# Multiplier and sextic comparison review

The status below concerns mathematical drafts. A complete proof candidate has an argument written through the stated endpoint using identified results. It still needs independent human review.

| Source | Coverage | Main ingredients | Status |
|---|---|---|---|
| Z.-W. Sun 2019, 25 | All four denominator and sign assertions | VI, Theorem B for (i)–(iii). Joint preprint 2612.08173v1, Proposition 28.14 for (iv). | Complete proof candidate including the earlier fourth assertion |
| Z.-W. Sun 2019, 27 | All stated prime branches and every positive multiplier | Joint preprint, Theorem 14.4 and a direct evaluation at 13 for (i). VI, Theorem A, Proposition 9.1 and Corollary C for (ii). | Complete proof candidate. No extra branch at 5 asserted in (i) |
| Z.-H. Sun 2020-C, 2.35 | Split reciprocal term modulo p² and inert product modulo p³ | X, Theorem D, q=43. Both signs use the original range p>5. At 43 neither sign condition holds. | Complete proof candidate |
| AIMS 5.35 and 5.36 | Two related extended rows | X, Theorem D, q=43 and 67 | Complete proof candidates in the published domains. Older 2.36 fails at 11 |
| AIMS 5.34 | All split weights including the floor table, inert affine relations | X, Theorem D and the quadratic-residue gamma product | Split complete candidate. Inert floor evaluation is a separate requirement |

## Comparison checks

The first direct-image result used here is Étesse, Theorem 3.1, parts 3.1.1–2, for liftable smooth projective models and base change to closed points. Kedlaya, Lemma 2.3.6 and Remark 2.3.7, provide uniqueness up to scalar and the change of lift. The applications check the punctures, rational integral exponents at the prime, horizontal bases and irreducibility. The comparison identifies an inverse symmetric square. Its scalar cannot be discarded when determining a signed affine row.

In VI the digit estimates give a positive strict enlargement even at 3. One must use a geometric good disc over the unramified quadratic extension at 3. Every rational residue point of the punctured parameter line is deleted. The determinant and the invariant form fix the signed multiplier at regular fibres. For branch fibres the annular remainder is bounded by the growth of the monomial rows, without assuming norm-one division. The two even solutions extend the pairing. The ramified Taylor comparison uses the divided powers on the maximal ideal for ramification at most two at p≥5 and the smooth-lift theorem of Berthelot and Ogus. Nine exact interpolation certificates fix the final digit. Arbitrary endpoints follow by telescoping before dividing by the factorial at that endpoint.

X uses a shorter prime-length argument. The normalized degree 5, 11, 17, 41 maps were reconstructed over exact quadratic fields. The affine multiplier and integrality of the final transfer column imply the required inert vanishing. The split unweighted result is credited to Sun and Ye. Seven branch pairs and the regular pair q=19, p=7 were summed separately. No extension of the full arbitrary-length theorem to these branch discs is required for X.

The Gross–Koblitz product has one Gauss sum per Frobenius orbit. A sum for every quadratic residue would overcount whenever the order of p modulo q exceeds one. The elementary block formula gives a three-digit corrected factorial expression for q=7,11,19,43,67,163. For q=19 all 18 rational carry coefficients agree with Sun's tables. Only the split case is evaluated by the norm-p argument. At inert primes the explicit target is the signed reciprocal sum congruent to 19 divided by twelve times the square of the quadratic-residue gamma product.

## Reproduction

Use Python 3 with assertions enabled. The map reconstruction uses SymPy, optionally with python-flint acceleration.

- Run verify_towers_81.py and check_branches_83.py for the nine maps, branch polynomials, denominator tests and 378 endpoint diagnostics.
- Run check_sun27_82.py for the polynomial certificate and finite prime checks.
- Run sextic_cm84.py for the four exact geometric maps and the seven branch rows.
- Run check_sextic.py for 197 direct admissible pairs through 251.
- Run check_floor84.py for all 18 exact rational coefficients, 272 split checks of the corrected three-digit formula and 92 admissible primes below 500 in the q=19 row.

The polynomial and number-field identities are finite certificates used in the proofs. Tests over bounded prime ranges cannot establish a crystalline comparison or a universal inert evaluation.
