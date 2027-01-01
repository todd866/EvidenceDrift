"""Audit Goyet contrasts and additivity on differently filtered sites."""

from pathlib import Path
import sys
from hashlib import sha256
from collections import Counter
import openpyxl
import numpy as np
from scipy.stats import spearmanr
from itertools import combinations


def rows(root, name, key, digest):
    path = root / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    data = list(book[key].values)
    book.close()
    return data


def yang(root):
    r = rows(
        root,
        "yang744.xlsx",
        "Sheet1",
        "72134ae21e78e9b60bd1ad88355074e457af535888de04139acacbf94105cd3a",
    )
    assert r[54][1:11:2] == ("Denisovan", "Altai", "Merged African^", "Mbuti", "Chimp")
    blocks = [r[i : i + 16] for i in [57, 74, 91]]
    names = [a[0] for a in blocks[0]]
    assert len(set(names)) == 16 and all([a[0] for a in b] == names for b in blocks)
    x = np.array([[a[1:12] for a in b] for b in blocks], float)
    d, z, n = x[:, :, 0:10:2], x[:, :, 1:10:2], x[:, :, 10]
    assert (n[0] > n[1:]).all()
    print("Yang S3B all / transversions / damage, n positive Z, >3, >=3 by outgroup")
    for k in range(3):
        print(
            k,
            *[(z[k] > q).sum(0).tolist() for q in [0, 3]],
            (z[k] >= 3).sum(0).tolist(),
        )
    print(
        "all three positive",
        (z.min(0) > 0).sum(0).tolist(),
        "all >3",
        (z.min(0) > 3).sum(0).tolist(),
    )
    print("Mbuti all >3", [name for name, a in zip(names, z[:, :, 3].T) if min(a) > 3])
    for name in ["Kostenki14", "Vestonice16", "UstIshim"]:
        i = names.index(name)
        print(
            name,
            "Mbuti D Z SNP",
            list(
                zip(
                    d[:, i, 3].tolist(),
                    z[:, i, 3].tolist(),
                    n[:, i].astype(int).tolist(),
                )
            ),
        )
    print("fraction of SNPs retained min median max")
    for f in n[1:] / n[0]:
        print(np.round(np.quantile(f, [0, 0.5, 1]), 4))
    return z


K = "Russia_Kostenki14"
G = "GoyetQ116-1"


def parse(r):
    assert r[0][4:6] == ("F4", "Z")
    data = {}
    for o, ref, p, q, f, z, ba, ab, n in r[1:]:
        assert o == "Mbuti.DG" and p in (K, G)
        key = (ref, p, q)
        entry = (int(round(f * 1e6)), z, n)
        if key in data:
            assert data[key] == entry
        data[key] = entry
    return data


def triangle(data, ref):
    direct = data[ref, K, G][0]
    common = sorted(
        {x for t, p, x in data if t == ref and p == K}
        & {x for t, p, x in data if t == ref and p == G}
    )
    out = {}
    for name in common:
        a, _, na = data[ref, K, name]
        b, _, nb = data[ref, G, name]
        out[name] = (a - b - direct, min(na, nb), a, b)
    return out


def posth(root):
    r = rows(
        root,
        "post744.xlsx",
        "P.Tianyuan_affinity",
        "9c2b24ecbc92af07d66c1e157c730482769bce28d29f03ab3d10e5cd8968f941",
    )
    meta = rows(
        root,
        "post69.xlsx",
        "G.entire_HG_dataset",
        "d962415de76cb80d373c2577db33deabb9d721042e1a1c9db56ff5943c2741f7",
    )
    for p in ["FRL", "GOY", "GoyetQ116_1"]:
        print(p, [(s[5], s[4]) for s in meta if s[1] == p])
    data = parse(r)
    print(
        "Posth 2P rows, unique, duplicate",
        len(r) - 1,
        len(data),
        [q[:4] for q, n in Counter(r[1:]).items() if n > 1],
    )
    for ref in ["China_Tianyuan", "BachoKiro_IUP"]:
        print(ref, "K-G direct", data[ref, K, G])
        for x in ["FRL", "GOY", "Czech_Vestonice", "Italy_Ostuni1", "PA12"]:
            print(x, "K-X G-X", data[ref, K, x], data[ref, G, x])
        print(
            "missing K-X",
            sorted(
                {x for t, p, x in data if t == ref and p == G}
                - {x for t, p, x in data if t == ref and p == K}
            ),
        )
        tr = triangle(data, ref)
        for low, high in [(0, 10**7), (0, 100000), (100000, 10**7)]:
            part = {x: v for x, v in tr.items() if low <= v[1] < high}
            diff, n, a, b = np.array(list(part.values())).T
            print(
                "min SNP stratum",
                low,
                high,
                "n, positive implied, abs gap min median max, Spearman |gap| vs n",
                len(diff),
                int(sum(a > b)),
                np.quantile(abs(diff), [0, 0.5, 1]),
                round(float(spearmanr(abs(diff), n).statistic), 3),
            )
            rev = [
                (i, j)
                for i, j in combinations(part, 2)
                if (part[i][2] - part[j][2]) * (part[i][3] - part[j][3]) < 0
            ]
            print("rank reversals", len(rev), "of", len(diff) * (len(diff) - 1) // 2)
        print("largest gaps", sorted(tr.items(), key=lambda a: -abs(a[1][0]))[:3])
        print("negative implied", [x for x, v in tr.items() if v[2] < v[3]])
    return data


def fu(root):
    import pymupdf

    path = root / "fus69.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "d1ed2cffdf2f524f2bfe676d96862ea0b7ada487f9225aec19bd9112fd7d76d5"
    )
    with pymupdf.open(path) as doc:
        for i in [58, 59]:
            s = " ".join(doc[i].get_text().split())
            assert "Karitiana Han Dai Onge UstIshim Oase1" in s
            for kind in ["Capture", "Shotgun"]:
                fields = (
                    s.split(kind + " data")[1].split("GoyetQ116-1 ")[1].split()[:16]
                )
                assert fields[6] == "NA"
                print(
                    "Fu page, panel, Goyet minus Kostenki Z Han Ust Oase",
                    i + 1,
                    kind,
                    *[-float(fields[j]) for j in [1, 4, 5]],
                )


def plot(z, data, path):
    import matplotlib.pyplot as plt

    fig, (ax, b) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
    for j in range(16):
        ax.plot(range(3), z[:, j, 3], color="#c6ccce", lw=1)
    for j, label, col in [(2, "Kostenki14", "#07766e"), (3, "Věstonice16", "#b64b2a")]:
        ax.plot(range(3), z[:, j, 3], color=col, lw=2, marker="o", label=label)
    ax.axhline(3, color="#484e51", ls=":", lw=1)
    ax.set(
        xticks=[0, 1, 2],
        xticklabels=["All sites", "Transversions", "Damage filter"],
        ylabel="Z score with Mbuti as outgroup",
        title="Goyet affinity with Tianyuan",
    )
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    for ref, label, col, marker in [
        ("China_Tianyuan", "Tianyuan", "#07766e", "o"),
        ("BachoKiro_IUP", "Early Bacho Kiro", "#b64b2a", "^"),
    ]:
        q, n, a, c = np.array(list(triangle(data, ref).values())).T
        b.scatter(n, abs(q) / 1000, s=24, c=col, marker=marker, label=label, alpha=0.83)
    b.set(
        xscale="log",
        yscale="log",
        xlabel="Smaller marker count in the two comparisons",
        ylabel="Absolute difference in f₄ × 1,000",
        title="Direct versus indirect estimates",
    )
    b.legend(frameon=False, fontsize=9, loc="lower right")
    for p in (ax, b):
        p.spines[["top", "right"]].set_visible(False)
    fig.savefig(path, dpi=130)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    fu(root)
    plot(yang(root), posth(root), sys.argv[2])
