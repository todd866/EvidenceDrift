"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from subprocess import check_output
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>2:
    buf=Path(argv[2]).read_bytes()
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

from contextlib import redirect_stdout
from io import StringIO
from collections import Counter
import numpy as np
with redirect_stdout(StringIO()):
    import ranktrial as rt
df=rt.df
lookup=defaultdict(list)
for g in groups.values():
    arms=defaultdict(list)
    for i in sum(g.values(),[]):
        arms[rows[i][2].lower().split()[0]].append(i)
    if any(type(rows[i][k]) not in (float,int) for ids in arms.values() for i in ids for k in (3,4)):continue
    sig=tuple(sorted((t,sum(rows[i][3] for i in ids),round(sum(rows[i][4] for i in ids))) for t,ids in arms.items()))
    lookup[sig].append(arms)

used=set(); links={}
for key,g in df.groupby('studyid'):
    sig=tuple(sorted((t.lower(),n,x) for t,n,x in zip(g.drug_name,g.ntotal,g.responders)))
    arms,=lookup[sig]
    ids=sum(arms.values(),[])
    assert not used.intersection(ids)
    used.update(ids)
    for j,t in g.drug_name.items():links[j]=arms[t.lower()]
assert len(links)==361 and len(used)==366
counts={}
for k in (4,6,11,12):
    def count(ids):
        vals=[rows[i][k] for i in ids]
        return sum(vals) if all(type(x) in (float,int) for x in vals) else np.nan
    series=df.ntotal.copy().astype(float)
    for j,ii in links.items():series[j]=count(ii)
    if k==4:assert (series.round()==df.responders).all()
    counts[k]=series.round()
    print(k,'fractional',sum(series.dropna()%1!=0),'invalid',int((series>df.ntotal).sum()))
def subset(keys):
    ok=set(df.studyid)
    for k in keys:ok-=set(df.studyid[counts[k].isna()])
    return df[df.studyid.isin(ok)].copy()
for keys in [(4,),(6,),(11,),(12,),(4,6,11,12)]:
    g=subset(keys)
    print(keys,len(g),g.studyid.nunique(),g.ntotal.sum(),set(rt.drugs)-set(g.drug_name),g.groupby('drug_name').size().min())
    for k in keys:print('zero',k,sum((counts[k][g.index]==0).groupby(g.studyid).all()))

keys=[4,6,11,12]
def clean(g,ks):
    drop=set()
    for k in ks:
        v=counts[k][g.index]
        drop.update(g.studyid[(v==0).groupby(g.studyid).transform('all')])
        drop.update(g.studyid[(v==g.ntotal).groupby(g.studyid).transform('all')])
    return g[~g.studyid.isin(drop)].copy()

def model(g,k):
    tmp=g.copy()
    tmp['responders']=counts[k].loc[g.index].astype(int)
    assert tmp.responders.between(0,tmp.ntotal).all()
    assert set(tmp.drug_name)==set(rt.drugs)
    rt.df=tmp
    with redirect_stdout(StringIO()):
        m,s=rt.fit(-1)
    assert np.isfinite(m+s).all()
    return m if k<10 else -m,s

def pref(est,h=1.25,strict=False):
    m,s=est
    return rt.preferences(m,s,h) if not strict else np.sign(m)*((abs(m)>np.log(h))&(abs(m)>1.96*s))

def show(g,ks,details=False):
    print('IDs',g.studyid.nunique(),int(g.ntotal.sum()))
    fits={k:model(g,k) for k in ks}
    for h in ([1.1,1.2,1.25,1.3,1.4,1.5] if details else [1.25]):
        for strict in ([False,True] if details and h==1.25 else [False]):
            p={k:pref(v,h,strict) for k,v in fits.items()}
            print(h,strict,end=' ')
            for k,v in p.items():
                score=np.bincount(rt.I,v,minlength=rt.n)-np.bincount(rt.J,v,minlength=rt.n)
                lead=[t for t,x in zip(rt.drugs,score) if x==max(score)]
                print(k,lead,np.count_nonzero(v),end=' ')
            print()
            if len(ks)==4:
                ar=np.array(list(p.values()))
                print('any opposed',int(((ar.min(0)<0)&(ar.max(0)>0)).sum()),'unanimous wins',int((abs(ar.sum(0))==4).sum()))
            if h==1.25 and not strict:
                for k in ks:
                    for l in ks:
                        if k<l:print(k,l,'changed',sum(p[k]!=p[l]),'opposed',sum(p[k]*p[l]<0))
                if details:
                    for i in range(len(rt.I)):
                        if min(ar[:,i])<0<max(ar[:,i]):print(rt.drugs[rt.I[i]],rt.drugs[rt.J[i]],ar[:,i])
    return fits
common=clean(subset(keys),keys)
for k in keys:show(clean(subset([k]),[k]),[k])
fits=show(common,keys,True)
for skip in [272,279]:
    print('omit',skip)
    show(common[common.studyid!=skip],keys)
print('common detail')
print('definitions',Counter(str(rows[i][10]) for j in common.index for i in links[j]).most_common(7))
print('drug counts',common.groupby('drug_name').studyid.nunique().to_dict())
for k in [4,6]:
    flagged={df.at[j,'studyid'] for j in common.index if any(rows[i][k+1]==1 for i in links[j])}
    print('imputed',k,len(flagged))
    sub=common[~common.studyid.isin(flagged)]
    if set(sub.drug_name)==set(rt.drugs):show(sub,[k])
    else:print('lost drugs',set(rt.drugs)-set(sub.drug_name))
for i,(l,r) in enumerate(zip(rt.I,rt.J)):
    if (rt.drugs[l],rt.drugs[r]) not in [('Amitriptyline','Fluoxetine'),('Amitriptyline','Citalopram')]:continue
    direct=[int(q) for q,g in common.groupby('studyid') if {rt.drugs[l],rt.drugs[r]}<=set(g.drug_name)]
    print('direct',rt.drugs[l],rt.drugs[r],direct)
    for k,(m,s) in fits.items():
        print(k,np.exp(m[i]+np.array([0,-1.96,1.96])*s[i]),pref((m,s),strict=True)[i])
p=np.array([pref(x) for x in fits.values()])
print('all ties',sum((p==0).all(0)),'any',sum((p!=0).any(0)))

# Direct amitriptyline and fluoxetine studies only. Compute within-study
# bounds then standardise with the same study weights for both treatments.
direct=[]
for key,g in common.groupby('studyid'):
    ix=dict(zip(g.drug_name,g.index))
    if not {'Amitriptyline','Fluoxetine'}<=set(ix):continue
    ij=[ix[t] for t in ['Amitriptyline','Fluoxetine']]
    n=g.ntotal[ij].to_numpy(float)
    a,b,c,d=[counts[k][ij].to_numpy(float) for k in keys]
    print(key,rows[links[ij[0]][0]][0],n,a,c,d)
    assert np.all(d<=c)
    direct.append((n,a,c,d))
n,a,c,d=np.array(direct).transpose(1,0,2)
weight=n.sum(axis=1)/n.sum()
def diff(x):
    return weight@(x[:,0]/n[:,0]-x[:,1]/n[:,1])
print('direct N',n.sum(0),'RD response, all exits, AE exits',diff(a),diff(c),diff(d))
for out in [c,d]:
    lo=np.maximum(0,a-out)
    hi=np.minimum(a,n-out)
    print('joint bounds',diff(np.c_[lo[:,0],hi[:,1]]),diff(np.c_[hi[:,0],lo[:,1]]))
    print('if no higher response among exits',diff(np.c_[a[:,0]-np.floor((a*out/n)[:,0]),hi[:,1]]),diff(np.c_[hi[:,0],a[:,1]-np.floor((a*out/n)[:,1])]))
ids=[q for q,g in common.groupby('studyid') if {'Amitriptyline','Fluoxetine'}<=set(g.drug_name)]
assert len(ids)==10 and len(common[common.studyid.isin(ids)])==20
ix=next(i for i,(l,r) in enumerate(zip(rt.I,rt.J)) if (rt.drugs[l],rt.drugs[r])==('Amitriptyline','Fluoxetine'))
for k,events in [(4,a),(12,n-d)]:
    correct=np.any((events==0)|(events==n),axis=1)[:,None]*.5
    yes,no=events+correct,n-events+correct
    y=np.log(yes[:,0]*no[:,1]/(no[:,0]*yes[:,1]))
    v=(1/yes+1/no).sum(1)
    w=1/v
    tau=max(0,(w@((y-w@y/w.sum())**2)-len(y)+1)/(w.sum()-w@w/w.sum()))
    w=1/(v+tau)
    m,s=w@y/w.sum(),w.sum()**-.5
    u,t=model(common[~common.studyid.isin(ids)],k)
    print('direct and indirect',k,np.exp(m+np.array([0,-1.96,1.96])*s),np.exp(u[ix]+np.array([0,-1.96,1.96])*t[ix]),'difference z',(m-u[ix])/np.hypot(s,t[ix]))
print('direct flags',[(int(q),[rows[i][5] for j in common[common.studyid==q].index for i in links[j]]) for q in ids])

import pymupdf
from urllib.request import urlopen
url='https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf'
pdf=Path(argv[3]).read_bytes() if len(argv)>3 else urlopen(url,timeout=50).read()
assert sha256(pdf).hexdigest()=='82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b'
doc=pymupdf.open(stream=pdf,filetype='pdf')
def sheet_text(n):return ' '.join(doc[n-1].get_text().split())
assert '7/90 8% 0.0008' in sheet_text(139)
assert '9/63 14% 0.0034' in sheet_text(139)
assert 'amit fluo -1.07203 .2791787 -.1672649 .1624183 -.9047652 .3230952 0.005' in sheet_text(225)
print('published direct/indirect withdrawal odds ratios',np.exp([1.07203,.1672649]))
