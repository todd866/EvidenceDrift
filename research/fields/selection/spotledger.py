"""Primary table sensitivity analysis for USPSTF Figure 4."""
from math import exp,log
from spotendpoint import data, count, pool

assert len(data)==12
assert [i for i,(a,n,c,m,o,l,u) in enumerate(data)
        if round(exp(count(a,n,c,m)[0]),2)!=o] == [10]
assert data[6][:4]==(11,225,10,264) and data[10][:4]==(18,48,21,53)
assert round(exp(count(11,255,10,264)[0]),2)==1.15
assert round(exp(count(18,53,21,48)[0]),2)==.66
for mode in ['printed','counts']:
    rows=[(log(o),(log(u/l)/3.92)**2) if mode=='printed' else count(a,n,c,m)
          for a,n,c,m,o,l,u in data]
    rows[6]=count(11,255,10,264)
    rows[10]=((log(.77),(log(2.01/.29)/3.92)**2) if mode=='printed'
              else count(18,53,21,48))
    for omit in [[],[1],[1,7]]:
        est=pool([r for i,r in enumerate(rows) if i not in omit])
        print('reconciled',mode,omit,est[:3])
        assert est[1]<1<est[2]
