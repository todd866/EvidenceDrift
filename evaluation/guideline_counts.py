"""Screen for a reported allocation count that differs from the cited abstract."""

import json
import re
import sys
from pathlib import Path

from evaluation.pubmed_collect import fetch, pmid

NUMBER = r"(?<![\w.,])([1-9]\d{0,2}(?:,\d{3})+|[1-9]\d{1,5})(?![\w.,]|\s*%)"
PERSON = r"(?:persons|individuals|patients|participants|subjects|adults|women|men|children|infants|adolescents)"
ASSIGN = r"\b(?:randomi[sz]ed|randomly assigned|randomly allocated)\b"
BEFORE = re.compile(
    NUMBER
    + r"\s+(?:(?:eligible|adult|consecutive|enrolled)\s+)?"
    + PERSON
    + r"\b[^.;:]{0,230}?\b(?:was|were)\s+"
    + ASSIGN,
    re.IGNORECASE,
)
AFTER = re.compile(
    ASSIGN
    + r"\s+(?:(?:a total of|about|the)\s+)?"
    + NUMBER
    + r"\s+(?:\w+ ){0,2}"
    + PERSON
    + r"\b",
    re.IGNORECASE,
)
NO_UNIT = re.compile(
    NUMBER + r"\s+(?:of (?:whom|which) )?(?:were|were then)\s+" + ASSIGN, re.IGNORECASE
)
ROUNDED = re.compile(
    r"\b(?:nearly|approximately|almost|about)\s+" + NUMBER + r"\s+" + PERSON, re.IGNORECASE
)


def numbers(patterns, text):
    return {int(m[1].replace(",", "")) for pat in patterns for m in pat.finditer(text)}


def candidates(passage, abstract):
    reference = numbers((BEFORE, AFTER, NO_UNIT), abstract)
    if len(reference) != 1:
        return []
    n = next(iter(reference))
    found = []
    for kind, patterns in [
        ("allocation", (BEFORE, AFTER, NO_UNIT)),
        ("approximate population", (ROUNDED,)),
    ]:
        for value in sorted(numbers(patterns, passage)):
            if value != n and (kind == "allocation" or abs(n - value) * 10 >= n):
                found.append((kind, value, n))
    return found


def screen(p):
    a = json.loads((p / "contexts.json").read_text())
    ids = {
        int(k)
        for x in a.values()
        for k, r in x.get("found", {}).items()
        if r["mentions"]
    }
    folder = p / "abstracts"
    folder.mkdir(exist_ok=True)
    abstracts = {
        pmid(x): " ".join(
            "".join(t.itertext())
            for t in x.findall("./MedlineCitation/Article/Abstract/AbstractText")
        )
        for x in fetch(folder, ids, "abstracts", {"batches": {}})
    }
    leads = set()
    checked = set()
    for g, x in a.items():
        for k, r in x.get("found", {}).items():
            abstract = abstracts.get(int(k), "")
            for m in r["mentions"]:
                if len(numbers((BEFORE, AFTER, NO_UNIT), abstract)) == 1:
                    checked.add(k)
                for lead in candidates(m["excerpt"], abstract):
                    leads.add((g, k, *lead))
    return {
        "requested": len(ids),
        "returned": len(abstracts),
        "parsed": len(checked),
        "leads": sorted(leads),
    }


if __name__ == "__main__":
    print(json.dumps(screen(Path(sys.argv[1]) / "reach")))
