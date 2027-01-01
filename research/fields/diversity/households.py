"""Exact sampling of unrelated two-parent families. All quantities are synthetic."""

from collections import Counter
from functools import cache
from math import comb

L = (1,) * 7 + (3,) * 3 + (4,) * 2
S = (2,) * 8 + (3, 5)


def fingerprint(families, k):
    return tuple(sum(comb(n, j) for n in families) for j in range(1, k + 1))


def partitions(n, cap=5):
    if n == 0:
        yield ()
    for i in range(1, min(cap, n) + 1):
        for rest in partitions(n - i, i):
            yield rest + (i,)


@cache
def hist(families):
    """Integer counts by sample size and numbers of singletons, doublets, ..."""
    counts = Counter({(0,) * 5: 1})
    for n in families:
        new = Counter()
        for h, w in counts.items():
            new[h] += w
            for k in range(1, n + 1):
                g = list(h)
                g[k - 1] += 1
                new[tuple(g)] += w * comb(n, k)
        counts = new
    tables = [Counter() for _ in range(sum(families) + 1)]
    for h, w in counts.items():
        tables[sum(i * c for i, c in enumerate(h, 1))][h] = w
    assert all(t.total() == comb(sum(families), n) for n, t in enumerate(tables))
    return tables


def success(a, b):
    """Best probability correct with two equally likely histories and equal denominators."""
    assert a.total() == b.total()
    return (a | b).total() / (2 * a.total())


def joint(a, b):
    """Overlapping mass of a x b versus b x a by exact likelihood-ratio ordering."""
    from fractions import Fraction

    assert a.total() == b.total()
    keys = sorted(a.keys() & b.keys(), key=lambda k: Fraction(a[k], b[k]))
    prior = overlap = 0
    for k in keys:
        overlap += b[k] * (2 * prior + a[k])
        prior += a[k]
    return 1 - overlap / (2 * a.total() ** 2)


def grouped(families, den, within=1):
    """Family retained with probability within/den, each member then with 1/within."""
    counts = Counter({(0,) * 5: 1})
    for n in families:
        new = Counter()
        weights = [within * comb(n, k) * (within - 1) ** (n - k) for k in range(n + 1)]
        weights[0] += (den - within) * within**n
        for h, w in counts.items():
            new[h] += w * weights[0]
            for k, v in enumerate(weights[1:]):
                if v:
                    g = list(h)
                    g[k] += 1
                    new[tuple(g)] += w * v
        counts = new
    return counts


def independent(families, den):
    return Counter(
        {
            h: w * (den - 1) ** (sum(families) - n)
            for n, t in enumerate(hist(families))
            for h, w in t.items()
        }
    )


def contrast(x, y):
    u, v = x.total(), y.total()
    return sum(max(x[k] * v, y[k] * u) for k in x.keys() | y.keys()) / (2 * u * v)


def main():
    for fam in L, S:
        print(len(fam), fingerprint(fam, 5))
    for cap in range(2, 8):
        groups = {}
        for p in partitions(24, cap):
            groups.setdefault(fingerprint(p, 3), []).append(len(p))
        print(
            "cap, partitions, largest family count gap",
            cap,
            sum(map(len, groups.values())),
            max(max(v) - min(v) for v in groups.values()),
        )
    print(
        "sample per site, A vs B inland, A vs B both, A vs balanced inland, A vs balanced coast"
    )
    a, b, c = map(hist, (L + L, S + S, L + S))
    for n in range(49):
        print(
            n,
            *(
                f"{x:.8f}"
                for x in [
                    success(a[n], b[n]),
                    joint(a[n], b[n]),
                    success(a[n], c[n]),
                    success(b[n], c[n]),
                ]
            ),
        )

    print("expected inland sample, independent children, whole families")
    for d in (12, 6, 3, 2):
        print(
            48 // d,
            *(
                f"{contrast(f(L + L, d), f(S + S, d)):.8f}"
                for f in (independent, grouped)
            ),
        )

    print("expected eight, within-family recovery 1/k, accuracy")
    for k in range(1, 7):
        print(k, f"{contrast(grouped(L + L, 6, k), grouped(S + S, 6, k)):.8f}")


if __name__ == "__main__":
    main()
