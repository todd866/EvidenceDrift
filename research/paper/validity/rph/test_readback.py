import os
import unittest
from pathlib import Path
import readback as rb


class Readback(unittest.TestCase):
    def test_breakpoint(self):
        self.assertEqual(rb.first(0),29)
        self.assertIsNone(rb.first(17))
        for y in range(18):
            for x in range(42):
                k = rb.first(y)
                self.assertEqual(k is not None and x >= k,18*x > 517+13*y)

    def test_bounds(self):
        self.assertEqual(rb.bounds(11,2),(12,22))
        self.assertEqual(rb.bounds(55,9),(63,495))
        self.assertLess(22/2202,63/3156)

    @unittest.skipUnless(os.getenv('READBACK_ROWS'),'requires Lean export')
    def test_identification(self):
        stages = dict(rb.stages(rb.load(Path(os.environ['READBACK_ROWS']))))
        def solve(stage,target):
            return rb.solve(stages[stage],target,rb.FIELDS,chart=('flag',))
        self.assertEqual(solve('perfect','defect'),([()],None))
        self.assertEqual(solve('early','defect'),([('caught',)],None))
        self.assertEqual(solve('misses','defect'),([('caught','residual')],None))
        self.assertEqual(solve('failed recovery','exposure'),
                         ([('residual','recovery','administered')],None))
        self.assertIsNotNone(solve('failed recovery','injury')[1])

    def test_review(self):
        self.assertEqual(rb.certificate(0,0,0,0),(-738,221,'open'))
        self.assertEqual(rb.certificate(0,12,0,0)[2],'open')
        self.assertEqual(rb.certificate(0,13,0,0)[2],'excluded')
        self.assertEqual(rb.certificate(29,0,0,17)[2],'reversed')
        self.assertEqual(rb.certificate(41,0,17,0),(0,0,'excluded'))
        for x in range(42):
            for y in range(18):
                lo,hi,decision = rb.certificate(x,41-x,y,17-y)
                self.assertEqual(lo,hi)
                self.assertEqual(decision=='reversed',(11+x)*72 > (55+y)*52)
        for bad in [(41,1,0,0),(0,0,1,17),(-1,0,0,0),(0,0,0,0.2)]:
            with self.assertRaises(ValueError):
                rb.certificate(*bad)
