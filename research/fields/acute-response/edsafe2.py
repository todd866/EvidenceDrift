"""Table 2 of PMC10193260. Encounter-level descriptive sensitivity checks."""
from fractions import Fraction as F
from math import ceil
from scipy.stats import fisher_exact

# n, composite, ED ideation alone, ED attempt, deaths (broad, narrow)
base=(1030,216,163,52,2,1)
roll=(967,213,155,54,4,2)
late=(764,117,89,25,3,1)
assert [sum(x) for x in zip(base,roll,late)] == [2761,546,407,131,9,4]
def risk(r,i=1):
    return F(r[i],r[0])
def difference(i):
    return risk(base,i)-risk(late,i)
change=difference(1)
print('implementation minus baseline pp',float(100*(risk(roll)-risk(base))))
print('maintenance decrease pp, relative %, reciprocal, rounded up',
      float(100*change),float(100*change/risk(base)),float(1/change),ceil(1/change))
for i in (2,3,4,5):
    print(i,'pp',float(difference(i)*100),'share of total change',float(difference(i)/change))
print('residual pp',float(100*(change-difference(2)-difference(3))))
print('extra maintenance encounters to erase crude change',ceil(change*late[0]))
# Attempt-related ED visit OR broad death. Use no assumptions about overlap.
def union_range(r):
    return range(max(r[3],r[4]),r[3]+r[4]+1)
results=[]
for x in union_range(base):
    for y in union_range(late):
        results.append((100*(x/base[0]-y/late[0]),
                        fisher_exact([[x,base[0]-x],[y,late[0]-y]])[1]))
for v in zip(*results):
    print('range',min(v),max(v))

# Conditional on the composite being exhausted by the listed ED visits and broad deaths.
def tight(r):
    overlap=r[2]+r[3]+r[4]-r[1]
    assert 0<=overlap<=r[4]
    return range(r[3]+r[4]-min(overlap,r[3]),r[3]+r[4]-max(0,overlap-r[2])+1)
assert list(tight(base))==[53,54] and list(tight(late))==[28]
for x in tight(base):
    for y in tight(late):
        print('exhaustive',x,y,100*(x/base[0]-y/late[0]),
              fisher_exact([[x,base[0]-x],[y,late[0]-y]])[1])
