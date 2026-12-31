"""Illustrative transmission schedules. Rows are destinations, columns are origins."""

from math import exp
from statistics import mean


def alternative(gap, incoming=1, outgoing=4):
    # All arguments in tenths. Keep crew origin advantage in coastal rows.
    x = (10 - incoming + 1 + gap) / 2
    z = (10 - incoming + 1 - gap) / 2
    return (
        (x, 10 - incoming - x, incoming),
        (z, 10 - incoming - z, incoming),
        (outgoing / 2, outgoing / 2, 10 - outgoing),
    )


def matrix(a, y=2):
    b = 12 - y - a
    m = ((a, 9 - a, 1), (b, 9 - b, 1), (y, 4 - y, 6))
    if min(sum(m, ())) < 1:
        raise ValueError("require positive tenths")
    return m


def weights(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    # Incoming spanning trees of the backward chain
    return (d * g + d * h + f * g, b * h + b * g + c * h, c * f + b * f + c * d)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def step(p, m, s):
    q = [x * exp(r) / (1 - x + x * exp(r)) for x, r in zip(p, s, strict=True)]
    return tuple(dot(row, q) / 10 for row in m)


def run(schedule, s, n=200, start=0.5):
    p = (start,) * 3
    for i in range(n):
        p = step(p, schedule[i % len(schedule)], s)
    return p


def grid():
    for y in range(1, 4):
        for a in range(4 - y, 9):
            yield matrix(a, y)


def main():
    s = (-0.020, 0.026, 0.004)
    open_m, closed = matrix(5), matrix(8)
    print(
        "crew retention | weights | weighted log increment | mean after 1 20 100 200 | final role frequencies"
    )
    for m in (open_m, closed):
        w = weights(m)
        print(
            m[0][0],
            w,
            f"{dot(w, s) / sum(w):.6f}",
            *[f"{mean(run([m], s, n)):.6f}" for n in (1, 20, 100, 200)],
            *[f"{x:.6f}" for x in run([m], s)],
        )
    print("crew cost | schedules below / tied / above start at generation 200")
    for cost in (0, 0.01, 0.015, 0.02, 0.025, 0.03):
        r = [mean(run([m], (-cost, *s[1:]))) for m in grid()]
        print(cost, sum(x < 0.5 for x in r), r.count(0.5), sum(x > 0.5 for x in r))
    print("change every n | open first | closed first")
    for n in (1, 5, 10, 25, 50, 100):
        print(
            n,
            *[
                f"{mean(run([a] * n + [b] * n, s)):.6f}"
                for a, b in ((open_m, closed), (closed, open_m))
            ],
        )
    print("rates scale | open | closed at 200")
    for k in (0.1, 0.5, 1, 2):
        print(
            k, *[f"{mean(run([m], [k * x for x in s])):.6f}" for m in (open_m, closed)]
        )
    print("initial | open | closed at 200")
    for start in (0.01, 0.1, 0.9, 0.99):
        print(
            start, *[f"{mean(run([m], s, start=start)):.6f}" for m in (open_m, closed)]
        )

    print("inland to coast, coast to inland per 30 | gap=0 gap=6 at 200")
    for inc, out in [(1, 4), (1, 2), (2, 2), (3, 2)]:
        print(
            2 * inc,
            out,
            *[f"{mean(run([alternative(gap, inc, out)], s)):.6f}" for gap in (0, 6)],
        )
    print("crew,watch,inland increments | gap=0 gap=6 at 200")
    for rates in [
        (-20, 26, 4),
        (-20, 4, 26),
        (-20, 4, 4),
        (4, 4, 4),
        (0, 0, 0),
        (-20, 0, 0),
    ]:
        print(
            rates,
            *[
                f"{mean(run([m], [x / 1000 for x in rates])):.6f}"
                for m in (open_m, closed)
            ],
        )


if __name__ == "__main__":
    main()
