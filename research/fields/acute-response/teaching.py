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


import rdata
import numpy as np
from scipy.stats import norm, fisher_exact
from urllib.request import urlopen

def dataset(pkg,pin,file,digest):
    link=f'https://raw.githubusercontent.com/cran/{pkg}/{pin}/data/{file}.rda'
    data=urlopen(link,timeout=40).read()
    assert sha256(data).hexdigest()==digest
    return rdata.read_rda(BytesIO(data))[file]

frag=dataset('fragility','fccf6b84ce14428ed351cba4f0e297344aadff1c','dat.ad','616eb5fb551d56fa2c743977cf352dfcbf2907ff39397968f934b08758f1a839')
rank=dataset('mtrank','7adaae1a5fafa117b4ad60f7baf7eed767edefaf','antidepressants','63113a06752dbc1b51b01032d8dcbcca228c88347e61393ae308cbd2c1562c19')
book=dataset('metabook','9097885d89c1b0d3d50ede8642670eef651cfe92','Hamza2021','5e15b91962ea638515c4ce96560a96badfe3ae504406a4196d7949819a966b0f')
dose=dataset('netdose','49cac79e644a8f04e5eb45d1b547e3b0ac3c6d2d','antidepressants','abe7d71968d950b7b683cbe7aee18966559db88c60f1513b5da75491882e53b8')

source=[]
for g in groups.values():
    ids=sorted(sum(g.values(),[]))
    if len(ids)==2 and all(type(rows[i][k]) in (int,float) for i in ids for k in (3,11)):
        source.append((ids[0],[rows[i][k] for i in ids for k in (11,3)]))
assert len(source)==347 and frag[['e0','n0','e1','n1']].values.tolist()==[v for i,v in source]
assert [source[j-1][0] for j in (12,14,181,184)]==[41,54,620,640]
for j,dup in enumerate(frag.duplicated(keep=False),1):
    if dup:print('equal totals',j,source[j-1][0],rows[source[j-1][0]][0])

def tests(v):
    x,n,y,m=v
    t=np.array([[x,n-x],[y,m-y]],float)
    assert np.all(t==np.floor(t)) and np.min(t)>=0
    exact=fisher_exact(t.astype(int)).pvalue
    if t.min()==0:t+=.5
    a,b,c,d=t.flatten()
    wald=2*norm.sf(abs(np.log(a*d/b/c))/np.sqrt((1/t).sum()))
    return exact,wald
print('trial',tests(source[11][1]))
for skip in [[],[54,620],[54,640]]:
    p=np.array([tests(v) for i,v in source if i not in skip])
    print('omit',skip,len(p),'counts by Fisher, Wald', (p<.05).sum(axis=0),
          'discordant',((p[:,0]<.05)!=(p[:,1]<.05)).sum())

def fingerprint(i):
    return sorted((rows[j][2].lower(),rows[j][3],rows[j][4]) for j in [i,i+1])
def hits(df,cols):
    result={}
    for key,g in df.groupby(cols[0]):
        sig=sorted((str(s).lower(),n,r) for s,n,r in g[cols[1:]].values)
        for i in [41,54,620,640]:
            if sig==fingerprint(i):result.setdefault(i,[]).append(int(key))
    print(len(df),df[cols[0]].nunique(),result)
    return result
assert hits(rank,['studyid','drug_name','ntotal','responders'])=={620:[272],640:[279]}
assert hits(book,['id','drug','total','resp'])=={620:[291],640:[298]}
assert hits(dose,['studyid','drug','n','r'])=={620:[291],640:[298]}
def arms(df,cols):
    return sorted((i,str(s).lower(),n,r) for i,s,n,r in df[cols].values)
x=arms(book,['id','drug','total','resp'])
y=arms(dose,['studyid','drug','n','r'])
assert x==y and len(x)==457
for i in [291,298]:
    print(book.loc[book.id==i,['drug','dose','year','rob']].to_string(index=False))
