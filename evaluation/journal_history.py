"""What would a fixed audit budget recover from an earlier journal history?"""

import csv
import json
from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import groupby
from pathlib import Path

from .journal_extract import COLUMNS
from .pmdb_range import hashed


@dataclass(frozen=True)
class Journal:
    name: str
    iso: str
    prior: int
    recent: int
    papers: int
    events: int
    single: int

    def __post_init__(self):
        if not self.name or not (
            0 <= self.recent <= self.prior
            and 0 <= self.single <= self.events <= self.papers
        ):
            raise ValueError("inconsistent journal counts")


def sample(rows):
    return [r for r in rows if r.prior >= 500 and r.papers > 0]


def totals(rows):
    return {
        "journals": len(rows),
        "prior": sum(r.prior for r in rows),
        "recent": sum(r.recent for r in rows),
        "papers": sum(r.papers for r in rows),
        "events": sum(r.events for r in rows),
        "with_event": sum(bool(r.events) for r in rows),
    }


def groups(rows):
    return {
        "exposed": totals([r for r in rows if r.recent]),
        "reference": totals([r for r in rows if not r.recent]),
    }


def standardize(rows):
    """Apply each reference rate to exposed articles in the same volume band."""
    bands = []
    papers = events = 0
    expected = Fraction()
    for low in (500, 1000, 2000, 4000, 8000):
        cells = groups(
            [r for r in rows if r.prior >= low and (low == 8000 or r.prior < 2 * low)]
        )
        a, b = cells["exposed"], cells["reference"]
        if a["papers"] and b["papers"]:
            papers += a["papers"]
            events += a["events"]
            expected += Fraction(a["papers"] * b["events"], b["papers"])
        bands.append({"minimum": low, **cells})
    return {
        "bands": bands,
        "exposed_papers": papers,
        "exposed_events": events,
        "expected_at_control_rates": float(expected),
    }


def budget(rows, k, metric):
    """Select before measuring outcomes. Randomize over articles tied at the cutoff."""
    if (
        metric not in {"rate", "count", "output"}
        or type(k) is not int
        or not 0 <= k <= sum(r.papers for r in rows)
    ):
        raise ValueError("invalid metric or budget")

    def score(r):
        if metric == "rate":
            return Fraction(r.recent, r.prior)
        return r.recent if metric == "count" else r.prior

    ranked = sorted(rows, key=lambda r: (-score(r), r.name, r.iso))

    def spent(blocks):
        remaining = k
        result = Fraction()
        for block in blocks:
            if not remaining:
                break
            pool = totals(list(block))
            n = pool["papers"]
            if n:
                take = min(n, remaining)
                result += Fraction(take * pool["events"], n)
                remaining -= take
        return float(result)

    return {
        "expected": spent(g for _, g in groupby(ranked, key=score)),
        "alphabetical": spent([r] for r in ranked),
    }


def merge_titles(rows):
    for name, chunk in groupby(
        sorted(rows, key=lambda r: r.name), key=lambda r: r.name
    ):
        members = list(chunk)
        yield Journal(
            name, "", *(sum(getattr(r, k) for r in members) for k in COLUMNS[2:])
        )


def evaluate(rows):
    if len({(r.name, r.iso) for r in rows}) != len(rows):
        raise ValueError("duplicate journal")
    eligible = sample(rows)
    if not eligible:
        raise ValueError("no eligible papers")
    all_counts = totals(eligible)
    k = all_counts["papers"] // 10
    worst = min(eligible, key=lambda r: (-r.events, r.name, r.iso))
    remainder = [r for r in eligible if r != worst]
    indiv = [replace(r, events=r.single) for r in eligible]
    strata = {}
    for low, high in [(0, 0), (1, 1), (2, 4), (5, None)]:
        strata[low] = totals(
            [
                r
                for r in eligible
                if low <= r.recent and (high is None or r.recent <= high)
            ]
        )

    def compare(group):
        target = sum(r.papers for r in group) // 10
        return {
            "groups": groups(group),
            "standardized": standardize(group),
            "k": target,
            "rate_budget": budget(group, target, "rate"),
        }

    combined = list(merge_titles(rows))
    # Exploratory stress test. Only evaluation uses the later event count.
    ordered = sorted(eligible, key=lambda r: (-r.events, r.name, r.iso))
    return {
        "stress": {k: compare(ordered[k:]) for k in (3, 5, 10) if k < len(ordered)},
        "all": totals(rows),
        "eligible": all_counts,
        "excluded": totals([r for r in rows if r.prior < 500 or not r.papers]),
        "main": compare(eligible),
        "strata": strata,
        "without_largest_event_journal": compare(remainder),
        "single_target_only": compare(indiv),
        "title_only": compare(sample(combined)),
        "merged_keys": len(rows) - len(combined),
        "budget": {
            "k": k,
            "uniform": k * all_counts["events"] / all_counts["papers"],
            **{
                metric: budget(eligible, k, metric)
                for metric in ("rate", "count", "output")
            },
        },
    }


def load(root):
    report = json.loads((root / "journal_flow.json").read_text())
    cells = root / "journal_cells.tsv"
    if hashed(cells) != report["hashes"][cells.name]:
        raise ValueError("changed cells")
    with cells.open(encoding="utf-8", newline="") as stream:
        lines = csv.reader(stream, delimiter="\t")
        if next(lines) != list(COLUMNS):
            raise ValueError("wrong columns")
        rows = [Journal(name, iso, *map(int, fields)) for name, iso, *fields in lines]
    t = totals(rows)
    if any(t[k] != report["flow"][k] for k in ("papers", "prior")):
        raise ValueError("totals disagree")
    return rows


if __name__ == "__main__":
    import sys

    print(json.dumps(evaluate(load(Path(sys.argv[1]))), indent=2))
