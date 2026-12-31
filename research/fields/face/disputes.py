"""Aggregate comparisons of dispute settlement and assault in the SCCS."""

import csv
from collections import Counter, defaultdict
from hashlib import sha256
from io import StringIO
from statistics import mean
from subprocess import check_output

BASE = "https://raw.githubusercontent.com/D-PLACE/dplace-dataset-sccs/6857ed61d7ed6cb91ac03622a5086b97e7df6ae5/cldf/"


def table(name, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "2", BASE + name + ".csv"])
    assert sha256(raw).hexdigest() == digest
    return csv.DictReader(StringIO(raw.decode()))


def load():
    groups = {
        r["ID"]: {"region": r["region"]}
        for r in table(
            "societies",
            "73b02e45a3268243eb94357a59911f3d02e44ac244ec9f133162c52b65293a45",
        )
    }
    wanted = {7, 15, 763, 766, 769, 770, 771, 772, 776, 1666, 1671}
    targets = {f"SCCS{i}" for i in wanted}
    frames = defaultdict(set)
    for r in table(
        "data", "9044fd1a64843fd8df48d3089b76bc1297e710ebad7a7052be07e3f697c74b0d"
    ):
        key, _, v = r["Code_ID"].partition("-")
        if key not in targets:
            continue
        row = groups[r["Soc_ID"]]
        if key in {"SCCS7", "SCCS769", "SCCS770", "SCCS1666"}:
            frames[r["Soc_ID"]].add((r["year"], r["sub_case"]))
        j = int(key[4:])
        assert j not in row
        row[j] = None if v == "NA" or (j == 1666 and v in ("0", "88")) else int(v)
    assert len(groups) == 186 and all(wanted <= r.keys() for r in groups.values())
    assert all(len(frames[k]) == 1 for k, v in groups.items() if v[769])
    rows = list(groups.values())
    # Compare margins to printed codebook, pp 117, 321.
    assert Counter(r[770] for r in rows) == {1: 34, 2: 32, 3: 24, None: 96}
    assert [sum(r[1666] == i for r in rows) for i in range(1, 10)] == [
        29,
        7,
        13,
        2,
        20,
        4,
        7,
        6,
        25,
    ]
    return rows


def split(rows, field):
    groups = defaultdict(list)
    for r in rows:
        groups[field(r)].append(r)
    return groups


def risk(rows, outcome):
    return mean(outcome(r) for r in rows)


def ends(rows, outcome):
    groups = split(rows, lambda r: r[769])
    return risk(groups[1], outcome) - risk(groups[3], outcome)


def force(r):
    return r[770] == 1


def assault(r):
    return r[1666] >= 5


def fish(r):
    return r[7] >= 4


def frac(rows, fn):
    return f"{sum(fn(r) for r in rows)}/{len(rows)}" if rows else "absent"


def common(rows, key, outcome):
    matches = []
    for group in split(rows, key).values():
        g = split(group, lambda r: r[769])
        if g[1] and g[3]:
            matches.append((len(g[1]), len(g[3]), ends(group, outcome)))
    if not matches:
        return "no overlap"
    return f"{len(matches)} strata {sum(a for a, _, _ in matches)} vs {sum(b for _, b, _ in matches)} equal-stratum gap {mean(x for _, _, x in matches):.3f}"


def run():
    data = load()
    print(
        "predictor level | n | frequent force | assault >= moderate | both yes, force only, assault only, neither (joint)"
    )
    for j in (769, 771, 772, 776, 763, 766):
        for k in range(1, 5 if j == 766 else 4):
            group = [r for r in data if r[j] == k]
            f = [r for r in group if r[770]]
            s = [r for r in group if r[1666]]
            joint = [r for r in s if r[770]]
            c = Counter((force(r), assault(r)) for r in joint)
            print(
                j,
                k,
                len(group),
                frac(f, force),
                frac(s, assault),
                *[c[a, b] for a in (True, False) for b in (True, False)],
            )
    rows = [r for r in data if r[769]]
    assert len(rows) == 88 and all(r[7] and r[770] for r in rows)
    panel = [r for r in rows if r[1666]]
    for mode in (1, 2, 3):
        part = [r for r in rows if r[769] == mode]
        print(
            "mode",
            mode,
            "assault (missing then 1..9)",
            *[sum(r[1666] == v for r in part) for v in [None, *range(1, 10)]],
        )
        print(
            "mode",
            mode,
            "leader style 1/2/3/missing",
            *[sum(r[763] == k for r in part) for k in (1, 2, 3, None)],
        )
        for label, yes in (
            ("primary fishing", fish),
            ("majority fishing", lambda r: r[7] == 5),
            ("other", lambda r: not fish(r)),
            ("boat", lambda r: r[15] in (4, 5, 6)),
        ):
            a = [r for r in part if yes(r)]
            b = [r for r in a if r[1666]]
            print(label, frac(a, force), frac(b, assault))
    for label, group in (
        ("all", rows),
        ("joint", panel),
        ("agreement", [r for r in panel if r[1671] in (1, 2)]),
    ):
        for y in [force] if label == "all" else [force, assault]:
            print(label, y.__name__, len(group), "gap", round(ends(group, y), 3))
            drops = [
                ends([r for r in group if r["region"] != reg], y)
                for reg in {r["region"] for r in group}
            ]
            print("omit one region", round(min(drops), 3), round(max(drops), 3))
            for name, key in (
                ("region", lambda r: r["region"]),
                ("region x fish", lambda r: (r["region"], fish(r))),
                ("region x fishing code", lambda r: (r["region"], r[7])),
            ):
                print(name, common(group, key, y))
    print("assault cut | observed gap | minimum maximum over completions")
    for cut in range(2, 10):

        def event(r, cut=cut):
            return r[1666] >= cut

        def bound(mode, event=event):
            return ends(rows, lambda r: r[769] == mode if r[1666] is None else event(r))

        print(cut, *[f"{v:.3f}" for v in (ends(panel, event), bound(3), bound(1))])
    print("force at least sometimes", round(ends(rows, lambda r: r[770] <= 2), 3))
    # For equal mechanical benefit and equal exposure within each rated category,
    # illustrate how unobserved contact rates can reverse the contrast.
    for low in (0, 0.25, 0.75):
        rates = [
            risk(
                [r for r in rows if r[769] == m],
                lambda r, low=low: 1 if force(r) else low,
            )
            for m in (1, 3)
        ]
        print(
            "assumed other/often rate",
            low,
            "contact multiplier at parity",
            round(rates[0] / rates[1], 3),
        )


if __name__ == "__main__":
    run()
