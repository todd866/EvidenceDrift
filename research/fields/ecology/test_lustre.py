from unittest import TestCase
from lustre import Piece,standard

def rows(code,n,k):
    return [Piece(None,code,None,None,'NoLustre' if i<k else 'YesLustre',*([None]*6)) for i in range(n)]

class Overlap(TestCase):
    def test_mix(self):
        a=rows(0,10,9)+rows(1,2,0)
        b=rows(0,2,2)+rows(1,10,1)
        self.assertEqual(standard(a,b,lambda p:p.batch),(2,4,-10.0))
        self.assertEqual(standard(b,a,lambda p:p.batch),(2,4,10.0))
    def test_no_overlap(self):
        self.assertEqual(standard(rows(0,2,1),rows(1,2,1),lambda p:p.batch),(0,0,0))
