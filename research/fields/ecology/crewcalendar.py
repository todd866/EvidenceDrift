"""Synthetic calendars. All names, rosters and pair assignments are invented."""
from collections import Counter
from itertools import combinations
from math import comb


def calendar(n, mixed_last=None):
    # Number of two-day rounds per block in which paired teams sail apart.
    assert 0 <= n <= 21
    days = [[] for _ in range(88)]
    links = set()
    for block in range(6):
        a,b,c,d = [tuple(range(i,i+8)) for i in range(32*block,32*block+32,8)]
        mixed = [x[j:j+4]+y[j:j+4] for x,y in [(a,b),(c,d)] for j in (0,4)]
        links.update((x,y) for m in mixed for x in m[:4] for y in m[4:])
        if mixed_last is not None:
            assert n == 14
            for j in range(7):
                early = 7*(block//2)+j
                days[early].extend([a,b,c,d] if mixed_last else mixed)
                days[early+67].extend(mixed if mixed_last else [a,b,c,d])
            slots = sorted(21+(j+block*7)%46 for j in range(28))
            for i,t in enumerate(slots):
                days[t].extend((a,c) if i%2==0 else (b,d))
            continue
        for j in range(7):
            days[7*(block//2)+j].extend(mixed)
        slots = sorted(21+(j+block*11)%67 for j in range(42))
        for i in range(21):
            first,second = ((a,c),(b,d)) if i<n else ((a,b),(c,d))
            days[slots[2*i]].extend(first)
            days[slots[2*i+1]].extend(second)
    # Fill remaining launches with 23 regulars, 85 other identified
    # participants and placeholders for 90 unlinked observations.
    offsets = [192,215,300]
    for j in range(235):
        crew = []
        for k,(total,size) in enumerate([(673,23),(731,85),(90,90)]):
            crew.extend(offsets[k]+i%size for i in range(j*total//235,(j+1)*total//235))
        days[j*88//235].append(tuple(crew))
    return days, links


def audit(days):
    trips = [crew for day in days for crew in day]
    assert len(days)==88 and all(days) and len(trips)==907
    for day in days:
        flat = [x for crew in day for x in crew]
        assert len(flat)==len(set(flat))
    counts = Counter(x for crew in trips for x in crew)
    assert set(counts)==set(range(390)) and sum(counts.values())==6870
    assert sum(counts[i] for i in range(300))==6780
    assert sum(counts[i] for i in range(215))==6049 and min(counts[i] for i in range(215))>=6
    edges = Counter(pair for crew in trips for pair in combinations(sorted(crew),2))
    return counts,edges,[sorted(map(len,day)) for day in days]


def timing(days,links):
    attendance = [set() for _ in range(390)]
    shared = {e:set() for e in links}
    for t,day in enumerate(days):
        for crew in day:
            for x in crew:
                attendance[x].add(t)
            for pair in combinations(sorted(crew),2):
                if pair in links:
                    shared[pair].add(t)
    def row(x,y):
        only = attendance[x]-attendance[y]
        first,last = min(shared[x,y]),max(shared[x,y])
        return (len(shared[x,y]), len(only), len(attendance[y]-attendance[x]),
                sum(t<first for t in only), sum(t>last for t in only))
    return Counter(row(*e) for e in links)


def repeated(n,p):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(2,n+1))


def main():
    def rosters(days):
        return Counter(tuple(sorted(c)) for day in days for c in day)
    inventory = rosters(calendar(0)[0])
    baseline = audit(calendar(0)[0])
    print("days launches slots matched regular slots | focal pairs shared days")
    print(88,907,6870,6780,6049,"|",384,7)
    print("split rounds | discordant pair-days | probability of >=2 chances EACH way")
    print("independent per-day chance 0.1 0.3 0.5")
    for n in range(22):
        days,links = calendar(n)
        assert audit(days)==baseline
        assert rosters(days) == inventory
        assert timing(days,links)=={(7,n,n,0,n):384}
        assert timing(days[::-1],links)=={(7,n,n,n,0):384}
        print(n,384*2*n,*(f"{repeated(n,p)**2:.6f}" for p in (.1,.3,.5)))
    early,links = calendar(14,False)
    late,_ = calendar(14,True)
    assert audit(early) == audit(late)
    assert rosters(early) == rosters(late) == inventory
    assert [sorted(x for c in d for x in c) for d in early] == [sorted(x for c in d for x in c) for d in late]
    assert audit(early)[:2] == baseline[:2]
    for first,roster in [(True,early),(False,late)]:
        result = timing(roster,links)
        assert result == {(7,14,14,0 if first else 14,14 if first else 0):384}
        print("mixed first",first,"shared, either alone, first alone before and after, pairs",*next(iter(result)),len(links))
    print("launches per day",min(map(len,days)),max(map(len,days)))
    print("crew sizes",sorted(Counter(map(len,(c for day in days for c in day))).items()))


if __name__ == "__main__":
    main()
