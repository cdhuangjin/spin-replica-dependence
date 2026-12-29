# Shared randomness in parallel spin simulations

Simulation observations and analysis code for *Pair-specific dependence and energy covariance in parallel spin simulations*. Version 2.2.0.

The study compares two prespecified pairings of four labelled terminal configurations. The basic sampling unit for uncertainty is a stream, with comparisons paired within stream and stratified by fixed system. The experimental sharing interventions were controlled. They do not establish how frequently unplanned seed collisions occur.

## Spatial tests and matched comparisons

Version 2.2.0 adds three checks requiring no third-party graphs. [Exact enumeration](extension/bond_check.py) separates within-replica independence from cross-replica covariance. [Input verification](extension/check_design.py) compares all evaluation masks and base-key digests with the original design and can regenerate the 2,560 post-copy input digests. [Exact product ranks](extension/product_rank.py) checks the alarm indicators and observation costs for both product rules at every available endpoint. Commands and expected outputs appear in the [reproduction guide](extension/README.md).

Version 2.1.0 introduced a [paired check of the reported ratios](extension/reference/ratio_check.csv) with 200,000 resamples per system and all single-stream deletions. It also adds [paired Gibbs input reconstruction](extension/gibbs_replay.py) and [short-endpoint randomizations](extension/reference/short_fixed.csv). The original decision family and data remain unchanged.

Start with the [spatial analysis guide](extension/README.md) for the new 96-stream study, the matched endpoint replay and the post hoc sensitivity checks. These scripts run separately from the earlier analyses. [Table 3 results](extension/reference/locality.csv) include the original family of 35 contrasts. Earlier data and their replay remain available in this version and at tag v1.0.0.

## Reproduce the earlier statistics

Use a fresh environment with 64-bit Python 3.12.10. Run from this directory. Choose a new output directory outside this repository. No GPU or external data are needed to replay the retained observations.

```text
python -m pip install -r requirements.txt
python -B reproduce.py --out ../spin-replay
```

The runner checks the SHA-256 digests of 74 inputs from audit/inputs.json, recomputes the statistics in a separate directory and compares them to the reference tables. Keep Python assertions enabled. Read receipt.json and the step logs in the output directory. The generated tables are under revision/audit in that directory. The output of the reference run with optional graph checks is recorded in reference_run.json.

## What to inspect

- **Matched Gibbs updates.** Sum assignment_site, flip_site and flip_edge over the four rows of [gibbs_pairs.csv](audit/gibbs_pairs.csv) to obtain 507, 20 and 435 detections out of 512. The separate precision experiment appears in [gibbs_precision.csv](audit/gibbs_precision.csv) and [paired.json](audit/paired.json). It has 1,024 streams.
- **Metropolis samples.** The observation files in analysis/components, analysis/api and analysis/openjij cover two packages on the same eight systems. Compare [contrasts](audit/contrasts.csv), [local estimates](audit/local_systems.csv) and [fixed-horizon decisions](audit/fixed_replay.csv). A stream prefix shares observations with the full stream.
- **Per-site interventions.** See analysis/recomputed, analysis/transfer and the fitted intercept contrast in [effects.csv](audit/effects.csv). Costs count monitored quartets and exclude training unless explicitly stated.
- **File descriptions.** [Array inventory](ARRAYS.md) records keys, shapes and dtypes. The corresponding readers in audit document the calculations. The figure_data directory contains the plotting values and the four-configuration example.

## Optional original inputs

To check the eight graph conversions, download the upstream files in [sources.csv](audit/sources.csv) from the identified releases, observing the providers' terms. Recreate the paths in kit_relative_file under a data root, keeping the archives intact. Use a different output directory.

```text
python -B reproduce.py --out ../spin-with-graphs --data /path/to/data-root
```

This also checks the original file and ordered coupling digests. Third-party datasets are excluded. This release supports replay of the reported statistical analyses from retained simulation outputs. It does not rerun the original device benchmarks or every sampler from raw data. No manuscript or author correspondence is distributed here.
