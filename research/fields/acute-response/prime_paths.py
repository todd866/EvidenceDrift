"""Construct aggregate-compatible counterexamples, not recovered trial records."""
import hashlib, subprocess, sys, re
from fractions import Fraction as F
from pathlib import Path

p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7e0d0b894c8aa45381947d7bda6837e996d2966dafa9ea2cbc637fb64cd67f9c'
text=' '.join(subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode().split())
N=(966,978)
visits=[(913,906),(826,842),(796,821),(753,775),(754,787)]
rem=[(86,72),(121,95),(131,92),(119,105),(130,126)]
resp=[(158,149),(216,176),(239,195),(214,204),(242,216)]
for n in N: assert f'{n} Randomized to receive' in text
for j,w in enumerate([4,8,12,18,24]):
    for n in visits[j]: assert f'{n} Completed assessments' in text
    for a,b in [rem[j],resp[j]]:
        assert re.search(rf'{w} wk {a} \([\d.]+\) {b} \(',text)

def take(pool,k):
    assert 0<=k<=len(pool)
    return set(sorted(pool)[:k])

def first(history,n):
    return tuple(next((j for j,v in enumerate(history) if i in v),None) for i in range(n))

def witness(arm,k,paired=False):
    n=N[arm]
    attend=[set(range(v[arm])) for v in visits]
    # Synthetic first events. The post hoc paper does not supply these counts.
    r=[]; ever=set()
    for j,fresh in enumerate([rem[0][arm],80,65,30]):
        s=take(attend[j]-ever,fresh)|take(ever,rem[j][arm]-fresh)
        r.append(s)
        ever |= s
    late=rem[3][arm]
    new=take(attend[4]-ever,rem[4][arm]-late)
    r.append(new | take(r[3],k) | take(ever-r[3],late-k))
    # Everyone who changes late response status already responded earlier.
    b=[s | take(attend[j]-s,resp[j][arm]-len(s)) for j,s in enumerate(r[:4])]
    pool=r[4]
    if paired:
        assert 0 <= k <= 80
        pool=new | take(r[3],80) | take(ever-r[3],late)
    b.append(pool | take((set.union(*b)&attend[4])-pool,resp[4][arm]-len(pool)))
    assert all(s<=q<=v for s,q,v in zip(r,b,attend))
    assert [len(s) for s in r]==[x[arm] for x in rem]
    assert [len(s) for s in b]==[x[arm] for x in resp]
    assert len(r[3]&r[4])==k
    if paired: return first(r,n),b,r[:4],attend
    return first(r,n),first(b,n)

for arm in (0,1):
    assert witness(arm,0,True)==witness(arm,80,True)
    assert witness(arm,65,True)==witness(arm,70,True)
    reference=witness(arm,0)
    for k in range(1,rem[3][arm]+1): assert witness(arm,k)==reference
    print(arm,'all counts feasible',0,rem[3][arm])
print('percentage points per randomised arm',-10500/978,11900/966)

totals = [sum(v[i] for v in rem) for i in (0,1)]
missing = [5*N[i]-sum(v[i] for v in visits) for i in (0,1)]
assert totals == [587,490]
gap = F(totals[0],N[0])-F(totals[1],N[1])
tip = next(x for x in range(missing[1]+1) if F(x,N[1]) >= gap)
assert tip == 105
print('additional documented positive visits per 100',float(100*gap))
print('unobserved slots',missing,'one-arm tipping count',tip)
print('relative retention threshold',float(F(105*966,119*978)))
for g,u in [(70,65),(65,70)]:
    print(g,u,'percentage points',100*(g/N[0]-u/N[1]))
