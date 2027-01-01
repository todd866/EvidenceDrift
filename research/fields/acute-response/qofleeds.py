"""Aggregate table reconstruction. Optional pinned article XML path."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv
if not __debug__:raise RuntimeError('Assertions required')
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC4139660.1/PMC4139660.1.xml'
raw=Path(argv[1]).read_bytes() if len(argv)>1 else check_output(['curl','-fsSL',url])
assert sha256(raw).hexdigest()=='cbb2dd00149701f07a8b7f84bbacd4e065d05251e3b6f8cdc2fcf8114fa68617'
from statistics import mean
from xml.etree import ElementTree as E
x=E.fromstring(raw)
def text(n):return ' '.join(''.join(n.itertext()).split())
def extract(i):
    t=x.find(".//table-wrap[@id='BMJOPEN2014005178TB%d']"%i)
    out={}
    for row in t.findall('.//tr'):
        c=[text(z).replace(' ','') for z in row]
        if len(c)==7:
            out[int(c[0][:4])]=list(map(float,c[1:]))
    return out
counts,rates=extract(2),extract(3)
def ratios(data,pre,post):
    before=[mean(data[y][k] for y in pre) for k in range(6)]
    after=[mean(data[y][k] for y in post) for k in range(6)]
    return [after[k]*before[k+1]/(after[k+1]*before[k]) for k in (0,2,4)]
assert set(counts)==set(rates)==set(range(2001,2012))
assert counts[2011]==[2830,1755,435,937,1306,2319]
assert 'per 100 000 patients' in text(x.find(".//table-wrap[@id='BMJOPEN2014005178TB3']"))
assert all(t in text(x.find('body')) for t in ['37 229','101 008','low mood','depressed mood','first prescription'])
for data in (counts,rates):
    for pre,post in [([2002,2003],[2004,2005]),([2002,2003],range(2007,2012)),([2004,2005],[2006]),([2004,2005],range(2007,2012)),([2005],range(2007,2012)),([2004,2005],range(2009,2012))]:
        print(pre,post,[round(k,3) for k in ratios(data,pre,post)])
print(counts[2011],rates[2011])

for k,N in enumerate((37229,101008)):
    print('annual crude per 100k, displayed, implied denominator if literal')
    for i in range(k,6,2):
        n,r=counts[2011][i],rates[2011][i]
        print(round(100000*n/N,2),r,round(100000*n/r))
for a,b in [(21,94),(27,77)]:
    print('direct odds ratio',b*(100000-a)/(a*(100000-b)))
for data in [counts,rates]:
    windows=[ratios(data,range(start,2006),range(end,2012))
             for start in (2002,2003,2004,2005) for end in range(2007,2012)]
    assert all(c>d>1 and c>p>1 for c,d,p in windows)
    print('20 windows, extrema',[(round(min(col),3),round(max(col),3)) for col in zip(*windows)])
