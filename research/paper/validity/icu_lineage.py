"""Replay two guideline passages and the separate aggregate mortality analysis."""

import csv
import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

from defusedxml.ElementTree import fromstring
from evaluation.citation_paths import labels, text
from evaluation.trial_reuse import pool, sensitivity, unique

edges = [
    ("31516211", "B84", "29025194", "6708 patients", "0.83"),
    (
        "31733680",
        "R47",
        "28024740",
        "theoretical PCT guidance",
        "12.6 days to 8.6 days",
    ),
    ("36896360", "B72", "28024740", "15%", "was observed"),
    (
        "36896360",
        "B73",
        "30982631",
        "285 CAP patients",
        "Pneumonia Severity Index class IV or class V",
    ),
    (
        "39234229",
        "B172",
        "28024740",
        "led to a 15% cost benefit",
        "8.6 days vs 12.6 days",
    ),
    ("39234229", "B173", "30982631", "285 severe CAP patients", "9 days vs 10 days"),
    ("39234229", "B115", "26947523", "20 vs 25%", "0.0122"),
    ("39234229", "B118", "29025194", "6708 patients", "0.83"),
    ("42513625", "B67-jcm-15-05708", "28024740", "12.6 days", "8.6 days"),
]


def sources(t):
    def abstract(p):
        r = json.loads((t / "icu-scope" / (p + ".json")).read_text())["resultList"][
            "result"
        ][0]
        assert r["id"] == p
        return " ".join(r["abstractText"].split())

    for p, checks in {
        "28024740": [
            "theoretical procalcitonin guidance",
            "12.6 to 8.6",
            "45,833 to 38,952",
            "N = 71",
            "N = 198",
        ],
        "30982631": ["40% of patients", "285 (77%)", "9 versus 10 days", "ED patients"],
        "26947523": ["149 (20%) of 761", "196 (25%) of 785"],
        "40663137": ["In both groups", "385 were evaluable", "19.0", "- 4.0 to 4.0"],
    }.items():
        s = abstract(p)
        for k in checks:
            if k not in s:
                raise ValueError((p, k))
    for p, rid, target, *keys in edges:
        raw = gzip.decompress((t / "xml" / (p + ".xml.gz")).read_bytes())
        root = fromstring(raw)
        assert root.findtext('.//article-id[@pub-id-type="pmid"]') == p
        refs = labels(root)
        if p in {"31516211", "36896360", "39234229"}:
            sections = [
                v
                for v in root.findall(".//sec")
                if "CAP" in (v.findtext("title") or "")
                and "Duration" in v.findtext("title")
                and any(x.get("rid") == rid for x in v.findall(".//xref"))
            ]
            if rid not in ["B115"]:
                (sec,) = sections
                z = (
                    text(sec)
                    .replace("−", "-")
                    .replace("–", "-")
                    .replace("5 to 7", "5-7")
                )
                assert "5-7 days (1A)" in z
                if p == "31516211":
                    assert "12.6 days" not in z and "285" not in z
                elif p == "36896360":
                    assert "significant cost benefits" in z
                else:
                    assert "285 severe CAP patients" in z

        assert refs[rid].findtext('.//pub-id[@pub-id-type="pmid"]') == target
        ps = [
            v
            for v in root.findall(".//body//p")
            if any(x.get("rid") == rid for x in v.findall(".//xref"))
            and all(k in text(v) for k in keys)
        ]
        if not ps:
            raise ValueError((p, rid))
        if p == "39234229":
            assert refs["B113"].findtext('.//pub-id[@pub-id-type="pmid"]') == "36896360"
        print(
            p,
            rid,
            target,
            sha256(raw).hexdigest()[:16],
            sha256(text(ps[0]).encode()).hexdigest()[:16],
        )


def forest():
    with Path(__file__).with_name("icu_forest.csv").open() as f:
        data = [tuple(map(int, r)) for r in list(csv.reader(f))[1:]]
    assert [r[0] for r in data] == list(range(1, 17))
    rows = [r[1:] for r in data]
    assert list(map(sum, zip(*rows))) == [530, 2617, 586, 2616]
    assert rows[-1] == (149, 761, 196, 785)

    def key(i):
        return (
            str(i),
            "full analysis",
            "guided vs control",
            "mortality",
            "study follow-up",
        )

    paths = [(key(i), v) for i, v in enumerate(rows, 1)] + [(key(16), rows[-1])]
    assert list(unique(paths).values()) == rows
    print("once", pool(rows))
    tests = list(sensitivity(rows))
    for j, name in [(1, "removed"), (2, "repeated")]:
        print(
            name,
            "crossings",
            [s[0] for s in tests if s[j]["p"] < 0.05],
            "last trial",
            tests[-1][j],
        )
    return rows


if __name__ == "__main__":
    forest()
    sources(Path(sys.argv[1]))
