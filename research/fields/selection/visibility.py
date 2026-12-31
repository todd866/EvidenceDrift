"""Extract Metapsy preprint supplement I1 and K1 from a pinned PDF."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys

p = Path(sys.argv[1])
if hashlib.sha256(p.read_bytes()).hexdigest() != '040fc6eb3e6ac340009fab5112012982ef84e0b3072a58171e9b91b0fc21a5f9':
    raise ValueError('Different guidance.pdf revision')
text = subprocess.check_output(['pdftotext', '-layout', str(p), '-'], text=True).replace('−', '-')
table = text.split('Table I1\n')[-1].split('Table I2\n')[0]
rows = [tuple(map(int, re.findall(r'(\d+) \(', line))) for line in table.splitlines()
        if line.startswith(('Domain 4 -', 'Domain 5 -'))]
print(rows)
measurement, all_d5, _, recent = rows
early = tuple(x-y for x,y in zip(all_d5, recent))
assert all_d5 == (131, 360, 23) and recent == (131, 307, 23)
assert early == (0, 53, 0) and sum(measurement) == sum(all_d5) == 514
print('minimum overlap', measurement[0]+all_d5[1]-sum(all_d5))
assert measurement[0] == 479
print('equal-propensity tipping fraction', recent[2]/(sum(recent)-recent[1]))
for e in [7, 8]:
    print('completion', e/sum(early), (recent[2]+46)/sum(recent))
k = text.split('Table K1\n')[-1].split('Table K2\n')[0].split('Domain 5:')[-1]
effects = [tuple(map(float, re.findall(r'-?\d+\.\d+', line)))
           for line in k.splitlines() if 'Adjusted ' in line and ' to ' in line]
assert [row[0] for row in effects] == [.451, .648, .642]
print('adjusted non-waitlist g, confidence and prediction limits', effects)
