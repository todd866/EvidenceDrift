import unittest
from capemerger import np, distribution, chronology, ocean


class Tests(unittest.TestCase):
    def test_threshold(self):
        z = np.array([[-7,-1,0],[1,1,2]])
        w = np.array([[0,1,4],[8,16,32]])
        h = np.arange(-8,4,.5)
        np.testing.assert_equal(distribution(z,w)(h),[w[z<=v].sum() for v in h])

    def test_isolated_basin(self):
        z = np.array([[0,2,2],[2,0,2],[2,0,0]])
        self.assertEqual(ocean(z,0).sum(),3)
        self.assertEqual(ocean(z,2).sum(),9)

    def test_order(self):
        levels = np.zeros(137)
        levels[:131] = 4
        levels[:128] = 6
        self.assertEqual(chronology(levels,lambda h:h,[135,130,129]),(130,131,6,1))


if __name__ == '__main__':
    unittest.main()
