# Who scored exactly seven?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FESCSEVEN.md). Please use public evidence only.

[Yin et al.](https://doi.org/10.1186/s12888-023-05382-8) define remission on the 17-item Hamilton depression scale as a score below 7. [Corruble et al.](https://academic.oup.com/ijnp/article/16/10/2219/652957) include 7. The difference rests entirely on the number of people scoring exactly 7 in each arm. The published percentages alone cannot answer that question.

## A repeated denominator error

The [trial synopsis, pp. 5 and 9](https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2006-006540-54/1/1283) and review Table 1 agree on 160 randomised to escitalopram and 164 to agomelatine. The plots reverse these sizes in three outcomes. Escitalopram appears first below.

| Review plot | Escitalopram | Agomelatine |
|---|---:|---:|
| [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/figure/Fig3/), failed to respond | 33/164 | 27/160 |
| [Supplement S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc), failed to remit | 75/164 | 63/160 |
| [S11, any emergent adverse event](ESCTEA.md) | 23/164 | 19/160 |

All four efficacy counts follow by multiplying the trial's failure percentages by the reversed sizes and rounding. For instance, 45.6% of 164 gives 75. This reconstructs a possible extraction process. It cannot tell us what the reviewers actually did.

## What the summaries still allow

Assume ordinary rounding to one decimal place, unadjusted percentages and one denominator per arm shared across 12-week response and remission. Among all denominators up to the trial's full analysis set of 162 on agomelatine, only 161 fits both 83.2% and 60.9%. On escitalopram 90, 125 and 160 fit 80.0% and 54.4%. Taking the largest compatible sizes gives 87/160 and 98/161 remitters. These are conditional reconstructions.

The published ten-trial S6 risk ratio for failure to remit reproduces at 0.95912. Substituting those reconstructed counts gives 0.95920. Now keep those same remission percentages, hold the other nine trials fixed and vary only how many remitters scored exactly 7. Applying the review's stricter definition moves each such person into the failure count.

| Exactly 7, escitalopram | Exactly 7, agomelatine | Trial failure RR | Pooled RR | Upper 95% limit |
|---:|---:|---:|---:|---:|
| 10 | 10 | 1.144 | 0.960 | 1.01472 |
| 10 | 21 | 0.994 | 0.949 | 1.00346 |
| 10 | 24 | 0.960 | 0.947 | 1.00043 |
| 10 | 25 | 0.949 | 0.946 | 0.99943 |
| 25 | 10 | 1.351 | 0.975 | 1.03014 |

These are hypothetical allocations consistent with the two published binary summaries. They are neither estimates of their probability nor reconstructions of the full score distribution. In the middle two adjacent scenarios with 24 and 25, one classification changes which side of one the unrounded confidence limit falls on. Both limits round to 1.00. Crossing this threshold establishes no clinical benefit. The trial's direction also depends on information the summary discarded.

## Can follow-up explain the second trial's safety count?

The [Udristoiu trial](https://pubmed.ncbi.nlm.nih.gov/27054610/) had 12 weeks of treatment followed by a week of tapering. Its [sponsor synopsis, pp. 3, 6 and 10](https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2010-023576-10/1/5393) gives 55/141 through 13 weeks on escitalopram. With the same people and event definition, a shorter cumulative window cannot yield S11's larger count of 56. Applying the reported 39.0% to all 143 randomised people and rounding gives 56, though 56/143 itself rounds to 39.2%. The actual 12-week safety count remains unresolved. The same rounding recipe fails for agomelatine nonresponse in Figure 3, predicting 53 instead of 54.

[Source checks and enumeration](escseven.py) use [pinned inputs](esctea.py) and [fixed-effect Mantel–Haenszel calculations](esc4111.py). Both plots reproduce their totals and heterogeneity statistics. Recovering the stricter outcome requires arm-specific counts at 7 with confirmed analysis denominators. A full reanalysis would also have to harmonise the other nine trials.
