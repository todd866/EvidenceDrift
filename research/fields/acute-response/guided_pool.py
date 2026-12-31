"""Reproduce Figure 3 with inverse variance DerSimonian-Laird and count GUIDED once."""
import sys, hashlib
from pathlib import Path
from math import sqrt,log,exp,erfc
from xml.etree import ElementTree as ET
from scipy.stats import t as student
if len(sys.argv)>1 and not sys.argv[1].startswith('--'):
    root=Path(sys.argv[1])
    def check(file,sha):
        b=(root/file).read_bytes()
        assert hashlib.sha256(b).hexdigest()==sha
        return b
    doc=ET.fromstring(check('PMC11289719.1.xml','458b0fa27c542f2d9d67dc56c6a0dd00630eccac4935723a31f1713415e3ff86'))
    check('pg3.jpg','ae651acd84c9451ebc657fc7d90d3acaf06e180bef012715aa50e8c6d6a57b97')
    check('guided.pdf','aaade3b6aea0da03504c7a7a498bf23a38b20648a11b9bd8e008b5b3c4bf05d4')
    assert [r[0].text.split()[0] for r in doc.iter('tr') if 'NCT02109939' in ''.join(r.itertext())]==['Forester','Thase']
# n1,n0,mean1,sd1,mean0,sd0,response1,response0,remission1,remission0
rows=dict(P=(146,150,43.3,28.2,45.99,30.02,58,72,35,46),
          F=(86,98,26.7,33.4,18.7,33.7,25,16,17,7),
          O=(826,842,26.6,32,23.7,29,216,176,121,95),
          T=(357,430,27.1,32.1,22.1,33.2,96,82,65,46),
          W=(211,97,23.8,34.9,17.8,35.5,53,21,35,9),
          G=(560,607,None,None,None,None,146,121,86,61))
def effect(k,j):
    n,m,x,s,y,t,*z=rows[k]
    if j==0:return x-y,s*s/n+t*t/m
    a,b=z[2*j-2:2*j]
    return log(a*m/(b*n)),1/a+1/b-1/n-1/m
def pool(keys,j):
    d,v=zip(*(effect(k,j) for k in keys))
    w=[1/a for a in v]
    avg=lambda weights:sum(x*y for x,y in zip(weights,d))/sum(weights)
    mu=avg(w)
    q=sum(x*(y-mu)**2 for x,y in zip(w,d))
    tau=max(0,(q-len(w)+1)/(sum(w)-sum(x*x for x in w)/sum(w)))
    w=[1/(a+tau) for a in v]
    est,se=avg(w),sqrt(1/sum(w))
    trans=exp if j else float
    df=len(w)-1
    scale=sum(a*(b-est)**2 for a,b in zip(w,d))/df
    half=student.ppf(.975,df)*se*sqrt(max(1.,scale))
    return [trans(x) for x in (est,est-1.96*se,est+1.96*se)]+[erfc(abs(est/se)/sqrt(2)),trans(est-half),trans(est+half)]
for j in range(3):
    for keys in ['PFOTW','OW','FOW','POW','POGW','OGW'] + ['PFOTW'.replace(k,'') for k in 'PFOTW']:
        if not j and 'G' in keys:continue
        result=pool(keys,j)
        print(j,keys,*(round(x,5) for x in result))

        if keys in ('PFOTW','PFOW','OW'):
            null=1 if j else 0
            assert result[4] <= null <= result[5]
            assert (result[1]>null) == (keys=='OW' or (keys=='PFOTW' and j==0))
        if keys=='FOTW' and not j: assert round(result[3],4)==.0008
        if keys=='PFOTW':
            expected=[(3.29,.60,5.98,.02),(1.20,.96,1.51,.11),(1.41,.99,2.,.06)][j]
            assert all(abs(x-y)<.0051 for x,y in zip(result,expected))
years=dict(P=2020,F=2020,O=2022,T=2019,W=2022)
assert ''.join(k for k,y in years.items() if y>=2020)=='PFOW'
assert ''.join(k for k,y in years.items() if y>2020)=='OW'
if '--live' in sys.argv:
    import json,subprocess
    for key,doi in zip(years,['10.1002/da.23029','10.1016/j.jagp.2020.05.005','10.1001/jama.2022.9805','10.4088/JCP.19m12910','10.1038/s41398-022-01847-8']):
        r=json.loads(subprocess.check_output(['curl','-fsSL','https://api.crossref.org/works/'+doi]))['message']
        assert r['published']['date-parts'][0][0]==years[key]
