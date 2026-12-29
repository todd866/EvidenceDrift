"""Paired abstract visibility. One vote per endpoint per trial across all linked reports."""

import json
import re
import sys
import unicodedata
from collections import Counter
from math import comb
from pathlib import Path


def compact(s):
    return "".join(
        c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum()
    )


def votes(cases, lines):
    items = {
        a: (r["papers"][p], flip)
        for r in cases.values()
        for a, (p, _, flip) in r["aliases"].items()
    }
    if len(items) != sum(len(r["papers"]) * 2 for r in cases.values()):
        raise ValueError("alias mismatch")
    result = {}
    invalid = []
    for line in lines:
        a, x, y, q, t = map(str.strip, line.split("|"))
        if a in result or a not in items:
            raise ValueError(a)
        body, flip = items[a]
        pair = []
        for z, s in [(x, q), (y, t)]:
            if z not in ("Y", "N", "U"):
                raise ValueError(a)
            if z == "Y" and (
                not re.search(r"\d", s) or compact(s) not in compact(body)
            ):
                invalid.append(a)
                z = "U"
            pair.append(z)
        result[a] = "".join(pair[::-1] if flip else pair)
    if items.keys() != result.keys():
        raise ValueError("missing readings")
    return result, invalid


def combine(r, v, mode):
    each = {(p, j): v[a] for a, (p, j, _) in r["aliases"].items()}
    if len(each) != len(r["papers"]) * 2:
        raise ValueError("duplicate reading")

    def label(p, i):
        a, b = (each[p, j][i] for j in range(2))
        return (a, b)[mode] if mode in (0, 1) else a if a == b else "U"

    return "".join(
        max((label(p, i) for p in r["papers"]), key="NUY".index) for i in range(2)
    )


def sign(x, y):
    n = x + y
    return min(1, 2 * sum(comb(n, i) for i in range(min(x, y) + 1)) / 2**n)


def tally(pairs):
    c = Counter(pairs)
    lo = sum((a == "Y") - (b != "N") for a, b in pairs)
    hi = sum((a != "N") - (b == "Y") for a, b in pairs)
    return [
        len(pairs),
        *(c[k] for k in ("YY", "YN", "NY", "NN")),
        sum(v for k, v in c.items() if "U" in k),
        lo,
        hi,
        round(sign(c["YN"], c["NY"]), 6),
    ]


def report(cases, labels):
    groups = {}
    for k, r in cases.items():
        low = r["first"] == "low"
        z = labels[k] if low else labels[k][::-1]
        for tag in [
            "all",
            "equal counts" if r.get("same_counts") else "different or unknown counts",
            r["first"],
            str(r["industry"]),
            "single" if len(r["papers"]) == 1 else "multiple",
            "time+method" if r["common_time"] and r["common_method"] else "other",
            "superiority" if r["superiority"] else "mixed type",
        ]:
            groups.setdefault(tag, []).append(z)
    return {k: tally(v) for k, v in sorted(groups.items())}


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    cases = json.loads((folder / "cases.json").read_text())
    v, bad = votes(
        cases,
        (
            s
            for f in sorted(folder.glob("r?-*.out"))
            for s in f.read_text().splitlines()
        ),
    )
    print("unlocated", bad)
    for mode in (0, 1, None):
        labels = {k: combine(r, v, mode) for k, r in cases.items()}
        print(mode, report(cases, labels))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text("".join(f"{k}|{v[k]}\n" for k in sorted(v)))
