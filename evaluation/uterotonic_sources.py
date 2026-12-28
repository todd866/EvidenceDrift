"""Compare complete trial titles in two reviews published 16 April 2025.

Supply the four frozen files named below from the PMC Open Access bucket.
An unmatched title is unresolved. A section match needs human verification.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from html import unescape
from pathlib import Path
from xml.etree import ElementTree

from .uterotonics import read

REVIEW = "PMC12334512.1.xml"
FILES = {
    REVIEW: "cf9200377f75c4c61a0572313a48d3648f6f49329ef38432f3e32f3abbc5c8bf",
    "CD011689-SUP-02-characteristicsOfIncludedStudies.html": "af3f0c82ef8a785c4883065f61027a7c558ba2366f7af55420b233b7674e4205",
    "CD011689-SUP-03-characteristicsOfExcludedStudies.html": "18bd77a88ed42b6322d56609a8150ae927744663d77c7fd94f57668e260a647c",
    "CD011689-SUP-04-characteristicsOfAwaitingStudies.html": "adb1accbfefc8f3d489360c47b60e150eab8230ab3485dda3741e17a4b9c25c5",
}


def normalize(title):
    text = title.lower().removesuffix("[polish]").strip()
    text = (
        text.replace("versus", "vs")
        .replace("haemorrhage", "hemorrhage")
        .replace("caesarean", "cesarean")
    )
    return re.sub("[^a-z0-9]", "", text)


def references(raw):
    root = ElementTree.fromstring(raw)
    out = {}
    for i in range(15, 29):
        t = root.find(f".//ref[@id='CR{i}']")
        if i in (25, 28):
            s = "".join(t.itertext())
            start, end = (
                ("Prophylactic", ". Evidence Based")
                if i == 25
                else ("Carbetocin", "Bangladesh")
            )
            title = s[s.index(start) : s.index(end)]
        else:
            title = "".join(t.find(".//article-title").itertext())
            if i == 23:
                title = title.split("[")[-1].strip("]")
        out[i] = normalize(title)
    if len(set(out.values())) != 14 or any(len(s) < 60 for s in out.values()):
        raise ValueError("missing or repeated report title")
    return out


def sections(raw):
    # A different study adds a prefix and subtitle to reference 28.
    blocks = re.findall(r"<h3>([^<]+?) \{[^<]*</h3>(.*?)(?=<h3>|$)", raw, re.DOTALL)
    if not blocks:
        raise ValueError("study groups missing")
    for label, body in blocks:
        yield (
            label,
            {
                normalize(unescape(s))
                for s in re.findall(r"<span>([^<>]+)</span>", body)
            },
        )


def classify(titles, groups):
    hits = defaultdict(lambda: defaultdict(set))
    for category, records in groups.items():
        for label, fields in records:
            for i, t in titles.items():
                if t in fields:
                    hits[i][category].add(label)
    result = {}
    for i in titles:
        if len(hits[i]) > 1:
            raise ValueError("conflicting section matches")
        category = next(iter(hits[i]), "unmatched")
        result[i] = (category, len(hits[i][category]))
    return result


def compare(folder):
    data = {}
    for name, digest in FILES.items():
        raw = (folder / name).read_bytes()
        if sha256(raw).hexdigest() != digest:
            raise ValueError(f"edition changed: {name}")
        data[name] = raw.decode()
    titles = references(data.pop(REVIEW))
    groups = dict(
        zip(
            ("included", "excluded", "awaiting"),
            map(sections, data.values()),
            strict=True,
        )
    )
    status = classify(titles, groups)
    by_plot = {}
    for f, rows in read().items():
        counts = Counter(status[i][0] for i in {r.reference for r in rows})
        by_plot[f] = dict(counts)
    return {
        "references": status,
        "unique_reports": dict(Counter(x[0] for x in status.values())),
        "figures": by_plot,
    }


if __name__ == "__main__":
    print(json.dumps(compare(Path(sys.argv[1])), indent=2))
