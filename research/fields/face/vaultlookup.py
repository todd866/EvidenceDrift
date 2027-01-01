"""Look up selected markers in 15 harmonised vault scans. Aggregate data only."""

import gzip
import struct
import subprocess
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import sys
import re
from pyliftover import LiftOver
from phasecheck import lines
from orbitvault import read, passed, EYE, VAULT

BASE = "https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90270001-GCST90271000"


def linear(blob):
    raw = gzip.decompress(blob)
    assert raw[:4] == b"TBI\x01"
    nr, fmt, c, b, e, meta, skip, size = struct.unpack_from("<8i", raw, 4)
    assert (c, b) == (1, 2)
    names = raw[36 : 36 + size].rstrip(b"\0").decode().split("\0")
    assert len(names) == nr
    off = 36 + size
    out = {}
    for name in names:
        (n,) = struct.unpack_from("<i", raw, off)
        off += 4
        for _ in range(n):
            _, k = struct.unpack_from("<Ii", raw, off)
            off += 8 + 16 * k
        (n,) = struct.unpack_from("<i", raw, off)
        out[name] = struct.unpack_from(f"<{n}Q", raw, off + 4)
        off += 4 + 8 * n
    return out


def targets(root):
    a, b, _ = read(root)
    assert (
        sha256((root / "chain.gz").read_bytes()).hexdigest()
        == "3830230bea2d5850e61b088edb25ec667eeb08df555a53ec3ac25c2a3542302d"
    )
    lift = LiftOver(str(root / "chain.gz"))
    out = {}
    for x, y in zip(a, b):
        if (x[11] in (EYE, VAULT) and passed(y, False)) or x[2] == "rs11757185":
            c = str(x[0])
            ((cc, pos, strand, _),) = lift.convert_coordinate("chr" + c, x[1] - 1)
            assert cc == "chr" + c and strand == "+"
            out[x[2]] = (c, pos + 1, set(x[7:9]), y[17])
    assert len(out) == 4
    return out


def get(root, url, start=None):
    cmd = [
        "curl",
        "-qfsL",
        "--max-time",
        "60",
        "--retry-all-errors",
        "--retry-delay",
        "1",
        "--retry",
        "20",
        "--max-filesize",
        "3000000",
    ]
    key = url.split("/")[-1]
    if start is not None:
        cmd += ["-r", f"{start}-{start + 131071}"]
        key += f".{start}"
    path = root / key
    if not path.exists():
        path.write_bytes(subprocess.check_output(cmd + [url]))
    return path.read_bytes()


def lookup(root, markers, num):
    study = "GCST" + str(90270326 + num)
    url = f"{BASE}/{study}/harmonised/{study}.h.tsv.gz"
    meta = get(root, url + "-meta.yaml").decode()
    segment = int(re.search(r"\(segment (\d+)\)", meta)[1])
    assert "GRCh38" in meta and "1-based" in meta
    assert sorted(map(int, re.findall("sample_size: (\\d+)", meta))) == [2574, 4198]
    table = linear(get(root, url + ".tbi"))
    header = next(lines(get(root, url, 0))).decode().strip().split("\t")
    assert header[:4] == [
        "chromosome",
        "base_pair_location",
        "effect_allele",
        "other_allele",
    ] and header[7:10] == ["p_value", "rsid", "rs_id"]
    results = {}
    for rs, (c, pos, alleles, _) in markers.items():
        addr = table[c][(pos - 1) // 16384]
        for row in lines(get(root, url, addr >> 16), addr % 65536):
            fields = row.decode().strip().split("\t")
            if fields[0] == c and int(fields[1]) == pos and rs in fields[8:10]:
                assert set(fields[2:4]) == alleles
                results[rs] = float(fields[7])
                break
        assert rs in results, (study, segment, rs)
    return segment, study, results


def audit(root):
    import pymupdf
    from math import log10

    meta = (root / "main.yaml").read_text()
    assert (
        "GCST90270327.tsv.gz" in meta and "local genomic AFR and EUR ancestry" in meta
    )
    assert sorted(map(int, re.findall(r"sample_size: (\d+)", meta))) == [2574, 4198]
    assert (
        sha256((root / "global.gz").read_bytes()).hexdigest()
        == "2644711b2e8e2de90abf72a303a59ff9c1dcf6fe9f3b2583661ee7adb904c31e"
    )
    path = root / "vault.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "78745abf34783c896d58558d364ba5557576a974270f0e9031fb6f649592a349"
    )
    with pymupdf.open(path) as book:
        t = " ".join(book[8].get_text().split())
    published = re.findall(
        r"(rs\d+) (\d+) (\d+) [ACGT] [ACGT] \S+ \d+ (\d+) (\S+) \S+ (?:TRUE|FALSE)", t
    )
    controls = {rs: float(z) for rs, _, _, s, z in published if s == "1"}
    assert len(published) == 30 and len(controls) == 13
    _, b, _ = read(root)
    tests = {row[13]: (row[17], row[15]) for row in b if row[13]}
    assert len(tests) == sum(row[13] is not None for row in b) == 2527
    want = {r.encode() for r in tests.keys() | controls.keys()}
    matches = {}
    with gzip.open(root / "global.gz", "rb") as f:
        assert next(f).strip().endswith(b"p_value\trs_id")
        for line in f:
            rs = line.rstrip().rsplit(b"\t", 1)[-1]
            if rs in want:
                key = rs.decode()
                assert key not in matches, key
                matches[key] = float(line.split(b"\t")[7])
    print(
        "segment 1 controls within .0051 log units",
        sum(abs(-log10(matches[k]) - v) < 0.0051 for k, v in controls.items()),
        "of",
        len(controls),
    )
    for direct in (True, False):
        ids = {k for k, (p, d) in tests.items() if d == direct}
        errors = [
            abs(matches[k] - tests[k][0]) / tests[k][0]
            for k in sorted(ids & matches.keys())
        ]
        print(
            "direct, tested, located, agree within relative 1e-12, max relative discrepancy",
            direct,
            len(ids),
            len(errors),
            sum(x < 1e-12 for x in errors),
            f"{max(errors):.3g}",
        )
        assert len(ids) == len(errors) and max(errors) < 1e-12
        print("missing", sorted(ids - matches.keys())[:5])


def run(root):
    audit(root)
    markers = targets(root)
    with ThreadPoolExecutor(3) as pool:
        rows = sorted(pool.map(lambda n: lookup(root, markers, n), range(1, 16)))
    assert [s for s, _, _ in rows] == list(range(1, 16))
    print("segment accession", *markers)
    for s, study, results in rows:
        print(s, study, *[f"{results[rs]:.9g}" for rs in markers])
    for rs, (c, pos, _, p) in markers.items():
        data = [r[rs] for _, _, r in rows]
        assert abs(data[0] - p) < p * 1e-12
        print(
            rs,
            c,
            pos,
            "workbook global",
            f"{p:.9g}",
            "minimum segment",
            1 + data.index(min(data)),
            "below .05/60",
            [j for j, v in enumerate(data, 1) if v < 0.05 / 60],
            "below .05/(2527*15)",
            [j for j, v in enumerate(data, 1) if v < 0.05 / (2527 * 15)],
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
