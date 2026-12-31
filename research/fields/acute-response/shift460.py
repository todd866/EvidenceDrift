"""SHIFT Table 64. Bound latent frequencies of 16 patterns, never reconstruct individuals."""
from itertools import product
import numpy as np
from scipy.optimize import linprog

patterns=list(product([0,1],repeat=4))
def features(x):
    return [1,*x,any(x[:2]),any(x[:3]),any(x),any(x[1:]),any(x[2:])]
A=np.array([features(x) for x in patterns],dtype=int).T
ft=[260,136,137,116,125,164,171,186,168,148]
usual=[200,92,90,86,79,113,124,131,119,106]
def sharp(b,score):
    # An exact feasible integral histogram and a matching dual certificate
    # prove optimality without trusting floating-point solver tolerances.
    c=np.array([int(score(x)) for x in patterns])
    values=[]
    for sign in [1,-1]:
        r=linprog(sign*c,A_eq=A,b_eq=b)
        assert r.success
        x=np.rint(r.x).astype(int)
        y=np.rint(12*r.eqlin.marginals).astype(int)
        assert (x>=0).all() and (A@x==b).all()
        assert (y@A<=12*sign*c).all() and y@b==12*sign*(c@x)
        values.append(int(c@x))
    return values

for label,f in [('both halves',lambda x:any(x[:2]) and any(x[2:])),
                ('all four',all),('first and last',lambda x:x[0] and x[-1]),
                ('break and return',lambda x:'101' in ''.join(map(str,x)) or x==(1,0,0,1)),
                ('at least two',lambda x:sum(x)>=2),('at least three',lambda x:sum(x)>=3)]:
    (l,h),(a,b)=sharp(ft,f),sharp(usual,f)
    print(label,l,h,a,b,'difference pp',round(100*(l/260-b/200),3),round(100*(h/260-a/200),3))
print('minimum missed',186-91+131-82-4)
print('all randomised any report pp bounds',100*(186/415-(131+217)/417),100*((186+155)/415-131/417))

assert sharp(ft,all)==[49,93] and sharp(usual,all)==[16,59]
# Even discounting four positives from the higher arm alone leaves a reversal possible.
assert (93-4)*200>16*260 and 49*200<(59-4)*260
assert (126-4)*200>88*260
