"""Compare the same symptom subsets under two published endpoint analyses."""
from check import book, rows
from itertools import combinations
from decimal import Decimal

def micro(x):
    return round(Decimal(str(x))*1_000_000)

def items(pairs):
    pairs=list(pairs)
    assert len(pairs)==17
    by_name=dict(pairs)
    return [micro(by_name[f"HDRS-{i}"]) for i in range(1,18)]

for arm in ("SSRI","Venlafaxine","Placebo","Amitriptyline"):
    a=items((n,r[7]) for n,r in rows[arm,42].items() if not n.endswith("sum"))
    b=items((r[1],r[5]) for r in book["Supplementary fig 6"].values if r[0]==arm)
    print(arm)
    for x in [a,b]:
        five=sum(x[i-1] for i in (4,5,6,12,16))
        print("sum, mood, five, rest",sum(x),x[0],five,sum(x)-five)
    keep=[]
    margins=[0,0,0]
    singles=[]
    for k in range(1,18):
        same=opposite=zero=0
        for ix in combinations(range(17),k):
            sa=sum(a[i] for i in ix)
            sb=sum(b[i] for i in ix)
            if sa*sb<0:
                opposite+=1
                if k==1: singles.append(ix[0]+1)
                for j,m in enumerate((10000,100000,250000)):
                    margins[j]+=min(abs(sa),abs(sb))>=m
            elif sa*sb>0: same+=1
            else: zero+=1
            if arm=="SSRI" and k==12 and (sa>0 or sb>0):
                print("omit", sorted(set(range(1,18))-{i+1 for i in ix}),sa,sb)
        keep.append((same,opposite,zero))
    print("margins",margins,"singles",singles)
    print("all",tuple(map(sum,zip(*keep))),"12",keep[11])
    assert sum(map(sum,keep))==2**17-1
    expected={
        "SSRI": (2098,1,0),
        "Venlafaxine": (60752,2922,42536),
        "Placebo": (1,0,0),
        "Amitriptyline": (1427,0,0),
    }
    assert (sum(k[1] for k in keep),keep[11][1],margins[1])==expected[arm]
