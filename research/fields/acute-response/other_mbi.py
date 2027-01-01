"""Alkan et al. (2025), Figure S4. Exploratory reconstruction from rounded values."""
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from math import sqrt, log
from subprocess import check_output
from zipfile import ZipFile
from scipy.optimize import minimize_scalar
from scipy.stats import norm, t

# Values transcribed in order after visually inspecting the embedded TIFF.
url='https://ars.els-cdn.com/content/image/1-s2.0-S0165178125001210-mmc1.docx'
raw=check_output(["curl","-fsSL","--max-time","60",url])
assert sha256(raw).hexdigest()=='4925775773454603b1c2d327c9fa11043f7782035c3bb0bf84a1bf8f91012a9c'
with ZipFile(BytesIO(raw)) as z:
    assert sha256(z.read('word/media/image4.tif')).hexdigest()=='d87df1a541f102772520a0d0a73b0e323a444867fb539e4cf5aacaaef1c1885e'
rows=[(.005,.191),(.029,.273),(.259,.192),(.265,.312),(.095,.355),
      (.212,.284),(1.651,.215),(.133,.193),(.083,.202),(1.314,.254)]

def fit(data,method='DL'):
    df=len(data)-1
    def moments(tau2):
        w=[1/(s*s+tau2) for g,s in data]
        sw=sum(w)
        mu=sum(a*g for a,(g,s) in zip(w,data))/sw
        q=sum(a*(g-mu)**2 for a,(g,s) in zip(w,data))
        return mu,q,sw,sw-sum(a*a for a in w)/sw
    _,Q,_,c=moments(0)
    tau=max(0,(Q-df)/c)
    if method=='REML':
        def obj(v):
            _,q,sw,_=moments(v)
            return log(sw)+sum(log(s*s+v) for g,s in data)+q
        v=minimize_scalar(obj,bounds=(0,10),method='bounded').x
        tau=v if obj(v)<obj(0) else 0
    mu,q,sw,_=moments(tau)
    se=1/sqrt(sw)
    radius=norm.ppf(.975)*se
    # Modified Knapp-Hartung: do not shrink the model SE when q/df < 1.
    adj=se*sqrt(max(1,q/df))
    return tuple(float(x) for x in (mu,mu-radius,mu+radius,2*norm.sf(abs(mu)/se),
                                    Q,tau,2*t.sf(abs(mu)/adj,df)))

def leave(indices):
    return [v for i,v in enumerate(rows,1) if i not in indices]

def show(label,result):
    print(label,*(f'{x:.6f}' for x in result))

print('omitted rows, g, lo, hi, p, Q, tau squared, modified KH p')
for method in ('DL','REML'):
    for omit in [(),(7,),(10,),(7,10)]:
        show((method,omit),fit(leave(omit),method))
for size in (1,2):
    results={ids:fit(leave(ids)) for ids in combinations(range(1,11),size)}
    low=min(results,key=lambda ids:results[ids][0])
    print('omission size, total, p>=.05, lowest g, Q range',size,len(results),
          sum(v[3]>=.05 for v in results.values()),low,
          *(round(f(v[4] for v in results.values()),3) for f in (min,max)))
    if size==1:
        for k,v in results.items():show(k,v)
    else:
        assert low==(7,10)
assert [round(x,3) for x in fit(rows)[:4]]==[.410,.035,.784,.032]
assert round(fit(leave((10,)))[3],3)==.094
# Hypothetical change-score contrast standardized by post SD. Hold the
# printed SE fixed to isolate the effect estimate. This is not a refit of the trial.
def scenario(sd):
    return ((27.1-9.7)-(28.5-19.2))*(1-3/263)/sqrt((35*6.1**2+31*sd**2)/66)
for sd in [6.1,8.95*sqrt(21/31),9.0]:
    show(('scenario',round(sd,4),round(scenario(sd),5)),fit(rows[:-1]+[(scenario(sd),.254)]))

# Enclose the normal DL statistic over every independent half-unit
# rounding interval. Q = sum_{i<j} wi wj (yi-yj)^2 / sum wi.
from fractions import Fraction as F
def rounding(data):
    h=F(1,2000)
    pts=[(F(str(g)),F(str(s))) for g,s in data]
    def bounds(sign):
        w=[1/(s-sign*h)**2 for g,s in pts]
        opp=sum(1/(s+sign*h)**2 for g,s in pts)
        q=sum(w[i]*w[j]*max(0,abs(pts[i][0]-pts[j][0])+sign*2*h)**2
              for i,j in combinations(range(len(w)),2))/opp
        c=2*sum(x*y for x,y in combinations(w,2))/opp
        return q,c
    ql,cl=bounds(-1)
    qu,cu=bounds(1)
    lo=max(F(0),(ql-len(data)+1)/cu)
    hi=max(F(0),(qu-len(data)+1)/cl)
    # All rounded effects are positive. z = sum(w*g)/sqrt(sum w).
    def z2(sign):
        w=[1/((s-sign*h)**2+(lo if sign>0 else hi)) for g,s in pts]
        denom=sum(1/((s+sign*h)**2+(hi if sign>0 else lo)) for g,s in pts)
        return sum(a*(g+sign*h) for a,(g,s) in zip(w,pts))**2/denom
    return z2(-1),z2(1)
for omit in [(),(10,),(7,10)]:
    low,high=rounding(leave(omit))
    print('z enclosure',omit,round(sqrt(low),5),round(sqrt(high),5))
    assert (high<F('1.959')**2 if omit else low>F('1.961')**2)
