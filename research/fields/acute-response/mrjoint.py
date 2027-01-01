from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
from sys import argv
from collections import Counter
import xml.etree.ElementTree as ET

f = Path(argv[1])
assert (
    sha256(f.read_bytes()).hexdigest()
    == "ebece8265c8d98d9cf6f47db5bf33bef9250f1020c58e67909ad0dcd06e45a9c"
)
z = ZipFile(f)
strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]


def read(i):
    for row in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).findall(
        ".//{*}row"
    ):
        out = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v is not None:
                out[cell.get("r").rstrip("0123456789")] = (
                    strings[int(v)] if cell.get("t") == "s" else v
                )
        if out:
            yield out


from scoregrid import possible


def construct(bounds, s, q):
    # Baseline distance below 100 in steps of 100/12. Use a bit set of
    # attainable sums of squares for each total. Record paths in blocks.
    if sum(a for a, b in bounds) > s or sum(b for a, b in bounds) < s:
        return False
    left = sum(a for a, b in bounds)
    states = {0: 1}
    checkpoints = {}
    mask = (1 << (q + 1)) - 1

    def step(states, a, b, left):
        out = {}
        for x, bits in states.items():
            for d in range(a, min(b, s - left - x) + 1):
                out[x + d] = out.get(x + d, 0) | ((bits << (d * d)) & mask)
        return out

    for j, (a, b) in enumerate(bounds):
        if j % 16 == 0:
            checkpoints[j] = (states, left)
        left -= a
        states = step(states, a, b, left)
    if not ((states.get(s, 0) >> q) & 1):
        return False
    total, ss = s, q
    proof = []
    for j in reversed(list(checkpoints)):
        st, left = checkpoints[j]
        prev = []
        for a, b in bounds[j : j + 16]:
            prev.append((st, a, b))
            left -= a
            st = step(st, a, b, left)
        for st, a, b in reversed(prev):
            d = next(
                d
                for d in range(a, b + 1)
                if ss >= d * d and (st.get(total - d, 0) >> (ss - d * d)) & 1
            )
            proof.append(d)
            total -= d
            ss -= d * d
    assert len(proof) == len(bounds) and all(
        a <= d <= b for d, (a, b) in zip(reversed(proof), bounds)
    )
    assert sum(proof) == s and sum(x * x for x in proof) == q
    return True


def baseline(g, visits, n, mu, sd):
    bounds = []
    for row in g:
        vals = [row[k] for k in visits if k in row]
        if vals:
            bounds.append((max([0] + vals), 12 + min([0] + vals)))
    assert len(bounds) <= n and all(a <= b for a, b in bounds)
    bounds += [(0, 12)] * (n - len(bounds))
    for s, q in possible(n, 12, mu, sd):
        if construct(bounds, 12 * n - s, 144 * n - 24 * s + q):
            return s, q
    return None


h, *rows = read(2)
assert len(rows) == len({r["A"] for r in rows}) == 568
keys = ["FS", "FZ", "GG", "GN"]
for k, flag, time in zip(keys, ["FO", "FV", "GC", "GJ"], ["6M", "1Y", "3Y", "5Y"]):
    assert h[k] == time + "_global_change" and h[flag] == time + "_C30"
    assert all((k in r) == (r[flag] == "1") for r in rows)
    assert all(
        abs(float(r[k]) * 0.12 - round(float(r[k]) * 0.12)) < 1e-6
        for r in rows
        if k in r
    )
for arm, n, mu, sd in [("1", 221, 740, 191), ("2", 230, 765, 190)]:
    g = [
        {k: round(float(r[k]) * 0.12) for k in keys if k in r}
        for r in rows
        if r["C"] == arm
    ]
    assert len(g) == (285 if arm == "1" else 283)
    five = [r["GN"] for r in g if "GN" in r]
    three_only = [r["GG"] for r in g if "GG" in r and "GN" not in r]

    def cost(xs):
        return sum((500 * max(x, 0)) ** 2 for x in xs)

    budget = n * ((6000 - (mu * 6 - 3)) ** 2 + (sd * 6 + 3) ** 2)
    print(
        arm,
        "5y n, cost",
        len(five),
        cost(five),
        "3y only n, cost",
        len(three_only),
        cost(three_only),
        "budget",
        budget,
    )
    assert cost(five) + cost(three_only) > budget
    linked = cost([max(r.get("GN", 0), r.get("GG", 0)) for r in g])
    assert linked >= cost(five) + cost(three_only)
    print("linked cost", linked)
    for visits in [keys[:3], ["GG"], ["GN"]]:
        witness = baseline(g, visits, n, mu, sd)
        print("compatible", visits, witness)
        assert witness is not None
    # Counterfactual only. Reassign year-three values within arm, preserving
    # who has data at each visit but allowing values to cross attendance strata.
    alt = [dict(r) for r in g]
    tg = sorted((r for r in alt if "GG" in r), key=lambda r: r.get("GN", 0))
    for r, v in zip(tg, sorted(r["GG"] for r in tg)):
        r["GG"] = v
    assert all(x.keys() == y.keys() for x, y in zip(g, alt))
    assert all(
        sorted(r[k] for r in g if k in r) == sorted(r[k] for r in alt if k in r)
        for k in keys
    )
    witness = baseline(alt, ["GG", "GN"], n, mu, sd)
    print("rematched years 3 and 5", witness)
    assert witness is not None
