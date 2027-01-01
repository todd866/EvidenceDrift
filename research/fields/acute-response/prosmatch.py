from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import pymupdf as pdf
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.stats import t


def source(id, name, h):
    b = (
        Path(name).read_bytes()
        if Path(name).exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/{name}", timeout=60
        ).read()
    )
    if sha256(b).hexdigest() != h:
        raise ValueError(name)
    return b


def pixels(b):
    pix = pdf.Pixmap(b)
    return (
        np.frombuffer(pix.samples, np.uint8)
        .reshape(pix.height, pix.width, 3)
        .mean(axis=2)
    )


a = pixels(
    source(
        6281610,
        "41467_2018_7511_Fig5_HTML.jpg",
        "a57ab0ac728dba1ed7360a8ebd0437ae7e7578316097b799fff6fd7b9f17fbf1",
    )
)
b = pixels(
    source(
        8806414,
        "KBIE_A_1960769_F0002_OC.jpg",
        "79097a862da2283988fdc2e54a4c514621834039452141524d7ddf9219fd0e73",
    )
)
y, x = np.mgrid[-26:27, -26:27]
for radius in (20, 24):
    for detail in [False, True]:

        def sample(img, cx, cy, scale):
            z = map_coordinates(img, [cy + scale * y, cx + scale * x], order=1)
            if detail:
                z = z - gaussian_filter(z, 2)
            return z[x * x + y * y <= radius**2]

        prostate = [
            sample(a, cx, cy, 1)
            for cy in [740, 799, 859, 1059, 1118, 1176]
            for cx in [273, 333, 393]
        ]
        gastric = [sample(b, cx, cy, 1.15) for cy in [79, 148] for cx in [650, 720]]
        r = np.corrcoef(gastric + prostate)[:4, 4:]
        print(
            radius,
            detail,
            r.argmax(1),
            r.max(1).round(3),
            np.sort(r, axis=1)[:, -2].round(3),
        )
# Aytes Fig. 5d/e. Y coordinates in the two native PDF chart rasters.
raw = source(
    6281610,
    "PMC6281610.1.pdf",
    "b074fc873308b3acf6d51af9247910ac0fba21b21e7a782f847a440a814d1f96",
)
doc = pdf.open(stream=raw, filetype="pdf")


def pval(diff, a, b, n):
    return 2 * t.sf(abs(diff) * np.sqrt(n / (a * a + b * b)), 2 * n - 2)


for ref, base, bars, caps in [
    (404, 281, [73, 232, 216], [57, 179, 188]),
    (403, 439, [165, 386, 337], [77, 357, 233]),
]:
    assert ref in [q[0] for q in doc[8].get_images()]
    pix = pdf.Pixmap(pdf.csRGB, pdf.Pixmap(doc, ref))
    im = (
        np.frombuffer(pix.samples, np.uint8)
        .reshape(pix.height, pix.width, 3)
        .mean(axis=2)
    )
    for xx, yy, cc in zip(
        ([51, 152, 254] if ref == 404 else [56, 163, 270]), bars, caps
    ):
        print(
            "chart",
            ref,
            "bar/cap pixel contrast",
            yy,
            cc,
            im[yy - 2 : yy + 3, xx - 16 : xx - 9].min(),
            im[cc - 2 : cc + 3, xx - 2 : xx + 3].min(),
        )
    for k in [1, 2]:
        a, b = bars[0] - caps[0], bars[k] - caps[k]
        diff = bars[k] - bars[0]
        for n in (3, 9):
            # Conservative bounds for independent +/-2 px uncertainty at each endpoint
            print(
                ref,
                k,
                n,
                pval(diff, a, b, n),
                pval(diff + 4, a - 4, b - 4, n),
                pval(diff - 4, a + 4, b + 4, n),
            )
        # Synthetic relative readings, with sample means and SDs in plot pixels.
        if ref == 403 and k == 2:
            z = np.arange(9, dtype=float) ** 3
            z = (z - z.mean()) / z.std(ddof=1)
            arms = np.array([base - bars[0] + a * z, base - bars[k] + b * z])
            assert arms.min() > 0
            for grouping in [
                [[0, 1, 2], [3, 4, 5], [6, 7, 8]],
                [[0, 4, 8], [1, 5, 7], [2, 3, 6]],
            ]:
                units = arms[:, grouping].mean(axis=2)
                print(
                    "synthetic",
                    grouping,
                    units.round(2),
                    pval(diff, *units.std(axis=1, ddof=1), 3),
                )
