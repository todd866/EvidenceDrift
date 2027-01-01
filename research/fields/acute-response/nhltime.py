"""NHL-005 v2. Clinical workbook first, adverse-event workbook second."""

from nhl005 import load
from collections import Counter
from math import sqrt
from sys import argv


def km(x, horizon):
    n = len(x)
    survival = 1
    greenwood = 0
    for t in sorted({t for t, e in x if t <= horizon}):
        failures = sum(u == t and e for u, e in x)
        if failures:
            assert n > failures
            survival *= 1 - failures / n
            greenwood += failures / (n * (n - failures))
        n -= sum(u == t for u, e in x)
    return survival, survival**2 * greenwood


def main():
    records, names = load(
        argv[1],
        "b7275db2817eec805307c0df70446883c0109be3aa535c94ffe0aa8df9123624",
        "D",
        "QRST",
    )
    assert names == ["OS", "OS status", "PFS", "PFS status"]
    ae, _ = load(
        argv[2],
        "87816863816d7542020dd02affcb88dbf958830063cc185c09fb25c5f45bdf46",
        "B",
        "CDEFGHIJKLMNOPQRST",
    )
    assert ae.keys() == records.keys()
    groups = {"R-CEOP90": [], "R-DA-EDOCH": []}
    for key, (arm, (o, s, p, t)) in records.items():
        a, values = ae[key]
        assert a == arm and s in {"0", "1"} and t in {"0", "1"}
        groups[arm].append(
            (float(o), int(s), float(p), int(t), sum(int(v) >= 3 for v in values))
        )
    allrows = sum(groups.values(), [])
    assert all(len(g) == 237 for g in groups.values())
    for j in (0, 2):
        for event in (0, 1):
            times = [r[j] for r in allrows if r[j + 1] == event]
            print(
                names[j],
                event,
                len(times),
                "tenths",
                sum(round(x, 1) == x for x in times),
                "denominator scan",
                sorted(
                    [
                        (sum(abs(x * k - round(x * k)) < 1e-7 for x in times), k)
                        for k in range(300, 381)
                    ],
                    reverse=True,
                )[:3],
            )
    delta = [p - o for o, s, p, t, _ in allrows if p > o]
    print("PFS > OS", len(delta), max(delta))
    assert all(
        s == t == 1 and round(p, 1) == p and p - o < 0.05
        for o, s, p, t, _ in allrows
        if p > o
    )
    for arm, g in groups.items():
        for limit in (18, 0, 1):
            selected = [(p, t) for o, s, p, t, h in g if h <= limit]
            known = sum(p > 2 or (p == 2 and not t) for p, t in selected)
            unknown = sum(p < 2 and not t for p, t in selected)
            print(
                arm,
                "limit",
                limit,
                "eligible",
                len(selected),
                "known",
                known,
                "unknown",
                unknown,
                "fail",
                len(selected) - known - unknown,
            )
    for label, transform, horizon in [
        ("observed", lambda o, s, p, t: p, 2),
        ("clip", lambda o, s, p, t: min(o, p), 2),
        ("earlier", lambda o, s, p, t: min(o, p - 0.05) if t else p, 2),
        ("later", lambda o, s, p, t: min(o, p + 0.05) if t else p, 2),
        ("scale", lambda o, s, p, t: p, 2 * 365.25 / 356),
    ]:
        (a, v), (b, w) = [
            km([(transform(o, s, p, t), t) for o, s, p, t, _ in g], horizon)
            for g in groups.values()
        ]
        print(
            label,
            "KM, difference, 95% interval",
            *[
                round(100 * x, 4)
                for x in (
                    a,
                    b,
                    a - b,
                    a - b - 1.96 * sqrt(v + w),
                    a - b + 1.96 * sqrt(v + w),
                )
            ]
        )

    # Enumerate the two unresolved outcomes at the horizon.
    assert sum(p < 2 and not t for o, s, p, t, h in allrows) == 2
    for successes in range(3):
        intervals = []
        for arm, g in groups.items():
            early = sum(p < 2 and not t for o, s, p, t, h in g)
            assert early == (2 if arm == "R-CEOP90" else 0)
            obs = [(p, t) for o, s, p, t, h in g if t or p >= 2]
            if early:
                obs.extend([(2, 0)] * successes + [(2, 1)] * (early - successes))
            estimate, variance = km(obs, 2)
            assert (
                abs(estimate - sum(p >= 2 and not (p == 2 and t) for p, t in obs) / 237)
                < 1e-10
            )
            assert abs(variance - estimate * (1 - estimate) / 237) < 1e-10
            intervals.append((estimate, variance))
        (a, v), (b, w) = intervals
        print(
            "early censored still event free",
            successes,
            "contrast and lower endpoint (pp)",
            100 * (a - b),
            100 * (a - b - 1.96 * sqrt(v + w)),
        )


if __name__ == "__main__":
    assert km([(1, 1), (1, 0), (2, 1), (3, 0)], 2) == (
        0.375,
        0.375**2 * (1 / 12 + 1 / 2),
    )
    main()
