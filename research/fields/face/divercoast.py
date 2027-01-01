"""Audit 1993 Korean women divers, Asian Fisheries Science 25S p.51."""
from fractions import Fraction

# Jeju origin, local origin, recorded 20–49, unknown age, total.
# Sum first three age bands in each row of Table 1.
rows = (
    (269,351,25+74+165,85,620),
    (53,224,30+122,0,277),
    (154,22,12+50+64,0,176),
    (7,0,2,0,7),
    (105,115,3+64+98,0,220),
    (1536,1545,88+303+407,1747,3081),
    (6727,0,143+850+1855,0,6727),
)


def totals(group):
    return tuple(map(sum,zip(*group)))


def endpoints(row, allow_missing):
    j,l,y,u,n = row
    if j+l != n or y+u > n or min(row)<0:
        raise ValueError(row)
    cap = y + (u if allow_missing else 0)
    # Pairs count local and Jeju among young. Both extrema are attainable.
    return (max(0,y-j),min(j,cap)), (min(l,cap),max(0,y-l))


def bounds(group, allow_missing):
    low,high = zip(*(endpoints(r,allow_missing) for r in group))
    return tuple(totals(x) for x in (low,high))


def report():
    if totals(rows)!=(8851,2257,271+1371+2713,1832,11108):
        raise ValueError("Column check failed")
    print("area | local/total | unknown | young local/young at lower and upper bounds")
    print("last two columns of intervals use recorded ages then allow missing ages")
    for area,group in [('east',rows[:2]),('west',rows[2:4]),
                       ('south-off',rows[4:6]),('off',rows[:6]),
                       ('off-pooled',[totals(rows[:6])]),('all',rows)]:
        j,l,y,u,n = totals(group)
        print(area,f"{l}/{n} {l/n:.2%}",u,end=" | ")
        for missing in (False,True):
            for a,b in bounds(group,missing):
                print(f"{a}/{a+b} {float(Fraction(a,a+b)):.2%}",end=" ")
            print("|",end="")
        print()


if __name__ == "__main__":
    report()
