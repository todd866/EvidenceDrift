"""Aggregate overlap on ungulate shafts from Blombos. Standard library only."""

from math import comb, prod


# Table 8 in DOI 10.1016/j.jhevol.2011.01.013. Within each phase, sizes 1-4.
# Percussion, tooth and cut counts then fractions in hundredths.
ROWS = [
    (33, 16, 20, 53, 26, 32),
    (25, 6, 17, 56, 13, 38),
    (35, 9, 20, 58, 15, 33),
    (29, 9, 15, 73, 23, 38),
    (35, 15, 25, 51, 22, 37),
    (8, 4, 4, 40, 20, 20),
    (24, 12, 11, 53, 27, 24),
    (4, 0, 2, 80, 0, 40),
    (9, 6, 6, 56, 38, 38),
    (0, 2, 1, 0, 67, 33),
    (2, 0, 1, 67, 0, 33),
    (3, 0, 2, 100, 0, 67),
    (20, 6, 9, 56, 17, 25),
    (11, 6, 4, 79, 43, 29),
    (21, 3, 9, 64, 9, 27),
    (9, 5, 3, 75, 42, 25),
]
BOTH = [93, 73, 57, 117]  # text p. 763 in thousandths


def denominator(r):
    # At a rounding boundary allow both directions.
    (n,) = [
        n
        for n in range(max(r[:3]), 503)
        if all(2 * abs(p * n - 100 * c) <= n for c, p in zip(r[:3], r[3:]))
    ]
    return n, r[0], r[1]


def frequencies(rows):
    # Number of allocations of T tooth labels, conditional on P percussion labels.
    f = [1]
    for n, p, t in rows:
        new = [0] * (len(f) + t)
        for k in range(t + 1):
            count = comb(p, k) * comb(n - p, t - k)
            for i, v in enumerate(f):
                new[i + k] += v * count
        f = new
    assert sum(f) == prod(comb(n, t) for n, p, t in rows)
    return f


def report(rows, both):
    f = frequencies(rows)
    mean = sum(i * w for i, w in enumerate(f)) / sum(f)
    print(
        "N P T joint",
        *map(sum, zip(*rows)),
        both,
        "mean",
        f"{mean:.4f}",
        "tails <=",
        f"{sum(f[: both + 1]) / sum(f):.6f}",
        ">=",
        f"{sum(f[both:]) / sum(f):.6f}",
    )
    return f


def burning():
    # 2016 Wits dissertation 10539/21640, printed p. 115 Table 7, ungulates only.
    from fractions import Fraction as F

    sites = [(332, 161, 35), (524, 445, 3)]

    def scores(n, b, t, w):
        return [w * F(k, b) + (1 - w) * F(t - k, n - b) for k in range(t + 1)]

    print("fire: common burned weight, minimum BBC, maximum KDS, minimum difference")
    for w in [F(161, 332), F(1, 2), F(445, 524)]:
        a = min(scores(*sites[0], w))
        b = max(scores(*sites[1], w))
        print(w, *(f"{float(z):.6f}" for z in (a, b, a - b)))
    low = F(3 * 161, 35 * 79 + 3 * 161)
    high = F(35 * 445, 35 * 445 + 3 * 171)
    print("strict ordering", low, high, float(low), float(high))
    for w in [low, high]:
        assert min(scores(*sites[0], w)) == max(scores(*sites[1], w))


def run():
    burning()
    rows = list(map(denominator, ROWS))
    counts = []

    for i, rate in enumerate(BOTH):
        block = rows[i::4]
        n = sum(x[0] for x in block)
        (b,) = [x for x in range(n + 1) if 2 * abs(1000 * x - rate * n) <= n]
        counts.append(b)
        print("size", i + 1, "denominators", *(x[0] for x in block))
        report(block, b)
        p, t = [sum(v) for v in list(zip(*block))[1:]]
        required = (p - b) * (t - b) / (n - p - t + b)
        print(
            "size-only joint retention",
            f"{b / required:.4f}",
            "missing equivalents",
            f"{required - b:.3f}",
        )

    assert sum(counts) == 38 and sum(n for n, _, _ in rows) == 465
    print("all sizes, conditioning on phase and size")
    f = report(rows, sum(counts))
    print("conditioning on size only")
    report([tuple(map(sum, zip(*rows[i::4]))) for i in range(4)], sum(counts))
    cutoff = next(i for i in range(len(f)) if 20 * sum(f[: i + 1]) >= sum(f))
    print("first overlap reaching .05", cutoff)
    print("omit one size, lower tail")
    for j, b in enumerate(counts):
        v = frequencies([row for i, row in enumerate(rows) if i % 4 != j])
        print(j + 1, f"{sum(v[: 39 - b]) / sum(v):.7f}")
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        w = [v * mid**i for i, v in enumerate(f)]
        if sum(w[:39]) / sum(w) > 0.05:
            lo = mid
        else:
            hi = mid
    print("tilt with .05 lower tail", f"{hi:.6f}")
    # Tilt each joint-mark weight by a common factor per overlap.
    for factor in (0.4, 0.6, 0.8, 1.0):
        weights = [v * factor**i for i, v in enumerate(f)]
        print(
            "factor",
            factor,
            "mean",
            f"{sum(i * v for i, v in enumerate(weights)) / sum(weights):.3f}",
            "lower tail",
            f"{sum(weights[:39]) / sum(weights):.6f}",
        )


if __name__ == "__main__":
    run()
