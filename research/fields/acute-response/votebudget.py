"""Use the same local supplement and environment as arbitrate.py.
https://pmc-oa-opendata.s3.amazonaws.com/PMC13035470.1/43018_2026_1128_MOESM3_ESM.xlsx
"""
from collections import Counter, defaultdict
from fractions import Fraction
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
cells = defaultdict(Counter)
for row in islice(book.worksheets[3].values, 3, None):
    if not row[2]:
        continue
    centre, outcome = row[0], row[3]
    ai, first, human, u, v = row[6:]
    assert outcome in ("M", "CIP", "MP", "N")
    assert set(row[6:]) <= {"RC", "RR"}
    for arm, second, final in (("AI", ai, u), ("H", human, v)):
        c = cells[arm, centre, first, second]
        c["n"] += 1
        c["r"] += int(final == "RC")
        c[outcome] += 1
        c["hit", outcome] += int(final == "RC")
book.close()
assert len(cells) == 16


def best(group, budget):
    # Oracle allocation across vote cells, uniform selection within a cell.
    score = Fraction()
    for c in sorted(group, key=lambda x: Fraction(x["N"], x["n"])):
        used = min(budget, c["n"])
        score += Fraction(used * (c["n"] - c["N"]), c["n"])
        budget -= used
    assert budget == 0
    return score


for arm in ("AI", "H"):
    group = [c for k, c in cells.items() if k[0] == arm]
    budget = sum(c["r"] for c in group)
    assert sum(c["n"] for c in group) == 45602
    assert budget == (1787 if arm == "AI" else 1926)
    for centre in (1, 2, None):
        subset = [c for k, c in cells.items() if k[0] == arm and centre in (None, k[1])]
        volume = sum(c["r"] for c in subset)
        print(arm, centre, volume, "actual and expected by M, CIP, MP")
        for outcomes in (["M"], ["CIP"], ["MP"], ["M", "CIP", "MP"]):
            hits = sum(c["hit", o] for c in subset for o in outcomes)
            expected = sum(Fraction(c["r"] * c[o], c["n"]) for c in subset for o in outcomes)
            print(hits, round(float(expected), 3))
        print("oracle", round(float(best(subset, volume)), 3))
    print("at 1787 and 1926", [round(float(best(group, b)), 3) for b in (1787, 1926)])

# Independently bound any fractional allocation at the same budget.
# For every threshold t, sum x_i p_i <= B*t + sum n_i max(p_i-t,0).
for arm, b, observed in (("AI", 1787, 356), ("H", 1926, 347)):
    g = [c for k, c in cells.items() if k[0] == arm]
    rates = [(c["n"], 1 - Fraction(c["N"], c["n"])) for c in g]
    for budget in (1787, 1926):
        upper = min(budget*t + sum(n*max(p-t, 0) for n, p in rates) for _, t in rates)
        assert upper == best(g, budget)
    assert sum(c["r"] - c["hit", "N"] for c in g) == observed
    for labels in (("M",), ("CIP", "MP")):
        mean = variance = actual = 0
        for c in g:
            n, r = c["n"], c["r"]
            p = Fraction(sum(c[o] for o in labels), n)
            actual += sum(c["hit", o] for o in labels)
            mean += r*p
            variance += r*p*(1-p)*(n-r)/(n-1)
        print(arm, labels, "observed, shuffle mean, shuffle SD",
              actual, round(float(mean), 4), round(float(variance)**0.5, 4))
