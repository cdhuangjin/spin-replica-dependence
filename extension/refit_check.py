"""Reconstruct Table S17 from archived costs and alarms at r = 0.02."""
from pathlib import Path
import csv
import sys
import numpy as np


def main(out):
    data = Path(__file__).with_name('refits.npz')
    with np.load(data) as archive, Path(out).open('x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow('panel fit mean stream_se fit_sd min max percent se_points'.split())
        for panel in ('Matched', 'Potts', 'Additional'):
            x = archive[panel]
            n = x.shape[3]
            assert x.shape == (8, 8, 5, n, 2)
            for j, name in enumerate(('Full', 'Magnitude', 'Within', 'Intercept', 'Shuffled')):
                # Average each stream across fits before forming a stratified SE.
                y = x[:, :, j].mean(1)
                se = np.sqrt(y.var(axis=1, ddof=1).sum(0)/n)/8
                fits = x[:, :, j, :, 0].mean((0, 2))
                writer.writerow([panel, name, fits.mean(), se[0], fits.std(ddof=1),
                                 fits.min(), fits.max(), 100*y[..., 1].mean(), 100*se[1]])


if __name__ == '__main__':
    main(sys.argv[1])
