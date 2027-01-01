"""MRLN baseline audit. Inputs BMJ.xlsx, maoy072133.ww2.pdf and Poppler pdftotext."""

from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
from sys import argv
from collections import Counter
import xml.etree.ElementTree as ET

f = Path(argv[1])
assert (
    sha256(f.read_bytes()).hexdigest()
    == "ebece8265c8d98d9cf6f47db5bf33bef9250f1020c58e67909ad0dcd06e45a9c"
)
z = ZipFile(f)
strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]


def read(i):
    for row in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).findall(
        ".//{*}row"
    ):
        out = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v is not None:
                out[cell.get("r").rstrip("0123456789")] = (
                    strings[int(v)] if cell.get("t") == "s" else v
                )
        if out:
            yield out


import re, subprocess
from scoregrid import feasible, possible, selftest

selftest()
h, *rows = read(2)
assert len(rows) == len({r["A"] for r in rows}) == 568

pdf = Path(argv[2])
assert (
    sha256(pdf.read_bytes()).hexdigest()
    == "f1bce94faf255835a25e8a80e71aa3c34cc25cd4f4ce63c098684face3f7d34b"
)
text = subprocess.check_output(
    ["pdftotext", "-f", "23", "-l", "23", "-layout", str(pdf), "-"], text=True
)
stats = re.findall(
    r"(?m)^ *([^\n]+?) +(\d+\.\d) +\((\d+\.\d)\) +(\d+\.\d) +\((\d+\.\d)\)", text
)
assert len(stats) == 33, len(stats)
assert [
    r[0].strip() for r in stats
] == "Global health status|Physical functioning|Role functioning|Emotional functioning|Cognitive functioning|Social functioning|Fatigue|Nausea and vomiting|Pain|Dyspnoea|Insomnia|Appetite loss|Constipation|Diarrhoea|Financial difficulties|Pain|Swallowing|Sense problems|Speech problems|Trouble social eating|Trouble social contact|Lower libido|Teeth|Open mouth|Dry mouth|Sticky saliva|Coughing|Felt ill|Pain killers|Nutrition supplement|Feeding tube|Weight loss|Weight gain".split(
    "|"
)
cols = "DI CZ DA DB DC DD DG DL DJ DE DF DK DM DN DH EE EF EG EH EI EJ EK EL EM EN EO EP EQ ER ES ET EU EV".split()
ks = (
    [12, 15, 6, 12, 6, 6, 9, 6, 6]
    + [3] * 6
    + [12, 12, 6, 9, 12, 15, 6]
    + [3] * 6
    + [1] * 5
)
assert set(cols) == {c for c in h if h[c].startswith("b_")}
assert (
    [h[c][2:] for c in cols]
    == "global physical role emotional cognitive social fatigue nausea pain dyspnoea insomnia appetite constipation diarrhoea financial pain_HN35 swallowing sense speech eating contact sexulity teeth openmouth drymouth sticky coughing ill painkillers nutrition feeding weightloss weightgain".split()
)
assert [int(x) for x in re.findall(r"N = (\d+)", text)] == [221, 230, 217, 228]
totals = Counter()
for i, (col, k, (title, *nums)) in enumerate(zip(cols, ks, stats, strict=True)):
    for a, n in enumerate((221, 230) if i < 15 else (217, 228)):
        mu, sd = [int(x.replace(".", "")) for x in nums[2 * a : 2 * a + 2]]
        vals = [
            float(r[col]) * k / 100 for r in rows if col in r and r["C"] == str(a + 1)
        ]
        assert all(abs(x - round(x)) < 1e-7 for x in vals)
        known = list(map(round, vals))
        ok = [
            feasible(n, k, mu, sd, x, sample)
            for x in [(), known]
            for sample in [True, False]
        ]
        assert len(known) == ((130, 126) if i < 15 else (147, 137))[a]
        assert min(known) >= 0 and max(known) <= k
        assert ok[0], (title, a)
        if ok[2]:
            totals["compatible"] += 1
            continue
        totals["failed"] += 1
        assert not ok[3]
        for smaller in range(len(known), n):
            assert not any(
                feasible(smaller, k, mu, sd, known, sam) for sam in (True, False)
            )
        sums = set().union(
            *(set(possible(n, k, mu, sd, (), sam)) for sam in (True, False))
        )
        print(
            a + 1,
            title,
            h[col],
            "failed with either SD, including all smaller denominators",
        )
        if col != "DI":
            print(
                "possible remaining (sum, sum of squares)",
                sorted(
                    (s - sum(known), q - sum(x * x for x in known)) for s, q in sums
                ),
            )
print(totals)
# Sensitivity to releasing one or two values from the fixed subset.
from itertools import combinations_with_replacement

for i, a in [(4, 0), (12, 1), (13, 0)]:
    n = (221, 230)[a]
    k = ks[i]
    col = cols[i]
    mu, sd = [int(x.replace(".", "")) for x in stats[i][1 + 2 * a : 3 + 2 * a]]
    v = [
        round(float(r[col]) * k / 100)
        for r in rows
        if col in r and r["C"] == str(a + 1)
    ]
    for count in [1, 2, 3]:
        for remove in combinations_with_replacement(sorted(set(v)), count):
            if Counter(remove) - Counter(v):
                continue
            keep = list((Counter(v) - Counter(remove)).elements())
            if any(feasible(n, k, mu, sd, keep, sam) for sam in [True, False]):
                break
        else:
            continue
        print(col, "minimum values freed at header size", count)
        break
