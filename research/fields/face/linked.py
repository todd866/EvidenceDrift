"""Aggregate comparison of named archaeological specimens only."""
import hashlib
import subprocess
from fractions import Fraction as Q
from itertools import combinations
from statistics import mean
from archshare import source

EARLY = ("Djebel Irhoud 1", "Skhul V", "Djebel Qafzeh 6")
LATE = ("Cro Magnon 1", "Predmost III", "Chancelade", "Upper Cave")


def select(rows, cast):
    keep = {}
    for r in rows:
        key, origin = r["Tribe"], r["Origin"]
        if key not in EARLY + LATE:
            continue
        if key == "Skhul V":
            assert origin in ("TEST CAST", "ORIGINAL")
            if cast != ("CAST" in origin):
                continue
        if key == "Upper Cave":
            assert "101 Zhoukoudian" in origin
        if key in LATE or key == "Djebel Irhoud 1":
            assert "CAST" in origin
        assert key not in keep
        a, g, w = [int(r[k]) for k in ("SOS", "GLS", "XFB")]
        keep[key] = (Q(a), Q(g), Q(w), Q(1000*a,w), Q(1000*g,w), Q(1000*(a+g),w))
    assert set(keep) == set(EARLY + LATE)
    return keep


def avg(d, keys):
    return tuple(map(mean,zip(*(d[k] for k in keys))))


def gap(d, early, late):
    return tuple(a-b for a,b in zip(avg(d, early), avg(d, late)))


def report(d):
    def fmt(xs):
        return " ".join(f"{float(x):.3f}" for x in xs)
    contrast = gap(d, EARLY, LATE)
    print("early", fmt(avg(d, EARLY)))
    print("late", fmt(avg(d, LATE)))
    print("difference", fmt(contrast))
    assert contrast[3]+contrast[4] == contrast[5]
    omit = [gap(d, set(EARLY)-{k}, set(LATE)-{k}) for k in d]
    print("omit one minimum", fmt(map(min,zip(*omit))))
    print("omit one maximum", fmt(map(max,zip(*omit))))
    double = [gap(d, set(EARLY)-{e}, set(LATE)-{l}) for e in EARLY for l in LATE]
    print("omit one each minimum", fmt(map(min,zip(*double))))
    print("omit one each maximum", fmt(map(max,zip(*double))))
    perm = [gap(d, e, set(d)-set(e)) for e in combinations(d,3)]
    print("absolute gaps at least observed /",len(perm),
          *(sum(abs(v[i]) >= abs(x) for v in perm) for i,x in enumerate(contrast)))
    print("early larger /12", *(sum(d[e][i]>d[l][i] for e in EARLY for l in LATE)
                               for i in range(6)))
    print("early tied /12", *(sum(d[e][i]==d[l][i] for e in EARLY for l in LATE)
                              for i in range(6)))


def workbook():
    import xlrd
    data = subprocess.check_output(["curl", "-fsSL", "--max-time", "90", "--retry", "2",
                                    "https://volweb.utk.edu/~auerbach/HowellTest.xls"])
    assert hashlib.sha256(data).hexdigest() == "16f46383abb3a2c4c9959b3b3e9edd3214f394a2ef7fc4b14a46f35ecf956a3d"
    sheet = xlrd.open_workbook(file_contents=data).sheet_by_index(0)
    return [dict(zip(sheet.row_values(0), sheet.row_values(i))) for i in range(1, sheet.nrows)]


if __name__ == "__main__":
    rows = list(source("HowellTest",raw=True))
    other = workbook()
    assert len(rows) == len(other) == 524
    print("two formats checked, 524 entries each")
    # Table 1 sums of three and four rounded index values, in tenths.
    print("published subset means", round(4938/30, 3), round(3899/40, 3))
    for cast in (False,True):
        print("Skhul V cast",cast,"SOS GLS XFB scaled_arch scaled_midline index")
        d = select(rows, cast)
        assert d == select(other, cast)
        report(d)
