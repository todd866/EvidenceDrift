"""Size contrasts and partial identification for two Moroccan shell inventories."""

import hashlib
import io
import sys
from pathlib import Path
from statistics import mean

import openpyxl
from scipy.stats import ttest_ind

import mnasra


def inventories(folder):
    a = mnasra.read(folder / "s7")
    raw = (folder / "s8").read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest()
        == "cede048d9ebd0f2de4978dfecbe8d7a4ca6da62f032e2aaca6888be0cb544bf6"
    )
    head, *b = openpyxl.load_workbook(io.BytesIO(raw), data_only=True).active.values
    assert head[6:8] == ("Width (mm)", "Height (mm)") and len(b) == 44
    assert all(
        x[5] == "Tritia cf. gibbosula" and (x[6] == "-") == (x[7] == "-") for x in b
    )
    assert all(x[j] > 0 and x[j + 1] in ("Y", "N") for x in a for j in (9, 11))
    return a, b


def score(x, y):
    return sum((u > v) + 0.5 * (u == v) for u in x for v in y) / (len(x) * len(y))


def extremes(a, good, b, missing):
    # All positive archaeological readings bound original size from below.
    observed = score(a, b)
    upper = sum(
        (x > y) + 0.5 * (x == y) if keep else 1
        for x, keep in zip(a, good, strict=True)
        for y in b
    )
    return observed * len(b) / (len(b) + missing), (upper / len(a) + missing) / (
        len(b) + missing
    )


def tie_mean(a, b, missing):
    return (mean(a) * (len(b) + missing) - sum(b)) / missing


def loss(x, y, total):
    # Starting with all unmeasured natural shells larger, allow measured
    # natural shells to have lost an arbitrary amount along this dimension.
    points = sorted((sum(2 * (u > v) + (u == v) for u in x) for v in y), reverse=True)
    for count in range(len(points) + 1):
        if sum(points[count:]) <= total * len(x):
            return count


def run(folder):
    a, b = inventories(folder)
    both = [r for r in a if r[10] == r[12] == "Y"]
    typ = [r for r in a if r[15] == "a"]
    print(
        "cave both, type a, intersection",
        len(both),
        len(typ),
        sum(r[15] == "a" for r in both),
    )
    for j, k, name in [(9, 6, "width"), (11, 7, "height")]:
        y = [r[k] for r in b if r[k] != "-"]
        missing = len(b) - len(y)
        print(name, "natural n mean max", len(y), f"{mean(y):.3f}", max(y))
        groups = {
            "both": both,
            "a": typ,
            "dimension": [r for r in a if r[j + 1] == "Y"],
            "all": a,
        }
        for label, rows in groups.items():
            x = [r[j] for r in rows]
            print(
                label,
                len(x),
                f"mean {mean(x):.3f} diff {mean(x) - mean(y):.3f} rank {score(x, y):.4f}",
                *(f"{ttest_ind(x, y, equal_var=e).pvalue:.4g}" for e in [True, False]),
            )
        x = [r[j] for r in a]
        good = [r[j + 1] == "Y" for r in a]
        print("full rank bounds", *(f"{v:.4f}" for v in extremes(x, good, y, missing)))
        print("missing mean to tie at lower limit", f"{tie_mean(x, y, missing):.3f}")
        print(
            "max observed imputation, rank and difference",
            f"{score(x, y + [max(y)] * missing):.4f}",
            f"{mean(x) - mean(y + [max(y)] * missing):.3f}",
        )
        intact = [r[k] for r in b if r[9] == "a"]
        damaged = [r[k] for r in b if r[9] != "a" and r[k] != "-"]
        assert len(intact) == 24 and len(damaged) == 11
        matched = [r[j] for r in both if r[15] == "a"]
        print(
            "matched type a",
            len(matched),
            len(intact),
            f"{mean(matched) - mean(intact):.3f} {score(matched, intact):.4f}",
        )
        print(
            "unrestricted 20 natural lower",
            f"{score(x, intact) * len(intact) / len(b):.4f}",
        )
        print(
            "allow nine missing then minimum additional adversarial repairs",
            loss(x, y, len(b)),
        )
        assert all(round(v, 2) == v for v in damaged)

        def low_points(cents, intact=intact, damaged=damaged, x=x):
            vals = intact + [round(v + cents / 100, 2) for v in damaged]
            return sum(2 * (u > v) + (u == v) for u in x for v in vals)

        target = len(x) * len(b)
        lo, hi = 0, 500
        assert low_points(lo) > target >= low_points(hi)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if low_points(mid) > target:
                lo = mid
            else:
                hi = mid
        print(
            "last above half, first at or below (hundredths mm)",
            lo,
            hi,
            "points",
            low_points(lo),
            low_points(hi),
            "threshold",
            target,
        )
        for delta in [0, 1, 2, 3, 4, 5]:
            low = (
                score(x, intact + [round(v + delta, 2) for v in damaged])
                * len(y)
                / len(b)
            )
            print("non-a repair mm and lower", delta, f"{low:.4f}")
        for year in sorted({r[1] for r in both}):
            sub = [r[j] for r in both if r[1] == year]
            print(year, len(sub), f"{mean(sub) - mean(y):.3f} {score(sub, y):.4f}")
        for cap in [0, 1, 2]:
            # Bound how much an incomplete dimension can regain.
            high = [round(v + (0 if keep else cap), 2) for v, keep in zip(x, good)]
            print(
                "repair mm and rank upper", cap, f"{score(high, y + [0] * missing):.4f}"
            )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
