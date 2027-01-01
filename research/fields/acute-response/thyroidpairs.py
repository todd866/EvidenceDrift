"""PMC13073921.1 article XML followed by JPEG figures 8, 10 and 11."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET
from math import comb
from fractions import Fraction as F
from collections import Counter

files = list(map(Path, argv[1:]))
assert [sha256(f.read_bytes()).hexdigest() for f in files] == [
    'a8cb0cf28dccccdfb453d11a952983c2cb1d0f78a08f8ada4bb3623a8c507e14',
    '57e46203b59de9be1079c5f72d3dd6b50dea231e735f4b8b87eb60b33f2eb1d8',
    'fc0c51d4aa5479b1c4e7680f53a42873a04f445aa50d3756763e42f93f9c37dc',
    '678c6151021d7ec945636c1caf26e9fb32ce3e39d8ed48049cdcd31c205f13ae']
article = ET.parse(files[0])
# Manual transcription of each image, output rows by target columns.
panels = {
    8: [(777,28,24,628), (769,29,32,627), (778,25,23,631)],
    9: [(777,25,24,631), (763,35,38,621), (778,21,23,635)],
    10: [(790,11,11,645), (789,16,12,640)]}
matches = Counter()


def agrees(label, pct, a, n):
    # One tenth of a percent for the class columns, including suppressed zeros.
    ok = abs(F(pct) - F(100*a, n)) <= F(1,20)
    matches[label] += int(ok)
    return ok


for table, panels_here in panels.items():
    t = article.find(f".//table-wrap[@id='diagnostics-16-00999-t{table:03d}']")
    rows = [[''.join(c.itertext()).strip() for c in row] for row in t.findall('.//tr')]
    assert [s.replace(' ', '') for s in rows[0][-5:]] == [
        'AUC%', 'Accuracy%', 'Precision%', 'Sensitivity%', 'Specificity%']
    assert len(rows) == 1 + 3*len(panels_here)
    for i, (a,b,c,d) in enumerate(panels_here):
        assert a+c == 801 and b+d == 656
        pos, neg, avg = rows[1+3*i:4+3*i]
        assert pos[1] == 'TC' and neg[0].startswith('TN')
        agrees('overall accuracy', avg[-4], a+d, 1457)
        for row, tp, fp, fn, tn in [(pos,a,b,c,d), (neg,d,c,b,a)]:
            auc, accuracy, precision, sens, spec = row[-5:]
            agrees('class accuracy as recall', accuracy, tp, tp+fn)
            agrees('precision', precision, tp, tp+fp)
            agrees('sensitivity', sens, tp, tp+fn)
            agrees('specificity', spec, tn, tn+fp)
            if F(auc) + F(1,20) < F(100*tp*tn, (tp+fn)*(tn+fp)):
                matches['AUC below matrix bound'] += 1
        print(pos[0], 'accuracy, sensitivity, specificity, AUC floor (%)',
              [round(x*100, 4) for x in ((a+d)/1457, a/801, d/656, a*d/(801*656))])
print(matches)

# Top model misses 11 cancers and flags 11 normals. Runner-up misses 12
# and flags 16. Overlap can vary independently within each target class.
def exact(x, y):
    return min(F(1), F(2*sum(comb(x+y, k) for k in range(min(x,y)+1)), 2**(x+y)))


overlaps = {i+j for i in range(12) for j in range(12)}
ps = {h:exact(22-h,28-h) for h in overlaps}
assert min(ps.values()) == F(1,32)
print('paired exact two-sided range',float(min(ps.values())),float(max(ps.values())))
print('overlaps below 0.05', [h for h,p in ps.items() if p < F(1,20)])
