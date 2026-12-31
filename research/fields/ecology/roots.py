"""From plant counts to options in the leanest survey rounds."""
import csv
import hashlib
import sys
from datetime import datetime
from pathlib import Path

SHA = "a11ae59cb63610632023b22c83d49de85674174a76bdbd53771114fa1a7f892c"
# Inclusive 1-based data rows, underground and aboveground blocks.
BLOCKS = {"Renosterveld": ((9,16),(23,30)), "Limestone": ((37,57),(64,81)),
          "Sand": ((88,92),(99,103)), "Strandveld": ((110,124),(131,143))}
PANEL = {"Chasmanthe aethiopica","Cyanella lutea","Cyphia digitata",
         "Ferraria crispa","Pelargonium lobatum","Watsonia meriana"}


def read(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Check raw supplement before interpreting rows")
    rows = list(csv.reader(raw.decode('latin1').splitlines()))
    data = {}
    for site, blocks in BLOCKS.items():
        data[site] = []
        for start,end in blocks:
            dates = [datetime.strptime(s,'%d/%m/%Y').date() for s in rows[start-4][1:]]
            counts = {}
            for n in range(start,end+1):
                name,*xs = rows[n-1]
                name = name.strip().replace("Chasmanthe aetiopica","Chasmanthe aethiopica")
                if len(xs)!=18 or name in counts:
                    raise ValueError(n)
                # One missing aboveground cell. Only use this block on the focal day.
                counts[name] = [int(x) if x else None for x in xs]
            data[site].append((dates,counts))
    return data


def visible(counts, i, pct=10):
    return {k for k,x in counts.items() if x[i] is not None and x[i]>0
            and 100*x[i] >= pct*max(v for v in x if v is not None)}


def options(counts, pct=10, excluded=()):
    return [set(k for k in visible(counts,i,pct) if not k.startswith(excluded))
            for i in range(18)]


if __name__ == "__main__":
    data = read(Path(sys.argv[1]).read_bytes())
    for site, ((dates,us),(other,ag)) in data.items():
        sets = options(us)
        print(site, "rows",len(us),"richness",*[len(s) for s in sets])
        print("persistent",sorted(set.intersection(*sets)))
        print("six-species panel coverage",sum(bool(s & PANEL) for s in sets))
        for pct in (0,10,25):
            for exclude in [("Watsonia ","Rhoicissus "),("Watsonia ","Rhoicissus ","Chasmanthe ")]:
                gaps = [str(d) for d,s in zip(dates,options(us,pct,exclude)) if not s]
                print("cut",pct,"omit",len(exclude),"gaps",gaps)
        if site in ("Sand","Strandveld"):
            print(dates[16],sorted(sets[16]),other[16],sorted(visible(ag,16)))
    sand, strand = (data[k][0] for k in ("Sand","Strandveld"))
    both = sorted(set(sand[0]) & set(strand[0]))
    print("same dates",len(both))
    for d in both:
        a,b = [visible(us,ds.index(d)) for ds,us in (sand,strand)]
        print(d,len(a),len(b),len(a|b),len((a|b)&PANEL))
    from itertools import combinations
    from collections import Counter
    for p in (0,10,25):
        a,b = [[visible(us,ds.index(d),p) for d in both] for ds,us in (sand,strand)]
        pooled = [x|y for x,y in zip(a,b)]
        pairs = combinations(sorted(set.union(*pooled)),2)
        print("cut",p,"gap counts under all two-species deletions",
              sorted(Counter(sum(s<=set(pair) for s in pooled) for pair in pairs).items()))
        for drop in ({"Watsonia fourcadei"},{"Rhoicissus digitata"},
                     {"Watsonia fourcadei","Rhoicissus digitata"}):
            print(sorted(drop), "gaps Sand Strandveld pooled",
                  *[sum(s<=drop for s in col) for col in (a,b,pooled)])
