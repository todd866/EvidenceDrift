"""Expected recurrent reversals if clinic IDs are permuted within US states."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys
from clinic_order import AGES,load,pairs,order


def expected(old,new,gap):
    keys=sorted(old.keys() & new.keys())
    capacity=Counter()
    prior=Counter()
    current=Counter()
    observed=0
    for i,j in permutations(keys,2):
        block=i[0],j[0]
        capacity[block]+=1
        a=order(old[i],old[j],gap)==1
        b=order(new[i],new[j],gap)==1
        prior[block]+=a
        current[block]+=b
        observed+=a and b
    # Each directed pair in a state block is equally likely after relabelling.
    null=sum(Fraction(prior[k]*current[k],n) for k,n in capacity.items())
    return len(keys),sum(prior.values()),sum(current.values()),observed,null


if __name__=='__main__':
    groups=[load(Path(sys.argv[1]),y) for y in (2022,2023)]
    for age in AGES:
        for gap in (1,50):
            n,a,b,r,e=expected(*(pairs(g['F009',age]) for g in groups),gap)
            print(age,gap,n,a,b,r,float(e),r/float(e))
