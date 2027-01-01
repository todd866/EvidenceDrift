"""S1826 and two annual registry cohorts. Public aggregate counts only."""

from saeterms import fetch, screen
from hashlib import sha256
from fractions import Fraction
from collections import Counter
import json


def contrast(r):
    ae = r["resultsSection"]["adverseEventsModule"]
    g, h = ae["eventGroups"]
    n, m = [x["seriousNumAtRisk"] for x in (g, h)]
    if any(z.get("otherNumAtRisk") != z["seriousNumAtRisk"] for z in (g, h)):
        return

    def extract(kind):
        out = {}
        for e in ae.get(kind + "Events", []):
            k = e.get("term", "").strip().casefold()
            if k in out or not k:
                return {}
            cells = {x["groupId"]: x for x in e.get("stats", [])}
            if any(
                z["id"] not in cells
                or cells[z["id"]].get("numAtRisk") != z["seriousNumAtRisk"]
                or cells[z["id"]].get("numAffected") is None
                for z in (g, h)
            ):
                return {}
            out[k] = tuple(cells[z["id"]]["numAffected"] for z in (g, h))
        return out

    a = extract("serious")
    b = extract("other")
    if not a or not b:
        return
    counters = Counter()
    values = []
    for k in sorted(a.keys() & b.keys()):
        (x, y), (u, v) = a[k], b[k]
        s = (x * m > y * n) - (x * m < y * n)
        t = (min(n, x + u) * m < max(y, v) * n) * -1 + (
            min(m, y + v) * n < max(x, u) * m
        )
        counters[s, t] += 1
        values.append((k, x, y, u, v, s, t))
    return n, m, counters, values


def report(reader=fetch):
    cohort = {}
    for year in (2025, 2026):
        pick = []
        for r in reader(year):
            x = screen(r)
            if isinstance(x, str):
                continue
            ident = r["protocolSection"]["identificationModule"]["nctId"]
            (n, u, _), (m, v, _) = x
            if min(n, m) >= 100:
                pick.append((abs(Fraction(u, n) - Fraction(v, m)), ident))
            result = contrast(r)
            if result is None:
                continue
            if len(result[-1]) >= 10:
                assert ident not in cohort
                cohort[ident] = result
            if ident == "NCT03907488":
                assert (n, u, m, v) == (481, 140, 476, 18)
                print("S1826", n, u, m, v, result[2])
                for term, x1, y1, a, b, d, j in result[-1]:
                    print(
                        term,
                        x1,
                        y1,
                        (max(x1, a), min(n, x1 + a)),
                        (max(y1, b), min(m, y1 + b)),
                        d,
                        j,
                    )
        print(year, max(pick))
    print("records", len(cohort))
    pin = {k: (n, m, rows) for k, (n, m, c, rows) in cohort.items()}
    print(
        sha256(
            json.dumps(pin, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
    )
    for gap in (0, 1):
        ratios = {}
        for k, (n, m, c, rows) in cohort.items():
            opp = sum(
                s * t < 0 and 100 * abs(x * m - y * n) >= gap * n * m
                for _, x, y, a, b, s, t in rows
            )
            ratios[k] = Fraction(opp, len(rows))
        target = ratios["NCT03907488"]
        print(
            "gap, S1826 fraction, higher, equal, with any reversal",
            gap,
            target,
            sum(f > target for f in ratios.values()),
            sum(f == target for f in ratios.values()),
            sum(f > 0 for f in ratios.values()),
        )


if __name__ == "__main__":
    report()
