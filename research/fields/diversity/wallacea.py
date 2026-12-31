"""Reanalyse published population-level qpAdm fits. No genotype data."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from statistics import median
from subprocess import check_output
import openpyxl
from scipy.stats import chi2

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd02.xlsx"
PIN = "56f1b2b7d23a091ad5138820d819032fcda481aff94539d4adf2755e284a17b6"
PROXY = {0, 7}
O = frozenset([0, 4, 5])
T = frozenset([4, 5, 7])


def read():
    raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", URL])
    assert sha256(raw).hexdigest() == PIN
    sheet = openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True).active
    rows = list(sheet.values)
    assert len(rows) == 55 and rows[3][10:18:7] == ("ONGE", "TOALEAN")
    groups = defaultdict(dict)
    key = None
    for v in rows[4:]:
        key = v[2] or key
        if key in {"SRG!", "BOR"}:
            continue
        assert key and v[9] and v[7] > 0.01 and abs(chi2.sf(v[6], v[5]) - v[7]) < 1e-8
        w = {i: p for i, p in enumerate(v[10:20]) if p != "NA"}
        model = frozenset(w)
        assert len(model) == len(v[3].split(",")) and model not in groups[key]
        assert abs(sum(w.values()) - 1) < 1e-8 and all(0 <= p <= 1 for p in w.values())
        assert 5 in model and model & {1, 2, 3, 4}
        groups[key][model] = (w, v[7], min(p / v[20 + i] for i, p in w.items()))
    assert len(groups) == 14
    return groups


def summarize(groups, p=0.01, z=0, short=False):
    selected = []
    for group in groups.values():
        models = [m for m, (_, pv, ratio) in group.items() if pv > p and ratio >= z]
        if models and short:
            models = [m for m in models if len(m) == min(map(len, models))]
        if models:
            selected.append(models)
    flags = [[bool(m & PROXY) for m in ms] for ms in selected]
    print(
        p,
        z,
        short,
        sum(map(len, selected)),
        len(selected),
        sum(map(any, flags)),
        sum(map(all, flags)),
        sum(not any(f) for f in flags),
        sum(T in ms or O in ms for ms in selected),
    )


def sensitivity(groups):
    print("q per-target fraction mean bounds, >=.75 every / any")
    for q in (0, 0.2):
        ratios = []
        for g in groups.values():
            values = []
            for w, _, _ in g.values():
                direct = sum(w.get(i, 0) for i in PROXY)
                mel = sum(w.get(i, 0) for i in (1, 2, 3, 4))
                values.append((mel - q * w.get(4, 0)) / (mel + direct))
            ratios.append((min(values), max(values)))
        print(
            q,
            *(f"{sum(v) / len(v):.5f}" for v in zip(*ratios)),
            *(sum(x >= 0.75 for x in v) for v in zip(*ratios)),
        )

    # Assign q of the Sorong coefficient to an older local source.
    # This is conditional bookkeeping, not a second fitted admixture graph.
    def contrast(w, q):
        direct = sum(w.get(i, 0) for i in PROXY)
        mel = sum(w.get(i, 0) for i in (1, 2, 3, 4))
        return direct - mel + 2 * q * w.get(4, 0)

    def bounds(q):
        rows = [[contrast(w, q) for w, _, _ in g.values()] for g in groups.values()]
        lo, hi = map(lambda f: list(map(f, rows)), (min, max))
        return (
            sum(lo) / len(rows),
            sum(hi) / len(rows),
            sum(v > 0 for v in lo),
            sum(v > 0 for v in hi),
        )

    print("q mean contrast bounds (pp) targets positive every / any")
    for q in (0, 0.2, 0.5, 1):
        lo, hi, a, b = bounds(q)
        print(q, f"{lo * 100:.4f}", f"{hi * 100:.4f}", a, b)
    for side in (0, 1):
        lo, hi = 0.0, 1.0
        if bounds(hi)[side] <= 0:
            print("no crossing", side)
            continue
        assert bounds(lo)[side] < 0
        for _ in range(50):
            mid = (lo + hi) / 2
            if bounds(mid)[side] > 0:
                hi = mid
            else:
                lo = mid
        print("crossing", side, f"{hi:.6f}")


def run(groups):
    sensitivity(groups)
    print("p z shortest fits targets any every none highlighted")
    for p, z in [(0.01, 0), (0.05, 0), (0.01, 2.576)]:
        for shortest in (False, True):
            summarize(groups, p, z, shortest)
    print("Onge only, Toalean only, both, neither (highlighted)")
    print(
        *(
            sum((O in g, T in g) == pair for g in groups.values())
            for pair in [(True, False), (False, True), (True, True), (False, False)]
        )
    )
    rows = []
    for g in groups.values():
        if O in g and T in g:
            o, t = g[O][0], g[T][0]
            vals = [100 * (t[i] - o[j]) for i, j in [(7, 0), (4, 4), (5, 5)]]
            assert abs(sum(vals)) < 1e-6
            rows.append(vals)
    print("Toalean minus Onge model, percentage points, min median max positive")
    for name, col in zip(("proxy", "Sorong", "Taiwan"), zip(*rows)):
        print(
            name,
            *(f"{v:.4f}" for v in (min(col), median(col), max(col))),
            sum(x > 0 for x in col),
        )
    for k in (0, 7):
        print(
            "sole reference",
            k,
            "any every",
            sum(any(k in m for m in g) for g in groups.values()),
            sum(all(k in m for m in g) for g in groups.values()),
        )


if __name__ == "__main__":
    run(read())
