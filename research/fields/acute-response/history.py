"""Helsinki plots in Cochrane CD006237, 2014 vs 2020. Numeric rows in PDF order."""
import re
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from absence import g, pool

old = """34 2.79 (0.85) 13 2.58 (0.77) 0.25 [ -0.39, 0.89 ]
38 4.18 (1.5) 13 2.58 (0.77) 1.16 [ 0.49, 1.83 ]
91 9.5 (1) 45 10.7 (1) -1.19 [ -1.58, -0.81 ]
115 12.6 (0.9) 45 10.7 (1) 2.04 [ 1.62, 2.45 ]
91 1.91 (0.06) 45 1.95 (0.06) -0.66 [ -1.03, -0.30 ]
115 2.01 (0.06) 45 1.95 (0.06) 1.00 [ 0.63, 1.36 ]
23 4.13 (1.55) 13 5.5 (1.33) 100.0 % -0.91 [ -1.62, -0.19 ]
29 1.55 (0.5) 13 5.5 (1.33) 100.0 % -4.61 [ -5.84, -3.39 ]
79 8.5 (0.9) 39 9.7 (1) 50.4 % -1.28 [ -1.69, -0.86 ]
106 7.6 (0.8) 39 9.7 (1) 49.6 % -2.44 [ -2.90, -1.97 ]
79 1.8 (0.06) 39 1.82 (0.06) -0.33 [ -0.72, 0.05 ]
106 1.81 (0.05) 39 1.82 (0.06) -0.19 [ -0.56, 0.18 ]"""
new = """2.79 0.85 34 2.58 0.77 13 50.6% 0.25 [-0.39 , 0.89]
4.18 1.5 38 2.58 0.77 13 49.4% 1.16 [0.49 , 1.83]
1.91 0.06 91 1.95 0.06 45 100.0% -0.66 [-1.03 , -0.30]
2.01 0.06 115 1.95 0.06 45 100.0% 1.00 [0.63 , 1.36]
9.5 1 91 10.7 1 45 100.0% -1.19 [-1.58 , -0.81]
12.6 0.9 115 10.7 1 45 100.0% 2.04 [1.62 , 2.45]
4.13 1.55 23 5.5 1.33 13 100.0% -0.91 [-1.62 , -0.19]
1.55 0.5 29 5.5 1.33 13 100.0% -4.61 [-5.84 , -3.39]
8.5 0.9 79 9.7 1 39 -1.28 [-1.69 , -0.86]
7.6 0.8 106 9.7 1 39 -2.44 [-2.90 , -1.97]
1.8 0.06 79 1.82 0.06 39 47.6% -0.33 [-0.72 , 0.05]
1.81 0.05 106 1.82 0.06 39 52.4% -0.19 [-0.56 , 0.18]"""

def parse(rows, order, legacy):
    result = {}
    assert len(rows.splitlines()) == 12
    for i, row in enumerate(rows.splitlines()):
        a,b,c,d,e,f,*_,est,lo,hi = map(float, re.findall(r'-?\d+(?:\.\d+)?', row))
        key = order[i//2], ('short','long')[i%2]
        args = (b,c,a,e,f,d) if legacy else (a,b,c,d,e,f)
        result[key] = args, (est,lo,hi)
    return result

a = parse(old, 'ASWasw', True)
b = parse(new, 'AWSasw', False)
assert len(a) == 12 and a == b
for outcome in 'ASWasw':  # absence, symptoms, work. Upper = 12 months, lower = 60.
    rows = [a[outcome, arm][0] for arm in ('short','long')]
    (x,v),(y,w) = [g(*r) for r in rows]
    q = (x-y)**2/(v+w)
    print(outcome, 'Q', round(q,2), 'I2',round(100*max(0,1-1/q),1),
          'DL', [round(z,2) for z in pool(rows)[0]])
assert a['a','short'][1] == (-.91,-1.62,-.19)
assert a['a','long'][1] == (-4.61,-5.84,-3.39)
assert a['s','short'][1] == (-1.28,-1.69,-.86)
assert a['s','long'][1] == (-2.44,-2.90,-1.97)
