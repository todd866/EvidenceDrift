"""Optional FDA PDF and Cipriani V2 ZIP, in order. No participant records."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from itertools import combinations_with_replacement
from pathlib import Path
from subprocess import check_output
from sys import argv
from zipfile import ZipFile
from openpyxl import load_workbook

if not __debug__:raise RuntimeError("Assertions required")
def read(i,url):
    return Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
pdf=read(1,'https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf')
assert sha256(pdf).hexdigest()=='d5e4a572fd983aa2ed82aaf8cd495622e24f91f72eed5f347285141c17f09f35'
with ZipFile(BytesIO(read(2,'https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'))) as z:
    name,=[k for k in z.namelist() if k.endswith('.xlsx')]
    book=z.read(name)
assert sha256(book).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
# FDA tables 5, 11, 17 and 23 read manually. Each stratum in 20,40,60,placebo order.
# endpoint, week 3, week 6: n, baseline mean, mean improvement
arms=[
[(103,16.99,6.23),(83,16.70,6.41),(68,16.76,8.46)],
[(99,16.83,6.04),(85,16.81,5.53),(60,16.55,8.82)],
[(97,17.20,5.39),(71,17.17,5.28),(50,17.20,9.24)],
[(56,17.41,5.82),(44,17.32,6.39),(36,17.36,7.97)],
[(97,24.72,9.78),(83,24.41,9.16),(62,24.24,13.47)],
[(97,24.19,9.58),(78,24.00,9.64),(61,23.87,12.57)],
[(103,24.20,7.20),(71,24.10,7.87),(46,24.20,13.11)],
[(48,24.25,5.69),(34,24.15,7.26),(27,23.59,9.19)]]

rows=list(load_workbook(BytesIO(book),read_only=True,data_only=True)['DATA'].values)
assert rows[2][4:6]==('Responders','IMPUTED?')
rx=['fluoxetine 20mg','fluoxetine 40mg','fluoxetine 60mg','placebo']
data={(r[0][8],r[2]):r for r in rows[3:] if str(r[0]).startswith(('Study 62a (FDA)','Study 62b (FDA)'))}
def improvement(i,k):return F(str(arms[i][k][2]))
for i,arm in enumerate(arms):
    r=data['ab'[i//4],rx[i%4]]
    n,base,change=arm[0]
    assert (r[16],r[14],-r[17])==(n,base,change) and r[5]==1
for k in (0,1,2):
    for i in range(3):
        mild=improvement(i,k)-improvement(3,k)
        moderate=improvement(i+4,k)-improvement(7,k)
        print(('endpoint','week3','week6')[k],rx[i],float(mild),float(moderate),float(moderate-mild))

# Synthetic rows: baseline score, week 3 improvement, week 6 improvement,
# last recorded improvement. None denotes absence at that visit.
def build(hits):
    # Of 30 six-week responders at baseline 17, hits also respond at week 3.
    assert 14<=hits<=21
    a=[(17,10,11,11)]*hits+[(17,6,11,11)]*(30-hits)
    a+=[(17,10,5,5)]*(22-hits)+[(17,6,5,5)]*(hits-14)
    # Each additional double response adds 24 to the cross-product.
    # Offset it by exchanging two below-threshold week 3 values.
    for k in range(7):
        w=(8,4) if k<hits-14 else (4,8)
        a+=[(17,w[0],2,2),(17,w[1],8,8)]
    a+=[(16,6,10,10)]*11+[(16,6,5,5)]*5
    a+=[(16,2,None,2)]*9+[(17,3,None,3)]*6
    a+=[(18,None,None,1)]*9+[(18,None,None,2)]*7+[(19,None,None,2)]*4
    return a
control=[(17,10,11,11)]*9+[(17,6,11,11)]*5+[(17,6,5,5)]*9
control+=[(18,6,9,9)]*7+[(18,6,4,4)]*5+[(18,6,5,5)]
control+=[(17,4,None,4)]*5+[(17,3,None,3)]*2+[(18,3,None,3)]
control+=[(18,None,None,1)]*9+[(17,None,None,1)]+[(17,None,None,0)]*2

def verify(a,i):
    assert all(15<=b<=19 and all(x is None or 0<=b-x<=52 for x in (u,v,e))
               and (v is None or e==v) for b,u,v,e in a)
    for j,(n,b,y) in zip((3,1,2),arms[i]):
        sub=[r for r in a if r[j]!=None]
        assert len(sub)==n
        for k,m in [(0,b),(j,y)]:
            assert abs(F(sum(r[k] for r in sub),n)-F(str(m)))<F(1,200)
    ref=data['a',rx[i]]
    assert sum(2*e>=b for b,u,v,e in a)==ref[4]
    return sum(u!=None and v!=None and min(2*u,2*v)>=b for b,u,v,e in a)

def signature(a):
    # Separately by baseline and visit availability. Include all second moments.
    groups={}
    for b,u,v,e in a:
        groups.setdefault((b,u==None,v==None),[]).append((u or 0,v or 0,e))
    return {k:(tuple(Counter(c) for c in zip(*g)),
               tuple(sum(r[i]*r[j] for r in g) for i,j in combinations_with_replacement(range(3),2)))
            for k,g in groups.items()}
left,right=build(14),build(21)
assert signature(left)==signature(right)
assert sum((Counter(left)-Counter(right)).values())==28
n,m=data['a',rx[0]][3],data['a','placebo'][3]
assert (n,m)==(107,56)
p=F(verify(control,3),m)
a,b=[F(verify(x,0),n) for x in (left,right)]
assert a<p<b and F(14,68)<F(9,36)<F(21,68)
for h in range(14,22):
    assert signature(build(h))==signature(left) and verify(build(h),0)==h
assert F(17,n)<p<F(18,n)
print(a,p,b,'percentage point gaps',float(100*(a-p)),float(100*(b-p)))
def pairs(h):
    return Counter((u,v) for s,u,v,e in build(h) if s==17 and v is not None)
assert pairs(17)-pairs(18)==Counter([(6,11),(10,5),(4,2),(8,8)])
assert pairs(18)-pairs(17)==Counter([(10,11),(6,5),(8,2),(4,8)])
