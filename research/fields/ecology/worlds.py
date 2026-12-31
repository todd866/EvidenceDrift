"""Reconstruct compatible tables from low-order summaries of historical records."""

from itertools import product, combinations
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from locations import locations

LABELS = "CASPEHL"
BITS = np.array(list(product((0, 1), repeat=len(LABELS))), int)


def feature(keys):
    return BITS[:, [LABELS.index(k) for k in keys]].prod(axis=1)


def records(root, km):
    t, d = locations(root)
    fields = ["B004", "B009", "B034", "B037", "B031", "B032"]
    df = d[d.Var_ID.isin(fields)].pivot(
        index="Soc_ID", columns="Var_ID", values="Code_ID"
    )
    df = df.loc[t.index]
    assert not df.isna().any().any()
    ok = ~df.isin([f + "-NA" for f in fields]).any(axis=1)
    bits = np.stack(
        [
            t.km <= km,
            df.B004 == "B004-3",
            df.B009 == "B009-2",
            df.B034 != "B034-1",
            df.B037 == "B037-4",
            df.B031 == "B031-3",
            df.B032.isin(["B032-4", "B032-5"]),
        ],
        1,
    )
    return bits[ok].astype(int), t.region[ok].to_numpy(), t.km[ok].to_numpy()


def tally(bits):
    return np.bincount(bits @ (2 ** np.arange(6, -1, -1)), minlength=128)


def constraints(order):
    return np.stack(
        [feature(k) for n in range(order + 1) for k in combinations(LABELS, n)]
        + [feature("CASP")]
    )


def extreme(counts, A, objective, sign):
    b = A @ counts
    result = milp(
        sign * objective,
        integrality=1,
        bounds=Bounds(0, np.inf),
        constraints=LinearConstraint(A, b, b),
        options={"mip_rel_gap": 0.0},
    )
    if not result.success:
        raise ValueError(result.message)
    w = np.rint(result.x).astype(int)
    assert min(w) >= 0 and np.array_equal(A @ w, b)
    return w


NONE = feature("CASP") * np.prod(1 - BITS[:, 4:], axis=1)
ALL = feature(LABELS)

# Each expression is a pointwise lower bound for sign*objective*scale.
CHECKS = [
    (2, NONE, -1, 3, "CE CH CL SE SH SL PE PH PL", "E H L CS CP SP EH EL HL"),
    (2, ALL, -1, 1, "", "EH"),
    (3, NONE, 1, 1, "CHL PEH PEL PHL CASP", "PE HL CAL CPH EHL"),
    (
        3,
        NONE,
        -1,
        1,
        "CAP CSE CPE CPH CPL ASH ASL PHL EHL",
        "CP CE AH AL HL CEL CHL PEH CASP",
    ),
    (3, ALL, 1, 1, "CSH CPH CEH ASH AEH PEL EHL", "CH CH AH EL SEH PEH"),
    (3, ALL, -1, 1, "CPE PEH PEL", "PE CEH CEL EHL"),
]


def certificate(y, order, obj, sign, scale, plus, minus):
    assert all(len(k) <= order or k == "CASP" for k in (plus + " " + minus).split())
    bound = sum(map(feature, plus.split())) - sum(map(feature, minus.split()))
    assert np.all(bound <= sign * scale * obj)
    return int(bound @ y) * sign / scale


def span(y, order, obj):
    A = constraints(order)
    if feature("CASP") @ y == 0:
        return np.zeros(2, dtype=int)
    return np.array([obj @ extreme(y, A, obj, s) for s in (1, -1)])


def report(y, order):
    row = [order]
    for key in ["E", "H", "L", "EHL", "none"]:
        obj = NONE if key == "none" else feature("CASP" + key)
        low, high = span(y, order, obj)
        row.append((int(low), int(obj @ y), int(high)))
    print(*row)


if __name__ == "__main__":
    bits, regions, km = records(Path(sys.argv[1]), 25)
    y = tally(bits)
    print("n", sum(y), "margins", LABELS, *(int(feature(k) @ y) for k in LABELS))
    print("CASP", feature("CASP") @ y, "EHL cells from 000 to 111", *y[-8:])
    print("order elite hereditary relief all none (min,recorded,max)")
    for k in [2, 3, 4]:
        report(y, k)
    print("pairs plus selected triples: none_min none_max all_min all_max")
    for group in [(0, 3), (1,), (2,), (1, 2)]:
        A = np.vstack(
            [
                constraints(2),
                *[
                    feature(k)
                    for k in combinations(LABELS, 3)
                    if len(set(k) & set("EHL")) in group
                ],
            ]
        )
        print(
            group,
            *(obj @ extreme(y, A, obj, s) for obj in [NONE, ALL] for s in (1, -1)),
        )
    print("exact certificate bounds")
    for args in CHECKS:
        v = certificate(y, *args)
        assert v == span(y, args[0], args[1])[int(args[2] < 0)]
        print(
            args[0],
            "none" if args[1] is NONE else "all",
            "lower" if args[2] > 0 else "upper",
            v,
        )
    print("by region: order all_min all_max none_min none_max")
    for k in (1, 2, 3):
        print(
            k,
            *(
                n
                for obj in [ALL, NONE]
                for n in sum(
                    span(tally(bits[regions == r]), k, obj)
                    for r in sorted(set(regions))
                )
            ),
        )
    print("km CASP observed_none min max from pairs")
    for radius in (10, 25, 50, 100):
        z = bits.copy()
        z[:, 0] = km <= radius
        table = tally(z)
        print(radius, feature("CASP") @ table, NONE @ table, *span(table, 2, NONE))
