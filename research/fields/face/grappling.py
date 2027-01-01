"""Aggregate analysis of Caton, Hannan & Dixson (2022), OSF scde7, CC BY 4.0."""

from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
import pyreadstat

C = "Age Reach Leg_Reach Debut total Weight Height".split()
F = "manualfwhreyebrow manualfwhreyelid FWHReyebrow_Auto FWHRlid_Auto".split()
Y = "Takedown_Landed Fifteen_TakedownAvg PerMin_SigStrLand SigStrDefense Loss_By_KOTKO_ESPN".split()
LOSS = "Loss_By_KOTKO_ESPN Loss_By_Sub_ESPN Loss_By_Dec_ESPN".split()


def read(path):
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "eda8d04d1ee3a6ebc29fa1a8117c54bf38639b1d9adf022857efe100a3c7b4f3"
    )
    d, _ = pyreadstat.read_sav(
        str(path),
        disable_datetime_conversion=True,
        usecols=list(dict.fromkeys(C + F + Y + LOSS + ["Loss", "Draw", "Win", "FS"])),
    )
    assert (
        len(d) == 520
        and (d.Win + d.Loss + d.Draw == d.total).all()
        and (d.Win / d.total == d.FS).all()
    )
    assert d[LOSS].notna().all().all() and (d[LOSS] >= 0).all().all()
    return d


def partial(d, f, y):
    matrix = d[C + [f, y]].corr().values
    assert np.linalg.eigvalsh(matrix).min() > 0
    m = np.linalg.inv(matrix)
    return -m[-1, -2] / np.sqrt(m[-1, -1] * m[-2, -2])


def residual(c, x):
    return x - c @ np.linalg.lstsq(c, x, rcond=None)[0]


def controls(d):
    x = d[C].values
    return np.column_stack((np.ones(len(d)), (x - x.mean(0)) / x.std(0)))


def bounds(loss, k, s, b):
    gap = loss - k - s - b
    return np.maximum(0, k + np.minimum(gap, 0)), np.minimum(
        loss, k + np.maximum(gap, 0)
    )


def interval(w, lo, hi):
    return (np.minimum(w * lo, w * hi).sum(), np.maximum(w * lo, w * hi).sum())


def account(d):
    k, s, b = d[LOSS].values.T
    gap = d.Loss.values - k - s - b
    print(
        "records, equal, over, under, KO alone over",
        len(d),
        *(int(x.sum()) for x in (gap == 0, gap < 0, gap > 0, k > d.Loss.values)),
    )
    lo, hi = bounds(d.Loss.values, k, s, b)
    for f in F:
        r = residual(controls(d), d[f].values)
        w = 100 * r * d[f].values.std() / (r @ r)
        win = w @ d.FS
        ko = -(w / d.total.values) @ k
        other = -(w / d.total.values) @ (s + b)
        draw = -w @ (d.Draw / d.total)
        rem = -(w / d.total.values) @ gap
        assert np.isclose(win, ko + other + draw + rem)
        print(
            f,
            *(
                f"{v:.3f}"
                for v in (
                    win,
                    ko,
                    other,
                    draw,
                    rem,
                    *interval(-w / d.total.values, lo, hi),
                )
            ),
        )


def stats(x):
    r = residual(x[:, :8], x[:, 8:])
    z = np.corrcoef(r.T)[:4, 4:]
    return np.column_stack([z, z[:, 1] - z[:, 2], z[:, 1] - z[:, 3], z[:, 1] + z[:, 4]])


def split(x):
    faces = x[:, 8:12]
    r = residual(x[:, :8], faces)
    w = 100 * r * faces.std(0) / (r * r).sum(0)
    total, win, ko, lo, hi = x[:, 12:].T
    v = -w / total[:, None]
    upper = np.maximum(v * lo[:, None], v * hi[:, None]).sum(0)
    return np.column_stack([w.T @ win, v.T @ ko, 2 * upper - w.T @ win])


def main(path):
    d = read(path)
    print("partial correlations pairwise, manual brow, manual lid, auto brow, auto lid")
    for y in Y:
        print(y, *(f"{partial(d, f, y):.4f}" for f in F))
    print(
        "win share slope, fewer KO losses, fewer submission/decision losses, fewer draws, residual, compatible KO interval"
    )
    for g in [d, d.dropna(subset=C)]:
        if len(g) == 520:
            print("all records before controls")
            k, s, b = g[LOSS].values.T
            gap = g.Loss.values - k - s - b
            print(
                "records, equal, over, under, KO alone over",
                len(g),
                *(
                    int(x.sum())
                    for x in (gap == 0, gap < 0, gap > 0, k > g.Loss.values)
                ),
            )
        else:
            account(g)
            account(g[g.Loss == g[LOSS].sum(axis=1)])
    complete = d.dropna(subset=C)
    k, s, b = complete[LOSS].values.T
    x = np.column_stack(
        [
            controls(complete),
            complete[F].values,
            complete.total,
            complete.FS,
            k,
            *bounds(complete.Loss.values, k, s, b),
        ]
    )
    rng = np.random.default_rng(411)
    boot = np.array([split(x[rng.integers(len(x), size=len(x))]) for _ in range(5000)])
    print(
        "win, KO, twice largest compatible KO minus win (point and marginal 95% limits)"
    )
    for f, p, l, h in zip(F, split(x), *np.quantile(boot, [0.025, 0.975], axis=0)):
        print(f, *(" ".join(f"{z:.3f}" for z in v) for v in zip(p, l, h)))
    sub = d.dropna(subset=C + F + Y)
    print("complete across five outcomes", len(sub))
    x = np.column_stack([controls(sub), sub[F + Y].values])
    point = stats(x)
    rng = np.random.default_rng(2027)
    boot = np.array([stats(x[rng.integers(len(x), size=len(x))]) for _ in range(5000)])
    for name, p, l, h in zip(F, point, *np.quantile(boot, [0.025, 0.975], axis=0)):
        print(name)
        for label, a, b, c in zip(
            Y + ["rate minus strikes", "rate minus defence", "rate minus negative KO"],
            p,
            l,
            h,
        ):
            print(label, *(f"{v:.3f}" for v in (a, b, c)))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
