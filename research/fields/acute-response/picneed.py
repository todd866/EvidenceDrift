"""Published point estimates in basis points. See PICNEED.md for the source map."""
from scipy.stats import norm, t

unmet = (1790, 2104, 2022)  # Table 2, usual, medication support, therapy support
care = 2500  # hypothetical in each arm
for i, u in enumerate(unmet):
    print("possible disorder (%)", u/100, (u+care)/100)
    if i:
        print("gap vs usual (pp)", (u-unmet[0])/100,
              "possible contrast", (u-unmet[0]-care)/100, (u-unmet[0]+care)/100)

for treated_cases in [(1000, 1000, 1000), (1500, 1000, 1000), (1210, 896, 978)]:
    rates = []
    for u, x in zip(unmet, treated_cases):
        # D+C-, D+C+, D-C+, D-C- respectively
        cells = u, x, care-x, 10000-care-u
        assert min(cells) >= 0 and sum(cells) == 10000
        assert sum(cells[1:3]) == care and cells[0] == u
        rates.append((u+x)/100)
    print("hypothetical disorder (%)", rates)

# Six-month appropriate care. Absolute t rounded to 2 places, p to 3.
limit = norm.sf(2.375)
assert limit > .0025
print("minimum tail limits", limit, 2*limit)
print("illustrative two-sided p", [(df, 2*t.sf(2.37, df)) for df in [40, 100, 1000]])

# Other equality pairs in the same intervention comparison paragraph.
for stat, p, places in [(2.15,.03,2),(2.37,.002,3),(2.31,.02,2),(3.25,.001,3),
                        (3.00,.003,3),(1.68,.09,2),(2.07,.04,2)]:
    impossible = 2*norm.sf(stat+.005) > p + .5*10**(-places)
    assert impossible == (stat == 2.37)
