"""Audit printed molar joint constraints across two publications."""

import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal as D
from pathlib import Path

PINS = {
    "led": "529d7eeaa26e283cce4644274ad73a972d3e4a399089adaac25c07b254c9b507",
    "article": "2412ee046137c71377ccaf91a2acc5895af23537898d375f9cbd14a1926a9e34",
}
NAMES = ["GRGL", "BERG", "KSAN1", "KSAN2", "MALP", "TIGA", "WAFR"]


def rows(root, index):
    t = list(root.iter("table-wrap"))[index - 1]
    return [
        ["".join(c.itertext()).strip().replace("−", "-").replace(",", "") for c in r]
        for r in t.findall(".//tr")[2:]
    ]


def old(root):
    out = {}
    for index, group, codes in [
        (9, "human", [0, 5, 10, 15]),
        (11, "chimpanzee", [0, 20, 25, 30, 10, 15, 5]),
    ]:
        for row in rows(root, index):
            name = next(k for k in NAMES if row[0].startswith(k))
            cut = codes[int(row[0][len(name) :] or "0")]
            out.setdefault((group, name), []).append(
                (cut, *[D(row[j]) if row[j] else None for j in (1, 2, 4, 6, 8)])
            )
    return out


def recent(root):
    out = {}
    for row in rows(root, 1):
        if len(row) == 9:
            label = row.pop(0)
            match = re.match(r"Homo sapiens \((\w+)\)", label)
            name = match[1] if match else label
        if name not in NAMES + ["Homo habilis"]:
            continue
        group, kind = row[0].split("—")
        cut = (
            0
            if kind == "symmetrical"
            else dict(zip("cdefghi", [30, 45, 20, 5, 25, 15, 10]))[kind[-1]]
        )
        out.setdefault((group, name), []).append(
            (cut, *[D(row[j]) if row[j] != "—" else None for j in (1, 2, 4, 5, 7)])
        )
    return out


def threshold(a, b):
    # Percentage cut, retained bite fraction, bite per original muscle force.
    if a[-1] >= 0:
        return D(0), D(1), a[-2] / a[1]
    assert b[0] > 0 and b[-1] > a[-1]
    f = -a[-1] / (b[-1] - a[-1])
    bite = a[-2] + f * (b[-2] - a[-2])
    return f * b[0], bite / a[-2], bite / a[1]


def audit(earlier, later):
    assert set(earlier) == {(g, n) for g in ("human", "chimpanzee") for n in NAMES}
    assert set(later) == set(earlier) | {
        (g, "Homo habilis") for g in ("human", "chimpanzee")
    }
    exact = joint = matched = 0
    residuals = []
    bite_errors = []
    for key, series in earlier.items():
        a, b = series[0], series[-1]
        pairs = [a] if len(series) == 1 else [a, b]
        for x, y in zip(pairs, later[key], strict=True):
            matched += 1
            if x[0] != y[0]:
                print(*key, "cut mismatch", x[0], y[0])
            for i in [1, 2, 4]:
                if x[i] is not None:
                    assert x[i] == y[i]
                    exact += 1
            for i in [3, 5]:
                if x[i] is not None:
                    if abs(x[i] - y[i]) > D("0.05"):
                        print(*key, "joint mismatch N", x[i], y[i])
                    else:
                        joint += 1
            implied = 200 * (1 - y[1] / later[key][0][1])
            if abs(implied - y[0]) > D("0.25"):
                print(*key, "printed and force-implied cut", y[0], f"{implied:.3f}")
        for mid in series[1:-1]:
            pred = a[-1] + (b[-1] - a[-1]) * mid[0] / b[0]
            bite_errors.append(abs(a[-2] + (b[-2] - a[-2]) * mid[0] / b[0] - mid[-2]))
            residuals.append(abs(pred - mid[-1]))
    print(
        "paired rows, equal muscle/bite forces, compatible joints",
        matched,
        exact,
        joint,
    )
    print(
        "intermediate reactions checked, max residual N",
        len(residuals),
        f"{max(residuals):.4f}",
    )
    print("max intermediate bite residual N", f"{max(bite_errors):.4f}")
    for group in ("human", "chimpanzee"):
        print(group, "zero cut %, bite retained %, bite per initial input %")
        for label, data in [("2016", earlier), ("2025", later)]:
            v = [threshold(data[group, n][0], data[group, n][-1]) for n in NAMES]
            print(
                label,
                "modern",
                *[
                    f"{min(col) * s:.2f}..{max(col) * s:.2f}"
                    for col, s in zip(zip(*v), (1, 100, 100))
                ],
            )
            print(label, "MALP", *[f"{x * s:.2f}" for x, s in zip(v[4], (1, 100, 100))])
        a, b = later[group, "Homo habilis"]
        print(
            "2025 fossil",
            *[f"{x * s:.2f}" for x, s in zip(threshold(a, b), (1, 100, 100))],
        )
        vals = [later[group, n][-1][-2] / later[group, n][0][1] for n in NAMES]
        print(
            "reported last bite per initial input modern max, fossil",
            f"{max(vals):.4f}",
            f"{b[-2] / a[1]:.4f}",
        )
        for label in ["MALP", "Homo habilis"]:
            x, y = later[group, label]
            cut = 200 * (x[1] - y[1]) / x[1]
            print(
                label, "force-implied zero cut", f"{threshold(x, (cut, *y[1:]))[0]:.2f}"
            )
        print(
            "fossil symmetric then adjusted bite/input",
            f"{a[-2] / a[1]:.4f}",
            f"{b[-2] / b[1]:.4f}",
        )


def run(folder):
    for name, pin in PINS.items():
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == pin
    audit(old(ET.parse(folder / "led")), recent(ET.parse(folder / "article")))


if __name__ == "__main__":
    run(Path(sys.argv[1]))
