"""JATS grid audit. Article IDs and checksums in the accompanying note."""
import re,hashlib,xml.etree.ElementTree as E
from pathlib import Path
def grid(t):
    cells={}
    for i,row in enumerate(t.findall('.//tr')):
        j=0
        for c in row:
            if c.tag not in ('td','th'):continue
            while (i,j) in cells:j+=1
            for u in range(i,i+int(c.get('rowspan','1'))):
                for v in range(j,j+int(c.get('colspan','1'))):
                    assert (u,v) not in cells
                    cells[u,v]=' '.join(''.join(c.itertext()).split())
            j+=int(c.get('colspan','1'))
        yield [cells.get((i,k),'') for k in range(max([b for a,b in cells if a==i],default=-1)+1)]
def tables(root):
    for k,t in enumerate(root.findall('.//table-wrap')):
        a=list(grid(t))
        for j,h in enumerate(a[:4]):
            names=[x.lower() for x in h]
            if all(names.count(x)==1 for x in ['tp','fp','fn','tn']):
                yield k,j,h,a[j+1:],[names.index(x) for x in ['tp','fp','fn','tn']]
                break
ids="""10139802 10179484 10999615 11209970 11309709 12362446 12575194 12578759 12834843 13399334 13608150 13609144 3506232 3762732 3925155 4035254 4483261 4540156 4718262 4950392 5325363 5410249 5410295 5546529 6051360 6096380 6202545 6270988 6278421 6380860 6411321 6717466 6721456 7139899 7214397 7543180 7748336 7877941 8268325 8283215 8503605 8529139 8740671 8799085 8807252 9032467 9093699 9178880 9191337 9372244 9528905 9676370""".split()
# Zero-based Table columns for separate or paired group sizes.
sizes={10139802:5,11309709:3,12575194:(3,6),13608150:(5,6),4035254:2,
       5325363:5,5410295:(6,7),6202545:8,6411321:(6,7),7214397:2,
       7748336:2,7877941:(8,9),8799085:(2,5),9093699:5,9191337:5}
import urllib.request
from collections import Counter
counts=Counter()
digest=hashlib.sha256()
saved={}
for id in ids:
    p=Path('PMC'+id+'.xml')
    if not p.exists():
        url=f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/PMC{id}.1.xml'
        raw=urllib.request.urlopen(url,timeout=30).read()
    else:raw=p.read_bytes()
    digest.update(hashlib.sha256(raw).digest())
    if id in ['12575194','9191337']:saved[id]=E.fromstring(raw)
    n=Counter()
    for k,j,h,a,ix in tables(E.fromstring(raw)):
        n['tables']+=1
        for i,r in enumerate(a,1):
            if len(r)!=len(h) or not all(re.fullmatch('[0-9]+',r[v]) for v in ix):continue
            tp,fp,fn,tn=[int(r[v]) for v in ix]
            n['integer']+=1
            col=sizes.get(int(id))
            if col is None:continue
            if isinstance(col,int):
                m=re.fullmatch(r'(\d+)\s*(?:/\s*(\d+)|\((\d+)\))',r[col])
                if not m:continue
                pair=int(m[1]),int(m[2] or m[3])
            else:
                if not all(r[v].isdigit() for v in col):continue
                pair=tuple(int(r[v]) for v in col)
            n['paired']+=1
            if pair!=(tp+fn,tn+fp):
                n['different']+=1
                print(id,k+1,i,pair,(tp+fn,tn+fp))
    if n:
        print(id,dict(n))
        counts.update(n)
        counts.update('papers_'+key for key in n)
assert digest.hexdigest()=='ace06c0acf27311a7451577e2823e1cd867caaf52e0b86a6104f13070de6f06a'
print(counts)
assert (counts['papers_tables'],counts['integer'],counts['papers_paired'],counts['paired'],counts['different'],counts['papers_different'])==(18,331,15,275,24,3)
def source(id):
    if id in saved:return saved[id]
    path=Path('PMC'+id+'.xml')
    data=path.read_bytes() if path.exists() else urllib.request.urlopen(
        f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/PMC{id}.1.xml',timeout=30).read()
    if id=='9980012':assert hashlib.sha256(data).hexdigest()=='e2e2176d8329466b2f9efcd9b6cfeab7c8045d0d183d7dd7a7100fdbd71d19f0'
    return E.fromstring(data)
yu=source('9980012')
assert 'serum' in yu.findtext('.//article-title').lower()
assert 'validation phase using another 84 BC patients' in ' '.join(''.join(yu.find('body').itertext()).split())
original=list(grid(yu.findall('.//table-wrap')[2]))[1:]
bladder=list(grid(source('12575194').find('.//table-wrap')))[2:]
review=[r for r in bladder if r[0].startswith('Yu 2023')]
assert len(review)==len(original)==6
rates=[]
for i,(r,s) in enumerate(zip(review,original,strict=True)):
    assert r[10].startswith('Urine') and int(r[3])==int(r[6])==112+i
    assert r[9]==s[0] or (i==5 and s[0]=='three-miRNA panel')
    tp,fp,fn,tn=map(int,r[-4:])
    assert tp+fn==tn+fp==112
    for value,pct,num in zip(r[12:14],s[-2:],(tp,tn)):
        rate=float(value)
        assert abs(rate-float(pct)/100)<1e-9 and round(rate*112)==num
        rates.append(rate)
for n in [84,112]:
    compatible=sum(abs(rate-round(n*rate)/n)<=.000050001 for rate in rates)
    assert compatible=={84:12,112:5}[n]
    print(n,compatible)
lung=list(grid(source('9191337').find('.//table-wrap')))[1:]
assert [r[8:12] for r in lung[5:8]]==[['255','26','45','126'],['249','26','51','126'],['225','35','75','117']]
print('lung groups after switching TN and FN',[(int(r[8])+int(r[10]),int(r[9])+int(r[11])) for r in lung])
