"""Out-of-region comparison of coast and aquatic reliance in D-PLACE Binford."""
from pathlib import Path
from hashlib import sha256
import json,sys
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

root=Path(sys.argv[1])
for f,digest in {
 'data.csv':'856511f78c8cd9c968fac65a5046ec5c6acac4d77a00942277aa87a08b9f6c56',
 'societies.csv':'60872533ec5fd3586bfc46c64033fe32faac1ff82b38aad4fee5cf764d62e35c',
 'coast.json':'6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6'
}.items(): assert sha256((root/f).read_bytes()).hexdigest()==digest

def unit(v):
    x,y=np.radians(np.asarray(v)[:,:2]).T
    return np.column_stack((np.cos(y)*np.cos(x),np.cos(y)*np.sin(x),np.sin(y)))

def distance(points):
    # Densify along unit-sphere chords then reproject, about 1 km maximum spacing.
    segments=[]
    for f in json.loads((root/'coast.json').read_text())['features']:
        g=f['geometry']
        for line in ([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
            u=unit(line)
            segments.append(np.stack([u[:-1],u[1:]],axis=1))
    ends=np.concatenate(segments)
    a,b=ends[:,0],ends[:,1]
    n=np.maximum(1,np.ceil(6371*np.linalg.norm(b-a,axis=1)).astype(int))
    cloud=[a,b]
    for k in np.unique(n[n>1]):
        v,w=a[n==k],b[n==k]
        cloud.extend(v+(w-v)*j/k for j in range(1,k))
    x=np.concatenate(cloud)
    x/=np.linalg.norm(x,axis=1)[:,None]
    d=cKDTree(x).query(unit(points))[0]
    return 12742*np.arcsin(d/2)

s=pd.read_csv(root/'societies.csv').set_index('ID')
d=pd.read_csv(root/'data.csv')
fields='B003 B004 B005 B009 B029 B031 B034 B037'.split()
t=d[d.Var_ID.isin(fields)].pivot(index='Soc_ID',columns='Var_ID',values='Value').join(s)
assert len(t)==339 and not t[fields[:-1]+['Latitude','Longitude','region']].isna().any().any()
t['km']=distance(t[['Longitude','Latitude']])
t['fish']=t.B004.eq('Fishing (aquatic)')
t['share']=t.B003.astype(float)
t['coast']=t.km<=25
t['settled']=t.B009.eq('Sedentary')
t['classes']=t.B031.str.startswith('Dual')
t['specialists']=t.B034.ne('Absent')
t['many']=t.B034.str.startswith('Many')
t['regional']=t.B029.eq('Regional leaders')
t['tenure']=t.B037.eq('Elite ownership').astype(float).where(t.B037.notna())
t['size']=pd.to_numeric(d[d.Var_ID=='B011'].set_index('Soc_ID').Value).groupby(level=0).median()
outcomes='settled classes specialists many regional tenure'.split()
print('region count',t.region.nunique(),'size observed',t['size'].count())
def describe(data,keys):
    print(data.groupby(keys).agg(N=('fish','size'),nt=('tenure','count'),**{k:(k,'sum') for k in outcomes},
          nsize=('size','count'),median=('size','median')).to_string())
describe(t,['coast'])
describe(t,['coast','fish'])
print('coastal hereditary classes per region')
print(t[t.classes & t.coast].region.value_counts().to_dict())

# Held-out region forecasts. One pseudo-observation in each binary outcome cell.
def losses(df, y, x):
    valid=y.notna()
    df,x,y=df[valid],x[valid],y[valid]
    pred=np.zeros(len(df))
    for r in np.unique(df.region):
        mask=(df.region==r).to_numpy()
        keys=x.to_numpy()
        for k in np.unique(keys[mask]):
            train=(~mask)&(keys==k)
            pred[mask&(keys==k)]=(y[train].sum()+1)/(train.sum()+2)
    v=(y.to_numpy()-pred)**2
    return v.mean(),pd.Series(v).groupby(df.region.to_numpy()).mean().mean()

for label,df in [('all',t),('strict',t[t.B005=='Normal']),
                 ('omitNW',t[~t.region.isin(['Western Canada','Northwestern U.S.A.'])])]:
    print(label,len(df))
    X={'base':df.fish*0,'10km':df.km<=10,'25km':df.coast,'50km':df.km<=50,
       '100km':df.km<=100,'aquatic':df.fish,'both':2*df.coast+df.fish}
    print('Brier: society/region',' '.join(X))
    for y in outcomes:
        print(y,*['%.5f/%.5f'%losses(df,df[y],k) for k in X.values()])
    for k in ('10km','25km','50km','100km'):
        print(k,int(X[k].sum()),*[round(df.loc[X[k],y].mean()-df.loc[~X[k],y].mean(),3) for y in outcomes])

# Collard, Kemery and Banks (2005), Appendix A. Match by Table 2 location
# and alternate names. Use the published aquatic shares, not replacements.
import subprocess,re
pdf=root/'tools.pdf'
assert sha256(pdf.read_bytes()).hexdigest()=='f6151239bf3eb94de34bf184d1ca9f19c5f83e1b96ce488f7ffa2ce070d0893c'
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode().split('Appendix A. Data used')[-1]
parts=[l.split() for l in text.splitlines() if len(l.split())>=13 and re.fullmatch('[0-9.]+',l.split()[-1])]
assert len(parts)==20
a=pd.DataFrame([[float(v) for v in r[-12:]] for r in parts],
    columns='STS TTS AVE portable logP PAVE moves logD total aquatic temp prod'.split(),
    index=['B'+v for v in '226 124 73 202 95 97 15 8 137 189 292 271 374 359 357 362 381 384 389 388'.split()])
a['km']=t.loc[a.index,'km']
a['region']=t.loc[a.index,'region']
a['near']=(a.km<=25).astype(float)
print('Crosswalk and proxy distances')
for (i,row),part in zip(a.iterrows(),parts):
    print(i,' '.join(part[:-12]),round(row.km,1),row.aquatic,t.loc[i,'share'])
assert list(a.index[a.total<a.aquatic])==['B359']
print('Nabesna total, aquatic, D-PLACE hunting and fishing',a.loc['B359','total'],
      a.loc['B359','aquatic'],d[(d.Soc_ID=='B359')&d.Var_ID.isin(['B002','B003'])].Value.tolist())
def z(x):return (x-x.mean())/x.std()
def error(a,y,cols,regions):
    losses=[]
    for k in np.unique(regions):
        test=regions==k
        X=np.column_stack([np.ones(len(a)),a[cols].to_numpy()])
        fit=np.linalg.lstsq(X[~test],a[y].to_numpy()[~test],rcond=None)[0]
        losses.extend((X[test]@fit-a[y].to_numpy()[test])**2)
    return np.sqrt(np.mean(losses))
for y in ['STS','TTS','AVE','PAVE']:
    print(y,'r(temp,aquatic,near)',[round(float(a[v].corr(a[y])),3) for v in ('temp','aquatic','near')])
    print('RMSE baseline,near,aquatic,temp,temp+aquatic,temp+near')
    for regions in [a.index,a.region]:
        print(*[round(error(a,y,cols,regions),3) for cols in
                 [[],['near'],['aquatic'],['temp'],['temp','aquatic'],['temp','near']]])
    if y!='PAVE':
        for val in (9,97):
            total=a.total.copy()
            total.loc['B359']=val
            print('TAA candidate',val,'conditional standardized coefficient',
                round(np.linalg.lstsq(np.column_stack([z(a.temp),z(total)]),z(a[y]),rcond=None)[0][1],4))
print('Threshold sensitivity for held-out regions, temperature plus exposure')
for col in ['10','25','50','100','logkm','islands','alsoCaribouInuit']:
    if col.isdigit():a['exposure']=(a.km<=int(col)).astype(float)
    elif col=='logkm':a['exposure']=np.log1p(a.km)
    elif col=='islands':a['exposure']=((a.km<=25)|a.index.isin(['B95','B137'])).astype(float)
    else:a['exposure']=((a.km<=50)|a.index.isin(['B95','B137','B374'])).astype(float)
    print(col,*[round(error(a,y,['temp','exposure'],a.region),3) for y in ['STS','TTS','AVE','PAVE']])
print('region count tools',a.region.nunique())
for y in ['AVE','PAVE']:
    for k in ['near','aquatic','logkm']:
        a['logkm']=np.log1p(a.km)
        vals=[]
        for r in a.region.unique():
            b=a[a.region!=r]
            vals.append(np.linalg.lstsq(np.column_stack([np.ones(len(b)),b.temp,b[k]]),b[y],rcond=None)[0][2])
        print(y,k,'LO-region coefficient range',round(min(vals),3),round(max(vals),3))
print('Among groups with aquatic economy, within vs beyond 25 km')
describe(t[t.fish],['coast'])
print('Non-NW')
describe(t[~t.region.isin(['Western Canada','Northwestern U.S.A.'])],['coast'])

# Geographic common support only. Cities are not an ancient productivity measure.
towns=root/'towns.json'
assert sha256(towns.read_bytes()).hexdigest()=='fd3fa867a320cbd5c5b6bb5bc550afeec2939fb2cef688e508007282a55ac42f'
places=pd.DataFrame([f['properties'] for f in json.loads(towns.read_text())['features']])
places=places[places.pop_max>=1000000].copy()
places['sea']=distance(places[['longitude','latitude']])
places['nearest']=12742*np.arcsin(cKDTree(unit(t[['Longitude','Latitude']])).query(
    unit(places[['longitude','latitude']]))[0]/2)
print('Population cutoff, coast band, number, within 50, 100, 250km of any Binford coordinate')
for cutoff in [1e6,5e6]:
    for name,flag in [('near',places.sea<=25),('far',places.sea>25)]:
        sub=places[(places.pop_max>=cutoff)&flag]
        print(cutoff,name,len(sub),*[int((sub.nearest<=v).sum()) for v in (50,100,250)])
print(places[places.nameascii.isin(['Tokyo','Copenhagen','San Francisco','Shanghai','Cairo','Kolkata'])][['nameascii','sea','nearest']].round().to_string(index=False))

# Farasan Table 2. Report both mean and median site rates.
from xml.etree import ElementTree as ET
raw=(root/'far.xml').read_bytes()
assert sha256(raw).hexdigest()=='49c02fac93efca307dae7b053478313614e46f06c2a7327fa8ac983b4f44c0cc'
table=ET.fromstring(raw).findall('.//table-wrap')[1]
groups={}
for tr in table.findall('.//tr')[1:]:
    label,site,years,depth,rate=[''.join(c.itertext()).strip() for c in tr]
    if label: group=label
    value=1000*float(depth)/float(years.replace(',',''))
    assert abs(value-float(rate))<.005
    groups.setdefault(group,[]).append(value)
post,lower,peak=groups.values()
assert (len(post),len(lower),len(peak))==(5,3,7)
for label,values in [('post-shore',post),('shoreline',lower+peak),('peak/main',peak)]:
    print(label,len(values),'mean/median',round(np.mean(values),3),round(np.median(values),3))
