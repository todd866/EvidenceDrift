"""Read O'Bryan et al. supplementary Table 4 locally. Emit only aggregates."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile


def read(path):
    with zipfile.ZipFile(path) as doc:
        root = ET.fromstring(doc.read("word/document.xml"))
    table = root.findall(".//{*}tbl")[-1]
    animals = []
    for row in table.findall("{*}tr")[1:]:
        ident, trial, order, side, approach, feed = [
            "".join(t.text or "" for t in c.findall(".//{*}t")).strip()
            for c in row.findall("{*}tc")]
        if ident:
            animals.append({})
        assert trial not in animals[-1]
        assert approach in ("Left", "Right") and feed in ("Left", "Right")
        assert side in (("Left", "Right") if trial in ("RG", "Control") else ("NA",))
        animals[-1][trial] = (side, approach, feed)
    assert len(animals) == 12
    assert all(set(a) == {"Training 1","Training 2","RG","Control","Silence"} for a in animals)
    return animals


def exact(right, slots, draws=3):
    """Count assignments of slots right speakers and one baseline choice per animal."""
    d = Counter({(0, 0): 1})
    for r in right:
        nxt = Counter()
        for (used, matches), count in d.items():
            for speaker, weight in [(1, r), (0, draws-r)]:
                nxt[used+speaker, matches+1] += weight*count
                nxt[used+speaker, matches] += (draws-weight)*count
        d = nxt
    return [d[slots, i] for i in range(len(right)+1)]


def paired(a, b):
    x = sum(u and not v for u,v in zip(a,b))
    y = sum(v and not u for u,v in zip(a,b))
    p = sum(comb(x+y,i) for i in range(min(x,y)+1)) * 2 / 2**(x+y)
    return x, y, min(p, 1.0)


def analyse(animals):
    base = [sum(a[t][1]=="Right" for t in ("Training 1","Training 2","Silence"))
            for a in animals]
    print("Nonstimulus right choices 0..3", [base.count(i) for i in range(4)])
    events = {}
    for trial in ("RG","Control","Silence"):
        rows = [a[trial] for a in animals]
        approach = [a==(s if s!="NA" else "Right") for s,a,f in rows]
        feed = [f==(s if s!="NA" else "Right") for s,a,f in rows]
        switch = [a!=f for s,a,f in rows]
        events[trial] = approach, feed, switch
        print(trial, "both, approach only, feed only, neither",
              [list(zip(approach,feed)).count(k) for k in [(1,1),(1,0),(0,1),(0,0)]])
        if trial == "Silence":
            continue
        slots = sum(s=="Right" for s,a,f in rows)
        for label, right, draws in [("baseline",base,3),
                                    ("fixed",[int(a=="Right") for s,a,f in rows],1)]:
            hist = exact(right, slots, draws)
            assert sum(hist)==comb(len(rows),slots)*draws**len(rows)
            tail = Fraction(sum(hist[sum(approach):]), sum(hist))
            print(label, hist, "upper", tail, "doubled", f"{min(1,2*float(tail)):.6f}")
        if trial == "RG":
            p = float(Fraction(sum(exact(base, slots)[10:]),comb(12,slots)*3**12))
            print("Pr(at most 23 hits in 1000)",
                  round(sum(comb(1000,i)*p**i*(1-p)**(1000-i) for i in range(24)),6))
        print("approach vs feed", paired(approach, feed))
    for k,label in enumerate(("approach","feed","switch")):
        print(label, "RG vs control", paired(events["RG"][k], events["Control"][k]))
    print("switch RG vs silence", paired(events["RG"][2], events["Silence"][2]))
    for trial in ("RG","Control","Silence"):
        print(trial, "switch among RG switchers",
              sum(x and y for x,y in zip(events["RG"][2],events[trial][2])))


if __name__ == "__main__":
    analyse(read(Path(sys.argv[1])))
