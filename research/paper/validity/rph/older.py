"""PMID 42010909. Published aggregate margins and constructed witnesses only."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod

AGE = (1101, 914, 534)
CALL = (679, 431, 189)
DEAD = (127, 164, 139)
N = sum(AGE)
D = sum(DEAD)
ELIGIBLE = 2013
DEAD_CALLED = 230


def eligible_range():
    return max(0, sum(CALL) + ELIGIBLE - N), min(ELIGIBLE, sum(CALL))


def age_bounds(deaths=DEAD, activated_deaths=DEAD_CALLED, weights=AGE):
    # Multiply standardized differences by scale*sum(weights) to keep all extrema exact.
    lo = [max(0, d - (n - a)) for d, n, a in zip(deaths, AGE, CALL, strict=True)]
    hi = [min(d, a) for d, a in zip(deaths, CALL, strict=True)]
    scale = prod(a * (n - a) for n, a in zip(AGE, CALL, strict=True))
    coef = [
        w * n * (scale // (a * (n - a)))
        for w, n, a in zip(weights, AGE, CALL, strict=True)
    ]
    offset = sum(
        d * w * (scale // (n - a))
        for w, n, a, d in zip(weights, AGE, CALL, deaths, strict=True)
    )
    tables = []
    for x, y in product(range(lo[0], hi[0] + 1), range(lo[1], hi[1] + 1)):
        z = activated_deaths - x - y
        if lo[2] <= z <= hi[2]:
            tables.append((coef[0] * x + coef[1] * y + coef[2] * z - offset, (x, y, z)))
    return len(tables), [
        (F(tot, scale * sum(weights)), w) for tot, w in (min(tables), max(tables))
    ]


def sensitivity():
    # Stress test one additional death in any age band and either call group.
    bounds = []
    for i, extra in product(range(3), range(2)):
        deaths = tuple(d + int(i == j) for j, d in enumerate(DEAD))
        _, b = age_bounds(deaths, DEAD_CALLED + extra)
        bounds.extend(v for v, _ in b)
    return min(bounds), max(bounds)


def exact_age():
    """Exploratory conditional null of exchangeable death labels within age."""
    mass = [1]
    for n, a, d in zip(AGE, CALL, DEAD, strict=True):
        dist = [comb(a, k) * comb(n - a, d - k) for k in range(d + 1)]
        joint = [0] * (len(mass) + d)
        for k, p in enumerate(mass):
            for j, q in enumerate(dist):
                joint[k + j] += p * q
        mass = joint
    assert sum(mass) == prod(comb(n, d) for n, d in zip(AGE, DEAD, strict=True))
    return F(sum(v for v in mass if v <= mass[DEAD_CALLED]), sum(mass))


def rounded(k, n, tenths):
    return (2 * tenths - 1) * n <= 2000 * k < (2 * tenths + 1) * n


def possible_severity():
    """Invert percentages to integer margins, treating '37%' as whole percent."""

    def options(den, pct):
        return [k for k in range(den + 1) if rounded(k, den, pct)]

    for ns in product(*(options(N, p) for p in [254, 429, 317])):
        if sum(ns) != N:
            continue
        for ds in product(*(options(D, p) for p in [53, 251, 695])):
            if (
                sum(ds) == D
                and rounded(ds[0], ns[0], 35)
                and 73 * ns[2] <= 200 * ds[2] < 75 * ns[2]
            ):
                yield ns, ds


# Synthetic age x severity counts in age-major order. Move one non-activated
# survivor between the last two cells to check the alternate rounding.
TOTAL = (280, 472, 349, 232, 392, 290, 136, 229, 169)
DEATHS = (4, 27, 96, 9, 43, 112, 10, 38, 91)
WORLDS = {
    "lower": (
        (137, 256, 286, 56, 202, 173, 20, 91, 78),
        (1, 9, 77, 1, 21, 65, 1, 14, 41),
    ),
    "higher": (
        (153, 290, 236, 91, 187, 153, 40, 80, 69),
        (3, 18, 66, 5, 22, 60, 4, 14, 38),
    ),
}


def rows(x):
    return tuple(sum(x[i : i + 3]) for i in (0, 3, 6))


def cols(x):
    return tuple(sum(x[i::3]) for i in range(3))


def witness(label, alternative=0):
    ns = TOTAL[:7] + (229 + alternative, 169 - alternative)
    a, b = WORLDS[label]
    assert rows(ns) == AGE and rows(DEATHS) == DEAD
    assert (cols(ns), cols(DEATHS)) in possible_severity()
    assert rows(a) == CALL and rows(b) == (87, 87, 56) and sum(b) == DEAD_CALLED
    activation = [F(x, n) for x, n in zip(a, ns, strict=True)]
    for i in (0, 3, 6):
        assert (
            activation[i] + F(1, 20)
            <= activation[i + 1]
            <= activation[i + 2] - F(1, 20)
        )
    # Feasible aggregate overlay for Table 2's count, calls and polytrauma
    # deaths only. Its non-poly count of deaths conflicts with Table 1 by one.
    # A polytrauma case needs at least two AIS 3 injuries in different regions.
    # Assign only to the two higher severity bands. These are arbitrary allocations.
    poly = [(240, 30, 169, 22), (322, 94, 260, 78)]
    assert tuple(map(sum, zip(*poly))) == (562, 124, 429, 100)

    def four(n, d, c, x):
        return x, c - x, d - x, n - c - d + x

    for j, sub in enumerate(poly, 1):
        pool = four(cols(ns)[j], cols(DEATHS)[j], cols(a)[j], cols(b)[j])
        assert all(0 <= v <= cap for v, cap in zip(four(*sub), pool, strict=True))
    assert sum(a) <= ELIGIBLE <= sum(ns)  # all calls eligible is possible
    for j in range(3):
        assert activation[j] > activation[j + 3] > activation[j + 6]
    diff = []
    for n, d, x, y in zip(ns, DEATHS, a, b, strict=True):
        assert 0 < y < x and 0 < d - y < n - x
        diff.append(F(y, x) - F(d - y, n - x))
    assert all(v < 0 if label == "lower" else v > 0 for v in diff)
    return diff, sum(n * v for n, v in zip(ns, diff, strict=True)) / N


def pct(x):
    return round(100 * float(x), 4)


if __name__ == "__main__":
    n, b = age_bounds()
    print("Eligible activation counts", eligible_range())
    print("Age", n, [(pct(v), w) for v, w in b], "exact p", float(exact_age()))
    for wts in (CALL, tuple(n - a for n, a in zip(AGE, CALL, strict=True))):
        print(
            "Alternate weights",
            wts,
            [(pct(v), w) for v, w in age_bounds(weights=wts)[1]],
        )
    print("One extra death", list(map(pct, sensitivity())))
    print("ISS margins", list(possible_severity()))
    for alt, label in product((0, 1), WORLDS):
        diffs, rd = witness(label, alt)
        print(label, alt, pct(rd), [pct(d) for d in diffs])
