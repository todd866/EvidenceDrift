"""Klasies C1. Brenner et al., Tables 2, 3 and 5. Mass in centigrams."""
from fractions import Fraction as F
from itertools import product

# decilitres, (Turbo, Perna, total) by minimum individuals and mass
ROWS = {
    "SBLS": (85, (6, 18, 50), (4850, 11540, 36560)),
    "BOS3": (273, (31, 14, 68), (20440, 5610, 36221)),
    "BOS12": (95, (22, 64, 161), (24300, 41900, 99994)),
    "SMONE": (220, (94, 82, 198), (103600, 45380, 198730)),
}
PRINTED = ((133, 178, 457), (138800, 104430, 357120))


def pool(keys, metric, drops=(0, 0, 0, 0)):
    v = t = p = n = 0
    for (name, row), drop in zip(ROWS.items(), drops, strict=True):
        if name in keys:
            a, b, total = row[metric]
            assert 0 <= drop <= a
            v += row[0]
            t += a - drop
            p += b
            n += total - drop
    return v, t, p, n


def stats(row, metric):
    v, t, p, n = row
    unit = F(10 if metric == 1 else 1, v if metric == 1 else 10*v)
    return F(t+p, n), (t+p)*unit, (n-t-p)*unit, F(t+p, n-t-p)


def allocations():
    for a, b, c in product(range(7), range(21), range(21)):
        if a+b+c <= 20:
            yield a, b, c, 20-a-b-c


def contrast(metric, drops=(0, 0, 0, 0)):
    def at(k):
        return stats(pool([k], metric, drops), metric)
    s = at("SMONE")
    richest = max(at(k)[0] for k in ROWS if k != "SMONE")
    b = at("BOS12")
    return s[0]-richest, s[3]*(1-richest)/richest, b[1]-s[1], b[2]-s[2]


def fmt(items):
    return " ".join(f"{float(x):.5f}" for x in items)


if __name__ == "__main__":
    for m, label in enumerate(["MNI", "g"], 1):
        print(label, "layer sum vs printed (mass in cg)", pool(ROWS, m)[1:], PRINTED[m-1])
        print("pair share | pair/L | remainder/L | pair odds")
        for group in [[k] for k in ROWS]+[["BOS3", "BOS12"], list(ROWS)]:
            print("+".join(group), fmt(stats(pool(group, m), m)))
        print("SMONE minus highest other share | odds ratio | BOS12 minus SMONE pair/L, rest/L")
        print(fmt(contrast(m)))
        if m == 1:
            values = list(zip(*(contrast(m, d) for d in allocations())))
            print(len(values[0]), "allocations, column minima and maxima")
            print(fmt(map(min, values)))
            print(fmt(map(max, values)))
        else:
            print("144 g removed from SMONE (minimum gap), then BOS12")
            print(fmt(contrast(m, (0, 0, 0, 14400))))
            print(fmt(contrast(m, (0, 0, 14400, 0))))
