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


h, *rows = read(2)
from math import sqrt


def km(x, t):
    s = 1
    v = 0
    for a in sorted(set(a for a, e in x if a <= t and e)):
        d = sum(b == a and e for b, e in x)
        n = sum(b >= a for b, e in x)
        s *= 1 - d / n
        v += d / n / (n - d)
    return (
        s,
        s * s * v,
        sum(a <= t and e for a, e in x),
        sum(a < t and not e for a, e in x),
    )


def first(r):
    times = [
        (float(r[t]), int(r[e]))
        for t, e in [("AH", "AG"), ("AK", "AJ"), ("AO", "AN"), ("AD", "AA")]
    ]
    t = min(x for x, y in times)
    return t, any(y for x, y in times if x == t)


def local(r):
    return float(r["AH"]), int(r["AG"])


def exception(r):
    return (
        r["AA"] == "1"
        and r["AG"] == "0"
        and all(r[k] == "0" for k in ("AE", "AI", "AL"))
    )


def sensitivity(r):
    if exception(r):
        assert float(r["AD"]) == float(r["AH"])
        return float(r["AD"]), 1
    return local(r)


assert len(rows) == len({r["A"] for r in rows}) == 568
assert [h[k] for k in "AA AD AE AG AH AI AJ AK AL AN AO".split()] == [
    "death",
    "OStime",
    "local relapse",
    "LRFS",
    "LRFStime",
    "regional relapse",
    "RRFS",
    "RRFStime",
    "distant metastasis",
    "DMFS",
    "DMFStime",
]
arms = [[r for r in rows if r["C"] == i] for i in "12"]
assert list(map(len, arms)) == [285, 283]
for r in rows:
    assert all(r[k] in ("0", "1") for k in "AA AE AG AI AJ AL AN".split())
    assert first(r)[1] == any(r[k] == "1" for k in ("AA", "AE", "AI", "AL"))
    assert first(r)[0] > 0
    if "CG" in r:
        assert int(r["CH"]) == int(int(r["CG"]) > 0)
        assert first(r)[0] >= 60 and not (first(r)[0] == 60 and first(r)[1])
for horizon in (36, 60):
    for label, func in [
        ("local", local),
        ("sensitivity", sensitivity),
        ("any", first),
        ("OS", lambda r: (float(r["AD"]), int(r["AA"]))),
    ]:
        (a, v, b, c), (d, w, e, f) = [km([func(r) for r in g], horizon) for g in arms]
        print(
            horizon,
            label,
            "events/censors",
            b,
            c,
            e,
            f,
            "KM and contrast with CI",
            *[
                round(i * 100, 3)
                for i in (
                    a,
                    d,
                    a - d,
                    a - d - 1.96 * sqrt(v + w),
                    a - d + 1.96 * sqrt(v + w),
                )
            ],
        )


def joint(r):
    t, e = first(r)
    if e and t <= 60:
        return "failure"
    if t < 60 or "CG" not in r:
        return "unknown"
    return "success" if r["CH"] == "0" else "dysphagia"


for g in arms:
    print(
        "deaths without local event",
        sum(r["AA"] == "1" and r["AG"] == "0" for r in g),
        "without any recorded relapse",
        sum(map(exception, g)),
    )
    print(Counter(map(joint, g)))
    grades = [r for r in g if "CG" in r]
    image = [r for r in g if r["AQ"] == "1"]
    survey = [r for r in g if "EX" in r]
    assert all("CG" in r for r in image + survey)
    assert all(
        abs(float(r["EX"]) - float(r["EF"]) - float(r["GP"])) < 1e-6 for r in survey
    )
    print(
        "aspiration",
        len(image),
        sum(float(r["BB"]) > 0 for r in image),
        "grade zero with aspiration",
        sum(r["CH"] == "0" and float(r["BB"]) > 0 for r in image),
    )
    print(
        "questionnaire",
        len(survey),
        sum(float(r["EX"]) for r in survey) / len(survey),
        "grade zero with positive score",
        sum(r["CH"] == "0" and float(r["EX"]) > 0 for r in survey),
    )
    common = [r for r in image if "EX" in r]
    print(
        "all three",
        len(common),
        "grade positive",
        sum(int(r["CH"]) for r in common),
        "aspiration",
        sum(float(r["BB"]) > 0 for r in common),
        "mean score",
        sum(float(r["EX"]) for r in common) / len(common),
    )
    print("score 16.67", sum(abs(float(r["EX"]) - 100 / 6) < 1e-6 for r in survey))
    for j in ["EF", "FU", "GB", "GI", "GP"]:
        scores = [
            float(r[j]) + (float(r["EF"]) if j != "EF" else 0) for r in survey if j in r
        ]
        print(
            j,
            len(scores),
            sum(abs(v - 100 / 6) < 1e-6 for v in scores),
            sum(abs(v) < 1e-6 for v in scores),
        )
for threshold in range(4):
    intervals = []
    for g in arms:
        known = sum(
            joint(r) in {"success", "dysphagia"} and int(r["CG"]) <= threshold
            for r in g
        )
        unresolved = sum(joint(r) == "unknown" for r in g)
        intervals.append((known, known + unresolved))
    (a, b), (c, d) = intervals
    print(
        "max grade",
        threshold,
        intervals,
        100 * (a / 285 - d / 283),
        100 * (b / 285 - c / 283),
    )
assert all(
    first(r)[0] < float(r["AD"])
    for r in rows
    if r["AA"] == "1" and r["AG"] == "0" and not exception(r)
)
assert all(
    float(r["AH"]) == first(r)[0]
    for r in rows
    if r["AA"] == "1" and r["AG"] == "0" and not exception(r)
)
