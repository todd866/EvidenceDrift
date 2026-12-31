# Which trial arms did the exercise review compare?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FKALDO.md). Please use public evidence only.

The [REGASSA secondary analysis](https://doi.org/10.1136/oemed-2017-104326) compared physical exercise (PE), internet cognitive behavioural therapy (ICBT) and usual care (TAU). Two Cochrane exercise rows use this study alone. The review labels both as exercise versus usual care. Neither row could be reproduced as labelled from the published 12-month outcomes.

## Work ability

[Trial Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5749311/#T3) reports the following at 12 months. Work ability was assessed across the broader sample, separately from the sick-leave analysis.

| Arm | N | Mean | SD |
|---|---:|---:|---:|
| ICBT | 244 | 7.2 | 2.3 |
| PE | 242 | 7.2 | 2.2 |
| TAU | 234 | 7.1 | 2.4 |

[Cochrane Analysis 16.4, printed p. 178](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=182) uses the first two rows in that order. Every cell matches. The control in the forest plot is exercise and the exercise column contains ICBT. The review's [Analysis 1.4](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=159) uses the correct ICBT and TAU triples for its own comparison but favours lower scores despite the higher-is-better coding. The intended PE versus TAU difference is only +0.1 on a 0–10 scale. No material benefit is established.

## Off work

[Analysis 16.2, printed p. 177](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=181) gives 0/13 versus 1/15, reproducing RR 0.38 (95% CI 0.02–8.62) after adding half an event and half a nonevent to each arm. Those denominators equal the trial's ICBT and PE event counts. That coincidence does not explain the review numerators. The review describes reconstructing denominators from percentages and events on [printed p. 82](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=86).

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5749311.1/oemed-2017-104326f01.jpg) and [trial Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5749311/#T2) supply two incompatible readings of the denominator. The table footnote points to Figure 1 for valid observations. The four sick-day category counts sum to the figure counts in all nine arm-visits. Long-term sick leave percentages agree with those denominators at baseline and three months, then diverge in all three arms.

| Arm | Events | Figure N | Computed % | Printed % | N compatible with printed % |
|---|---:|---:|---:|---:|---:|
| TAU | 7 | 168 | 4.17 | 3.7 | 187–191 |
| ICBT | 13 | 186 | 6.99 | 6.4 | 202–204 |
| PE | 15 | 185 | 8.11 | 7.5 | 199–201 |

The text reports 539 observations, agreeing with the figure. Rounding the long-term leave percentages requires 588–596 observations. Separate response sets for the two questions are possible given [Appendix A](https://pmc-oa-opendata.s3.amazonaws.com/PMC5749311.1/oemed-2017-104326supp002.pdf). That would require clarification of the footnote and denominators.

* PE versus TAU gives crude RR 1.95 (log interval 0.81–4.66) with figure counts and 1.99–2.06 with all compatible percentage denominators. The latter range reflects arithmetic choices only. Both readings reverse the direction of 16.2. The trial's separate time-by-group RR of 1.40 (0.52–3.74) accounts for change from baseline and is a different comparison.
* As a control, [Analysis 1.2](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=158) uses 13/203 and 7/189. These agree with the percentages for ICBT versus TAU. Using Figure 1 gives RR 1.68 instead of 1.73. This is the comparison relevant to the [earlier WHO analysis](GUIDELINE.md). The exercise rows do not enter that combined-care estimate.

[Python](kaldo.py) reads the checksum-pinned PMC XML and tests the manually transcribed figure and forest plot inputs. [Lean](Kaldo.lean) verifies the incompatible total and crude direction conditional on those inputs. No extraction log or individual records were available. There is no statistically clear exercise effect in either direction here. This is an audit of the reported comparison, with no finding about intent.

Pending independent source review.

[Does the strength-training result survive the shared control?](DEMO.md)
