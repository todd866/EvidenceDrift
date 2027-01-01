"""Descriptive contrasts only. See COACHING_TIME.md for assumptions."""
from coaching import rows, pool

# PMC7076411, appendices 3 and 4, baseline and month 9, hundredths
intervention, control = (500, 481), (536, 569)
assert tuple(a-b for a,b in [intervention,control]) == tuple(
    round(100*x) for x in rows[12][3][1::3])
assert sum(r[0]+r[3] for r in rows[12]) == 542
assert sum(rows[12][3][::3]) == 319

# Scenario using marginal means as if they described all baseline and
# observed follow-up surveys. Control nonresponders assigned mean 6.
def advantage(missing):
    usual = (155*5.69 + 6*6)/161 - 5.36
    coached = (132*4.81 + 26*missing)/158 - 5.00
    return usual - coached

print("PHQ-9 advantage", [(x,advantage(x)) for x in (7,9)])
print("tipping mean", advantage(0)*158/26)
assert advantage(7) > 0 > advantage(9)

# Test direction alone, preserving the plotted magnitudes, SDs and counts.
panel = list(rows[6])
assert panel[0] == (289,.20,2.8,288,.40,2.90)
panel[0] = (289,-.20,2.8,288,-.40,2.90)
for omitted in [(), (3,)]:
    for b in (rows[6],panel):
        print("6 months, skipped indices", omitted,
              pool([r for i,r in enumerate(b) if i not in omitted]))
