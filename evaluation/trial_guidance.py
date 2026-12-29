"""Locate guideline references and inline mentions for manual reading."""

import gzip
import json
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

from evaluation.citation_fetch import one, validate
from evaluation.citation_paths import identify, labels, paths
from evaluation.trial_reach import summaries


def records(guides, seeds, links, folder, prior=None):
    folder.mkdir(exist_ok=True)
    for k, x in sorted(guides.items()):
        ids = {i["idtype"]: i["value"] for i in x["articleids"]}
        incoming = [v for v, s in links.items() if k in s and v != k]
        record = {
            "pmc": ids.get("pmc"),
            "doi": ids.get("doi"),
            "types": x["pubtype"],
            "seeds": incoming,
        }
        if prior and prior.get(str(k), {}).get("status") == "unavailable":
            yield k, prior[str(k)]
            continue
        state = one(folder, k, record)
        file = folder / f"{k}.xml.gz"
        if not file.exists():
            yield (
                k,
                {
                    "status": state["status"],
                    "citations": len(incoming),
                    "attempts": state["attempts"],
                },
            )
            continue
        root = validate(gzip.decompress(file.read_bytes()), k, record)
        refs = labels(root)
        loc = paths(root, refs)
        found = {}
        for v in incoming:
            doi = next(
                (i["value"] for i in seeds[v]["articleids"] if i["idtype"] == "doi"), ""
            )
            status, rid = identify(refs, v, doi)
            found[v] = {"status": status, "mentions": loc.get(rid, [])}
        yield k, {"status": "open", "found": found}


def coverage(data):

    tally = Counter()
    for x in data.values():
        tally[x["status"]] += 1
        for item in x.get("found", {}).values():
            tally[item["status"]] += 1
            if item["mentions"]:
                tally["inline"] += 1
            if any(t["kind"] == "direct" for t in item["mentions"]):
                tally["direct"] += 1
    return tally


def scan(p):
    from evaluation.trial_reach import GUIDE

    siblings = {
        v: set(t["reports"])
        for t in json.loads((p / "trials.json").read_text()).values()
        for v in t["reports"]
    }
    links = {
        int(k): set(v) for k, v in json.loads((p / "links.json").read_text()).items()
    }
    seeds = dict(summaries(links, p / "seeds"))
    guides = {
        k: x
        for k, x in summaries(set().union(*links.values()), p / "citing")
        if GUIDE.intersection(x.get("pubtype") or [])
    }
    links = {k: v - siblings[k] for k, v in links.items()}
    guides = {
        k: x for k, x in guides.items() if any(k in values for values in links.values())
    }
    file = p / "contexts.json"
    data = json.loads(file.read_text()) if file.exists() else {}
    for k, item in records(guides, seeds, links, p / "guidance", data):
        data[str(k)] = item
        tmp = file.with_suffix(".part")
        tmp.write_text(json.dumps(data, sort_keys=True))
        tmp.replace(file)
    if set(map(int, data)) != set(guides):
        raise ValueError("different citation snapshot")
    trials = json.loads((p / "trials.json").read_text())
    return {"records": coverage(data), "trials": trial_coverage(data, trials)}


def trial_coverage(data, trials):
    groups = {}
    for t in trials.values():
        if not t["reports"]:
            continue
        low = Decimal(t["value"]) < Decimal(".05")
        flags = set()
        for x in data.values():
            for v in t["reports"]:
                found = x.get("found", {})
                r = found.get(str(v), found.get(v))
                if not r:
                    continue
                flags.add("open")
                if r["status"] == "identified":
                    flags.add("identified")
                if r["mentions"]:
                    flags.add("inline")
                if any(m["kind"] == "direct" for m in r["mentions"]):
                    flags.add("direct")
        groups.setdefault("below" if low else "above", Counter()).update(flags)
    return groups


if __name__ == "__main__":
    print(json.dumps(scan(Path(sys.argv[1]) / "reach"), sort_keys=True))
