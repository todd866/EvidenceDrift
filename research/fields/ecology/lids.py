"""Aggregate checks for the Wits dissertation, Tables 5.6-7 and appendices."""

from fractions import Fraction as F
from math import comb

# Pit, notch. 2 collectors x 3 days x 15 per processing condition.
RAW = (5, 63)
COOKED = (2, 11)
ANCIENT = (14, 20)
N = 189


def tail(a, n, b, m):
    """Conditional probability of at least a pits among n marks."""
    return F(
        sum(comb(n, k) * comb(m, a + b - k) for k in range(a, min(n, a + b) + 1)),
        comb(n + m, a + b),
    )


def mixture(raw, cooked, total):
    return (F(total, N) - cooked) / (raw - cooked)


def allocations(shortfall):
    # Move the discrepancy out of raw or cooked notches.
    for i in range(shortfall + 1):
        yield (RAW[0], RAW[1] - i), (COOKED[0], COOKED[1] - shortfall + i)


def min_trips(counts, cap):
    return sum((n + cap - 1) // cap for n in counts)


def batch_range(a, b):
    # Six participant-days. Keep all attainable triples, allowing unknown
    # pairings of marks within the fixed 15+15 daily batches.
    states = {(0, 0, 0)}
    for j in range(6):
        states = {
            (u + x, v + y, w + (x > y))
            for u, v, w in states
            for x in range(max(0, a - u - 15 * (5 - j)), min(15, a - u) + 1)
            for y in range(max(0, b - v - 15 * (5 - j)), min(15, b - v) + 1)
        }
    wins = [w for u, v, w in states if (u, v) == (a, b)]
    return min(wins), max(wins)


def report():
    print("raw/cooked marked counts, possible paired raw wins")
    for d in (0, 2):
        for a, b in allocations(d):
            print(sum(a), sum(b), *batch_range(sum(a), sum(b)))
    print(
        "raw cooked: pit/notch, implied raw fraction from all marks, maximum pit share among marks, conditional upper tail vs cooked"
    )
    for d in (0, 2):
        for a, b in allocations(d):
            q = mixture(F(sum(a), 90), F(sum(b), 90), sum(ANCIENT))
            share = max(F(x[0], sum(x)) for x in (a, b))
            print(
                a,
                b,
                f"{float(q):.5f}",
                f"{float(share):.5f}",
                f"{float(tail(14, 34, b[0], sum(b))):.5f}",
            )
    print(
        "printed 60 cooked subtotal: implied raw fraction",
        mixture(F(68, 90), F(13, 60), 34),
    )
    print(
        "raw fraction by pits and by notches",
        *(mixture(F(a, 90), F(b, 90), t) for a, b, t in zip(RAW, COOKED, ANCIENT)),
    )
    print("conditional tail vs raw", float(tail(14, 34, 5, 68)))
    print(
        "raw fraction, pit multiplier, notch multiplier, relative pit/notch multiplier"
    )
    for q in (0, 0.25, 0.5, 0.75, 1):
        p, n = [
            (t / N) / ((q * a + (1 - q) * b) / 90)
            for a, b, t in zip(RAW, COOKED, ANCIENT)
        ]
        print(q, *(f"{v:.4f}" for v in (p, n, p / n)))
    print(
        "day, collection minutes both, raw minutes both, cooked minutes both, cooking minutes both"
    )
    for i, row in enumerate(
        [
            ((83, 102), (31, 153), (83, 101), (42, 29)),
            ((25, 46), (30, 45), (90, 89), (50, 42)),
            ((45, 40), (40, 49), (99, 85), (19, 10)),
        ],
        1,
    ):
        print(i, *map(sum, row))
    print("minimum trips, one season per trip, at most k sampled lids per trip")
    for k in (1, 2, 3, 6, 30, 60):
        print(k, *(min_trips(x, k) for x in [(1, 3, 1, 1), (3, 3, 4, 2), (8, 1, 2, 1)]))


if __name__ == "__main__":
    report()
