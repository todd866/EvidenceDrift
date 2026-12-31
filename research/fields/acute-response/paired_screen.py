"""Positive agreement across three paired assessment studies. Weighted % inputs."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

# Army STARRS Tables 1-2. Screen %, interview %, total agreement %, sensitivity, PPV.
army = [
    ('MDE',6.8,6.7,94.3,58.8,57.5),
    ('Mania/hypomania',4.9,5.2,94.4,43.5,45.8),
    ('Panic',5.0,5.1,95.9,58.5,59.5),
    ('GAD',6.6,6.8,92.6,43.9,45.6),
    ('PTSD',6.7,6.4,93.7,53.7,50.8),
    ('ADHD',8.2,7.1,90.8,42.8,37.1),
    ('IED',20.8,20.4,86.0,66.8,65.3),
    ('Substance use',4.9,5.4,94.8,47.6,51.6)]
qatar = [('Original',10.4,14.7,85.2,35.1,49.4),('Recalibrated',14.5,14.7,86.0,51.5,52.2)]
germany = (37.9,54.5)


def overlap(s,p):
    return 100/(100/s+100/p-1)


for name,a,b,t,s,p in army+qatar:
    d = 100-t
    j = overlap(s,p)
    # Two independent ways to reconstruct from the same rounded tables.
    lower = 100*(a+b-.1-d-.05)/(a+b-.1+d+.05)
    upper = 100*(a+b+.1-d+.05)/(a+b+.1+d-.05)
    assert lower <= overlap(s+.05,p+.05) and upper >= overlap(s-.05,p-.05)
    assert overlap(s+.05,p+.05) < 50
    print(name, 'overlap %, disagreement pp, gap pp, cancellation %',
          *(round(x,2) for x in (j,d,abs(a-b),100*(1-abs(a-b)/d))))
print('Germany',overlap(*germany))

# Optional directory containing three PMC XML files named by numeric ID.
def table(i,k):
    t = ET.parse(Path(sys.argv[1])/f'{i}.xml').findall('.//table-wrap')[k]
    return [[' '.join(''.join(c.itertext()).split()) for c in tr] for tr in t.findall('.//tr')]


if len(sys.argv)>1:
    a,b = [table(4027964,k) for k in range(2)]
    ar = [r for r in a if len(r)==9 and r[1][:1].isdigit()][:8]
    br = [r for r in b if len(r)==11 and r[1][:1].isdigit()][:8]
    assert len(ar)==len(br)==8
    for x,y,row in zip(ar,br,army):
        assert x[0]==y[0]
        assert tuple(map(float,[x[1],x[3],x[8],y[1],y[3]]))==row[1:]
    q = {r[0]:r for r in table(11323773,1)}
    for k,row in zip((1,3),qatar):
        assert tuple(float(q[v][k]) for v in ('SN','PPV','TCA')) == (row[4],row[5],row[3])
    assert [float(table(11323773,0)[2][j]) for j in (1,3,6)] == [14.7,10.4,14.5]
    g = table(4394554,1)
    assert tuple(float(g[i][1].split()[0]) for i in (3,1)) == germany
    print('XML checks passed')
