"""Cochrane CD006528 analyses 2.1 and 2.2, forest rows in printed order."""
from math import log, sqrt, exp, erfc
from statistics import NormalDist

# treated N, SSRI N, early events by arm, end events by arm
data = [
 (137,133,21,11,116,117),
 (18,18,4,3,12,8),
 (66,66,20,21,35,30),
 (147,152,31,25,106,104),
 (66,67,16,11,39,28),
 (9,13,2,3,8,6),
 (139,136,40,27,74,66),
 (128,126,35,16,72,60),
 (99,98,22,6,38,34),
 (176,170,83,62,117,114),
 (124,126,47,40,61,63),
 (205,207,65,52,132,127)]
assert list(map(sum,zip(*data)))==[1314,1312,386,277,810,757]

def pool(rows):
    # MH centre for Q, DL between-study variance, random inverse-variance OR
    mh=log(sum(a*(m-c)/(n+m) for n,m,a,c in rows)/
           sum(c*(n-a)/(n+m) for n,m,a,c in rows))
    pairs=[]
    for n,m,a,c in rows:
        b,d=n-a,m-c
        assert min(a,b,c,d)>0
        pairs.append((log(a*d/(b*c)),1/(1/a+1/b+1/c+1/d)))
    q=sum(w*(v-mh)**2 for v,w in pairs)
    sw=sum(w for v,w in pairs)
    tau=max(0,(q-len(rows)+1)/(sw-sum(w*w for v,w in pairs)/sw))
    weights=[1/(1/w+tau) for v,w in pairs]
    mu=sum(v*w for (v,_),w in zip(pairs,weights))/sum(weights)
    se=1/sqrt(sum(weights))
    h=NormalDist().inv_cdf(.975)*se
    return exp(mu),exp(mu-h),exp(mu+h),erfc(abs(mu)/se/sqrt(2)),q

for j in (2,4):
    rows=[(r[0],r[1],r[j],r[j+1]) for r in data]
    full=pool(rows)
    leave=[pool(rows[:i]+rows[i+1:]) for i in range(len(rows))]
    print(j,"full",full,"omit 6",leave[5])
    print("OR range",min(x[0] for x in leave),max(x[0] for x in leave),
          "p>=.05",[i for i,x in enumerate(leave,1) if x[3]>=.05])

    assert tuple(round(v,2) for v in full)==((1.57,1.30,1.88,0.,10.33) if j==2 else (1.19,1.01,1.39,.04,10.06))
    assert tuple(round(v,2) for v in leave[5])==((1.58,1.31,1.90,0.,10.10) if j==2 else (1.17,1.,1.38,.05,7.07))
    assert sum(x[3]>=.05 for x in leave)==(0 if j==2 else 7)
    from itertools import combinations_with_replacement
    for k in (1,2,3):
        ps=[]
        for edits in combinations_with_replacement(range(24),k):
            tmp=[list(r) for r in rows]
            for e in edits:
                tmp[e//2][2+e%2]+=1 if e%2 else -1
            if all(0<a<n and 0<c<m for n,m,a,c in tmp):
                ps.append(pool(tmp)[3])
        print(k,len(ps),max(ps),sum(p>=.05 for p in ps))
        assert (max(ps)>=.05)==(j==4 and k==3)
