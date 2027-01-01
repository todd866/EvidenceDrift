"""Compare S1826 Table 2 with registry lower bounds, using aggregate counts."""

import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from urllib.request import urlopen


def source(name, url, digest):
    p = Path(name)
    data = p.read_bytes() if p.exists() else urlopen(url, timeout=45).read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(
            f"{name} version changed. Recheck definitions before comparing."
        )
    return data


root = ET.fromstring(
    source(
        "swpaper.xml",
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC11488644.1/PMC11488644.1.xml",
        "4876a114e72a60ef94f55479a43f9696918c7713cc7ecf5e469eb987dc5d6ec4",
    )
)
ae = json.loads(
    source(
        "s1826.json",
        "https://clinicaltrials.gov/api/v2/studies/NCT03907488",
        "74db6295d14d86ba87a1a19fcda6a5352db5fc264dd5fdc118d0ba9e969faaae",
    )
)["resultsSection"]["adverseEventsModule"]
table = list(root.iter("table"))[1]
assert "994 patients enrolled" in "".join(root.itertext())
assert "n = 482n = 476" in "".join(table.itertext())
assert [g["otherNumAtRisk"] for g in ae["eventGroups"]] == [481, 476]


def counts(events):
    result = {}
    for event in events:
        d = {s["groupId"]: s["numAffected"] for s in event["stats"]}
        key = event["term"].strip().casefold()
        assert key not in result
        result[key] = [d.get(g, 0) for g in ("EG000", "EG001")]
    return result


other = counts(ae["otherEvents"])
serious = counts(ae["seriousEvents"])
rows = table.findall("tbody/tr")
assert len(rows) == 28
print("term | paper | registry minimum | minimum discordant")
for row in rows:
    term, *values = ["".join(c.itertext()).strip() for c in row.findall("td")]
    key = term.casefold()
    if key not in other and key not in serious:
        print(term, "unmatched")
        continue
    paper = [int(v.split()[0]) for v in values]
    lower = list(map(max, other.get(key, [0, 0]), serious.get(key, [0, 0])))
    # Registry positives can fall outside Table 2 in at most 994-958 people.
    minimum = max(0, sum(lower) - sum(paper) - (994 - 482 - 476))
    print(term, paper, lower, minimum)
