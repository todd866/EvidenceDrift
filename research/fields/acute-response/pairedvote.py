"""Exact integer witnesses for Tables 4 and 5 of Erdmann et al."""
import itertools,hashlib,xml.etree.ElementTree as E
from urllib.request import urlopen
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.stats import binomtest
raw=urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC7312501.1/PMC7312501.1.xml',timeout=30).read()
assert hashlib.sha256(raw).hexdigest()=='acf484fb723e093c7c860c5303f15023cf93e7504741c37e4caf1f57142835d3'
def table(k):
    return [[''.join(c.itertext()) for c in r] for r in E.fromstring(raw).findall('.//table-wrap')[k-1].findall('.//tr')]
a,b=table(4),table(5)
idx=[a[0].index(v) for v in ['-125b','-145','-183','-221','-96','-126','VUC']]
assert [''.join(x.split()).split('pos.')[0][-3:] for x in b[0][1:]]==['4-6','3-4','4-7','3-5']
patterns=np.array(list(itertools.product([0,1],repeat=7)))
four=patterns[:,:4].sum(1)
six=patterns[:,:6].sum(1)
v=patterns[:,6]
panel=(four+v>=3).astype(int)
A=np.vstack([np.ones(len(v),int),patterns.T,six>=4,four>=3,six+v>=4,panel])
def bounds(n,j):
    rates=np.array([float(a[j][i]) for i in idx]+list(map(float,b[j][1:])))
    hits=np.rint(n*rates).astype(int)
    assert max(abs(hits/n-rates))<.00051
    totals=np.r_[n,hits if j==1 else n-hits]
    print('positive totals',totals)
    added=panel*(1-v)
    lost=v*(1-panel)
    def fit(c):
        result=milp(c,integrality=1,bounds=Bounds(0,n),constraints=LinearConstraint(A,totals,totals),
                    options={'mip_rel_gap':0.0,'time_limit':12})
        assert result.success,result.message
        z=np.rint(result.x).astype(int)
        assert np.all(z>=0) and np.array_equal(A@z,totals)
        return z
    extrema=[]
    for sign in (1,-1):
        z=fit(sign*added)
        x,y=int(added@z),int(lost@z)
        extrema.append((x,y))
        print('added, lost',x,y,binomtest(x,x+y).pvalue)
        print('witness',[(i,int(m)) for i,m in enumerate(z) if m])
    assert extrema==([(8,0),(24,16)] if j==1 else [(2,0),(2,0)])
bounds(104,1)
bounds(46,2)
