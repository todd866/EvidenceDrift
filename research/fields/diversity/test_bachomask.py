import os
import unittest
from bachomask import read,measure,stats,long_marks,rotate,np,Path


class Mask(unittest.TestCase):
    def test_mask(self):
        rows,lengths,rgb,a,b=read(Path(os.environ['MASK_DIR']))
        self.assertEqual(a-b,6794)
        self.assertEqual(sum(lengths)>2800,True)
        tracks=measure(rgb,lengths,rows,'Oase')
        self.assertEqual([i for i,(_,m,_) in enumerate(tracks,1) if m.any()],[4,5,6,9,12])
        self.assertEqual(list(stats(tracks)[:3]),[537,2025,520])
        self.assertGreater(stats(long_marks(tracks,30))[-1],.9)

    def test_edges(self):
        b=np.array([1,1,0,1,0,1,1,1],bool)
        r=long_marks([(np.arange(8),b,b)],2)
        np.testing.assert_array_equal(r[0][2],[1,1,0,0,0,1,1,1])

    def test_rotation(self):
        b=np.array([1,1,0,1],bool)
        scores=rotate([(np.arange(4),b,np.ones_like(b))],10)
        np.testing.assert_array_equal(scores,np.full(10,3))
