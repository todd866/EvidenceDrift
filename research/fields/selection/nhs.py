"""Audit England annual Talking Therapies totals. Supply the official zip."""
import csv
import hashlib
import io
import sys
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

SHA = "f485f64d099dac748f0e775a6c0795afa5b9c26f75e679bda685e4611d6911cc"
source = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(source).hexdigest() != SHA:
    raise ValueError("Annual release changed. Review definitions before updating.")
boards = {}
national = []
with ZipFile(io.BytesIO(source)) as archive:
    with archive.open("psych-ther-ann-rep-csv-2024-25-main2.csv") as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, encoding="cp1252")):
            kind, code = row["OrgType"], row["OrgCode"]
            if row["VariableType"] != "Total" or kind not in ("England", "ICB"):
                continue
            if kind == "ICB" and code == "UNKNOWN":
                continue
            f, b, s, r, a = (int(row["Count_" + key]) for key in (
                "FinishedCourseTreatment", "NotAtCaseness", "Recovery",
                "ReliableRecovery", "AtCaseness"))
            d = f - b
            assert 0 <= r <= s <= d and d > 10
            if kind == "England":
                national.append((d, s, r, d-a))
            else:
                assert code not in boards
                boards[code] = d, s, r
(d, s, r, residual), = national
assert len(boards) == 42
print("England base, recovered, reliable, base minus at-caseness", *national[0])
print("rates, difference in referrals, share of recoveries", 100*s/d, 100*r/d,
      s-r, 100*(s-r)/s)
for t in (47, 48, 50):
    # Each count may differ by e. The denominator uses two counts.
    def flips(e):
        return sorted(k for k, (n, x, y) in boards.items()
                      if 100*(x-e) >= t*(n+2*e) and 100*(y+e) < t*(n-2*e))
    print(t, "pass counts", *(sum(100*v[i] >= t*v[0] for v in boards.values())
                              for i in (1, 2)), "flips e=0,2,5",
          *(len(flips(e)) for e in (0, 2, 5)))
    if t == 50:
        print("robust at e=2", *flips(2))

def higher(a, b, i, e):
    return (a[i]-e)*(b[0]-2*e) > (b[i]+e)*(a[0]+2*e)

for e in (0, 2, 5):
    swaps = [(i, j) for pair in combinations(boards, 2)
             for i, j in (pair, pair[::-1])
             if higher(boards[i], boards[j], 1, e)
             and higher(boards[j], boards[i], 2, e)]
    print("rank reversals", e, len(swaps), swaps[:3])
