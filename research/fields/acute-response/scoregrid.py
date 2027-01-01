"""Can bounded scores on 0, 100/k, ..., 100 attain a rounded mean and SD?
Known entries are integer indices. Supply mu and sd in tenths of a point.
Yields full integer sums and sums of squares. No imputation is inferred.
"""

from functools import lru_cache
from itertools import combinations_with_replacement


def ceildiv(x, y):
    return -(-x // y)


@lru_cache(maxsize=50000)
def fill(n, k, s, q):
    if s < 0 or s > n * k or q < s or q > s * k or (q - s) % 2:
        return None
    if not s:
        return (0,) * n if not q else None
    # Balanced rows minimise squared sum, packed rows maximise it.
    a, b = divmod(s, n)
    c, d = divmod(s, k)
    if q < n * a * a + b * (2 * a + 1) or q > c * k * k + d * d:
        return None
    if k == 1:
        return (0,) * (n - s) + (1,) * s
    # Enumerate the number taking value k, then recurse on smaller values.
    for count in range(min(c, q // (k * k)), max(-1, s - (k - 1) * n - 1), -1):
        part = fill(n - count, k - 1, s - k * count, q - k * k * count)
        if part is not None:
            return part + (k,) * count
    return None


def possible(n, k, mu, sd, known=(), sample=True):
    # mu, sd in tenths, both rounding endpoints included
    base = sum(known)
    sq = sum(x * x for x in known)
    v = n - 1 if sample else n
    for s in range(
        ceildiv((2 * mu - 1) * n * k, 2000), (2 * mu + 1) * n * k // 2000 + 1
    ):
        lo = ceildiv(
            max(0, 2 * sd - 1) ** 2 * n * v * k * k + 4000000 * s * s, 4000000 * n
        )
        hi = ((2 * sd + 1) ** 2 * n * v * k * k + 4000000 * s * s) // (4000000 * n)
        for q in range(lo, hi + 1):
            tail = fill(n - len(known), k, s - base, q - sq)
            if tail is not None:
                xs = tuple(known) + tail
                assert len(xs) == n and sum(xs) == s and sum(x * x for x in xs) == q
                assert abs(100 * s / (n * k) - mu / 10) < 0.05000001
                assert (
                    abs(100 / k * ((q - s * s / n) / v) ** 0.5 - sd / 10) < 0.05000001
                )
                yield (s, q)


def feasible(*args):
    return next(possible(*args), None) is not None


def selftest():
    cases = 0
    for n in range(1, 6):
        for k in range(1, 6):
            achievable = {
                (sum(x), sum(t * t for t in x))
                for x in combinations_with_replacement(range(k + 1), n)
            }
            for s in range(n * k + 1):
                for q in range(n * k * k + 1):
                    assert (fill(n, k, s, q) is not None) == ((s, q) in achievable)
                    cases += 1
    print("exhaustive moment checks", cases)


if __name__ == "__main__":
    selftest()
