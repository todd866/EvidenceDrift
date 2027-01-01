"""Python 3.11+, openpyxl 3.1.5. Pass the local supplement as the only argument.
https://pmc-oa-opendata.s3.amazonaws.com/PMC13035470.1/43018_2026_1128_MOESM3_ESM.xlsx
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import islice
from pathlib import Path
import sys

from openpyxl import load_workbook

path = Path(sys.argv[1])
assert __debug__ and sha256(path.read_bytes()).hexdigest() == (
    "90488bc52d55ac757fd1c757fda451636a0ec3722cb16d70691d5fb282d4fe3b"
)
book = load_workbook(path, read_only=True, data_only=True)
groups = [defaultdict(Counter) for _ in range(3)]
pairs, switches, identical, outcomes, totals = (Counter() for _ in range(5))
for row in islice(book.worksheets[3].values, 3, None):
    if not row[2]:
        continue
    centre, outcome = row[0], row[3]
    outcomes[outcome] += 1
    assert set(row[6:]) <= {"RC", "RR"}
    ai, first, human, u, v = [s == "RC" for s in row[6:]]
    pos = outcome != "N"
    for i, include in enumerate((pos, outcome == "M", not pos)):
        if include:
            pairs[i, v, u] += 1
    if u != v:
        switches[pos, first or ai, first or human, u] += 1
        if ai == human:
            identical[pos, u] += 1
    for arm, second, final in (("AI", ai, u), ("H", human, v)):
        keys = (first or second, (first, second), (centre, arm, first, second))
        for group, key in zip(groups, keys):
            group[key][final] += 1
        for mode, decision in zip(("either", "final", "both"), (keys[0], final, first and second)):
            totals[outcome, mode, arm] += int(decision)

assert outcomes == Counter(N=44879, M=352, CIP=136, MP=235)
for i, sheet in enumerate(book.worksheets[:3]):
    table = list(sheet.values)
    for h in (True, False):
        for a in (True, False):
            assert pairs[i, h, a] == table[5-int(h)][3-int(a)]
book.close()
losses = [sum(min(c[True], c[False]) for c in g.values()) for g in groups]
assert losses == [3713, 2293, 2293]
assert len(groups[-1]) == 16
for (_, _, first, second), c in groups[-1].items():
    assert c[first and second] > c[not (first and second)]
assert sum(switches.values()) == 1303 and sum(identical.values()) == 308
assert (identical[True, True], identical[True, False]) == (13, 7)
print("Minimum mismatches for either flag, ordered votes, votes + centre + arm", losses)
print("Final switches by positive outcome, initial AI/H flags, final AI flag", switches)
print("Same votes by positive outcome and final AI flag", identical)
for o in ("M", "CIP", "MP", "N"):
    print(o, "either, final, both (AI then H)",
          [totals[o, m, a] for m in ("either", "final", "both") for a in ("AI", "H")])
positive = [sum(totals[o, m, a] for o in ("M", "CIP", "MP"))
            for m in ("either", "final", "both") for a in ("AI", "H")]
assert positive == [473, 403, 356, 347, 323, 332]
print("Positive totals", positive)
