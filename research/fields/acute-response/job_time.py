"""Wang et al. PMC2859667 Tables 2 and 3. Units are per mille, not head counts."""
from collections import Counter

# employed at 6, employed at 12, QIDS-SR <=5 at 12, QIDS-SR <=5 at 6
arms = [(961,926,262,182), (901,880,177,126)]
questions={'work both':(0,1),'work and recovery at 12':(1,2),
           'work both and recovery at 12':(0,1,2),'both at both visits':(0,1,2,3)}

def witness(m,indices,least):
    # Nested events or consecutive complements on a circle. Unused margins
    # are nested separately, leaving every marginal in the 4-bit table intact.
    events=[set(range(x)) for x in m]
    if least:
        cursor=0
        for i in indices:
            end=cursor+1000-m[i]
            events[i]=set(range(1000))-{k%1000 for k in range(cursor,end)}
            cursor=end
    cells=Counter(tuple(j in e for e in events) for j in range(1000))
    assert tuple(sum(n for b,n in cells.items() if b[i]) for i in range(4))==m
    total=sum(n for b,n in cells.items() if all(b[i] for i in indices))
    assert total==(max(0,1000-sum(1000-m[i] for i in indices)) if least
                   else min(m[i] for i in indices))
    return total

for question,indices in questions.items():
    (lo,hi),(l,h)=[[witness(m,indices,b) for b in [True,False]] for m in arms]
    print(question,lo,hi,l,h,'difference',lo-h,hi-l)
