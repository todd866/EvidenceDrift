"""Enumerate hypothetical pair totals consistent with Experiment 2 margins."""
from itertools import combinations_with_replacement, product
from math import sqrt
from fractions import Fraction


def patterns(n, total, cap=10):
    for x in combinations_with_replacement(range(1,cap+1), n):
        if sum(x)==total:
            yield x


def ranks(d):
    # Twice each midrank, omitting zeros.
    a = [abs(k) for k in d if k]
    return [1 + sum(y<x for y in a) + sum(y<=x for y in a) for x in a]


def ref(d):
    r = ranks(d)
    s = sum(t*(1 if k>0 else -1) for t,k in zip(r,filter(bool,d)))
    tail = sum(abs(sum(t*k for t,k in zip(r,sign))) >= abs(s)
               for sign in product((-1,1), repeat=len(r)))
    return abs(s)/sqrt(sum(t*t for t in r)), Fraction(tail,2**len(r))


def compatible():
    # Seven nonzero differences. All-positive signs imply z >= 2.366.
    # The sole control success must therefore supply a loss of one.
    for x in patterns(6,18):
        z,p = ref((*x,-1))
        if round(z,3)==1.980:
            yield x,p


def se(x, divisor):
    return sqrt((sum(t*t for t in x)-sum(x)**2/10)/divisor)


if __name__ == "__main__":
    print("All positive (7 changes) minimum z",7*8/2/sqrt(sum(i*i for i in range(1,8))))
    print("Profiles before z filter",len(list(patterns(6,18))))
    rows = list(compatible())
    print("After z filter",len(rows))
    print("Exact tails",sorted(set(p for x,p in rows)))
    print("Top two trial totals",sorted(set(sum(x[-2:]) for x,p in rows)))
    for x,p in rows:
        print(x, "z %.6f" % ref((*x,-1))[0], "SE90 %.6f SE81 %.6f" % (se(x,90),se(x,81)))
    for n,total,target in [(6,18,.858),(7,21,.745),(3,7,.446),(1,2,.211),(1,1,.105)]:
        print("Positive pairs",n,"total",total,"printed",target)
        for divisor in [90,81]:
            print(divisor,[x for x in patterns(n,total) if round(se(x,divisor),3)==target])
