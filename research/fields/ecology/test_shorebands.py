from pathlib import Path
from unittest import TestCase
import numpy as np
from shorebands import score,windows


class Bands(TestCase):
    def test_windows(self):
        d = np.array([[1,9,9,2],[9,9,1,2],[9,1,9,2],[9,9,1,2]])
        got = windows(d,np.array([True,False,True,True]),2,np.array([3,1,0,2]))
        np.testing.assert_array_equal(got,[score(d[:,[2,3]]),score(d[:,[3,0]])])
        self.assertFalse(windows(d,np.ones(4,bool),0,np.arange(4)).any())

    def test_replay_matches_previous(self):
        root = Path(__file__).parent
        old = (root/'shorestock.txt').read_text().split('band walk 1 5')[1].splitlines()
        counts = list(map(int,next(s for s in old if s.startswith('central 2 ')).split()[2:]))
        line = next(s for s in old if s.startswith('stock 2 '))
        two = sum(map(int,line.split()[-5:-3]))
        rows = (root/'shorebands.txt').read_text().splitlines()
        bands = [list(map(int,s.split('scores ')[1].split())) for s in rows if s.startswith('band ')]
        self.assertEqual(bands[0][:5],[counts[0],counts[1],counts[6],counts[7],two])
        self.assertEqual(len(bands),6)
        for row in bands:
            self.assertEqual(row[5],row[2]-row[3])
            for i in range(5):
                self.assertLessEqual(max(row[i+6],row[i+11]),row[i])
        i = next(i for i,s in enumerate(rows) if s.startswith('shift 0'))
        for offset,col in enumerate((0,2,5),1):
            self.assertEqual(list(map(int,rows[i+offset].split()[:6])),[v[col] for v in bands])

    def test_paired_counts(self):
        lines = (Path(__file__).parent/'shorebands.txt').read_text().splitlines()
        for line in lines:
            if line.startswith('column'):
                a,b,c,d = map(int,line.split()[-4:])
                self.assertEqual(a+b+c+d,88)
