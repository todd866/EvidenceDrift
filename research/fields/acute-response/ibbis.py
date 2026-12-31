"""IBBIS depression/anxiety, 24 months. Crude proportions, no survival inference."""
import json
from math import sqrt
from urllib.request import urlopen

with urlopen("https://clinicaltrials.gov/api/v2/studies/NCT02872051",timeout=30) as s:
    p=json.load(s)["protocolSection"]
sec=p["outcomesModule"]["secondaryOutcomes"]
rec,=[r for r in sec if r["measure"]=="Recurrent Sickness Absence"]
assert rec["timeFrame"]=="24 months" and "more than 8 weeks" in rec["description"]
print(rec)
# Table 1, Reccurring Sick Leave. Study analysis set, returned, re-absent >=4 weeks.
arms={"usual":(203,149,26),"mental":(200,136,32),"integrated":(206,160,41)}
assert tuple(map(sum,zip(*arms.values()))) == (609,445,99)
def wilson(x,n):
    z=1.959963984540054
    p=x/n
    delta=z*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [(p+z*z/(2*n)+sign*delta)/(1+z*z/n) for sign in (-1,1)]

def contrast(a,b):
    n,x=a
    m,y=b
    d=x/n-y/m
    l,u=wilson(x,n)
    v,w=wilson(y,m)
    return tuple(round(t*100,3) for t in (d,d-sqrt((x/n-l)**2+(w-y/m)**2),
                                          d+sqrt((u-x/n)**2+(y/m-v)**2)))
def endpoints(arm):
    n,r,s=arms[arm]
    return (n,r),(n,r-s)
for name in arms:
    print(name,[(x,n,round(100*x/n,2)) for n,x in endpoints(name)])
for other in ("usual","mental"):
    print(other,[contrast(a,b) for a,b in zip(endpoints("integrated"),endpoints(other))])
    n,r,s=arms["integrated"]
    m,t,u=arms[other]
    # If the observation window and definitions otherwise coincide, a >8 week
    # episode is a subset of >=4 week episodes. Durations are unreported.
    ds=[100*((r-i)/n-(t-j)/m) for i in range(s+1) for j in range(u+1)]
    print("long recurrence sensitivity",len(ds),min(ds),max(ds))
    assert min(ds)<0<max(ds)
