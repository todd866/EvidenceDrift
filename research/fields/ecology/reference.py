"""Museum attributions and measurements from the two published supplements."""

from pathlib import Path
import sys
import hashlib
from fractions import Fraction as F
import xml.etree.ElementTree as ET
import zipfile
import openpyxl


def checked(path, digest):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return path


def load(root):
    doc = checked(
        root / "original.docx",
        "060d73752f97b3e1e9e5b7898f9d6f074d4cc7bdbc63222613029a93c3318db7",
    )
    with zipfile.ZipFile(doc) as f:
        tbl = ET.fromstring(f.read("word/document.xml")).findall(".//{*}tbl")[-1]
    sources = {}
    for tr in tbl.findall("{*}tr")[1:]:
        key, use, source, place = [
            "".join(t.text or "" for t in c.findall(".//{*}t")).strip()
            for c in tr.findall("{*}tc")
        ]
        sources[key] = (use, source, place)
    book = openpyxl.load_workbook(
        checked(
            root / "ref.xlsx",
            "93fc91d7255c0094c5f6b228e1b3e6b54a7e2be6ad1336a1d61157d8bd05038b",
        ),
        data_only=True,
    )
    data = list(book.worksheets[0].values)[3:61]
    shaft = list(book["LMD"].values)[3:]
    known = {}
    for r in shaft:
        for i, k in ((7, 1), (11, 2)):
            if r[i]:
                known[r[i + 1].strip()] = (k, r[i + 2], r[i + 3])
    rows = []
    for r in data:
        if r[2] == 4:
            continue
        key = r[1].strip()
        k, w, b = known[key]
        use, source, place = sources[key]
        assert r[2] == k and use == ("Throwing" if k == 1 else "Thrusting")
        rows.append(
            (k, source.startswith("Taper"), place, r[0], r[3], r[7], r[11], r[15], w, b)
        )
    assert len(rows) == len(known) == len(sources) == 17
    assert {r[1].strip() for r in data if r[2] != 4} == set(known) == set(sources)
    return rows, [(r[5], r[6]) for r in shaft if r[4]]


def score(a, b):
    # Smaller in throw-labelled group, half credit for ties.
    return F(sum((x < y) * 2 + (x == y) for x in a for y in b), 2 * len(a) * len(b))


def split(rows, i):
    return [
        [r[i] for r in rows if r[0] == k and isinstance(r[i], (float, int))]
        for k in (1, 2)
    ]


def lowest(a, b, missing, n):
    # Fixed number of added records. For each split put largest in a, smallest in b.
    z = sorted(missing)
    assert 0 <= n <= len(z)
    return min(
        (score(a + z[len(z) - i :], b + z[: n - i]), i, n - i) for i in range(n + 1)
    )


def main(root):
    rows, unknown = load(root)
    print("labelled / unlabelled", len(rows), len(unknown))
    print("subset | throw thrust | 5 10 15 20 cm | widest position | balance")
    for label, q in [
        ("all", rows),
        ("no taper", [r for r in rows if not r[1]]),
        ("no Tasmania", [r for r in rows if r[2] != "Tasmania"]),
        ("neither", [r for r in rows if not r[1] and r[2] != "Tasmania"]),
        ("Horniman", [r for r in rows if r[3] == "Horniman"]),
    ]:
        print(
            label,
            *map(len, split(q, 9)),
            *[str(score(*split(q, i))) for i in range(4, 10)],
        )
    for field in [2, 3]:
        print(
            "same location or museum pairs",
            sum(
                x[field] == y[field]
                for x in rows
                if x[0] == 1
                for y in rows
                if y[0] == 2
            ),
        )
    for i in (8, 9):
        a, b = split(rows, i)
        z = [r[i - 8] for r in unknown]
        print(
            "shaft column",
            i,
            "threshold >50, throws thrusts unknown",
            *[sum(x > 50 for x in group) for group in (a, b, z)],
        )
        for n in range(len(z) + 1):
            v, x, y = lowest(a, b, z, n)
            if v <= F(1, 2):
                print(
                    "first at or below half",
                    n,
                    x,
                    y,
                    v,
                    "previous minimum",
                    lowest(a, b, z, n - 1)[0],
                )
                break

    for name, q in [
        ("assigned", [r[-2:] for r in rows]),
        ("unassigned", unknown),
        ("all", [r[-2:] for r in rows] + unknown),
    ]:
        print(
            name,
            "widest rear / balance rear TT TF FT FF",
            *[
                sum((x > 50) == a and (y > 50) == b for x, y in q)
                for a, b in [(1, 1), (1, 0), (0, 1), (0, 0)]
            ],
        )
    all_pairs = [r[-2:] for r in rows] + unknown
    print(
        "minimum errors predicting rear balance by widest position > cut",
        min(
            (sum((x > cut) != (y > 50) for x, y in all_pairs), cut)
            for cut in range(101)
        ),
    )
    for margin in range(3):
        q = [(x, y) for x, y in all_pairs if abs(y - 50) > margin]
        print(
            "exclude balance within",
            margin,
            "of 50",
            len(q),
            "errors at 50",
            sum((x > 50) != (y > 50) for x, y in q),
            "best",
            min((sum((x > cut) != (y > 50) for x, y in q), cut) for cut in range(101)),
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
