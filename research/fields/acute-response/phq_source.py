"""Table 2 of PMC5515371 and Fig 2 of doi:10.1017/S0033291713001785."""
from math import sqrt
from scipy.stats import t
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as ET

raw = urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC5515371.1/PMC5515371.1.xml', timeout=45).read()
assert sha256(raw).hexdigest() == '2f90d43d887112f39805015baa83187330843d9834f163ce77dc5a763379689c'
table = list(ET.fromstring(raw).iter('table-wrap'))[1]
rows = [[''.join(c.itertext()).strip() for c in row] for row in table.iter('tr')]
assert 'mixed-effects' in ' '.join(table.itertext()) and rows[2].count('SD') == 2
tests = [list(map(float, r[1:])) for r in rows if len(r)==6 and r[-1].startswith('.')]
assert len(tests)==8
for a,b,c,d,p in tests:
    raw_t = abs(a-c)/sqrt(b*b/50+d*d/51)
    se_t = abs(a-c)/sqrt(b*b+d*d)
    print(a, c, 'published, SD, SE diagnostics', p, *(f'{2*t.sf(x,99):.5g}' for x in (raw_t,se_t)))

# Manual transcription in plotted order. Each arm contributes mean, SD label, N.
fig = [list(map(float,r.split())) for r in """8.23 0.94 50 10.08 0.93 51
6 4.7 25 20.8 10.5 28
5.6 2.7 17 9.5 2.9 17
9.56 9 139 21.11 8.5 145
6.75 8.18 104 15.68 10.65 107
13.1 11.1 48 22.4 13.3 40
13.5 7.1 44 18 7 40
4.5 6 418 8.7 7.4 400
10.3 9.2 34 16 10.4 37
0.73 0.7 151 1.12 0.7 151
1.38 2.25 16 2.88 2.99 16
14.3 4 33 16.9 7 35
8.02 8.33 685 11.19 9.7 701
7.2 10.6 90 10.1 10.5 89
10.9 6.7 106 12.5 7.1 102
14.1 10.7 116 12.6 9.6 127""".splitlines()]
assert fig[0] == tests[6][:2]+[50]+tests[6][2:4]+[51]
def effect(a,b,n,c,d,m):
    df=n+m-2
    g=(1-3/(4*df-1))*(a-c)/sqrt(((n-1)*b*b+(m-1)*d*d)/df)
    return g, 1/n+1/m+g*g/(2*(n+m-3.94))
def pool(data):
    y,v=zip(*(effect(*r) for r in data))
    def mean(w):
        return sum(a*b for a,b in zip(y,w))/sum(w)
    w=[1/x for x in v]
    mu=mean(w)
    q=sum(a*(b-mu)**2 for a,b in zip(w,y))
    tau2=max(0,(q-len(w)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    u=[1/(x+tau2) for x in v]
    z=mean(u)
    h=1.96/sqrt(sum(u))
    print(len(y),'g, CI, Q, tau2',*(round(x,5) for x in (z,z-h,z+h,q,tau2)))
    return z,q
print('arm totals',sum(r[2] for r in fig),sum(r[5] for r in fig))
print('first g, variance',effect(*fig[0]))
full,q=pool(fig)
omit,_=pool(fig[1:])
assert round(full,2)==-.72 and round(q,2)==146.58 and round(omit,2)==-.63
