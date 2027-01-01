"""Exact integer PHQ-9 moment screen, Metapsy 24.0.2 (ODC-By)."""
from urllib.request import urlopen
import io
import csv,hashlib

from fractions import Fraction as F
from math import ceil, floor
from collections import Counter
from pathlib import Path
url="https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/24.0.2/data.csv"
raw=urlopen(url,timeout=40).read()
assert hashlib.sha256(raw).hexdigest()=="4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d"
rows=list(csv.DictReader(io.StringIO(raw.decode()),delimiter=';'))
assert len(rows)==900 and sum(r["instrument"]=="phq-9" for r in rows)==95
precision=1
d=[r for r in rows if r['instrument']=='phq-9' and r['outcome_type']=='msd']
def parse(s):
 v=F(s.replace(',','.'))
 return v,F(1,2*10**max(precision,len(s.partition(',')[2])))
def candidates(n,a,b):
 m,h=parse(a);s,p=parse(b)
 lo=ceil((m-h)*n);hi=floor((m+h)*n)
 for u in sorted(range(lo,hi+1),key=lambda z:abs(z-m*n)):
  t=F(u*u,n)
  low=ceil(t+(n-1)*(s-p)**2);high=floor(t+(n-1)*(s+p)**2)
  if low%2!=u%2:low+=1
  if low<=high:yield u,low,high

# Feasible band for the sum of squares at fixed n and sum u.
# Minimum balances scores as evenly as possible, maximum fills 27s.
from functools import lru_cache
def mn(n,u):
    a,r=divmod(u,n)
    return a*a*n+(2*a+1)*r

def mx(u):
    a,r=divmod(u,27)
    return a*729+r*r

@lru_cache(maxsize=100000)
def build(n,u,v):
    if not 0<=u<=27*n or v<mn(n,u) or v>mx(u) or (v-u)%2:
        return None
    if v==mn(n,u):
        a,r=divmod(u,n)
        return (a,)*(n-r)+(a+1,)*r
    for x in range(min(u,27),u//n,-1):
        b=build(n-1,u-x,v-x*x)
        if b is not None:return (x,)+b
    return None

def extreme(r,i,q,high):
    n=int(r['n_arm'+i])
    k=n*q.numerator//q.denominator
    best=None
    for u,lo,hi in candidates(n,r['mean_arm'+i],r['sd_arm'+i]):
        rng=range(max(0,u-27*(n-k)),min(27*k,u)+1)
        for t in (reversed(rng) if high else rng):
            if best and (t-best[0])*(1 if high else -1)<=0:break
            a,b=mn(k,t),mn(n-k,u-t)
            if a+b>hi or mx(t)+mx(u-t)<lo:continue
            for v in range(max(a+b,lo),hi+1,2):
                for w in range(max(a,v-mx(u-t)),min(mx(t),v-b)+1,2):
                    x=build(k,t,w)
                    if x is None:continue
                    y=build(n-k,u-t,v-w)
                    if y is not None:break
                else:continue
                best=t,sorted(x+y)
                break
    return best[1] if best else None
def limits(z,q):
    k=len(z)*q.numerator//q.denominator
    return F(sum(z[:k]),k),F(sum(z[-k:]),k)

def check(z,r,i):
    n=len(z)
    assert n==int(r['n_arm'+i]) and 0<=min(z)<=max(z)<=27
    v=F(n*sum(t*t for t in z)-sum(z)**2,n*(n-1))
    m,h=parse(r['mean_arm'+i])
    s,p=parse(r['sd_arm'+i])
    assert abs(F(sum(z),n)-m)<=h and (s-p)**2<=v<=(s+p)**2

def hist(xs):
    return '['+','.join(f'({x},{v})' for x,v in Counter(xs).items())+']'

def arm(z,r,i):
    n=len(z)
    m,h=parse(r['mean_arm'+i])
    s,p=parse(r['sd_arm'+i])
    bounds=[100000*a for a in (m-h,m+h,s-p,s+p)]
    assert all(b>=0 and b.denominator==1 for b in bounds)
    parts=[z[:n//2],z[n//2:n-n//2],z[n-n//2:]]
    return '⟨'+','.join([str(n),*map(str,bounds),*map(hist,parts)])+'⟩'

certs=[]
def bounded(z,cap):
    # Reachable sums for k selected scores. Bit t is set if sum t occurs.
    n=len(z)
    k=n//2
    u=sum(z)
    v=n*sum(x*x for x in z)-u*u
    assert v>0
    bits=[1]+[0]*k
    for j,x in enumerate(z,1):
        for h in range(min(k,j),0,-1):
            bits[h]|=bits[h-1]<<x
    choices=[t for t in range(u+1) if bits[k]>>t&1 and
             100*(n*t-k*u)**2 <= cap**2*k*(n-k)*v]
    return (F(min(choices),k),F(max(choices),k)) if choices else None

def moment_gap(r,q):
    from math import sqrt
    intervals=[]
    for i in '12':
        n=int(r['n_arm'+i])
        k=int(q*n)
        m,h=parse(r['mean_arm'+i])
        s,p=parse(r['sd_arm'+i])
        offset=float(s+p)*sqrt((n-k)*(n-1)/(n*k))
        intervals.append((float(m-h)-offset,float(m+h)+offset))
    (a,b),(c,e)=intervals
    return max(c-b,a-e)

def audit(q):
    results=[]
    big=0
    caps=Counter()
    protected=0
    for j,r in enumerate(d):
        if not all(any(candidates(int(r['n_arm'+i]),r['mean_arm'+i],r['sd_arm'+i])) for i in '12'):
            results.append('excluded')
            continue
        high=F(r['mean_arm1'].replace(',','.'))<F(r['mean_arm2'].replace(',','.'))
        x=extreme(r,'1',q,high)
        y=extreme(r,'2',q,not high)
        assert x and y
        check(x,r,"1")
        check(y,r,"2")
        a,b=limits(x,q)
        c,e=limits(y,q)
        protected+=int(moment_gap(r,q)>1e-8)
        big+=int(c-b<=-2 and e-a>=2)
        if precision==1 and q==F(1,2) and c<b and e>a:
            for cap in (1,2,3,5,10):
                l,rng = bounded(x,cap),bounded(y,cap)
                if l and rng and l[0]<rng[1] and rng[0]<l[1]:
                    caps[cap]+=1
            certs.append(f"theorem row{j} : opposite {arm(x,r,'1')} {arm(y,r,'2')} = true := by decide +kernel")
        results.append('both' if c<b and e>a else 'one' if (high and b<=c) or (not high and e<=a) else 'unknown')
    print(precision,q,Counter(results),big,len({r['study'] for r,v in zip(d,results) if v=='both'}),flush=True)
    print("fixed sign by variance bound",protected,"witnesses by cap",sorted(caps.items()))
    return results

assert len(d)==89 and len({r['study'] for r in d})==82
for q in (F(1,2),F(1,4),F(3,4),F(9,10)):
    result=audit(q)
    assert 'unknown' not in result
assert len(certs)==66
base=Path(__file__).with_name("PHQHalf.lean").read_text()
Path("GeneratedPHQ.lean").write_text(base+"\nnamespace PHQ\n"+"\n".join(certs)+"\nend PHQ\n")
precision=2
audit(F(1,2))
