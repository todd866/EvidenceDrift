"""Source checks, Table 2 contrasts and a rounded Figure 3 sensitivity."""
from math import sqrt, log
import csv, io, re, hashlib
import xml.etree.ElementTree as ET
from urllib.request import urlopen
from scipy.optimize import minimize_scalar
from scipy.stats import t
import pymupdf

def get(url, digest):
    data = urlopen(url, timeout=50).read()
    assert hashlib.sha256(data).hexdigest() == digest, url
    return data

def pmc(key, digest, ext='xml'):
    return get(f'https://pmc-oa-opendata.s3.amazonaws.com/{key}/{key}.{ext}',digest)

def extract(key,digest):
    root=ET.fromstring(pmc(key,digest))
    table, = [e for e in root.iter('table-wrap') if e.findtext('label')=='Table 2']
    result={}
    for row in table.iter('tr'):
        cells=[' '.join(''.join(c.itertext()).split()) for c in row]
        if cells[0] in ('N','PHQ-9','GAD-7'):
            result[cells[0]]=list(map(float,re.findall(r'\d+(?:\.\d+)?',' '.join(cells[1:]))))
    assert list(map(len,[result[k] for k in ['N','PHQ-9','GAD-7']]))==[6,12,12]
    return result

a=extract('PMC9811068.2','af1e671fd491bf0f865cbd037276a8d74aa2ac90ae155bbcc0494a978e23d779')
u=extract('PMC9223343.1','caf30d9b37038e44a0423e5a9de0cdd759799f5d9076c5ba36dbce13d3987e3f')
b=extract('PMC10104678.1','35e3453f288a0985a95527de5bcea9dca1a7c4f641ce8f43fe4eccaabf67a8d2')
assert [x+y for x,y in zip(a['N'],b['N'])]==u['N']==[614,635,238,321,202,272]
def effect(src,k):
    n,m=src['N'][2:4]
    x,s,y,r=src[k][4:8]
    d=(x-y)/sqrt(((n-1)*s*s+(m-1)*r*r)/(n+m-2))
    return d*(1-3/(4*(n+m)-9)),sqrt(1/n+1/m+d*d/(2*(n+m)))

def combo(src,rho=.5):
    (g,s),(h,r)=[effect(src,k) for k in ['PHQ-9','GAD-7']]
    return (g+h)/2,sqrt(s*s+r*r+2*rho*s*r)/2

for tag in ['24.0.0','24.0.1','24.0.2']:
    data=get('https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/'+tag+'/data.csv',
             '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d' if tag=='24.0.2'
             else '5ff7fd7b82ca57c85a9fb78164be8430bef4d5f5a2a70961582344f6278670c4')
    rows=list(csv.DictReader(io.StringIO(data.decode()),delimiter=';'))
    for suffix,src,ref in [('a',a,'10.1371/journal.pmed.1004025'),('b',u,'10.1136/ebmental-2021-300416')]:
        r,=[r for r in rows if r['study']=='Cuijpers, 2022'+suffix]
        def num(k): return float(r[k].replace(',','.'))
        assert ref in r['full_ref'] and r['instrument']=='phq-9'
        assert [num(k+'_arm'+j) for k in ['baseline_n','n'] for j in '12']==src['N'][:4]
        assert [num(k+'_arm'+j) for ks in [('baseline_m','baseline_sd'),('mean','sd')]
                for j in '12' for k in ks]==src['PHQ-9'][:8]
        g,se=effect(src,'PHQ-9')
        assert abs(num('.g')+g)<1e-12 and abs(num('.g_se')-se)<1e-12
for src in [a,u,b]:
    g,se=combo(src)
    print(src['N'][2:4], 'PHQ',effect(src,'PHQ-9'),'combined',g,g-1.96*se,g+1.96*se)
print('PHQ pair, naive independence SE before and after',
      [1/sqrt(sum(1/effect(src,'PHQ-9')[1]**2 for src in pair)) for pair in [(a,u),(a,b)]])

pdf=pmc('PMC10643260.1','17abe5cf2d15a8eaf8d1415788f9ebb3b62b0f9ef9fb1ad32dbd7a862f849e3b','pdf')
with pymupdf.open(stream=pdf,filetype='pdf') as doc:
    page=doc[8].get_text().replace('−','-')
names=page.split('Araya, 2021a\n')[1].split('g (95% CI)')[0].splitlines()
assert names[4:6]==['Cuijpers, 2022a','Cuijpers, 2022b']
plot=re.findall(r'^(-?\d+\.\d+) \[(-?\d+\.\d+); +(-?\d+\.\d+)\]',page,re.M)
total,*estimates=[tuple(map(float,row)) for row in plot]
assert len(estimates)==23 and [x[0] for x in estimates[5:7]]==[round(combo(src)[0],2) for src in (a,u)]
pairs=[(g,(hi-lo)/3.92) for g,lo,hi in estimates]
def pool(data):
    def fit(tau2):
        w=[1/(s*s+tau2) for g,s in data]
        mu=sum(x*g for x,(g,s) in zip(w,data))/sum(w)
        q=sum(x*(g-mu)**2 for x,(g,s) in zip(w,data))
        return log(sum(w))-sum(map(log,w))+q,mu,sqrt(q/(len(w)-1)/sum(w))
    tau=minimize_scalar(lambda v:fit(v)[0],bounds=(0,10),method='bounded').x
    _,g,se=fit(tau)
    half=t.ppf(.975,len(data)-1)*se
    return tuple(round(v,5) for v in (g,g-half,g+half,tau))
print('reported, refitted g/CI/tau²',total,pool(pairs))
for rho in (0,.5,1):
    print('replace second, rho',rho,pool(pairs[:6]+[combo(b,rho)]+pairs[7:]))
print('omit second',pool(pairs[:6]+pairs[7:]))
