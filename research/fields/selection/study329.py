"""Study 329. PDF arguments in order: Keller 2001, Le Noury 2015 and Jureidini 2008."""
from hashlib import sha256
from pathlib import Path
import re
from subprocess import check_output
import sys
from scipy.stats import chi2_contingency, fisher_exact

def read(i, digest):
    path = Path(sys.argv[i])
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(path)
    return check_output(['pdftotext', '-q', '-layout', str(path), '-'], text=True)

original = read(1, '9111aaf4fc7ac650c56887e759ba1d920bbecb325e3ff51d99947699ee744de9')
restored = read(2, '7979ece6be521615430b415a2589bad3081dac66e19513ef493107e3fe7cb3f5')
history = read(3, 'a79241a4c705ada1140dda1c16b04d09c5b9e78067fd52aba7452a31ab99596a')
assert '1997 April' in history and 'in October, 1997' in history

def recover(pct, n):
    # Percentages printed to one decimal. Require unique compatible integer.
    tenths = int(pct.replace('.', ''))
    count, = [i for i in range(n+1) if 2*abs(1000*i-tenths*n) <= n]
    return count

def audit(label, table):
    p, _, c = table
    diff = p[0]/sum(p) - c[0]/sum(c)
    print(label, table, 'gap', diff, 'Fisher pair', fisher_exact([p,c])[1],
          'Pearson all', chi2_contingency(table)[1],
          'LR all', chi2_contingency(table, lambda_='log-likelihood')[1])

tables = []
for line in original.splitlines():
    if 'Week 8 endpoint' in line and line.count('%') == 3:
        arms = re.findall(r'(\d+\.\d+)%\s+\([^)]*\)\s+(\d+)', line)
        assert [int(n) for _, n in arms] == [90,94,87]
        table = []
        for pct,n in arms:
            count = recover(pct, int(n))
            table.append([count, int(n)-count])
        tables.append(table)
narrow, broad = tables[:2]
assert narrow == [[57,33],[47,47],[40,47]]
assert broad == [[60,30],[55,39],[48,39]]
audit('score <=8', narrow)
audit('composite', broad)
only = [[x[0]-y[0], sum(x)-(x[0]-y[0])] for x,y in zip(broad,narrow)]
audit('relative improvement only', only)
lines = [l for l in restored.splitlines() if len(re.findall(r'\d+/\d+', l)) == 3
         and l.strip().startswith(('OC ', 'LOCF ', 'MI ')) and l.count('%') == 3]
assert len(lines) == 3
for line in lines:
    t = [[int(a), int(b)] for a,b in re.findall(r'(\d+)/(\d+)', line)]
    print('printed', line.split()[-1])
    audit(line.split()[0], t)
    if line.strip().startswith('LOCF'):
        assert t == broad
