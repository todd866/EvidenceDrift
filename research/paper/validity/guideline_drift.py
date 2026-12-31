"""Reconstruct question matches, blinded labels, and the two independent clinical checks."""

import csv
import gzip
import json
import re
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

from defusedxml.ElementTree import fromstring
from evaluation.citation_paths import text
from evaluation.guideline_drift import blocks, grade, match, odds, tenths


def doc(t, p):
    a = fromstring(gzip.decompress((t / "xml" / (p + ".xml.gz")).read_bytes()))
    assert a.findtext('.//article-id[@pub-id-type="pmid"]') == p
    return a


def pairs(t):
    old, new = [doc(t, p) for p in ("31516211", "39234229")]
    A, B = blocks(old), blocks(new)
    assert (len(A), len(B)) == (42, 69)
    with Path(__file__).with_name("recommendations.csv").open() as f:
        rows = list(csv.DictReader(f))
    found = list(match(A, B))
    assert len(rows) == len(found)
    print("pairs", len(found), "exact", len(list(match(A, B, 1))))
    counts = Counter()
    links = Counter()
    for r, (i, j, score) in zip(rows, found, strict=True):
        x, y = A[i], B[j]
        for s, z, k in [("old", x, i), ("new", y, j)]:
            assert (
                int(r[s]) == k
                and r[s + "_grades"] == " ".join(z["grades"])
                and int(r[s + "_refs"]) == len(z["ids"])
            )
        identical = None not in x["pmids"] | y["pmids"] and x["pmids"] == y["pmids"]
        assert int(r["complete_equal_pmids"]) == int(identical)
        assert r["masked"] in {"D", "S"}
        links[
            "incomplete"
            if None in x["pmids"] | y["pmids"]
            else "same"
            if identical
            else "different",
            r["masked"],
        ] += 1
        counts[r["masked"], x["grades"] == y["grades"]] += 1
    print(counts, links)
    for p, needles in {
        "26703860": ["0.68", "cannot be retained as evidence"],
        "28178770": ["1.95 days", "1.12 days", "11% in both arms", "28 RCTs"],
        "25261548": ["summarizes Core Elements"],
        "25091790": ["Mortality was similar"],
    }.items():
        record = json.loads((t / "icu-scope" / (p + ".json")).read_text())[
            "resultList"
        ]["result"][0]
        assert record["id"] == p and all(x in record["abstractText"] for x in needles)
    assert "28178770" in A[371]["pmids"] & B[483]["pmids"]
    for root, z, code in [(old, A[368], "2A"), (new, B[480], "1A")]:
        assert z["pmids"] == {"25261548", "26947617", "26703860", "25091790"}
        assert z["grades"] == [code]
        assert (
            sum(
                "all hospitals should have an antibiotic stewardship program"
                in text(p).lower()
                and code in text(p)
                for p in root.findall(".//body//p")
            )
            == 2
        )
        (paragraph,) = [
            text(p)
            for p in root.findall(".//body//p")
            if "Mortality benefit has also been reported" in text(p)
            and "1.95" in text(p)
        ]
        assert all(k in paragraph for k in ("0.68", "0.52", "0.88", "1.12"))
    assert grade.sub("", A[368]["body"]) == grade.sub("", B[480]["body"])


def sepsis(t):
    root = doc(t, "41428290")
    pdf = t / "icu-scope/jama-s1.pdf"
    assert (
        sha256(pdf.read_bytes()).hexdigest()
        == "ba30764e9bb70f7f2a7fe96c78fd2fc23fde74690cc6b012bf71b64d97090484"
    )
    pages = (
        subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"])
        .decode()
        .split(chr(12))
    )
    assert re.search("male sex at birth.*no missingness", " ".join(pages))
    page = pages[14]
    assert "Before Weighting" in page
    (male,) = [r for r in page.splitlines() if "Male sex" in r]
    assert re.findall(r"\b\d{2}\.\d\b", male) == ["57.7", "58.8", "55.4", "55.8"]
    assert re.findall(r"N=([\d.,]+)\)", page)[:4] == [
        "2,993",
        "3,933",
        "2,493",
        "8.656",
    ]
    raw = text(root.find("body"))
    for n, k, reported, supp in [
        (2993, 1623, 577, 577),
        (3933, 2186, 588, 588),
        (2493, 1314, 554, 554),
        (8656, 4497, 588, 558),
    ]:
        assert f"{k} ({reported / 10:.1f}%) were male" in raw
        ok = tenths(n, supp)
        assert k not in ok and k not in tenths(n, reported)
        print(n, k, round(100 * k / n, 2), reported / 10, supp / 10, min(ok), max(ok))
    comparisons = []
    for tb in root.findall(".//table-wrap"):
        if "90-d Mortality" not in text(tb):
            continue
        n, m = [int(k) for k in re.findall(r"n = (\d+)", text(tb))[:2]]
        for tr in tb.findall(".//tr"):
            v = [text(c) for c in tr]
            if v[0] not in (
                "90-d Mortality",
                "In-hospital mortality",
                "30-d Mortality",
                "In-hospital mortality or hospice discharge",
            ):
                continue
            a, b = [int(k.split()[0]) for k in v[1:3]]
            point, lo, hi = map(float, re.findall(r"\d+\.\d+", v[3]))
            assert lo < 1 < hi
            comparisons.append((point - 1) * (odds(a, n, b, m) - 1) < 0)
            print(n, m, v[0], round(odds(a, n, b, m), 3), v[3])
    assert len(comparisons) == 8 and sum(comparisons) == 6


if __name__ == "__main__":
    t = Path(sys.argv[1])
    pairs(t)
    sepsis(t)
