import os
import unittest
from tylos import Path,summary,ordered,contrasts,PAIR,np


class TestBahrain(unittest.TestCase):
    def test_complement(self):
        x=np.array([.1,.2,.3,.4])
        np.testing.assert_allclose(contrasts(x),[.2,.2])
        np.testing.assert_allclose(contrasts(1-x),contrasts(x))

    def test_labels(self):
        with self.assertRaises(AssertionError):
            ordered({str(i)+'_LT':(1,)*5 for i in range(4)})

    def test_published(self):
        pairs=summary(Path(os.environ['TYLOS_DIR']))
        p,x,s,flag,valid=ordered(pairs[PAIR])
        self.assertTrue(all(p>.05) and all(flag) and all(valid))
        np.testing.assert_allclose(contrasts(x),[.0131483924,.1619723204])
        self.assertEqual(sum(min(ordered(v)[0])>.05 for v in pairs.values()),10)
