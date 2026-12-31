"""Audit the denominators in the 2026 PGT-A comparison. Control comes first."""
import hashlib, math, re, sys
from pathlib import Path
import xml.etree.ElementTree as ET

FIRST=(369,594,382,576)
CUM=(496,606,468,606)


def sources(root):
    import pymupdf
    def read(name, digest):
        data=(root/name).read_bytes()
        if hashlib.sha256(data).hexdigest()!=digest:
            raise ValueError(name)
        return data
    review=ET.fromstring(read('denom1.xml','abd81f5ca9917b192221dc02765862ee374b8b26c3b5d76fc4a8fef7b8f2d012'))
    with pymupdf.open(stream=read('sbu5.pdf','2a07bc1de7c0be459cac111710ac475a8ce61e4c0d288074335368a15967453f'),filetype='pdf') as doc:
        s=' '.join(doc[8].get_text().split())
        if any(v not in s for v in ('1st ET: 576','1st ET: 594','2nd ET: 119','2nd ET: 192')):
            raise ValueError('transfer counts')
    with pymupdf.open(stream=read('yan.pdf','01cee57be99afb4fe95fbe548f2a8826914b6baacd5304d2ef285396470fee9d'),filetype='pdf') as doc:
        t=' '.join(doc[5].get_text().split())
        if '468 of 606 women' not in t or '496 of 606' not in t:
            raise ValueError('cumulative')
    groups=[]
    for tr in review.iter('tr'):
        row=' '.join(' '.join(tr.itertext()).split())
        if '1A-Group I' in row or '1B -Group II' in row:
            groups.append([])
        pairs=re.findall(r'\((\d+)/(\d+)\)',row)
        if len(pairs)==2:
            counts=tuple(int(v) for pair in pairs for v in pair)
            if row.startswith('Total'):
                if tuple(map(sum,zip(*groups[-1])))!=counts:
                    raise ValueError('table totals')
            else:
                groups[-1].append(counts)
    if list(map(len,groups))!=[4,7] or groups[0][2]!=FIRST:
        raise ValueError('table structure')
    return groups


def pool(rows):
    if len(rows)<2 or any(not (0<a<=b and 0<c<=d) for a,b,c,d in rows):
        raise ValueError('need multiple studies with positive counts')
    y=[math.log(c*b/(d*a)) for a,b,c,d in rows]
    v=[1/a-1/b+1/c-1/d for a,b,c,d in rows]
    if min(v)<=0:
        raise ValueError('degenerate variance')
    w=[1/x for x in v]
    mean=lambda u: sum(t*x for t,x in zip(u,y))/sum(u)
    mu=mean(w)
    q=sum(t*(x-mu)**2 for t,x in zip(w,y))
    tau=max(0,(q-len(rows)+1)/(sum(w)-sum(x*x for x in w)/sum(w)))
    u=[1/(x+tau) for x in v]
    return mean(u),1/sum(u),q


def compare(a,b):
    x,v,q=pool(a)
    y,w,r=pool(b)
    return x,v,y,w,math.erfc(abs(x-y)/math.sqrt(2*(v+w))),q,r


def scenarios(a,b):
    other=a[:2]+a[3:]
    yield 'printed',a,b
    yield 'exclude',other,b
    yield 'move',other,b+[FIRST]
    yield 'cumulative',other+[CUM],b


if __name__=='__main__':
    for name,a,b in scenarios(*sources(Path(sys.argv[1]))):
        x,v,y,w,p,q,r=compare(a,b)
        def ci(z,d):
            return tuple(round(math.exp(z+t*math.sqrt(d)),4) for t in (0,-1.96,1.96))
        print(name,ci(x,v),ci(y,w),round(p,5),round(q,3),round(r,3))
