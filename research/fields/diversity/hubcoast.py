"""Where does marine coverage change in the Persian Plateau workbook?"""

from pathlib import Path
from hashlib import sha256
import sys
import numpy as np
import openpyxl
import rasterio
from scipy import ndimage
from scipy.spatial import cKDTree
from gulfmargin import sphere


def inputs(root):
    for fname, h in [
        (
            "hub.xlsx",
            "642f9ae591d7cd6b2fd94bc05842ad0463b98bd2401c39043cbda153eb96c3c1",
        ),
        (
            "earth68.grd",
            "b881500f34739b844658ecb00ce86d9352f9a2a45a1e88f26b914d496ea1b38e",
        ),
        (
            "spratt2016.txt",
            "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
        ),
    ]:
        assert sha256((root / fname).read_bytes()).hexdigest() == h
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(i):
        return list(book["Supplementary Data " + str(i)].values)[3:]

    scores = {r[0]: r[-1] for r in table(11)}
    groups = table(2)
    members = table(1)
    book.close()
    labels = []
    values = []
    for n, a, y, x, g in groups:
        stage = 0 if g not in scores else 1 + int(scores[g] >= 0.75)
        labels.append(g)
        values.append((a, y, x, stage, 0))
        if a > 0:
            rows = [r for r in members if r[12] == g]
            assert len(rows) == n and all(r[3] > 0 for r in rows)
            for r in rows:
                labels.append(g)
                values.append((r[3], r[7], r[8], stage, 1))
    with rasterio.open(root / "earth68.grd") as ds:
        assert ds.shape == (1800, 3600)
        z = ds.read(1) * ds.scales[0] + ds.offsets[0]
    series = np.array(
        [
            list(map(float, r.split()[:5]))
            for r in (root / "spratt2016.txt").read_text().splitlines()
            if r.split() and r.split()[0].isdigit()
        ]
    )
    return np.array(labels), np.array(values), z, series


def distance(z, level, geo, black=False):
    # Seed Mediterranean, Red Sea and Atlantic / Indian / Pacific separately.
    seeds = [(35, 18), (20, 38), (0, -30), (0, 70), (0, 160)]
    if black:
        seeds.append((43, 35))
    lab, _ = ndimage.label(z <= level, np.ones((3, 3)))
    keys = np.unique([lab[int((90 - y) * 10), int((180 + x) * 10)] for y, x in seeds])
    assert keys.min() > 0
    wet = np.isin(lab, keys)
    i, j = np.where(wet & ~ndimage.binary_erosion(wet, border_value=1))
    shore = np.column_stack([89.95 - i * 0.1, j * 0.1 - 179.95])
    chord = cKDTree(sphere(shore)).query(sphere(geo))[0]
    return 12742 * np.arcsin(np.clip(chord / 2, 0, 1))


def scenarios(data, z, series, black=False):
    age = data[:, 0]
    configs = {}
    for name, col in [("central", 1), ("lower", 3), ("upper", 4)]:
        h = np.interp(age / 1000, series[:, 0], series[:, col])
        configs[name] = np.where(age == 0, 0, np.round(h / 10) * 10)
    for h in [0, -80]:
        configs[str(h)] = np.full(len(age), h)
    maps = {
        h: distance(z, h, data[:, 1:3], black)
        for h in np.unique(list(configs.values()))
    }
    return {
        key: np.array([maps[h][i] for i, h in enumerate(heights)])
        for key, heights in configs.items()
    }


def counts(mask, stage, d, limit):
    return [
        (
            int((mask & (stage >= s) & (d <= limit)).sum()),
            int((mask & (stage >= s)).sum()),
        )
        for s in range(3)
    ]


def chart(names, data, d, path):
    import matplotlib.pyplot as plt

    age, y, x, stage, member = data.T
    fig, ax = plt.subplots(figsize=(10.8, 5.5))
    ax.set_yscale("log")
    ax.set_ylim(1, 3700)
    ax.set_xlim(0, 47)
    ax.axhspan(1, 100, color="#e0f3f0")
    ax.axvspan(20, 47, ymin=0, ymax=np.log(100) / np.log(3700), color="#ecf1f8")
    for s, colour, desc, marker in [
        (2, "#01716a", "Retained", "o"),
        (1, "#c45322", "Below 75%", "v"),
        (0, "#55647b", "No estimate", "s"),
    ]:
        j = (age > 0) & (member == 0) & (stage == s)
        ax.scatter(
            age[j] / 1000,
            d[:-2][j],
            color=colour,
            marker=marker,
            label=desc,
            s=42,
            edgecolors="white",
            linewidths=0.55,
            zorder=3,
        )
    ax.scatter(
        [37, 23],
        d[-2:],
        marker="D",
        color="#6d4090",
        s=44,
        label="External comparison",
        zorder=4,
    )
    for i, (name, t) in enumerate([("Buran-Kaya III", 37), ("Malalmuerzo", 23)]):
        ax.annotate(
            name,
            (t, d[-2 + i]),
            xytext=(0, -18),
            textcoords="offset points",
            ha="center",
            color="#56337a",
        )
    ax.text(
        33,
        6,
        "No workbook groups here",
        ha="center",
        fontsize=12,
        weight="bold",
        color="#374760",
    )
    ax.text(
        33, 3, "Older than 20,000 years and within 100 km", ha="center", color="#374760"
    )
    ax.set_yticks(
        [1, 5, 10, 25, 50, 100, 200, 500, 1000, 2000],
        labels=["1", "5", "10", "25", "50", "100", "200", "500", "1,000", "2,000"],
    )
    ax.grid(axis="y", color="#bbc9d0", linewidth=0.5)
    ax.tick_params(which="both", length=0, pad=7)
    ax.set_xlabel("Group age in thousands of years before present", labelpad=9)
    ax.set_ylabel("Distance to modelled shore in km (log scale)", labelpad=10)
    ax.spines[:].set_visible(False)
    ax.legend(loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 1.005))
    fig.tight_layout()
    fig.savefig(path, dpi=145)


def report(root, path):
    names, data, z, series = inputs(root)
    age, y, x, stage, member = data.T
    ancient = (age > 0) & (member == 0)
    sets = {
        "ancient": ancient,
        "records": member == 1,
        "modern": age == 0,
        "older10k": ancient & (age > 10000),
        "older20k": ancient & (age > 20000),
        "younger": ancient & (age <= 10000),
    }
    external = np.array([[37000, 45.003, 34.404, 0, 0], [23000, 37.35, -3.8, 0, 0]])
    for black in [False, True]:
        allmaps = scenarios(np.vstack([data, external]), z, series, black)
        if black:
            chart(names, data, allmaps["central"], path)
        maps = {k: v[:-2] for k, v in allmaps.items()}
        print("include Black Sea", black, "near / all for listed, estimated, selected")
        for key, mask in sets.items():
            for name, d in maps.items():
                if name != "central" and key not in ("ancient", "records"):
                    continue
                for limit in [25, 50, 100, 200]:
                    print(
                        key,
                        name,
                        limit,
                        *[f"{n}/{m}" for n, m in counts(mask, stage, d, limit)],
                    )
        for case, dist in allmaps.items():
            ds = maps[case]
            old = ancient & (age > 20000)
            print(
                case,
                "oldest-panel min km",
                round(ds[old].min(), 1),
                "nearest retained >20ka",
                round(ds[old & (stage == 2)].min(), 1),
                "external Crimea and Iberia km",
                dist[-2:].round(1),
            )
            print(
                case,
                "ancient losses at cutoff within 100 km",
                names[ancient & (stage == 1) & (ds <= 100)].tolist(),
            )
        d = maps["central"]
        print("within 100 km and over 20ka by age, nearest surface")
        for s in range(3):
            use = ancient & (stage >= s)
            print(
                "stage",
                s,
                "oldest within 100km BP",
                max(age[use & (d <= 100)]),
                "oldest overall",
                max(age[use]),
                "oldest within 200km",
                max(age[use & (d <= 200)]),
            )
        print(
            "all removed by cutoff nearest distances",
            sorted(
                (round(d[i]), str(names[i]))
                for i in np.flatnonzero(ancient & (stage == 1))
            ),
        )
        print(
            "record and group oldest within 100km BP",
            max(age[(member == 1) & (d <= 100)]),
            max(age[ancient & (d <= 100)]),
        )
        print("west Indian Ocean box lat 10..30 lon 40..75")
        for keep in [ancient, age == 0]:
            print(
                counts(
                    keep & (y >= 10) & (y <= 30) & (x >= 40) & (x <= 75), stage, d, 100
                )
            )

        for s in range(3):
            j = ancient & (stage == s) & (d <= 100)
            print(
                "stage",
                s,
                "within 100 km",
                [(str(names[i]), int(age[i]), round(d[i])) for i in np.flatnonzero(j)],
            )
        print(
            "oldest",
            [
                (str(names[i]), int(age[i]), round(d[i]))
                for i in np.flatnonzero(ancient & (age > 20000))
            ],
        )
        print(
            "modern within 100 km removed by cutoff",
            names[(age == 0) & (stage == 1) & (d <= 100)].tolist(),
        )
        print(
            "modern within 100 km kept",
            names[(age == 0) & (stage == 2) & (d <= 100)].tolist(),
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]), sys.argv[2])
