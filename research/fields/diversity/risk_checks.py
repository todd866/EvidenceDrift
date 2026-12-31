"""Reconcile paired counts and calculate simulation uncertainty."""

from pathlib import Path
from math import sqrt

ROOT = Path(__file__).parent


def interval(k, n):
    p = k / n
    z = 1.96
    return [
        round(
            100
            * (
                p
                + z * z / (2 * n)
                + sign * z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
            )
            / (1 + z * z / n),
            2,
        )
        for sign in (-1, 1)
    ]


def main():
    lines = (ROOT / "persistence.txt").read_text().splitlines()
    n = int(lines[2].split()[1])
    rows = {}
    for line in lines[3:12]:
        key, *numbers = line.rsplit(" ", 6)
        ever, early, middle, end, cap, after = map(int, numbers)
        assert (
            0 <= early <= middle <= ever <= n and 0 <= end <= ever and after <= cap <= n
        )
        rows[key] = ever
        print(key, ever, interval(ever, n))
    assert rows["1300 no cap"] == rows["1300 base"]
    grid = dict(tuple(map(int, line.split())) for line in lines[14:35])
    assert len(grid) == 21 and list(grid.values()) == sorted(
        grid.values(), reverse=True
    )
    print(
        "uncapped first census at or below 10%",
        min(i for i, k in grid.items() if k * 10 <= n),
    )
    lines = (ROOT / "refuges.txt").read_text().splitlines()
    n = int(lines[1].split()[1])
    shared = int(lines[2].split()[1])
    for line in lines[2:]:
        key, *numbers = line.rsplit(" ", 5)
        ever, local, end, saved, added = map(int, numbers)
        assert 0 <= end <= ever <= local <= n
        assert (
            shared - saved + added == ever and saved <= shared and added <= n - shared
        )
        print(key, ever, interval(ever, n), "local only", local - ever)


if __name__ == "__main__":
    main()
