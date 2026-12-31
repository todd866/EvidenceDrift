"""Noncommercial aggregate analysis of Jorgensen 1980 via D-PLACE WNAI
v3.2, doi:10.5281/zenodo.17602055, CC BY-NC 4.0. See FISHSTORE.md.
"""
from collections import Counter, defaultdict
from feuds import read, NORTH, CAL

SPECIES = tuple(range(122,128))
KEYS = (*SPECIES,135,136,215,216,260,271,312,318,352,361,436)


def records():
    rows = defaultdict(dict)
    for r in read("data","701282700c3d57131c6c01a0f3112c7fb76e05b77596d801614ec5b6ac773316"):
        k, i = int(r["Var_ID"][4:]), int(r["Soc_ID"][4:])
        if k in KEYS and i in NORTH+CAL:
            v = r["Code_ID"].split("-")[-1]
            assert k not in rows[i]
            rows[i][k] = None if v == "NA" else int(v)
    assert all(rows[i].keys()==set(KEYS) for i in NORTH+CAL)
    return [[rows[i] for i in ids] for ids in (NORTH,CAL)]


def distance(x,y):
    return sum(x[k]!=y[k] for k in SPECIES)


def bounds(left,right,allowed,score):
    # Process each left record once. A bit marks a used right record.
    states = {0:(0,0)}
    for x in left:
        nxt = states.copy()
        for j,y in enumerate(right):
            bit = 1<<j
            if not allowed(x,y):
                continue
            lo,hi = score(x,y)
            for mask,(a,b) in states.items():
                if mask&bit:
                    continue
                key = mask|bit
                old = nxt.get(key,(a+lo,b+hi))
                nxt[key] = (min(a+lo,old[0]),max(b+hi,old[1]))
        states = nxt
    size = max(mask.bit_count() for mask in states)
    best = [v for k,v in states.items() if k.bit_count()==size]
    return size,min(a for a,b in best),max(b for a,b in best)


def gap(x,y,k,t):
    def flag(r,fill):
        return fill if r[k] is None else int(r[k]>=t)
    return flag(x,0)-flag(y,1),flag(x,1)-flag(y,0)


def run():
    sets = []
    for name,rows in zip(("Northwest","California"),records()):
        print(name,"all",len(rows),"over_year",sum(r[216]==4 for r in rows),
              "rank",sum(r[318]==3 for r in rows))
        high = [r for r in rows if r[135]==7 and 2<=(r[271] or 0)<=10]
        assert all(r[216]==3 and all(r[k] in (1,2) for k in SPECIES) for r in high)
        assert all((r[318]==1)==(r[312]==1) and r[318] and r[312] for r in high)
        print("selected",len(high),"kin (none,egalitarian,ranked)",
              *(sum(r[318]==j for r in high) for j in (1,2,3)))
        print("forms by rank",sorted(Counter((r[312],r[318]) for r in high).items()))
        home = [r for r in high if r[136]==5 and r[215]==3]
        print("dominant and dwelling",len(home),"no outside access",sum(r[260]==1 for r in home))
        sets.append(home)
    x,y = sets
    print("species tolerance same_owner pairs rank slavery many denied frequent_raids duels")
    for d in (6,2,1,0):
        for owner in (False,True):
            def allowed(a,b):
                return distance(a,b)<=d and (not owner or a[271]==b[271])
            spans = [bounds(x,y,allowed,lambda a,b:gap(a,b,k,t))
                     for k,t in [(318,3),(436,2),(436,3),(260,2),(361,3),(352,2)]]
            n, = {s[0] for s in spans}
            assert n
            print(d,int(owner),n,*(f"{lo}:{hi}" if i!=3 else f"{-hi}:{-lo}"
                                  for i,(_,lo,hi) in enumerate(spans)))
            if d==0 and owner:
                edges = [(a,b) for a in x for b in y if allowed(a,b)]
                print("exact edges",len(edges))
                for k in (318,436,260,361,352):
                    print(k,sorted(set((a[k],b[k]) for a,b in edges)))
    print("drop one species, owner exact")
    for skip in SPECIES:
        print(skip,*bounds(x,y,lambda a,b: a[271]==b[271] and
                           all(a[k]==b[k] for k in SPECIES if k!=skip),
                           lambda a,b:gap(a,b,318,3)))


if __name__=="__main__":
    run()
