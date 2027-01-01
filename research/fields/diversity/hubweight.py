"""Sensitivity of a West Eurasian ancestry gradient to the unit of weighting."""

import sys
from pathlib import Path
import numpy as np
import openpyxl
from hubsouth import load, EXTRA
from oahub import travel, arc, corr
from hubpower import SITES


def weighted(x, y, w):
    # Rows of w index separate weighting scenarios.
    a = w / w.sum(1, keepdims=True)
    u = x - x.mean(1, keepdims=True)
    v = y - y.mean()
    ex = a @ u.T
    ey = (a @ v)[:, None]
    return ((a * v) @ u.T - ex * ey) / np.sqrt(
        (a @ (u * u).T - ex * ex) * ((a @ (v * v))[:, None] - ey * ey)
    )


def panels(root):
    points, grid, m, models = load(root)
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    count = {r[4]: r[0] for r in list(book["Supplementary Data 2"].values)[3:]}
    names = np.array(
        [r[0] for r in list(book["Supplementary Data 11"].values)[3:]] + EXTRA
    )
    book.close()
    n = np.array([count[k] for k in names])
    _, w, k = models["raw"]
    strict = (m == 0) & (w > 0.75)
    c, x, raw = travel(points[:, 1:3], grid, -80, 5)
    valid = raw[:, strict].min(1) <= 2000
    assert valid.sum() == 4781
    for name, keep in [
        ("strict", strict),
        ("ancient", strict & (points[:, 0] > 0)),
        ("modern", strict & (points[:, 0] == 0)),
        ("expanded", strict | ((m > 0) & (m <= 0.08))),
    ]:
        yield (
            name,
            c[valid],
            x[valid][:, keep],
            k[keep],
            n[keep],
            names[keep],
            points[keep, 0],
        )


def run(root):
    charts = []
    for label, c, x, y, n, names, age in panels(root):
        print(
            label,
            len(n),
            n.sum(),
            "singletons",
            sum(n == 1),
            "max",
            names[n.argmax()],
            max(n),
        )
        idx = arc(SITES, c).argmin(1)
        p = np.linspace(0, 1, 101)
        r = weighted(x, y, n[None, :] ** p[:, None])
        np.testing.assert_allclose(r[0], corr(x, y), atol=1e-12)
        top = r.argmax(1)
        if label in ["strict", "expanded"]:
            for power in [0, 0.5, 1]:
                w = n**power
                m = age == 0
                parts = split(x[idx[:2]], y, w, m)
                np.testing.assert_allclose(parts[:3].sum(), parts[3], atol=1e-12)
                np.testing.assert_allclose(
                    parts[3],
                    r[int(power * 100), idx[0]] - r[int(power * 100), idx[1]],
                    atol=1e-12,
                )
                rc = weighted(centre(x, w, m), centre(y, w, m), w[None, :])[0]
                print(
                    "split",
                    power,
                    *parts.round(7),
                    "centred",
                    *rc[idx].round(6),
                    *c[rc.argmax()],
                    round(rc.max(), 6),
                )
                for share in [1 / 3, w[m].sum() / w.sum()]:
                    for within in [0, 1]:
                        a = n**within
                        a = (
                            np.where(m, share / a[m].sum(), (1 - share) / a[~m].sum())
                            * a
                        )
                        ra = weighted(x, y, a[None, :])[0]
                        print(
                            "mix",
                            round(share, 4),
                            within,
                            round(ra[idx[0]] - ra[idx[1]], 7),
                            *c[ra.argmax()],
                        )
        if label == "strict":
            shares = np.linspace(0.1, 0.9, 81)
            a = n[None, :] ** p[:, None]
            a = a / np.where(m, a[:, m].sum(1)[:, None], a[:, ~m].sum(1)[:, None])
            weights = a[None, :, :] * np.where(
                m, shares[:, None, None], 1 - shares[:, None, None]
            )
            gap = weighted(x[idx[:2]], y, weights.reshape(-1, len(n)))
            surface = (gap[:, 0] - gap[:, 1]).reshape(len(shares), len(p))
            print(
                "positive counts by share at powers 0 and 1",
                *(surface[:, [0, -1]] > 0).sum(0),
            )
            print(
                "gap ranges",
                *(surface[:, [0, -1]].min(0)).round(7),
                *(surface[:, [0, -1]].max(0)).round(7),
            )
        charts.append((label, p, c[top], r[:, idx]))
        for j in np.flatnonzero(
            np.r_[True, np.diff(top) != 0] | np.isin(p, [0.5, 1.0])
        ):
            print(f"{p[j]:.2f}", *c[top[j]], round(r[j].max(), 6), *r[j, idx].round(6))
        for power in [0, 0.5, 1]:
            w = n**power
            rw = weighted(x, y, w * (1 - np.eye(len(n))))
            best = rw.argmax(1)
            dist = arc(c[top[int(power * 100)]][None, :], c[best])[0]
            print(
                "omit one",
                power,
                "median km, >500, >1000, max, omitted, new peak, upland beats Hormuz",
                round(np.median(dist)),
                sum(dist > 500),
                sum(dist > 1000),
                round(max(dist)),
                names[dist.argmax()],
                *c[best[dist.argmax()]],
                sum(rw[:, idx[0]] > rw[:, idx[1]]),
            )
            if age.min() == 0 and age.max() > 0:
                print("modern share", round(w[age == 0].sum() / w.sum(), 4))
    return charts, shares, surface


def split(x, y, w, modern):
    a = w / w.sum()
    z = x - (x @ a)[:, None]
    z /= np.sqrt((z * z) @ a)[:, None]
    v = y - y @ a
    v /= np.sqrt((v * v) @ a)
    d = z[0] - z[1]
    result = []
    dx = []
    dy = []
    for mask in [~modern, modern]:
        b = a[mask]
        dx.append(d[mask] @ b / b.sum())
        dy.append(v[mask] @ b / b.sum())
        result.append(((d[mask] - dx[-1]) * b) @ (v[mask] - dy[-1]))
    m = a[modern].sum()
    between = m * (1 - m) * (dx[0] - dx[1]) * (dy[0] - dy[1])
    return np.array([*result, between, d @ (a * v)])


def centre(x, w, modern):
    out = x.copy()
    for mask in [modern, ~modern]:
        out[..., mask] -= np.average(x[..., mask], axis=-1, weights=w[mask])[..., None]
    return out


def plot(charts, shares, surface, out):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
    for (name, p, _, r), color in zip(
        charts, ["#292749", "#b74e17", "#087169", "#767676"]
    ):
        a.plot(
            p,
            1000 * (r[:, 0] - r[:, 1]),
            label=name.capitalize(),
            color=color,
            lw=2.5,
            ls="--" if name == "expanded" else "-",
        )
    a.axhline(0, color="black", lw=0.8)
    a.set(
        ylabel="Upland minus Hormuz correlation × 1,000",
        title="Weighting each group by sample count⁽ᵖ⁾",
    )
    a.legend(frameon=False, ncol=2, fontsize=9)
    b.contourf(p, shares, surface, levels=[-1, 0, 1], colors=["#bcdfdb", "#f5dac7"])
    b.contour(p, shares, surface, levels=[0], colors="#475466")
    b.text(0.08, 0.7, "Upland leads")
    b.text(0.66, 0.22, "Hormuz leads")
    b.scatter([0, 1], [1 / 3, 276 / 564], s=45, c="#292749", clip_on=False, zorder=3)
    b.set(
        ylabel="Total weight on modern groups",
        title="Strict panel with modern share fixed",
    )
    for ax in [a, b]:
        ax.set(xlabel="Exponent p     (0 equal, 1 proportional)", xlim=(0, 1))
        ax.spines[["right", "top"]].set_visible(False)
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    plot(*run(Path(sys.argv[1])), sys.argv[2])
