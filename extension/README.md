# Spatial covariance and fixed endpoint tests

From the repository root use the pinned environment in requirements.txt. Keep assertions enabled. Choose fresh, separate output folders. These commands use retained simulation measurements, without graph downloads.

```
python -B extension/analyze.py --out ../spatial
python -B extension/matched.py --out ../fixed --jobs 6
python -B extension/sensitivity.py ../sensitivity
python -B extension/ratio_check.py ../ratio
python -B extension/short_fixed.py ../short
python -B extension/verify.py ../spatial ../fixed ../sensitivity ../ratio ../short
```

The original analysis in reproduce.py is separate. See PLAN.md for the plan recorded locally before new outcomes. The freeze records the generator and objective loader used at that point. Processing of earlier samples was retrospective. There was no public preregistration. The subsequent two-bond example, joint components, studentized tail checks, leave-one-out checks and visit versus run total comparison are post hoc. Code and its outputs are provided to distinguish the analyses.

## Graph-free checks in version 2.2.0

Run from the repository root. These checks use separate expected tables under extension/checks, so they do not change the earlier spatial reference set.

```
python -B extension/bond_check.py ../bonds.csv
python -B extension/check_design.py --out ../design.csv
python -B extension/check_design.py --full --jobs 4 --out ../design_full.csv
python -B extension/product_rank.py ../products.csv
```

The first command enumerates both disconnected bond orders and both draw schedules. Each row contains the four joint counts of terminal bond products in one replica over 64 equiprobable initial-product and tape combinations. The last two columns give the covariance of conditional means over tapes and the sum for two ordered pairs at full sharing. Compare with [bonds.csv](checks/bonds.csv).

The second and third commands require only NumPy in addition to the Python standard library. Both reconstruct the full mask and compare all 2,560 sets of base simulation keys by SHA-256. The quick command additionally regenerates post-copy random arrays for one Z8 example. The full command does so for all evaluation streams. Compare either table with [design.csv](checks/design.csv). Varying pair streams counts the pair positions within streams that took both mask values over the 128 quartets. The masks describe a simulation intervention.

The final command checks Tables S27 and S28 against [products.csv](checks/products.csv). Files in products contain two integer energy differences per quartet, indexed by graph, stream, quartet and bank. The cost_hit array is indexed by graph, stream, endpoint (128, 512 and where available 4096), rule (Product, Product online) and field (cost, hit). Here the condition codes are 0 independent, 1 within-bank 20%, 2 designated 20% and 3 designated 100%. Only 0 and 2 have the longest endpoint. Misses cost the full horizon. Convert each difference to a Python integer before multiplying. Of 4,718,592 unhalved products, 1,932,228 exceed 2**63-1 in absolute value. The inclusive ranking uses exact absolute values. Both decisions and costs must agree in all 10,240 comparisons.

The design_inputs.npz data are derived from the original local evaluation records. The Boolean mask has axes graph (4), condition (5), stream (128), quartet (128) and pair (2). The base_sha256 array has the first three axes and stores a digest of each original 128 by 4 little-endian signed 64-bit base simulation seed array. Conditions in this archive follow the Gibbs order below. The source records contain masks, base seeds and summaries. Starts and uniform tapes are reconstructed from the generator sequence. Post-copy hashes in gibbs_inputs.csv are reconstruction digests and were not recorded when the trajectories were originally simulated. The graph-based script below additionally checks terminal summaries.

## Data and output guide

1. The graph index is Z8, Glass678, G11, Anaheim, ACTIVSg500, RTE1888, Berlin-Tiergarten, Winnipeg in that order, starting at zero. Geometry gives exact maximum line graph neighborhood sizes excluding the central edge. The pairs file counts ordered pairs.
2. In fresh.npz, z has axes system, stream, quartet, program, statistic (8 by 96 by 256 by 3 by 6). Programs are compiled Ocean Metropolis, local visit, local run. Statistics are V, C, D, adjacent, disjoint, and the distance greater than four sum. The last field is defined only on G11, with storage zeros elsewhere. Input digests cover starts, assigned Ocean seeds and copying masks. The archive holds synthetic contrast values without original graph or spin arrays.
3. See reference/locality.csv for the 35 intervals in Figure 5 and Table S39 (Table 3 in v2.2.0). Entries ending in 4 use G11 only. The percentile columns are marginal descriptive intervals. Reference bounds, alignment and matched CSV files correspond to Tables S34, S35 and S36. For the alignment settings, 0 through 4 stand for visit, 16, 128, sweep, run. Reference joint gives the full descriptive decomposition and standard errors in S37. Parts contains point estimates. Tails uses common-scale numerators for sensitivity, and total uses the earlier 128-quartet streams. Scaled contributions and differences are in percentage points.
4. The archived designated inputs for matched.py are in analysis. Controls contains the synthetic C and D arrays for independence (0) and within-bank sharing (1). The observed order belongs to the inclusive upper tail. Each count array has dimensions system by stream by statistic (C,D,O). Hits have counts at most 100. Stream prefixes reuse data. The optional --archive conversion in matched.py is only for preparing the control arrays from the author archive. Normal replay needs no such input.

## Paired ratio sensitivity

Version 2.1.0 adds a post hoc check of the full ratios and paired differences. The earlier tails file uses the stream numerators. The new ratio_check file gives both primary and studentized bootstrap intervals (200,000 common-stream resamples per system, 0.025/35 in each tail), the range of deletion limits, and the number of classifications that change upon removing one stream. The ratio_deletions file lists all 3,360 results by system, contrast and omitted stream (zero-based). Each row uses the remaining 95 complete streams and 94 degrees of freedom. No deletion alters a reported primary estimate. The 96 deletions within a cell share data.

## Public sampler at 128 quartets

The short_fixed.py script checks every original fixed C count at 128 for both updates using their original keys. It then reuses the same sign vectors across both kernels and all three scores. These are the original Metropolis vectors, so the Gibbs counts can differ from those in Table S33. The check is retrospective. In short_fixed.csv, MC, MD, MO denote the Metropolis counts and GC, GD, GO denote Gibbs. The paired effect in points is 100 times the mean of (GD minus GC) minus (MD minus MC) using stream indicators. Each condition has 512 streams, stratified over eight graphs. Conditions 0, 1, 2, 3 denote independence, within-bank copying at 20%, designated copying at 20% and full designated copying. In short_counts.npz each condition contains counts indexed by graph, kernel (Metropolis, Gibbs), stream and score (C, D, O). The short_controls.npz arrays store derived C and D values only, indexed by score, stream, quartet for each condition, graph and kernel. Condition 2 uses the existing analysis/api files. No source graph archive is redistributed.

## Regenerating the local Gibbs comparison

To check Section S8.4 use original graphs 0 to 3 from audit/sources.csv, dimod 0.12.24 and the pinned analysis packages. No Ocean sampler or GPU is needed for this local comparison. The first command tests a single stream. The second verifies all 2,560 local evaluation streams and saves a CSV to compare with extension/gibbs_inputs.csv.

```
python -B extension/gibbs_replay.py --data /data/root --one --out ../one.csv
python -B extension/gibbs_replay.py --data /data/root --out ../gibbs_inputs.csv
```

For graph 0, condition 3, stream 0 the PCG64 seed sequence is [31122831,0,3,0]. Expected SHA-256 for the stream inputs is 920837104e58175c6d7ae24c6e856aca01f8c2a6706c81d972b50edc95ebc1e9. In this study the condition order is independent, within-bank 20%, designated 5%, designated 20%, designated 100%. The input digest uses the 128 by 2 mask in unsigned bytes, the 128 by 4 assigned-before-copy base keys in little-endian signed 64-bit integers, then each quartet's four starts (signed bytes) and post-copy four by eight by n uniform array (little-endian float64), all row-major. These are new reconstruction digests. The archive retains the original masks and pre-copy keys as well as nine terminal summaries per program and quartet. It has no complete log of initial spins or uniform arrays. This release includes the masks and hashes of the pre-copy keys. The same reconstructed starts and tape are used in both local programs. This replay excludes training and compiled trajectories. Floating point differences across platforms may affect threshold comparisons.

## Optional reconstruction

Recover the eight files listed in audit/sources.csv as described in the root README. For simulation generation also install dwave-samplers==1.9.0 and dimod==0.12.24. Reference simulation used Python 3.12.10 on Windows x64. Use a new empty output directory since generation resumes completed batches. A different sampler version or floating point environment may change exact paths.

```
python -B extension/geometry.py /data/root
python -B extension/inputs.py /data/root ../pairs.csv
python -B extension/generate_locality.py --data /data/root --out ../trajectories --jobs 6
python -B extension/verify.py ../spatial ../fixed ../sensitivity ../ratio ../short ../trajectories
```

Compare geometry output and the pairs file to geometry.csv and pairs.csv. The verifier compares regenerated numerical arrays exactly, and tabular values with a small floating point tolerance. It checks the trajectories only if the optional fresh.npz is supplied. It does not certify generality beyond these systems.


## Draw allocation and alarm replay

Use schedule_check.py with --out and a new CSV path. The schedule_summary.npz arrays contain observations derived from the archived schedules. They do not contain raw third-party graphs. The original protocol and program hashes are in analysis/cursors/spec.json. The two protocols for sampling masks in this repository have different condition numbers. In this file the first four axes are:

1. Condition 0 independent, 1 within-bank copying at 20%, 2 designated copying at 20%, 3 designated copying at 100%.
2. System in the eight-system order above.
3. Stream 0 to 95. Schedules for the same stream are paired.
4. Block size one visit, 16 visits, 128 visits, one sweep, or one run.

The remaining axes are:

- cvd has three entries. These are within-stream means over 128 quartets of total covariance score C, marginal variance score V and same-edge score D. Cross-edge score O is C minus D. Divide each system's means by its own mean V, then average the eight ratios. The within-bank control keeps the original designated labels for these scores.
- reads contains the count of joint reads in copied pairs and the subset consulting the same position. Pool counts across systems before dividing. Under independent inputs there are no copied pairs and the percentage is undefined.
- signed has 128 quartets by two integer contrasts in fixed order, unweighted edge then site. Use inclusive magnitude ranks and a stake fraction of 0.90. A tie has unit factor.
- dec has two rules in this same order by two fields, restricted cost and alarm indicator. A miss costs 128. Both rules are followed separately on each stream. The 30,720 checks are paired rule-path records across 3,072 stream inputs.

The extra arrays permit replay of the alarm decisions and reproduction of the reported aggregates. Regenerating draw indices or terminal states from the original simulation is a separate task. The earlier condition_2.npz file is retained unchanged as a cross-check.

## Replay coverage in 2.4.0

- analysis/observations.npz, reported.csv and frozen_stats.json supply the training and evaluation summaries, reference decisions and check statistics read by analysis/replay.py. These are separate from analysis/annealing/observations.npz. Table 3 can be replayed from contrasts. The plotting file figure_data/refits_values.csv contains selected group means only. Use extension/refits.npz for the full Table S17 including Within rows. Its axes are system, fit, method in table order, paired stream and cost then hit at r = 0.02. refit_check.py recomputes all reported statistics from decisions without retraining.
- kernels.npz uses four systems, five conditions (independent, within-bank 20%, designated 5%, 20%, 100%), 128 paired stream indices, six programs (flip, fixed, skipped, field, Ocean Gibbs, Ocean Metropolis), and 128 quartets. Signed contrasts are site, edge, squared overlap, quarter and four permutations. The two extra decisions average four permuted capitals or the site and edge capitals. All cost_hit arrays put restricted cost before the hit flag. The mask and skipped-draw reads omit the program axis. For each quartet and each of two pairs, reads holds the joint and same-index counts before selection by mask. The subset indices and four vertex permutations are zero based. The size arrays give vertex and edge counts, and overlap records the retained undirected edges. Recompute the latter with provider graphs in their original order.
- energy0 through energy3 correspond to independent, within-bank 20%, designated 20% and designated 100%. Each uses eight systems and 64 streams per system in the same order as products/condition*.npz. Signed site and edge contrasts and the distance score in integer energy grid units share all three indices with those energy differences. The last axes for decisions are horizon (128, 512 and, where available, 4096), method in table order and cost then hit. Use exact integers for products.
- paired_local.py treats each full stream as one unit and uses equal system weights. It reads separate alarm and variance samples. These comparisons are descriptive. A zero residual in the energy contrast gives no information about equality of spin configurations.

Tables S25, S27, S28 and S30 can be checked from signed contrasts and derived observations. The archived inputs are sufficient for decision replay, not a trajectory-level reconstruction of every simulation. Original third-party graphs are excluded.


## Version 2.5.0

See the [spatial data card](SPATIAL_DATA.md) for exact checks and scope. Run two_bonds.py for the worked example in Section S12.4. The two-visit block illustrates index reset only. The exact variance comparisons use a position per visit or one block over the four visits. The test_replay.py checks use synthetic two-bond data and one regenerated spatial input stream. No training, model download or third-party graph is required for those tests.
