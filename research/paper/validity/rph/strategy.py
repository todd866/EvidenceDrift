"""Distinguish transfer success, strategy success, and a fallback branch."""
from dataclasses import dataclass
from pathlib import Path
import sys
import pymupdf
from plot_links import F3, mh, summary, verify
from horizon_pool import pool


@dataclass(frozen=True)
class Pathways:
    assigned: int
    observed: tuple  # disjoint groups, (people, people with a birth)

    def __post_init__(self):
        if (self.assigned<=0 or any(not 0<=y<=n for n,y in self.observed)
                or sum(n for n,y in self.observed)>self.assigned):
            raise ValueError('bad allocation')

    def compatible(self):
        lo=sum(y for n,y in self.observed)
        missing=self.assigned-sum(n for n,y in self.observed)
        return range(lo,lo+missing+1)


OZ=Pathways(109,((80,45),(23,11)))
P535=[(56,83,61,72),(89,177,75,179),(65,111,45,109),
      (6,45,15,45),(369,594,382,576)]


def assigned(y, include_extra=False):
    if y not in OZ.compatible():
        raise ValueError('not a possible total')
    return [(144,331,138,330) if include_extra else (143,331,137,330),
            (65,111,y,109),F3['S13'],(369,606,382,606)]


def replay():
    print('printed',summary(*mh(F3.values())),summary(*pool(P535)[:2]))
    for label,x,n in [('subgroup',45,80),('single',56,103),('abstract',45,109)]:
        print(label,summary(*mh([(65,111,x,n)])))
    for y in OZ.compatible():
        print(y,summary(*mh([(65,111,y,109)])),
              summary(*mh(assigned(y))),summary(*mh(assigned(y,True))),
              summary(*pool(P535[:2]+[(65,111,y,109)]+P535[3:])[:2]))
    for n,y in [(103,56),(109,56),(109,62)]:
        print('only Turkish row',n,y,summary(*mh([v if k!='O19' else (65,111,y,n)
                                                  for k,v in F3.items()])))


def verify_counts(root):
    verify(root)
    with pymupdf.open(root/'sbu5.pdf') as doc:
        for i,words in [(0,['330','331','274','313']),
                        (2,['Participants (n) 109','Drop-outs (n) 6','ET (n) 103','ET (n) 111']),
                        (5,['Participants (n) 72','Participants (n) 83']),
                        (8,['606','1st ET: 576','1st ET: 594'])]:
            s=' '.join(doc[i].get_text().split())
            if any(w not in s for w in words):
                raise ValueError(i)
    if tuple(map(sum,zip(*P535)))!=(585,1010,578,981):
        raise ValueError('abstract totals')


if __name__=='__main__':
    verify_counts(Path(sys.argv[1]))
    replay()


def contributions(y):
    """Average change in pooled RR over every ordering of the three replacements."""
    from itertools import permutations
    from math import exp
    ids=('STAR','O19','S13','Y21')
    revised=dict(zip(ids,assigned(y)))
    effects={key:[] for key in ids if revised[key]!=F3[key]}
    for order in permutations(effects):
        rows=F3.copy()
        for key in order:
            before=exp(mh(rows.values())[0])
            rows[key]=revised[key]
            effects[key].append(exp(mh(rows.values())[0])-before)
    return {k:sum(v)/len(v) for k,v in effects.items()}


if __name__=='__main__':
    for i in OZ.compatible():
        print(i,contributions(i))
