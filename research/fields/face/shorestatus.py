"""Illustrative deterministic model. Three equal populations, no human data."""
from math import exp
from itertools import product

def select(p,s):
    return p*exp(s)/(1-p+p*exp(s))

def mix(p,m):
    a,b,c=p
    return (a+m*(b-a),b+m*(a+c-2*b),c+m*(b-c))

def history(access=1,m=.01,rate=.05,social=1,direct=0,feedback=0,scale=1):
    p=(.5,)*3
    norms=(0,)*3
    rows=[]
    for t in range(180):
        # Pressure to train at B depends optionally on local frequency.
        use=(1,access*(1+feedback*(.5-p[1])),0) if t<120 else (0,0,0)
        assert all(0<=x<=1 for x in use)
        norms=tuple(n+rate*(x-n) for n,x in zip(norms,use))
        exposure=tuple(1-.9*social*n for n in norms)
        s=tuple(scale*(.012*y-.006-direct*x) for x,y in zip(use,exposure))
        p=mix(tuple(select(v,g) for v,g in zip(p,s)),m)
        rows.append((p,use,exposure))
    return rows

def average(p,weight=1):
    a,b,c=p
    return (weight*(a+b)+c)/(2*weight+1)

def fit(target,weight,**kw):
    goal=average(target[-1][0],weight)
    lo,hi=0,.03
    for _ in range(42):
        cost=(hi+lo)/2
        trial=history(social=0,direct=cost,**kw)
        if average(trial[-1][0],weight)>goal:
            lo=cost
        else:
            hi=cost
    assert abs(average(trial[-1][0],weight)-goal)<1e-10
    return cost,trial

def error(a,b):
    return max(abs(x-y) for x,y in zip(a[0],b[0]))

def show(*nums):
    return ' '.join(f'{v:.7f}' for v in nums)

def run():
    print('social direct rate generation P_A P_B P_I exposure_A pooled shore5pct')
    for s,c,r in [(0,.0108,1),(1,0,1),(1,0,.05),(.5,.0054,.05),(0,0,1),(-.5,0,.05)]:
        rows=history(social=s,direct=c,rate=r)
        for t in (30,120,150,180):
            p,_,e=rows[t-1]
            print(s,c,r,t,show(*p,e[0],average(p),average(p,.05)))
    print('training access mix P_A P_B P_I at generation 120 in slow social case')
    for a,m in product((0,.5,1),(0,.01,.1)):
        print(a,m,show(*history(access=a,m=m)[119][0]))
    summary={}
    print('access mix adjustment feedback scale recovery fitted_cost max_local_final max_local_any peak_generation')
    for a,m,r,f,g,w in product((.5,1),(0,.01,.1),(.05,.2,1),(0,1),(.5,1,2),(.05,1)):
        if f and a==1:
            continue
        kw=dict(access=a,m=m,rate=r,feedback=f,scale=g)
        target=history(**kw)
        cost,trial=fit(target,w,**kw)
        diffs=[error(x,y) for x,y in zip(target,trial)]
        peak=diffs.index(max(diffs))+1 if max(diffs)>1e-10 else 0
        print(a,m,r,f,g,w,show(cost,diffs[-1],max(diffs)),peak)
        summary.setdefault(r,[]).append((diffs[-1],max(diffs)))
    print('adjustment n final_under_1pp also_peak_over_2pp largest_final largest_peak')
    for rate,values in summary.items():
        print(rate,len(values),sum(x<.01 for x,y in values),
              sum(x<.01 and y>.02 for x,y in values),
              show(max(x for x,y in values),max(y for x,y in values)))
if __name__=='__main__':
    run()
