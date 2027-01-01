import os
import unittest
from pathlib import Path
from buhais import np,inputs,connects,cutoff,shortcut,native,sources,mass


class Routes(unittest.TestCase):
    def test_saddle(self):
        z=np.array([[4,-40,4],[4,-72,4],[4,-17,4]])
        self.assertEqual(cutoff(z,(0,0),(0,2)),-17)
        self.assertFalse(connects(np.eye(2),0,(0,0),(1,1)))
        self.assertTrue(connects(np.eye(2),0,(0,0),(1,1),True))

    def test_read(self):
        ages,items,tools,spans=sources(Path(os.environ['HUB_DIR']))
        self.assertEqual(ages,[(90,6),(59,5)])
        self.assertEqual((items[-1,2],tools[2,7]),(1039,25))
        self.assertAlmostEqual(mass(ages[1],54,64),.68268949)
        self.assertEqual(spans,[(51,55),(55,58),(56,60),(58,63)])

    def test_independent_paths(self):
        z,h=inputs(Path(os.environ['HUB_DIR']))
        for level in [h[59][1],h[59][3]]:
            grid=z[240:1440,720:2880].reshape(300,4,540,4).mean((1,3))
            cost,y,x=native(grid>level,60)
            self.assertAlmostEqual(cost,shortcut(z,level)[0])
            self.assertAlmostEqual(y[0],28-.5/60)
            self.assertAlmostEqual(x[-1],55.75+.5/60)
