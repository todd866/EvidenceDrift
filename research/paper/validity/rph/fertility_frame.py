"""Reproduce percentages as printed, then stress-test the target population."""
import csv
import hashlib
from math import sqrt
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from arm_screen import text

SHA='d8722567721775880f9f19364638a9b8dbc542f0f22bab6bb7737d0b9cab6924'


def extract(folder):
    raw=(folder/'PMC12625511.xml').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError('review changed')
    with Path(__file__).with_name('fertility_source.csv').open() as f:
        sources={r['author']:r for r in csv.DictReader(f)}
    rows=ET.fromstring(raw).findall('.//table-wrap')[0].findall('.//tbody/tr')
    result=[]
    total=0
    for row in rows:
        name,_,_,_,n,x=map(text,row)
        total+=int(n)
        if x=='NA':
            continue
        s=sources.pop(name.split()[0])
        if '['+s['ref']+']' not in name:
            raise ValueError(name)
        result.append(dict(s,n=int(n),x=float(x)))
    if total!=31525 or sources:
        raise ValueError('unexpected margins')
    return result


def pool(rows):
    if len(rows)<2 or any(not (0<r['x']<100 and r['n']>0) for r in rows):
        raise ValueError('requires two or more interior percentages')
    x=[r['x'] for r in rows]
    v=[r['x']*(100-r['x'])/r['n'] for r in rows]
    def mean(w):
        return sum(a*b for a,b in zip(w,x))/sum(w)
    w=[1/t for t in v]
    mu=mean(w)
    q=sum(t*(a-mu)**2 for t,a in zip(w,x))
    df=len(x)-1
    tau=max(0,(q-df)/(sum(w)-sum(t*t for t in w)/sum(w)))
    w=[1/(t+tau) for t in v]
    mu=mean(w)
    z=1.96/sqrt(sum(w))
    return mu,mu-z,mu+z,100*max(0,1-df/q) if q else 0,[100*t/sum(w) for t in w]


def scenarios(rows):
    yield 'printed',rows
    for frame in ['clinic','community']:
        yield frame,[r for r in rows if r['frame']==frame]
    yield 'matched_citations',[r for r in rows if r['link']=='cited']
    for group in ['female','mixed']:
        yield 'fig5_'+group,[r for r in rows if r['fig5']==group]
    yield 'mixed_without_male_urology',[r for r in rows if r['fig5']=='mixed' and r['author']!='Ngalle']
    for r in rows:
        yield 'omit_'+r['author'],[t for t in rows if t!=r]


if __name__=='__main__':
    rows=extract(Path(sys.argv[1]))
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('scenario k sum_n percent lower upper I2 clinic_weight'.split())
    for name,group in scenarios(rows):
        *stats,w=pool(group)
        clinic=sum(t for t,r in zip(w,group) if r['frame']=='clinic')
        out.writerow([name,len(group),sum(r['n'] for r in group),*(round(t,4) for t in stats+[clinic])])
