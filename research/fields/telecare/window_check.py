"""Check the protocol, economic report and distribution-free timing bound."""
import sys
from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from math import ceil

def read(name,digest):
    raw=(Path(sys.argv[1])/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return ET.fromstring(raw)
def text(node):
    return ' '.join(''.join(node.itertext()).split())

plan=read('strokeplan.xml','914b8f66b4b91fbfb32a5e7ddfa97218a00977966c76cbd04e0e5b5e1f194e8b')
trial=read('4696099.xml','9f872cf4cf1b97ebbee07282746c15b45164d9ba14d96d6aa75826253c06ae26')
assert 'being more than three months post stroke' in text(plan)
assert 'suffered any type of stroke in the last 3 months' in text(trial)
line,=[[text(c) for c in r] for r in trial.findall('.//tr') if text(r).startswith('Time since stroke in months')]
assert line[1:]==['31','43.9 (51.1)','30','40.2 (41.9)']
counts=[]
for i in [1,3]:
    n=int(line[i])
    mean,sd=map(F,line[i+1].replace('(','').replace(')','').split())
    gap=mean-F(1,20)-3
    limit=sd+F(1,20)
    k=ceil(n*gap**2/(gap**2+limit**2))
    assert (n-k)*gap**2<=k*limit**2 and (n-k+1)*gap**2>(k-1)*limit**2
    print(n,'gap, SD upper in twentieths',gap*20,limit*20,'minimum',k)
    counts.append(k)
assert counts==[13,14]
