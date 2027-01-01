"""Reconcile corrected and narrative counts for fixed-role chimpanzee transfers."""
from fractions import Fraction
from hashlib import sha256
from math import exp
from pathlib import Path
from statistics import stdev
from itertools import product
import sys
import xml.etree.ElementTree as ET
from toolrank import source

# Manual reading of corrected Table 2, donor columns in publication order.
TOTAL = (24,23,17,23,24,19)
TAKEN = (0,0,1,5,3,1)
ASKED = (17,9,16,17,21,18)
OFFER = (7,14,0,1,0,0)


def pearson(a,b):
    # 2 x 3 Pearson statistic with margins estimated from the two rows.
    n,m = sum(a),sum(b)
    return sum(Fraction((m*x-n*y)**2,n*m*(x+y)) for x,y in zip(a,b,strict=True))


def bounds(counts,k):
    if not 0 <= k <= 24 or any(not 0 <= x <= 24 for x in counts):
        raise ValueError
    return sum(max(0,x-(24-k)) for x in counts),sum(min(x,k) for x in counts)


def possible(pratt=False,continuity=False):
    for late in product(*(range(x-12,13) for x in TOTAL)):
        diffs = [2*y-x for x,y in zip(TOTAL,late)]
        magnitudes = [abs(d) for d in diffs if d or pratt]
        score = squares = 0
        for d in diffs:
            if d:
                rank2 = 1+sum(2*(m<abs(d))+(m==abs(d)) for m in magnitudes)
                score += rank2 if d>0 else -rank2
                squares += rank2**2
        z = (abs(score)-2*continuity)/squares**0.5
        if round(z,2)==1.13:
            yield late


def requested(late):
    lo = sum(max(0,a+y-x) for x,a,y in zip(TOTAL,ASKED,late))
    hi = sum(min(a,y) for a,y in zip(ASKED,late))
    return lo,hi


def check(article,image):
    totals,asked = source(article)
    assert sha256(Path(image).read_bytes()).hexdigest() == 'debf1e3f105667ae7674401dd05363373ef2437932bac78ce20ae9ef74f5e330'
    assert all(t==a+b+c for t,a,b,c in zip(TOTAL,TAKEN,ASKED,OFFER))
    tree = ET.parse(article)
    text = ' '.join(tree.getroot().itertext())
    for phrase in ('voluntary transfer 7.7%', 'tolerated-theft transfer 16.9%', '75.4%'):
        assert phrase in text
    table = tree.find(".//table-wrap[@id='pone-0007416-t001']")
    row, = [r for r in table.findall('.//tr') if r[0].text=='tolerated theft']
    taken = tuple(int(c.text) for c in row[1:7])
    offered = tuple(t-a-b for t,a,b in zip(totals,asked,taken))
    start = tuple(map(sum,(taken,asked[:6],offered)))
    corrected = tuple(map(sum,(TAKEN,ASKED,OFFER)))
    narrative = tuple(next(x for x in range(131) if round(100*x/130,1)==p)
                      for p in (16.9,75.4,7.7))
    print('taken, on request, unprompted | active')
    print('earlier',start,sum(start[1:]))
    for name,row in [('correction',corrected),('text',narrative)]:
        chi = float(pearson(start,row))
        print(name,row,sum(row[1:]),'chi2 %.6f p %.6f'%(chi,exp(-chi/2)))
    print("SD in percentage points, M and O columns",*(round(stdev(v)*100/24,1) for v in (TOTAL[::2],TOTAL[1::2])))
    print('pair changes in total, on request, active using correction')
    for i in range(0,6,2):
        def delta(u,v):
            return sum(u[i:i+2])-sum(v[i:i+2])
        print(i//2+1,delta(TOTAL,totals),delta(ASKED,asked),delta(TOTAL,totals)-delta(TAKEN,taken))
    active = tuple(t-a for t,a in zip(TOTAL,TAKEN))
    for k in (4,8,12):
        print('last',k,'per donor, any',bounds(TOTAL,k),'on request',bounds(ASKED,k),
              'active (table)',bounds(active,k))
    # Without assigning the narrative's 22 takings to specific donors,
    # every active transfer includes at least the prompted transfers.
    print('late half active floor from narrative totals alone',sum(narrative[1:])-72)
    for p,c in product([False,True],repeat=2):
        fits = list(possible(p,c))
        print('Pratt',p,'continuity',c,'fits',len(fits))
        for n in sorted(set(map(sum,fits))):
            intervals = [requested(v) for v in fits if sum(v)==n]
            print(n,'late transfers, prompted range',min(intervals)[0],max(intervals,key=lambda t:t[1])[1])


if __name__=='__main__':
    check(*sys.argv[1:])
