"""Manual aggregate inputs from doi:10.1001/jamanetworkopen.2025.5242, Results."""
from decimal import Decimal as D

# Six focused, eight mixed. Scores, then declines, then model differences.
baseline = (D('17.59'), D('16.80'))
for visit, scores, declines, model in [
    ('end', ('2.4', '3.5'), ('15.2', '13.3'), '1.86'),
    ('3mo', ('4.4', '5.3'), ('13.3', '11.4'), '1.98'),
]:
    six, eight = map(D, scores)
    gap = eight - six
    delta = D(declines[0]) - D(declines[1])
    print(visit, 'raw gap', gap, 'rounded score gap bounds', gap-D('.10'),
          gap+D('.10'), 'decline gap', delta, 'model', model)
    assert gap+D('.10') < D(model)
    # Descriptive cross-sectional check only. Follow-up samples vary.
    print('difference of marginal changes', baseline[0]-baseline[1]+gap)

later = (D('11.35'), D('13.34'))
assert tuple(round(x, 1) for x in reversed(later)) == (D('13.3'), D('11.4'))
print('later pair in reverse order rounds to reported declines')
for missing in [-198, 198]:
    print('hypothetical shortening, remaining redesign (hundredths)', missing, 198-missing)
