# Which survey points support the 45,700-year-old shoreline at Dibab?

> **Working source audit · open for review.** AI-assisted comparison of geological survey measurements, laboratory reports and published positions. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Dibab%20survey). A field log tying the dated sediment to a survey point would help resolve the discrepancy.

**The survey reproduces the terrace heights. It puts the readings that reproduce the sediment sample’s height at least 284 m from the printed sample coordinates.** Our [earlier terrain check](ARABSHORE.md) raised this question because a fine elevation model placed the sample high on a slope. We can now check it directly against the field team's measurements.

This matters for reconstructing the coast of Oman during the expansion of modern humans through Eurasia. A low terrace near a former landing could preserve a different record from a much higher surface. Here we have evidence about the position of coastal deposits. The samples give no direct evidence of people, boats or landings.

![The low outcrop readings lie by the shell position, northeast of the published luminescence position. The right panel expands the cluster.](dibab.png)

## Two elevations, two places

I compared Tables 1 and 2 in [Pavlopoulos et al.](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023GC011054) with their [archived March 2018 survey](https://data.mendeley.com/datasets/8w93mxns6x/1). The second worksheet has 1,733 readings. I treated its eastings and northings as WGS84 UTM zone 40N. As a check, the nearest base reading is 0.63 m from the published station and the centroid of its eight readings is 1.69 m away.

| Survey feature | Readings | Corrected mean ± sample SD | Distance to DCalc shells | Distance to sediment position |
|---|---:|---:|---:|---:|
| D_CALC 1 floor | 17 | 4.134 ± 0.188 m | 1.5–7.8 m | 286.1–295.2 m |
| D_CALC 1 roof | 21 | 4.937 ± 0.071 m | 4.5–11.4 m | 284.2–288.7 m |

The floor rounds to the printed height and spread for DCalc-1 and DCalc-2. The roof rounds to the values for DCALC1_OSL and Dibab-1. The latter shell position is 124–131 m from the roof readings. The corrected readings differ from raw elevations by 0.216 m. The reported spreads describe variation among measurements of each feature. They cannot establish where an individual sample was collected.

The nearest reading **anywhere in the second worksheet** to the sediment position is on that roof, 284.20 m away. Even allowing 10 m of position error at each end leaves over 264 m. The survey might represent an extended feature or a sample taken away from the measurement transect. A coordinate or sample association could also have been transcribed incorrectly. I would retain the elevation as a measured feature average and leave the exact location of the dated sediment unresolved. Moving the sample to the cluster by assumption would make the agreement circular.

## Does the laboratory support the ages?

The archived luminescence table identifies D-CALC1 as BG4580 and gives 45,715 ± 4,075 years, matching the paper after rounding. Its datum is 2010. The rounded dose and dose rate give 45,370 years, a difference compatible with rounding. The table supports the reported age independently of our coordinate calculation. It supplies no second dating experiment.

For the shells I compared four published entries with the original Beta Analytic reports. Ages below are years before present. The middle column gives the error on the conventional radiocarbon measurement before calendar calibration.

| Sample | Paper, calibrated | Laboratory radiocarbon ± | Laboratory calibrated 68% interval | Calibrated 95% interval |
|---|---:|---:|---:|---:|
| Dag 8g | 43,900 ± 590 | 590 | 43,265–44,395 | 42,875–44,885 |
| Dibab-1 | 30,700 ± 120 | 120 | 30,645–30,815 | 30,515–30,885 |
| DCalc-1 | 40,640 ± 280 | 280 | 40,286–40,981 | 39,970–41,300 |
| DCalc-2 | 19,730 ± 500 | 50 | 19,572–19,829 | 19,490–19,975 |

All four published centres lie within 20 years of the midpoints of the wider laboratory intervals. Three printed error terms exactly match the conventional errors. The fourth is ten times the conventional error and exceeds the entire width of its calibrated 95.4% interval. A calibrated interval can be asymmetric. Its half-width need not equal a standard deviation. The report does not explain the printed 500 years. I would use the original intervals for sensitivity checks and request the derivation before assigning Gaussian errors to these calendar ages.

## What changes in the coastal reconstruction?

Under the coordinate pairing in Table 1, both DCalc shells have the same reported height. If both mark sea level in place, the implied rise since the younger shell exceeds that since the older one by the difference in past sea levels. A history of uninterrupted uplift would require the opposite ordering or equality.

Section 4.4 groups the two older shells instead. The interval calculation below applies only to the table pairing. [Compare both readings and the independent information in the radar map](DIBABRADAR.md).

Across all pairs of ages in the two wider laboratory intervals, linear interpolation of [Spratt and Lisiecki’s global series](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) gives an excess of **31.1–39.0 m** for the short series and **33.1–39.6 m** for the long series. Taking opposing sea-level uncertainty limits instead allows the excess to fall to −6.4 and −17.0 m respectively. These extrema carry no joint probability. Local sea level can also depart from the global curve. The authors discuss reworking and subtidal deposition, either of which complicates the use of shell ages as shoreline markers.

The stronger geographical conclusion survives. [The contrast between Dibab and Sohar](ARABSHORE.md) already appears when land is held still. These field records constrain how precisely we can add local uplift to that model.

## Reproduce

Run `sh replay_dibab.sh` here with curl, uv and Lean via elan. The [code](dibab.py) checks four archive members and the sea-level file by digest. It reads the published laboratory PDFs including text outside the visible page boundary of the luminescence table. [Output](dibab.txt) and [tests](test_dibab.py) cover survey geometry, heights, laboratory intervals and sea-level extrema. [Lean](Dibab.lean) checks only the conditional distance and age bounds.

The plot and statistics are derived from [Pavlopoulos and colleagues, Mendeley Data version 1](https://doi.org/10.17632/8w93mxns6x.1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Positions were transformed and centred on the printed DCalc coordinates. The laboratory reports and workbook remain at the source.
