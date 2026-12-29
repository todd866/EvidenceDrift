"""Measure trial reach in PubMed. Replay uses only locally cached bibliographic records."""

import gzip
import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import chain
from math import ceil
from pathlib import Path
from statistics import median
from urllib.request import Request, urlopen

from evaluation.channel_fetch import candidates, collect, fetch_publications, trial_id
from evaluation.channel_primary import numeric, primary
from evaluation.channel_selection import fields, outcomes
from evaluation.cited_trials import collect as citations


def identify(root):
    items = list(collect(root / "channels"))
    stats = primary(items, root / "channel-primary")
    pubs = fetch_publications(items, root / "channel-pubmed")
    trials = {}
    for x in items:
        k = trial_id(x)
        m = stats.get(k, [])
        if len(m) != 1 or len(m[0]) != 1:
            continue
        op, v = numeric(m[0][0]["pValue"])
        if op != "=" or v == Decimal(".05"):
            continue
        ok = sorted(
            int(p)
            for p in candidates(x)
            if p in pubs and outcomes(x, {p: pubs[p]})["single"]
        )
        if bool(ok) != outcomes(x, pubs)["single"] or k in trials:
            raise ValueError("cohort mismatch")
        sponsor, cells = fields(x)
        trials[k] = {"value": str(v), "industry": sponsor, "cells": cells, "reports": ok}
    return trials


def graph(root):
    trials = identify(root)
    ids = {p for r in trials.values() for p in r["reports"]}
    if len(ids) != sum(len(r["reports"]) for r in trials.values()):
        raise ValueError("multiple trial IDs")
    folder = root / "reach"
    folder.mkdir(exist_ok=True)
    manifest = {"batches": {}}
    (folder / "trials.json").write_text(json.dumps(trials, sort_keys=True))
    print(len(trials), len(ids), flush=True)
    links = citations(folder, ids, manifest)
    (folder / "links.json").write_text(json.dumps(links, sort_keys=True))
    (folder / "manifest.json").write_text(json.dumps(manifest, sort_keys=True))
    print(len(set().union(*links.values())), sum(map(len, links.values())), flush=True)
    return links


def summaries(ids, folder, online=False):
    folder.mkdir(exist_ok=True, parents=True)
    ids = sorted(set(ids))
    for i in range(0, len(ids), 300):
        part = ids[i : i + 300]
        address = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="
            + ",".join(map(str, part))
        )
        f = folder / (hashlib.sha256(address.encode()).hexdigest() + ".json.gz")
        if not f.exists():
            if not online:
                raise ValueError("missing summary batch")
            for attempt in range(6):
                try:
                    time.sleep(0.7 * 2**attempt)
                    with urlopen(
                        Request(address, headers={"Accept-Encoding": "gzip"}),
                        timeout=100,
                    ) as r:
                        b = r.read()
                        if b.startswith(b"\x1f\x8b"):
                            b = gzip.decompress(b)
                    response = json.loads(b)
                    if response.get("error") or not response.get("result", {}).get(
                        "uids"
                    ):
                        raise ValueError("empty summary")
                    tmp = f.with_suffix(".part")
                    tmp.write_bytes(gzip.compress(b, mtime=0))
                    tmp.replace(f)
                    break
                except Exception as e:
                    print(i, attempt, str(e)[:100], flush=True)
                    if attempt == 5:
                        raise
        data = json.loads(gzip.decompress(f.read_bytes()))["result"]
        got = list(map(int, data["uids"]))
        if len(set(got)) != len(got) or set(got) - set(part):
            raise ValueError("wrong PMID batch")
        for k in got:
            a = data[str(k)]
            if a.get("error"):
                continue
            if int(a["uid"]) != k:
                raise ValueError("different record")
            yield k, a
        if i % 3000 == 0:
            print(i, len(ids), file=sys.stderr, flush=True)


def retrieve(folder):
    g = {
        int(k): set(v)
        for k, v in json.loads((folder / "links.json").read_text()).items()
    }
    refs = set().union(*g.values())
    for label, ids in [("seeds", set(g)), ("citing", refs)]:
        n = sum(1 for _ in summaries(ids, folder / label, True))
        print(label, len(ids), n, flush=True)


REVIEW = {"Systematic Review", "Meta-Analysis"}
GUIDE = {"Guideline", "Practice Guideline"}


def year(a):
    for field in ("epubdate", "pubdate"):
        v = (a.get(field) or "")[:4]
        if v.isdigit() and len(v) == 4:
            return int(v)
    return None


def classify(trials, links, seeds, citing):
    ids = [v for t in trials.values() for v in t["reports"]]
    if len(set(ids)) != len(ids) or set(ids) != set(links):
        raise ValueError("trial to report mismatch")
    for k, t in trials.items():
        p = Decimal(t["value"])
        if not 0 <= p <= 1 or p == Decimal(".05"):
            raise ValueError("invalid comparison")
        r = set(t["reports"])
        sources = set().union(*(links[v] for v in r)) - r
        dates = [year(seeds.get(v, {})) for v in r]
        start = min(dates) if dates and None not in dates else None
        stages = defaultdict(set)
        stages["linked"] = r
        stages["any"] = sources
        for v in sources:
            a = citing.get(v, {})
            kinds = set(a.get("pubtype") or [])
            if not kinds:
                stages["unknown"].add(v)
            if "Retracted Publication" in kinds:
                stages["retracted"].add(v)
            if kinds & (REVIEW | {"Network Meta-Analysis"}):
                stages["expanded"].add(v)
            if kinds & REVIEW:
                stages["review"].add(v)
                if "Retracted Publication" not in kinds:
                    stages["active_review"].add(v)
            if kinds & GUIDE:
                stages["guide"].add(v)
            if "Meta-Analysis" in kinds:
                stages["meta"].add(v)
            y = year(a)
            if y is None:
                stages["undated"].add(v)
            elif start and start <= y < start + 3:
                stages["early"].add(v)
                if kinds & REVIEW:
                    stages["early_review"].add(v)
        yield {
            "id": k,
            "low": p < Decimal(".05"),
            "near": Decimal(".025") <= p <= Decimal(".075"),
            "control": (t["industry"], *t["cells"][:3]),
            "start": start,
            "stages": stages,
        }


def split(rows):
    return [[r for r in rows if r["low"] == flag] for flag in (True, False)]


def describe(rows):
    result = []
    for group in split(rows):
        counts = {"n": len(group)}
        for tag in (
            "linked",
            "any",
            "review",
            "guide",
            "meta",
            "expanded",
            "active_review",
            "retracted",
            "unknown",
            "early",
            "early_review",
            "undated",
        ):
            sizes = [len(r["stages"].get(tag, ())) for r in group]
            counts[tag] = [
                sum(x > 0 for x in sizes),
                sum(sizes),
                median(sizes) if sizes else None,
            ]
        result.append(counts)
    return result


def standardize(rows, time=False, overlap=False):
    strata = defaultdict(list)
    for r in rows:
        if time and r["start"] is None:
            continue
        strata[r["control"] + ((r["start"],) if time else ())].append(r)
    total = 0
    numer = Counter()
    for cell in strata.values():
        sides = split(cell)
        if not all(sides):
            continue
        mass = len(sides[0]) * len(sides[1]) / len(cell) if overlap else len(cell)
        total += mass
        for i, side in enumerate(sides):
            numer["n", i] += len(side)
            for tag in ("linked", "any", "review", "guide", "early", "early_review"):
                sizes = [len(r["stages"].get(tag, ())) for r in side]
                numer[tag, i] += mass * sum(x > 0 for x in sizes) / len(side)
                numer[tag + "_mean", i] += mass * sum(sizes) / len(side)
    return {
        k: [numer[k, i] / (1 if k == "n" else total) for i in range(2)]
        for k in sorted({k for k, _ in numer})
    }


def weights(rows, tag):
    # Each source gets one vote split equally between trials it cites.
    hits = Counter(chain.from_iterable(r["stages"].get(tag, ()) for r in rows))
    low = Counter(
        chain.from_iterable(r["stages"].get(tag, ()) for r in rows if r["low"])
    )
    return {
        "unique": len(hits),
        "edges": sum(hits.values()),
        "low_edges": sum(low.values()),
        "fractional_low": sum(low[v] / hits[v] for v in sorted(hits)) / len(hits)
        if hits
        else None,
    }


def audit(rows, last_full):
    linked = [r for r in rows if r["stages"]["linked"]]
    ranked = sorted(linked, key=lambda r: (-len(r["stages"]["any"]), r["id"]))
    mature = [r for r in linked if r["start"] and r["start"] + 2 <= last_full]
    groups = {
        "multi": [r for r in linked if len(r["stages"]["linked"]) > 1],
        "all": rows,
        "linked": linked,
        "single": [r for r in linked if len(r["stages"]["linked"]) == 1],
        "trim": ranked[ceil(len(linked) / 100) :],
        "mature": mature,
        "near": [r for r in linked if r["near"]],
        "industry": [r for r in linked if r["control"][0]],
        "other": [r for r in linked if not r["control"][0]],
    }
    return {
        key: {
            "counts": describe(g),
            "adjusted": standardize(g),
            "dated": standardize(g, True),
            "overlap": standardize(g, True, True),
            "weights": {
                tag: weights(g, tag)
                for tag in ("any", "review", "guide", "early", "early_review")
            },
        }
        for key, g in groups.items()
    }


def replay(folder):
    trials = json.loads((folder / "trials.json").read_text())
    links = {
        int(k): set(v)
        for k, v in json.loads((folder / "links.json").read_text()).items()
    }
    seeds = dict(summaries(links, folder / "seeds"))
    refs = set().union(*links.values())
    citing = {
        k: {name: a.get(name) for name in ("epubdate", "pubdate", "pubtype")}
        for k, a in summaries(refs, folder / "citing")
    }
    return list(classify(trials, links, seeds, citing))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if sys.argv[2] == "collect":
        graph(root)
        retrieve(root / "reach")
    elif sys.argv[2] == "replay":
        print(
            json.dumps(audit(replay(root / "reach"), int(sys.argv[3])), sort_keys=True)
        )
    else:
        raise ValueError("expected collect or replay")
