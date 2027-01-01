import unittest
from islandwork import child,selected,crew,common,support

class Labour(unittest.TestCase):
    def test_one_generation(self):
        for p in [.05,.235,.33,.7]:
            for f in [.1,.25,.5]:
                t=.021
                u=2*t/(f*(1-p*t))
                for h in [0,.5,1]:
                    self.assertAlmostEqual(crew(p,f,u,h,n=1)[0],common(p,t,1))
                    self.assertAlmostEqual(crew(p,f,u,h,n=1)[0],p+p*(1-p)*t/(2*(1+p*t)))

    def test_maternal_accounting(self):
        for h in [0,.3,1]:
            for b in [.5,1,2]:
                for n in [1,2,45]:
                    p,d,o=crew(.3,.25,.15,h,b,n)
                    self.assertAlmostEqual(p,.25*d+.75*o)
                    if h==0:
                        self.assertAlmostEqual(d,o)
                    self.assertAlmostEqual(crew(.3,.25,0,h,b,n)[0],.3)

    def test_transmission(self):
        self.assertEqual(child(1,0),(0,1,0))
        self.assertEqual(selected((0,1,0),.2),(1.1,.5))
        self.assertEqual(common(0),0)
        self.assertEqual(common(1),1)

class Diffusion(unittest.TestCase):
    def test_neutral(self):
        from islandwork import diffuse
        for m in (0,.1,.5,1):
            for t,a,b,p,share in diffuse(m,0):
                self.assertAlmostEqual(a-b,.6*(1-m/2)**t)
                self.assertAlmostEqual(p,.06)
                self.assertAlmostEqual(share,.9*b/p)

    def test_local_selection(self):
        from islandwork import diffuse
        for m in (0,.1,1):
            for _,a,b,p,_ in diffuse(m,.021,(1,)):
                expected=.06+.1*.6*.4*.021/(4*(1+.6*.021))
                self.assertAlmostEqual(p,expected)
        for t,a,b,p,_ in diffuse(0,.021):
            self.assertAlmostEqual(b,0)
            self.assertLessEqual(p,.10000001)

    def test_pause(self):
        from islandwork import diffuse
        first,last=diffuse(.1,lambda t:.021 if t<740 else 0,(740,3700))
        self.assertAlmostEqual(first[3],last[3])
        self.assertAlmostEqual(last[1],last[2])
        self.assertEqual(first,next(diffuse(.1,.021,(740,))))
