"""Check two articles. Supply a directory with the pinned PMC XML files."""
from pathlib import Path
from hashlib import sha256
from sys import argv
from xml.etree import ElementTree as ET


def read(pmc, digest):
    data = (Path(argv[1]) / f'PMC{pmc}.xml').read_bytes()
    assert sha256(data).hexdigest() == digest
    return ET.fromstring(data)


def text(e):
    return ' '.join(''.join(e.itertext()).split())


def compatible(n, pct, scale=1):
    # pct in units of 1/scale percentage points, including rounding ties.
    return [x for x in range(n+1) if abs(200*scale*x - 2*pct*n) <= n]


pe = read(13084142, 'aa10829f9be415c81c542dd7077decdf4b1d77aadcfd17bfac692dff470a7101')
body = text(pe.find('body'))
for key in ('249/299', '237/265', '167/170', '389/394', '481/564',
            'malignant PE (91.2%)', 'combination achieved AUC 0.957',
            'positive predictive value 84.2%', 'negative predictive value 88.7%'):
    assert key in body, key
# Figure 5f transcribed by hand. Rows actual, columns predicted.
matrix = [[68, 2, 25], [3, 164, 3], [50, 0, 249]]
assert list(map(sum, matrix)) == [95, 170, 299]
assert sum(matrix[i][i] for i in range(3)) == 481
assert matrix[0][2] + matrix[1][2] == 265 - 237
assert compatible(170, 912, 10) == [155]
assert compatible(170, 982, 10) == [167]
assert compatible(394, 987, 10) == [389]
# Enumerate all joint counts of gated malignancies and marker positives.
pairs = {(gate, 167-both) for gate in range(29) for both in range(gate+1)
         if gate-both <= 3}
assert {k for _, k in pairs} == set(range(139, 168))
assert {k for g, k in pairs if g == 3} == {164, 165, 166, 167}
# A joint witness for 5f: three gated cancers and three gated benign
# patients positive on the marker. No marker positives in the 50 missed TBs.
assert (3, 164) in pairs and 3 <= 25 and 2 + 3 == 394-389
print('Integrated sensitivity', 164/170, 'specificity', 392/394)
print('ADA PPV, NPV', 249/(249+28), 237/(237+50))
assert 167*389*10000 > 9575*170*394
print('Panel minimum AUC if same score', 167*389/(170*394))
print('Binary rule AUC with half credit for ties', (167/170+389/394)/2)

dry = read(13632303, '96305e532f19b279be203eb028280d61f53d52aecb6e1cae45127150e80bc05c')
assert 'Positive = 31 (77.5%)Negative = 9 (22.5%)' in text(dry.find(".//table-wrap[@id='Tab2']"))
rows = [[text(c) for c in row] for row in dry.findall(".//table-wrap[@id='Tab3']//tr")]
assert ['SVM', '0.81 ± 0.07[CI 0.76, 0.83]p: 0.002', '100', '86', '94', '91', '0.06', '91'] in rows
assert not compatible(9, 86) and not compatible(40, 94)
assert 995*855 > 815*1000
print('No 86% of nine or 94% of forty under ordinary whole-percent rounding')
