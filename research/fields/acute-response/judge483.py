"""PMCID PMC5451643 Table 1. Enumerate compatible paired forecasts within outcome strata."""
from fractions import Fraction as F
from itertools import product,combinations

repeat,other = 145,338
rows={'all':(145,338),'Manchester':(141,271),'ReACT':(140,259),
      'clinician':(107,121),'patient':(101,125),'none':(0,0)}
def joint(a,b,n):
    return range(max(0,a+b-n),min(a,b)+1)

for rule in ('Manchester','ReACT'):
    r,s=rows[rule]
    for label in ('clinician','patient'):
        a,b=rows[label]
        feasible=[(F(x,x+y)-F(r-x,r+s-x-y),x,y)
                  for x,y in product(joint(a,r,repeat),joint(b,s,other))]
        print(rule,label,len(feasible),min(feasible),max(feasible),
              [round(float(k(feasible)[0])*100,2) for k in (min,max)])
        assert min(feasible)[0]>0

# Distinguish within-rule information from incremental information over clinician.
for n,i in [(repeat,0),(other,1)]:
    a,b=rows['clinician'][i],rows['patient'][i]
    print('patient alone',n,min(b-x for x in joint(a,b,n)),max(b-x for x in joint(a,b,n)))

def loss(row,w):
    tp,fp=row
    return (repeat-tp)*w+fp

for (u,a),(v,b) in combinations(rows.items(),2):
    w=F(b[1]-a[1],b[0]-a[0])
    if w>=0 and loss(a,w)==min(loss(row,w) for row in rows.values()):
        print('tie',u,v,w,float(w))
