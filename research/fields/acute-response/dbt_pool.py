"""NICE NG225 evidence review J, Figure 7. Unadjusted binary risks."""
from math import exp,log,sqrt
from itertools import product
rows=[(2,13,1,15),(3,14,8,14),(3,39,7,38),(33,72,41,65)]

def pool(data):
    # Inverse variance log RR at the published zero between-study variance.
    w=[1/(1/a-1/n+1/b-1/m) for a,n,b,m in data]
    t=sum(w)
    mu=sum(i*log(a*m/(n*b)) for i,(a,n,b,m) in zip(w,data))/t
    return [exp(mu+z/sqrt(t)) for z in (0,-1.96,1.96)],[i/t for i in w]

for label,data in [('all',rows),('enhanced only',rows[1:3]),('omit Norway',rows[:2]+rows[3:]),
                   ('omit US',rows[:3]),('US only',rows[3:])]:
    result,weights=pool(data)
    print(label,[round(x,4) for x in result], [round(x*100,1) for x in weights],
          'per 1000 at 14.2%',round(142*(1-result[0]),2))
assert [round(x,2) for x in pool(rows)[0]]==[.69,.51,.92]
assert round(100*pool(rows)[1][-1],1)==86.3

# Completions of the binary US row only. Ignore other time points.
diff=[]
for a,b in product(range(15),range(23)):
    diff.append((100*((33+a)/86-(41+b)/87),a,b))
print('range in points',min(diff),max(diff))
print('first reversal among active additions',min(a for d,a,b in diff if d>=0))
# Direction under the same hypothetical risk ratio vs odds ratio at lower risk.
p=.142
rr=33*65/(72*41)
odds=33*24/(39*41)
print('risks assuming constant RR or OR',p*rr,p*odds/(1-p+p*odds))
print('Norway follow-up care RR',8*33/(4*36),'episodes difference',5.5-14.8)
