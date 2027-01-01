"""Cross-tabulation and sharp overlap bounds for early Bacho Kiro stone."""

from pathlib import Path
import hashlib, struct, sys, zipfile

L = ("11", "12", "13", "16")
N = ("33",)
IUP = ("H", "H/I", "I", "I/J", "J")


def check(path, sha):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == sha


def geology(path):
    check(path, "023fa5770695c91fb5514d3f470c37fd578bdf7ee019a6d6f42d698bbf6f4926")
    # Read left-hand table of EMR_EXTTEXTOUTW text runs by row coordinate.
    with zipfile.ZipFile(path) as archive:
        raw = archive.read("word/media/image1.emf")
    rows = {}
    offset = 0
    while offset < len(raw):
        kind, size = struct.unpack_from("<II", raw, offset)
        assert 8 <= size <= len(raw) - offset
        if kind == 84:
            x, y, n, k = struct.unpack_from("<iiII", raw, offset + 36)
            if x < 800 and y > 3:
                rows.setdefault(y, []).append(
                    (x, raw[offset + k : offset + k + 2 * n].decode("utf-16le"))
                )
        offset += size
    groups = {}
    for y, row in sorted(rows.items()):
        (x, name), (_, count) = sorted(row)
        if x == 6:
            key = name.split()[-1] if name.startswith(("Group ", "Grup ")) else name
            groups[key] = {"total": int(count)}
        else:
            assert name not in groups[key]
            groups[key][name] = int(count)
    return groups


def matrix(lines, prefix):
    i = next(
        i for i, s in enumerate(lines) if s.startswith(prefix + "\t") and "Total" in s
    )
    cols = lines[i].strip().split("\t")[1:-1]
    result = {}
    for line in lines[i + 2 :]:
        key, *cells = line.strip().split("\t")
        key = (
            key.removeprefix("Group ")
            .replace("Metarhyo-lith", "Metarhyolith")
            .replace("Indeter-minate", "Indeterminate")
        )
        row = dict(zip(cols, [int(v.strip() or 0) for v in cells[:-1]], strict=True))
        assert sum(row.values()) == 2 * row["Total"]
        if key == "Total":
            assert all(sum(r[c] for r in result.values()) == row[c] for c in cols)
            return result, row
        assert key not in result
        result[key] = row
    raise ValueError(prefix)


def read(root):
    path = root / "flint60"
    check(path, "b724a7a589b08cc79da57cd9c3a74eddb71ed396463268ce631dd7cfd42d4ed2")
    lines = path.read_text().splitlines()
    i = next(i for i, s in enumerate(lines) if s.startswith("\tIUP Layers\t"))
    plotted = [list(map(int, s.split("\t")[2:6])) for s in lines[i + 1 : i + 11]]
    assert all(a + b == c for a, b, c, _ in plotted)
    return (
        plotted,
        matrix(lines, "Layers"),
        matrix(lines, "Blank type"),
        geology(root / "flint60.docx"),
    )


def overlap(total, first, second):
    return max(0, first + second - total), min(first, second)


def run(data):
    plotted, (m, t), (tools, u), geo = data
    cols = [c for c in t if c.removeprefix("N1-") in IUP]
    early = {key: sum(row[c] for c in cols) for key, row in m.items()}
    assert tools.keys() <= m.keys()
    diff = {
        k: v - tools.get(k, {}).get("Total", 0)
        for k, v in early.items()
        if v != tools.get(k, {}).get("Total", 0)
    }
    print("T1 analysed, unanalysed, plotted, sieved", *[sum(x) for x in zip(*plotted)])
    print("T4 whole, T4 IUP, T5 IUP", t["Total"], sum(early.values()), u["Total"])
    print("T4 minus T5", diff)
    for keys in [
        L,
        L + ("Aptian (Lower Cretaceous)",),
        ("22", "23", "24"),
        N,
        ("33", "34", "35"),
        ("37", "61"),
    ]:
        print(
            *keys,
            "all, early",
            sum(m[k]["Total"] for k in keys),
            sum(early[k] for k in keys),
        )
    print("layer L N total")
    for c in cols:
        print(c, sum(m[k][c] for k in L), m["33"][c], t[c])
    print("category L N total")
    for c in u:
        print(c, sum(tools[k][c] for k in L), tools["33"][c], u[c])
    print("group all IUP primary+subprimary lower upper")
    bounds = []
    for k in L + N:
        g = geo[k]
        total = g["total"]
        assert total == m[k]["Total"] and sum(g.values()) == 2 * total
        a = g.get("Primary", 0) + g.get("Subprimary", 0)
        limits = overlap(total, early[k], a)
        bounds.append(limits)
        print(k, total, early[k], a, *limits)
    print("sum of group bounds", *[sum(v) for v in zip(*bounds)])
    n = sum(early[k] for k in L + N)
    print("two regions, fractions and additional pieces for majority")
    for d in [
        u["Total"],
        sum(early.values()),
        sum(v[0] for v in plotted),
        sum(v[2] for v in plotted),
    ]:
        print(n, d, round(n / d, 5), max(0, d // 2 + 1 - n))


if __name__ == "__main__":
    run(read(Path(sys.argv[1])))
