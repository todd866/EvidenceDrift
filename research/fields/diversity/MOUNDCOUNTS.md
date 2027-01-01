# Where did the fishing families go when fewer mounds were built?

[Did fishing change when pots appeared in Babitonga Bay?](BAYDIET.md)

> **Working reconstruction · open for review.** AI-assisted recalibration of a published database. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Counting%20coastal%20places). A site concordance and records of surveys that found little or nothing would help most.

Imagine families who once gathered at many places along a lagoon. As the channels move, some families could join a few large fishing settlements. Others could keep fishing in small groups and leave shallow deposits near new landing places. Both changes might occur in the same generation. Fewer monumental gathering places would then tell us something about how people organised themselves while leaving the number of people uncertain.

Southern Brazil offers a striking reason to take both possibilities seriously. **One site supplies 31 of the 32 non-ceramic dates labelled shallow.** Thirty of its measurements come from human collagen. A community that left similar deposits elsewhere could be almost invisible in this sample.

## Count the places as well as the dates

[Toso et al. (2021), Fig. 2](https://doi.org/10.1038/s41598-021-02888-7) describe a decline in dated sites from about 2,500 years ago, becoming sharp around 2,200 years ago. They consider the possibility that large groups split into smaller ones. Their regional chronology puts the spread of pottery considerably later. I asked how tightly the timing of the change in places follows the timing of the change in radiocarbon measurements.

I recalibrated 399 non-ceramic dates from the [regional workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM1_ESM.xlsx). The study reports 187 non-ceramic sites. I find 176 distinct names after trimming whitespace, or 178 combinations of name and coordinates. The difference remains unresolved. In this analysis a place means one workbook name. It could represent more than one occupation.

| Calendar years before 1950, older to younger | Expected dates | Expected places under independence | Bounds on expected places | Dates at three most sampled places |
|---|---:|---:|---:|---:|
| 3,400–2,800 | 57.5 | 36.2 | 35.2–36.9 | 8.0 |
| 2,800–2,200 | 66.9 | 21.6 | 20.7–22.1 | 40.7 |
| 2,200–1,600 | 45.7 | 18.6 | 17.4–19.1 | 27.5 |
| 1,600–1,000 | 24.4 | 14.8 | 14.6–14.9 | 4.4 |

Dates contribute fractions because they span possible calendar years. A place contributes at most one per window. The same place can appear in successive windows. I chose 600-year windows to examine the periods on each side of the reported break, then varied width and location. The window includes its older endpoint.

**The first large change is a concentration of the surviving evidence.** Across the first two windows, the three most dated names rise from 14% to 61% of the expected measurements. Removing those names turns an increase from 57.5 to 66.9 dates into a decrease from 49.5 to 26.1. The expected place count still falls from 33.5 to 18.6 under independence after removal. Choosing one date uniformly per name across its entire history also leaves a decrease, from 26.4 to 14.9 expected names in the two windows.

The three places are Armação do Sul, Jabuticabeira II and Cubatão I. Their evidence differs. Armação do Sul is the shallow site. At Jabuticabeira II, 20 of the 30 dates come from charcoal. Restricting the analysis to the 363 rows labelled mound gives a fall from 56.5 to 49.5 dates in those first two windows. The direction of the measurement trend depends on what researchers sampled.

## How sharp was the change?

Across the 2,200 boundary, the expected dated-place count under independence changes from 9.64 to 9.14 in adjacent 200-year windows, and from 14.75 to 14.58 in 400-year windows. Neither comparison has a fixed direction under the dependence bounds. Across two thousand-year windows the count falls from 42.49 to 24.95. I would retain a long contraction in the number of represented places. I would put less weight on a single date for social disintegration.

In the 600-year comparison around 2,200, sites with just one measurement actually increase from 5.9 to 7.7. The full place count declines even when the local marine correction moves one standard deviation in either direction. Adding the 27 ceramic dates barely affects this comparison. It matters later. In the youngest window it raises the independent estimate from 14.8 to 17.8, close to the preceding 18.6. Ceramic coverage in this workbook is confined to Santa Catarina, so the latter comparison mixes geographic coverage.

## What kind of society fits?

I would start with a shift in the geography of gathering and burial alongside continued dependence on fishing. The study's isotope evidence supports continued use of marine foods among those sampled. [Genetic connections](SHELLMOUNDS.md) appear at a repeatedly sampled mound, and [the older related pair](SEACLOCK.md) predates the sampled pottery contexts under a wide dietary stress test. Families could have changed partners and fishing grounds while retaining burial rights at a few old places.

A regional fall in population could also leave fewer dated places. A rival history of people dispersing into many shallow camps would explain why fewer mounds remained, but the sample is especially poor at measuring those camps. Even the apparent concentration could reflect repeated dating by a few projects. An archaeological survey that records shallow deposits, search effort and empty stretches along former channels would help separate those histories. For much older drowned coasts, losing the small camps could make a dispersed society look concentrated around the few surviving gathering places.

## Calculation and limits

For each date let p be its calibrated probability of belonging to a window. I sum p for the date column. For a place with several dates, independence gives one minus the product of their outside probabilities. Without independence, the chance of at least one date inside is bounded below by the largest p and above by the sum capped at one. Summing these bounds requires no independence between sites. They bound expectations given the marginal calibrations. They are neither confidence limits nor bounds on places that escaped excavation.

In the first three windows the first drop in expected places exceeds twice the second even at the conservative extremes. [Lean](MoundCounts.lean) checks that arithmetic given outward-rounded inputs and the update of union bounds when adding one event. The bounds do not address bias in the calibrations or how names were assigned.

Run `sh replay_moundcounts.sh` here with curl, uv and Lean via elan. The [script](replay_moundcounts.sh) downloads and verifies inputs through [the calibration code](seaclock.py). I used the workbook's carbon fractions and reservoir offsets with the [same activity mixture](SEACLOCK.md), expanding the uniform calendar grid to 0–12,000 BP. This is a separate estimate of dated presence, without repeating the paper's smoothing model. [Calculation](moundcounts.py) · [all windows and checks](moundcounts.txt) · [tests](test_moundcounts.py). The final column of the sensitivity rows subtracts the younger upper bound from the older lower bound. A negative value there leaves open the sign of the change unless the reverse bounds also separate.

Data credit to Toso et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate analysis. No site coordinates are distributed.
