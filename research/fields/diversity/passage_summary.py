"""Audit printed event counts and compare matched risk differences."""

from pathlib import Path
from risk_checks import interval


def summary(lines):
    n = int(lines[1].split()[1])
    counts = {}
    for row in lines[3:11]:
        label, *values = row.split()
        early, regional, local, empty, end = map(int, values[:5])
        trips, deaths = map(float, values[5:])
        assert 0 <= early <= regional <= local <= n
        assert 0 <= end <= empty <= local and end <= regional
        assert 0 <= deaths <= trips
        counts[label] = regional
        print(
            label,
            "regional percent, Wilson, local only, regional warning but not empty at end, observed loss %",
            round(100 * regional / n, 2),
            interval(regional, n),
            local - regional,
            regional - end,
            round(100 * deaths / trips, 2) if trips else "-",
        )
    for row in lines[12:]:
        a, b, d, lo, hi = row.split()
        target = 100 * (counts[a] - counts[b]) / n
        assert abs(float(d) - target) < 0.00051
        assert abs((float(lo) + float(hi)) / 2 - target) < 0.00051
        assert float(lo) <= target <= float(hi)
    assert len(counts) == 8 and len(lines[12:]) == 10


if __name__ == "__main__":
    summary(Path(__file__).with_name("passage.txt").read_text().splitlines())
