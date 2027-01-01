# Can the myeloma survival curves have the medians printed beside them?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHUSCURVE.md). Please use public evidence only.

**Neither panel of Figure 2 in [Hus et al. (2011)](https://doi.org/10.1007/s00277-011-1276-2) supports its caption's pair of median survival times.** One overall survival curve is still above 50% after 65 months. The longer median in the caption is 47.5 months. Swapping treatment labels cannot explain the gap.

## Read the curves without fitting a model

Open [Figure 2 on page 1165](https://pmc.ncbi.nlm.nih.gov/articles/PMC3168480/pdf/#page=5). The median is the first time the Kaplan–Meier survival estimate reaches or falls below one half. A curve above half at time t has a median later than t, if reached. Sort the two medians from shorter to longer and the arm labels drop out.

| Endpoint | Figure caption, months | Results text for patients without transplant | Lower bounds from the plotted curves |
|---|---:|---:|---:|
| Overall survival | 36.5, 47.5 | 39.5, 49 | >42, >65 |
| Progression-free survival | 6, 28.5 | 16, 33 | >17, >35 |

The caption includes high-dose melphalan. The [Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3168480/) describe a separate analysis excluding people who went on to transplant. Different populations can legitimately yield different medians. The direct contradiction is between the figure and its own caption. Substituting the other population's reported numbers would still fail.

## What we checked

The [image checker](huscurve.py) pins the archived JPEG and the journal PDF. These are two encodings of one figure. We manually identified the traces and labelled axes. The code checks nine-pixel-wide vertical strips for two separated bands of ink at three brightness cutoffs. Coordinates start at the top left. Smaller y means higher survival.

| Panel | Approximate x ticks | Half-height y | Both above, x | One above, x | Both below, x |
|---|---|---:|---:|---:|---:|
| A | 62 to 440 over 100 months | 192 | 227 | 320 | 400 |
| B | 62 to 408 over 50 months | 616 | 190 | 315 | 433 |

We allow two pixels of uncertainty at each horizontal calibration tick and require ink to clear a four-pixel margin around half. Both formats passed every strip check. The last strip in B is beyond the 50-month tick and serves only as a visual check that both curves eventually cross. The lower bounds use only the first two strips per panel.

[Lean 4.37.1](HusCurve.lean) checks the ordering argument for nonincreasing curves on a discrete grid, with time in tenths of months and survival in basis points. The image interpretation and printed values are premises. The proof neither identifies the correct patient population nor validates the original measurements.

## What reaches the review?

[Farooqi et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301687/) carry forward the 39.5 and 49 month medians alongside the original allocation counts. Their hazard ratio was estimated from a curve. We cannot tell from the published aggregate alone which risk sets entered that calculation. The [ten-trial sensitivity check](STATTRIALS.md) shows that dropping Hus leaves the pooled confidence interval spanning one.

Resolving this requires the population definition for each plotted line, numbers at risk, and the survival output used to prepare the caption. A misplaced figure or a mislabeled statistic could explain the discrepancy. The figure alone cannot establish intent or a treatment effect.
