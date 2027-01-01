"""Audit printed FST in thousandths. No individual genotypes required."""
from hashlib import sha256
from pathlib import Path
import sys
import pymupdf

D,K,C = trio = ('Bajo_Derawan','Bajo_Kotabaru','Bajo_Kendari')

def matrix(tokens):
    names=tokens[:27]
    assert len(set(names))==27 and set(trio)<=set(names)
    rows=iter(tokens[27:])
    m={i:{} for i in names}
    for j,i in enumerate(names):
        assert next(rows)==i
        for k in names[:j+1]:
            x=float(next(rows))*1000
            assert 0<=x<=1000 and x.is_integer() and (i!=k or x==0)
            m[k][i]=m[i][k]=int(x)
    assert not list(rows)
    return m

def load(path):
    assert sha256(path.read_bytes()).hexdigest()=='40cb75c48d1c7f9c44d4afff674051c9a0f68fb0d26e08aae4c171827f32c4ea'
    with pymupdf.open(path) as doc:
        t=doc[4].get_text().split()
        return matrix(t[t.index('Southern_Han'):])

def gaps(m,a):
    # Decrease in centred distance from DC to KC and DK, respectively.
    return (m[K][a]-m[D][a]-(m[K][C]-m[D][C]),
            m[K][a]-m[C][a]-(m[D][K]-m[D][C]))

def report(m):
    outside=[a for a in m if a not in trio]
    for x in trio:
        other=min(m[x][a] for a in trio if a!=x)
        v=sorted(m[x][a] for a in outside)
        print(x,'nearest outside',min(outside,key=m[x].get),v[0],
              'closest inside',other,'outside closer',sum(i<other for i in v),
              'by >1',sum(i+1<other for i in v))
    print('DC KC DK',m[D][C],m[K][C],m[D][K])
    print('reference K-D K-C gainKC gainDK')
    for a in outside:
        print(a,m[K][a]-m[D][a],m[K][a]-m[C][a],*gaps(m,a))
    for j in (0,1):
        col=[gaps(m,a)[j] for a in outside]
        print(('KC','DK')[j],'positive tied negative >2 <-2',
              sum(x>0 for x in col),col.count(0),sum(x<0 for x in col),
              sum(x>2 for x in col),sum(x< -2 for x in col))
    for threshold in (0,2):
        print('both gains above',threshold,[a for a in outside if min(gaps(m,a))>threshold])

if __name__=='__main__':
    report(load(Path(sys.argv[1])))
