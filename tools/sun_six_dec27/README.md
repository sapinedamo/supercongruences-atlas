# Reproducibility mirror — six Sun manuscripts

The authoritative CC BY 4.0 release is [Zenodo 10.5281/zenodo.25699830](https://doi.org/10.5281/zenodo.25699830), version 1.0.0, published 27 December 2026. The `release/` directory mirrors the 73 files in the published ZIP, byte for byte. The ZIP SHA-256 is `a4cbd1889062772a31150fb16809592d4eb7b989478df3aca5f702615b066893`. The archival manifest is preserved. No unpublished manuscript sources or private review materials are included.

Run with assertions enabled in a fresh environment; see [the archived instructions](release/README.md).

```sh
cd tools/sun_six_dec27/release
python3 -m pip install -r requirements.txt
python3 run_all.py --integrity-only
python3 run_all.py --jobs 3
```

The recorded release run reproduced 31/31 checks on CPU. The tests include exact finite certificates and consistency checks, not independent verification of the general proof arguments. See the [eight-entry concordance](../../docs/SUN_SIX_DEC27.md). Attribution: Santiago Pineda Montoya and Vedran Menđušić; mixed human/AI-assisted text, partial human understanding; no formal proof verification claimed.
