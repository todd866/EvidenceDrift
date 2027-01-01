# How local were the horses that recorded Bacho Kiro summers?

> **Working analysis · open for review.** AI-assisted replay of published measurements. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Bacho%20Kiro%20strontium). A key addition would be a dated map of biologically available strontium around the cave.

**The warmer of two Layer J horse teeth has no seasonal strontium pair in the archive.** Keeping only teeth with this additional movement check reduces the oxygen contrast with Layer I. The direction survives every restriction below. A winter at an inland cave, seasonal hunting there and long-term residence across the region remain different historical possibilities.

This matters for [early Eurasian dispersal](OOAHUB.md). Evidence that people used cold inland landscapes around 45,000 years ago gives us a minimum range of habitats they could exploit. To turn an animal's summer into a human summer at the cave we also need to know where its enamel formed and when people hunted it. See the [occupation and seasonality audit](BACHOSEASON.md).

## Two measurements carry the summer estimate

I refitted both regressions in the [archived Layer J summer workbook](https://files.osf.io/v1/resources/tk9dc/providers/osfstorage/60e2f401f83de2039fafdc74). All 25 horse calibration pairs and 108 weather station pairs enter the respective fits. The second tab's name ends in “winter”. Its 108 pairs match the warmest-month file at that file's precision, including one temperature rounded to 12.2°C.

I inverted each fitted line as (observation − intercept) / slope, first to drinking water and then to temperature. Rounding water to one decimal between steps reproduces the published 22.3°C. The workbook's cached error rounds to 5.2°C. I did not re-estimate uncertainty.

| Modelled enamel input (‰) | Water (‰) | °C without intermediate rounding | °C with rounding |
|---|---:|---:|---:|
| Both averaged | −5.645 | 22.14 | 22.26 |
| 16.543 alone | −9.073 | 13.27 | 13.20 |
| 20.772 alone | −2.217 | 31.02 | 31.06 |

The single-input rows measure sensitivity. They give neither a climate range nor independent estimates of regional temperature. The two inputs in Z1 Horses K38–K39 lack IDs. At one decimal the lower matches only CC7-2478 and the higher only CC7-2605 among Layer J inverse-model means. Treat those assignments as provisional. CC7-2478 also has a modelled value of 19.3. Taking each modelled maximum would change the analysis. The [supplement, p. 14](https://pure.mpg.de/rest/items/item_3342394_15/component/file_3342399/content#page=14) explains how the authors chose positions supported by the measured profiles to avoid artificial peaks.

## A comparison independent of those assignments

Of 179 sequential observations across 13 teeth, the five equid teeth in the two groups give the following contrasts. I took the largest measured value labelled summer per tooth and, separately, averaged its unmodelled two-point annual summaries. Each tooth then counts once. CC7-2605 reaches 16.4‰ against 14.6‰ for CC7-2478. Only the latter has both Sr seasons. Matching is by tooth because sampled positions can differ.

| J minus I | J teeth | I teeth | Annual oxygen (‰) | Summer peak oxygen (‰) |
|---|---:|---:|---:|---:|
| Include H/I contact as in grouped estimates | 2 | 3 | +1.167 | +2.267 |
| Require paired Sr | 1 | 3 | +0.717 | +1.367 |
| Also exclude H/I contact | 1 | 1 | +0.300 | +1.200 |

Coverage alone cannot tell us whether the missing animal travelled. The last row compares two teeth. These contrasts use different weighting from the published temperature reconstruction.

## What movement can strontium exclude?

[Pederzani and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8457653/) argue against substantial movements across contrasting geology while allowing travel along similar rocks. Across eight teeth the mean winter minus summer change in ⁸⁷Sr/⁸⁶Sr is +30.6 millionths. The mean absolute change is 90.1 millionths. The two H/I equids, AA7-121 and AA7-52, rise by 183.9 and 185.7. Their ratios differ from each other by just 5.3 in summer and 7.1 in winter, close to the reported average duplicate SD of 6.8. Shared seasonal resources could produce this resemblance. Independence of those teeth is uncertain. The N1-I equid drops by 126.9 and the N1-I bovine rises by 2.3.

Analytical precision tells us little about travel distance. In an illustrative mixture of two fixed sources weighted by their contributions of strontium-86, a change of 185.7 millionths requires a share change of 92.85 percentage points if sources differ by 200 millionths, or 18.57 if they differ by 1,000. Neither separation is a measured local baseline. Nearby foods can differ and distant ranges can resemble one another.

## Reproduce

Run `sh replay_bachosr.sh` here with curl, sha256sum, uv and elan. The [script](replay_bachosr.sh) checks eight downloads including [OSF data](https://osf.io/tk9dc/) and the supplement. [Python](bachosr.py) checks all 16 Sr entries against page 41 and regenerates the [report](bachosr.txt). [Tests](test_bachosr.py) cover direction, coverage and calibration. [Lean](BachoSr.lean) checks the AA7 arithmetic and the conditional mixing bound only.
