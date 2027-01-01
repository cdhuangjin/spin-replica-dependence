# Shared randomness in parallel spin simulations

Simulation observations and analysis code for *Spin inversion and energy covariance in Monte Carlo replicas with shared random numbers*. Version 2.5.1.

The study compares two prespecified pairings of four labelled terminal configurations. The basic sampling unit for uncertainty is a stream, with comparisons paired within stream and stratified by fixed system. The experimental sharing interventions were controlled. They do not establish how frequently unplanned seed collisions occur.

## Reproduce the energy covariance results

The two-bond example shows that the allocation of shared draws can generate
cross-bond covariance while reducing the variance of the four-replica energy
mean. To reproduce the exact fractions and the draw-index trace:

    python -B extension/two_bonds.py

On the eight-system sample, the net disjoint-bond contribution is positive
by the approximate simultaneous intervals for eight of eight compiled Ocean
comparisons. It increases for four of eight paired comparisons when the
local implementation uses one block per run instead of reserving a position
per visit. To reproduce Figure 5 and Table S39 from the archived streams:

    python -B extension/paper_checks.py --out ../paper-check

The output includes spatial.csv and the single-stream deletion checks.
The [spatial data card](extension/SPATIAL_DATA.md) describes the inputs,
intervals and full replay. These experiments use finite sweeps and eight
fixed systems at 20% sharing. Version 2.5.1 foregrounds these analyses.
The archived simulation measurements and analysis code are the same as in
version 2.5.0.

## Check the spatial experiment and the two-bond example

Version 2.5.0 includes a [data card](extension/SPATIAL_DATA.md), a stream replay check and regression tests. The archived simulation arrays, graph definitions and original analysis plan are unchanged. Run from the repository root with the dependencies in requirements.txt and Python 3.12. Use an external cache directory for Numba if working on read-only media.

    python -B extension/two_bonds.py
    python -B extension/test_replay.py
    python -B extension/spatial_replay.py
    python -B extension/spatial_replay.py --inputs --jobs 4

The first command prints the two-replica index trace and four exact decompositions. The second checks repeatability, detection of altered inputs, block resets and agreement with the local spin-update implementation. The third checks the stored score identities and the frozen sources. The fourth reconstructs the inputs to all 768 spatial streams without graphs. Only a separate simulation run with the original graphs tests regeneration of the numerical outcomes. See the data card for the command and software versions.

## Reproduce the draw allocation comparison

Version 2.4.0 provides the [stream-level inputs](extension/schedule_summary.npz) and an [exact signed-rank replay](extension/schedule_check.py) for all 20 rows of Supplementary Table S30. The previous release included state contrasts for the designated 20% condition and aggregate results for the other conditions. The new file was extracted from the same retained simulations. No new systems or trajectories were used. Install the dependencies in requirements.txt, then run from the repository root with a new output filename.

    python -B extension/schedule_check.py --out ../schedule.csv

Figure 4A uses condition 2. The program checks the archived alarm and cost of each of two rules on every path before reporting counts. It computes the two denominators separately. At block length 16 the percentage of joint reads using the same position barely changes when the designated sharing probability rises from 0.20 to 1, whereas edge alarms increase from 198 to 755 of 768 streams. The [data guide](extension/README.md) gives the axis order, units and control definitions. The spatial analysis now reads the recorded edge field directly, replacing a data-dependent column lookup without changing any estimates.

## Check the main estimates

Version 2.3.0 adds a short replay, plotting code and the current manuscript numbering. Retained observations, the analysis plan, reference estimates and thresholds are unchanged from v2.2.0. The earlier title was *Pair-specific dependence and energy covariance in parallel spin simulations*.

From the repository root, use Python 3.12 and a new output directory.

    python -m pip install -r requirements.txt
    python -B extension/paper_checks.py --out ../paper-check
    python -B extension/sharing_check.py

The first script verifies the release manifest. It reads the four-system [paired Gibbs counts](audit/gibbs_pairs.csv) and the separate [variance estimates](audit/gibbs_precision.csv). For Figure 5 and Table S39 it starts from [retained quartet measurements](extension/fresh.npz), reconstructs all 35 intervals and checks all 3,360 single-stream deletions against the reference files. It writes checks.json and spatial.csv. It also checks the discordant counts and paired standard errors for all 15 rows of Table S36 and saves the joint rejections for total and cross-edge tests in matched_counts.csv. For independent OpenJij streams at 512 quartets both tests reject 38 of 512 streams, with 37 in common. The half_width column is for Table S39. The 96 independent streams per system are the units of inference. Each local Run minus Visit estimate pairs the streams and retains both denominators. Ocean is a separate compiled sampler. Changes to the local schedule do not isolate the cause of Ocean's measured covariance.

The second script enumerates 1,024 cases per mask for the single-bond example in Section 6 and Supplementary Section S2. It also checks the designated masks in S11.3 and recomputes the two local Gibbs variance estimates from the retained energies in a separate 1,024-stream sample per rule.

To plot the checked values, install the optional plotting dependency and use the output directory above.

    python -m pip install matplotlib==3.10.9
    python -B extension/plot_spatial.py ../paper-check

Plots are written in PDF, SVG and PNG formats. Methods ending in 4 are the three G11 measurements beyond distance four. The difference at this distance was outside the planned family. Earlier releases refer to the same 35 estimates as Table 3. The current Table 3 has a different subject.

## Spatial tests and matched comparisons

Version 2.2.0 added three checks requiring no third-party graphs. [Exact enumeration](extension/bond_check.py) separates within-replica independence from cross-replica covariance. [Input verification](extension/check_design.py) compares all evaluation masks and base-key digests with the original design and can regenerate the 2,560 post-copy input digests. [Exact product ranks](extension/product_rank.py) checks the alarm indicators and observation costs for both product rules at every available endpoint. Commands and expected outputs appear in the [reproduction guide](extension/README.md).

Version 2.1.0 introduced a [paired check of the reported ratios](extension/reference/ratio_check.csv) with 200,000 resamples per system and all single-stream deletions. It also adds [paired Gibbs input reconstruction](extension/gibbs_replay.py) and [short-endpoint randomizations](extension/reference/short_fixed.csv). The original decision family and data remain unchanged.

Start with the [spatial analysis guide](extension/README.md) for the new 96-stream study, the matched endpoint replay and the post hoc sensitivity checks. These scripts run separately from the earlier analyses. [Figure 5 and Table S39 estimates](extension/reference/locality.csv) include the original family of 35 contrasts. Earlier data and their replay remain available in this version and at tag v1.0.0.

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

## Replay coverage in 2.4.0

Run these commands from the repository root, using fresh output paths. The original [local plans](extension/plans/README.md) identify prespecified comparisons. The [array guide](extension/README.md) describes the retained simulation outputs and their limits.

    python -B analysis/replay.py --out ../site-results
    python -B extension/refit_check.py ../refits.csv
    python -B extension/paired_local.py
    python -B extension/kernel_check.py ../kernels.csv
    python -B extension/energy_check.py ../energy.csv

The commands respectively refit and check the 4,096-stream site study (Table 3), compute Table S17 from archived decisions, reproduce the two descriptive paired comparisons and the full-sharing residual counts, verify Table S25 and verify Tables S27 and S28. For an independent topology check append the same original dataset root used by samplers/public/objectives.py after ../kernels.csv. The base check regenerates the subset and permutation indices without downloading graphs. Run with assertions enabled. Each test uses the same archived samples as the corresponding paper table.
