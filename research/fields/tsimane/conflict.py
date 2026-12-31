"""Aggregate-only reanalysis of the archived public eLife replication file."""
import hashlib
import io
import urllib.request
import numpy as np
import pandas as pd

url = ('https://raw.githubusercontent.com/adblackwell/wealthinequality/'
       'da16ac6b20732fe1939478450d81ac32fdcce202/alldataAdults.csv')
raw = urllib.request.urlopen(url, timeout=35).read()
assert hashlib.sha256(raw).hexdigest() == '9a7fbbbb6096e4bc5f8abc2be7e2edd9566a14540f0f649295f2077cd7807676'

names=['Conflicts','DepressionScore','OtherProblems']
cols=['pid','Age','WealthTimeDiff','ComunID','Round','Total.value']+names
a=pd.read_csv(io.BytesIO(raw),usecols=cols).dropna(subset=names[:2])
del raw
assert len(a)==394 and not a.drop(columns=["ComunID","OtherProblems"]).isna().any().any()
assert a.groupby(['pid','Age']).nunique(dropna=False).max().max()==1
r=a.drop_duplicates(['pid','Age']).sort_values('Age')
g=r.groupby('pid')
assert (len(r),len(g),g.size().max())==(384,339,2)
f,l=g.first(),g.last()
p=f.Age<l.Age
x,y=f[p],l[p]
assert (x.WealthTimeDiff<y.WealthTimeDiff).all()
assert (x.Round.eq(3)&y.Round.eq(3)&x.ComunID.eq(y.ComunID)&x['Total.value'].eq(y['Total.value'])).all()
assert not pd.concat([x,y]).isna().any().any()
d=y[names]-x[names]
print('Pairs, villages',len(d),x.ComunID.nunique())
for k in names:
    print(k,'first last down same up',round(x[k].mean(),3),round(y[k].mean(),3),
          sum(d[k]<0),sum(d[k]==0),sum(d[k]>0))
assert d.Conflicts.max()==0
for label,z in [('single',f[~p]),('single in paired villages',f[~p & f.ComunID.isin(x.ComunID)]),
                ('first',x),('last',y),('pooled',pd.concat([x,y])),('changes',d)]:
    print(label,len(z),'r',round(z.Conflicts.corr(z.DepressionScore),4))
for k in ('Conflicts','OtherProblems'):
    # Total centered cross-product = within occasion + between occasions.
    b=(x[k].mean()-y[k].mean())*(x.DepressionScore.mean()-y.DepressionScore.mean())*len(d)/2
    w=sum((z[k]-z[k].mean())@(z.DepressionScore-z.DepressionScore.mean()) for z in (x,y))
    z=pd.concat([x,y])
    assert np.isclose(b+w,(z[k]-z[k].mean())@(z.DepressionScore-z.DepressionScore.mean()))
    print(k,'within / between / total cross-product',*(round(t,3) for t in (w,b,w+b)))
for label,mask in [('down',d.Conflicts<0),('same',d.Conflicts==0)]:
    print(label,sum(mask),'baseline, mean change, median change, improved',
          round(x.DepressionScore[mask].mean(),3),round(d.DepressionScore[mask].mean(),3),
          d.DepressionScore[mask].median(),sum(d.DepressionScore[mask]<0))
def contrast(z):
    return z.DepressionScore[z.Conflicts<0].mean()-z.DepressionScore[z.Conflicts==0].mean()
loo=[contrast(d[x.ComunID!=v]) for v in x.ComunID.unique()]
assert np.isfinite(loo).all()
print('down minus same, leave-village range',*(round(t,3) for t in (contrast(d),min(loo),max(loo))))
