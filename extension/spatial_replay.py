"""Check the eight-system spatial sample, optionally regenerating local inputs.

All digests in spatial_index.csv were made retrospectively. They can be
reconstructed with NumPy alone. The frozen generator is left unchanged.
"""
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
INDEX = HERE / "spatial_index.csv"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def record(system, n, stream):
    """Follow the original draw order, including unused entries in each array."""
    rng = np.random.Generator(np.random.PCG64([29122681, system, stream]))
    old, tape = sha256(), sha256()
    copied = np.zeros(2, np.int64)
    for _ in range(256):
        starts = 2*rng.integers(0, 2, (4, n), dtype=np.int8)-1
        mask = rng.random(2) < .2
        keys = rng.integers(1, 2**53, size=4, dtype=np.int64)
        noise = rng.random((4, 8*n))
        copied += mask
        for j in range(2):
            if mask[j]:
                keys[j+2] = keys[j]
                noise[j+2] = noise[j]
        old.update(starts.tobytes())
        old.update(keys.astype('<i8', copy=False).tobytes())
        old.update(mask.tobytes())
        tape.update(noise.astype('<f8', copy=False).tobytes())
    return old.hexdigest(), tape.digest(), copied


def system_inputs(arg):
    g, n, identifiers = arg
    tape = sha256()
    counts = np.zeros(2, np.int64)
    for s in range(96):
        replay, noise_hash, pairs = record(g, n, s)
        if replay != identifiers[s]:
            raise ValueError(f"Starts, keys or masks differ at system {g}, stream {s}")
        tape.update(noise_hash)
        counts += pairs
    return tape.hexdigest(), counts


def compare(generated, z, ids):
    with np.load(generated, allow_pickle=False) as data:
        for k, expected in [('input_ids', ids), ('z', z)]:
            x = data[k]
            if x.shape != expected.shape or x.dtype != expected.dtype:
                raise ValueError(f"Shape or dtype mismatch for {k}")
            if not np.array_equal(x, expected):
                first = np.unravel_index((x != expected).argmax(), x.shape)
                raise ValueError(f"First {k} mismatch at {tuple(map(int, first))}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", action="store_true",
                   help="Regenerate starts, keys, masks and local arrays without graph files")
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--generated", type=Path,
                   help="Compare a separately generated fresh.npz, not the shipped file")
    args = p.parse_args()
    ref = HERE / "fresh.npz"
    if args.generated and args.generated.samefile(ref):
        p.error("Use the independent output file from generate_locality.py")
    for name, expected in json.loads((HERE/"local_freeze.json").read_bytes())["sha256"].items():
        if sha256((HERE.parent/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Frozen source differs: {name}")
    with np.load(ref, allow_pickle=False) as archived:
        z, ids = archived["z"], archived["input_ids"]
    if z.shape != (8, 96, 256, 3, 6) or ids.shape != (8, 96) or not np.isfinite(z).all():
        raise ValueError("Unexpected spatial sample")
    if len(np.unique(ids)) != ids.size:
        raise ValueError("Repeated stream input digest")
    v, c, d, a, f, far = np.moveaxis(z, -1, 0)
    np.testing.assert_array_equal(c-d-a, f)
    if (v < 0).any() or (np.abs(c) > v + 1e-12*np.maximum(1, v)).any():
        raise ValueError("The covariance magnitude exceeds the paired second moment")
    if np.any(far[np.arange(8) != 2]):
        raise ValueError("Only G11 stores the distance greater than four comparison")
    index, geometry, sources = (rows(path) for path in
        (INDEX, HERE/"geometry.csv", HERE.parent/"audit/sources.csv"))
    if len(index) != 8 or len(geometry) != 8 or len(sources) != 8:
        raise ValueError("Eight fixed systems required")
    jobs = []
    for g, (meta, geo, src) in enumerate(zip(index, geometry, sources)):
        if not (str(g) == meta["index"] == geo["g"] == src["index"]
                and meta["system"] == src["system"] and meta["sites"] == geo["n"]
                and meta["edges"] == geo["m"] and meta["matrix_sha256"] == src["matrix_sha"]
                and meta["scores_sha256"] == sha256(z[g].astype('<f8', copy=False).tobytes()).hexdigest()):
            raise ValueError(f"System or score digest mismatch at {g}")
        jobs.append((g, int(meta["sites"]), ids[g]))
    result = dict(systems=8, streams=ids.size, quartets=ids.size*256,
                  program_quartets=v.size, identifiers_regenerated=False,
                  scores_regenerated_and_compared=False)
    if args.inputs:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            for g, (digest, counts) in enumerate(pool.map(system_inputs, jobs)):
                meta = index[g]
                if digest != meta["local_tapes_sha256"] or counts.tolist() != [
                        int(meta["pair0"]), int(meta["pair1"])]:
                    raise ValueError(f"Local tape or mask count mismatch at {g}")
        result['identifiers_regenerated'] = True
    if args.generated:
        compare(args.generated, z, ids)
        result['scores_regenerated_and_compared'] = True
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
