"""Matched NICE response rows. Run alongside nicepairs.py."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from collections import Counter
with redirect_stdout(StringIO()):
    from nicepairs import primary,secondary,inpatient,outpatient,rows,subgroup,show
plots=[primary,secondary,inpatient,outpatient]
allrows=primary+secondary+[outpatient[-1]]
assert len(set(allrows))==31 and set(inpatient+outpatient+primary+secondary)==set(allrows)
links={0:(794,795),1:(769,768),2:(905,906),9:(899,900),10:(407,408),11:(450,449),13:(420,419),
15:(750,751),17:(433,434),18:(413,414),19:(451,452),20:(746,747),22:(921,920),23:(453,454),
27:(898,896),28:(770,771),30:(928,929)}
diff={}
for j,(a,b) in links.items():
    x,y=rows[a],rows[b]
    assert x[0]==y[0] and x[2] in ('paroxetine','fluoxetine','sertraline') and y[2] in ('amitriptyline','clomipramine')
    assert (x[3],y[3])==allrows[j][1::2]
    alt=(x[4],x[3],y[4],y[3])
    if alt!=allrows[j]:diff[j]=alt
    print(j,a,b,x[0],allrows[j],alt)
def analyse(use):
    changes={allrows[j]:diff[j] for j in use}
    p,s,i,o=[[changes.get(v,v) for v in g] for g in plots]
    return [show(p),show(s),show(i),show(o),show(p+s),show(i+o)],(subgroup(p,s),subgroup(i,o))
sets=[{j for j,flag in zip(diff,opt) if flag} for opt in product([0,1],repeat=len(diff))]
for use in [[],diff,set(diff)-{18},[18],[11,13,19]]:
    print('set',list(use),analyse(use))
runs=[analyse(u) for u in sets]
for k in range(6):
    vals=[x[k][3] for x,y in runs]
    print(k,min(vals),max(vals),sum(v<.05 for v in vals))
for k in range(2):
    vals=[y[k] for x,y in runs]
    print('interaction',min(vals),max(vals))

from math import log
def weight(r):
    a,n,b,m=r
    return 1/(1/a-1/n+1/b-1/m)
def q(g):
    w=[weight(r) for r in g]
    y=[log(a*m/(b*n)) for a,n,b,m in g]
    avg=sum(a*b for a,b in zip(w,y))/sum(w)
    return sum(a*(b-avg)**2 for a,b in zip(w,y))/(len(g)-1)
for use in [[],[18]]:
    g=secondary.copy()
    if use:g[13]=diff[18]
    print('Laakmann',weight(g[13])/sum(map(weight,g)))
def subsets(use):
    changes={allrows[j]:diff[j] for j in use}
    p,s,i,o=[[changes.get(v,v) for v in g] for g in plots]
    return [p,s,i,o,p+s,i+o]
print('max Q/df', [max(q(subsets(u)[j]) for u in sets) for j in range(6)])

from math import exp
from subprocess import check_output
from hashlib import sha256
from sys import argv
from pathlib import Path
import pymupdf
for g in [secondary,subsets([18])[1]]:
    def orw(r):
        a,n,b,m=r
        return 1/(1/a+1/(n-a)+1/b+1/(m-b))
    print('fixed log OR weight',orw(g[13])/sum(map(orw,g)))
    print('MH RR weight',(g[13][2]*g[13][1]/(g[13][1]+g[13][3]))/sum(b*n/(n+m) for a,n,b,m in g))
assert len(links)==17 and len(diff)==7 and len(sets)==128
assert all(min(y)>.05 for x,y in runs)
assert rows[413][9]==rows[414][9]=='Much or very much improved on CGI'
def source(idx,url,digest):
    buf=Path(argv[idx]).read_bytes() if len(argv)>idx else check_output(["curl","-fsSL","--max-time","60",url])
    assert sha256(buf).hexdigest()==digest
    return [' '.join(p.get_text().split()) for p in pymupdf.open(stream=buf,filetype='pdf')]
app=source(3,'https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf','82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b')
for p in [26,43]:
    assert 'study/29060/073' in app[p-1]
ger=source(4,'https://filehosting-v2.pharmacm.com/api/Attachment/Download?tenantId=80217381&parentIdentifier=MY-060/BRL-029060/1.&attachmentIdentifier=4bdb7276-5178-4fc3-953b-086d61ae4db6&fileName=1830.pdf&versionIdentifier=','1218d0f2fd3ac949130209dc13ef99b978c1e30be5ce9e243766873754a230f4')
adult=source(5,'https://filehosting-v2.pharmacm.com/api/Attachment/Download?tenantId=80217381&parentIdentifier=29060/073&attachmentIdentifier=0902c6de-e82e-4735-8080-1e55aa759f46&fileName=1983.pdf&versionIdentifier=','c0fe0c6ca7191f416db6963e13b8856b9224b285e7be6b7402f56205c31d1922')
assert 'Randomised, N 44 47' in ger[0] and 'Week 6 HAMD score ≥50% reduced 21 (50) 24 (57)' in ' '.join(ger)
assert 'Randomized, N 78 75' in adult[0] and '68 43 (63) 66 46 (70)' in adult[1]
assert '46 40 (87) 46 40 (87)' in adult[1] and 'Geretsegger' in adult[2]
assert 'Withdrawn, N (%) 32 (41.0) 30 (40.0)' in adult[0] and rows[792][11]==34
