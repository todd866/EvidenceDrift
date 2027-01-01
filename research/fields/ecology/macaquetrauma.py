"""Reanalyse PMC6884145 Table 3. Expectations are in tenths of an injury."""
from fractions import Fraction as Q

# Groups A through F. Females 3+, males 5+, males 3–4.
rows = [
    ((144, 70, 43), (1902, 411, 257)),
    ((203, 87, 107), (2819, 556, 595)),
    ((195, 24, 107), (2184, 391, 685)),
    ((79, 42, 49), (1207, 306, 187)),
    ((190, 30, 148), (2576, 221, 883)),
    ((267, 106, 65), (3197, 657, 526)),
]


def relative(obs, exp, i, j):
    return Q(obs[i] * exp[j], obs[j] * exp[i])


def erase(obs, exp, i, j):
    """Minimum deletions in class i to get i <= j at fixed composition."""
    return max(0, obs[i] - obs[j] * exp[i] // exp[j])


def bounds(n, k, total=1956):
    return max(0, n + k - total), min(n, k)


def main():
    print("Group  F/E  M/E  Y/E  Y:F  M:F  Y:M  erase(Y:F)")
    totals = tuple(tuple(map(sum, zip(*part))) for part in zip(*rows))
    for label, (o, e) in zip("ABCDEF*", rows + [totals]):
        values = [Q(10*x,y) for x,y in zip(o,e)]
        values += [relative(o,e,i,j) for i,j in [(2,0),(1,0),(2,1)]]
        print(label, *(f"{v:.3f}" for v in values), erase(o,e,2,0))
    print("Observed and expected x10 (expectations only)", totals)
    print("All six Y:F deletion cost", sum(erase(o,e,2,0) for o,e in rows))
    for k in (34, 455, 513, 870):
        print(k, "possible Y overlap", bounds(totals[0][2], k))


if __name__ == "__main__":
    main()
