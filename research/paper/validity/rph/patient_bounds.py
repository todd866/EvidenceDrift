"""Post hoc common-pair and worst-case missing-rate checks."""
from collections import Counter
from pathlib import Path
import sys
from new_patient import discordant,evaluate,read,valid


def limits(edges,observed):
    # One unknown per clinic across all incident comparisons.
    weight=Counter()
    for i,j in edges:
        weight[i]+=1
        weight[j]-=1
    fixed=sum(w*observed[k] for k,w in weight.items() if k in observed)
    free=[w for k,w in weight.items() if k not in observed]
    return tuple(fixed+1000*sum(fn(0,w) for w in free) for fn in (min,max))


def checks(root):
    prior=read(root,2022)['<35']
    after=read(root,2023)['<35']
    targets=['Q025','Q027','Q019']
    available={k:r for k,r in after.items() if all(valid(r[q],False) for q in targets)}
    for gap in (1,50):
        edges=[(i,j) for i,j in discordant(prior,gap,False) if i[0]==j[0]]
        print('gap',gap,'clinics',len({k for e in edges for k in e}))
        for q in targets:
            obs={k:r[q] for k,r in after.items() if valid(r[q],False)}
            b=limits(edges,obs)
            complete=[(i,j) for i,j in edges if i in available and j in available]
            print(q,tuple(round(x/(10*len(edges)),3) for x in b),
                  len({k for e in complete for k in e}),evaluate(edges,available,q,False,True))


if __name__=='__main__':
    checks(Path(sys.argv[1]))
