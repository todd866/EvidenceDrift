"""Printed dates and model labels, in generations. No genotype files."""
from decimal import Decimal as Q
from hashlib import sha256
from pathlib import Path
import re
import sys
import pymupdf

date=r'(\d+(?:\.\d+)?) \((\d+)-(\d+)\)'
target=r'(B-DRW\*?|B-KTBR\*?|B-KDR\*?|Bugis|Mandar) null0 '

def extract(s):
    out={}
    blocks=re.split(target,s)
    for name,block in zip(blocks[1::2],blocks[2::2]):
        if name=='Mandar':
            break
        pair=block.split(' null1 ')
        assert len(pair)==2
        for n,row in enumerate(pair):
            label=row.split(' ',1)[0].lower()
            times=[(Q(x),int(l),int(h)) for x,l,h in re.findall(date,row)]
            assert label in ('one-date-','one-date','uncertain','multiple-')
            assert len(times)==1+(label=='multiple-')
            assert all(l<=x<=h for x,l,h in times)
            out[name,n]=label,times
    assert len(out)==14
    return out

def gap(d,k):
    x,l,h=d
    y,a,b=k
    return y-x,a-h,b-l

def malder(s):
    parts=re.split(r'Bajo (Derawan|Kotabaru|Kendari) ',s.split('Zgent1 ')[1].split('*Note:')[0])
    rows={}
    for name,body in zip(parts[1::2],parts[2::2]):
        times=re.findall(r' (\d+\.\d+) \+/- (\d+\.\d+) ',body)
        assert bool(times)==('failed*' not in body)
        rows.setdefault(name,[]).append(tuple(times))
    return rows

def report(path):
    assert sha256(path.read_bytes()).hexdigest()=='40cb75c48d1c7f9c44d4afff674051c9a0f68fb0d26e08aae4c171827f32c4ea'
    with pymupdf.open(path) as doc:
        a,b=[' '.join(doc[i].get_text().split()) for i in [46,47]]
    fits=extract(a)
    for (name,n),(label,dates) in fits.items():
        print(name,n,label,*[f'{x}({l}-{h})' for x,l,h in dates])
    print('panel null K-D point low high years at 28 oldest Kendari lower bound minus latest Borneo upper')
    for star in ('*',''):
        for n in range(2):
            d,k,c=[fits[t+star,n][1][0] for t in ('B-DRW','B-KTBR','B-KDR')]
            v=gap(d,k)
            print(star or 'open',n,*v,v[0]*28,c[1]-max(d[2],k[2]))
    print('mixed rows gap',*gap(fits['B-DRW*',0][1][0],fits['B-KTBR*',1][1][0]))
    rows=malder(b)
    for name,r in rows.items():
        print(name,'rows',len(r),'failed',r.count(()),'distinct date/SE sets',sorted(set(r)-{()}))
    d,k=[next(item[0] for item in rows[name] if item) for name in ('Derawan','Kotabaru')]
    x,u=map(Q,d)
    y,v=map(Q,k)
    print('MALDER gap',y-x,'SE bounds',abs(u-v),u+v,'lower at multiplier 1.96 and upper SE',y-x-Q('1.96')*(u+v))

if __name__=='__main__':
    report(Path(sys.argv[1]))
