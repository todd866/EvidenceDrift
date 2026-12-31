"""Trace White Figs 3 and 4 by trial and intervention contrast."""
from contextlib import redirect_stdout
from io import StringIO
from math import isclose
with redirect_stdout(StringIO()):
    from peer_synthesis import recovery, empower, pool, g

# Trial order and adjunctive (A) role manually transcribed from Table 1.
roles = {'Chinman':'A','Johnson':'A','Salzer':'A','Mahlke':'A','Yamaguchi':'A'}
sets = [('recovery',recovery,['Chinman','Johnson','Salzer'],593),
        ('empowerment',empower,['Chinman','Mahlke','Salzer','Yamaguchi'],519)]
used = set()
for label,rows,names,n in sets:
    (mu,_,_),_,weights = pool(rows)
    assert len(names)==len(rows) and sum(r[2]+r[5] for r in rows)==n
    assert isclose(sum(w for name,w in zip(names,weights) if roles[name]=='A'),100)
    print(label,n,[(name,round(w,1)) for name,w in zip(names,weights)])
    used.update(names)
    # Decompose standardized differences on the same denominator as
    # the original study, retaining original weights. Scenarios only.
    effects = [g(*r)[0] for r in rows]
    for staffing in (-.1,.1):
        rest = [d-staffing for d in effects]
        assert all(isclose(staffing+b,d) for b,d in zip(rest,effects))
        other = sum(w*b/100 for w,b in zip(weights,rest))
        assert isclose(staffing+other,mu)
        print('staffing, other, total',staffing,round(other,4),round(mu,4))
assert used==set(roles)
