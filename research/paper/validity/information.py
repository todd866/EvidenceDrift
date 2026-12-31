"""Perfect-information ceilings within fixed bands, including unresolved outcomes."""
from response import bands,joint,F
import csv

def test():
    from itertools import product
    for c,t,a,b in product(range(11),repeat=4):
        diff=min(c+a,t+b)-min(c,t)-min(a,b)
        assert diff>=0 and (diff>0)==((c-t)*(a-b)<0)

def potential(rows,key):
    weights=F(0)
    oracle=F(0)
    floor=F(0)
    upper=F(0)
    for band in sorted({bands(r,False) for r in rows}):
        arms=[]
        ceiling=[]
        size=0
        for arm in ('N','Y'):
            outcomes=[r['OCCODE'] for r in rows if bands(r,False)==band and r['RXASP']==arm]
            k=sum(y in key for y in outcomes)
            m=sum(y in ('0','9') for y in outcomes)
            n=len(outcomes)
            size+=n
            arms.append(F(k,n-m))
            # Best attainable proximity to half among integer completions.
            ceiling.append(max(min(F(i,n),1-F(i,n)) for i in range(k,k+m+1)))
        weight=F(size,len(rows))
        weights+=weight
        worlds=joint(*arms)
        assert min(worlds[0][:2])==0
        gain=min(worlds[1][:2])
        assert gain==min(*arms,1-arms[0],1-arms[1])
        oracle+=weight*gain
        floor+=weight*min(arms)
        upper+=weight*min(ceiling)
    assert weights==1
    print(key,*[round(1000*float(x),4) for x in (floor,oracle,upper)])

if __name__=='__main__':
    test()
    with open('ist.csv') as f:rows=list(csv.DictReader(f))
    print("adverse_codes best_uniform_within_bands maximum_gain_complete maximum_gain_arbitrary_missing per1000")
    for key in ('12','1','123'):potential(rows,key)
