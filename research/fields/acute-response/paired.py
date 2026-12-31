"""Sharp bounds for two recorded response indicators, conditional on review margins."""
from fractions import Fraction as F
from check import data

def interval(n,e,l,positive):
    low=max(0,e+l-n)
    if positive:
        low=max(low,(e*l+n-1)//n)
    high=min(e,l)
    for b in (low,high):
        cells=(b,e-b,l-b,n-e-l+b)
        assert min(cells)>=0 and sum(cells)==n
        assert not positive or b*n>=e*l
    return low,high

def bounds(rows,positive):
    arms=[[],[]]
    for row in rows:
        for j in (0,1):
            n,e,l=row[j::2]
            arms[j].append(interval(n,e,l,positive))
    totals=[tuple(map(sum,zip(*arm))) for arm in arms]
    # Standardize both arms to the same study mix (combined N).
    contrasts=[]
    for side in (0,1):
        contrasts.append(sum((r[0]+r[1])*(F(a[side],r[0])-F(b[1-side],r[1]))
            for r,a,b in zip(rows,*arms))/sum(r[0]+r[1] for r in rows))
    return totals,contrasts

for omit in [None,5]:
    rows=[r for i,r in enumerate(data) if i!=omit]
    for pos in (False,True):
        counts,limits=bounds(rows,pos)
        print(omit,pos,counts,[round(float(100*x),4) for x in limits])
        assert limits[0]<0<limits[1]

# Require at least the same retention floor in every arm. The worst case
# gives all early SSRI responders a late response and the fewest possible
# mirtazapine overlaps subject to the floor and nonnegative association.
def minimum(rows,floor):
    diff=F(0)
    for n,m,e,f,l,h in rows:
        a=max(interval(n,e,l,True)[0],-(-e*floor.numerator//floor.denominator))
        b=interval(m,f,h,True)[1]
        assert a<=min(e,l) and b==f
        diff+=(n+m)*(F(a,n)-F(b,m))
    return diff/sum(n+m for n,m,*_ in rows)

for rows in [data,data[:5]+data[6:]]:
    breaks=sorted({F(k,row[2]) for row in rows for k in range(row[2]+1)})
    last=max(x for x in breaks if minimum(rows,x)<=0)
    after=next(x for x in breaks if x>last)
    print("largest floor admitting no advantage",last,float(last),
          "limits in pp",float(100*minimum(rows,last)),float(100*minimum(rows,after)))
    assert minimum(rows,last)<=0<minimum(rows,after)
