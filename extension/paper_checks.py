"""Check Gibbs summaries and reconstruct the spatial intervals in Figure 5 and Table S39.

All inputs come from this checkout. Each ratio uses stream averages and a
method-specific denominator. Do not pool quartets across systems or schedules.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[1]
SYSTEMS = "Z8 Glass678 G11 Anaheim ACTIVSg500 RTE1888 Berlin-Tiergarten Winnipeg".split()
METHODS = ["Ocean", "visit", "run", "run-visit"]


def verify_files():
    lines = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
    for line in lines:
        digest, name = line.split("  ", 1)
        if digest != hashlib.sha256((ROOT / name).read_bytes()).hexdigest():
            raise ValueError(f"Digest mismatch for {name}")
    return len(lines)


def gibbs():
    pairs = pd.read_csv(ROOT / "audit/gibbs_pairs.csv")
    counts = pairs[["assignment_site", "flip_site", "flip_edge"]].sum().tolist()
    assert counts == [507, 20, 435]
    precision = pd.read_csv(ROOT / "audit/gibbs_precision.csv")
    assert precision.graph.tolist() == list(range(4))
    return dict(site_assignment=counts[0], site_flip=counts[1], edge_flip=counts[2],
                variance_increase_percent=100 * precision.r.mean(),
                mcse_points=100 * np.sqrt(precision["var"].sum()) / len(precision))


def contrasts(streams, far):
    """Yield ratio, SE and simultaneous limits. Rows are independent streams."""
    n = len(streams)
    v = streams[:, :, 0]
    if np.any(v.mean(axis=0) <= 0):
        raise ValueError("Nonpositive denominator")
    for suffix, k in ([("", 4), ("4", 5)] if far else [("", 4)]):
        y = 100 * streams[:, :, k]
        ratios = y.mean(axis=0) / v.mean(axis=0)
        scores = (y - v * ratios) / v.mean(axis=0)
        if not suffix:
            ratios = np.append(ratios, ratios[2] - ratios[1])
            scores = np.column_stack((scores, scores[:, 2] - scores[:, 1]))
        errors = scores.std(axis=0, ddof=1) / np.sqrt(n)
        widths = t.isf(0.025 / 35, n - 1) * errors
        for method, value, error, width in zip(METHODS, ratios, errors, widths):
            yield method + suffix, value, error, value - width, value + width


def spatial():
    ext = ROOT / "extension"
    with np.load(ext / "fresh.npz") as data:
        z = data["z"]
        assert z.shape == (8, 96, 256, 3, 6)
        assert np.isfinite(z).all()
        np.testing.assert_allclose(z[..., 1], z[..., 2:5].sum(-1), atol=1e-9)
        assert len(np.unique(data["input_ids"])) == 768
    full, dropped = [], []
    for graph, streams in zip(SYSTEMS, z.mean(axis=2)):
        far = graph == "G11"
        for row in contrasts(streams, far):
            full.append((graph, *row))
        for j in range(len(streams)):
            for method, *values in contrasts(np.delete(streams, j, axis=0), far):
                dropped.append((graph, method, j, *values))
    keys = ["graph", "method"]
    table = pd.DataFrame(full, columns=keys + ["est", "se", "lo", "hi"])
    omit = pd.DataFrame(dropped, columns=keys + ["excluded", "ratio", "se", "lo", "hi"])
    assert len(table) == 35 and len(omit) == 3360
    for name, result, index in [("locality", table, keys), ("ratio_deletions", omit, keys + ["excluded"])]:
        saved = pd.read_csv(ext / "reference" / (name + ".csv"))
        pd.testing.assert_frame_equal(result.set_index(index).sort_index(),
                                      saved[result.columns].set_index(index).sort_index(),
                                      check_exact=False, atol=2e-10, rtol=0)
    joined = omit.merge(table[keys + ["lo"]], on=keys, suffixes=("", "_all"), validate="many_to_one")
    changed = joined[(joined.lo > 0) != (joined.lo_all > 0)]
    changes = {" ".join(k): len(v) for k, v in changed.groupby(keys)}
    assert changes == {"Z8 run": 15, "Anaheim run-visit": 5, "Berlin-Tiergarten run": 1}
    table["half_width"] = (table.hi - table.lo) / 2
    return table, changes


def matched_counts():
    """Reconstruct all paired rejection counts in Table S36 from inclusive ranks."""
    folder = ROOT / "extension/reference"
    table = pd.read_csv(folder / "matched.csv")
    rows = []
    for row in table.itertuples():
        with np.load(folder / f"{row.engine}_{row.condition}_{row.K}.npz") as file:
            ranks = file["counts"]
        assert 1 <= ranks.min() <= ranks.max() <= 2000
        c, d, o = [ranks[..., j] <= 100 for j in range(3)]
        assert c.size == row.n
        assert (c.sum(), d.sum(), o.sum()) == (row.C, row.D, row.O)
        for comparator, left, right, effect, se in [
            (d, row.C_only_D, row.D_only_C, row.diff_CD, row.se_CD),
            (o, row.C_only_O, row.O_only_C, row.diff_CO, row.se_CO),
        ]:
            assert ((c & ~comparator).sum(), (~c & comparator).sum()) == (left, right)
            diff = 100 * (c.astype(float) - comparator.astype(float))
            error = np.sqrt(diff.var(axis=1, ddof=1).sum() / c.shape[1]) / c.shape[0]
            np.testing.assert_allclose([diff.mean(), error], [effect, se], atol=1e-10, rtol=0)
        rows.append([row.engine, row.condition, row.K, row.n, row.C, row.O,
                     (c & o).sum(), row.C_only_O, row.O_only_C])
    assert len(rows) == 15
    return pd.DataFrame(rows, columns="engine condition K n C O both C_only O_only".split())


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    count = verify_files()
    table, changes = spatial()
    summary = dict(files_checked=count, gibbs=gibbs(), intervals=len(table),
                   positive_lower_limits=(table.lo > 0).groupby(table.method).sum().to_dict(),
                   leave_one_stream_out=3360, changes=changes)
    args.out.mkdir(parents=True, exist_ok=False)
    table.to_csv(args.out / "spatial.csv", index=False)
    matched_counts().to_csv(args.out / "matched_counts.csv", index=False)
    text = json.dumps(summary, indent=2, allow_nan=False)
    (args.out / "checks.json").write_text(text + "\n", encoding="utf8")
    print(text)


if __name__ == "__main__":
    main()
