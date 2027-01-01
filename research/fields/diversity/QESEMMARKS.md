# How well can a cut mark date a meal at Qesem Cave?

> **Working reanalysis · open for review.** Reconstructed experimental counts from Figure S2, with conditional bounds on how many bones could have been marked.

**The experiment gives strong evidence that the same person made many more nearly parallel marks after longer exposure.** It gives much less guidance on how to date an individual archaeological bone. Even the early experimental batches contain some such marks. And the figure and main text appear to count damage differently.

[Blasco et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6785254/) propose that some deer bones from Qesem Cave in the Levant were processed weeks after acquisition. They consider several kinds of damage, including chops and cortical scars. They explicitly acknowledge that learned butchery practices can produce similar marks. This check covers the timing of one feature, the nearly parallel inclination of a cut relative to the bone. The [companion check](GULFSTORE.md) covers the nutritional returns from waiting.

## Recovering the observations

I read the coloured bars in [supplementary Figure S2, page 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC6785254.1/aav9822_SM.pdf#page=3). Both first weeks show zero. The following counts reproduce the two printed means (30.22 and 21.83333) and sample standard deviations (25.81 and 26.11832) to the displayed precision.

| Outdoor experiment | Weeks 1–3 | Subsequent weeks | Total |
|---|---|---|---:|
| Autumn | 0, 1, 2 | 17, 35, 41, 55, 59, 62 | 272 |
| Spring | 0, 1, 1 | 22, 48, 59 | 131 |

The figure labels these as counts of marks. Its **403** exceeds the **299** obtained by adding the main text's 197 incisions, 64 instances of sawing and 38 chops or chipped marks. The paper also discusses 44 fragments with nearly parallel marks, 273 fragments overall and 37 original outdoor bones. A single cut can involve several striations. The methods record striations separately, but I could not establish a conversion between the plotted and textual counts. The two totals cannot describe a subset and its enclosing set under a common counting rule. This is a question about units, not evidence that any particular observation is wrong.

![Reconstructed weekly counts and possible changes in the fraction of marked bones](qesemmarks.png)

## How much could repeated marking on the same bone explain?

Assume the bars count individual occurrences in each week's batch, each attributable to one original bone. Assume all 37 processed outdoor bones contributed, with two or three per week per active series as described in the methods. The weekly allocations and bone identifiers are unavailable in the figure. These bounds would need revision for cumulative counts or a different sample.

There are six batches before week four and nine from week four onward. The early batches have **5** occurrences on at least 12 bones. The later batches have **398** on at most 25 bones. Even in that extreme allocation the later average is **38.208 times** the early average. The contrast is visible in both series over the same six weeks, so the extra autumn weeks alone cannot explain it.

The **share of bones bearing any such mark** is a different question. Allow marks to cluster arbitrarily within each batch. The difference in that share between late and early bones ranges from **−5.67 to +77.78 percentage points**. These are attainable allocation bounds, not sampling intervals.

* To reach the lower end put two bones in each early batch and spread five marks across five bones. Put the seven remaining extra bones into late batches and concentrate each late batch's marks on one bone. That gives 9/25 late versus 5/12 early.
* If each bone carries at most 58 occurrences, the three batches with 59, 59 and 62 each need a second marked bone. That forces at least 12/25 late versus at most 5/12 early. The minimum difference is +6.33 points.
* A cap of 59 permits 10/25 late versus 5/12 early. With a cap of 30 the minimum difference is +26.33 points. No empirical cap was imposed in the main calculation.

The boundary matters. Comparing week one with **all** later weeks gives a positive difference of at least 39.39 points even without a cap. Week one had only two batches. Figure S2 contains no same-day processing group. The first detectable marks, a rise in average counts and an individual diagnostic threshold are three separate observations.

## What this tells us about a delayed economy

The same experimenter processed the bones throughout. That helps hold personal technique constant and leaves variation between people unmeasured. Alternative methods of extracting tendons, learning over successive weeks and the effects of exposure may interact. A useful comparison would have several processors handle fresh and stored bones in random order, with independent scoring by original bone and a record linking striations to cuts and fragments.

For a coastal exchange network, delayed processing could occur within one household, at a shared cache or after a transfer. Even perfect identification of delay would leave those histories unresolved. Conversely, an absence of distinctive marks is weak evidence against storage unless the probability of producing and recovering one is known. Nothing here identifies an exchange hub or a coastal route at Qesem.

## Replay

Run `sh replay_qesemmarks.sh` here with uv, curl and elan. It retrieves the public supplement and checks its SHA-256. [Code](qesemmarks.py) reads pixel heights from the embedded figure and computes exact bounds over feasible group sizes. [Tests](test_qesemmarks.py) vary colour and scale settings and independently enumerate all 6,435 choices of seven three-bone batches at six caps. [Report](qesemmarks.txt) includes alternative week boundaries. [Lean](QesemMarks.lean) checks totals, the conditional rate inequality and the arithmetic at the reversal threshold. The assignment of plotted occurrences to bones remains an assumption.
