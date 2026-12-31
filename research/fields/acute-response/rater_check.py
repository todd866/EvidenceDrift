"""Reconstruct endpoint g, check paired SD constraints and rerun the rater count."""
import hashlib
import sys
from pathlib import Path
from math import sqrt
import pandas as pd

p = Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest() == '404a7f8b24ea01db54d4d19fbb1a5969a9eb41d60c5c75f0048477ce535fd88a'
d = pd.read_excel(p)
keys = ['study', 'trt.1', 'trt.2', 'multi_arm1', 'multi_arm2']


def calculate(x):
    n = x.n1 + x.n2
    sd = (((x.n1-1)*x.sd_arm1**2 + (x.n2-1)*x.sd_arm2**2)/(n-2))**.5
    delta = (x.mean_arm2-x.mean_arm1)/sd
    return delta*(1-3/(4*n-9)), (1/x.n1+1/x.n2+delta**2/(2*n))**.5


def report(x):
    clear = x['.g'] > 1.96*x['.g_se']
    groups = x.assign(clear=clear).groupby(keys, dropna=False)
    robust, possible = set(), set()
    for k, a in groups:
        assert set(a.rating_clinician)=={0,1}
        if a.clear.nunique()==2:
            possible.add(k[0])
            if a.groupby('rating_clinician').clear.nunique().max()==1:
                robust.add(k[0])
    print(x.study.nunique(), 'studies, robust / possible',len(robust),len(possible))


g, se = calculate(d)
bad = (g-d['.g']).abs()>1e-9
assert g.count()==268 and bad.sum()==1
assert (se[g.notna()&~bad]-d.loc[g.notna()&~bad,'.g_se']).abs().max()<1e-9
q = d.study.eq('Ritvo, 2021') & d.instrument.eq('qids-sr')
b = d.study.eq('Ritvo, 2021') & d.instrument.eq('bdi-2')
assert bad.equals(q)
for c in ['.g','.g_se']:
    assert d.loc[q,c].item()==d.loc[b,c].item()
print('QIDS',g[q].item(),se[q].item())
report(d)
d.loc[q,'.g'], d.loc[q,'.g_se'] = g[q], se[q]
report(d)
early = d.study.eq('Chan, 2012')
report(d[~early])
# Source Table 2, n, pre/post means, pre/post SD, absolute paired t.
for n, pre, post, s, f, t in [(16,28.13,23.50,14.25,4.45,2.62),
                             (17,25.82,14.94,14.09,.60,3.92),
                             (17,28.29,17.94,14.84,2.70,4.54)]:
    upper = (pre-post+.01)*sqrt(n)/(t-.005)
    lower = s-f-.01
    print('change SD upper and required lower',upper,lower)
    assert upper < lower
# Hypothetical lost tens digit, not a proposed repair.
a = early & d.instrument.eq('bdi-2')
d.loc[a,['sd_arm1','sd_arm2']] += 10
g, se = calculate(d)
d.loc[a,'.g'],d.loc[a,'.g_se'] = g[a],se[a]
print('alternative BDI g,z',list(zip(g[a],g[a]/se[a])))
report(d)
for sd1,sd2 in [(2.7,.6),(12.7,10.6)]:
    print('active comparison g',3/sqrt((sd1**2+sd2**2)/2)*(1-3/127))
# Lower bounds on the two unknown post SDs, rounding outwards.
c = 14.085 - 10.89*sqrt(17)/3.915
m = 14.835 - 10.36*sqrt(17)/4.535
upper_g = 3.01/sqrt((c*c + m*m)/2)*(1-3/127)
print('g ceiling and normal z ceiling',upper_g,upper_g/sqrt(2/17+upper_g**2/68))
assert upper_g < .692 and upper_g/sqrt(2/17+upper_g**2/68)<1.96
