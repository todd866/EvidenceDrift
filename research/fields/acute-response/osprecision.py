"""ClinicalTrials.gov aggregate study results. Python >= 3.11, standard library."""
from collections import Counter
from math import log, ceil
from decimal import Decimal
import re
import sys
from hashlib import sha256
import json
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

API = "https://clinicaltrials.gov/api/v2/"
QUERY = {"query.cond": "cancer", "query.outc": "Overall Survival",
         "query.term": "AREA[Phase]PHASE3 AND AREA[HasResults]true",
         "fields": "NCTId,OutcomeMeasuresModule", "pageSize": 100, "countTotal": "true"}


def get(path):
    for attempt in range(4):
        try:
            with urlopen(API + path, timeout=60) as response:
                return json.load(response)
        except OSError:
            if attempt == 3:
                raise
            time.sleep(4 * (attempt + 1))


def fetch(folder):
    folder.mkdir(exist_ok=True)
    version = get("version")
    print(version, flush=True)
    stamp = folder / "version.json"
    if stamp.exists():
        assert json.loads(stamp.read_text()) == version, "Use a separate folder for each refresh"
    stamp.write_text(json.dumps(version))
    query = QUERY.copy()
    for i in range(1000):
        file = folder / f"page{i:03d}.json"
        if file.exists():
            page = json.loads(file.read_text())
        else:
            page = get("studies?" + urlencode(query))
            file.write_text(json.dumps(page))
            time.sleep(1)
        print(i, page.get("totalCount"), len(page["studies"]), flush=True)
        if "nextPageToken" not in page:
            break
        query["pageToken"] = page["nextPageToken"]
    assert get("version") == version


def edge(s, sign):
    value = Decimal(s)
    return float(value + sign * Decimal("0.5").scaleb(value.as_tuple().exponent))


def studies(folder):
    ids = set()
    for i in range(1000):
        page = json.loads((folder / f"page{i:03d}.json").read_text())
        if not i:
            size = page["totalCount"]
        for item in page["studies"]:
            nct = item["protocolSection"]["identificationModule"]["nctId"]
            assert nct not in ids
            ids.add(nct)
            yield nct, item.get("resultsSection", {}).get("outcomeMeasuresModule", {}).get("outcomeMeasures", [])
        if "nextPageToken" not in page:
            break
    assert len(ids) == size


def audit(folder):
    counts = Counter()
    records = []
    centers = []
    for nct, measures in studies(folder):
        counts["retrieved"] += 1
        for i, m in enumerate(measures, 1):
            if not re.search(r"\boverall survival\b", m["title"], re.I):
                continue
            for j, a in enumerate(m.get("analyses", []), 1):
                if "hazard ratio" not in a.get("paramType", "").lower():
                    continue
                counts["HR"] += 1
                if a.get("ciNumSides") != "TWO_SIDED" or float(a.get("ciPctValue") or 0) != 95:
                    counts["other CI"] += 1
                    continue
                lo, hi = (a.get(k, "") for k in ("ciLowerLimit", "ciUpperLimit"))
                if not all(re.fullmatch(r"\d*\.?\d+", x) for x in (lo, hi)) or not 0 < float(lo) < float(hi) or edge(lo, -1) <= 0:
                    counts["invalid limits"] += 1
                    continue
                groups = a.get("groupIds", [])
                den = [d for d in m.get("denoms", []) if d["units"].lower() == "participants"]
                if len(set(groups)) != 2 or len(groups) != 2 or len(den) != 1:
                    counts["group or unit"] += 1
                    continue
                sizes = {c["groupId"]: int(c["value"]) for c in den[0]["counts"] if c["value"].isdigit()}
                if not all(sizes.get(k, 0) > 0 for k in groups):
                    counts["missing size"] += 1
                    continue
                n = sum(sizes[k] for k in groups)
                need = (4 * 1.9599 / log(edge(hi, 1) / edge(lo, -1)))**2
                naive = (4 * 1.9599 / log(float(hi)/float(lo)))**2
                point = a.get("paramValue", "")
                if re.fullmatch(r"\d*\.?\d+", point) and edge(point, -1) > 0:
                    counts["midpoint tested"] += 1
                    # Intervals for HR^2 and L*U must intersect under log-symmetry.
                    if any(sign*(edge(point, sign)**2 - edge(lo, -sign)*edge(hi, -sign)) < -1e-10
                           for sign in (-1, 1)):
                        centers.append((nct, i, j, lo, point, hi))
                records.append((nct, i, j, n, lo, hi, ceil(need), ceil(naive)))
    print(counts)
    print("checked", len(records), len({r[0] for r in records}))
    print("digest", sha256(json.dumps(sorted(records)).encode()).hexdigest())
    for k in (7, 6):
        flagged = [r for r in records if r[k] > r[3]]
        print("flags", k, len(flagged), len({r[0] for r in flagged}))
        for r in flagged:
            print(*r)
    print("midpoint flags", len(centers), len({r[0] for r in centers}))
    print("midpoint digest", sha256(json.dumps(sorted(centers)).encode()).hexdigest())
    for r in centers:
        if "--review" in sys.argv or r[0] in {"NCT02178956", "NCT02743494"}:
            print(*r)
    print("BRIGHTER relative precision", (log(1.20/.86)/log(1.02/.86))**2)
    return records


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    if "--fetch" in sys.argv:
        fetch(directory)
    audit(directory)
