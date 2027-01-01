"""FAST-Forward published aggregates. Requires PyMuPDF. Only synthetic overlaps."""

from urllib.request import urlopen
from hashlib import sha256
from pathlib import Path
from math import sqrt
import pymupdf, re


def source(name, url, digest):
    path = Path(name)
    data = path.read_bytes() if path.exists() else urlopen(url, timeout=60).read()
    assert sha256(data).hexdigest() == digest
    return pymupdf.open(stream=data, filetype="pdf")


main = source(
    "tenmain.pdf",
    "https://repository.icr.ac.uk/bitstreams/40d62e6a-a456-4083-8b20-f96f1f959385/download",
    "34b9825fb392bb04804236de2d9390bbe3f21ab2cd89cc22a59bfdaaef3f2642",
)
old = source(
    "ten.pdf",
    "https://repository.icr.ac.uk/bitstreams/7abf3c6b-87fc-416b-874f-4a672f3c1070/download",
    "7ea3fd9c28e9829d041c02912d7b18920ae50a9fa6031a7b7531bd6dfb063536",
)
new = source(
    "ffaug.pdf",
    "https://ars.els-cdn.com/content/image/1-s2.0-S1470204526000768-mmc1.pdf",
    "a8c86dde7eddc3df7e7274af1a80fb3645802293c24df635d7175ebe9c7887b8",
)


def text(doc, i):
    return " ".join(doc[i - 1].get_text().split())


assert "Aug 24, 2026" in text(new, 1)
for i in [36, 37, 38]:
    assert text(old, i) == text(new, i)
    assert old[i - 1].get_pixmap().samples == new[i - 1].get_pixmap().samples
assert "P-value = test for overall effect" in text(new, 37)
for pdf, shift in [(old, 10), (new, 0)]:
    body = text(pdf, 26).split("(BIS)2 Median (IQR)")[1].split("Missing")[0]
    assert [int(x) - shift for x in re.findall(r"\d+", body)] == [
        2,
        0,
        7,
        3,
        0,
        7,
        2,
        0,
        7,
        0,
        30,
        0,
        30,
        0,
        30,
    ]
    assert "4/107" in text(pdf, 38)
assert "including three ipsilateral breast recurrence events" in text(main, 10)
s = " ".join(text(main, i) for i in (9, 10)).replace("·", ".").replace("–", "-")
parts = s.split("Response category")[1:]
assert len(parts) == 8
arms = [572, 601, 575]
counts = [[] for _ in arms]
bad = []
for i, part in enumerate(parts, 1):
    before, after = part.split("Estimated absolute difference", 1)
    cells = re.findall(r"(\d+)/(\d+) \(\s*(\d+\.\d+)%\)", before)
    assert len(cells) == 15
    for j, N in enumerate(arms):
        r = cells[j::3]
        assert len(set(n for a, n, p in r)) == 1
        n = int(r[0][1])
        v = [int(a) for a, _, _ in r]
        assert sum(v[:4]) == n <= N and sum(v[2:4]) == v[-1]
        for a, _, pc in r:
            if abs(100 * int(a) / n - float(pc)) > 0.050001:
                print("percent", i, j, a, n, pc)
        counts[j].append((v[-1], n))
    estimates = re.findall(r"(-?\d+\.\d+)% \((-?\d+\.\d+) to (-?\d+\.\d+)\)", after)
    assert len(estimates) == 2
    for j, (m, l, h) in enumerate(estimates, 1):
        a, n = counts[0][-1]
        b, k = counts[j][-1]
        x, y = a / n, b / k
        d = 100 * (y - x)
        w = 196 * sqrt(x * (1 - x) / n + y * (1 - y) / k)
        if not float(l) <= float(m) <= float(h):
            bad.append((i, j))
        if abs(d - float(m)) > 0.05 or (i, j) in bad:
            print("contrast", i, j, m, l, h, d, d - w, d + w)
assert bad == [(2, 1)]
for N, c in zip(arms, counts):
    sizes = [v for v, n in c]
    total = sum(sizes)

    # If h people have >=2 reports, at most N-h singletons remain.
    def capacity(h):
        return N - h + sum(min(h, x) for x in sizes)

    low = next(h for h in range(N + 1) if capacity(h) >= total)
    high = min(N, total // 2, total - max(sizes))
    for h in (low, high):
        loads = [0] * N
        for size in sizes:
            for j in sorted(range(h), key=loads.__getitem__)[:size]:
                loads[j] += 1
            for j in sorted(range(h, N), key=loads.__getitem__)[: max(0, size - h)]:
                loads[j] += 1
        assert sum(loads) == total and sum(z >= 2 for z in loads) == h
    print("forms, reports, at least two", N, total, low, high)
cam = source(
    "cam10.pdf",
    "https://api.repository.cam.ac.uk/server/api/core/bitstreams/89473fc1-e7ab-4c76-8095-2f14b6382001/content",
    "505481c087fc8ddcb2ead5bb42839b6c0e218bc0de23c769504f575146d09b33",
)
for pdf in [cam, main]:
    assert "7·5% (1·9 to 1·3)" in text(pdf, 9)
for j in (1, 2):
    assert all(a * m < b * n for (a, n), (b, m) in zip(counts[0], counts[j]))
