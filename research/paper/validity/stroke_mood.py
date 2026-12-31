"""Descriptive audit of printed pooled trial counts. No participant rows required."""
import hashlib,math,re,sys
from pathlib import Path
from xml.etree import ElementTree as ET

def extract(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='db410f770bde0470efe57bb44ce7b7c22edafdfb7ac3facb511834851e47780f':
        raise ValueError('Unexpected source version')
    tables=[[[ ''.join(c.itertext()) for c in row] for row in t.iter('tr')]
            for t in ET.fromstring(raw).iter('table-wrap')]
    n,m=map(int,tables[0][3][1:4:2])
    assert (n,m)==(2956,2951)
    rows=tables[2][1:]
    assert len(rows)==18 and len({r[0] for r in rows})==18
    return n,m,rows

def check(x,n,y,m):
    p,q=x/n,y/m
    se=math.sqrt(p*(1-p)/n+q*(1-q)/m)
    return [100*(p-q+i*se) for i in (0,-1.96,1.96)]

def union(a,n):
    if not a or not all(0<=x<=n for x in a): raise ValueError
    return max(a),min(n,sum(a))

def run(path):
    n,m,rows=extract(path)
    counts={}
    printed=[]
    for label,x,p,y,q,ci,_ in rows:
        x,y=int(x),int(y)
        assert abs(x/n*100-float(p))<=.005 and abs(y/m*100-float(q))<=.005
        reported=list(map(float,re.findall(r'-?\d+\.\d+',ci.replace('–','-'))))
        assert len(reported)==3
        counts[label]=(x,y)
        est=check(x,n,y,m)
        agrees=[abs(a-b)<=.005 for a,b in zip(est,reported)]
        printed.append(agrees)
        print(label,ci,'crude Wald',*[f'{v:.2f}' for v in est],''.join('Y' if b else 'N' for b in agrees))
    print('matching RD lower upper',*[sum(c) for c in zip(*printed)])
    labels=['New depression','New fracture','Fall with injury']
    for size in (2,3):
        a,b=zip(*(counts[k] for k in labels[:size]))
        lo,hi=union(a,n)
        l,h=union(b,m)
        print(labels[:size],(lo,hi),(l,h),'difference per 1000',round(1000*(lo/n-h/m),3),round(1000*(hi/n-l/m),3))
    d,f=[check(counts[k][0],n,counts[k][1],m)[0] for k in labels[:2]]
    print('additive loss break-even fracture weight',round(-d/f,4))
if __name__=='__main__':
    run(Path(sys.argv[1]))
