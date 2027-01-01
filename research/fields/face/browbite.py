"""Contrasts of published model outputs and separate physical validation means."""

import hashlib
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from statistics import median

PINS = {
    "led": "529d7eeaa26e283cce4644274ad73a972d3e4a399089adaac25c07b254c9b507",
    "s3": "d4e94ecc33bb0139ee600d0996435532ce478e5bbaa6e9d5051d0a9055e7ef1e",
    "s4": "9c05a1a5f42d90186b31ab2a26b01bc86bac4cf015b39026b175da775fe8d728",
}


def models(f):
    with zipfile.ZipFile(f) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    rows = [
        ["".join(c.itertext()).strip() for c in r.findall("{*}tc")]
        for r in root.findall(".//{*}tr")
    ]
    assert len(rows) == 99 and "von Mises" in rows[0][6]
    data = {}
    for i, row in enumerate(rows[1:]):
        site = i // 7 + 1
        assert row[0] == (str(site) if i % 7 == 0 else "")
        x = data.setdefault(row[1], [])
        assert len(x) == site - 1
        x.append((int(row[2]), -int(row[3]), int(row[6])))
    assert len(data) == 7 and all(len(x) == 14 for x in data.values())
    return data


def validation(f):
    table = list(ET.parse(f).iter("table-wrap"))[5]
    assert "Table 6" in "".join(table.itertext())
    rows = [["".join(c.itertext()) for c in r] for r in table.findall(".//tr")][1:]
    assert len(rows) == 42
    pairs = []
    for j in range(14):
        a, b, _ = rows[3 * j : 3 * j + 3]
        assert a[:2] == [str(j + 1), "In vitro"] and b[0] == "In silico"
        pairs.append(
            tuple(
                (float(r[-2].split()[0]), -float(r[-1].split()[0].replace("−", "-")))
                for r in (a, b)
            )
        )
    return list(zip(*pairs))


def compare(values):
    top = max(values[:3])
    bar = min(values[3:5])
    assert min(top, bar) > 0
    return top / bar, top / median(values[3:]), sum(v > top for v in values[3:])


def run(folder):
    for name, pin in PINS.items():
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == pin
    prem, mol = [models(folder / k) for k in ("s3", "s4")]
    assert prem.keys() == mol.keys()
    print(
        "metric bite maxBrow/minBar [min median max], maxBrow/medianOther [median max], sitesAboveMax [min max]"
    )
    for m, label in enumerate(["tension", "compression", "vonMises"]):
        for bite, data in [("P3", prem), ("M2", mol)]:
            v = [[r[m] for r in skull] for skull in data.values()]
            a, b, c = zip(*(compare(x) for x in v))
            print(
                label,
                bite,
                *(f"{x:.4f}" for x in (min(a), median(a), max(a), median(b), max(b))),
                min(c),
                max(c),
            )
            if m == 2:
                print(
                    "sites exceeding all three brow values in all seven",
                    *[j + 1 for j in range(3, 14) if all(x[j] > max(x[:3]) for x in v)],
                )
                print("brow all below all other sites", sum(t == 11 for t in c))
    for j in range(5):
        ratios = [mol[k][j][2] / prem[k][j][2] for k in prem]
        print(
            "site",
            j + 1,
            "M2/P3 vonMises",
            *(f"{x:.4f}" for x in (min(ratios), median(ratios), max(ratios))),
        )
    for label, keys in [("all", list(prem)), ("noDistraction", ["TIGA", "WAFR"])]:
        for brow, bar in [(1, 3), (2, 4)]:
            v = [
                (mol[k][brow][2] * prem[k][bar][2])
                / (prem[k][brow][2] * mol[k][bar][2])
                for k in keys
            ]
            print(
                label,
                "site",
                brow + 1,
                "relative to",
                bar + 1,
                "M2/P3",
                *(f"{x:.4f}" for x in (min(v), median(v), max(v))),
                "up",
                sum(x > 1 for x in v),
            )
        for kind, data in [("P3", prem), ("M2", mol)]:
            values = [[r[2] for r in data[k]] for k in keys]
            margin = min(min(x[3:5]) - max(x[:3]) for x in values)
            print(label, kind, "smallest bar minus brow gap", margin)
    obs, sim = validation(folder / "led")
    for m, label in enumerate(["tension", "compression"]):
        for source, skull in [("bench", obs), ("matchedModel", sim)]:
            v = [r[m] for r in skull]
            a, b, c = compare(v)
            print(
                source,
                label,
                f"{a:.4f} {b:.4f}",
                c,
                "working/balancing pairs",
                f"{v[1] / v[3]:.4f} {v[2] / v[4]:.4f}",
            )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
