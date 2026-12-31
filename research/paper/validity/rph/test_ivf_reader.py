from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import unittest
from dose_columns import compare
from ivf_reader import ARMS,TASKS,packet


class Reader(unittest.TestCase):
    def test_arms(self):
        self.assertEqual(compare('higher','lower','200','100','higher'),'reversed')
        self.assertEqual(compare('lower','higher','200','100','higher'),'matches')
        self.assertEqual(compare('300/450IU','150IU','600','450','higher'),'different_doses')

    def test_pilot(self):
        with Path(__file__).with_name('ivf_reader.csv').open() as f:
            rows=list(csv.DictReader(f))
        keys=sorted((a+'/'+t for a in ARMS for t in TASKS),key=lambda k:sha256(k.encode()).digest())
        self.assertEqual([r['arm']+'/'+r['task'] for r in rows],keys)
        self.assertEqual(Counter(r['code'] for r in rows),dict(ANT=4,LONG=4,UNCLEAR=4))


def verify(text):
    with Path(__file__).with_name('ivf_reader.csv').open() as f:
        for r in csv.DictReader(f):
            payload=packet(text,r['arm'],r['task'])
            if sha256(payload.encode()).hexdigest()!=r['sha256']:
                raise ValueError('packet changed')
    for t in TASKS:
        a,b=[packet(text,k,t) for k in ('printed','aligned')]
        if a.split('\n OHSS ')[1]!=b.split('\n OHSS ')[1]:
            raise ValueError('changed numbers')


if __name__=='__main__':
    import sys
    verify(Path(sys.argv[1]).read_text())
