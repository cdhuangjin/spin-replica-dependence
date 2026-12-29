# Spatial covariance and fixed endpoint tests

From the repository root use the pinned environment in requirements.txt. Keep assertions enabled. Choose fresh, separate output folders. These commands use retained simulation measurements, without graph downloads.

```
python -B extension/analyze.py --out ../spatial
python -B extension/matched.py --out ../fixed --jobs 6
python -B extension/sensitivity.py ../sensitivity
python -B extension/verify.py ../spatial ../fixed ../sensitivity
```

The original analysis in reproduce.py is separate. See PLAN.md for the plan recorded locally before new outcomes. The freeze records the generator and objective loader used at that point. Processing of earlier samples was retrospective. There was no public preregistration. The subsequent two-bond example, joint components, studentized tail checks, leave-one-out checks and visit versus run total comparison are post hoc. Code and its outputs are provided to distinguish the analyses.

## Data and output guide

1. The graph index is Z8, Glass678, G11, Anaheim, ACTIVSg500, RTE1888, Berlin-Tiergarten, Winnipeg in that order, starting at zero. Geometry gives exact maximum line graph neighborhood sizes excluding the central edge. The pairs file counts ordered pairs.
2. In fresh.npz, z has axes system, stream, quartet, program, statistic (8 by 96 by 256 by 3 by 6). Programs are compiled Ocean Metropolis, local visit, local run. Statistics are V, C, D, adjacent, disjoint, and the distance greater than four sum. The last field is defined only on G11, with storage zeros elsewhere. Input digests cover starts, assigned Ocean seeds and copying masks. The archive holds synthetic contrast values without original graph or spin arrays.
3. See reference/locality.csv for the 35 intervals in Table 3. Entries ending in 4 use G11 only. The percentile columns are marginal descriptive intervals. Reference bounds, alignment and matched CSV files correspond to Tables S34, S35 and S36. For the alignment settings, 0 through 4 stand for visit, 16, 128, sweep, run. Reference joint gives the full descriptive decomposition and standard errors in S37. Parts contains point estimates. Tails uses common-scale numerators for sensitivity, and total uses the earlier 128-quartet streams. Scaled contributions and differences are in percentage points.
4. The archived designated inputs for matched.py are in analysis. Controls contains the synthetic C and D arrays for independence (0) and within-bank sharing (1). The observed order belongs to the inclusive upper tail. Each count array has dimensions system by stream by statistic (C,D,O). Hits have counts at most 100. Stream prefixes reuse data. The optional --archive conversion in matched.py is only for preparing the control arrays from the author archive. Normal replay needs no such input.

## Optional reconstruction

Recover the eight files listed in audit/sources.csv as described in the root README. For simulation generation also install dwave-samplers==1.9.0 and dimod==0.12.24. Reference simulation used Python 3.12.10 on Windows x64. Use a new empty output directory since generation resumes completed batches. A different sampler version or floating point environment may change exact paths.

```
python -B extension/geometry.py /data/root
python -B extension/inputs.py /data/root ../pairs.csv
python -B extension/generate_locality.py --data /data/root --out ../trajectories --jobs 6
python -B extension/verify.py ../spatial ../fixed ../sensitivity ../trajectories
```

Compare geometry output and the pairs file to geometry.csv and pairs.csv. The verifier compares regenerated numerical arrays exactly, and tabular values with a small floating point tolerance. It checks the trajectories only if the optional fresh.npz is supplied. It does not certify generality beyond these systems.
