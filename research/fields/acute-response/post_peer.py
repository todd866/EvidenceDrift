"""Dennis et al., BMJ a3064. Aggregate inputs only."""
from math import exp, log, sqrt
for a,b in [(40,78),(14,23)]:
    rr=(a/297)/(b/315)
    h=1.96*sqrt(1/a-1/297+1/b-1/315)
    print('RR, log-Wald limits, control minus peer', rr,exp(log(rr)-h),exp(log(rr)+h),b/315-a/297)
for n,base,seen,pos,miss in [(349,131,297,40,20),(352,144,315,78,20)]:
    for i in range(pos+1):
        row=(pos-i,base-miss-pos+i,miss,i,seen-base+miss-i,n-seen-miss)
        assert min(row)>=0 and sum(row)==n and sum(row[:3])==base
        assert row[0]+row[3]==pos and n-row[2]-row[5]==seen
gaps=[(78-c)/315-(40-p)/297 for c in range(24) for p in range(15)]
print('screen only gap',min(gaps),max(gaps))
print('no live exchange fraction, category sum',792/1921,sum([951,641,151,124,8,45]))
