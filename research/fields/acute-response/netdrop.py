"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from subprocess import check_output
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    data=check_output(['curl','-fsSL','https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'])
    with ZipFile(BytesIO(data)) as z:
            name,=[f for f in z.namelist() if f.endswith('.xlsx')]
            buf=z.read(name)
assert sha256(buf).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
sheet=load_workbook(BytesIO(buf),read_only=True,data_only=True)['DATA']
raw=list(sheet.values)
assert raw[2][11:13]==('Dropouts_total','Dropouts_sideeffects')
rows={i:r for i,r in enumerate(raw,1) if i>=4 and r[0]}
groups=defaultdict(dict)
for i,r in rows.items():
    groups[r[0]].setdefault(r[2],[]).append(i)


import numpy as np
import pymupdf
import re
from scipy.optimize import minimize_scalar

path=Path(argv[2])/'app.pdf' if len(argv)>2 else None
pdf=path.read_bytes() if path else check_output(['curl','-fsSL','https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf'])
assert sha256(pdf).hexdigest()=='82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b'
doc=pymupdf.open(stream=pdf,filetype='pdf')
def drug(i): return rows[i][2].lower().split()[0]
names=sorted({drug(i) for i in rows}-{'placebo'})+['placebo']
assert len(names)==22 and names[12]=='mirtazapine' and names[18]=='venlafaxine'
eye=np.vstack((np.eye(21),np.zeros(21)))
pairs=np.array([eye[j]-eye[i] for i in range(1,22) for j in range(i)])
def published(k):
    text=' '.join(doc[{4:147,11:149}[k]].get_text().split())
    cells=np.array(re.findall(r'(\d+\.\d+)\s*\(\s*(\d+\.\d+),\s*(\d+\.\d+)\s*\)',text),float)
    assert cells.shape==(231,3)
    mu=np.log(cells[-21:,0])
    assert np.max(abs(np.log(cells[:,0])-pairs@mu))<.025
    var=(np.log(cells[:,2]/cells[:,1])/3.92)**2
    V=np.zeros((22,22))
    V[np.tril_indices(22,-1)]=var
    V+=V.T.copy()
    d=V[-1,:21]
    cov=(d[:,None]+d[None,:]-V[:21,:21])/2
    print('min eigenvalue',np.linalg.eigvalsh(cov)[0])
    assert np.linalg.eigvalsh(cov)[0]>0
    return (mu,cov),cells

def studies(k):
    out={}
    for g in groups.values():
        ids=sorted(sum(g.values(),[]))
        arms=defaultdict(lambda:[0,0])
        for i in ids:
            n,x=rows[i][3],rows[i][k]
            if not all(type(t) in (int,float) for t in (n,x)):continue
            assert 0<=x<=n and n>0
            arms[drug(i)][0]+=x
            arms[drug(i)][1]+=n
        if len(arms)<2:continue
        x,n=np.array(list(arms.values()),float).T
        c=.5 if np.any((x==0)|(x==n)) else 0
        v=1/(x+c)+1/(n-x+c)
        y=np.log((x+c)/(n-x+c))
        z=eye[[names.index(s) for s in arms]]
        out[ids[0]]=(z[1:]-z[0],y[1:]-y[0],np.diag(v[1:])+v[0])
    return out

def stats(study,tau):
    x,y,v=study
    u=v+tau**2*(np.eye(len(y))+1)/2
    w=np.linalg.inv(u)
    return x.T@w@x,x.T@w@y,y@w@y+np.linalg.slogdet(u)[1]

def fit(data,tau):
    values=[stats(r,tau) for r in data.values()]
    a,b,c=[sum(x) for x in zip(*values)]
    cov=np.linalg.inv(a)
    mu=cov@b
    return mu,cov,c-b@mu+np.linalg.slogdet(a)[1]

def drop(mu,cov,data,remove,tau):
    a=np.linalg.inv(cov)
    b=a@mu
    for i in remove:
        h,g,_=stats(data[i],tau)
        a-=h
        b-=g
    assert np.linalg.eigvalsh(a)[0]>0
    return np.linalg.solve(a,b),np.linalg.inv(a)

def interval(mu,cov,z):
    return np.exp(z@mu+np.array([0,-1.96,1.96])*np.sqrt(z@cov@z))

def compare(before,after,k):
    u,v=before
    x,w=after
    sign=1 if k==11 else -1
    def rank(a): return 1+np.sum((sign*a[:,None]-sign*a[None,:])>1e-10,axis=1)
    def side(a,b):
        return np.sign(pairs@a)*(abs(pairs@a)>1.96*np.sqrt(np.diag(pairs@b@pairs.T)))
    ix=np.argmax(abs(x-u))
    changed=np.flatnonzero(side(u,v)!=side(x,w))
    print('max',names[ix],round(float(100*np.expm1(x[ix]-u[ix])),3),
        'ranks',[(names[i][:5],int(rank(u)[i]),int(rank(x)[i])) for i in np.flatnonzero(rank(u)!=rank(x))],
        'cross',[(names[j],names[i]) for i,j in zip(*(a[changed] for a in np.tril_indices(22,-1)))])
    print('ago',interval(x,w,eye[0]).round(4),'mir/ven',interval(x,w,eye[12]-eye[18]).round(4))

for k,tau in [(4,.21),(11,.20)]:
    data=studies(k)
    pub,cells=published(k)
    base=fit(data,tau)[:2]
    print(k,len(data),'median/max abs log difference',np.median(abs(pub[0]-base[0])),max(abs(pub[0]-base[0])))
    for label,source in [('pub',pub),('new',base)]:
        for remove in [[],[620],[54],[620,54],[640,54]]:
            print(label,remove,end=' ')
            alt=drop(*source,data,remove,tau)
            if label=='new': compare(source,alt,k)
            else:
                # Carry shifts and changes in width to each printed interval separately.
                def widths(c):return 1.96*np.sqrt(np.diag(pairs@c@pairs.T))
                dy=pairs@(alt[0]-source[0])
                dw=widths(alt[1])-widths(source[1])
                adj=cells*np.exp(np.column_stack((dy,dy-dw,dy+dw)))
                def flags(a):return (a[:,1]>1+1e-10)*1-(a[:,2]<1-1e-10)*1
                if not remove: np.testing.assert_array_equal(flags(cells),flags(adj))
                print('changed',[(names[j],names[i]) for i,j in zip(*(a[flags(cells)!=flags(adj)] for a in np.tril_indices(22,-1)))])
                for i,j in ([(5,12),(12,18)] if k==4 else [(0,19),(0,18),(0,21)]):
                    print(names[i],names[j],adj[j*(j-1)//2+i].round(4))
            if label=='new':
                exact=fit({i:r for i,r in data.items() if i not in remove},tau)
                for a,b in zip(exact,alt):np.testing.assert_allclose(a,b,atol=1e-10,rtol=0)
            if label=='new' and remove in ([],[620,54]):
                print('ago/vila',interval(*alt,eye[0]-eye[19]).round(5))
    for remove in ([],[620,54]):
        subset={i:r for i,r in data.items() if i not in remove}
        est=minimize_scalar(lambda x:fit(subset,x)[2],bounds=(0,1),method='bounded').x
        val=fit(subset,est)[:2]
        print('REML',k,remove,est,interval(*val,eye[0]),interval(*val,eye[0]-eye[19]))
        if not remove: original=val
        else: compare(original,val,k)
