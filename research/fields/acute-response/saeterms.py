"""ClinicalTrials.gov two-group serious-event term overlap. Python 3.11+."""

from itertools import product
from collections import defaultdict
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen

import json


def fetch(year):
    q = {
        "query.cond": "cancer",
        "filter.advanced": f"AREA[Phase]PHASE3 AND AREA[DesignAllocation]RANDOMIZED AND AREA[ResultsFirstPostDate]RANGE[{year}-01-01, {year}-12-31]",
        "format": "json",
        "countTotal": "true",
        "pageSize": 50,
        "fields": "NCTId,BriefTitle,AdverseEventsModule,DesignInterventionModel,ArmGroupLabel",
    }
    studies = []
    while True:
        url = "https://clinicaltrials.gov/api/v2/studies?" + urlencode(q)
        v = json.load(urlopen(url, timeout=45))
        if not studies:
            total = v["totalCount"]
        studies.extend(v["studies"])
        if "nextPageToken" not in v:
            break
        q["pageToken"] = v["nextPageToken"]
    assert len(studies) == total
    return studies


from collections import Counter


def screen(r):
    p = r["protocolSection"]
    if (
        p.get("designModule", {}).get("designInfo", {}).get("interventionModel")
        != "PARALLEL"
    ):
        return "design"
    if len(p.get("armsInterventionsModule", {}).get("armGroups", [])) != 2:
        return "arms"
    ae = r.get("resultsSection", {}).get("adverseEventsModule", {})
    groups = ae.get("eventGroups", [])
    if len(groups) != 2:
        return "groups"
    terms = ae.get("seriousEvents", [])
    if not terms:
        return "empty"
    if any(not s.get("term") or not s.get("stats") for s in terms):
        return "blank"
    if len(set(s["term"].strip().casefold() for s in terms)) != len(terms):
        return "repeated"
    ids = {g["id"] for g in groups}
    if any(
        len(s["stats"]) != 2 or {x["groupId"] for x in s["stats"]} != ids for s in terms
    ):
        return "cells"
    out = []
    for g in groups:
        n, u = g.get("seriousNumAtRisk"), g.get("seriousNumAffected")
        if not n or u is None:
            return "denom"
        stats = [x for s in terms for x in s["stats"] if x["groupId"] == g["id"]]
        if any(x.get("numAtRisk") != n or x.get("numAffected") is None for x in stats):
            return "risk"
        c = sorted([x["numAffected"] for x in stats], reverse=True)
        if not (0 <= max(c) <= u <= min(n, sum(c))):
            return "inconsistent"
        out.append((n, u, c))
    return out


def bounds(n, u, c):
    s = sum(c)
    l = next(i for i in range(u + 1) if sum(max(x - i, 0) for x in c) <= u - i)
    return l, min(u, s - u)


def limits(x, k):
    n, u, c = x
    l, h = bounds(*x)
    if k:
        l = max(l, (sum(c) - u + k - 2) // (k - 1))
    return l, h


def verify(x, h, k):
    n, u, c = x
    # Reserve one incidence per singleton, then spread remaining column
    # counts cyclically over h people. No term can wrap twice.
    singles = [max(v - h, 0) for v in c]
    left = u - h - sum(singles)
    assert left >= 0
    for i, v in enumerate(c):
        extra = min(left, v - singles[i])
        singles[i] += extra
        left -= extra
    assert left == 0
    cursor = 0
    load = [0] * h
    for v, s in zip(c, singles):
        assert 0 <= v - s <= h
        for j in range(v - s):
            load[cursor % h] += 1
            cursor += 1
    assert all(a >= 2 and (k is None or a <= k) for a in load)
    assert sum(load) + sum(singles) == sum(c) and sum(singles) + h == u <= n


def test():
    # Every four-person, four-term binary table; include the exact union
    # and maximum number of terms per person in the enumeration.
    possible = defaultdict(set)
    for rows in product(range(16), repeat=4):
        c = tuple(sum((r >> j) & 1 for r in rows) for j in range(4))
        u = sum(r != 0 for r in rows)
        for k in range(2, 5):
            key = (u, c, k)
            values = possible[key]
            if max(r.bit_count() for r in rows) <= k:
                values.add(sum(r.bit_count() >= 2 for r in rows))
    for (u, c, k), values in possible.items():
        x = (4, u, c)
        l, h = limits(x, k)
        assert values == set(range(l, h + 1))
        for v in values:
            verify(x, v, k)
    print("exhaustive cases", len(possible))


def label(x, k):
    (n, u, c), (m, v, d) = x
    a, b = limits(x[0], k)
    e, f = limits(x[1], k)
    if a > b or e > f:
        return "impossible"
    for r in x:
        for j in limits(r, k):
            verify(r, j, k)
    if a * m < f * n and b * m > e * n:
        return "either"
    if a * m > f * n or b * m < e * n:
        return "forced"
    return "tie possible"


def run():
    test()
    both = {}
    for y in (2025, 2026):
        studies = fetch(y)
        rows = {
            r["protocolSection"]["identificationModule"]["nctId"]: screen(r)
            for r in studies
        }
        assert len(rows) == len(studies) and not rows.keys() & both.keys()
        pin = sha256(
            json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        print(
            y,
            len(rows),
            pin,
            Counter(x if isinstance(x, str) else label(x, None) for x in rows.values()),
        )
        both.update(rows)
    for minimum in (0, 100, 300):
        for k in (None, 6, 4, 3, 2):
            print(
                minimum,
                k,
                Counter(
                    label(x, k)
                    for x in both.values()
                    if not isinstance(x, str) and min(r[0] for r in x) >= minimum
                ),
            )
    for key in sorted(both):
        x = both[key]
        if not isinstance(x, str):
            print(
                key,
                *[(r[0], r[1], sum(r[2]), limits(r, None), limits(r, 4)) for r in x],
                label(x, None),
                label(x, 4),
            )


if __name__ == "__main__":
    run()
