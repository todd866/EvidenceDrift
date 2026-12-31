"""Check PMID 21341460 as a candidate for Wan Fig 2B. No identity assumed."""
from math import sqrt, ceil


def matches(x,n,t):
    return abs(2000*x-2*t*n) <= n


def possible(t):
    return [k for k in range(109) if matches(k,108,t)]


print('screen, broad, narrow, adjustment',*[possible(t) for t in (454,407,269,138)])
tables = []
for pos in possible(454):
    for tp in range(pos+1):
        for fn in range(109-pos):
            fp,tn = pos-tp,108-pos-fn
            if tp+fn and tn+fp and matches(tp,tp+fn,862) and matches(tn,tn+fp,696):
                tables.append((tp,fp,fn,tn))
assert tables == [(25,24,4,55)]
print('TP FP FN TN',tables)
for k in (0,15):
    print('broad sens spec PPV',*[round(x*100,2) for x in
          ((25+k)/44,(40+k)/64,(25+k)/49)])
floor = ceil(3.92**2*(4+3.735**2/2)/1.38**2)
assert floor == 89
for n in (29,44,88,89,108):
    print('n, minimum width',n,round(3.92*sqrt((4+3.735**2/2)/n),4))


def displayed(a,b,d):
    h = 1.96*sqrt(1/a+1/b+d*d/(2*(a+b)))
    return tuple(round(v,2) for v in (-d,-d-h,-d+h))


# Witnesses for width compatibility only, not reconstructed trial arms.
for n in (89,108):
    found = next((i,n-i,d) for i in range(1,n//2+1)
                 for d in (3.736,3.737,3.738,3.739)
                 if displayed(i,n-i,d) == (-3.74,-4.42,-3.05))
    print('hypothetical',found,displayed(*found))
