"""Group completions by the exact information contained in rounded metrics."""
from collections import defaultdict
import csv
from fractions import Fraction as F
from pathlib import Path
import sys
from paired_logit import audit,events,margins

# In ascending fitted nonuse probability, indexing cells as in design().
ORDER=(5,3,4,2,1,0)


def exact_auc(n,y,order):
    if sorted(order)!=list(range(len(n))):
        raise ValueError('score ordering')
    twice=lower=0
    for i in order:
        twice+=y[i]*(2*lower+n[i]-y[i])
        lower+=n[i]-y[i]
    return F(twice,2*lower*sum(y))


def resolutions(strata,target):
    n=[v for size,h,_ in strata for v in (h,size-h)]
    values=[]
    for row in audit(strata,target):
        y=events(strata,row[:3])
        area=exact_auc(n,y,ORDER)
        if round(float(area),8)!=row[5]:
            raise ValueError('ranking no longer valid')
        values.append((area,row[6],row[-1]))
    for digits in (2,3,4):
        for include in (False,True):
            groups=defaultdict(list)
            for area,correct,reject in values:
                groups[round(area,digits),correct if include else None].append(reject)
            yield (digits,int(include),len(groups),sum(len(g)==1 for g in groups.values()),
                   max(map(len,groups.values())),sum(len(set(g))==2 for g in groups.values()))


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('auc_decimals exact_correct distinct singleton largest conflicting_tests'.split())
    out.writerows(resolutions(*margins(Path(sys.argv[1]))))
