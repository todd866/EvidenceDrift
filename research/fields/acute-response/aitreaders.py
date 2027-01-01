"""Local aggregate check. Arguments: AITIC.xlsx, PMC13099413.1.xml.
Uses openpyxl 3.1.5. Never saves the input or individual rows.
"""
from collections import Counter
from hashlib import sha256
from math import comb
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET

from openpyxl import load_workbook

book, paper = map(Path, argv[1:])
assert sha256(book.read_bytes()).hexdigest() == '88ba26bd51620f7ad80ef3b260cdbe58821d2229bb4d410984b5a666d7d395c6'
assert sha256(paper.read_bytes()).hexdigest() == '6c3977dc2259427bd4d1e3d233b3e29434ec04d03df7f9650239d99783824b8c'
section = ET.parse(paper).find(".//sec[@id='Sec7']")
text = ' '.join(''.join(section.itertext()).split())
assert '34 of 54 (63%)' in text and '23 of 24 (96%)' in text

# Rebuild decisions without either strategy's derived recall or cancer flags.
wb = load_workbook(book, read_only=True, data_only=True)
rows = wb['Hoja1'].values
header = next(rows)
matrix, slots, missed, counts = Counter(), Counter(), Counter(), Counter()
for values in rows:
    r = dict(zip(header, values))
    mode = r['Modality']
    assert mode in ('DM', 'DBT')
    case = r['Invasiveness'] is not None
    assert r['Invasiveness'] in (None, 'Invasive Carcinoma', 'In-situ Carcinoma')
    high = int(r['Score']) >= 8
    readings = [r['Reading'+str(j)] for j in range(1, 5)]
    assert all(x in ('Normal','Recall') for x in readings[:2])
    assert all(x in ('Normal','Recall') if high else x == 'NULL' for x in readings[2:])
    a, b, c, d = [int(x == 'Recall') for x in readings]
    std, ai = a+b, c+d
    if case:
        matrix[std, ai] += 1
        if not std:
            slots[c, d] += 1
    if r['Global recall'] == 'No' and (std or ai):
        assert not case
        missed[high, bool(std), bool(ai)] += 1
    for label, recall in [('standard',std), ('gated',std if high else 0),
                          ('assisted',ai), ('first',c), ('second',d)]:
        if recall:
            counts[mode,label,'recalls'] += 1
            counts[mode,label,'cancers'] += case
wb.close()

assert matrix == {(0,1):37,(0,2):17,(1,0):23,(1,1):22,(1,2):29,
                  (2,0):1,(2,1):8,(2,2):115}
assert slots == {(1,0):18,(0,1):19,(1,1):17}
assert missed == {(False,True,False):38,(True,True,False):26,
                  (True,False,True):3,(True,True,True):1}
print('Standard by assisted recalls among cancers')
for i in range(3):
    print([matrix[i,j] for j in range(3)])
for label, expected in [
    ('standard',(844,86,657,112)), ('gated',(546,84,436,103)),
    ('assisted',(1082,115,641,113)), ('first',(677,93,405,97)),
    ('second',(711,100,447,99))]:
    result = tuple(counts[m,label,t] for m in ('DM','DBT') for t in ('recalls','cancers'))
    assert result == expected
    print(label, result)
dual = sum(matrix[i,2] for i in range(3))
single = sum(matrix[i,1] for i in range(3))
assert (dual, single) == (161,67)
print('One fair slot expected detections', dual+single/2)
print('Independent fair slots probability of at least 198',
      sum(comb(single,k) for k in range(198-dual,single+1))/2**single)
