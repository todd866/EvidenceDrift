"""Scenario checks. Inputs and source locations in UGANDA_CAPACITY.md."""
from fractions import Fraction as F

clients, target, size = 150000, 35000, 12
old, new = 8 * 90, 6 * 90
for hours in (0, 3, 6, 12, 18, 24):
    minutes = hours * 60
    extra = F(clients * (old - new), new + minutes)
    groups = clients // size * (old + minutes) // (new + minutes)
    print(hours, 'hours outside sessions', round(float(extra), 2),
          'extra places, full groups only', groups * size - clients)
    if hours == 18:
        assert groups * size - clients == 16656
print('equal prep ceiling in minutes', F(clients * (old-new), target) - new)
limit = F(clients * (old+1080), clients+target) - new
print('new prep ceiling in minutes', limit, 'saving required', float(1080-limit))
assert int(limit) == 919
print('extra hours at unchanged prep', target / size * 27 - clients / size * 3)
print('WELLBY per $1000 at old and adjusted new cost, same benefit',
      1140 / 40.84, 1140 / 16.29)
print('benefit required to match 40 per $1000', 40 * 16.29 / 1000)
