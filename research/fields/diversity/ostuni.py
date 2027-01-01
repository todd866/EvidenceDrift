"""Cross-check dated deposition, without dating the manufacture of ornaments."""

from pathlib import Path
import re, sys, unicodedata
from hashlib import sha256
from statistics import mean, stdev
from collections import Counter
import pymupdf

ARCHIVE = "AADR_v62_1240K_EuropeAncientSouth.janno"
HASHES = {
    ARCHIVE: "27343a8ccc509c95bb7cc102bb76efd9da2add13a5ba79e961ea2f0413a79c05",
    "fus69.pdf": "d1ed2cffdf2f524f2bfe676d96862ea0b7ada487f9225aec19bd9112fd7d76d5",
    "cp70.pdf": "3159b319a8cda6f6fd2f8c728ecbc086200ee46fe218fa9a36a7db3be49e434d",
    "shell70.pdf": "33a8ce960cd2040b985e915ae555d070372929aedbdee49690ed81fdca933d78",
}


def page(path, i):
    with pymupdf.open(path) as doc:
        return " ".join(
            unicodedata.normalize("NFKC", doc[i - 1].get_text()).lower().split()
        )


def bp(a, b, offset=0):
    assert a > b > 0
    return b + offset, a + offset


def gap(older, younger):
    return older[0] - younger[1], older[1] - younger[0]


def windows(root):
    fu = page(root / "fus69.pdf", 10)
    cp = " ".join(page(root / "cp70.pdf", i) for i in [6, 7, 8])
    ba = page(root / "shell70.pdf", 2)
    assert "both ostuni1 and ostuni2" in fu and "cypraea lurida" in cp
    archive = [
        s.split("\t")
        for s in (root / ARCHIVE).read_text().splitlines()
        if s.startswith(("Ostuni1_d.AG\t", "Ostuni2_d.AG\t"))
    ]
    assert [r[11] for r in archive] == ["MAMS-11449", "MAMS-11450"]
    dates = {}
    dates["Fu"] = [
        bp(int(a.replace(",", "")), int(b.replace(",", "")))
        for a, b in re.findall(r"ostuni[12] at ([\d,]+)-([\d,]+) cal bp", fu)
    ]
    dates["AADR"] = [bp(-int(r[14]), -int(r[16]), 1950) for r in archive]
    dates["CP outer"] = [
        bp(int(a), int(b), 1950) for a, b in re.findall(r"calbc (\d{5})-(\d{5})\)", cp)
    ][::-1]
    outside = [
        bp(int(a), int(b), 1950) for a, b in re.findall(r"(\d+)-(\d+) cal\.? bc", ba)
    ]
    assert len(outside) == 3 and all(len(v) == 2 for v in dates.values())
    return dates, outside


def exterior(root):
    t = page(root / "shell70.pdf", 4)
    rows = re.findall(
        r"sma (\d+)/div coq ([\d,]+) (us\S+|sans contexte) tritia neritea (\w+)", t
    )
    assert len(rows) == len(set(r[0] for r in rows)) == 17
    return [(float(x.replace(",", ".")), unit, state) for _, x, unit, state in rows]


def report(root):
    for f, h in HASHES.items():
        assert sha256((root / f).read_bytes()).hexdigest() == h
    dates, (ba1, us9, top) = windows(root)
    print("BP young to old. Signed separations in years.")
    print("Baills-Coppola O1", ba1, "O1-US9", gap(ba1, us9))
    print("Outer shelter US9, US4A top", us9, top)
    for key, (one, two) in dates.items():
        print(
            key,
            "O1",
            one,
            "O2",
            two,
            "O2-O1",
            gap(two, one),
            "O1-US9",
            gap(one, us9),
            "O2-top",
            gap(two, top),
        )
    # Alternative descriptions of one burial. Keep different count scopes.
    b = page(root / "shell70.pdf", 10)
    c = page(root / "cp70.pdf", 7)
    assert all(s in b for s in ("700 coquilles", "20 tritia", "38 tritia", "3 tritia"))
    assert all(
        s in c for s in ("oltre seicento", "ventinove", "quattordici", "quarantuno")
    )
    print(
        "Baills-Coppola reported head, right, left, sum",
        700,
        20,
        38 + 3,
        700 + 20 + 38 + 3,
    )
    print(
        "Coppola-Pellegrino head >600, right forearm + wrist",
        29 + 14,
        "left approx",
        38 + 3,
    )
    # Fig 1B labels manually read. The left arrow is a sensitivity case.
    other = bp(26339, 25779, 1950)
    print("O1 (Baills) minus left lower label", gap(ba1, other))
    print("O1 (Baills) minus US4A top Fig 1B", gap(ba1, bp(9692, 9298, 1950)))
    rows = exterior(root)
    more = re.findall(
        r"sma (\d+)/di[vc] coq [\d,]+ (us\S+|sans contexte)",
        page(root / "shell70.pdf", 5),
    )
    assert len(more) == 17
    units = Counter(r[1] for r in rows + more)
    print("Tables 1 and 2 combined", dict(units))
    assert [units[u] for u in ["us9", "us6", "us6a", "us4a/base", "us4a/sommet"]] == [
        1,
        1,
        5,
        13,
        1,
    ]
    x = [v for v, _, _ in rows]
    print(
        "Exterior shell lengths n mean sd (sample), mm",
        len(x),
        round(mean(x), 3),
        round(stdev(x), 3),
    )
    for u in sorted(set(r[1] for r in rows)):
        print(u, dict(Counter(s for _, unit, s in rows if u == unit)))


if __name__ == "__main__":
    report(Path(sys.argv[1]))
