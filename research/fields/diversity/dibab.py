"""Reconcile the archived survey, reported sample positions and laboratory ages."""

from pathlib import Path
import sys, io, zipfile, hashlib, re
import numpy as np
from openpyxl import load_workbook
import pymupdf
from rasterio.warp import transform

# Decimal degrees N,E from Pavlopoulos et al. section 3 and Tables 1-2.
POINTS = {
    "Base": (23.094091, 59.035736),
    "DCalc": (23.101228, 59.030836),
    "OSL": (23.0989111, 59.0295694),
    "Dibab": (23.101950, 59.029964),
}
HASH = {
    "Dibbab.xlsx": "c96b50efbc4c501085a25dd9cbce9865278f1549a0e178a4b8224b6420dc649e",
    "SI1.pdf": "dbdc22a3aa58e67d277a2ede8659ff9071fa9082b63927d03123f072f0624e09",
    "Beta-439496.pdf": "71fd8aa6ca6b7619c3346cc1abb5f0411a9848fde6dfefdee93480d131f907d6",
    "DCalc1_2.pdf": "82bebec1e076ed942038e5ec1aba19fea48dc47079e279cc6461e6c286155abb",
}


def member(z, end):
    (name,) = [n for n in z.namelist() if n.endswith(end)]
    data = z.read(name)
    assert hashlib.sha256(data).hexdigest() == HASH[end]
    return data


def positions():
    lat, lon = zip(*POINTS.values())
    return dict(zip(POINTS, np.array(transform("EPSG:4326", "EPSG:32640", lon, lat)).T))


def survey(z):
    w = load_workbook(
        io.BytesIO(member(z, "Dibbab.xlsx")), read_only=True, data_only=True
    )
    s = w.worksheets[1]
    assert "29_3_2018" in s.title
    rows = list(s.iter_rows(min_row=3, max_col=10, values_only=True))
    w.close()
    assert len(rows) == 1733
    return (
        np.array([v[1:5] for v in rows], dtype=float),
        np.array([v[5] for v in rows]),
        {v[7]: v[8:10] for v in rows if v[7]},
    )


def lab(z, end):
    with pymupdf.open(stream=member(z, end), filetype="pdf") as d:
        return " ".join(
            " ".join(p.get_text(clip=pymupdf.INFINITE_RECT()) for p in d).split()
        )


def ages(z):
    old = lab(z, "Beta-439496.pdf")
    new = lab(z, "DCalc1_2.pdf")
    for code, age, sd in [
        (439496, 43900, 590),
        (439497, 30700, 120),
        (487288, 40640, 280),
        (487289, 19730, 500),
    ]:
        text = (
            (old if code < 480000 else new)
            .split("Laboratory number Beta-" + str(code))[-1]
            .split("Laboratory number")[0]
        )
        conventional, err = map(
            int, re.search(r"Conventional radiocarbon age (\d+) ± (\d+)", text).groups()
        )
        if code < 480000:
            pairs = re.findall(
                r"Probability\) Cal BC .*?\(Cal BP (\d+) to (\d+)\)", text
            )
        else:
            pairs = re.findall(r"\((\d+) - (\d+) cal BP\)", text)
        (hi, lo), (upper, lower) = [list(map(int, p)) for p in pairs[:2]]
        yield code, age, sd, conventional, err, lo, hi, lower, upper


def report(root):
    with zipfile.ZipFile(root / "dibab.zip") as z:
        a, groups, stats = survey(z)
        p = positions()
        print("point / nearest survey m / group")
        for label, point in p.items():
            ds = np.linalg.norm(a[:, :2] - point, axis=1)
            print(label, "%.2f" % ds.min(), groups[ds.argmin()])
        print("group n mean SD / distances min and max to DCalc, OSL and Dibab (m)")
        for label in [
            "D_CALC 1 FLOOR",
            "D_CALC 1 ROOF",
            "BR1 floor",
            "BR1 roof",
            "Terrace 1 Dibbab",
            "Terrace 2 Dibbab",
        ]:
            sub = a[groups == label]
            h = sub[:, 3]
            np.testing.assert_allclose([h.mean(), h.std(ddof=1)], stats[label])
            ds = np.linalg.norm(
                sub[:, None, :2]
                - np.stack([p[key] for key in ["DCalc", "OSL", "Dibab"]]),
                axis=2,
            )
            print(
                label,
                len(h),
                "%.5f %.5f" % (h.mean(), h.std(ddof=1)),
                *(f"{v:.2f}" for v in np.stack([ds.min(0), ds.max(0)]).T.ravel()),
            )
        print("base raw / corrected / distance from centroid to printed station")
        b = a[groups == "BASE"]
        print(
            "%.4f %.4f %.2f"
            % (
                b[:, 2].mean(),
                b[:, 3].mean(),
                np.linalg.norm(b[:, :2].mean(0) - p["Base"]),
            )
        )
        print(
            "survey bounds on displacement to printed OSL assuming at most 10 m error per position"
        )
        ds = np.linalg.norm(a[groups == "D_CALC 1 ROOF", :2] - p["OSL"], axis=1)
        print("%.2f %.2f" % (ds.min() - 20, ds.max() + 20))
        print(
            "OSL lab code, dose, dose rate, printed age and SD, age from rounded inputs"
        )
        osl = (
            lab(z, "SI1.pdf").split("D-CALC1 BG4580 ")[1].split(" aAliquots")[0].split()
        )
        dose, rate = float(osl[2]), float(osl[-4])
        print("BG4580", dose, rate, *osl[-2:], round(dose * 1000 / rate))
        print(
            "Beta / published centre and ± in years / conventional 14C and ± / calibrated 95 and 68 limits / midpoint 95 / half-width 68"
        )
        for row in ages(z):
            print(*row, (row[5] + row[6]) / 2, (row[8] - row[7]) / 2)
        stack = root / "spratt2016.txt"
        assert (
            hashlib.sha256(stack.read_bytes()).hexdigest()
            == "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c"
        )
        series = np.array(
            [
                list(map(float, row.split()[:9]))
                for row in stack.read_text().splitlines()
                if row.split()
                and row.split()[0].isdigit()
                and int(row.split()[0]) <= 80
            ]
        )
        rows = list(ages(z))
        print(
            "DCalc older minus younger sea level across lab 95% age ranges, min max m"
        )
        for k in (1, 5):
            for envelope in [False, True]:
                print(
                    k,
                    envelope,
                    *(
                        f"{v:.2f}"
                        for v in gap(series, rows[2][5:7], rows[3][5:7], k, envelope)
                    ),
                )
        return a, groups, p


def gap(series, old, young, k, envelope):
    def limits(interval):
        lo, hi = np.array(interval) / 1000
        # A piecewise linear series has extrema at endpoints or interior knots.
        t = np.r_[lo, hi, series[(series[:, 0] > lo) & (series[:, 0] < hi), 0]]
        v = np.stack(
            [
                np.interp(t, series[:, 0], series[:, c])
                for c in ([k + 2, k + 3] if envelope else [k])
            ]
        )
        return v.min(), v.max()

    a, b = limits(old)
    c, d = limits(young)
    return a - d, b - c


def draw(a, groups, p, path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10, 5.6))
    fig.subplots_adjust(left=0.09, right=0.96, top=0.8, bottom=0.18, wspace=0.31)
    fig.text(
        0.07,
        0.93,
        "The low terrace measurements cluster by the shell position",
        weight="bold",
        size=16,
        color="#173951",
    )
    fig.text(
        0.07,
        0.865,
        "Dibab, Oman    /    March 2018 survey    /    metres relative to the printed DCalc shell position",
        size=11,
    )
    for i, ax in enumerate(axes):
        ax.set_aspect("equal")
        ax.grid(color="#e0e6ea")
        ax.set_axisbelow(True)
        ax.set_xlabel("East (m)")
        ax.set_ylabel("North (m)")
        for label, color in [
            ("BR1 floor", "#87909e"),
            ("BR1 roof", "#87909e"),
            ("D_CALC 1 FLOOR", "#004e72"),
            ("D_CALC 1 ROOF", "#009479"),
        ]:
            x, y = (a[groups == label, :2] - p["DCalc"]).T
            ax.scatter(x, y, color=color, s=20 if i else 9)
        for key, label in [
            ("Dibab", "Dibab-1"),
            ("OSL", "Sediment (OSL)"),
            ("DCalc", "DCalc shells"),
        ]:
            x, y = p[key] - p["DCalc"]
            ax.scatter(x, y, color="#bd4215", marker="x", s=75, lw=2, zorder=4)
            ax.annotate(
                label,
                (x, y),
                xytext=(-47, -23) if i else (7, 5),
                textcoords="offset points",
                color="#8c310e",
                fontsize=10,
            )
        if i:
            ax.set(xlim=(-4, 15), ylim=(-11, 8), title="Survey of the DCalc outcrop")
            ax.text(9, 4, "Floor · 17 readings", color="#004e72", ha="center")
            ax.text(1, -8.5, "Roof · 21 readings", color="#00775f")
        else:
            ax.set(
                xlim=(-260, 155),
                ylim=(-300, 115),
                title="Three positions from the paper",
            )
            ax.plot(
                [0, p["OSL"][0] - p["DCalc"][0]],
                [0, p["OSL"][1] - p["DCalc"][1]],
                "--",
                color="#ab7e70",
                lw=1,
            )
            ax.text(-220, 32, "BR1 survey", color="#616a78")
    fig.savefig(path, dpi=130)


if __name__ == "__main__":
    draw(*report(Path(sys.argv[1])), sys.argv[2])
