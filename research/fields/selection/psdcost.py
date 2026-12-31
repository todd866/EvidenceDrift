"""Recover balanced count equivalents from Hama et al., Table 2, depression."""
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET
import sys

x = ET.parse(Path(sys.argv[1]))
assert x.findtext('.//article-id[@pub-id-type="doi"]') == '10.1038/s41598-020-76429-z'
table = x.findall('.//table-wrap')[1]
rows = table.findall('.//tr')[2:6]
loss = []
for row in rows:
    name,*numbers = [''.join(t.itertext()).strip() for t in row][-5:]
    sens,spec,ppv,npv = map(F,numbers)
    tp,tn = 40*sens,40*spec
    assert tp.denominator == tn.denominator == 1
    fn,fp = 40-tp,40-tn
    assert abs(tp/(tp+fp)-ppv) <= F(1,20000)
    assert abs(tn/(tn+fn)-npv) <= F(1,20000)
    print(name,'TP FN TN FP',tp,fn,tn,fp)
    loss.append((fn,fp))
assert loss == [(7,3),(2,13),(4,12),(6,11)]
for p in [F(1,2),F(1,5),F(1,10)]:
    odds = p/(1-p)
    print(p,'neural PPV',33*odds/(33*odds+3),'stepwise break-even',2/odds)

# Bounds across all pairings of the two rules within each true class.
def swap(old,new):
    return [(old-j,new-j) for j in range(max(0,old+new-40),min(old,new)+1)]
assert swap(7,2) == [(7,2),(6,1),(5,0)]
assert swap(3,13) == [(3,13),(2,12),(1,11),(0,10)]
