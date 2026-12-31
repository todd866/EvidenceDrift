"""Reconcile published ONS coefficients. No individual records are read."""
import hashlib
import sys
from pathlib import Path
from decimal import Decimal
from io import BytesIO
import openpyxl

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "5f653b392913f2511cb8ecf33da6b1d0446439b8dd077d5cff5c0920831883c9":
    raise ValueError("Inspect changed ONS release before updating")
book = openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True)
before, after = range(-4, 0), range(1, 8)
def table(k):
    return list(book[f"Table {k}"].values)

for k, first in [(1,6),(31,5)]:
    ages = table(k)[first:first+4]
    assert [a[1] for a in ages] == ["25-34","35-44","45-54","55-60"]
    print(k, [sum(int(a[col].split()[0]) for a in ages) for col in (2,3)])

def series(k):
    t = table(k)
    assert "Time since first therapy" in t[5][0]
    out = {}
    for yr, val, se, p, lo, hi, *_ in t[6:17]:
        assert lo <= val <= hi
        out[yr] = tuple(Decimal(str(x)) for x in (val, lo, hi))
    assert list(out) == [*before, *after]
    return out

def side(x):
    return int(x[1] > 0) - int(x[2] < 0)

for a,b,c in [(2,29,32),(3,30,33)]:
    weighted, plain, symptom = map(series,(a,b,c))
    print("Tables",a,b,c)
    for k, data in [(a,weighted),(b,plain),(c,symptom)]:
        pre = [data[t] for t in before]
        print(k,"pre mean absolute coefficient", sum(abs(x[0]) for x in pre)/4,
              "pre intervals excluding zero",sum(bool(side(x)) for x in pre),
              "post intervals above zero",sum(side(data[t])==1 for t in after))
    print("opposite estimates", [t for t in after if weighted[t][0]*plain[t][0]<0])
    print("opposite intervals", [t for t in after if side(weighted[t])*side(plain[t])<0])
    for t in after:
        print(t, *[tuple(map(float,d[t])) for d in (weighted,plain,symptom)])

# Rebuild the separate response analysis denominator from the completion table.
def pair(row):
    return tuple(int(x.replace(",", "").split()[0]) for x in row[2:4])

cells = {r[1]: pair(r) for r in table(1)[92:97]}
yes = tuple(map(sum, zip(cells["Improvement"], cells["Recovery"])))
no = tuple(map(sum, zip(cells["No change"], cells["Deterioration"])))
missing = cells["Missing or not stated"]
assert tuple(map(sum, zip(yes,no,missing))) == pair(table(1)[97])
assert (sum(yes),sum(no)) == pair(table(31)[91])
print("completion, noncompletion by category", yes, no, missing)
print("discordant among classified", no[0]+yes[1], sum(yes)+sum(no))
print("noncompletion share among responders", yes[1]/sum(yes))
