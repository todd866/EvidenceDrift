import unittest
import os
import honeyteams as h


path = os.getenv("HONEY_PDF")


class Teams(unittest.TestCase):
    @unittest.skipUnless(path, "use replay_honeyteams.sh to supply PDF")
    def test_graph(self):
        groups,sales = h.read(path)
        self.assertEqual(sum(h.minimum(groups,.001)),207)
        self.assertEqual([k for k in range(1,9) if h.fits(groups[9],5*k,.005)],[6])
        self.assertEqual(h.fits(groups[9],30,.005),(14,15,1,0))
        self.assertEqual(sum(sales[x] for x in (131.5,142,152.5)),0)
        self.assertLess(h.bound(sales[121],sales[376.5],1),.68)

    @unittest.skipUnless(path, "use replay_honeyteams.sh to supply PDF")
    def test_witness(self):
        groups,_ = h.read(path)
        for key,counts in h.layouts(groups,.005).items():
            self.assertEqual(counts[9],6)
            self.assertEqual(sum(counts),109)
            self.assertEqual(sum(counts[i] for i in [3,4,9,10,11,12]),13)
            n = sum(k*s for k,s in zip(counts,h.SIZES))
            q = sum(k*s*s for k,s in zip(counts,h.SIZES))
            self.assertEqual(key,(109,13,n,q))
            self.assertEqual(round(n/109,1),3)
            self.assertEqual(round(((q-n*n/109)/108)**.5,1),1.8)
        self.assertIn((109,13,323,1321), h.layouts(groups,.005))

    def test_teams(self):
        self.assertEqual({a for a,b in h.crews() if b}, {0,2,3,4,5})


if __name__=="__main__":
    unittest.main()
