"""Klasies 2020 SBLS. Mass in tenths of a gram. Grid order A1..C3."""

from fractions import Fraction as F
from itertools import combinations

from quadrates import squares

MASS = (27596, 16244, 7794, 15748, 16673, 13655, 3161, 3909, 6136)
ROWS = tuple((m, n, v) for m, (v, n) in zip(MASS, squares, strict=True))
BORDER = (446, 5, 0)
LOOSE = (583, 4, 0)


def pool(rows):
    return tuple(map(sum, zip(*rows)))


def mean(r):
    return F(r[0], 10 * r[1])


def values(r):
    m, n, v = r
    return mean(r), F(m, v), F(10 * n, v)


def show(*numbers):
    return " ".join(f"{float(x):.4f}" for x in numbers)


def ordered(rows):
    a, b, c = (list(map(mean, rows[i : i + 3])) for i in [0, 3, 6])
    return min(a) > max(b) and min(b) > max(c)


def split_bounds(rows):
    # Relaxation: all extra mass may help the lower group, all counts
    # may hurt the higher one. Include 0.05 g rounding of every entry.
    for i in (0, 3):
        high = min(F(2 * m - 1, 20 * (n + 9)) for m, n, v in rows[i : i + 3])
        low = max(
            F(2 * (m + LOOSE[0] + (BORDER[0] if i == 0 else 0)) + 3, 20 * n)
            for m, n, v in rows[i + 3 : i + 6]
        )
        yield high, low


def threshold(a, c, k):
    # grams to remove with k items from A to equal C mean
    return F(a[0], 10) - (a[1] - k) * mean(c)


def partitions():
    cells = set(range(9))
    for a in combinations(range(9), 3):
        for b in combinations(sorted(cells - set(a)), 3):
            yield a, b, tuple(sorted(cells - set(a) - set(b)))


def scan():
    from itertools import permutations, product

    success = set()
    counts = []
    for i in range(3):
        order = sorted(range(9), key=lambda j: values(ROWS[j])[i])
        thirds = [
            list(permutations(order[start : start + 3])) for start in range(0, 9, 3)
        ]
        cells = set()
        for a, b, c in product(*thirds):
            for ix in [a + b + c, c + b + a]:
                cells.add(ix)
                cells.add(ix[::3] + ix[1::3] + ix[2::3])
        counts.append(len(cells))
        success.update(cells)
    return counts, len(success)


def main():
    assert pool(ROWS + (BORDER, LOOSE)) == (111945, 6536, 326)
    print("square or pool, grams/piece grams/litre pieces/litre")
    for i, row in enumerate(ROWS):
        print("ABC"[i // 3] + str(i % 3 + 1), show(*values(row)))
    a, b, c = [pool(ROWS[i : i + 3]) for i in (0, 3, 6)]
    for name, row in zip("ABC", (a, b, c)):
        print(name, *row, show(*values(row)))
    print("A/C ratio", show(*(x / y for x, y in zip(values(a), values(c)))))
    print("conservative lower high, upper low")
    for x, y in split_bounds(ROWS):
        print(show(x, y))
    parts = list(partitions())
    print(
        "full separation in either direction by axis, per metric and union out of 9!",
        scan(),
    )
    for i in range(3):
        scores = [values(row)[i] for row in ROWS]
        print(
            "metric",
            i,
            "observed split",
            min(scores[:3]) > max(scores[3:6]) and min(scores[3:6]) > max(scores[6:]),
            "possible ordered splits",
            sum(
                min(scores[j] for j in a1) > max(scores[j] for j in b1)
                and min(scores[j] for j in b1) > max(scores[j] for j in c1)
                for a1, b1, c1 in parts
            ),
            "of",
            len(parts),
        )
        print("ranks A1..C3", *[sorted(scores).index(x) + 1 for x in scores])
    print("all cores in A. average g after removing 11 at 73.1")
    print(show(mean((a[0] - 8041, a[1] - 11, 0)), mean(b), mean(c)))
    for i in [None, 0, 1, 2]:
        group = pool([r for j, r in enumerate(ROWS[:3]) if j != i])
        print(
            "drop",
            i,
            "required grams from 16, per hammer after 11 cores, additional weightless chips for tie or lower",
        )
        target = threshold(group, c, 16)
        print(
            show(target, (target - F(8041, 10)) / 5),
            -(-group[0] * c[1] // c[0]) - group[1],
        )
    print("grams of one object to remove from A3 to equal B1, B2 to equal C2")
    print(show(threshold(ROWS[2], ROWS[3], 1), threshold(ROWS[4], ROWS[7], 1)))


if __name__ == "__main__":
    main()
