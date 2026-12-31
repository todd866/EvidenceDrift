"""Revenge, local sanctions and recorded assault. No linkage to anatomical samples."""

import csv
import sys
from pathlib import Path

from scipy.stats import spearmanr


def read(root):
    with (root / "societies.csv").open() as f:
        data = {r["ID"]: {"region": r["region"]} for r in csv.DictReader(f)}
    assert len(data) == 186
    wanted = {7, 781, 835, 1666, 1671, 1768, 1774, 1776}
    keys = {f"SCCS{i}" for i in wanted}
    with (root / "data.csv").open() as f:
        for r in csv.DictReader(f):
            v, _, k = r["Code_ID"].partition("-")
            if v not in keys:
                continue
            num = int(v[4:])
            case = data[r["Soc_ID"]]
            assert num not in case
            case[num] = None if k == "NA" else int(k)
    for r in data.values():
        assert wanted.issubset(r)
        if r[1666] in (0, 88):
            r[1666] = None
        if r[1666] is not None:
            assert 1 <= r[1666] <= 9
    return list(data.values())


def compare(data, predictor, outcome, name, restrict=lambda r: True):
    rows = [
        r
        for r in data
        if r[predictor] is not None and r[outcome] is not None and restrict(r)
    ]

    def rho(sample):
        return spearmanr(
            [r[predictor] for r in sample], [r[outcome] for r in sample]
        ).statistic

    regions = {r["region"] for r in rows}
    omission = [rho([r for r in rows if r["region"] != g]) for g in regions]
    print(
        name,
        "n",
        len(rows),
        "regions",
        len(regions),
        "rho/omit min/max",
        *(round(x, 3) for x in (rho(rows), min(omission), max(omission))),
    )


def missing_bounds(data, key, groups):
    for name, codes in groups.items():
        group = [r for r in data if r[key] in codes]
        obs = [r[1666] for r in group if r[1666] is not None]
        high = sum(x >= 5 for x in obs)
        print(
            name,
            high,
            "/",
            len(obs),
            "moderate or higher, all",
            len(group),
            "bounds",
            round(high / len(group), 3),
            round((high + len(group) - len(obs)) / len(group), 3),
        )


if __name__ == "__main__":
    data = read(Path(sys.argv[1]))
    print("resolved individual assault", sum(r[1666] is not None for r in data))
    for k, label in [
        (781, "local disapproval"),
        (1768, "local approval"),
        (835, "integration"),
        (7, "fishing"),
    ]:
        compare(data, k, 1666, label)
        compare(data, k, 1666, label + " close agreement", lambda r: r[1671] in (1, 2))
    compare(data, 781, 1768, "opposite-coded local norms")
    compare(data, 1776, 1666, "intraethnic violence")
    compare(data, 7, 835, "fishing and political integration")
    missing_bounds(
        data,
        1774,
        {
            "forbidden": [10],
            "optional": [20],
            "compensation allowed": [21],
            "prescribed": [30, 31],
        },
    )
    missing_bounds(data, 781, {"disapproved": [4], "accepted or tolerated": [2, 3]})

    print(
        "revenge prescribed with local violence rejected, known both | moderate or higher, resolved"
    )
    for key, reject in [(781, 4), (1768, 1)]:
        paired = [r for r in data if r[1774] in (30, 31) and r[key] is not None]
        restrained = [r for r in paired if r[key] == reject]
        observed = [r[1666] for r in restrained if r[1666] is not None]
        print(
            key,
            len(restrained),
            len(paired),
            sum(x >= 5 for x in observed),
            len(observed),
        )

    # Same complete cases across forecasts. Hold out each region in turn.
    joint = [r for r in data if all(r[j] is not None for j in (1774, 1768, 835, 1666))]
    print("joint forecast n", len(joint))

    def features(r):
        return r[1774] in (30, 31), r[1768] == 1, r[835] > 1

    for name, ids in [
        ("baseline", ()),
        ("revenge", (0,)),
        ("local", (1,)),
        ("integration", (2,)),
        ("both norms", (0, 1)),
    ]:
        losses = []
        for r in joint:
            train = [
                s
                for s in joint
                if r["region"] != s["region"]
                and all(features(s)[i] == features(r)[i] for i in ids)
            ]
            prob = (1 + sum(s[1666] >= 5 for s in train)) / (2 + len(train))
            losses.append((int(r[1666] >= 5) - prob) ** 2)
        print(name, round(sum(losses) / len(losses), 4))
