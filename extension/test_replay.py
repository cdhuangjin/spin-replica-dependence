"""Small regression tests for the deposited simulation workflow. No graph files required."""
from itertools import product
from pathlib import Path
import tempfile
import unittest
import numpy as np

import spatial_replay as replay
import two_bonds as bonds


class ReplayTests(unittest.TestCase):
    def test_repeat_stream_after_unrelated_draws(self):
        # Stream identity must not depend on earlier calls in a worker.
        with np.load(replay.HERE/'fresh.npz') as a:
            expected = a['input_ids'][0, 0]
        x = replay.record(0, 484, 0)
        replay.record(0, 484, 1)
        y = replay.record(0, 484, 0)
        self.assertEqual(x[0], expected)
        self.assertEqual(x[:2], y[:2])
        np.testing.assert_array_equal(x[2], y[2])

    def test_corruption_and_reordering(self):
        ids = np.array(['a', 'b'])
        z = np.array([1., 2.])
        with tempfile.TemporaryDirectory() as tmp:
            test = Path(tmp)/'sample.npz'
            np.savez(test, input_ids=ids, z=z)
            replay.compare(test, z, ids)
            with self.assertRaisesRegex(ValueError, 'input_ids'):
                replay.compare(test, z, ids[::-1])
            with self.assertRaisesRegex(ValueError, 'mismatch'):
                replay.compare(test, np.nextafter(z, np.inf), ids)

    def test_bond_totals_and_reset(self):
        bonds.example()
        for order in ((0, 0, 1, 1), (0, 1, 0, 1)):
            ref = bonds.moments(order, 1)
            run = bonds.moments(order, 4)
            self.assertEqual(ref[0], run[0])
            self.assertGreater(run[2], ref[2])
            self.assertLess(run[-1], ref[-1])

    def test_local_implementation(self):
        # Ascending spins of two disconnected edges give the order 1122.
        # Check the full eight sweeps against the scalar product-state evolution.
        from generate_locality import local, structure
        args = structure((4, np.array([0, 2]), np.array([1, 3]),
                          np.ones(2), np.full(8, np.log(2)/2)))
        starts = np.array([[1, x, 1, y] for x, y in bonds.STARTS], dtype=np.int8)
        for block in (1, 2, 4, 32):
            for bits in product(bonds.SIGNS, repeat=4):
                tape = bits*8
                u = np.tile(np.where(np.array(tape) == 1, .25, .75), (4, 1))
                actual = local(starts.copy(), u, *args, block)
                expected = [bonds.walk(s, tape, (0, 0, 1, 1)*8, block)[0]
                            for s in bonds.STARTS]
                np.testing.assert_array_equal(actual[:, ::2]*actual[:, 1::2], expected)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('Assertions required')
    unittest.main(verbosity=2)
