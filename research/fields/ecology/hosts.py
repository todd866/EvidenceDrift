"""Enumerate completions of Wiessner's first Table 2."""

from itertools import combinations, product


def rows(a, b):
    if not (0 <= a <= 9 and 0 <= b <= 3):
        raise ValueError
    return ((1, 3 - b, b), (1, 6, 1), (a, 9 - a, 7))


def counts(matrix):
    c = d = t = 0
    for low, high in combinations(matrix, 2):
        for i, j in product(range(3), repeat=2):
            pairs = low[i] * high[j]
            c += pairs * (i < j)
            d += pairs * (i > j)
            t += pairs * (i == j)
    return c, d, t


def report():
    print("two-step moves, min and max concordant minus discordant, completions")
    for jumps in range(13):
        scores = []
        for a in range(10):
            b = jumps - a
            if 0 <= b <= 3:
                c, d, _ = counts(rows(a, b))
                scores.append(c - d)
        print(jumps, min(scores), max(scores), len(scores))
    print("down, up, concordant, discordant, tied")
    for a, b in [(0, 0), (3, 3), (4, 3), (9, 3)]:
        print(a, b, *counts(rows(a, b)))
    for label, b, se in [
        ("Ju/’hoansi exchange", 0.208, 0.114),
        ("Lamalera sharing", 0.251, 0.052),
        ("Lamalera boat shares", 0.122, 0.093),
    ]:
        print(label, *(f"{b + z * se:.3f}" for z in (-1.96, 0, 1.96)))


if __name__ == "__main__":
    report()
