"""Enumerate synthetic response types, never patient records."""
from fractions import Fraction
from itertools import product

def tables(n, up, stay):
    for both in range(max(0, up + stay - n), min(up, stay) + 1):
        yield both, up - both, stay - both, n - up - stay + both

if __name__ == "__main__":
    rows = list(tables(100, 56, 70))
    assert len(rows) == 31 and rows[0] == (26, 30, 44, 0)
    assert rows[-1] == (56, 0, 14, 30)
    print("both among up responders", Fraction(rows[0][0], 56), "to 1")
    # Closed half-point rounding bands on a 200-unit grid.
    low = min(Fraction(x[0], u) for u in range(111, 114)
              for s in range(139, 142) for x in tables(200, u, s))
    assert low == Fraction(50, 111)
    print("rounded lower bound", low)
    joint = (46, 10, 24, 20)
    assert joint in rows
    marked = [m for m in product(*(range(min(k, 10)+1) for k in joint))
              if sum(m) == 10]
    outcomes = {m[0]+m[1] + joint[0]-m[0] + joint[2]-m[2] for m in marked}
    assert outcomes == set(range(60, 81))
    print(len(marked), "marked compositions, selective responses", min(outcomes), max(outcomes))
