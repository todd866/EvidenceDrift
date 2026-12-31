"""Check all available multi-arm differences from the paired registry cohort."""
import contextlib, io, csv
from collections import Counter
with contextlib.redirect_stdout(io.StringIO()) as out:
    import sds_registry as base
with open("sds_registry.tsv") as f:
    assert f.read().splitlines()==out.getvalue().splitlines()
from decimal import Decimal as D
from itertools import combinations
def unit(x):return D(1).scaleb(x.as_tuple().exponent)
def fit(x,y,v):return 2*abs(abs(x-y)-abs(v))<=unit(x)+unit(y)+unit(v)
def audit(o):
 vals={x["groupId"]:D(x["value"]) for x in o['classes'][-1]['categories'][0]['measurements']}
 for a in o.get('analyses',[]):
    if not a.get('paramValue') or len(a['groupIds'])!=2:continue
    v=D(a['paramValue'])
    u,w=a['groupIds']
    hits=[(i,j) for i,j in combinations(vals,2) if fit(vals[i],vals[j],v)]
    yield (fit(vals[u],vals[w],v),len(hits)),(u,w,v,hits)

# Page 35, then page 86, in hundredths. Keep endpoint order as printed.
table=[(148,-256,-39),(-30,-163,-104),(-23,-52,-7),(-42,-6,-78),
       (16,25,56),(34,66,1),(35,69,1)]
appendix=[(-148,-256,-39),(-30,-163,-104),(-23,-52,-7),(-42,-6,-78)]
def check(os):
    refs=[os[i]['analyses'][j] for i,j in [(0,0),(0,1),(1,0),(1,1),(8,0),(8,2),(8,4)]]
    ref=[tuple(D(a[k])*100 for k in ('paramValue','ciLowerLimit','ciUpperLimit')) for a in refs]
    assert all(l<=x<=h for x,l,h in ref)
    for page,rows in [(35,table),(86,appendix)]:
        for j,((x,l,h),r) in enumerate(zip(rows,ref)):
            assert tuple(map(abs,(x,l,h)))==tuple(map(abs,r))
            print(page,j,'same' if (x,l,h)==r else 'reversed signs' if (-x,-l,-h)==r else 'mixed',
                  'zero inclusion changed', (min(l,h)<=0<=max(l,h))!=(r[1]<=0<=r[2]))
cohort={r['nct'] for r in csv.DictReader(io.StringIO(out.getvalue()),delimiter='\t')}
cnt=Counter()
studies=multi=0
for t in base.result['studies']:
    n=t['protocolSection']['identificationModule']['nctId']
    if n not in cohort:continue
    cohort.remove(n)
    os=t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    if n=='NCT01727726':check(os)
    m=base.first(os,r'montgomery|madrs')
    s=base.first(os,r'sheehan disability|\bSDS\b')
    if len(m['groups'])<3:continue
    multi+=1
    rows=list(audit(m))+list(audit(s))
    studies+=bool(rows)
    for k,detail in rows:
        cnt[k]+=1
        if not k[0]:print(n,detail)
assert not cohort
print(multi,studies,cnt)
