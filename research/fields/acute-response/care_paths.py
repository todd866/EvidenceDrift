"""Synthetic counterexamples only. No participant data. Python 3.12, PyMuPDF."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import sqrt
from random import Random
from subprocess import check_output
from pathlib import Path
import sys

import pymupdf

URL = 'https://research.vu.nl/ws/portalfiles/portal/123467998/problem_solving_intervention_to_prevent_depression_in_non_professional_caregivers_a_randomized_controlled_trial_with_8_years_of_follow_up.pdf'
pdf = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else check_output(["curl","-fsSL",URL])
assert sha256(pdf).hexdigest() == '9b11c98ae9bcb50a3c6b1333203f76931c600e8172b4c65e6d2e7d73a8da79bc'
doc = pymupdf.open(stream=pdf, filetype="pdf")
text = ' '.join(' '.join(p.get_text() for p in doc).split())
labels = ['Pre-treatment','Post-treatment','1-month','3-month','6-month','1-year','8-year']
table = text.split('Control group (n = 84) d 95% CI Mean S.D. Mean S.D. ')[1]
targets = [[int(round(float(x)*10)) for x in table.split(label+' ')[1].split()[:4]] for label in labels]
assert '10-fold imputation' in text and 'score ⩾16' in text
assert '27 out of the 89' in text and '22 out of the 84' in text


def check(xs, m, s):
    # Exact integer inequalities for rounding the mean and sample SD to tenths.
    n = len(xs)
    return (abs(20*sum(xs)-2*m*n) < n and
            (2*s-1)**2*n*(n-1) < 400*(n*sum(x*x for x in xs)-sum(xs)**2)
            < (2*s+1)**2*n*(n-1))


def fill(fixed, n, m, s, floor):
    count = n-len(fixed)
    total = round(n*m/10)-sum(fixed)
    target = (n-1)*(s/10)**2 + (total+sum(fixed))**2/n - sum(x*x for x in fixed)
    # Start nearly flat. Spread by one point each way until the variance fits.
    v = [total//count + int(i<total%count) for i in range(count)]
    assert min(v)>=floor and max(v)<=60
    while not check(fixed+v,m,s):
        v.sort()
        gap = target - sum(x*x for x in v)
        assert gap>0, (m,s,gap)
        pairs = [(i,j) for i,j in combinations(range(count),2) if floor<v[i] and v[j]<60 and 2*(v[j]-v[i]+1)<=gap+1]
        assert pairs,(m,s,gap,v)
        i,j = rng.choice(pairs)
        v[i] -= 1
        v[j] += 1
    return sorted(v)


def response(row):
    return [int(2*x<=row[0]) for x in row[1:]]


def worlds(arm,n,blocks,order=3):
    # Each bit controls one or two follow-ups. A zero gives at least 50% improvement.
    def base(k):
        return 20 + 2*(k%6) if order==3 else (22 if arm else 20 + 6*k)
    def block(k, parity):
        b = base(k)
        low = b//2 - 3 - k%4
        high = b//2 + (2 if arm==0 else 10) + k%3
        if order==6:
            low,high = (6,b//2+1) if arm==0 else (8,26)
        for bits in product((0,1), repeat=order):
            if sum(bits)%2 == parity:
                yield (b,)+tuple(( (8,17) if order==6 and arm==1 and j==5 else (low,high) )[bit] for j,bit in enumerate(bits*(6//order)))
    heads = [[row for k in range(blocks) for row in block(k,p)] for p in (0,1)]
    cols = []
    for j,t in enumerate(targets):
        m,s = t[2*arm:2*arm+2]
        extra = fill([r[j] for r in heads[0]],n,m,s,16 if j==0 else 0)
        cols.append(extra)
    # Pair three high baselines with low follow-ups and try for three persistent responders.
    cols[0].reverse()
    for _ in range(100):
        for col in cols[1:]:
            rest = col[3:]
            rng.shuffle(rest)
            col[3:] = rest
        tail = list(zip(*cols))
        if sum(all(response(r)) for r in tail)==3:
            break
    out = [h+tail for h in heads]
    for x in out:
        for col,t in zip(zip(*x),targets):
            assert check(col,*t[2*arm:2*arm+2])
        assert len(x)==n and all(16<=r[0]<=60 and all(0<=z<=60 for z in r) for r in x)
    for visits in combinations(range(1,7),order-1):
        def margin(x):
            return Counter(tuple(r[j] for j in (0,)+visits) for r in x)
        assert margin(out[0]) == margin(out[1])
    counts = [sum(all(response(r)) for r in x) for x in out]
    visits = list(map(sum,zip(*(response(r) for r in out[0]))))
    print(arm,visits,counts)
    return visits,counts


rng = Random(0)
for order,blocks_a,blocks_b in [(3,12,8),(6,2,1)]:
    a,u = worlds(0,89,blocks_a,order)
    b,v = worlds(1,84,blocks_b,order)
    assert all(x*84>y*89 for x,y in zip(a,b))
    assert u[0]*84>v[1]*89 and u[1]*84<v[0]*89
    assert u[0]-u[1]==blocks_a and v[0]-v[1]==blocks_b
    print([round(100*(x/89-y/84),2) for x,y in zip(a,b)])
    print([round(100*(u[i]/89-v[1-i]/84),2) for i in range(2)])

# Upper bound for six-visit margins. Two units of parity imbalance require
# 32 copies of each of two baseline scores (possibly equal) in each world.
# Control n=84 leaves 20 unconstrained baseline scores.
from fractions import Fraction as F
from itertools import combinations_with_replacement

assert targets[0][2:]==[229,66] and targets[1][2:]==[212,72]
possible = set()
for x,y in combinations_with_replacement(range(16,61),2):
    for total in range(1919,1929):
        if abs(total*20-458*84)>84:
            continue
        r = total-32*(x+y)
        if not 320<=r<=1200:
            continue
        # Smallest residual sum of squares by equal allocation (relaxed).
        # Largest by filling each score from 16 to 60 in turn.
        full,part = divmod(r-320,44)
        top = 20*256 + 32*(r-320) + full*44**2 + part**2
        fixed = 32*(x*x+y*y)-F(total**2,84)
        if fixed+top < 83*F(655,100)**2 or fixed+F(r*r,20)>83*F(665,100)**2:
            continue
        possible.add((x,y))
# In each block exactly 16 participants must halve at visit one.
# Their deficits from the mean force an offset across the other 52.
def minimum_ss(pair):
    a,b = (F(2115,100)-k//2 for k in pair)
    assert a>0 and b>0
    return 16*(a*a+b*b)+(16*(a+b))**2/52

best = min(map(minimum_ss,possible))
print('baseline candidates',len(possible),'post SD at least', sqrt(best/83))
assert best>83*F(725,100)**2
