import unittest
import numpy as np
from lobes import envelope
from joint import entry


class Contact(unittest.TestCase):
    def setUp(self):
        self.ray = np.array([[0, 3, 5, 6, 12], [1]*5, [0]*5])

    def test_duplicate(self):
        np.testing.assert_array_equal(
            envelope(self.ray, [(0, 0)]*2, 5), entry(self.ray, 0, 0, 5)
        )

    def test_union(self):
        for pair in [[(0, 0), (6, 0)], [(6, 0), (0, 0)]]:
            np.testing.assert_allclose(envelope(self.ray, pair, 5),
                                       [-4, -3, 1-np.sqrt(24), -4])

    def test_tangent(self):
        np.testing.assert_array_equal(envelope(self.ray, [(0, 5)], 5), [1])
