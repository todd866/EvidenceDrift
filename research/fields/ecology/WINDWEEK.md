# How precise a calendar would a crossing community need?

> **Working analysis · open for review.** AI-assisted comparison of published simulation inputs with a separate modern wind record. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20wind%20windows). Historical research only. These calculations cannot guide navigation or estimate voyage safety.

Imagine households preparing a boat and provisions together. Remembering a season lets them arrange labour well in advance. Choosing a particular day requires enough food and flexibility to wait. Knowledge of where others landed might reach the next crew only if someone made it back.

**Across 17 modelled departure sites between Sunda and Sahul, the published months captured most of the average wind advantage of the selected dates in later years.** A particular crossing can differ strongly from that average. This is a result about one component of motion at the starting point. Currents, waves and the location of land can make a favourable wind a poor guide to arrival.

## A check beyond the original years

[Bird et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6579762/) simulated journeys using conditions from 1993–2007. I took the locations, headings and inclusive date ranges from the purposeful column of [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf). I kept those choices fixed and used daily eastward and northward winds at 10 m from [NASA POWER, MERRA-2](https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/). The comparison years 1994–2006 and 2009–2021 allow complete preceding and following days inside each period. Only the later years lie outside the original modelling interval.

For each possible departure I averaged the signed wind component along the published paddling heading over the next two or four calendar days including departure, always at the starting grid location. Positive values mean wind toward that heading. I averaged dates within each site and year and then gave sites and years equal weight. The controls include all dates, the listed month with its two neighbouring months, and the listed month alone. This is an exploratory check of a published schedule, without fitting new windows to the later winds.

| Mean along-heading wind in m/s | All dates | Three months | Listed month | Listed dates |
|---|---:|---:|---:|---:|
| 1994–2006, two days | −0.518 | 1.328 | 1.692 | 1.670 |
| 2009–2021, two days | −0.443 | 1.469 | 1.590 | 1.622 |
| 1994–2006, four days | −0.518 | 1.307 | 1.703 | 1.675 |
| 2009–2021, four days | −0.444 | 1.453 | 1.567 | 1.606 |

In the later two-day comparison the selected dates beat the annual mean at 14 sites and the month mean at nine. Omitting one site at a time leaves an advantage of 1.77–2.28 m/s over all dates and −0.011 to +0.077 m/s over the selected month. Nearby sites and successive days share weather. These ranges describe sensitivity, with no assumption that 17 sites give 17 independent experiments.

## How much could a crew know before setting out?

I compared the first day in each published window with a simple waiting rule. Take the first date whose preceding day had a positive component along the heading. If none qualifies, use the final date. The rule always produces a date. As a control, I applied the dates chosen in the other twelve years to the current year's weather, then averaged. This preserves calendar preferences while removing access to the current year's preceding wind.

In 2009–2021 the two-day means were 1.596 m/s on the first date, 1.721 with the rule and 1.607 with the other years' dates. The rule cost 0.93 days of waiting on average and beat the other-year control at eight sites. Selecting the best start after seeing the entire window gives 2.935 m/s. The gap between that retrospective result and the rule is much larger than the rule's gain. A real community could have better cues, different costs or a reason to cancel.

## Site 8 deserves its own reading

For Site 8 the listed dates in the later two-day comparison average 2.094 m/s against 1.480 for the whole month. The preceding-day rule gives 1.799 versus 1.837 on the first day. That local calendar advantage disappears into the much smaller average across sites.

I found an unresolved duration difference. The table gives both purposeful and optimal runs at Site 8 the first seven days of September, all years, two days, the same heading and paddling speed. [Supplementary Figure 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM1_ESM.pdf#page=12) labels the purposeful panel 89.0% in four days and the optimal panel 91.6% in two days. The two panels cannot support an estimate of the benefit of selecting years without clarifying the run settings. The wind analysis uses both durations across all sites. It does not reproduce those percentages.

## What this leaves open

I would give seasonal coordination a substantial place in a reconstruction of seafaring knowledge. A crew might inherit a broad departure season, learn local exceptions and depend on people who never went aboard. [Arrival schedules](../diversity/LANDINGS.md) add the separate problem of maintaining contact over generations. The wind calculation cannot establish who taught whom, whether crossings were intentional or what conditions prevailed during the first settlement of Sahul. Modern grid winds also smooth local conditions and the study's paddling headings need not coincide with a direct bearing to land.

## Reproduce

Run `sh replay_windweek.sh` with curl, uv and elan. The [replay](replay_windweek.sh) verifies the table PDF and retrieves 17 daily series in local solar time for 1993–2022. The [code](windweek.py) checks coordinates, coverage and missing values and hashes the ordered components separately from variable API timing metadata. A revision of NASA data can change this digest. [Output](windweek.txt) uses zero-based column numbers for contrasts. [Tests](test_windweek.py) cover direction, waiting, year boundaries and control dates. [Lean](WindWeek.lean) checks rounding bounds and control counts. The figure labels were read visually.
