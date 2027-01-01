# Spatial covariance data card

## Scope and sampling

Figure 5 and Tables S37 and S39 use the eight fixed systems below. The spatial experiment followed an earlier screen on these systems. It measures the net contribution of disjoint edges to the relative variance increase under specified sharing. The systems are not a random sample of graphs. Controlled copying cannot estimate how often unrelated simulations accidentally share a seed.

The [source register](../audit/sources.csv) identifies provider files, versions, checksums and graph conversions. The [system index](spatial_index.csv) links each row to the ordered coupling digest, the stream measurements and the reconstructed local inputs. Pair columns count selected copying indicators per designated pair among 24,576 quartets per system. Each indicator was drawn independently with probability 0.20. These counts do not measure simultaneous reads.

| Index | System and provider | Spins | Edges | Pair 0 | Pair 1 |
| --- | --- | --- | --- | --- | --- |
| 0 | [Z8](https://doi.org/10.5281/zenodo.7250436) | 484 | 1806 | 4974 | 4914 |
| 1 | [Glass678](https://doi.org/10.5281/zenodo.16547191) | 678 | 4455 | 5010 | 4793 |
| 2 | [G11](https://web.stanford.edu/~yyye/yyye/Gset/G11) | 800 | 1600 | 4963 | 4919 |
| 3 | [Anaheim](https://github.com/bstabler/TransportationNetworks/blob/d1639b4ef218c17928ba573e806ddf8ba5e7ae6d/Anaheim/Anaheim_net.tntp) | 416 | 634 | 4923 | 5037 |
| 4 | [ACTIVSg500](https://github.com/MATPOWER/matpower/blob/1a828c7af590714499284e36ee9c81273388c594/data/case_ACTIVSg500.m) | 500 | 584 | 4906 | 4931 |
| 5 | [RTE1888](https://github.com/MATPOWER/matpower/blob/1a828c7af590714499284e36ee9c81273388c594/data/case1888rte.m) | 1888 | 2308 | 5024 | 4967 |
| 6 | [Berlin-Tiergarten](https://github.com/bstabler/TransportationNetworks/blob/d1639b4ef218c17928ba573e806ddf8ba5e7ae6d/Berlin-Tiergarten/berlin-tiergarten_net.tntp) | 359 | 595 | 4841 | 4920 |
| 7 | [Winnipeg](https://github.com/bstabler/TransportationNetworks/blob/d1639b4ef218c17928ba573e806ddf8ba5e7ae6d/Winnipeg/Winnipeg_net.tntp) | 1040 | 1595 | 4895 | 4895 |

## Interpretation of the arrays

In fresh.npz, z[system, stream, quartet, program, field] has shape (8, 96, 256, 3, 6). There are 196,608 quartets and three aligned program outputs per quartet. Programs are compiled Ocean Metropolis, local Visit and local Run. The fields are V, C, D, adjacent, disjoint and the contribution at line-graph distance greater than four. The last field is evaluated only on G11. Elsewhere zero denotes an unused slot. Contributions are in squared energy units before normalization. Form each system ratio from means, then express it in percentage points. Use complete paired streams to estimate the uncertainty of Run minus Visit.

Each system has 96 independent simulation streams. Local programs share the same starts, masks and uniform arrays. Ocean shares starts and masks with them and uses its own seed interface. The saved records are summary scores, not full trajectories or observed internal reads of the compiled kernel.

## Two levels of input provenance

The original input_ids[system, stream] covers starts, assigned Ocean keys and copying masks in quartet order. It omits the local uniform arrays. The new tape hashes are retrospective checks of reconstruction, not independent logs from the original experiment. For each stream hash the concatenation of copied uniform arrays as little-endian binary64 in C order. For each system hash the 96 raw stream digests in stream order. The score hash is over the stored system slice of z in the same numeric format.

## Replaying the outcomes

After obtaining the eight original graph archives, install dimod 0.12.24 and dwave-samplers 1.9.0 in the pinned environment. From the repository root use a new output directory. The original generator can reuse existing batches. Reusing them would not test a clean regeneration.

    python -B extension/generate_locality.py --data /data/root --out ../regenerated --jobs 6
    python -B extension/spatial_replay.py --generated ../regenerated/fresh.npz --inputs --jobs 4

The Windows x64 reference replay used Python 3.12.10. It reproduced all 768 archived identifiers and all stored fields exactly. This compares arrays rather than ZIP container bytes. Other software or floating-point environments may differ. No new observations enter the reported estimates.

## Implementation references

The separation of repeat-seed and initial-state checks follows the testing approach of [D-Wave's sampler suite](https://github.com/dwavesystems/dwave-samplers/blob/main/tests/test_simulated_annealing.py). The organization by source and system is informed by the [Ising Model Instances card](https://huggingface.co/datasets/SecureFinAI-Lab/Ising_Model_Instances). No observations from that collection enter this experiment. The tests here were written for the archived four-replica design.
