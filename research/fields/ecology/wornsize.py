"""Within-inventory shape and wear. Exact conditional rank distributions."""

import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
from statistics import mean

import mnasra


def shape(row, add=0):
    return Fraction(round(100 * row[9]), round(100 * row[11]) + add)


def points(a, b):
    return sum(2 * (x > y) + (x == y) for x in a for y in b)


def distribution(values, k):
    # Doubled midranks, zero indexed. Within-marked pairs contribute k*(k-1).
    n = len(values)
    ranks = [points([v], values) - 1 for v in values]
    dp = [Counter() for _ in range(k + 1)]
    dp[0][0] = 1
    for i, r in enumerate(ranks):
        for j in range(min(i + 1, k), 0, -1):
            for t, count in dp[j - 1].items():
                dp[j][t + r] += count
    assert sum(dp[k].values()) == comb(n, k)
    return {t - k * (k - 1): count for t, count in dp[k].items()}


def split(rows, flag, measure):
    return tuple(
        [measure(r) for r in rows if (r[flag] == "Y") == label]
        for label in [True, False]
    )


def stratified(rows, flag, keys):
    groups = defaultdict(list)
    for r in rows:
        groups[tuple(r[j] for j in keys)].append(r)
    observed = pairs = used = 0
    dist = {0: 1}
    for group in groups.values():
        a, b = split(group, flag, shape)
        if not a or not b:
            continue
        used += len(a)
        pairs += len(a) * len(b)
        observed += points(a, b)
        nxt = Counter()
        for x, m in distribution(a + b, len(a)).items():
            for y, n in dist.items():
                nxt[x + y] += m * n
        dist = nxt
    tail = sum(
        v for t, v in dist.items() if abs(t - pairs) >= abs(observed - pairs)
    ) / sum(dist.values())
    return used, pairs, observed / (2 * pairs), tail


def tipping(rows):
    a, b = split(rows, 23, lambda r: r)

    def score(i):
        return points([shape(r, i) for r in a], [shape(r) for r in b])

    lo, hi = 0, 300
    target = len(a) * len(b)
    assert score(lo) > target >= score(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if score(mid) > target:
            lo = mid
        else:
            hi = mid
    return lo, hi, score(lo), score(hi), target


def square_test(rows):
    groups = defaultdict(list)
    for r in rows:
        if all(r[3:6]):
            groups[r[2]].append(r)
    differences = []
    for group in groups.values():
        a, b = split(group, 23, shape)
        if a and b:
            differences.append(points(a, b) - len(a) * len(b))
    dist = Counter({0: 1})
    for d in differences:
        nxt = Counter()
        for v, n in dist.items():
            nxt[v + d] += n
            nxt[v - d] += n
        dist = nxt
    tail = sum(n for v, n in dist.items() if abs(v) >= abs(sum(differences))) / sum(
        dist.values()
    )
    return (
        len(differences),
        sum(d > 0 for d in differences),
        sum(d < 0 for d in differences),
        tail,
    )


def report(rows):
    complete = [r for r in rows if r[10] == r[12] == "Y"]
    for label, group in [
        ("all", rows),
        ("both", complete),
        ("type-a complete", [r for r in complete if r[15] == "a"]),
    ]:
        print(label, len(group))
        for flag in (23, 31):
            a, b = split(group, flag, shape)
            print(
                flag,
                len(a),
                len(b),
                *(
                    f"{float(v):.4f}"
                    for v in [mean(a), mean(b), points(a, b) / (2 * len(a) * len(b))]
                ),
            )
        print("height addition in hundredths and points", *tipping(group))
    print(
        "squares informative positive negative sign-flip tail", *square_test(complete)
    )
    for label, subset in [
        ("no dorsal or spiral facet", [r for r in complete if not r[26] and not r[29]]),
        ("lip facet only vs none", [r for r in complete if not any(r[25:30])]),
        ("located", [r for r in complete if all(r[3:6])]),
    ]:
        a, b = split(subset, 23, shape)
        print(label, len(a), len(b), f"{points(a, b) / (2 * len(a) * len(b)):.4f}")
    for limit in [10, 25, 50, 100]:
        a, b = split(complete, 23, lambda r: r)
        compared = [
            (u[9], v[9])
            for u in a
            for v in b
            if abs(round(100 * u[11]) - round(100 * v[11])) <= limit
        ]
        print(
            "height tolerance 0.01 mm",
            limit,
            len(compared),
            f"{sum((u > v) + 0.5 * (u == v) for u, v in compared) / len(compared):.4f}",
        )
    for j in [9, 11]:
        for group in [complete, [r for r in rows if r[j + 1] == "Y"]]:
            a, b = split(group, 23, lambda r, j=j: r[j])
            print(
                j,
                len(group),
                len(a),
                f"{mean(a) - mean(b):.3f} {points(a, b) / (2 * len(a) * len(b)):.4f}",
            )
    for flag in [23, 31]:
        for keys in [(), (21,), (16,), (2,), (21, 16), (2, 16), (2, 16, 21)]:
            group = [r for r in complete if 2 not in keys or all(r[3:6])]
            k, n, p, t = stratified(group, flag, keys)
            print(flag, keys, k, n, f"{p:.4f} {t:.6f}")
    for label, group in [
        ("square", [r for r in complete if all(r[3:6])]),
        ("hole", complete),
    ]:
        key = 2 if label == "square" else 21
        scores = []
        for item in {r[key] for r in group}:
            a, b = split([r for r in group if r[key] != item], 23, shape)
            scores.append(points(a, b) / (2 * len(a) * len(b)))
        print(label, "omit one", f"{min(scores):.4f} {max(scores):.4f}")


if __name__ == "__main__":
    report(mnasra.read(sys.argv[1]))
