"""Reconstruct Mutz Table 6 and bound the joint endpoint in Sienaert et al."""
from math import exp, sqrt
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from urllib.request import urlopen
from itertools import product

def check(name, digest):
    with urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC6435996.1/'+name, timeout=45) as f:
        assert sha256(f.read()).hexdigest()==digest
check('mutj047236.ww1.pdf','e567bfbb258c0f19daacf28fc5f00ae1ac6f49e13c417c94a2dc72079e861a1c')
check('PMC6435996.1.xml','16f28d8657096e876f0986e6b62ca0670fc7e995f6c2905f8941737ff80a3d72')

def show(x):
    return str(Decimal(str(x)).quantize(Decimal('.01'), rounding=ROUND_HALF_UP))

def estimate(a,b,c,d):
    odds=a*d/(b*c)
    h=1.959964*sqrt(1/a+1/b+1/c+1/d)
    return tuple(show(odds*exp(x)) for x in (-h,0,h))
assert estimate(41-32,32,40-32,32)==('0.39','1.13','3.28')
assert estimate(25,7,25,7)==('0.31','1.00','3.27')
assert estimate(25,16,25,15)!=('0.31','1.00','3.27')
print('response if all missing counted as nonresponse', estimate(25,16,25,15))

def yes_counts(n):
    return [i for i in range(n+1) if 115*n<=200*i<117*n]

assert yes_counts(48)==[28]
# Responders distributed across endorsement, other answer, and unobserved.
def feasible(valid, yes):
    return [(a,b,c) for a,b,c in product(range(yes+1),range(valid-yes+1),range(64-valid+1))
            if a+b+c==50]
bounds=[]
for n in range(1,49):
    for y in yes_counts(n):
        vals=[b for a,b,c in feasible(n,y)]
        bounds.append((n,y,min(vals),max(vals)))
print('item n, endorsers, min and max responders with other answer',bounds)
assert bounds[-1]==(48,28,6,20)
assert min(n for n,y,lo,hi in bounds if lo>0)==36
# Reverse allocation in the attrition quotation, supplement p.81.
assert estimate(8,32,9,32)==('0.30','0.89','2.59')
