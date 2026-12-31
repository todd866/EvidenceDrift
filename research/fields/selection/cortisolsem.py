from math import sqrt
from statistics import NormalDist

fig = [(0.51,.34,.67),(-.25,-.64,.13),(.89,.14,1.64),(.49,.12,.87),(.34,-.29,.97),(-.35,-.98,.27),(1.47,.40,2.55)]

def inder(convert, healthy):
    a,b = 7,11 if healthy else 38
    va,vb = 90**2,(37 if healthy else 27)**2
    if convert:
        va *= a
        vb *= b
    d = (331-(239 if healthy else 243))/sqrt(((a-1)*va+(b-1)*vb)/(a+b-2))
    return d,1/a+1/b+d*d/(2*(a+b-2))

def pool(rows):
    w = [1/v for y,v in rows]
    mu = sum(y*t for (y,v),t in zip(rows,w))/sum(w)
    q = sum(t*(y-mu)**2 for (y,v),t in zip(rows,w))
    tau = max(0,(q-len(w)+1)/(sum(w)-sum(t*t for t in w)/sum(w)))
    r = [1/(v+tau) for y,v in rows]
    m = sum(y*t for (y,v),t in zip(rows,r))/sum(r)
    se = sqrt(1/sum(r))
    return m,m-1.96*se,m+1.96*se,2*NormalDist().cdf(-abs(m/se)),tau,[round(t*100/sum(r),2) for t in r]
dep = [(-.80,-1.24,-.36),(.29,-.09,.66),(.54,.37,.70),(.17,-.23,.57),
       (-.22,-.56,.11),(-.43,-.82,-.04),(-.41,-.77,-.06),
       (.12,-.09,.33),(1.06,.51,1.62),(-.12,-.42,.18),(.40,-.27,1.07),
       (-.01,-.37,.35),(-.21,-.83,.41),(2.10,1.18,3.02)]

def recover(data):
    return [(y,((u-l)/3.92)**2) for y,l,u in data]

for healthy,data in [(True,fig),(False,dep)]:
    print('Healthy controls' if healthy else 'Depressed controls')
    rows = recover(data)
    print('plot',pool(rows))
    for c in [False, True]:
        y,v = inder(c,healthy)
        print('Inder',y,y-1.96*sqrt(v),y+1.96*sqrt(v))
        print('replaced',pool(rows[:-1]+[(y,v)]))
    print('removed',pool(rows[:-1]))

# Bound |Z| allowing rounding of all six other printed estimates and CI ends.
# The source study's means and SEMs are fixed at their printed values.
from itertools import combinations, product

def bound():
    boxes = [(y-.005,y+.005,((u-l-.01)/3.92)**2,((u-l+.01)/3.92)**2)
             for y,l,u in fig[:-1]]
    d,v = inder(True,True)
    boxes.append((d,d,v,v))
    # Pairwise form of DerSimonian-Laird:
    # tau^2 = max(0, [sum_ij w_i w_j (y_i-y_j)^2 - df sum w_i] / [2 sum_ij w_i w_j])
    # At fixed effects, numerator and denominator are separately affine
    # in each weight. A positive denominator puts extrema at vertices.
    # Enclose each squared difference at each vertex independently.
    limits = []
    for w in product(*[(1/e,1/c) for a,b,c,e in boxes]):
        low = high = -6*sum(w)
        denom = 0
        for i,j in combinations(range(len(w)),2):
            a,b = boxes[i][:2]
            f,g = boxes[j][:2]
            low += max(0,a-g,f-b)**2*w[i]*w[j]
            high += max(abs(a-g),abs(f-b))**2*w[i]*w[j]
            denom += 2*w[i]*w[j]
        limits.append((max(0,low/denom),max(0,high/denom)))
    left = min(l for l,r in limits)
    right = max(r for l,r in limits)
    peak = 0
    for i in range(1000):
        t = left+(right-left)*i/1000
        s = left+(right-left)*(i+1)/1000
        denom = sqrt(sum(1/(e+s) for a,b,c,e in boxes))
        lo = sum(min(a/(c+t),a/(e+s)) for a,b,c,e in boxes)
        hi = sum(max(b/(c+t),b/(e+s)) for a,b,c,e in boxes)
        peak = max(peak,abs(lo)/denom,abs(hi)/denom)
    print('tau^2 bounds and upper bound on absolute Z',left,right,peak)
    assert peak < 1.96

bound()

for data,healthy in [(fig,True),(dep,False)]:
    y,v = inder(False,healthy)
    assert tuple(round(x,2) for x in [y,y-1.96*sqrt(v),y+1.96*sqrt(v)]) == data[-1]
    base = recover(data)
    adjusted = pool(base[:-1]+[inder(True,healthy)])
    assert adjusted[1] < 0 < adjusted[2]
    if healthy:
        assert pool(base)[1] > 0
        assert max(abs(a-b) for a,b in zip(pool(base)[-1],
            [21.19,17.45,10.91,17.64,12.81,12.92,7.08])) < .04
