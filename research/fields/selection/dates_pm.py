"""PM+ review. Inputs in order: OSF workbook, Acarturk, de Graaff, Knefel XML, Khan PDF."""
import datetime
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from xml.etree import ElementTree as ET

import openpyxl

hashes = [
    "9f80f58ed472ae22b79172bfe50e6c3afb1196089fbd56fda0d32450bbbc56ab",
    "19f68ba9eef8cdba5dac59adb4bd6414c7b49290d026b0b489f5ade88a14ce43",
    "21aaa823ffaff3ba5f8e9dcdcb4c5f9476bc18e94e911d21cad0285aa3c8ad6d",
    "424b6200425927c577433e9100b51c21fc07d8d0d480ad1834f4648f3154dad6",
    "16600b3dd8e43573869eaa993d996fba098ac99e6847e8dd5d972738f2e9ee52",
]
paths = list(map(Path, sys.argv[1:]))
for p, digest in zip(paths, hashes, strict=True):
    if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        raise ValueError(p)
book, ac, dg, kn, kh = paths
sheet = openpyxl.load_workbook(book, data_only=True).active
dates = {c.coordinate: c for row in sheet.iter_rows(min_row=11) for c in row
         if isinstance(c.value, datetime.datetime)}

def number(c):
    if c.coordinate not in dates:
        return float(c.value)
    width = {r"d\.m": 1, r"dd\.mm": 2}[c.number_format]
    return float(f"{c.value.day}.{c.value.month:0{width}d}")

def table(path, ident):
    t = ET.parse(path).find(f".//table-wrap[@id='{ident}']")
    return [[''.join(c.itertext()) for c in r] for r in t.iter('tr')]

a, d, k = table(ac, 'Tab2'), table(dg, 'tab02'), table(kn, 'T0003')
source = {}
for addr, t, row, col, component in [
    ('DE12', a, 7, 1, 0), ('DL12', a, 5, 3, 0), ('CX13', a, 8, 2, 0),
    ('DT70', d, 13, 2, 1), ('CY71', d, 14, 2, 1), ('DB71', d, 15, 1, 1),
    ('DM71', d, 14, 3, 1), ('DS72', d, 19, 2, 0),
    ('DB145', k, 18, 3, 1), ('DL145', k, 19, 2, 0),
]:
    source[addr] = float(re.findall(r'\d+\.?\d*', t[row][col])[component])
pdf = subprocess.check_output(['pdftotext', '-layout', str(kh), '-'], text=True)
for prefix, left, right in [('Baseline', None, 'DL139'),
                            ('One week post intervention', 'DA139', None),
                            ('One week post intervention', 'DA142', 'DO142'),
                            ('One week post intervention', None, 'DO143')]:
    sd = {('DA139', None): '5.13', ('DA142', 'DO142'): '6.45',
          (None, 'DO143'): '15.59', (None, 'DL139'): '4.38'}[left, right]
    line, = [l for l in pdf.splitlines() if prefix in l and f'({sd})' in l]
    means = re.findall(r'(\d+\.\d+)\s+\(', line)
    for addr, value in zip([left, right], means[:2], strict=True):
        if addr:
            source[addr] = float(value)
assert len(dates) == 95 and len(source) == 15
for addr, val in source.items():
    assert number(dates[addr]) == val, addr
remaining = [addr for addr, c in dates.items()
             if addr not in source and sheet[f'A{c.row}'].value != 'Bryant 2017']
assert len(remaining) == 67
assert all(sheet[f'A{dates[x].row}'].value == 'Zhang 2020' for x in remaining)
print("Matched", source)
print("Wrong if unpadded", [x for x in source if float(dates[x].value.strftime('%d.%m').replace('.0', '.')) != source[x]])
for row in range(213, 219):
    assert 'Schedule-12' in sheet.cell(row, 99).value
means = [[number(sheet.cell(row, col)) for col in (102, 105, 116, 119)]
         for row in range(213, 219)]
print('Domain means', means)
assert sum(x > 10 for r in means for x in r) == 16
