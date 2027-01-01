import unittest
from bahraage import np, close, calibrate, envelope, BC


class Tests(unittest.TestCase):
    def test_radius(self):
        p,q = np.array([.1,.3,.6]),np.array([.4,.4,.2])
        for r in range(4):
            exact = sum(a*b for i,a in enumerate(p) for j,b in enumerate(q) if abs(i-j)<=r)
            self.assertAlmostEqual(close(p,q,r),exact)

    def test_correction(self):
        curve = (BC.astype(float),np.full(len(BC),20.))
        p = calibrate((4500,30),curve,200,40)
        q = calibrate((4300,50),curve)
        np.testing.assert_allclose(p,q)
        self.assertAlmostEqual(p.sum(),1)
        self.assertEqual(BC[p.argmax()],4300)

    def test_envelope(self):
        p = np.zeros(len(BC))
        p[[10,100,200]] = [.5,.46,.04]
        np.testing.assert_equal(envelope(p),[BC[100],BC[10]])
