"""Aggregate receiver returns in Barclay and Barker (2020), studies 3 and 4."""
import hashlib
from itertools import permutations
from statistics import mean, correlation
from pathlib import Path
import sys
import openpyxl

SHA = "543f2fbdcc166d45d1f3d05d29f697245224a1cc4e6959567df1dd57535e3566"


def pair_options(selected, others, restrict=True):
    # A and B paired. No assumptions about which C belongs with them.
    for pairing in permutations(others):
        if restrict and any(a[0] == b[0] for a, b in zip(selected, pairing)):
            continue
        d = [(a[1]-b[1], a[2]-b[2]) for a, b in zip(selected, pairing)]
        yield (sum(x == 0 for x,y in d), sum(x < 0 for x,y in d),
               sum(y > 0 for x,y in d), sum(y < 0 for x,y in d),
               sum(abs(y) for x,y in d))


def extend(states, options):
    return {tuple(x+y for x,y in zip(s, o)) for s in states for o in options}


def cents(x):
    assert abs(100*x-round(100*x)) < 1e-6
    return round(100*x)


def session(rows):
    assert [r[3] for r in rows] == [p+str(i) for p in "ABC" for i in range(1,4)]
    assert len({r[:3] for r in rows}) == 1
    pairs = [[], []]
    for r in rows[:6]:
        assert r[18] == r[9+r[8]] and r[17] == r[5]
        pairs[r[8]].append((r[3][0], cents(r[5]), cents(r[18])))
    c = rows[6:]
    assert sorted(cents(r[12]) for r in c) == sorted(p[2] for p in pairs[1])
    assert all(cents(r[14]) == 1000-cents(r[18])+2*cents(r[12]) for r in c)
    if rows[0][7] == "CK":
        assert sorted((cents(r[21]), cents(r[12])) for r in c) == sorted(p[1:] for p in pairs[1])
    totals = [sum(x[2] for x in group) for group in pairs]
    paid = sum(cents(r[18]) for r in c)
    net = sum(cents(r[14]) for r in c)
    return (totals[1]-totals[0], sum(totals), paid, net), [set(pair_options(pairs[1], pairs[0], flag)) for flag in (True,False)]


def report(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError("unexpected workbook")
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    states = [{(0,)*5}, {(0,)*5}]
    combined = {k: [] for k in ("RA","RK","CK")}
    donors = {k: [] for k in combined}
    print("study condition | selection increment | coin receipts | C gives | C net (lab dollars)")
    def line(study, k, values):
        assert all(3000+b+g-p == n for g,b,p,n in values)
        print(study, k, *(f"{mean(col)/300:.4f}" for col in zip(*values)))
    threshold = 0
    for i in (0, 2):
        data = list(wb.worksheets[i].iter_rows(max_col=68, values_only=True))
        for j,k in zip((0,23,46),combined):
            rows = [r[j:j+22] for r in data if r[j+7] == k]
            assert len(rows) == 54
            donors[k].extend((r[5],r[18]) for r in rows if r[8] in (0,1))
            for start in range(0,54,9):
                record, opts = session(rows[start:start+9])
                combined[k].append(record)
                if k == "CK":
                    candidates = rows[start:start+6]
                    threshold += max(sum(1-2*r[8] for r in candidates if r[5] >= cutoff)
                                     for cutoff in range(12))
                    states = [extend(s,o) for s,o in zip(states,opts)]
            line(3+i//2, k, combined[k][-6:])
    for k in combined:
        line("all", k, combined[k])
        print("donor correlation %.3f" % correlation(*zip(*donors[k])))
    gains = [r[0] for r in combined["CK"]]
    print("CK sessions positive zero negative", sum(x>0 for x in gains), gains.count(0), sum(x<0 for x in gains))
    omit = [(sum(gains)-x)/3300 for x in gains]
    print("CK leave one session out %.4f %.4f" % (min(omit),max(omit)))
    print("minimum lower choices by whole dollar thresholds", threshold)
    for name, space in zip(("AB", "any"), states):
        print(name, "published counts feasible", any(s[:2] == (7,1) for s in space))
        print("minimum lower donation choices with seven ties", min(s[1] for s in space if s[0]==7))
        for metric,col in zip(("ties","lower donation choices","higher donation choices",
                              "larger return","smaller return","oracle cents total"),
                             zip(*[(t,l,36-t-l,w,d,v) for t,l,w,d,v in space])):
            print(metric,min(col),max(col))


if __name__ == "__main__":
    report(sys.argv[1])
