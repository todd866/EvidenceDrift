"""Sharp overlap with unknown within-category unions. Requires saeterms.py."""

import saeterms as s
from collections import defaultdict, Counter
from itertools import product
from hashlib import sha256
import json


def groups(study):
    out = s.screen(study)
    if isinstance(out, str):
        return None
    ae = study["resultsSection"]["adverseEventsModule"]
    arms = []
    for (n, u, c), g in zip(out, ae["eventGroups"], strict=True):
        categories = defaultdict(list)
        for row in ae["seriousEvents"]:
            (x,) = [v["numAffected"] for v in row["stats"] if v["groupId"] == g["id"]]
            categories[row["organSystem"].strip().casefold()].append(x)
        assert sorted(sum(categories.values(), []), reverse=True) == c
        arms.append((n, u, {k: sorted(v) for k, v in sorted(categories.items())}))
    return arms


def interval(u, cols, k):
    lo = [max(v) for v in cols]
    hi = [min(u, sum(v)) for v in cols]
    for h in range(u + 1):
        total = max(sum(lo), u + h)
        if total > sum(hi) or total > u + (k - 1) * h:
            continue
        if sum(max(z - h, 0) for z in lo) > u - h:
            continue
        if sum(min(z, h) for z in hi) < 2 * h:
            continue
        yield h


def construct(u, cols, k, h):
    counts = [max(v) for v in cols]
    upper = [min(u, sum(v)) for v in cols]
    left = max(0, u + h - sum(counts))
    for ceiling in (h, u):
        for i, z in enumerate(upper):
            extra = min(left, max(0, min(ceiling, z) - counts[i]))
            counts[i] += extra
            left -= extra
    assert left == 0
    s.verify((u, u, counts), h, k)
    for size, v in zip(counts, cols):
        assert max(v) <= size <= sum(v)
    return counts


def calc(arms, k=None):
    if k is None:
        k = max(2, max(len(c) for n, u, c in arms))
    z = []
    for n, u, c in arms:
        possible = list(interval(u, list(c.values()), k))
        if not possible:
            return "incompatible", []
        l, r = possible[0], possible[-1]
        for h in (l, r):
            construct(u, list(c.values()), k, h)
        z.append((n, u, l, r))
    return classify(z)


def classify(z):
    (n, u, a, b), (m, v, e, f) = z
    result = (
        "either"
        if a * m < f * n and b * m > e * n
        else "forced" if a * m > f * n or b * m < e * n else "tie"
    )
    return result, z


def paired(u, cols, h, verify=False):
    # At most two term rows per person. h pairs cross categories.
    totals = [sum(v) for v in cols]
    e = sum(totals) - u
    if not 0 <= h <= e <= u:
        return False
    costs = []
    for j, (v, t) in enumerate(zip(cols, totals)):
        for i in range(min(t // 2, t - max(v))):
            left = t - 2 * i
            costs.append((min(left, h) - min(left - 2, h), j, i))
    if len(costs) < e - h:
        return False
    within = Counter(j for _, j, i in sorted(costs)[: e - h])
    if sum(min(t - 2 * within[j], h) for j, t in enumerate(totals)) < 2 * h:
        return False
    if verify:
        # Pair opposite halves of a sorted multiset, truncating each
        # label's multiplicity at the number of pairs.
        def match(labels, k):
            stash = []
            for label, n in Counter(labels).items():
                stash.extend([label] * min(n, k))
            assert len(stash) >= 2 * k
            return list(zip(stash[:k], stash[k : 2 * k]))

        terms = Counter(
            {(j, i): a for j, v in enumerate(cols) for i, a in enumerate(v)}
        )
        remaining = terms.copy()
        pools = defaultdict(list)
        people = []
        for j, v in enumerate(cols):
            for a, b in match(
                [i for i, x in enumerate(v) for _ in range(x)], within[j]
            ):
                people.append(((j, a), (j, b)))
                remaining[j, a] -= 1
                remaining[j, b] -= 1
            for i in range(len(v)):
                pools[j].extend([(j, i)] * remaining[j, i])
        for a, b in match([j for j, pool in pools.items() for _ in pool], h):
            assert a != b
            people.append((pools[a].pop(), pools[b].pop()))
        people.extend((x,) for pool in pools.values() for x in pool)
        assert len(people) == u and all(len(set(v)) == len(v) for v in people)
        assert Counter(x for v in people for x in v) == terms
        assert sum(len({j for j, i in v}) >= 2 for v in people) == h
    return True


def two(arms):
    z = []
    for n, u, c in arms:
        cols = list(c.values())
        e = sum(map(sum, cols)) - u
        if e > u:
            return "incompatible", []
        l = next(h for h in range(e + 1) if paired(u, cols, h))
        r = next(h for h in range(e, -1, -1) if paired(u, cols, h))
        for h in (l, r):
            assert paired(u, cols, h, True)
        z.append((n, u, l, r))
    return classify(z)


def test():
    for split in ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)):
        cat = [i for i, n in enumerate(split) for _ in range(n)]
        outcomes = defaultdict(set)
        for rows in product(range(16), repeat=4):
            u = sum(r > 0 for r in rows)
            c = tuple(sum((r >> j) & 1 for r in rows) for j in range(4))
            counts = [len({cat[j] for j in range(4) if r >> j & 1}) for r in rows]
            h = sum(x >= 2 for x in counts)
            for limit in (2, 4, 0):
                possible = outcomes[u, c, limit]
                if (
                    max(counts) <= limit
                    if limit
                    else max(r.bit_count() for r in rows) <= 2
                ):
                    possible.add(h)
        for (u, c, k), values in outcomes.items():
            cols = [[v for v, t in zip(c, cat) if t == j] for j in range(len(split))]
            if k:
                assert set(interval(u, cols, k)) == values
                for h in values:
                    construct(u, cols, k, h)
            else:
                assert {h for h in range(u + 1) if paired(u, cols, h, True)} == values
        print("checked", split, len(outcomes))


def run(fetch=s.fetch):
    data = {}
    for y in (2025, 2026):
        studies = fetch(y)
        subset = {
            r["protocolSection"]["identificationModule"]["nctId"]: arms
            for r in studies
            if (arms := groups(r))
        }
        assert not data.keys() & subset.keys()
        print(
            y,
            len(subset),
            sha256(
                json.dumps(subset, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest(),
        )
        data.update(subset)
    for fn in [calc, lambda x: calc(x, 2), two]:
        rows = {key: fn(arms) for key, arms in data.items()}
        print(Counter(label for label, z in rows.values()))
        for key in sorted(rows):
            print(key, *rows[key])


if __name__ == "__main__":
    test()
    run()
