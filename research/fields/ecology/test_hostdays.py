from unittest import TestCase
from hostdays import learn,decisions,assess,combined

class Windows(TestCase):
    def test_calendar(self):
        rows=[(0,-1,[-1]+[1]*7+[-1],[])]
        self.assertEqual(learn(rows,8),4)
        self.assertEqual(learn(rows,6),3)
        self.assertEqual(learn(rows,0),0)
    def test_information(self):
        self.assertEqual(decisions([-2,1,-1],[0,-1,1],2,0),(0,0,2,1))
        self.assertEqual(decisions([1,1,1],[0,-1,1],2,0)[2],2)
        self.assertEqual(decisions([-1,-1,1],[0,0,0],1,1)[2:],(1,1))
    def test_denominator(self):
        train=[(0,1,[1]*7,[1]*7)]
        test=[(1,0,[1]*7,[1]*7),(2,1,[-1]*3+[1]*4,[-1]*7)]
        self.assertEqual(assess(train,test,6)[:6],(1,3,0,1,1,1))
    def test_combined(self):
        self.assertEqual(combined([5,1,2,3,4,0,0,0],4,2),3)
        self.assertEqual(combined([5,1,2,3,4,0,0,0],4,4),7)
