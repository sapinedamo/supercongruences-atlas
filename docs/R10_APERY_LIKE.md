# R10 companion series: Apéry-like and Almkvist–Zudilin arithmetic

**Santiago Pineda Montoya and Vedran Menđušić** — five research manuscripts, submitted to HexagonMath on 26 December 2026 (America/Bogota; 27 December UTC). All five public version-1 records are dated 27 December 2026 and were verified on 29 December. Public preprints are not peer review or independent mathematical certification.

| Paper | Public HexagonMath version | Manuscript title | Pages in prepared PDF | Historical parent |
| --- | --- | --- | ---: | --- |
| I | [2612.08950v1](https://hexagonmath.org/2612.08950v1) | Liu’s Two Supercongruences, Integral Transfers and Defects at Every Height | 53 | [2612.08028v1](https://hexagonmath.org/2612.08028v1) |
| II | [2612.08951v1](https://hexagonmath.org/2612.08951v1) | Optimal Recovery of p-Adic Defect Limits and Meromorphic Tests for a 5-Adic Root | 74 | [2612.08028v1](https://hexagonmath.org/2612.08028v1) |
| III | [2612.08953v1](https://hexagonmath.org/2612.08953v1) | Small Almkvist–Zudilin Coefficients, Moving Indices and Isolated Equalities | 36 | [2612.08046v1](https://hexagonmath.org/2612.08046v1) |
| IV | [2612.08954v1](https://hexagonmath.org/2612.08954v1) | Dense Fibres and Uniform Pole Counts for the Almkvist–Zudilin Numbers | 60 | [2612.08046v1](https://hexagonmath.org/2612.08046v1) |
| V | [2612.08956v1](https://hexagonmath.org/2612.08956v1) | Joint Residue Laws and Zeros on Shifted Powers for the Almkvist–Zudilin Numbers | 70 | [2612.08046v1](https://hexagonmath.org/2612.08046v1) |
| | | **Total** | **293** | |

## Relationship to the atlas

- **AT-009 and AT-010 (Liu 6.2, the δ and ζ branches).** Papers I–II extend the treatment in the joint historical parent. I develops integral transfers, normalized defects at every height, analytic substitution and moment criteria. II studies optimal recovery of defect limits and tests associated with the exceptional 5-adic root. The two all-index congruence branches modulo p⁴ at primes p ≥ 5 were already registered from the historical parent, so this series does not add two new solved conjectures. See the [priority review](PRIORITY_90.md#at-009).
- **EXT-R26-24 (the Almkvist–Zudilin equality).** Papers III–V develop the restrictions on a possible additional positive solution of a(3n) = a(n). III treats small coefficients, moving indices, and isolated equalities, including finite archimedean/continued-fraction exclusion arguments. IV develops ternary dense fibres and uniform pole counts. V studies joint residue laws, shifted powers and digit constraints, including an extended finite odd-part scan below 2³⁷. See the [historical scope](TRUNCATED_PERIODS.md#ext-r26-24).
- The arithmetic nature of the specified 5-adic limit (including rationality and ordinary integrality) and unrestricted uniqueness of the positive Almkvist–Zudilin equality remain open in these manuscripts. Finite searches and recorded certificates do not establish either infinite assertion.
- The five companions are not five additional conjectures. The fixed atlas conjecture counts are unchanged. All five are now public preprints and are not included in the historical pre-publication subtotal.

## Code and reproducibility

The R10 computational supplement is identified in the manuscripts as [10.5281/zenodo.25673406](https://doi.org/10.5281/zenodo.25673406). The earlier archive remains [10.5281/zenodo.25642275](https://doi.org/10.5281/zenodo.25642275). These are author-supplied/cited identifiers; this index does not certify online availability or independently certify the archived computation. The new archive does not replace or duplicate the complete historical archive.

The distributed R10 package contains source programs, verification data, checksums, recorded CPU/CUDA outputs, and a paper-to-code index (PAPER_INDEX.tsv). Its SHA256SUMS.txt manifest records 327 files. The package does not contain the large generated arrays; some historical programs and data must be obtained from the earlier archive. The companion papers use CC BY 4.0; the computational archive has its own licensing arrangements. This repository links the archived programs instead of redistributing them or granting a code/data license on the authors' behalf.

A small standalone [release verifier](../tools/check_r10_release.py) validates the 327 files in a **locally obtained and extracted** R10 supplement against its pinned manifest. It can also launch selected checks in their expected working directories. It performs no automatic download and only runs archived code when requested.

```sh
# Verify the prepared archive's file integrity (no third-party dependencies).
python3 tools/check_r10_release.py /path/to/extracted-r10

# Optional CPU examples; only use a trusted local working copy.
python3 tools/check_r10_release.py /path/to/extracted-r10 --run I II IV V odd37

# Paper III requires python-flint in the active Python environment.
python3 tools/check_r10_release.py /path/to/extracted-r10 --run III
```

| Paper | Selected script relative to the extracted archive | Scope of selected replay |
| --- | --- | --- |
| I | Paper-I/checks/composition.py | Finite exact analytic-substitution and non-polynomial-weight examples |
| II | Paper-II/checks/periodic_check.py | Subset optimization and ray residue checks |
| III | Paper-III/checks/coefficient_check.py | Exact rational coefficient check using python-flint |
| IV | Paper-IV/checks/centre.py | Centre formula and exact comparisons |
| V | Paper-V/checks/check_local_laws.py | Finite Lucas, valuation, window and carry-automaton checks |
| V | Paper-V/checks/odd37/verify37.py | Archived CPU/GPU log consistency; checks generated arrays only if present |

The packaging smoke replay ran these six selected scripts successfully on an extracted copy. The odd37 log check records agreement on 8,397,283 orders and a maximum order of 40 at exactly two odd parts, from the archived 2³⁶-input enumeration; it does **not** rerun that enumeration. Integrity checks verify bytes, not truth. A fresh exhaustive replay of the CPU/GPU calculations requires the source, generated inputs, appropriate toolchain and time described in the supplement. The original checks use CPU Python and, for applicable larger runs, C++/GMP/OpenMP or CUDA; preserve assertions and consult each paper's checks/README.md.

[Public manuscript index](../papers/README.md) · [Atlas overview](../README.md)
