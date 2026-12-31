"""NG53 DC1 charge accounting and DC2 Table 3 continuity-score inversion."""
from scipy.stats import fisher_exact
from itertools import product
from fractions import Fraction as F
n,m=121,122
cost=124915+450+234*n
usual=320054+9000
assert (cost,usual,usual-cost)==(153679,329054,175375)
print('charge per person, difference',cost/n,usual/m,usual/m-cost/n)
for a,b in [(9,16),(1,18)]:
    print(a,b,'two-sided Fisher',fisher_exact([[a,n-a],[b,m-b]]).pvalue)

def histograms(n,mean,sd):
    # Exact rounded mean and sample SD in hundredths, inclusive tie boundaries.
    for t in range(3*n+1):
        if abs(200*t-2*mean*n)>n:continue
        for three,two in product(range(n+1),repeat=2):
            one=t-3*three-2*two
            zero=n-one-two-three
            if min(one,zero)<0:continue
            q=9*three+4*two+one
            if (2*sd-1)**2*n*(n-1)<=40000*(n*q-t*t)<=(2*sd+1)**2*n*(n-1):
                yield (zero,one,two,three)
arms=[list(histograms(*a)) for a in [(64,223,79),(71,162,119)]]
assert list(map(len,arms))==[5,10]
for h in arms:
    print('first and last histograms',h[0],h[-1])
for k in [1,2,3]:
    ds=[F(sum(a[k:]),64)-F(sum(b[k:]),71) for a,b in product(*arms)]
    print('at least',k,'intervals, difference pp',float(min(ds)*100),float(max(ds)*100))
# Same histogram, two possible orderings. At most one qualifying window
# can be last for a participant. Anyone with all three must qualify last.
for a,b in zip(arms,[64,71]):
    print('last only, lower and upper',min(h[3] for h in a),max(b-h[0] for h in a))
