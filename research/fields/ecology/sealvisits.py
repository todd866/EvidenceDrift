"""Reconcile printed counts, matching broad categories by row order."""
import hashlib
from pathlib import Path
import re
import sys
import pymupdf

PINS = {
    'p': 'b1d926c20338aa8992e7911ab985e966d2f5623da168c955567f3f8ec4fb78cb',
    'th': '7ea98495cf664f0ff80ba53a2919743f36334681ba96ab5861b37e792fe11615',
}
# Zero-based positions of the 19 thesis dental rows in the full list.
DENTAL = [2, 5, 6, 7, 11, 12, 13, 17, 19, 20, 23, 24, 25, 26, 27, 28, 29, 31, 41]


def pages(root, key):
    path = Path(root) / key
    if hashlib.sha256(path.read_bytes()).hexdigest() != PINS[key]:
        raise ValueError(key)
    with pymupdf.open(path) as doc:
        return {i: ' '.join(doc[i-1].get_text().split()) for i in
                ([6, 8, 11] if key == 'p' else [66, 67, 68, 72, 73, 74, 84])}


def limits(total, target, subset):
    return max(0, target + subset - total), min(target, subset)


def read(root):
    t, p = pages(root, 'th'), pages(root, 'p')
    body = ' '.join([t[66].split('NISP% Primate')[1], t[67], t[68].split('Total 1291')[0]])
    counts = list(map(int, re.findall(r' (\d+) \d+\.\d+\b', body)))
    teeth = []
    for page in [72, 73, 74]:
        block = t[page].split('Total 13')[0].split('TN Total')[-1].split('P a g e ')[-1]
        if page != 72:
            block = block.split(' ', 1)[1]
        for seq in re.findall(r' (\d+(?: \d+)*)\b', block):
            *parts, n = map(int, seq.split())
            assert sum(parts) == n
            teeth.append(n)
    journal = p[8].split('Total NISP/ MNI ')[1].split('Total NISP 352 847 1197')[0]
    rows = re.findall(r'(.*?) (\d+) (\d+) (\d+)/(?:\d+|-)', journal)
    assert len(rows) == len(counts) == 45 and len(teeth) == len(DENTAL)
    assert 'Carnivora 42 7 15 64' in t[84]
    assert 'Cape fur seal (n = 15)' in p[8] and 'Cape fur seal November–December' in p[11]
    assert 'upper 352 2298 2650' in p[6] and 'lower 847 13 480 14 327' in p[6]
    dental = dict(zip(DENTAL, teeth))
    for i, (name, u, l, n) in enumerate(rows):
        assert int(u) + int(l) == int(n)
        yield name.strip(), counts[i], dental.get(i, 0), int(u), int(l), int(n)


def main(root):
    data = list(read(root))
    print('thesis teeth upper lower paper paper-minus-predicted | paper category')
    for name, a, b, u, l, n in data:
        print(a, b, u, l, n, n-a+b, '|', name)
    print('Column sums', *map(sum, list(zip(*data))[1:]))
    print('Matches', sum(a-b == n for _, a, b, u, l, n in data))
    print('Matches with teeth', sum(b > 0 and a-b == n for _, a, b, u, l, n in data))
    print('Thesis unfused seals given carnivore counts', limits(71, 61, 15))
    print('Journal upper unfused seals', limits(55, 17, 15))


if __name__ == '__main__':
    main(sys.argv[1])
