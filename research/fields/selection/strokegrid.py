"""Check the geometry of PMC12815784 Figure 1C and the Table 2 grid."""
import hashlib
from fractions import Fraction as F
from pathlib import Path
import sys
from PIL import Image

image = Path(sys.argv[1])
assert hashlib.sha256(image.read_bytes()).hexdigest() == (
    '993129419613ea9c719b6341e067bcba04cea84b8a756f443e6f3c8c5136533b')
im = Image.open(image).convert('RGB')

def red(x, y):
    r, g, _ = im.getpixel((x, y))
    return r > g+49 and g < 130

# Crop the chart interior. Pixel anchors from the printed ticks.
rows = []
for y in range(310, 532):
    xs = [x for x in range(48, 381) if red(x, y)]
    if len(xs) > 12:
        rows.append((min(xs), max(xs), y))
assert rows
# A 36-person empirical ROC with integer case weights. Require both
# endpoints of every plateau and its height to be within two pixels.
def compatible(n):
    def grid(x, origin, span, count):
        k = round((x-origin)*count/span)
        return 0 <= k <= count and abs(origin+k*span/count-x) <= 2
    return all(grid(x, 53, 322, 36-n) and grid(y, 526, -210, n)
               for lo, hi, y in rows for x in (lo, hi))

sizes = [n for n in range(1, 36) if compatible(n)]
assert sizes == [18], sizes
steps = sorted({(round((lo-53)*18/322), round((hi-53)*18/322),
                 round((526-y)*18/210)) for lo, hi, y in rows})
assert steps[0][0] == 0 and steps[-1][1] == 18
assert all(b == c and y > z for (_, b, y), (c, _, z) in zip(steps, steps[1:]))
area = F(sum((b-a)*y for a,b,y in steps), 18**2)
# Treat horizontal axis as specificity, despite the printed label.
peak = max(b+y for _,b,y in steps)
print('possible positives', sizes, 'steps', steps, 'area', area, 'peak correct', peak)
assert area == F(245,324) and peak == 27

def candidates(thousandths, denominator):
    return [k for k in range(denominator+1)
            if abs(1000*k-thousandths*denominator)*2 <= denominator]

accuracies = [candidates(a, 36) for a in (806,861,806)]
# Allow half-credit ties in ranks. These are necessary grid checks only.
possible = [n for n in range(1,36) if all(candidates(q, 2*n*(36-n))
            for q in (889,897,846))]
print('Table 2 correct', accuracies, 'possible positive counts from AUC grid', possible)
assert accuracies == [[29],[31],[29]] and possible == [9,15,18,21,27]
