"""Xin et al. Figure 4. Manual transcription in display order. See XIN.md."""
from math import exp,log,sqrt
from itertools import product
rows=[(133,36.29,487.41),(62.63,20.43,192.03),(21,8.10,54.42),(25.55,9.54,68.44),
      (12.25,4.33,34.67),(17.58,9.72,31.80),(9.77,2.22,43.09),(12.30,6.39,23.66),
      (4.55,2.38,8.67),(5.38,3.01,9.61),(17.47,5.85,52.15),(25,5.48,114.10),
      (83.82,10.49,670.06),(5.18,2.35,11.43),(25.98,8.68,77.73),
      (42,9.32,189.25),(42,9.32,189.25)]
def dl(items):
    y=[log(o) for o,l,h in items]
    v=[((log(h)-log(l))/3.92)**2 for o,l,h in items]
    w=[1/a for a in v]
    def mean(w):return sum(a*b for a,b in zip(w,y))/sum(w)
    m=mean(w)
    Q=sum(a*(b-m)**2 for a,b in zip(w,y))
    tau=max(0,(Q-len(w)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    w=[1/(a+tau) for a in v]
    m=mean(w)
    return tuple(round(exp(m+j/sqrt(sum(w))),3) for j in (0,-1.96,1.96)),round(100*max(0,Q-len(w)+1)/Q,2)
print("both, one, neither",dl(rows),dl(rows[:-1]),dl(rows[:-2]))
results=[dl([rows[f],rows[3],rows[4],rows[5],rows[6],rows[7],rows[m],*rows[10:15],rows[15]])[0][0]
         for f,m in product([0,1,2],[8,9])]
print("one row per repeated surname",results)
print("blood duplicated CI",[42*exp(j*log(189.25/9.32)/(2*sqrt(2))) for j in (-1,1)])
for tp in range(1,57):
    for tn in range(1,20):
        o=tp*tn/((57-tp)*(20-tn))
        se=sqrt(1/tp+1/tn+1/(57-tp)+1/(20-tn))
        if round(o,2)==42:print(tp,tn,o,o*exp(-1.96*se),o*exp(1.96*se))

def cells(tp,fn,tn,fp):
    o=tp*tn/(fn*fp)
    z=1.96*sqrt(1/tp+1/fn+1/tn+1/fp)
    return o,o*exp(-z),o*exp(z)
print("orientation scenario",cells(40,17,18,2),dl(rows[:-2]+[cells(40,17,18,2)]))
def fixed(rs):
    w=[(3.92/log(h/l))**2 for o,l,h in rs]
    m=sum(a*log(o) for a,(o,l,h) in zip(w,rs))/sum(w)
    return [round(m+j/sqrt(sum(w)),4) for j in (-1.96,0,1.96)]
print("fixed log",fixed(rows))
for se,sp,n in [(.91,.883,1260),(.883,.934,1206)]:
    added=cells(round(n*se),n-round(n*se),round(1343*sp),1343-round(1343*sp))
    print(n,added,fixed(rows+[added]),dl(rows+[added]))
counts=[(1260,1343),(100,40),(100,40),(100,40),(108,88),(173,70),(58,93),(30,60),
        (114,116),(114,116),(24,24),(76,36),(57,20),(57,20),(102,210),(50,50),(98,40),(101,40)]
for omit in [set(),{3,4,10,14}]:
    print("counts",[sum(r[j] for i,r in enumerate(counts,1) if i not in omit) for j in (0,1)])
