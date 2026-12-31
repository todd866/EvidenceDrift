"""Reacquire the calendar frame into a fresh cache. MED records can change."""

import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from evaluation.citation_fetch import one


def main(t):
    xml = t / "xml"
    xml.mkdir(exist_ok=True, parents=True)

    def meta(r):
        return {"pmc": r.get("pmcid"), "doi": r.get("doi"), "seeds": [], "types": []}

    base = t / "independent"
    base.mkdir(exist_ok=True)

    def search(q, size=1000, core=False, cursor="*"):
        params = urllib.parse.urlencode(
            {
                "cursorMark": cursor,
                "format": "json",
                "pageSize": size,
                "query": q,
                "resultType": "core" if core else "lite",
            }
        )
        with urllib.request.urlopen(
            urllib.request.Request(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + params,
                headers={"User-Agent": "generic-client/1.0"},
            ),
            timeout=60,
        ) as f:
            return json.load(f)

    def question(d):
        return (
            f'SRC:MED AND OPEN_ACCESS:Y AND REF:"Cochrane Database" AND FIRST_PDATE:{d}'
        )

    cat = base / "catalog"
    cat.mkdir(exist_ok=True)

    def year(y):
        f = cat / (str(y) + ".json")
        if not f.exists():
            q = "SRC:MED AND ISSN:1469-493X AND PUB_YEAR:" + str(y)
            for tries in range(3):
                try:
                    data = search(q)
                    break
                except Exception:
                    if tries == 2:
                        raise
                    time.sleep(3 + tries * 6)
            rows = data["resultList"]["result"]
            if len(rows) < data["hitCount"]:
                pivot = sorted(int(r["id"]) for r in rows)[len(rows) // 2]
                key = f"EXT_ID:[1 TO {pivot}]"
                rows = [
                    r
                    for s in (" AND ", " AND NOT ")
                    for r in search(q + s + key)["resultList"]["result"]
                ]
            assert len(rows) == len({r["id"] for r in rows}) == data["hitCount"]
            f.write_text(
                json.dumps(
                    [
                        {
                            k: v[k]
                            for k in (
                                "id",
                                "doi",
                                "pubYear",
                                "pmcid",
                                "title",
                                "pubType",
                                "journalTitle",
                            )
                            if k in v
                        }
                        for v in rows
                    ]
                )
            )
        return len(json.loads(f.read_text()))

    with ThreadPoolExecutor(3) as pool:
        print("catalogue", sum(pool.map(year, range(1995, 2028))))

    def fetchdate(d):
        f = base / (d + ".json")
        if not f.exists():
            data = search(question(d))
            if data["hitCount"] != len(data["resultList"]["result"]):
                raise RuntimeError(d)
            f.write_text(json.dumps(data))
        rows = json.loads(f.read_text())["resultList"]["result"]
        print(d, len(rows), flush=True)
        return rows

    dates = [f"{y}-{m:02d}-15" for y in (2022, 2024, 2025) for m in (2, 5, 8, 11)]
    with ThreadPoolExecutor(3) as pool:
        batches = list(pool.map(fetchdate, dates))
    papers = {r["id"]: r for batch in batches for r in batch}
    print("frame", sum(map(len, batches)), len(papers), flush=True)

    lst = sorted(
        papers.values(), key=lambda r: hashlib.sha256(r["id"].encode()).digest()
    )

    def down(r):
        v = one(xml, r["id"], meta(r))
        return (r["id"], v["status"])

    result = {}
    with ThreadPoolExecutor(6) as pool:
        for i, (p, status) in enumerate(pool.map(down, lst), 1):
            result[p] = status
            if i % 100 == 0 or i == len(lst):
                (base / "coverage.json").write_text(json.dumps(result, sort_keys=True))
                print(i, Counter(result.values()), flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
