"""Write the full run to a user-specified file and print balanced contrasts."""

import csv
import sys
from itertools import groupby
from operator import itemgetter

import numpy as np

from jaw import Shape, pulse, sweep


def experiments():
    for row in sweep():
        yield {**row, "ms": 0}
        if row["case"] in ("premolar", "molar"):
            continue
        shape = Shape(row["width"], row["projection"], row["reinforcement"])
        for ms in (2, 5, 10):
            stress = pulse(
                shape,
                row["case"],
                row["equal_volume"],
                row["restraint"],
                duration=ms / 1000,
            )
            yield {
                **row,
                "ms": ms,
                "peak": max(stress),
                "neck": max(stress[0], stress[-1]),
                "anterior": max(stress[4:8]),
                "energy": "",
            }


def compare(rows, variable, metric):
    key = itemgetter(
        *(
            k
            for k in (
                "width",
                "projection",
                "reinforcement",
                "equal_volume",
                "restraint",
                "case",
                "ms",
            )
            if k != variable
        )
    )
    contrasts = []
    for _, group in groupby(sorted(rows, key=key), key=key):
        ordered = sorted(group, key=itemgetter(variable))
        assert len(ordered) == (2 if variable == "reinforcement" else 3)
        contrasts.append(100 * (ordered[-1][metric] / ordered[0][metric] - 1))
    return np.array(contrasts)


if __name__ == "__main__":
    rows = list(experiments())
    assert len(rows) == 1944
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
    print("variable metric budget case pairs decrease flat increase min% median% max%")
    for variable in ("projection", "width", "reinforcement"):
        for metric in ("peak", "anterior", "neck"):
            for budget in (False, True, "spare_neck"):
                for case in ("front", "up", "down", "side", "molar", "premolar"):
                    selected = [
                        r
                        for r in rows
                        if r["equal_volume"] == budget
                        and r["case"] == case
                        and (r["ms"] or case in ("molar", "premolar"))
                    ]
                    d = compare(selected, variable, metric)
                    print(
                        variable,
                        metric,
                        {True: "equal", False: "free", "spare_neck": "spare_neck"}[
                            budget
                        ],
                        case,
                        len(d),
                        sum(d < -0.1),
                        sum(abs(d) <= 0.1),
                        sum(d > 0.1),
                        *(f"{v:.2f}" for v in (min(d), np.median(d), max(d))),
                    )
