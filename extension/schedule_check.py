"""Reconstruct Supplementary Table S30 and the alignment and detection series in Figure 4A.

Inputs are fixed at 128 quartets. Columns are identified by the generating
program, independently of which rule detects more streams.
"""
import argparse
from bisect import insort_right, bisect_right
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SETTING = ("visit", "16", "128", "sweep", "trajectory")
EDGE, SITE = 0, 1


def rank_stop(values):
    """Exact product for the signed inclusive rank at stake 9/10."""
    numerator = denominator = 1
    history = []
    for j, z in enumerate(values, 1):
        x = int(z)
        insort_right(history, abs(x))
        rank = bisect_right(history, abs(x))
        numerator *= 10*j + 9*((x > 0) - (x < 0))*rank
        denominator *= 10*j
        if numerator >= 20*denominator:
            return j, 1
    return len(values), 0


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", required=True, type=Path, help="New CSV file")
    args = cli.parse_args()
    source = HERE.parent / "analysis/cursors"
    meta = json.loads((source / "spec.json").read_text(encoding="utf8"))
    assert tuple(meta["spec"]["programs"]) == SETTING
    with np.load(HERE / "schedule_summary.npz") as data:
        values, reads, decisions, signs = (data[k] for k in ("cvd", "reads", "dec", "signed"))
    assert signs.shape == (4, 8, 96, 5, 128, 2)
    assert decisions.shape == (4, 8, 96, 5, 2, 2)
    assert values.shape == (4, 8, 96, 5, 3)
    assert reads.shape == (4, 8, 96, 5, 2)
    assert np.all(reads[..., 1] <= reads[..., 0])
    with np.load(source / "condition_2.npz") as raw:
        np.testing.assert_array_equal(reads[2], raw["index"])
        np.testing.assert_array_equal(signs[2], raw["state"][..., 5:7])
        np.testing.assert_array_equal(decisions[2], raw["dec"])
        a, b, c, d, diag = np.moveaxis(raw["state"][..., :5], -1, 0)
        cvd = np.stack(((a-b)*(c-d)/2, ((a-b)**2+(c-d)**2)/4, diag), axis=-1)
        np.testing.assert_allclose(values[2], cvd.mean(3), rtol=1e-12, atol=1e-12)
    # Replay both rules, including observations after an earlier alarm by the other rule.
    for index in np.ndindex(decisions.shape[:-1]):
        path = signs[index[:-1] + (slice(None), index[-1])]
        result = rank_stop(path)
        if result != tuple(decisions[index]):
            raise ValueError(f"Decision mismatch at {index}")
    rows = []
    for condition in range(4):
        ref = meta["report"]["measures"][str(condition)]
        c, v, d = values[condition].mean(axis=1).transpose(2, 0, 1)
        assert (v > 0).all()
        ratios = np.stack((c/v, d/v, (c-d)/v), axis=-1)
        hits = decisions[condition, ..., 1].sum(axis=(0, 1))
        indices = reads[condition].sum(axis=(0, 1))
        np.testing.assert_array_equal(indices, ref["idx"])
        np.testing.assert_array_equal(hits, ref["dec"])
        np.testing.assert_allclose(ratios, ref["ratios"], rtol=1e-10, atol=1e-12)
        for h, setting in enumerate(SETTING):
            joint, same = indices[h]
            pct = 100 * same / joint if joint else ""
            rows.append([condition, setting, joint, same, pct,
                         *list(100 * ratios[:, h].mean(axis=0)), hits[h, EDGE], hits[h, SITE]])
    with args.out.open("x", newline="", encoding="utf8") as f:
        writer = csv.writer(f)
        writer.writerow("condition setting joint same aligned_pct C_pp D_pp O_pp edge site".split())
        writer.writerows(rows)
    print(f"Verified {len(rows)} rows, {decisions.size // 2} paired cost and alarm records.")


if __name__ == "__main__":
    main()
