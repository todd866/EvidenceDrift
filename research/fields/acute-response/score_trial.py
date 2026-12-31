"""Audit Husain et al. Table 3 against the published abstract and Table 2."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from math import hypot
from scipy.stats import t, chi2, fisher_exact, chi2_contingency

url='https://pmc-oa-opendata.s3.amazonaws.com/PMC12406064.1/PMC12406064.1.xml'
raw=Path(argv[1]).read_bytes() if len(argv)>1 else urlopen(url,timeout=30).read()
assert sha256(raw).hexdigest()=='67ead4b3b7a92c736ec10a8e6920d0fe670c8c9ce5fdaa7eb7fe5ab6d45f5468'
doc=ET.fromstring(raw)
def text(x):
    return ' '.join(''.join(x.itertext()).split())
body=text(doc)
assert body.count('t129 = 0.71; P < .001')>=2
tab=[[[text(c) for c in row] for row in tbl.iter('tr')] for tbl in doc.iter('table-wrap')]
assert tab[2][-1][1:]==['18.1 (16.4-19.6)','17.0 (15.6-18.5)','<.001']
print('reported t, two-sided p',2*t.sf(.71,129),'critical',t.ppf(.9995,129))
assert 2*t.sf(.715,129)>.47
# Intervals interpreted as ordinary independent arm-specific t intervals.
se=hypot(1.6/t.ppf(.975,63),1.45/t.ppf(.975,66))
print('approximate difference SE and t',se,1.1/se)
assert t.ppf(.975,63)<2 and t.ppf(.975,66)<2
assert 1.2/hypot(1.55/2,1.4/2)<1.15
for week,i,n,m in [(12,3,64,68),(24,4,64,67)]:
    j=tab[1].index(['Wk '+str(week)])
    assert tab[1][j+1][1:3]==[str(n),str(m)]
    for name,k in [('response',i),('remission',i+3)]:
        row=tab[2][k]
        a,b=[int(c.split()[0]) for c in row[1:3]]
        cells=[[a,n-a],[b,m-b]]
        print(week,name,row[-1],'Pearson, Fisher',chi2_contingency(cells,correction=False).pvalue,
              fisher_exact(cells).pvalue)
for stat in (10.21,11.08):
    assert str(stat) in body and round(chi2.sf(stat,1),3)==.001
    print('log rank',stat,chi2.sf(stat,1))
