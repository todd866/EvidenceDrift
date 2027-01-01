"""Compare reported response counts without using them as linkage keys."""
from contextlib import redirect_stdout
from io import StringIO,BytesIO
from pathlib import Path
from sys import argv
from subprocess import check_output
from hashlib import sha256
from openpyxl import load_workbook
from collections import defaultdict,Counter
from math import exp,log,sqrt,erfc
import re
with redirect_stdout(StringIO()):
    from nicepairs import secondary,rows
url='https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871'
data=Path(argv[3]).read_bytes() if len(argv)>3 else check_output(['curl','-fsSL',url])
assert sha256(data).hexdigest()=='906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892'
b=list(load_workbook(BytesIO(data),read_only=True,data_only=True)['Primary endpoint outcomes'].values)
assert b[3][16::34]==('Number Resp',)*5 and b[3][38::34]==('N_Rand',)*5
def norm(s):return re.sub('[^a-z0-9]','',str(s).lower())
def cite(s):
    hit=re.match('([a-z]+(?:19|20)[0-9]{2})',norm(s))
    return hit[1] if hit else ''
def num(x):return type(x) in (float,int)
pool=defaultdict(list)
for i,r in rows.items():pool[r[0]].append(i)
def key(name,weeks,arms):
    return cite(name),weeks,tuple(sorted(arms))
lookup=defaultdict(list)
for name,ii in pool.items():
    if len(ii)==2 and cite(name) and all(num(rows[i][3]) and rows[i][15]==rows[ii[0]][15] for i in ii):
        lookup[key(name,rows[ii[0]][15],[(norm(rows[i][2]),rows[i][3]) for i in ii])].append(ii)
nice=defaultdict(list)
for j,r in enumerate(b[4:],5):
    if r[5]==2 and cite(r[0]) and all(num(r[i]) for i in (38,72)):
        nice[key(r[0],r[4],[(norm(r[i]),r[i+32]) for i in (6,40)])].append(j)
def family(s):
    s=str(s).upper()
    for t in ['HAMD','MADRS','CGI']:
        if t in s:return t
    return '?'
out=[]
for sig,jj in nice.items():
    if len(jj)!=1 or len(lookup[sig])!=1:continue
    j=jj[0]
    r=b[j-1]
    ii=lookup[sig][0]
    if len({norm(rows[i][2]) for i in ii})!=2:continue
    ii=sorted(ii,key=lambda i:norm(rows[i][2])!=norm(r[6]))
    x=[r[16],r[50]]
    y=[rows[i][4] for i in ii]
    if not all(num(t) for t in x+y):
        out.append((j,ii,'missing',False,0))
        continue
    fam=[family(t) for t in [r[14],r[48],rows[ii[0]][9],rows[ii[1]][9]]]
    f=fam[0] if len(set(fam))==1 and fam[0]!='?' else 'other'
    delta=max(abs(a-round(c)) for a,c in zip(x,y))
    imp=any(rows[i][5]==1 for i in ii)
    out.append((j,ii,f,imp,delta))
    if delta>=5:print(j,r[0],ii,x,y,f,imp)
print('counts',len(out),Counter((f,imp,d>0) for j,ii,f,imp,d in out))
print('IDs',[j for j,ii,f,imp,d in out])

def direction(a,n,b,m):
    return int(a*m>b*n)-int(a*m<b*n)
summary=Counter()
for j,ii,f,imp,d in out:
    if f=='missing':continue
    r=b[j-1]
    n,m=r[38],r[72]
    x,y=r[16],r[50]
    u,v=[round(rows[i][4]) for i in ii]
    assert 0<x<n and 0<y<m and 0<u<n and 0<v<m
    assert all(num(rows[i][4]) and abs(rows[i][4]-round(rows[i][4]))<.5 for i in ii)
    def sig(x,y):
        return abs(log(x*m/(y*n)))>1.96*sqrt(1/x-1/n+1/y-1/m)
    flip=direction(x,n,y,m)*direction(u,n,v,m)<0
    cross=sig(x,y)!=sig(u,v)
    gap=abs((x-u)/n-(y-v)/m)
    if flip or cross:print('change',j,r[0],r[6],r[40],x,n,y,m,u,v,flip,cross)
    summary.update(dict(flip=flip,cross=cross,large=gap>=.05,five=d>=5,same=f!='other',samemove=f!='other' and d>0))
print(summary)

# Separate source check, outside automatic matches because of spelling.
r=b[354]
assert r[0]=='Laakmann 1988' and r[4]==5 and 'Cipriani' in r[1]
for k,i in [(0,413),(34,414)]:
    a=rows[i]
    assert (r[k+6].lower(),r[k+38],r[k+39])==(a[2],a[3],a[16])
    assert r[k+14]=='CGI-I' and r[k+17]=='Score 1-2' and a[9]=='Much or very much improved on CGI'
    assert a[8]=='*' and (r[k+29],r[k+30])==a[17:19]
assert secondary[13]==(r[16],r[38],r[50],r[72])
def parts(a,n,b,m):
    return log(a*m/(b*n)),1/(1/a-1/n+1/b-1/m)
old=parts(*secondary[13])
new=parts(55,63,57,65)
assert (rows[413][4],rows[414][4])==(55,57)
rest=[parts(*v) for j,v in enumerate(secondary) if j!=13]
def pooled(x,w):
    z=sum(v for _,v in rest)+w
    return (sum(a*b for a,b in rest)+x*w)/z
a,b,c,d=[pooled(x,w) for x in [old[0],new[0]] for w in [old[1],new[1]]]
print('RR old, weight only, estimate only, both',*[exp(v) for v in [a,b,c,d]])
print('log shift split averaged over orders',(c-a+d-b)/2,(b-a+d-c)/2)
