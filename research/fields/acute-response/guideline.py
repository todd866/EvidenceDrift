"""WHO Recommendation 11, combined intervention vs usual care. Cochrane 1.1/1.3/1.4."""
from contextlib import redirect_stdout
from io import StringIO
from math import erfc,sqrt

with redirect_stdout(StringIO()):
    from absence import pool,data

required={"Hees13","Schene06","Finnes17","Vlasveld13","Volker15"}
other={"Lerner12","Lerner15","Lerner20","Geraedts14","Kaldo18"}
sym={
"Hees13":(7.1,6.7,78,9.6,7.8,39),
"Schene06":(18.2,11.9,30,15.5,10.1,32),
"Finnes17":(6.71,4.13,24,7.21,5.66,29),
"Lerner12":(7.7,5.8,47,12.8,6.4,25),
"Lerner15":(7.1,6.1,190,10.6,5.6,190),
"Lerner20":(10.7,6.3,111,12,5.5,97),
"Vlasveld13":(7.7,5.8,34,5.9,7.7,40),
"Geraedts14":(13.8,9.7,60,16.2,10.7,65)}
work={
"Hees13":(33.1,15,78,34.7,19.8,39),
"Finnes17":(31,8.01,22,31.19,9.5,29),
"Kaldo18":(7.2,2.3,244,7.1,2.4,234),
"Lerner12":(26.5,23.5,47,40.1,22.1,25),
"Lerner20":(9.2,6,111,11.3,4.6,97)}

def show(rows):
    est,q,w=pool(rows.values())
    print(sum(r[2]+r[5] for r in rows.values()),*[round(x,4) for x in est],
          'Q',round(q,2),'required weight',round(sum(z for k,z in zip(rows,w) if k in required),2))
    return est
for name,rows,expected in [
    ('absence',data,(-.25,-.38,-.12)),('symptoms',sym,(-.25,-.49,-.01)),
    ('work',work,(-.19,-.43,.06))]:
    print(name)
    assert set(rows)<=required|other
    assert tuple(round(x,2) for x in show(rows))==expected
    a,b=[show({k:v for k,v in rows.items() if k in group}) for group in (required,other)]
    # Approximate independent-strata interaction, separate fitted heterogeneity.
    print("interaction p",erfc(abs(a[0]-b[0])*1.96/sqrt(2*((a[2]-a[0])**2+(b[2]-b[0])**2))))
for keys in [('Kaldo18',),('Kaldo18','Finnes17')]:
    print("reverse",keys)
    alt=work.copy()
    for key in keys:
        x,s,n,y,t,m=work[key]
        alt[key]=(-x,s,n,-y,t,m)
    show(alt)

from itertools import combinations
def gap(group,rows):
    def estimate(inside):
        return pool([v for k,v in rows.items() if (k in group)==inside])[0][0]
    return estimate(True)-estimate(False)
observed=gap(required,sym)
gaps=[gap(set(sub),sym) for sub in combinations(sym,4)]
print("absolute gap, descriptive partition rank",observed,sum(abs(v)>=abs(observed) for v in gaps),len(gaps))
print("leave-one-trial-out gaps")
for k in sym:
    reduced={i:v for i,v in sym.items() if i!=k}
    print(k,round(gap(required,reduced),4))
