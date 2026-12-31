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
cols = 'DepZ GiniZ male HHWealthZ.vil AgeZ MeanWealthZ DistZ SizeZ HHSizeZ ComunID HHId pid'.split()
data = pd.read_csv(io.BytesIO(raw), usecols=cols+[
    'Age','Round','ConfZ','OthPZ','WealthTimeDiff','Gini.AgeCor.2','Gini.AgeCor.3',
    'Gini.AgeCor','WealthCnt.2','WealthCnt.3'])
del raw
d = data.dropna(subset=cols).copy()
assert (len(d),d.pid.nunique()) == (670,528)
assert set(d.Round)=={2,3}
assert d.groupby('ComunID').GiniZ.apply(lambda a:a.max()-a.min()).max()<1e-6
print('Rows, people, communities:',len(d),d.pid.nunique(),d.ComunID.nunique())
g = d.groupby('pid')
print('Repeated records, distinct ages, wealth rounds, communities:',
      *(int((s>1).sum()) for s in [g.size(),g.Age.nunique(),g.Round.nunique(),g.ComunID.nunique()]))
print('Absolute wealth date gap, median and max:',d.WealthTimeDiff.abs().median(),d.WealthTimeDiff.abs().max())
d['roundGini'] = np.where(d.Round==2,d['Gini.AgeCor.2'],d['Gini.AgeCor.3'])
d['roundN'] = np.where(d.Round==2,d['WealthCnt.2'],d['WealthCnt.3'])
assert d.roundGini.notna().all()
d['roundGini'] = (d.roundGini-d['Gini.AgeCor'].mean())/d['Gini.AgeCor'].std()
d['wave'] = d.Round-2

def slope(a,x,adjust):
    design = np.column_stack([np.ones(len(a)),a[[x]+adjust].to_numpy()])
    beta,_,rank,_ = np.linalg.lstsq(design,a.DepZ,rcond=None)
    assert rank==design.shape[1]
    return beta[1]

def report(a,x,adjust,name):
    vals = [slope(a[a.ComunID!=v],x,adjust) for v in a.ComunID.unique()]
    print(name,x,len(a),a.pid.nunique(),a.ComunID.nunique(),
          *(round(b,4) for b in (slope(a,x,adjust),min(vals),max(vals))))

print('Model, exposure, rows, people, villages, slope, leave-one-village-out min/max')
for x in ['GiniZ','roundGini']:
    a=d.copy()
    a['gini']=(a[x]-a[x].mean())/a[x].std()
    report(a,'gini',['male','HHWealthZ.vil','AgeZ','MeanWealthZ','DistZ','SizeZ','HHSizeZ','wave'],x)

# Compare identical people at first and last distinct ages. Average tied ages.
# A fixed community avoids mixing relocation with village change.
stable=d[d.groupby('pid').ComunID.transform('nunique')==1]
def pairs(x):
    a=stable.dropna(subset=[x]).groupby(['pid','ComunID','Age'],as_index=False)[['DepZ',x,'wave']].mean()
    a=a[a.groupby('pid').Age.transform('nunique')>1].sort_values(['pid','Age'])
    first=a.groupby('pid').first()
    last=a.groupby('pid').last()
    diff=last-first
    diff['ComunID']=first.ComunID
    diff['pid']=diff.index
    return first.reset_index(),diff

for x in ['HHWealthZ.vil','ConfZ','OthPZ','roundGini']:
    first,diff=pairs(x)
    report(first,x,['Age'],'initial')
    report(diff,x,[],'change')
    report(diff,x,['Age'],'change-adjust-time')
    changed=diff[diff[x].abs()>1e-6]
    print('Exposure changed',x,len(changed),changed.ComunID.nunique())
    if x in ('HHWealthZ.vil','roundGini'):
        report(diff[diff.wave.abs()==1],x,[],'different-rounds')

# Joint follow-up support. Remove repeated identical symptom/conflict values
# at an identical recorded time offset. No individual records are emitted.
for label,source in [('wealth-complete',d),('all joint',data)]:
    r=source.dropna(subset=['DepZ','ConfZ']).copy()
    key=['pid','WealthTimeDiff']
    assert (r.groupby(key)[['DepZ','ConfZ','Age']].nunique()<=1).all().all()
    unique=r.drop_duplicates(key).sort_values(['pid','Age'])
    groups=unique.groupby('pid')
    assert groups.size().max()==2
    f,l=groups.first(),groups.last()
    pairs=f.Age<l.Age
    assert pairs.sum()==(groups.size()==2).sum()
    delta=l.loc[pairs,["DepZ","ConfZ"]]-f.loc[pairs,["DepZ","ConfZ"]]
    print(label,len(r),len(unique),len(f),len(delta),'conflict down/same/up',
          (delta.ConfZ<0).sum(),(delta.ConfZ==0).sum(),(delta.ConfZ>0).sum())
    for name,b in [('all first',f),('single',f[~pairs]),('paired first',f[pairs]),('paired change',delta)]:
        print(name,'r',round(b.ConfZ.corr(b.DepZ),3))
