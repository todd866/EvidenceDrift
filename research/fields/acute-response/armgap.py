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

original=df.ntotal.copy()
alt=original.copy()
classes=defaultdict(list)
used=set()
for key,g in df.groupby('studyid'):
    sig=tuple(sorted((t.lower(),n,x) for t,n,x in zip(g.drug_name,g.ntotal,g.responders)))
    arms,=lookup[sig]
    ids=sum(arms.values(),[])
    assert not used.intersection(ids)
    used.update(ids)
    imp=any(rows[i][5]==1 for i in ids)
    if any(type(rows[i][8]) not in (int,float) for i in ids):
        classes['unknown'].append(key)
        continue
    for j,t in g.drug_name.items():
        ii=arms[t.lower()]
        a=sum(rows[i][8] for i in ii)
        assert g.responders[j]<=a<=original[j] and int(a)==a
        alt[j]=int(a)
    gap=int((original[g.index]-alt[g.index]).sum())
    classes[('imputed' if imp else 'reported') if gap else 'equal'].append(key)
print('coverage',len(used),len(df),int(original.sum()),int(alt.sum()),int((original!=alt).sum()))
for c,ids in classes.items():
    sel=df.studyid.isin(ids)
    print(c,len(ids),int(original[sel].sum()),int(alt[sel].sum()),'ids',ids if c=='unknown' else '')
assert len(used)==366 and len(df)==361

def run(ids,skip=-1):
    df['ntotal']=original.where(~df.studyid.isin(ids),alt)
    with redirect_stdout(StringIO()):
        out=rt.fit(skip)
    return out
def assess(out,h,skip=-1):
    ref=rt.runs[{-1:0,272:1,279:2}[skip]]
    pre=rt.preferences(*ref,h)
    post=rt.preferences(*out,h)
    def leaders(pref):
        score=(np.bincount(rt.I,pref,minlength=rt.n)-np.bincount(rt.J,pref,minlength=rt.n))
        return [t for t,v in zip(rt.drugs,score) if v==max(score)]
    return int(sum(pre!=post)),leaders(pre)!=leaders(post),leaders(post)
allids=classes['reported']+classes['imputed']
single={k:run([k]) for k in allids}
for h in [1.10,1.20,1.25,1.30,1.40,1.50]:
    for label in ['reported','imputed']:
        vals={k:assess(single[k],h) for k in classes[label]}
        print(h,label,len(vals),sum(v[0]>0 for v in vals.values()),sum(v[1] for v in vals.values()),max(v[0] for v in vals.values()))
        if h==1.25:print('leaders changed',[(k,v) for k,v in vals.items() if v[1]])
for skip in [-1,272,279]:
    for label,ids in [('reported',classes['reported']),('other reported',[k for k in classes['reported'] if k!=516]),('imputed',classes['imputed']),('both',allids)]:
        out=run(ids,skip)
        changed,flip,lead=assess(out,1.25,skip)
        a,p=rt.davidson(rt.preferences(*out,1.25))
        assert lead==[t for t,v in zip(rt.drugs,a) if max(a)-v<.0001]
        print(skip,label,changed,lead,round(float(p[rt.drugs.index('Vortioxetine')]),5))

# Keep randomised denominators. Vary one arm's hypothetical additional responses.
resp=df.responders.copy()
for plus in [1,2]:
    for label in ('reported','imputed'):
        ids=classes[label]
        eligible=df.index[(original-alt>=plus)&df.studyid.isin(ids)]
        hits=[]
        for j in eligible:
            df.at[j,'responders']=int(resp[j])+plus
            out=run([])
            df.at[j,'responders']=int(resp[j])
            diff,flip,lead=assess(out,1.25)
            if diff:
                hits.append((int(df.at[j,'studyid']),df.at[j,'drug_name'],diff,flip))
        print('extra',plus,label,len(eligible),df.loc[eligible].studyid.nunique(),len(hits),len(set(x[0] for x in hits)),[x for x in hits if x[3]])
assert df.responders.equals(resp)
