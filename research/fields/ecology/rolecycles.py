"""Role constraints on reverse links across Arctic subsistence networks."""
from collections import defaultdict, Counter
from itertools import product
from random import Random
from crossreturn import DIGESTS, layers, overlap
import sys


def split(arcs):
    fixed, singles = defaultdict(set), defaultdict(set)
    for (a,b),ls in arcs.items():
        for l in ls:
            target = fixed if l in arcs.get((b,a),()) else singles
            target[l].add((a,b))
    return fixed, singles


def flexible(edges):
    # A one-way edge can reverse iff it lies on a directed cycle.
    graph = defaultdict(set)
    for a,b in edges:
        graph[a].add(b)
    result = set()
    for a,b in edges:
        seen, stack = {b}, [b]
        while stack and a not in seen:
            for c in graph[stack.pop()]:
                if c not in seen:
                    stack.append(c)
                    seen.add(c)
        if a in seen:
            result.add((a,b))
    return result


def forced(arcs):
    _, singles = split(arcs)
    rigid = defaultdict(set)
    for l, edges in singles.items():
        for pair in edges-flexible(edges):
            rigid[pair].add(l)
    assured = sum(1 for a,b in rigid if a<b and (b,a) in rigid
                  and not arcs[a,b]&arcs[b,a])
    return sum(map(len,singles.values())),sum(map(len,rigid.values())),assured



def balanced(edges):
    edges = sorted(edges)
    for mask in range(1<<len(edges)):
        chosen = [p for i,p in enumerate(edges) if (mask>>i)&1]
        if Counter(a for a,b in chosen)==Counter(b for a,b in chosen):
            yield chosen


def cross(edges, blocked):
    return sum(a<b and (b,a) in edges and (a,b) not in blocked for a,b in edges)


def census(fixed, singles):
    options = []
    counts = Counter(p for edges in singles.values() for p in edges)
    for edges in singles.values():
        changing = flexible(edges)
        if changing:
            options.append(list(balanced(changing)))
    blocked = set().union(*fixed.values())
    hist = Counter()
    for switches in product(*options):
        sample = counts.copy()
        for chosen in switches:
            for a,b in chosen:
                sample[a,b] -= 1
                sample[b,a] += 1
        hist[cross(+sample,blocked)] += 1
    return sorted(hist.items())


def swap(edges, forbidden, rng, steps):
    # Reverse proposal has equal probability. Invalid proposals stay put.
    seq = sorted(edges)
    n = len(seq)
    if n < 2:
        return 0
    accepted = 0
    for _ in range(steps):
        i,j = rng.randrange(n),rng.randrange(n)
        a,b = seq[i]
        c,d = seq[j]
        if a==c or b==d or a==d or c==b:
            continue
        if any(p in edges or p in forbidden for p in ((a,d),(d,a),(c,b),(b,c))):
            continue
        edges.remove((a,b))
        edges.remove((c,d))
        seq[i],seq[j] = (a,d),(c,b)
        edges.update((seq[i],seq[j]))
        accepted += 1
    return accepted


def outcomes(state,blocked):
    counts = Counter(tuple(sorted(p)) for e in state.values() for p in e if p not in blocked)
    return cross(set().union(*state.values()),blocked), sum(n>=2 for n in counts.values())


def walk(fixed, singles, seed, samples=50):
    rng = Random(seed)
    state = {l:e.copy() for l,e in singles.items()}
    blocked = set().union(*fixed.values())
    result = []
    for i in range(samples+1):
        for l in sorted(state):
            e = state[l]
            swap(e,fixed.get(l,()),rng,len(e)*(20 if i==0 else 2))
        if i:
            result.append(outcomes(state,blocked))
    return result


def main(path):
    for name in DIGESTS:
        arcs = layers(path,name)
        fixed,singles = split(arcs)
        print(name,"observed cross and eligible",*outcomes(singles,set().union(*fixed.values())))
        print("single, rigid, forced pairs",*forced(arcs))
        print("fixed partners (pairs, configurations)",census(fixed,singles))
        for seed in [17,43,91]:
            values = walk(fixed,singles,seed)
            x,y = zip(*values)
            print("seed, cross min/mean/max, eligible min/mean/max, pooled proportion",
                  seed,min(x),sum(x)/len(x),max(x),min(y),sum(y)/len(y),max(y),
                  f"{sum(x)/sum(y):.4f}")


if __name__=="__main__":
    main(sys.argv[1])
