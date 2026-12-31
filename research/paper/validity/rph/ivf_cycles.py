"""Comparison of Datta figures 3A, 4A/B and source rows. All data aggregate."""
import csv
import sys
from ivf_bundle import mh

CC=[(0,151,7,152),(0,100,6,100),(1,60,3,60)]
CASANO=(3,205,4,207)
PLOTTED=(24,253,56,266)
OBSERVED=(24,456,56,474)
FIRST=(12,253,39,266)
# First cycle and subsequent events by mild, moderate, severe.
ARMS=[(253,(8,0,4),(10,0,2)),(266,(29,7,3),(11,4,2))]


def correct(row):
    a,n,c,m=row
    return (a+.5,n+1,c+.5,m+1) if min(a,n-a,c,m-c)==0 else row


def witness(arm,overlap):
    """Construct possible event allocations, no person-level data.
    Only cases are represented. Later cases use distinct second-cycle slots.
    overlap[j] cases recur at the same grade. No grade transitions needed.
    """
    n,first,later=arm
    if len(overlap)!=3 or any(not 0<=k<=min(x,y) for k,x,y in zip(overlap,first,later)):
        raise ValueError('invalid overlap')
    if overlap[1]:
        raise ValueError('moderate events reported in distinct women')
    new=sum(first)
    offset=0
    out=[]
    for x,y,k in zip(first,later,overlap):
        early=set(range(offset,offset+x))
        late=set(range(offset,offset+k))|set(range(new,new+y-k))
        out.append((early,late))
        offset+=x
        new+=y-k
    if new>n or sum(later)>136:
        raise ValueError('insufficient capacity')
    return out


def rates(rows,grade=None):
    events=[len(set.union(*(x|y for i,(x,y) in enumerate(group) if grade in (None,i)))) for group in rows]
    return events[0],253,events[1],266


def cases():
    yield 'CC_RevMan_like',list(map(correct,CC))
    yield 'CC_no_correction',CC
    for name,row in [('published',PLOTTED),('assessed_cycles',OBSERVED),('first_cycle',FIRST)]:
        yield name,[CASANO,row]
    # Moderate events are distinct from each other, but may follow mild events.
    # Same-grade witnesses suffice to exhibit opposite severe orderings.
    for name,overlaps in [('severe_A',[(0,0,2),(0,0,0)]),('severe_B',[(0,0,0),(0,0,2)])]:
        rows=[witness(arm,k) for arm,k in zip(ARMS,overlaps)]
        yield name,[rates(rows,2)]


def output():
    for label,rows in cases():
        a,n,c,m=rows[-1]
        rr,lo,hi=mh(rows)
        # Only reproduce conventional intervals for comparison. No cluster
        # or patient-level inference from hypothetical assignments.
        show=label in ('CC_RevMan_like','CC_no_correction','published','first_cycle')
        yield [label,len(rows),f'{rr:.6f}',f'{lo:.6f}' if show else '',f'{hi:.6f}' if show else '']


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('scenario comparisons rr low high'.split())
    w.writerows(output())
