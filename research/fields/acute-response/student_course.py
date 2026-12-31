"""Aggregate consistency check. Inputs from PMC9575794, Tables 2 and 3.
Ordinary integer BDI-II totals, equal arm weighting for marginal means,
pooled residual covariance and complete repeated observations assumed.
"""
from math import sqrt
from itertools import product
n,m=34,33
a=[(40.15,4.24),(12.91,5.70),(12.38,4.51)]
b=[(41.97,4.92),(44.39,5.56),(44.79,4.95)]
def cell(n,mu,sd):
 s,=[j for j in range(63*n+1) if round(j/n,2)==mu]
 v=[q for q in range(s%2,n*63**2,2) if q>=s*s/n and round(sqrt((q-s*s/n)/(n-1)),2)==sd]
 return s/n,v
cells=[cell(k,*p) for k,g in [(n,a),(m,b)] for p in g]
x,y=[c[0] for c in cells[:3]],[c[0] for c in cells[3:]]
means=[(i+j)/2 for i,j in zip(x,y)]
contr=[i-j for i,j in zip(x,y)]
w=1/n+1/m

def ss(v):return sum((z-sum(v)/3)**2 for z in v)

p=[(0,1),(0,2),(1,2)]
Z=[]
for (i,j),se in zip(p,[.899,.770,.374]):
 cent=n*(x[i]-x[j])**2+m*(y[i]-y[j])**2
 parity=round(n*(x[i]-x[j])+m*(y[i]-y[j]))%2
 Z.append([s for s in range(parity,(n+m)*63**2+1,2) if s>=cent and round(sqrt((s-cent)/65*w/4),3)==se])
def check(q,z):
 # Trace in the two-dimensional contrast space equals sum of change variances / 3.
 # Use orthonormal contrasts (1,-1,0)/sqrt(2) and (1,1,-2)/sqrt(6).
 trace=sum(q)-sum(k*t*t for k,ts in [(n,x),(m,y)] for t in ts)
 v=[(s-n*(x[i]-x[j])**2-m*(y[i]-y[j])**2)/65 for s,(i,j) in zip(z,p)]
 e=sum(v)/3
 t=4*ss(means)/w/e
 f=ss(contr)/w/e
 g=(sum(contr)/3)**2*3/w/(trace/65-e)
 A,B,C=v
 u=A/2
 v2=e-u
 off=(B-C)/sqrt(12)
 df=e**2/(u*u+v2*v2+2*off*off)
 return t,f,g,df,df*65
allres=[(q,z,check(q,z)) for q in product(*(c[1] for c in cells)) for z in product(*Z)]
fit=[r for r in allres if [round(a,3) for a in r[2]]==[200.953,294.766,592.043,1.259,81.860]]


assert [round(means[i]-means[j],3) for i,j in p]==[12.406,12.473,.068]
assert round(sum(contr)/3,3)==-21.903
assert len(allres)==768 and len(fit)==5
def between(q,i):
    return 65*contr[i]**2/w/(q[i]+q[i+3]-n*x[i]**2-m*y[i]**2)
follow=[r for r in fit if round(between(r[0],2),3)==786.396]
print('aggregate candidates, omnibus fits, also follow-up',len(allres),len(fit),len(follow))
print('omnibus witness',follow[0])
print('post F across all candidate margins',sorted({round(between(q,1),3) for q,_,_ in allres}))
print('change sum-of-squares candidates',Z)
def minss(k,total):
    if not k: return 0 if total==0 else float('inf')
    a,b=divmod(total,k)
    return (k-b)*a*a+b*(a+1)**2
def lower(k,N,total,h):
    # k values >= h, N-k values <= h-1. Nearest integer split.
    s=max(k*h,total-(N-k)*(h-1))
    return minss(k,s)+minss(N-k,total-s)
for j in (1,2):
    ta=round(n*(x[0]-x[j]))
    tb=round(m*(y[0]-y[j]))
    budget=max(Z[j-1])
    for h in (1,5,10,15,20):
        pairs=[(i,k) for i in range(n+1) for k in range(m+1)
               if lower(i,n,ta,h)+lower(k,m,tb,h)<=budget]
        print('visit',j,'cut',h,'min treated',min(i for i,k in pairs),
              'max controls',max(k for i,k in pairs),'min gap',round(min(i/n-k/m for i,k in pairs),4))
        if h==10:
            assert max(34-i+k for i,k in pairs)==(13 if j==1 else 10)


# Exhaust all raw score differences, relaxing the common baseline constraint.
penalty=min((i-33)**2+(j-33)**2+2*(i-j)**2
            for i,j in product(range(-63,64),repeat=2) if min(i,j)<10)
budget=max(Z[0])+max(Z[1])+2*max(Z[2])-66*(926+944)+2*34*33**2
budget-=4*80+6*93-33*(4+9)
print('joint penalty, budget, minimum both',penalty,budget,n-budget//penalty)
assert (penalty,budget,n-budget//penalty)==(960,9424,25)
