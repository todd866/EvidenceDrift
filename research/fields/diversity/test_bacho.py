import os
import unittest
from bacho import Path,read,direct,np,reversals


class BachoAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(os.environ['BACHO_DIR'])
        cls.names,cls.z=read(root)
        cls.x=direct(root,cls.names)

    def test_paper(self):
        i=self.names.index('Kostenki14')
        for label,lo,hi in [('Tianyuan',3.17,4.21),('GoyetQ116-1',3.24,4.25),('Oase1',3.56,4.26)]:
            v=self.z[:3,self.names.index(label),i]
            self.assertEqual((min(v),max(v)),(lo,hi))

    def test_switch(self):
        mask=reversals(self.z,3)
        self.assertFalse((mask&mask.T).any())
        self.assertEqual(mask.sum(),19)
        self.assertEqual(reversals(self.z,4.08).sum(),5)

    def test_fixed(self):
        self.assertEqual(sum((self.x>3).all(0)),1)
        self.assertEqual(sum((self.x< -3).all(0)),17)
        np.testing.assert_array_equal(self.x[:,self.names.index('Tianyuan')],[.98,3.07,2.65])
