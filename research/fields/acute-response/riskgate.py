"""Counterfactual review filters. Optional arguments: XML folder, GRISELDA v2 zip, NICE B1."""
import sys
from pathlib import Path
from subprocess import check_output
from io import BytesIO, StringIO
from contextlib import redirect_stdout
from zipfile import ZipFile
from hashlib import sha256
from math import exp, sqrt, log
from openpyxl import load_workbook
from scipy.stats import t

args=sys.argv[1:]
assert len(args) in (0,3)
with redirect_stdout(StringIO()):
    from riskpair import groups

trials=['Khan 2007','Nierenberg 2007','Wade 2007']
drugs=['escitalopram','duloxetine']
grades={d:[dict((a,v[4]) for a,i,v in groups[k])[d] for k in trials] for d in drugs}
assert grades=={'escitalopram':list('LHH'),'duloxetine':list('UUU')}

def read(i,url):
    return Path(args[i]).read_bytes() if args else check_output(['curl','-fsSL',url])

with ZipFile(BytesIO(read(1,'https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'))) as z:
    raw=z.read(next(p for p in z.namelist() if p.endswith('.xlsx')))
assert sha256(raw).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
book=list(load_workbook(BytesIO(raw),read_only=True,data_only=True)['DATA'].values)
raw=read(2,'https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871')
assert sha256(raw).hexdigest()=='906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892'
b=list(load_workbook(BytesIO(raw),read_only=True,data_only=True)['Primary endpoint outcomes'].values)
g,nice=[],[]
for trial,i,j in zip(trials,[339,271,337],[333,466,643]):
    pair=book[i-1:i+1]
    assert [r[2] for r in pair]==drugs
    assert all(r[0].startswith(trial.replace(' ','')) and r[15]==8 for r in pair)
    g.append([tuple(r[z] for z in (3,4,6,11,12)) for r in pair])
    row=b[j-1]
    assert row[0]==trial and row[4]==(24 if j==643 else 8)
    if row[4]!=8:
        continue
    offsets={row[o+6].lower():o for o in [0,34]}
    nice.append([tuple(row[offsets[d]+z] for z in (38,16,12,9,8)) for d in drugs])
    assert [r[0] for r in nice[-1]]==[r[0] for r in g[-1]]

def estimate(rows,k,random):
    y,w=[],[]
    for a,b in rows:
        assert 0<a[k]<a[0] and 0<b[k]<b[0]
        y.append(log((a[k]/a[0])/(b[k]/b[0])))
        w.append(1/(1/a[k]-1/a[0]+1/b[k]-1/b[0]))
    def mean():
        return sum(i*j for i,j in zip(y,w))/sum(w)
    df=len(rows)-1
    if random and df:
        q=sum(j*(i-mean())**2 for i,j in zip(y,w))
        tau=max(0,(q-df)/(sum(w)-sum(j*j for j in w)/sum(w)))
        w=[1/(1/j+tau) for j in w]
    m=mean()
    width=1.96/sqrt(sum(w))
    if df and random:
        width=t.ppf(.975,df)*sqrt(max(1,sum(j*(i-m)**2 for i,j in zip(y,w))/df)/sum(w))
    return tuple(round(exp(x),4) for x in (m,m-width,m+width))

for label,cohort in [('NICE',nice),('Lancet matched',g[:2]),('Lancet all',g)]:
    print(label,cohort)
    for k,outcome in enumerate(['response','remission','all dropout','adverse dropout'],1):
        for d in drugs:
            selected=[r for r,grade in zip(cohort,grades[d]) if grade!='H']
            print(outcome,d,len(selected),estimate(selected,k,False),estimate(selected,k,True))

# Khan diagnostic on the NICE extraction. Compare assigned vs completer denominators.
from math import erfc
assert (b[332][39],b[332][73])==(110,91)
(a,x,*_),(bsize,y,*_)=nice[0]
assert (a,x,bsize,y)==(140,83,138,62)
p,q=x/110,y/91
s,u=110/a,91/bsize
parts=((p-q)*(s+u)/2,(s-u)*(p+q)/2)
assert abs(sum(parts)-(x/a-y/bsize))<1e-12
print("conditional, retention, percentage points",*(100*k for k in parts))
print("conditional sensitivity",estimate([[(110,x),(91,y)]],1,False))
def stats(pair):
    (n,a,*_),(m,c,*_)=pair
    return log(a*m/(n*c)),1/a-1/n+1/c-1/m
(mu,v),(nu,w)=map(stats,nice)
print("two-trial contrast p",erfc(abs(mu-nu)/sqrt(2*(v+w))))
assert estimate(nice[:1],1,False)[1]>1>estimate(nice,1,False)[1]
assert all(estimate(g[:i],1,False)[1]<1<estimate(g[:i],1,False)[2] for i in (1,2,3))
