"""Enumerate affirmative report histories in PMC4445136 Table 4. Python 3.10+."""
import sys
import xml.etree.ElementTree as ET

counts = [(40, 44, 77, 97), (18, 27, 42, 54), (21, 16, 34, 42)]
if len(sys.argv) == 2:
    table = ET.parse(sys.argv[1]).findall('.//table-wrap')[3]
    rows = [[(''.join(c.itertext())).strip() for c in tr] for tr in table.findall('.//tr')
            if 'psychiatrist' in ''.join(tr.itertext()).lower()]
    assert len(rows) == 2
    assert [tuple(int(s.split()[0]) for s in rows[i][j::3])
            for i, j in [(0, 1), (1, 1), (1, 2)]] == counts

def histories(x, y, z, u):
    for abc in range(min(x, y, z) + 1):
        for ab in range(min(x, y) - abc + 1):
            for ac in range(x - abc - ab + 1):
                bc = x + y + z - u - 2 * abc - ab - ac
                a, b, c = x-ab-ac-abc, y-ab-bc-abc, z-ac-bc-abc
                if min(a, b, c, bc) >= 0:
                    assert a+b+c+ab+ac+bc+abc == u
                    yield ab+ac+bc+abc, ac+bc+abc

def bounds(row):
    values = list(histories(*row))
    result = [(min(col), max(col)) for col in zip(*values)]
    print(row, len(values), 'histories of counts, repeat and late+earlier', result)
    return result

assert not list(histories(2, 1, 1, 1))
assert [bounds(row) for row in counts] == [
    [(32, 64), (24, 64)], [(17, 33), (15, 33)], [(15, 29), (13, 29)]]
residual = tuple(t-d-n for t, d, n in zip(*counts))
assert list(histories(*residual)) == [(1, 1)]
