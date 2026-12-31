"""Smit Tables 1–3 from MetaPsy 23.0.3 using random effects and t-based HK intervals."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from math import sqrt
with redirect_stdout(StringIO()):
    from peer_clock import rows, value

def ids(category, disorder=None):
    return [i for i,r in rows.items() if r['outcome_category'].startswith(category)
            and (disorder is None or r['disorder']==disorder)]

def fit(indices, method="REML", override=None, critical=None):
    # two-sided .975 Student t quantiles by k (df=k-1)
    k=len(indices)
    critical=critical if critical is not None else {6:2.570582,7:2.446912,12:2.200985,13:2.178813,14:2.160369,15:2.144787,
              16:2.131450,17:2.119905,18:2.109816,19:2.100922,20:2.093024,
              21:2.085963,22:2.079614,23:2.073873,24:2.068658,25:2.063899}[k]
    y,v=zip(*[(override or {}).get(i,(value(rows[i],'.g'),value(rows[i],'.g_se')**2)) for i in indices])
    def model(tau2):
        w=[1/(a+tau2) for a in v]
        mu=sum(a*b for a,b in zip(w,y))/sum(w)
        q=sum(a*(b-mu)**2 for a,b in zip(w,y))
        c=sum(w)-sum(a*a for a in w)/sum(w)
        score=sum(a*a*(b-mu)**2 for a,b in zip(w,y))-c if method=='REML' else q-k+1
        return mu,q,sum(w),c,score
    _,q0,_,c0,score=model(0)
    lo,hi=0.,2.
    if method=='DL':
        lo=max(0,(q0-k+1)/c0)
    elif score>0:
        assert model(hi)[-1]<0
        for _ in range(48):
            mid=(lo+hi)/2
            if model(mid)[-1]>0:lo=mid
            else:hi=mid
    mu,q,sw,_,_=model(lo)
    h=critical*sqrt(q/((k-1)*sw))
    return mu,mu-h,mu+h,100*max(0,1-(k-1)/q0)

def display(keys,method='REML',override=None):
    return tuple(round(x,4) for x in fit(keys,method,override))
for cat in 'CPF':
    for d in [None,'SMI','depression']:
        a=ids(cat,d)
        if len(a)<6:continue
        print(cat,d,len(a),a,display(a),display(a,'DL'),display(a,'PM'))
for i in (59,60):
    a=[k for k in ids('F' if i==59 else 'P') if k!=i]
    print('omit',i,display(a),display(a,'DL'))

# Independent transcription from the original supplement, Figure K2.
k2 = [
(.11,-.22,.45),(.16,-.22,.54),(.07,-.11,.25),(.21,-.27,.69),(0,-.37,.37),
(.20,-.38,.77),(.37,.06,.68),(.61,0,1.23),(.09,-.07,.25),(-.24,-1.01,.52),
(.19,-.17,.54),(0,-.21,.21),(.21,-.08,.50),(-.43,-.98,.12),(.02,-.32,.36),
(.14,-.35,.63),(-.11,-.64,.41),(.35,-.29,.99),(-.20,-.55,.14),(-.24,-.72,.24),
(-.28,-.75,.18),(.82,.41,1.23),(-.34,-.90,.22),(-.20,-.60,.20),(.13,-.13,.38)]
assert len(ids('F'))==len(k2)
for i,triple in zip(ids('F'),k2):
    g,se=value(rows[i],'.g'),value(rows[i],'.g_se')
    got=tuple(round(g+c*se,2) for c in (0,-1.959964,1.959964))
    assert got==triple, (i,got,triple)
def printed(result):
    return tuple(round(x,2) for x in result[:3])+(round(result[3]),)
target=(.18,.10,.26,0)
assert printed(fit(ids('C','SMI')))==target
assert printed(fit(ids('F')))==(.08,-.02,.18,36)
assert printed(fit(ids('P')))==(.15,.04,.27,43)
assert printed(fit(ids('C')))==(.19,.11,.27,10)
assert printed(fit(ids('F','depression')))==(.02,-.34,.37,47)
labels={rows[i]['study'] for i in ids('C','SMI')}
matched=[i for i in ids('F') if rows[i]['study'] in labels]
print('functional rows from cited labels',matched,display(matched))
for method in ('REML','DL','PM'):
    results=[fit(a,method) for a in combinations(ids('F','SMI'),14)]
    low=[r for r in results if round(r[3])==0]
    print(method,len(results),'target',sum(printed(r)==target for r in results),
          'mean .18',sum(round(r[0],2)==.18 for r in results),
          'max',max(r[0] for r in results),'I2 ~0',len(low),max(r[0] for r in low))

# Exact decimal certificate independent of the choice of tau^2 >= 0.
# Multiply sum (g_i - .175)/(v_i+t) by ALL 18 positive denominators.
# Each row contributes a polynomial, including factors from omitted rows.
from fractions import Fraction as F
def exact(i,key):
    return F(rows[i][key].replace(',','.'))
smi=ids('F','SMI')
assert len(smi)==18 and len(matched)==13
assert {rows[i]['study'] for i in ids('C','SMI')}-{rows[i]['study'] for i in matched}=={'Russinova, 2014'}
polys=[]
for i in smi:
    p=[exact(i,'.g')-F(175,1000)]
    for j in smi:
        if j==i:continue
        v=exact(j,'.g_se')**2
        assert v>0
        p=[a*v+b for a,b in zip(p+[0],[0]+p)]
    assert len(p)==18
    polys.append(p)
for degree,col in enumerate(zip(*polys)):
    cut=sorted(col)[-14]
    upper=14*cut+sum(max(F(0),a-cut) for a in col)
    assert upper==sum(sorted(col)[-14:])<0,degree
print('All 18 coefficient upper bounds strictly negative, exact decimal arithmetic.')
# Four-month interview n, holding row effect fixed and adjusting its variance.
for cat,i in [('C',29),('P',31)]:
    g=value(rows[i],'.g')
    var=1/173+1/171+g*g/(2*344)
    print('interview n',cat,display(ids(cat),override={i:(g,var)}))
# Alternative interpretation of Salzer dispersion for scale only.
# Original Table 2 labels SD. Do not treat this scenario as a correction.
for cat,i in [('F',59),('P',60)]:
    r=rows[i]
    a,s,n,b,t,m=[value(r,x) for x in ('mean_arm1','sd_arm1','n_arm1','mean_arm2','sd_arm2','n_arm2')]
    df=n+m-2
    g=(a-b)/sqrt(((n-1)*n*s*s+(m-1)*m*t*t)/df)*(1-3/(4*df-1))
    print('dispersion scenario',cat,display(ids(cat),override={i:(g,1/n+1/m+g*g/(2*(n+m)))}))
