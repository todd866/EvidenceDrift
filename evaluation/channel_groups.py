"""Recheck opposite primary results against group IDs on the original registry record."""

import hashlib
import json
import sys
import time
from collections import Counter
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

from evaluation.channel_fetch import collect, trial_id
from evaluation.channel_primary import primary, side


def opposite(m):
    return {"low", "high"} <= {side(a.get("pValue"), Decimal(".05")) for a in m}


def roles(measures):
    result = set()
    for m in measures:
        if not opposite(m):
            continue
        result.add("same measure")
        for a in m:
            if side(a.get("pValue"), Decimal(".05")) != "low":
                continue
            for b in m:
                if side(b.get("pValue"), Decimal(".05")) != "high":
                    continue
                left, right = [tuple(sorted(v.get("groupIds", []))) for v in (a, b)]
                if not left or not right:
                    result.add("unknown group")
                    continue
                if left != right:
                    result.add("different groups")
                    continue
                result.add("same groups")
                if a.get("statisticalMethod") and a["statisticalMethod"] == b.get(
                    "statisticalMethod"
                ):
                    result.add("same groups and method")
                    if (
                        a.get("nonInferiorityType")
                        == b.get("nonInferiorityType")
                        == "SUPERIORITY"
                    ):
                        result.add("superiority")
                        if len(set(left)) == 2:
                            result.add("two groups")
    return result


def follow(stats, folder, online=False):
    ids = sorted(k for k, v in stats.items() if any(opposite(m) for m in v))
    folder.mkdir(exist_ok=True)
    counts = Counter()
    for i in range(0, len(ids), 80):
        part = ids[i : i + 80]
        q = urlencode(
            {
                "query.id": " OR ".join(part),
                "fields": "NCTId,OutcomeMeasureType,OutcomeAnalysis",
                "pageSize": 100,
            }
        )
        f = folder / (hashlib.sha256(q.encode()).hexdigest() + ".json")
        if not f.exists():
            if not online:
                raise ValueError("missing batch")
            time.sleep(1)
            raw = urlopen(
                "https://clinicaltrials.gov/api/v2/studies?" + q, timeout=75
            ).read()
            data = {}
            for x in json.loads(raw)["studies"]:
                k = trial_id(x)
                if k in data:
                    raise ValueError("repeated trial")
                data[k] = [
                    [
                        {
                            field: a.get(field)
                            for field in (
                                "pValue",
                                "groupIds",
                                "nonInferiorityType",
                                "statisticalMethod",
                            )
                        }
                        for a in m.get("analyses", [])
                    ]
                    for m in x["resultsSection"]["outcomeMeasuresModule"][
                        "outcomeMeasures"
                    ]
                    if m.get("type") == "PRIMARY"
                ]
            tmp = f.with_suffix(".part")
            tmp.write_text(
                json.dumps({"data": data, "digest": hashlib.sha256(raw).hexdigest()})
            )
            tmp.replace(f)
        cache = json.loads(f.read_text())["data"]
        if sorted(cache) != part:
            raise ValueError("IDs changed")
        for k, ms in cache.items():
            for m in ms:
                for a in m:
                    a["groupIds"] = a.get("groupIds") or []
            if [
                [{t: v for t, v in a.items() if t != "groupIds"} for a in m] for m in ms
            ] != stats[k]:
                raise ValueError("outcome data changed")
            counts.update(roles(ms))
    return counts


if __name__ == "__main__":
    root = Path(sys.argv[1])
    print(
        follow(
            primary(list(collect(root / "channels")), root / "channel-primary"),
            root / "channel-groups",
            "--fetch" in sys.argv,
        )
    )
