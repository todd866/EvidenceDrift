"""Reconstruct a review policy from one included primary study, not a pooled refit."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as E
import re
def source(id,pin):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/PMC{id}.1.xml',timeout=30).read()
    assert sha256(raw).hexdigest()==pin
    return E.fromstring(raw)
def text(x):return ' '.join(''.join(x.itertext()).split())
def table(t,k):
    return [[text(c) for c in row] for row in t.findall('.//table-wrap')[k-1].findall('.//tr')]
review=source(10980971,'ebc10c2be282a5e292a8761137203ee5b8147ad21d206634775ce053cf7992d0')
paper=source(8978227,'d4d3c04db04c3b9102c6b43469df3b1ede293505160bdd2aedd2352c71b90b4d')
assert '20210886' in text(review.findall('.//ref')[66])
q=table(review,2)
assert '≤3' in q[-4][0]
assert 'without csPCa in retrospect' in text(review)
assert 'ISUP grading group ≥2' in text(paper)
a=table(paper,1)
assert [a[i][0] for i in [1,10,19,28]]==['≤2 (30)','3 (11)','4 (47)','5 (35)']
def cell(i):
    return tuple(map(int,a[i][-2].split()[0].split('/')))
def add(pairs):
    return tuple(map(sum,zip(*pairs)))
allcases,n=add(cell(i) for i in [1,10,19,28])
lowcases,low=add(cell(i) for i in [1,10])
assert (allcases,n,lowcases,low)==(54,123,4,41)
for j,cut in enumerate(['0.10','0.15','0.20']):
    row=q[-3+j]
    assert row[0]=='<'+cut and '67' in row[1].split(')')[-1]
    for base in [1,10,19,28]:
        i=base+j*3
        assert a[i+1][0].startswith('<'+cut)
        assert add([cell(i+1),cell(i+2)])==cell(i)==cell(base)
    missed,skip=add(cell(i+3*j) for i in [2,11])
    assert (missed,skip)==[(3,22),(3,36),(4,37)][j]
    print(cut,'pooled sensitivity',row[2],'avoided',skip,'missed',missed,
          'all', (allcases-missed,allcases),'conditional',(lowcases-missed,lowcases),
          'NPV',(skip-missed,skip),'avoided among negatives',(skip-missed,n-allcases))
