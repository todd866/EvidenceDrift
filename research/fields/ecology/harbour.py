"""Aggregate comparisons only. No linked personal records."""

from hashlib import sha256
from pathlib import Path
import sys

DIGEST = {
    "hsUFx": "f567603a325f0c25cdb87318a948fc73ea4a585bd235035db59b460ddb7c0aac",
    "NBA8q": "9896f1ea1afa43e41b08fe45f603a4d113b49c1e4b7be9517e79b9b31be75161",
    "roQaO": "3affe047e31d1506dc4708976e7e2632bffc03a80f3a0cb49f1ddaba2892df9f",
}


def rows(root, chart):
    data = (root / chart).read_bytes()
    if sha256(data).hexdigest() != DIGEST[chart]:
        raise ValueError(chart)
    return [s.split("\t") for s in data.decode().splitlines()]


def matches(a, n, b, m, p, q):
    # Within half a printed unit, admitting both endpoints.
    return (
        abs(2000 * a - 2 * p * n) <= n
        and abs(2000 * (b * n - a * m) - 2 * q * n * m) <= n * m
    )


def possible(size, p, q):
    for n in range(1, size):
        m = size - n
        for a in range(((2 * p - 1) * n + 1999) // 2000, (2 * p + 1) * n // 2000 + 1):
            for b in range(
                ((p + q - 1) * m + 999) // 1000, (p + q + 1) * m // 1000 + 1
            ):
                if matches(a, n, b, m, p, q):
                    yield n, a, b


def totals():
    # Table 4, columns 1,3,5. Vary both unreported group splits.
    young = list(possible(2609, 284, 114))
    old = list(possible(2198, 250, 194))
    for n, a, b in young:
        for k, c, d in old:
            if matches(a + c, n + k, b + d, 4807 - n - k, 269, 151):
                yield a + b + c + d


def report(root):
    pop = {int(y): int(v) for y, v in rows(root, "hsUFx")}
    catch = {int(y): int(v) for y, v in rows(root, "roQaO")[1:]}
    yrs, out, inc = rows(root, "NBA8q")
    assert out[0].startswith("Brott") and inc[0].startswith("Að")
    flow = {
        int(y): (int(o), int(i))
        for y, o, i in zip(yrs[1:], out[1:], inc[1:], strict=True)
    }
    baseline = sum(catch[y] for y in range(1968, 1973)) / 5
    print("1968-72 average landings", baseline)
    print("year landings_index population_index exits entries net residual")
    for y in range(1971, 1978):
        o, i = flow[y]
        print(
            y,
            round(100 * catch[y] / baseline, 2),
            round(100 * pop[y] / pop[1972], 2),
            o,
            i,
            i - o,
            pop[y] - pop[y - 1] - (i - o),
        )
    print("1974 relative to 1972 percent", round(100 * catch[1974] / catch[1972], 2))
    print(
        "1973-75 exit and entry events",
        *[sum(flow[y][j] for y in range(1973, 1976)) for j in (0, 1)],
    )
    print("1972-75 population loss", pop[1972] - pop[1975])
    vals = list(totals())
    print("compatible tables and outside range", len(vals), min(vals), max(vals))
    print("if dates align, minimum additions", min(vals) - (pop[1972] - pop[1975]))


if __name__ == "__main__":
    report(Path(sys.argv[1]))
