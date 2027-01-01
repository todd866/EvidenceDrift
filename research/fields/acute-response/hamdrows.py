"""Chai Figure 4. Reference, means, SDs, sample sizes and published SMD."""
from math import sqrt
from pathlib import Path
from itertools import combinations
import sys
import xml.etree.ElementTree as ET
from urllib.request import urlopen

rows = [
(34,-21,9.35,77,-1.4,6.9,51,-2.30),
(35,-4.8,5.61,20,-1.82,5.95,20,-.51),
(38,-9.27,1.14,12,-5.18,1.62,12,-2.82),
(50,-12,3.65,31,-7.69,3.17,15,-1.21),
(41,-12.8,6.16,15,-5.3,5.52,15,-1.25),
(32,-24.3,5.8,13,-25.7,3.4,14,.29),
(44,-1.86,3.53,33,-1.54,3.4,34,-.09),
(16,-18.3,5.08,50,-11.4,5.72,50,-1.27),
(49,-14.8,4.65,32,-10.6,4.94,32,-.86),
(17,-13.01,2.5,33,-7.48,2.31,33,-2.27),
(46,-1.1,2.96,43,.6,2.65,43,-.60),
(48,-12.66,3.82,40,-9.35,3.77,40,-.86),
(43,-13.3,5.76,36,-13.9,5.58,36,.10),
(13,-7.8,5.38,73,-8.4,4.47,73,.12),
(40,-18.04,2.54,28,-8.9,3.02,29,-3.23),
(47,-17.8,6.22,46,-19.63,5.14,45,.32),
(45,-8.81,1.37,10,-3.11,2.78,21,-2.28),
(33,-13.3,6.36,46,-14.9,5.94,91,.26),
(39,-21,13.57,8,-17,10.9,7,-.30),
(31,-12.6,5.26,10,-9.5,5.98,15,-.53),
(55,-23.65,2.25,74,-23.94,2.82,76,.11),
(53,-9,7.67,50,-7,8.11,50,-.25),
(51,-26.06,5.25,35,-26.34,4.69,35,.06),
(54,-9.06,1.45,30,-7.62,1.35,30,-1.01),
(15,-5.66,.3,31,-2.43,.3,26,-10.62),
(56,-8.96,3.5,10,-6.74,3.3,10,-.63),
(37,-11.5,5.3,11,-6.55,10.2,11,-.59),
(20,-5.9,2.55,30,-2,2.75,30,-1.45),
(57,-7.4,7.1,15,-11.5,6.94,16,.57),
(52,-14.13,5.19,29,-14.9,5.8,27,.14)]

def effect(row):
    ref,a,s,n,b,t,m,reported=row
    df=n+m-2
    sd=sqrt(((n-1)*s*s+(m-1)*t*t)/df)
    g=(1-3/(4*df-1))*(a-b)/sd
    var=1/n+1/m+g*g/(2*(n+m-3.94))
    assert abs(g-reported)<.0051,(ref,g,reported)
    return g,var

def pool(rows):
    gs,vs=zip(*(effect(r) for r in rows))
    w=[1/v for v in vs]
    def mean():
        return sum(x*y for x,y in zip(gs,w))/sum(w)
    center=mean()
    q=sum(y*(x-center)**2 for x,y in zip(gs,w))
    tau=max(0,(q-len(rows)+1)/(sum(w)-sum(y*y for y in w)/sum(w)))
    w=[1/(v+tau) for v in vs]
    margin=1.96/sqrt(sum(w))
    return len(rows),mean(),mean()-margin,mean()+margin,q,tau

print('full',pool(rows))
url='https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm'
xml=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=30).read()
sizes={}
labels={}
for tr in ET.fromstring(xml).find('.//table-wrap').findall('.//tr')[2:]:
    r=[''.join(c.itertext()).strip() for c in tr]
    if not r[0]:
        sizes[ref].append(int(r[3]))
    elif '②' in r[-1]:
        ref=int(tr[0].find('xref').text)
        assert ref not in sizes
        sizes[ref]=[int(r[4]),int(r[5])]
        labels[ref]=r[0]
assert len(sizes)==len(rows)==30 and set(sizes)=={r[0] for r in rows}
assert (sum(r[3] for r in rows),sum(r[6] for r in rows))==(971,987)
fits=set()
for ref,_,_,n,_,_,m,_ in rows:
    possible=[k for k,v in sizes.items() if sorted([n,m]) in
              [sorted(pair) for pair in combinations(v,2)]]
    if ref in possible:
        fits.add(ref)
    else:
        print(labels[ref],sizes[ref],'plotted',n,m,'exact matches',possible)
print('fit',len(fits))
for name,exclude in [('omit two impossible totals',{33,55}),('omit Zhang',{15}),
                     ('exact pairs',set(sizes)-fits),('exact without Zhang',set(sizes)-fits|{15}),
                     ('omit abs g above 2',{r[0] for r in rows if abs(r[-1])>2})]:
    print(name,pool([r for r in rows if r[0] not in exclude]))

# Conditional ordering diagnostic. Shuffle only the mismatched pairs,
# conditioning on none matching its assigned row. Count forward and reverse.
from functools import lru_cache
from collections import Counter
bad=[i for i,r in enumerate(rows) if r[0] not in fits]
def matches(i,j):
    if j<0 or j>=len(rows):
        return False
    return any(sorted(p)==sorted((rows[i][3],rows[i][6]))
               for p in combinations(sizes[rows[j][0]],2))
assert len(bad)==11 and sum(any(matches(i,j) for j in range(30)) for i in bad)==8
@lru_cache(None)
def distribution(mask):
    if not mask:
        return Counter({(0,0):1})
    dest=bad[len(bad)-mask.bit_count()]
    out=Counter()
    for bit,src in enumerate(bad):
        if mask&(1<<bit) and not matches(src,dest):
            plus,minus=matches(src,dest+1),matches(src,dest-1)
            for (a,b),n in distribution(mask^(1<<bit)).items():
                out[a+plus,b+minus]+=n
    return out
obs=max(sum(matches(i,i+d) for i in bad) for d in (-1,1))
freq=distribution((1<<len(bad))-1)
print('adjacent peak, at least observed, allowed permutations',obs,
      sum(n for (a,b),n in freq.items() if max(a,b)>=obs),sum(freq.values()))
assert [round(x,2) for x in pool(rows)[1:4]]==[-.90,-1.27,-.54]
# Independent count: for each direction, only six pairs can match.
# Fix those six and permute the other five. Both directions cannot win together.
from itertools import permutations
from math import comb, factorial
def targets(i,d):
    return [j for j in bad if matches(i,j+d)]
assert all(len(targets(i,0))<=1 for i in bad)
blocked=[targets(i,0)[0] for i in bad if targets(i,0)]
assert len(set(blocked))==len(blocked)
assert sum(freq.values())==sum((-1)**k*comb(len(blocked),k)*factorial(len(bad)-k)
                              for k in range(len(blocked)+1))
tail=0
for d in (-1,1):
    forced={i:targets(i,d)[0] for i in bad if targets(i,d)}
    assert all(len(targets(i,d))<=1 for i in bad)
    print('possible adjacent matches',d,len(forced))
    assert len(forced)==len(set(forced.values()))==obs==6
    assert all(not matches(i,j) for i,j in forced.items())
    free=set(bad)-forced.keys()
    tail+=sum(all(not matches(i,j) for i,j in zip(free,perm))
              for perm in permutations(set(bad)-set(forced.values())))
assert all(not (targets(i,-1) and targets(i,-1)==targets(i,1)) for i in bad)
assert tail==sum(n for (a,b),n in freq.items() if max(a,b)>=obs)==240
