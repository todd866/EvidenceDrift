"""Reanalyse only behavioural matrices from PeerJ 4271."""
import csv
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import mean
import sys

HASHES = {
    13: "5e03e262b4e29d2ea2c011719ab3a17524c89f0168638a0132fe44e0a34e7b71",
    14: "d726ad03261eed4aff08e8d21027687985b725f351f714704b93be00634c12fc",
    15: "b6d823b3238ea5314d84b1f027dfbf6215d5e86b06c20b7b8244e1aedaca5a65",
    17: "a1af2fca1118096c2d60bf33415e9a5178eb9550e4818e13fd71adfc0b64c92a",
    18: "01c2b756dd88ae2364cc0e8d501b4d9e1b396c3d3662d867ee269416dd7fbba9",
    19: "18cb71bc0ff8a76406582896c7167696682f29618f9d602ac87b5e6ae36095ff",
    21: "12f6e14db1cb767f7fba84bff0bb296813261d7afe53896842fd6651bee17b4a",
    22: "df7685b08272a54f52789e874ec9dcf6b1dea4e51c2f287756c0524e659e04bd",
    23: "65e826bf0d64a76f6205e282ce9179f63df33bd3742d76c9e47c96630736022d",
}


def read(folder, num):
    f = Path(folder)/f"b{num}"
    if sha256(f.read_bytes()).hexdigest()!=HASHES[num]:
        raise ValueError(num)
    with f.open() as stream:
        head,*rows = csv.reader(stream)
    assert head[1:]==[r[0] for r in rows] and len(set(head[1:]))==len(rows)
    m = [list(map(int,r[1:])) for r in rows]
    assert all(len(r)==len(m) and min(r)>=0 for r in m)
    assert all(m[i][j]==m[j][i] for i,j in combinations(range(len(m)),2))
    return head[1:],m


def residual(n,pairs,values):
    # Subtract least-squares fitted sums of two animal effects, complete graph.
    totals = [0]*n
    for (i,j),v in zip(pairs,values):
        totals[i]+=v
        totals[j]+=v
    s = sum(values)/(n-1)
    fit = [(t-s)/(n-2) for t in totals]
    return [v-fit[i]-fit[j] for (i,j),v in zip(pairs,values)]


def slope(mats, ids, threshold, adjust):
    pairs = list(combinations(range(len(ids)),2))
    def vector(m,cut):
        return residual(len(ids),pairs,[int(m[ids[i]][ids[j]]>=cut) for i,j in pairs])
    g,h,a = [vector(m,c) for m,c in zip(mats,(threshold,1,1))]
    dot = lambda x,y: sum(u*v for u,v in zip(x,y))
    if adjust:
        b = dot(g,h)/dot(h,h)
        g = [x-b*y for x,y in zip(g,h)]
    return dot(g,a)/dot(g,g)


def report(folder):
    for group,start in enumerate((13,17,21),1):
        headers,mats = zip(*(read(folder,j) for j in range(start,start+3)))
        assert headers[0]==headers[1]==headers[2]
        ids = list(range(len(headers[0])))
        obs = [tuple(m[i][j] for m in mats) for i,j in combinations(ids,2)]
        print("group",group,"animals",len(ids),"pairs",len(obs))
        print("groom count | pairs | any aggression | proportion | mean aggression")
        for low,high in [(0,0),(1,10000),(1,1),(2,4),(5,10000),(10,10000)]:
            v = [a for g,h,a in obs if low<=g<=high]
            print(low,high if high<10000 else "+",len(v),sum(x>0 for x in v),
                  "%.4f %.4f"%(mean(x>0 for x in v),mean(v)))
        ratio = mean(a for g,h,a in obs if g)/mean(a for g,h,a in obs if not g)
        print("exposure multiplier to equalize mean rates, ratio at double exposure",
              f"{ratio:.4f} {ratio/2:.4f}")
        print("huddling and grooming with aggression / total",
              sum(bool(g and h and a) for g,h,a in obs),sum(bool(g and h) for g,h,a in obs))
        print("groom threshold | raw difference | animal effects | plus huddle | omit one range (pp)")
        for t in (1,5,10):
            raw = mean(a>0 for g,h,a in obs if g>=t)-mean(a>0 for g,h,a in obs if g<t)
            omit = [slope(mats,ids[:i]+ids[i+1:],t,True) for i in ids]
            print(t,*(f"{v*100:.2f}" for v in (raw,slope(mats,ids,t,False),
                                               slope(mats,ids,t,True),min(omit),max(omit))))


if __name__=="__main__":
    report(sys.argv[1])
