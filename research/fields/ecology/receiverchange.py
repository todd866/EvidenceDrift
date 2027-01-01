"""Within-receiver changes, visible random assignment to visible choice."""
from collections import Counter
import hashlib
from itertools import permutations
from pathlib import Path
from statistics import correlation, mean
import sys
import openpyxl
from openpyxl.utils.datetime import from_excel
from partnergain import SHA, cents, session


def contrasts(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError("unexpected workbook")
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    def day(d):
        return from_excel(d, wb.epoch) if isinstance(d,(int,float)) else d
    for i in [0,2]:
        rows = [r for r in wb.worksheets[i].iter_rows(max_col=68, values_only=True)
                if r[30] == "RK" and r[53] == "CK"]
        assert len(rows) == 54
        for start in range(0,54,9):
            rk, ck = [[r[j:j+22] for r in rows[start:start+9]] for j in (23,46)]
            for block in (rk, ck):
                session(block)
                assert sorted((cents(r[21]), cents(r[12])) for r in block[6:]) == sorted(
                    (cents(r[5]), cents(r[18])) for r in block[:6] if r[8])
            assert all(a[1:4] == b[1:4] for a,b in zip(rk,ck))
            assert day(rk[0][0]) == day(ck[0][0])
            absolute = [[tuple(cents(r[k]) for k in (21,18,12,14)) for r in b[6:]]
                        for b in (rk, ck)]
            yield absolute, ck[0][4] > rk[0][4], [
                tuple(cents(b[k])-cents(a[k]) for k in (21,18,12,14))
                for a,b in zip(rk[6:],ck[6:])]


def centered(x):
    return [len(x)*v-sum(x) for v in x]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def reference(blocks):
    # All permutations of three receiver labels per session, including multiplicity.
    freq = Counter({0:1})
    observed = xx = yy = 0
    for a,b in blocks:
        x,y = centered(a), centered(b)
        observed += dot(x,y)
        xx += dot(x,x)
        yy += dot(y,y)
        scores = Counter(dot(x,p) for p in permutations(y))
        nxt = Counter()
        for v,n in freq.items():
            for w,m in scores.items():
                nxt[v+w] += n*m
        freq = nxt
    assert sum(freq.values()) == 6**len(blocks)
    tail = sum(n for v,n in freq.items() if abs(v)>=abs(observed))
    return observed/(xx*yy)**.5, observed/xx, tail, sum(freq.values())


def errors(blocks, skip):
    train = [pair for i, block in enumerate(blocks) if i != skip for pair in zip(*block)]
    x,y = zip(*train)
    mx,my = mean(x),mean(y)
    slope = dot(centered(x),centered(y)) / dot(centered(x),centered(x))
    return tuple(sum((b-my-beta*(a-mx))**2 for a,b in zip(*blocks[skip]))
                 for beta in (0,slope))


def report(path):
    sessions = list(contrasts(path))
    assert len(sessions)==12
    print("subset | n | C gives more same less | mean change charity, C gives, partner sends, C balance | r")
    for label,group in [("all", sessions), ("study3",sessions[:6]), ("study4",sessions[6:]),
                        ("choice-before-RK",[s for s in sessions if not s[1]]),
                        ("choice-after-RK",[s for s in sessions if s[1]])]:
        rows = [r for _,_,b in group for r in b]
        x,y,z,n = zip(*rows)
        assert all(2*c-b == d for a,b,c,d in rows)
        print(label,len(rows),sum(t>0 for t in y),y.count(0),sum(t<0 for t in y),
              *(f"{mean(col)/100:.4f}" for col in (x,y,z,n)), f"{correlation(x,y):.4f}")
        if label == "all":
            print("rows charity + 0 - | columns C gives + 0 -")
            for sign in [1,0,-1]:
                print(*(sum((a>0)-(a<0)==sign and (b>0)-(b<0)==k for a,b in zip(x,y))
                        for k in [1,0,-1]))
    print("session centered x,y | r slope abs-tail total fraction | r omitting one session min max")
    for label, rows in [("change",[s[2] for s in sessions]),
                        ("RK",[s[0][0] for s in sessions]), ("CK",[s[0][1] for s in sessions])]:
        for j,k in [(0,1),(0,2),(1,2)]:
            blocks = [([r[j] for r in b],[r[k] for r in b]) for b in rows]
            r,s,t,m = reference(blocks)
            omit = [correlation(*[[v for i,b in enumerate(blocks) if i!=skip
                                   for v in centered(b[col])] for col in (0,1)])
                    for skip in range(len(blocks))]
            base,fit = zip(*(errors(blocks,i) for i in range(len(blocks))))
            print(label,j,k,f"{r:.4f} {s:.4f}",t,m,f"{t/m:.6f}",f"{min(omit):.4f} {max(omit):.4f}")
            print("held out RMSE mean, linear, sessions improved",
                  *(f"{(sum(v)/36)**.5/100:.3f}" for v in (base,fit)),
                  sum(a>b for a,b in zip(base,fit)))


if __name__ == "__main__":
    report(sys.argv[1])
