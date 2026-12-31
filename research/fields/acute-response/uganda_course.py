"""Check review rows and bound intersections using published aggregate margins."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

pdf = Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba'
source = subprocess.check_output(['pdftotext', '-layout', str(pdf), '-'], text=True)
rows = re.findall(r'Bolton2003 +B +\S+ +2006 +Africa +Cluster .*?DSM-IV +(\d+) .*? +18 +44 +(\d+) +(\d+) +Response', source)
assert rows == [('139', '103', '91'), ('145', '113', '51')]


def possible(n, *sizes):
    # Intersect each new set with every feasible preceding intersection.
    counts = {n}
    for s in sizes:
        counts = {k for j in counts for k in range(max(0, j+s-n), min(j, s)+1)}
    return min(counts), max(counts)


def cases(n, rate, scale=1000):
    (x,) = [x for x in range(n+1) if abs(scale*x - n*rate) < n/2]
    return x


# Manual inputs from the follow-up Table 1, Results and acute trial table.
for row, baseline, acute_n, acute_cases, final_rate, rounded in zip(
        rows, [88, 106], [107, 117], [7, 64], [117, 549], [7, 57], strict=True):
    invited, n, final = map(int, row)
    assert n - cases(n, final_rate) == final
    options = range(max(0, acute_cases-(acute_n-n)), min(n, acute_cases)+1)
    bands = [possible(n, baseline, n-x, final) for x in options]
    print(row, 'joint', min(a for a, b in bands), max(b for a, b in bands),
          'if same cohort', possible(n, baseline, n-cases(n, rounded, 100), final))
    print('final per assessed and per invited', final/n, final/invited)

print('continued meetings among final noncases', possible(103, 91, 88))
print('minimum attendee fraction among joint successes',
      min(possible(103, j, 88)[0]/j for j in range(69, 89)))
print('minimum observed difference among baseline cases', 69/88 - 51/106)
