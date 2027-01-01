"""Published Taï counts and aggregate Alaska network overlap."""
from collections import defaultdict, Counter
from hashlib import sha256
from pathlib import Path
import sys

DIGESTS = {
    "Kaktovi": "46d3d39688ed02fe0238ee3cb8f8854a33593ebeb83dd7a58fb8da11475e840c",
    "Venetie": "55b8469203331d659638c223945e2986035ab217444d5768cf94e232deeab7c1",
    "Wainwright": "a09d82fe09dc8f4752b537782709a420c7b7734c3220a3526d884271bc91c252",
}


def min_hits(n, pct):
    # Include endpoints within half a percentage point of the display.
    lo = (n*(2*pct-1)+199)//200
    return lo if 200*lo <= n*(2*pct+1) else None


def shared_lower():
    return min(a+b for n in range(11,719-175)
               if (a:=min_hits(n,62)) is not None
               and (b:=min_hits(718-n,35)) is not None)


def layers(path, name):
    data = (Path(path)/(name+".edges")).read_bytes()
    if sha256(data).hexdigest()!=DIGESTS[name]:
        raise ValueError(name)
    arcs = defaultdict(set)
    for row in data.splitlines():
        i,l,j,k,w = row.split()
        assert float(w)>0
        if l!=k:
            assert i==j
            continue
        assert i!=j
        arcs[i,j].add(l)
    return arcs


def overlap(arcs):
    # Count unordered associated pairs, then distinguish directions by layer.
    pairs = {tuple(sorted(pair)) for pair in arcs}
    counts = Counter()
    expected = 0.
    for i,j in pairs:
        x,y = arcs.get((i,j),set()),arcs.get((j,i),set())
        if x&y:
            counts["same"]+=1
        else:
            counts["cross" if x and y else "one"]+=1
            expected += 1-2**(1-len(x|y))
    return counts, expected


def main(path):
    print("Tai nonbond sharing pairs at least",89-11,"of",89)
    print("conditional event rate %.4f, minimum hits for two rounded rates %d" %
          (245/718,shared_lower()))
    print("Alaska nodes observed, layers, pairs, same, cross only, one way, fair orientation mean cross only")
    for name in DIGESTS:
        arcs = layers(path,name)
        counts,expected = overlap(arcs)
        print(name,len({i for pair in arcs for i in pair}),len(set.union(*arcs.values())),
              sum(counts.values()),counts["same"],counts["cross"],counts["one"],f"{expected:.2f}")


if __name__=="__main__":
    main(sys.argv[1])
