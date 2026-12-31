"""Construct synthetic witnesses to ambiguity in published checklist summaries."""
import hashlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
from scipy.stats import mannwhitneyu

SHA='2f6f60e86694c87d7d6091799112d9f06a2f5ea6c0c301de9b05dcaa1d0bf793'
N=(274,234)
PRIMARY=((272,229,269,163,270,183,234,187,243,223,177),
         (233,200,230,132,229,150,201,135,196,178,128))
SECONDARY=((211,247,240,197),(157,219,200,160))


def source(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=SHA:
        raise ValueError('different XML')
    def cells(t):
        return [[' '.join(''.join(v.itertext()).split()) for v in row]
                for row in t.findall('.//tr')]
    t2,t3=map(cells,ET.parse(path).findall('.//table-wrap')[1:3])
    for start,margins in [(2,PRIMARY),(14,SECONDARY)]:
        for row,(a,b) in zip(t2[start:start+len(margins[0])],zip(*margins),strict=True):
            if [int(x.split()[0]) for x in row[1:4]]!=[a+b,a,b]:
                raise ValueError(row)
    if [(t3[i][1].split()[0],(t3[i]+[''])[2]) for i in (2,3,4,6,7,8)]!=[
            ('9',''),('10','0.003'),('9',''),('3',''),('4','0.004'),('3','')]:
        raise ValueError(t3)


def realize(hist,counts):
    """Build binary task rows by assigning longest rows to largest remaining columns."""
    residual=np.array(counts)
    out=[]
    for score in reversed(range(len(hist))):
        for _ in range(hist[score]):
            row=np.zeros(len(counts),dtype=int)
            row[(-residual).argsort()[:score]]=1
            residual-=row
            out.append(row)
    if np.any(residual):
        raise ValueError('unrealizable margins')
    return np.array(out)


# Histograms indexed by number of documented tasks. Existence certificates only.
UP=((1,0,0,2,10,9,17,28,28,39,54,86),(0,0,0,0,6,12,16,27,37,47,55,34))
DOWN=((0,0,0,2,7,13,15,19,12,68,98,40),(0,0,0,0,2,4,22,40,46,52,12,56))
CONTROL=((3,20,32,65,154),(0,6,42,98,88))


def replay(hist,margins):
    primary=margins==PRIMARY
    medians,p=((10,9,9),.003) if primary else ((4,3,3),.004)
    scores=[]
    for n,h,c in zip(N,hist,margins,strict=True):
        if len(h)!=len(c)+1 or sum(h)!=n or min(h)<0:
            raise ValueError('invalid histogram')
        matrix=realize(h,c)
        x=matrix.sum(axis=1)
        if tuple(matrix.sum(axis=0))!=c or tuple(np.bincount(x,minlength=len(h)))!=h:
            raise ValueError('margins changed')
        scores.append(x)
    a,b=scores
    if tuple(np.median(x) for x in (a,b,np.r_[a,b]))!=medians:
        raise ValueError('median mismatch')
    tests=[mannwhitneyu(a,b,method='asymptotic',use_continuity=v) for v in (False,True)]
    if any(round(t.pvalue,3)!=p or t.statistic<=N[0]*N[1]/2 for t in tests):
        raise ValueError('rank test mismatch')
    return hist[0][-1]/N[0]-hist[1][-1]/N[1], [float(t.pvalue) for t in tests]


if __name__=='__main__':
    source(Path(sys.argv[1])/'PMC3851478.xml')
    for h in (UP,DOWN,CONTROL):
        print(replay(h,SECONDARY if h==CONTROL else PRIMARY))
