import math
import unittest

from QKmeans import cluster, fidelity


class ClusteringTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(fidelity(0, 0), 1)
        self.assertAlmostEqual(fidelity(0, math.pi), 0)

    def test_groups(self):
        labels, centers = cluster([2.9, 0.1, 0.3, 2.7], 2)
        self.assertEqual(labels, [1, 0, 0, 1])
        self.assertAlmostEqual(centers[0], 0.2)
        self.assertAlmostEqual(centers[1], 2.8)

    def test_invalid(self):
        for points, k in [([], 1), ([0, 0], 2), ([math.nan], 1), ([4], 1)]:
            with self.assertRaises(ValueError):
                cluster(points, k)

    def test_limit(self):
        with self.assertRaises(RuntimeError):
            cluster([0, 1], 1, max_iterations=0)
