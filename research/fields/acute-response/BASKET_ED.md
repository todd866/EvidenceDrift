# Which emergency visits went into the review?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBASKET_ED.md). Please use public evidence only.

[Cochrane Analysis 1.7](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363221/#CD009788-fig-0008) gives RR 0.88 (0.37–2.11), I² 0%, N=93. The review describes emergency use associated with psychiatric decompensation. [The pilot, Table 5, printed p. 323](https://eprints.ncrm.ac.uk/id/eprint/3809/2/Hanrahan_2014_A_Pilot_RCT.pdf#page=5) separates any emergency use (5/18 versus 6/17) from psychiatric use (1/18 versus 1/17). Nine of eleven emergency users fall outside the psychiatric row. The table puts control first. Its hospital admission row independently confirms the 10/18 versus 4/17 input inferred in [Analysis 1.1](BASKET_POOL.md).

## Conditional reconstruction

Hold the pilot's all-cause numerators at five and six. The percentages 27.8% and 35.3% uniquely imply denominators 18 and 17. That leaves 58 people for the second study. [Python](basket_ed.py) tries every split within the randomised full and usual arm sizes of 41 and 46, every informative integer event pair and both pilot denominator orders. The model uses inverse-variance random effects on log risk ratios, a half-cell correction for a zero cell, and a normal interval. Only one combination reproduces all four rounded statistics. It requires reversing the pilot denominators alone. Using one psychiatric user per arm gives no match at 31/27 in either order.

| Pilot programme vs control | Welcome Basket full vs usual | Pooled RR (95% CI) |
|---|---|---|
|5/17 vs 6/18, denominator swap|2/31 vs 2/27|0.88 (0.37–2.11)|
|5/18 vs 6/17, as printed|2/31 vs 2/27|0.80 (0.34–1.93)|
|5/18 vs 6/17, as printed|3/41 vs 4/44, registry|0.79 (0.35–1.79)|

The [registry](https://clinicaltrials.gov/study/NCT02946255?tab=results) percentages 7.3% and 9.1% also appear in the review characteristics. Applying them to 31 and 27 and rounding gives two each. This is a possible explanation only. The trial's registry does not establish that all emergency visits were psychiatric. None of these variants establishes a benefit. Direct extraction from a legible plot or review data file is still required before calling this a transcription error.

## A separate contradiction in the pilot

Table 5 footnote b defines the range by minimum and maximum numbers of admissions or visits. For k users with maximum M, at least M+k−1 events must have occurred. Even granting the entire randomised arm of 20 for each reported mean and allowing rounding, the four rows cannot describe the same participant counts under that definition.

| Row | Users | Maximum | Minimum events | Mean | Most events at n ≤ 20 |
|---|---:|---:|---:|---:|---:|
| Programme admissions |10|20|29|0.90|18|
| Control admissions |4|7|10|0.25|5|
| Programme emergency |5|8|12|0.40|8|
| Control emergency |6|9|14|0.45|9|

[Lean](BasketED.lean) checks the bounds and denominator identification. The range could describe another unit or the means could use another time basis. The contradiction concerns episode counts. It does not invalidate the binary percentages. The pilot's p values compare means according to footnote c and should not be attached to the proportions.

[What NICE made of the same admission table](PILOT_MEANS.md)
