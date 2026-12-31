"""Reproduce the candidate screen on the frozen Europe PMC metadata pages."""

import json
import re
import sys
from pathlib import Path

QUERY = 'SRC:MED AND (TITLE_ABS:"trauma team activation" OR TITLE_ABS:"trauma activation" OR TITLE_ABS:"trauma call" OR TITLE_ABS:"trauma alert" OR TITLE_ABS:"trauma team criteria") AND FIRST_PDATE:[1990-01-01 TO 2026-12-29]'


def judgement_hit(title, abstract):
    return bool(re.search(
        r'\b(?:discretion\w*|gestalt|judg(?:e)?ment\w*|intuit\w*|gut feeling|overrid\w*|overru\w*|concern alone|staff concern|clinical concern|subjective|unwritten|clinical suspicion|provider concern|upgrad\w*|downgrad\w*|escalat\w*|re-?triage\w*)\b|did not (?:fulfil|meet)|no (?:activation |formal )?criteria|without (?:meeting|criteria)|outside.{0,15}criteria',
        title+" "+abstract, re.I,
    ))


def title_hit(title):
    title = title.lower()
    return bool(
        re.search(r'trauma (team )?(activation|call|alert)|team (response|activat)', title)
        and re.search(
            r'chang|modif|introduc|implement|revis|two.tier|new |alter|transition|impact|'
            r'effect of|reduc|refin|mandat|simplif|restrict|decreas|increas|replac|remov|'
            r'before|after|adapt|optim|tiered',
            title,
        )
    )


def abstract_hit(abstract):
    return bool(re.search(
        r'\bbefore.{0,40}\bafter\b|\bpre[- ,]*(?:(?:and|vs\.?|versus) )?post[- ]?'
        r'(?:impl|inter|protocol|period|chang|group|guid|revis)|'
        r'\bprior to.{0,38}(?:after|implementation)|\bpre[- ]?intervention\b|\bpre[- ]?implementation\b',
        abstract.lower(),
    ))


def candidates(folder):
    seen = set()
    for path in sorted(folder.glob("med-*.json")):
        page = json.loads(path.read_text())
        if page["hitCount"] != 920 or page["request"]["queryString"] != QUERY:
            raise ValueError("query or coverage changed")
        for row in page["resultList"]["result"]:
            if row["id"] in seen:
                raise ValueError("duplicate PMID")
            seen.add(row["id"])
            if title_hit(row["title"]):
                yield row["id"], "title"
            elif abstract_hit(row.get("abstractText", "")):
                yield row["id"], "abstract"
    if len(seen) != 920:
        raise ValueError("incomplete snapshot")


if __name__ == "__main__":
    import csv
    with Path(__file__).with_name("screen.csv").open() as f:
        registered = [(r["pmid"], r["route"]) for r in csv.DictReader(f)]
    if sorted(candidates(Path(sys.argv[1]))) != sorted(registered):
        raise SystemExit("screen mismatch")
    print(len(registered), "screened candidates reproduced")
