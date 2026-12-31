# The highest cost in a fertility review is a sum of subgroup means

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fart_cost_source.md). Please use public evidence only.

[Njagi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10029849/) report India as the source of the largest direct medical cost in their review. [Supplementary Table SIII, study 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC10029849.1/hoad007_supplementary_data.docx) labels ₹382,731 an average and converts it to $18,592.63 in purchasing-power terms. That maximum reaches Table IV, the comparison of private providers and the abstract.

## What the primary study measured

[Sangamithra 2018, Table 2](https://www.shanlaxjournals.in/journals/index.php/economics/article/download/671/518) tabulates total infertility treatment expenditure by respondent. The four social groups have the following entries.

| Source label | Respondents | Mean rupees |
|---|---:|---:|
| SC/ST | 40 | 95,490 |
| MBC | 78 | 135,026 |
| BC | 315 | 144,184 |
| FC | 56 | 103,521 |

**135,026 + 144,184 + 103,521 = 382,731.** The review's number equals the sum of the last three means. No nonnegative weighting of all or any of the displayed means can yield it. The SC/ST figure is 95,590 in the source prose and the review, a difference of ₹100 from the primary table. Neither version resolves the problem. The equality does not disclose how the spreadsheet was constructed or establish intent.

The primary study's 489 respondents can also be grouped by age. Weighting the age means yields ₹144,393.39, consistent with the reported total mean of ₹144,393. The social groups give ₹134,083.36 or ₹134,091.54 using the prose figure. This second discrepancy exceeds rounding. The [Lean checks](CostSource.lean) verify the arithmetic and allow a full rupee of error per printed mean. Importantly, even a reconciled mean would describe total spending. The source does not establish that every respondent underwent exactly one IVF cycle.

## Consequences for the review

Holding the review's conversion factors fixed, the reported total would scale the Indian entry from $18,592.63 to about $7,014 PPP. Its ratio to GDP per capita falls from 279.4% to 105.4%. The social-group estimate would put it at 97.9%. The two reconstructions sit on opposite sides of the threshold. They are sensitivity analyses, not replacement estimates for one cycle.

| Scenario | Maximum PPP cost | Rows above GDP per capita | Reconstructed South-East Asia mean |
|---|---:|---:|---:|
| Published entries | $18,593 | 15/29 | 327.2% |
| Use 2018 reported total | $16,980 | 15/29 | 302.3% |
| Use 2018 weighted social means | $16,980 | 14/29 | 301.3% |
| Omit 2018 | $16,980 | 14/28 | 335.2% |
| Omit all three entries discussed here | $12,931 | 12/26 | 183.1% |

Rows and countries are different units. The [earlier reconstruction](art_cost_units.md) found 10 of 17 country means above GDP per capita. Changing only the 2018 estimate to either alternative leaves India's country mean above the threshold and that count unchanged. Omitting a below-regional-average row can increase a regional mean even when the row supplied the maximum absolute price. These results do not determine the fraction of households unable to pay.

## Two further checks on measurement units

* [Sangamithra 2015, Table 1](https://www.shanlaxjournals.in/journals/index.php/economics/article/download/1493/1287) reports total spending in bands for 100 women. SIII study 3 gives ₹238,000. Band midpoints with a zero lower endpoint give approximately ₹164,000. The review value is feasible, but even with everyone in the upper bands at the maximum, the 74 women below ₹200,000 would have to average at least ₹164,865 (rounded). The table alone does not identify a mean.
* [Nahar and Richters 2011](https://www.academia.edu/38037967/Suffering_of_childless_women_in_Bangladesh_The_intersection_of_social_identities_of_gender_and_class) collected life histories from 20 rural and 11 urban women in 2003–04. The cost passage describes high-tech fertility treatment among urban respondents. It gives a range of €2,000 to €6,000 without specifying the number of cycles, a sample mean or a uniform procedure. SIII study 25 assigns the midpoint as the average. This observation becomes the highest PPP cost when study 12 is removed.

[Source checks](art_cost_source.py) verify the two pinned Indian PDFs and review supplement, with manual reading for Bangladesh. Scenario table preserves the reconstructed regional definition, scales rounded SIV values and includes nominal correlations. The three exclusions are a targeted stress test. Other entries may also use different treatment packages. This audit does not establish a corrected global price or a change in WHO recommendations.

[Which later reviews repeated the maximum?](cost_trace.md)
